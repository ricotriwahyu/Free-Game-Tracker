"""Create a static snapshot of active full-game offers from GamerPower."""
import html
import json
import re
import time
from datetime import UTC, datetime
from http.client import HTTPException, HTTPSConnection
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

API = 'https://www.gamerpower.com/api/giveaways?type=game'
HOME = 'https://ricotriwahyu.github.io/Free-Game-Tracker/'
SOURCE = 'https://www.gamerpower.com/'
SNAPSHOT = Path('site/games.json')
STORE_URL = re.compile(
    r'https://(?:store\.epicgames\.com|store\.steampowered\.com|(?:www\.)?gog\.com|'
    r'[a-z0-9-]+\.itch\.io|freebies\.indiegala\.com|store\.onstove\.com|'
    r'(?:[a-z0-9-]+\.)?alienwarearena\.com|www\.meta\.com|play\.google\.com|'
    r'apps\.apple\.com|www\.xbox\.com|store\.playstation\.com|www\.nintendo\.com|'
    r'gaming\.amazon\.com|store\.ubisoft\.com|www\.humblebundle\.com)'
    r'/[A-Za-z0-9_./%+~-]+(?:\?[A-Za-z0-9_./%+~=&-]+)?'
)


def fetch():
    request = Request(API, headers={'Accept': 'application/json', 'User-Agent': 'Free-Game-Tracker/1.0'})
    for attempt in range(3):
        delay = 2 ** attempt
        try:
            with urlopen(request, timeout=18) as response:
                if response.status == 201:
                    return []
                rows = json.loads(response.read(4000000))
                if not isinstance(rows, list):
                    raise ValueError('Unexpected GamerPower response')
                return rows
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            retry = exc.headers.get('Retry-After')
            if retry:
                if not retry.isdigit() or int(retry) > 60:
                    raise
                delay = max(delay, int(retry))
        except (OSError, HTTPException):
            if attempt == 2:
                raise
        time.sleep(delay)


def normalize(rows, today):
    games = {}
    for row in rows:
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) for k in ('title', 'type', 'status', 'platforms', 'gamerpower_url')):
            raise ValueError('Missing required offer fields')
        if row['type'] != 'Game' or row['status'] != 'Active':
            continue
        end = row.get('end_date')
        end = None if end in ('N/A', '', None) else datetime.fromisoformat(end).date().isoformat()
        if end and end < today:
            continue
        url = row['gamerpower_url']
        if not re.fullmatch(r'https://(?:www\.)?gamerpower\.com/[a-zA-Z0-9_./%-]+', url):
            raise ValueError('Invalid offer URL')
        image = row.get('image') or ''
        if not re.fullmatch(r'https://(?:www\.)?gamerpower\.com/offers/[a-zA-Z0-9_./-]+', image):
            image = ''
        title = re.sub(r' (?:Key )?Giveaway$', '', row['title'], flags=re.I).strip()
        worth = row.get('worth') or ''
        games[url] = dict(title=title, url=url, image=image, end=end,
                          platforms=[s.strip() for s in row['platforms'].split(',')],
                          worth=worth if re.fullmatch(r'\$\d+(\.\d{1,2})?', worth) else None,
                          published=(row.get('published_date') or '')[:10])
    return sorted(games.values(), key=lambda g: g['end'] or '9999')


def resolve_store(url):
    # Read only the first redirect from GamerPower. Never request the target.
    match = re.fullmatch(r'https://(?:www\.)?gamerpower\.com/([a-zA-Z0-9_-]+)', url)
    if not match:
        return None
    conn = HTTPSConnection('www.gamerpower.com', timeout=5)
    try:
        conn.request('HEAD', '/open/' + match[1], headers={'User-Agent': 'Free-Game-Tracker/1.0'})
        response = conn.getresponse()
        if response.status in (301, 302, 303, 307, 308):
            location = response.getheader('Location') or ''
            if STORE_URL.fullmatch(location):
                return location
    except (OSError, HTTPException):
        pass
    finally:
        conn.close()
    return None


