import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from build import fetch, normalize


class Offers(unittest.TestCase):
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
