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

        def inspect_tree(completed):
            page.wait_for_selector("#bracket .round")
            page.wait_for_timeout(120)
            assert page.evaluate(
                """n=>{
              const all=s=>[...document.querySelectorAll(s)];
              const box=e=>e.getBoundingClientRect();
              const y=e=>box(e).top+box(e).height/2;
              const links=all('.bracket-links path');
              const matches=all('.match[data-match]');
              const lanes=all('.round');
              const panel=box(document.getElementById('bracket-scroll'));
              const target=box(document.querySelector('.active .match-play,.trophy'));
              return lanes.map(l=>l.querySelectorAll('.match').length).join()==='4,2,1,1' &&
                all('.match.complete').length===n && all('.winner').length===n &&
                target.left>=panel.left && target.right<=panel.right &&
                document.documentElement.scrollWidth<=innerWidth && links.length===7 &&
                matches.every((m,i)=>{
                  const [a,b]=m.querySelectorAll('.contender');
                  const next=all('.round + .round .contender')[i];
                  const line=box(links[i]);
                  return Math.abs(line.top-y(a))<1 && Math.abs(line.bottom-y(b))<1 &&
                    Math.abs(line.left-box(a).right)<1 && Math.abs(line.right-box(next).left)<1 &&
                    Math.abs((y(a)+y(b))/2-y(next))<1;
                });
            }""",
                completed,
            ), completed
            if (
                not run_number
                and completed in (0, 4, 6, 7)
                and os.getenv("BBS_SCREENSHOTS")
            ):
                for w, h in [(390, 844), (768, 1024), (1440, 900)]:
                    page.set_viewport_size(dict(width=w, height=h))
                    page.evaluate("focusMatch()")
                    page.wait_for_timeout(180)
                    assert page.evaluate(
                        "document.documentElement.scrollWidth<=innerWidth"
                    )
                    page.screenshot(
                        path=f"{os.environ['BBS_SCREENSHOTS']}/{w}-{completed}.png"
                    )
                    if w == 1440:
                        page.locator("#rounds").screenshot(
                            path=f"{os.environ['BBS_SCREENSHOTS']}/tree-{completed}.png"
                        )
                page.set_viewport_size(dict(width=390, height=844))
                page.evaluate("focusMatch()")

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
                inspect_tree(n)
                if n == 0:
                    assert page.evaluate("""()=>{
                      const s=document.querySelector('#bracket-scroll');
                      s.scrollLeft=1000;
                      const moved=s.scrollLeft>0;
                      s.scrollLeft=0;
                      return moved && !s.scrollLeft;
                    }""")
                page.locator(".active .match-play").tap()
                page.locator("#prediction-choices button").first.tap()
                page.wait_for_selector(".fighter-art")
                assert page.evaluate("""()=>{
                    const [a,b]=[...document.querySelectorAll('.fighter-art')].map(e=>e.getBoundingClientRect());
                    return a.width===b.width && a.height===b.height && a.top===b.top;
                }""")
                page.click("#finish")
                page.click("#next-chapter")
            page.wait_for_selector("#celebration")
            assert page.evaluate("current.completed===7")
            page.click("#view-bracket")
            inspect_tree(7)
            if not run_number:
                page.click("#home")
                page.click("#continue-adventure")
                page.click("#play-again")
        print("Consecutive tournaments and connector geometry passed")
        browser.close()


if __name__ == "__main__":
    run(sys.argv[1])
