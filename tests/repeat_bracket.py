"""Run two consecutive seven-match brackets on the same mobile page."""

import os
import sys
from playwright.sync_api import sync_playwright


def run(base):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH", "/usr/bin/chromium"),
            args=["--no-sandbox"],
        )
        page = browser.new_page(
            viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True
        )
        page.route(
            "**/*",
            lambda r: (
                r.continue_() if r.request.url.startswith(base + "/") else r.abort()
            ),
        )
        page.goto(base)
        page.wait_for_function("audio.localOnly")
        page.click("#start-adventure")
        page.click("[data-category=dinosaur]")
        page.click("#random")
        page.click("#next")
        for run_number in range(2):
            for n in range(7):
                page.wait_for_selector("#bracket .active")
                page.wait_for_function(
                    "document.querySelectorAll('.bracket-links path').length===7"
                )
                assert page.evaluate("""()=>{
                  const cards=[...document.querySelectorAll('.match[data-match]')];
                  const y=i=>cards[i].getBoundingClientRect().top+cards[i].offsetHeight/2;
                  return [4,5,6].every((i,j)=>Math.abs(y(i)-(y(2*j)+y(2*j+1))/2)<1);
                }""")
                if n == 0:
                    assert page.evaluate("""()=>{
                      const s=document.querySelector('#bracket-scroll');
                      s.scrollLeft=1000;
                      const moved=s.scrollLeft>0;
                      s.scrollLeft=0;
                      return moved && !s.scrollLeft;
                    }""")
                page.locator(".active .match-play").tap()
                page.locator("#prediction-skip").tap()
                page.wait_for_selector(".fighter-art")
                assert page.evaluate("""()=>{
                    const [a,b]=[...document.querySelectorAll('.fighter-art')].map(e=>e.getBoundingClientRect());
                    return a.width===b.width && a.height===b.height && a.top===b.top;
                }""")
                page.click("#finish")
                page.click("#next-chapter")
            page.wait_for_selector("#celebration")
            assert page.evaluate("current.completed===7")
            if not run_number:
                page.click("#play-again")
        print("Consecutive tournaments and connector geometry passed")
        browser.close()


if __name__ == "__main__":
    run(sys.argv[1])
