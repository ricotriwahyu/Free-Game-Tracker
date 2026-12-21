# Free Game Tracker

[Browse offers](https://ricotriwahyu.github.io/Free-Game-Tracker/) · [RSS](https://ricotriwahyu.github.io/Free-Game-Tracker/feed.xml) · [JSON](https://ricotriwahyu.github.io/Free-Game-Tracker/games.json) · Data by [GamerPower](https://www.gamerpower.com/)

**22 full-game giveaways** · Last updated 2026-12-21 13:28 UTC

![Free Game Tracker preview](preview.png)

Offers are refreshed every six hours on GitHub Actions. Dates come from GamerPower and may differ by region or store. Check the offer page before claiming. Unknown deadlines are shown last.

| Game | Platforms | Listed value | Ends |
| --- | --- | --- | --- |
| [Graveyard Keeper (Epic Games)](https://www.gamerpower.com/graveyard-keeper-epic-games-giveaway) | PC, Epic Games Store | $19.99 | 2026-12-21 |
| [Circle Empires (GOG)](https://www.gamerpower.com/circle-empires-gog-giveaway) | PC, GOG | $8.99 | 2026-12-21 |
| [TTPK (Stove)](https://www.gamerpower.com/ttpk-stove-giveaway) | PC | $2.99 | 2026-12-22 |
| [The Dark Meadow (Mobile)](https://www.gamerpower.com/the-dark-meadow-mobile-giveaway) | Epic Games Store, Android, iOS | $5.99 | 2026-12-24 |
| [Bunnyhop (Epic Games)](https://www.gamerpower.com/bunnyhop-epic-games-giveaway) | PC, Epic Games Store | $4.99 | 2026-12-31 |
| [Rulebound (itch.io)](https://www.gamerpower.com/rulebound-itch-io-giveaway) | PC, Itch.io | $6.99 | 2026-12-31 |
| [Courier of the Dead (Epic Games)](https://www.gamerpower.com/courier-of-the-dead-epic-games-giveaway) | PC, Epic Games Store | $6.99 | 2027-01-03 |
| [Will Glow the Wisp (itchio)](https://www.gamerpower.com/will-glow-the-wisp-itchio) | PC, Itch.io, DRM-Free | $2.99 | 2027-01-05 |
| [PInlody Midnight Gold (Epic Games)](https://www.gamerpower.com/pinlody-midnight-gold-epic-games-giveaway) | PC, Epic Games Store | $4.99 | 2027-01-09 |
| [Wondering Heart (Epic Games)](https://www.gamerpower.com/wondering-heart-epic-games-giveaway) | PC, Epic Games Store | $4.99 | 2027-01-09 |
| [Bebok Invasion (Xbox)](https://www.gamerpower.com/bebok-invasion-xbox-giveaway) | PC, Xbox Series X&#124;S, Xbox One | $4.49 | Unknown |
| [Mysterious House (IndieGala)](https://www.gamerpower.com/mysterious-house-pc-giveaway) | PC, DRM-Free | $0.99 | Unknown |
| [My Darkest Witch (IndieGala)](https://www.gamerpower.com/my-darkest-witch-pc-giveaway) | PC, DRM-Free | $4.99 | Unknown |
| [ANCIENT EVIL (IndieGala)](https://www.gamerpower.com/ancient-evil-pc-giveaway) | PC, DRM-Free | $4.99 | Unknown |
| [Last Room (IndieGala)](https://www.gamerpower.com/last-room-pc-giveaway) | PC, DRM-Free | $29.99 | Unknown |
| [Best Plumber (IndieGala)](https://www.gamerpower.com/best-plumber-pc-giveaway) | PC, DRM-Free | $29.99 | Unknown |
| [Battle Ram (IndieGala)](https://www.gamerpower.com/battle-ram-pc-giveaway) | PC, DRM-Free | $29.99 | Unknown |
| [Leaper (IndieGala)](https://www.gamerpower.com/leaper-pc-giveaway) | PC, DRM-Free | $4.99 | Unknown |
| [Dwarven Realms (Steam)](https://www.gamerpower.com/dwarven-realms-steam-key-giveaway) | PC, Steam | $9.99 | Unknown |
| [GigaBash (Stove)](https://www.gamerpower.com/gigabash-pc-giveaway) | PC | $24.99 | Unknown |
| [Sharknado VR (Rift)](https://www.gamerpower.com/sharknado-vr-rift-giveaway) | VR | $1.99 | Unknown |
| [Dual Chroma: Academy Carols (itch.io)](https://www.gamerpower.com/dual-chroma-academy-carols-itch-io-giveaway) | PC, Itch.io, DRM-Free | $2.00 | Unknown |

## Run locally

With Python 3.11+, run `python -m unittest -v`, `python build.py`, then `python -m http.server 8000 --directory site`. Open http://localhost:8000. No API key is needed. Run the optional `python verify.py` with Playwright and Chrome for a browser smoke test.

The [GamerPower API](https://www.gamerpower.com/api-read) provides full-game listings, excluding loot and betas. A successful empty response clears the feed. If the provider is unavailable or returns malformed data, the workflow fails before publishing. The last successful snapshot stays online.

MIT covers the code only. Offer data and imagery are provided by [GamerPower](https://www.gamerpower.com/) and their respective owners. Inter and Space Grotesk include licenses in `site/assets`. GitHub glyph from [Simple Icons](https://simpleicons.org/).
