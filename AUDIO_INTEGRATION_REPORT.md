# Production audio integration report

## Decision

Ready for a supervised Ubuntu installation and home acceptance testing. The complete catalog maps to the application. **A fresh installation has 0 approved stories.** Parents can preview recordings after unlocking grown-up controls. Tournament playback requires their approval for the particular outcome and an exact script match. No approval or source file was changed.

## Evidence

- Checked audio main at `9e434a817a25e1ee5fa65700725f4ba60ad71ca3`, production schema 1, version `george-v1-c3e4029c93d0586d`. Its review status preserves automated soft flags. See the audio repository's AUDIO_VALIDATION_REPORT.md for transcription review and listening recommendations. This integration checked identity and bytes, without repeating the independent transcription or acoustic audit.
- Application and generation story trees match at `f5046ebc4793702a916269024b7eb920ff26c0bf`. Counted 7,800 terrestrial and 1,900 aquatic scripts, 970 matchups of ten, and 1,940 winner groups of five. No changes to simulation, victory allocation, source text, voice settings or recordings.
- Installed all 9,700 files from 970 previously downloaded release ZIPs into the sibling checkout using local sync. Verified archive hashes, release receipts, source hashes, paths, unique media hashes and totals. No missing or conflicting files. MP3 payload totals 3,419,759,792 bytes and about 59.3 hours. The runtime caches manifest metadata and checks only requested files. Health returned 9,700.
- Five consecutive requests for the first 65,536 bytes of one real recording returned HTTP 206. Loopback elapsed times measured with curl were 47.9, 32.4, 32.3, 27.7 and 10.1 ms, median 32.3 ms. These include per-request disk verification and exclude LAN and browser latency.
- Both offline CI environments passed 346 tests each on Python 3.12 and 3.14, with one Starlette TestClient deprecation warning each. Added tests cover byte ranges, corrupt and missing clips, traversal, invalid metadata, activation and rollback, no generation, name reuse with a simulated encoder, Git no-change, dirty trees, failed health recovery and subsequent deployment. The Git tests use temporary repositories and simulated service restarts. Shell syntax and systemd user unit verification passed.
- Chromium via Playwright ran seven terrestrial battles at 1250 px and seven aquatic battles at 390 px with touch emulation. The isolated database used approved test copies. External browser requests and generation calls were blocked. Real MP3 playback, pause, resume, replay, seek to near completion, natural end events, reveals, champion and restart passed. Run `python3 tests/production_smoke.py http://127.0.0.1:8502` with Playwright and Chromium against an isolated reviewed fixture only. This creates tournaments.

## Operational boundaries

The launcher disables story synthesis and uses an image-only worker. Existing pending chapter work resolves to available text or a matching script. Prior saved chapters without a canonical recording ID remain readable. The player preloads the current recording only because later outcomes are undecided. Browser autoplay policies can require tapping Play.

Cron and systemd setup, authenticated cold sync under the home account, real eSpeak NG pronunciation quality, reboot, Wi-Fi interruption, physical iPhone/iPad Safari and full WAN disconnection still require the [home checklist](PRODUCTION_DEPLOYMENT.md#home-acceptance-checklist). Updates share a lock, so a long initial sync can defer app polls. Keep backups and allow space for retained media. No installation was performed on the home server.

## Production acceptance follow-up

The original fresh-install test above used an approved fixture. On a fresh pending database the previous selection query could never choose any script even when 9,700 files were installed. Playback now distinguishes eligibility from disk coverage. See [parental controls and diagnostics](PRODUCTION_DEPLOYMENT.md#audio-troubleshooting-and-parental-controls). In the isolated pending database, an explicit edition selection enabled 9,700 exact story lookups including file hash verification while the individually approved count remained zero. This test cannot diagnose filesystem or configuration issues on a remote home server.

The old successive WANT and THINK prompts reused the same buttons with a separate network save and no busy indication. Production now combines the optional desired choice with the prediction in one transaction. A duplicate click issued only one request. A separate delayed-media test progressed to the player before a simulated HTTP 404, then completed via read-along.

Two portraits occupied a three-column grid whose middle column was reserved for a missing versus marker. The second portrait was constrained to 25 px on mobile or 40 px otherwise. Equal flexible columns, wrapped names, large controls and naturally scrolling story text now apply to every persistent chapter. Viewport metadata already specified device width.

Chromium passed seven battles per viewport with real local MP3s and external requests blocked. Checked equal card widths, at least 18 px name and story type, control bounds, document width, reveal and restart. The sample database uses category artwork. Screenshots show [375 × 667 chapter 1](docs/chapters/375-1.png), [chapter 2](docs/chapters/375-2.png), [768 × 1024 final](docs/chapters/768-7.png) and [1920 × 1080 chapter 2](docs/chapters/1920-2.png). Also passed 390 × 844, 430 × 932 and 1024 × 768. The separate legacy mobile regression passed. Both local Python test environments passed 348 tests. Physical Safari testing and checking the actual server journal remain outstanding.

The installer previously reused local clips or generated eSpeak names. Production now consumes the independent George name release and preserves old files. Automated speech recognition can mishear names. Review the pronunciation report in the audio repository before treating scientific pronunciation as authoritative.
