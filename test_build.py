import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from build import add_store_links, fetch, normalize


class Offers(unittest.TestCase):
    @patch('build.HTTPSConnection')
    def test_direct_link_and_bookmark_identity(self, connect):
        url = 'https://www.gamerpower.com/dungeon-clawler-epic-games-giveaway'
        store = 'https://store.epicgames.com/p/dungeon-clawler-e9f16f'
        response = connect.return_value.getresponse.return_value
        response.status = 301
        response.getheader.return_value = store
        game = dict(url=url, published='2026-12-22')
        add_store_links([game], [])
        self.assertEqual((game['url'], game['storeUrl']), (url, store))
        self.assertEqual(connect.return_value.request.call_args.args,
                         ('HEAD', '/open/dungeon-clawler-epic-games-giveaway'))
        cached = dict(url=url, published=game['published'])
        add_store_links([cached], [game])
        self.assertEqual(cached, game)
        connect.assert_called_once()

    @patch('build.HTTPSConnection')
    def test_untrusted_or_missing_redirect_uses_listing(self, connect):
        url = 'https://www.gamerpower.com/example'
        previous = [dict(url=url, published='2025-01-01', storeUrl='https://store.epicgames.com/p/old')]
        response = connect.return_value.getresponse.return_value
        response.status = 302
        for location in [None, 'javascript:alert(1)', 'https://store.epicgames.com.evil.example/p/game',
                         'https://www.gamerpower.com/open/example', 'http://127.0.0.1/private']:
            response.getheader.return_value = location
            game = dict(url=url, published='2026-12-23')
            add_store_links([game], previous)
            self.assertNotIn('storeUrl', game)
        connect.return_value.request.side_effect = TimeoutError()
        add_store_links([game], previous)
        self.assertNotIn('storeUrl', game)

    def test_active_full_games_only(self):
        base = dict(type='Game', status='Active', title='Example Giveaway', platforms='PC, Steam',
                    gamerpower_url='https://www.gamerpower.com/example', end_date='N/A')
        rows = [base, base, dict(base, type='DLC'), dict(base, status='Expired'),
                dict(base, end_date='2025-12-31 23:59:00'),
                dict(base, end_date='2026-01-01 23:59:00', gamerpower_url=base['gamerpower_url'] + '-2')]
        for row in rows[2:5]:
            self.assertEqual(normalize([row], '2026-01-01'), [])
        self.assertEqual([g['end'] for g in normalize(rows, '2026-01-01')], ['2026-01-01', None])
        with self.assertRaises(ValueError):
            normalize([dict(base, gamerpower_url='https://example.com')], '2026-01-01')

    @patch('build.time.sleep')
    @patch('build.urlopen')
    def test_throttle_then_no_offers(self, request, sleep):
        from unittest.mock import MagicMock
        empty = MagicMock()
        empty.__enter__.return_value.status = 201
        request.side_effect = [HTTPError('url', 429, '', {'Retry-After':'5'}, None), empty]
        self.assertEqual(fetch(), [])
        sleep.assert_called_once_with(5)
