"""Run against an isolated production server with approved test scripts and local media."""

import os
from pathlib import Path
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright


def smoke(base):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
            args=["--no-sandbox"],
        )
        for index, (width, height) in enumerate(
            [(375, 667), (390, 844), (430, 932), (768, 1024), (1024, 768), (1920, 1080)]
        ):
            habitat = ["terrestrial", "aquatic"][index % 2]
            starts = []
            page = browser.new_page(
                viewport={"width": width, "height": height},
                is_mobile=width < 500,
                has_touch=width < 500,
            )
            page.set_default_timeout(12000)
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))

            def offline(route):
                url = route.request.url
                if urlsplit(url).netloc != urlsplit(base).netloc or "/api/audio" in url:
                    errors.append(url)
                    return route.abort()
                if url.endswith("/begin"):
                    starts.append(route.request.post_data_json)
                route.continue_()

            page.route("**/*", offline)

            def shot(label):
                assert page.evaluate(
                    "document.documentElement.scrollWidth<=innerWidth"
                ), (label, width)
                if width in (390, 1920) and os.getenv("BBS_SCREENSHOTS"):
                    page.screenshot(
                        path=str(
                            Path(os.environ["BBS_SCREENSHOTS"]) / f"{width}-{label}.png"
                        ),
                        full_page=label not in ("selection", "prediction"),
                    )

            page.goto(base)
            page.wait_for_function("audio.localOnly")
            page.click("#start-adventure")
            category = "dinosaur" if habitat == "terrestrial" else "ocean"
            page.click(f'[data-category="{category}"]')
            page.click("#random")
            page.wait_for_selector("#next:enabled")
            shot("selection")
            page.click("#next")
            for n in range(7):
                page.wait_for_selector("#bracket .active")
                page.wait_for_function(
                    "document.querySelectorAll('.bracket-links path').length===7"
                )
                page.wait_for_timeout(120)
                assert page.evaluate("""()=>{
                    const cols=[...document.querySelectorAll('#rounds .round')];
                    const panel=document.getElementById('bracket-scroll');
                    const active=document.querySelector('.match.active').getBoundingClientRect();
                    return cols.every((c,i)=>!i || c.offsetLeft>cols[i-1].offsetLeft) &&
                      active.left>=0 && active.right<=innerWidth &&
                      (innerWidth>=1100 || panel.scrollWidth>panel.clientWidth);
                }"""), (width, n)
                if n in (0, 4, 6):
                    shot({0: "quarterfinals", 4: "semifinals", 6: "final"}[n])
                page.get_by_role("button", name="Play Battle", exact=True).first.click()
                pick = page.locator("#prediction-choices button").first
                pick.wait_for()
                if n == 0:
                    shot("prediction")
                if n == 0:
                    assert pick.evaluate(
                        """b=>{b.click();b.click();return b.disabled && b.classList.contains('chosen')}"""
                    )
                elif width < 500:
                    pick.tap()
                else:
                    pick.click()
                page.wait_for_selector("#player")
                assert len(starts) == n + 1 and starts[-1]["predicted_winner_id"]
                page.evaluate("document.querySelector('.story-book').open=true")
                metrics = page.evaluate("""()=> {
                  const all=s=>[...document.querySelectorAll(s)];
                  const cards=all('.duel .fighter');
                  const box=e=>e.getBoundingClientRect();
                  const size=e=>parseFloat(getComputedStyle(e).fontSize);
                  return [document.documentElement.scrollWidth<=innerWidth,
                    Math.abs(box(cards[0]).width-box(cards[1]).width)<1,
                    box(cards[0]).right<=box(cards[1]).left,
                    all('#player button:not([hidden]),#player audio').every(e=>box(e).left>=0 && box(e).right<=innerWidth && box(e).height>=44),
                    size(document.querySelector('#chapter-text')),
                    ...all('.duel h2').map(size)]
                }""")
                if n == 0:
                    baseline = metrics
                assert (
                    all(metrics[:4]) and metrics == baseline and min(metrics[4:]) >= 18
                ), (width, n, metrics)
                boxes = page.eval_on_selector_all(
                    ".fighter-art", "els=>els.map(e=>[e.offsetWidth,e.offsetHeight])"
                )
                assert boxes[0] == boxes[1], (width, n, boxes)
                print(width, n + 1, boxes[0], metrics[4:], flush=True)
                if n in (0, 1, 6):
                    shot(f"chapter-{n + 1}")
                page.wait_for_function(
                    "audio.audio.readyState>=1 && audio.audio.duration>12 && audio.audio.src.includes('/recordings/')"
                )
                page.click("#play")
                page.wait_for_function("audio.audio.currentTime>0.1")
                if n == 0:
                    if os.getenv("BBS_TEST_NAMES"):
                        page.locator(".duel .speaker").first.click()
                        page.wait_for_function(
                            "audio.audio.paused && !audio.nameAudio.paused && audio.nameAudio.src.includes('/names/')"
                        )
                        page.locator(".duel .speaker").last.click()
                        page.wait_for_function(
                            "!audio.audio.paused && audio.nameAudio.ended"
                        )
                    page.click("#pause")
                    page.wait_for_function("audio.audio.paused")
                    page.click("#play")
                    page.wait_for_function("!audio.audio.paused")
                    page.evaluate("audio.audio.currentTime=5")
                    page.click("#replay")
                    page.wait_for_function(
                        "!audio.audio.paused && audio.audio.currentTime<2"
                    )
                assert not page.is_visible("#chapter-reveal")
                page.evaluate("audio.audio.currentTime=audio.audio.duration-0.25")
                page.wait_for_selector("#chapter-reveal")
                assert page.evaluate(
                    "audio.audio.paused && !audio.audio.hasAttribute('src')"
                )
                assert page.inner_text("#chapter-winner-name")
                if n == 0:
                    shot("result")
                page.click("#next-chapter")
            page.wait_for_selector("#celebration")
            shot("champion")
            page.click("#play-again")
            page.wait_for_selector("#bracket")
            assert page.evaluate("current.history.length===0 && audio.audio.paused")
            if index == 0:
                stalled = []
                page.route(
                    "**/api/story/recordings/*", lambda route: stalled.append(route)
                )
                page.get_by_role("button", name="Play Battle", exact=True).first.click()
                page.locator("#favorite").select_option(index=2)
                page.locator("#prediction-choices button").first.tap()
                page.wait_for_selector("#player")
                page.wait_for_function(
                    "!audio.generating && !document.querySelector('#finish').disabled"
                )
                page.wait_for_timeout(700)
                assert stalled and starts[-1]["desired_winner_id"]
                stalled[0].fulfill(status=404, body="Missing")
                page.wait_for_function(
                    "document.getElementById('audio-status').textContent.includes('interrupted')"
                )
                page.click("#finish")
                page.wait_for_selector("#chapter-reveal")
            assert not errors, errors
            print(habitat, width, "passed", flush=True)
            page.close()
        browser.close()


if __name__ == "__main__":
    smoke(sys.argv[1])
