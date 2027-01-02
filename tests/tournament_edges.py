"""Exercise live local George playback and adversarial artwork geometry in Chromium."""

from playwright.sync_api import sync_playwright
import os
import sys


def run(base):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
            args=["--no-sandbox"],
        )
        page = browser.new_page(
            viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True
        )
        page.set_default_timeout(16000)
        page.route(
            "**/*",
            lambda r: (
                r.continue_() if r.request.url.startswith(base + "/") else r.abort()
            ),
        )
        page.goto(base)
        page.wait_for_function("audio.localOnly")

        def speaker(selector):
            page.locator(selector).first.tap()
            page.wait_for_function(
                "audio.pronouncing && !audio.nameAudio.paused && audio.nameAudio.currentTime>0"
            )

        page.click("#start-adventure")
        page.click("[data-category=dinosaur]")
        speaker("#creatures .speaker")
        page.click("#random")
        page.click("#next")
        speaker(".active .speaker")
        page.click(".match.active .match-play")
        page.click("#prediction-choices button")
        page.wait_for_selector(".fighter-art")
        page.click("#play")
        page.wait_for_function("!audio.audio.paused")
        speaker(".fighter .speaker")
        page.click("#pause")
        page.wait_for_function("audio.nameAudio.ended")
        assert page.evaluate("audio.audio.paused")
        page.click("#play")
        speaker(".fighter .speaker")
        page.click("#back")
        assert page.evaluate(
            "audio.audio.paused && audio.nameAudio.paused && !audio.resumeStory"
        )
        page.click(".match.active .match-play")
        page.wait_for_selector(".fighter-art")
        page.route(
            "**/api/story/names/*", lambda r: r.fulfill(status=503, body="Missing")
        )
        page.locator(".fighter .speaker").first.tap()
        page.wait_for_function(
            "document.querySelector('#name-feedback').textContent.includes('Cannot play')"
        )
        assert page.evaluate("current.completed===0 && screen==='player'")
        page.evaluate("""async()=>{
          for(const [i,img] of [...document.querySelectorAll('.fighter-art img')].entries()){
            const [w,h]=i?[40,130]:[3000,1000];
            img.removeAttribute('srcset');
            img.src='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'"><rect width="100%" height="100%" fill="teal"/></svg>');
            await img.decode();
          }
          document.querySelector('.fighter h2').textContent='Pachycephalosaurus'.repeat(3);
        }""")
        for w, h in [
            (375, 667),
            (390, 844),
            (430, 932),
            (768, 1024),
            (1024, 768),
            (1920, 1080),
        ]:
            page.set_viewport_size(dict(width=w, height=h))
            for count in (1, 120):
                assert page.evaluate(
                    """n=>{
                  document.querySelector('#chapter-text').textContent='An adventure. '.repeat(n);
                  const pair=sel=>[...document.querySelectorAll(sel)].map(el=>el.getBoundingClientRect());
                  return ['.fighter','.fighter-art','.fighter-art img','.fighter .speaker'].every(sel=>{
                    const [a,b]=pair(sel);
                    return a.width===b.width && a.height===b.height && a.top===b.top && a.right<=b.left;
                  }) && document.documentElement.scrollWidth<=innerWidth &&
                  [...document.querySelectorAll('.fighter-art img')].every(img=>getComputedStyle(img).objectFit==='contain' && img.naturalWidth>0);
                }""",
                    count,
                ), w
        print("Geometry, playback interruption, navigation and failure feedback passed")
        browser.close()


if __name__ == "__main__":
    run(sys.argv[1])
