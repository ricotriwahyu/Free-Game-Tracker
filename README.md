# Free Game Tracker

[Browse offers](https://ricotriwahyu.github.io/Free-Game-Tracker/) · [RSS](https://ricotriwahyu.github.io/Free-Game-Tracker/feed.xml) · [JSON](https://ricotriwahyu.github.io/Free-Game-Tracker/games.json) · Data by [GamerPower](https://www.gamerpower.com/)

**19 full-game giveaways** · Last updated 2026-12-25 06:54 UTC

![Free Game Tracker preview](preview.png)

Offers are refreshed every six hours on GitHub Actions. Dates come from GamerPower and may differ by region or store. Check the offer page before claiming. Unknown deadlines are shown last.

| Game | Platforms | Listed value | Ends |
| --- | --- | --- | --- |
| [Sea of Stars: Sunset Edition (Epic Games)](https://store.epicgames.com/p/sea-of-stars-sunset-edition-c9cf97) | PC, Epic Games Store | $34.99 | 2026-12-25 |
| [Calico (Mobile)](https://store.epicgames.com/mobile?lang=en-US) | Epic Games Store, Android, iOS | $11.99 | 2026-12-31 |
| [Bunnyhop (Epic Games)](https://store.epicgames.com/p/bunnyhop-a179fb) | PC, Epic Games Store | $4.99 | 2026-12-31 |
| [Rulebound (itch.io)](https://garagemonke.itch.io/rulebound) | PC, Itch.io | $6.99 | 2026-12-31 |
| [Courier of the Dead (Epic Games)](https://store.epicgames.com/p/courier-of-the-dead-a4dcd9) | PC, Epic Games Store | $6.99 | 2027-01-03 |
| [Will Glow the Wisp (itchio)](https://parttimeindie.itch.io/will-glow-the-wisp) | PC, Itch.io, DRM-Free | $2.99 | 2027-01-05 |
| [PInlody Midnight Gold (Epic Games)](https://store.epicgames.com/p/pinlody-midnight-gold-0befd9) | PC, Epic Games Store | $4.99 | 2027-01-09 |
| [Wondering Heart (Epic Games)](https://store.epicgames.com/p/wondering-heart-411758) | PC, Epic Games Store | $4.99 | 2027-01-09 |
| [Mysterious House (IndieGala)](https://freebies.indiegala.com/mysterious-house) | PC, DRM-Free | $0.99 | Unknown |
| [My Darkest Witch (IndieGala)](https://freebies.indiegala.com/my-darkest-witch) | PC, DRM-Free | $4.99 | Unknown |
| [ANCIENT EVIL (IndieGala)](https://freebies.indiegala.com/ancient-evil) | PC, DRM-Free | $4.99 | Unknown |
| [Last Room (IndieGala)](https://freebies.indiegala.com/last-room) | PC, DRM-Free | $29.99 | Unknown |
| [Best Plumber (IndieGala)](https://freebies.indiegala.com/best-plumber) | PC, DRM-Free | $29.99 | Unknown |
| [Battle Ram (IndieGala)](https://freebies.indiegala.com/battle-ram?ref=gamerpower&tap_s=1069275-d1b8f4) | PC, DRM-Free | $29.99 | Unknown |
| [Leaper (IndieGala)](https://freebies.indiegala.com/leaper) | PC, DRM-Free | $4.99 | Unknown |
| [Dwarven Realms (Steam)](https://na.alienwarearena.com/ucf/show/2175676/boards/contest-and-giveaways-global/Giveaway/dwarven-realms-steam-game-key-giveaway) | PC, Steam | $9.99 | Unknown |
| [GigaBash (Stove)](https://store.onstove.com/en/games/3515) | PC | $24.99 | Unknown |
| [Sharknado VR (Rift)](https://www.meta.com/en-gb/experiences/pcvr/sharknado-vr/2065958466801059/) | VR | $1.99 | Unknown |
| [Dual Chroma: Academy Carols (itch.io)](https://galengames.itch.io/academy-carols) | PC, Itch.io, DRM-Free | $2.00 | Unknown |

## Run locally

With Python 3.11+, run `python -m unittest -v`, `python build.py`, then `python -m http.server 8000 --directory site`. Open http://localhost:8000. No API key is needed. Run the optional `python verify.py` with Playwright and Chrome for a browser smoke test.

The [GamerPower API](https://www.gamerpower.com/api-read) provides full-game listings, excluding loot and betas. A successful empty response clears the feed. If the provider is unavailable or returns malformed data, the workflow fails before publishing. The last successful snapshot stays online.

View offer opens the store or giveaway host directly when the build can verify its destination. The JSON field `storeUrl` holds that link; `url` remains the GamerPower listing for bookmarks and fallback. Unresolved links are retried at the next refresh.

MIT covers the code only. Offer data and imagery are provided by [GamerPower](https://www.gamerpower.com/) and their respective owners. Inter and Space Grotesk include licenses in `site/assets`. GitHub glyph from [Simple Icons](https://simpleicons.org/).
