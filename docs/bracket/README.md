# Eight-entry bracket

The old layout drew lines from matchup card centers and grouped competitors inside each card. Here each competitor has a separate 44 px line on a 56 px pitch. Each round doubles the pitch. A shared origin controls the four lanes, seven SVG joins and play or replay buttons. A star marks a prediction. Mint identifies winners and gold marks the active battle and champion.

| Stage | Full tree | Mobile | Tablet | Desktop |
|---|---|---|---|---|
| Quarterfinal | [Tree](tree-0.png) | [390](390-0.png) | [768](768-0.png) | [1440](1440-0.png) |
| Semifinal | [Tree](tree-4.png) | [390](390-4.png) | [768](768-4.png) | [1440](1440-4.png) |
| Final | [Tree](tree-6.png) | [390](390-6.png) | [768](768-6.png) | [1440](1440-6.png) |
| Champion | [Tree](tree-7.png) | [390](390-7.png) | [768](768-7.png) | [1440](1440-7.png) |

Captured in Chromium using an isolated local database and fallback illustrations. Reproduce with BBS_SCREENSHOTS=docs/bracket python3 tests/repeat_bracket.py http://127.0.0.1:8502 on a test deployment.
