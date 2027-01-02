# Tournament screenshots and playback checks

These are Chromium captures from an isolated production database with the synchronized George library. The fixture uses local category illustrations. Home artwork varies. Full-page captures include content below the fold.

| Screen | Mobile 390 × 844 | Desktop 1920 × 1080 |
|---|---|---|
| Creature selection | [Mobile](390-selection.png) | [Desktop](1920-selection.png) |
| Prediction | [Mobile](390-prediction.png) | [Desktop](1920-prediction.png) |
| Chapter 1 | [Mobile](390-chapter-1.png) | [Desktop](1920-chapter-1.png) |
| Chapter 2 | [Mobile](390-chapter-2.png) | [Desktop](1920-chapter-2.png) |
| Chapter 7 | [Mobile](390-chapter-7.png) | [Desktop](1920-chapter-7.png) |
| Quarterfinals | [Mobile](390-quarterfinals.png) | [Desktop](1920-quarterfinals.png) |
| Semifinals | [Mobile](390-semifinals.png) | [Desktop](1920-semifinals.png) |
| Final | [Mobile](390-final.png) | [Desktop](1920-final.png) |
| Winner reveal | [Mobile](390-result.png) | [Desktop](1920-result.png) |
| Champion | [Mobile](390-champion.png) | [Desktop](1920-champion.png) |

Previous mobile layout — [selection](before-selection.png), [bracket](before-bracket.png), [battle](before-battle.png).

## Measurements

The two artwork frames matched through seven battles at every size. Values below are CSS pixels, with frame measurements rounded to integer layout dimensions. The frame controls the image rectangle independently of its natural size. Letterboxing preserves portrait and landscape art.

| Viewport | Each frame | Name type | Story type |
|---|---|---|---|
| 375 × 667 | 157 × 110 | 19.125 | 20.4 |
| 390 × 844 | 164 × 113 | 19.125 | 20.4 |
| 430 × 932 | 184 × 125 | 19.125 | 20.4 |
| 768 × 1024 | 337 × 188 | 19.2 | 20.4 |
| 1024 × 768 | 341 × 188 | 22.95 | 23.8 |
| 1920 × 1080 | 341 × 188 | 22.95 | 23.8 |

The prior chapter used competing legacy grid rules and intrinsic image sizing. The reported size mismatch did not reproduce with the stock illustrations alone. The new renderer shares one fighter component across both positions and isolates the art from grid sizing. The mobile bracket previously switched to block layout and hid the SVG under 1000 px. It now keeps four columns, seven connectors and a local horizontal scroll area.

The original button worked with a current snapshot here. Its dependency on a saved clip URL left stale or missing metadata without a reliable path, and the error was shown below the page. Each tap now requests the current George clip by local ID. The server maps that ID through the roster or original catalog name and checks the active manifest and file hash. Failed playback displays an on-screen message. Health reports both indexed and verified name counts. Physical mobile Safari and the home server have not been tested.

## Reproduce

Use an isolated, populated database with playback consent and local audio, Playwright and Chromium. These tests create tournaments. They block external browser requests.

```bash
BBS_TEST_NAMES=1 BBS_SCREENSHOTS=docs/ui python3 tests/production_smoke.py http://127.0.0.1:8502
python3 tests/repeat_bracket.py http://127.0.0.1:8502
python3 tests/tournament_edges.py http://127.0.0.1:8502
```

The edge test injects 40 × 130 and 3000 × 1000 artwork, an unusually long name and short and long text into the browser only. It also checks interrupted narration, manual pause, navigation and a failed name request. The repeat test checks both directions of scroll, feeder alignment and two full tournaments on one page.
