"""Run against an isolated production server with approved test scripts and local media."""

import os
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright


def smoke(base):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
            args=["--no-sandbox"],
        )
        for habitat, width in [("terrestrial", 1250), ("aquatic", 390)]:
            page = browser.new_page(
                viewport={"width": width, "height": 844},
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
                route.continue_()

            page.route("**/*", offline)
            page.goto(base)
            page.wait_for_function("audio.localOnly")
            ids = [
                c["id"]
                for c in page.request.get(base + "/api/creatures").json()
                if c.get("battle_environment") == habitat
            ][:8]
            page.evaluate("ids=>PersistentChapters.create(ids)", ids)
            for n in range(7):
                page.get_by_role("button", name="Play Battle", exact=True).first.click()
                page.locator("#prediction-skip").click()
                page.wait_for_function(
                    "document.querySelector('#prediction-skip').ariaLabel==='Skip prediction'"
                )
                page.locator("#prediction-skip").click()
                page.wait_for_function(
                    "audio.audio.readyState>=1 && audio.audio.duration>12 && audio.audio.src.includes('/recordings/')"
                )
                page.click("#play")
                page.wait_for_function("audio.audio.currentTime>0.1")
                if n == 0:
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
                page.click("#next-chapter")
            page.wait_for_selector("#celebration")
            page.click("#play-again")
            page.wait_for_selector("#bracket")
            assert page.evaluate("current.history.length===0 && audio.audio.paused")
            assert not errors, errors
            print(habitat, width, "passed", flush=True)
            page.close()
        browser.close()


if __name__ == "__main__":
    smoke(sys.argv[1])
