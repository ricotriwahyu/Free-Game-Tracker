"""Optional browser check with Chrome and Playwright."""
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from xml.etree import ElementTree

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


games = json.loads(Path('site/games.json').read_text(encoding='utf-8'))['games']
items = ElementTree.parse('site/feed.xml').findall('channel/item')
destinations = [g.get('storeUrl') or g['url'] for g in games]
assert [item.findtext('link') for item in items] == destinations
assert [item.findtext('guid') for item in items] == [g['url'] for g in games]
with ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory='site')) as server, sync_playwright() as p:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = p.chromium.launch(channel='chrome')
    page = browser.new_page(viewport={'width': 1440, 'height': 960})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(f'http://127.0.0.1:{server.server_port}/', wait_until='networkidle')
    assert page.locator('article').count() == len(games), errors
    assert page.locator('article a').evaluate_all('(links) => links.map(a => a.getAttribute("href"))') == destinations
    page.screenshot(path='preview.png')
    if games:
        page.locator('.cover button').first.click()
        page.reload(wait_until='networkidle')
        page.locator('#saved').click()
        assert page.locator('article').count() == 1
        assert page.locator('article a').first.get_attribute('href') == destinations[0]
        page.locator('input').fill('zzznothing')
        page.locator('#reset').click()
        platform = games[0]['platforms'][0]
        page.locator('#platform').select_option(platform)
        assert page.locator('article').count() == sum(platform in g['platforms'] for g in games)
    for width in (375, 768, 1024):
        page.set_viewport_size({'width': width, 'height': 844})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width
    assert not errors, errors
    browser.close()
    server.shutdown()
    print('Browser and RSS checks passed')