def add_store_links(games, previous):
    # Keep the original URL as the bookmark key and RSS GUID. Reuse direct
    # links only for the same giveaway, not a new campaign with the same slug.
    cached = {(g['url'], g['published']): g['storeUrl'] for g in previous
              if STORE_URL.fullmatch(g.get('storeUrl') or '')}
    for game in games:
        url = game['url']
        direct = cached.get((url, game['published'])) or resolve_store(url)
        if direct:
            game['storeUrl'] = direct
        else:
            print('No verified store destination for', url)


def publish(games, now):
    snapshot = {'updated': now, 'source': SOURCE, 'games': games}
    SNAPSHOT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    feed = ET.Element('rss', version='2.0')
    channel = ET.SubElement(feed, 'channel')
    for k, v in [('title', 'Free Game Tracker'), ('link', HOME), ('description', 'Full-game giveaways from GamerPower.com')]:
        ET.SubElement(channel, k).text = v
    lines = ['# Free Game Tracker', '', f'[Browse offers]({HOME}) · [RSS]({HOME}feed.xml) · [JSON]({HOME}games.json) · Data by [GamerPower]({SOURCE})', '',
             f'**{len(games)} full-game giveaways** · Last updated {now}', '',
             '![Free Game Tracker preview](preview.png)', '',
             'Offers are refreshed every six hours on GitHub Actions. Dates come from GamerPower and may differ by region or store. Check the offer page before claiming. Unknown deadlines are shown last.', '',
             '| Game | Platforms | Listed value | Ends |', '| --- | --- | --- | --- |']
    for game in games:
        item = ET.SubElement(channel, 'item')
        destination = game.get('storeUrl') or game['url']
        for k, v in [('title',game['title']), ('link',destination), ('guid',game['url']), ('description', 'Via GamerPower.com · Ends: ' + (game['end'] or 'Unknown'))]:
            ET.SubElement(item, k).text = v
        name = html.escape(game['title']).replace('|','&#124;').replace('[','&#91;').replace(']','&#93;').replace('\n',' ')
        platforms = html.escape(', '.join(game['platforms'])).replace('|','&#124;').replace('\n',' ')
        lines.append(f"| [{name}]({destination}) | {platforms} | {game['worth'] or '—'} | {game['end'] or 'Unknown'} |")
    lines.extend(['', '## Run locally', '', 'With Python 3.11+, run `python -m unittest -v`, `python build.py`, then `python -m http.server 8000 --directory site`. Open http://localhost:8000. No API key is needed. Run the optional `python verify.py` with Playwright and Chrome for a browser smoke test.', '',
                  'The [GamerPower API](https://www.gamerpower.com/api-read) provides full-game listings, excluding loot and betas. A successful empty response clears the feed. If the provider is unavailable or returns malformed data, the workflow fails before publishing. The last successful snapshot stays online.', '',
                  'View offer opens the store or giveaway host directly when the build can verify its destination. The JSON field `storeUrl` holds that link; `url` remains the GamerPower listing for bookmarks and fallback. Unresolved links are retried at the next refresh.', '',
                  'MIT covers the code only. Offer data and imagery are provided by [GamerPower](https://www.gamerpower.com/) and their respective owners. Inter and Space Grotesk include licenses in `site/assets`. GitHub glyph from [Simple Icons](https://simpleicons.org/).', ''])
    Path('README.md').write_text('\n'.join(lines), encoding='utf-8')
    ET.ElementTree(feed).write('site/feed.xml', encoding='utf-8', xml_declaration=True)
    print('Published',len(games),'active offers')


if __name__ == '__main__':
    rows = fetch()
    now = datetime.now(UTC)
    games = normalize(rows, now.date().isoformat())
    previous = json.loads(SNAPSHOT.read_text(encoding='utf-8'))['games'] if SNAPSHOT.exists() else []
    add_store_links(games, previous)
    publish(games, now.strftime('%Y-%m-%d %H:%M UTC'))
