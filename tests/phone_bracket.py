"""Run the actual bracket renderer with a local fixture and touch input."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

static = Path("static")
html = (static / "index.html").read_text().split("<script")[0]
with sync_playwright() as p:
    engine = os.environ.get("PHONE_ENGINE", "webkit")
    browser = getattr(p, engine).launch(**(
        {"executable_path": "/usr/bin/chromium"} if engine == "chromium" else {}
    ))
    for width in (320, 375, 390, 430):
        page = browser.new_page(viewport={"width": width, "height": 844},
                                is_mobile=True, has_touch=True)
        page.set_content(html)
        for css in ("style.css", "tournament.css"):
            page.add_style_tag(path=static / css)
        page.add_script_tag(path=static / "tournament.js")
        page.evaluate("""() => {
          window.$ = id => document.getElementById(id);
          window.picture = () => new Image();
          window.hear = () => document.createElement('button');
          const left = {id:1,name:'Acrocanthosaurus'}, right = {id:2,name:'Triceratops'};
          window.current = {id:1,chapter:{match_id:0},rounds:[4,2,1].map((n,r)=>({
            matches:Array.from({length:n},(_,i)=>({id:r*4+i,left,right}))
          }))};
          document.querySelectorAll('main > section').forEach(s=>s.hidden=true);
          $('bracket').hidden=false;
          tournamentTree();
          window.drag = (dx,dy) => {
            for(const [type,x,y] of [['touchstart',180,250],['touchend',180+dx,250+dy]]) {
              const event = new Event(type,{bubbles:true});
              event.changedTouches=[{clientX:x,clientY:y}];
              event.touches=type==='touchstart'?event.changedTouches:[];
              $('rounds').dispatchEvent(event);
            }
          };
        }""")
        panel = page.locator("#bracket-scroll")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert panel.evaluate("e=>e.scrollWidth>e.clientWidth && getComputedStyle(e).overflowX==='auto'")
        page.evaluate("drag(-50,120)")
        assert panel.evaluate("e=>e.scrollLeft===0")
        page.evaluate("drag(-100,0)")
        assert panel.evaluate("e=>e.scrollLeft>200")
        page.evaluate("drag(100,0)")
        assert panel.evaluate("e=>e.scrollLeft===0")
        for i in (1, 2, 3, 0):
            page.locator("#round-nav button").nth(i).tap()
            page.wait_for_function("""i=>{
              const box=e=>e.getBoundingClientRect();
              const lane=box(document.querySelectorAll('#rounds .round')[i]);
              const panel=box($('bracket-scroll'));
              return lane.left>=panel.left-1 && lane.right<=panel.right+1;
            }""", arg=i, timeout=3000)
        page.close()
    browser.close()
