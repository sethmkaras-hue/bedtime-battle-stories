"use strict";

function element(tag, cls, text) {
  const el = document.createElement(tag);
  el.className = cls;
  if (text !== undefined) el.textContent = text;
  return el;
}

function fighters(participants, number) {
  const round = number <= 4 ? "Quarterfinal" : number <= 6 ? "Semifinal" : "Final";
  $("battle-label").textContent = round + " · Chapter " + number + " of 7";
  $("battle-creatures").replaceChildren(...participants.map(creature => {
    const card = element("article", "fighter");
    const frame = element("div", "fighter-art");
    const img = picture(creature);
    img.loading = "eager";
    frame.append(img);
    card.append(frame, element("h2", "", creature.name), hear(creature));
    return card;
  }));
}

// Each advancing row bisects the two feeder rows. The same coordinates drive
// the grid, SVG and launch targets, independent of typography and image loading.
function tournamentTree() {
  const root = $("rounds");
  const width = 226, gap = 52, pitch = 56, height = pitch * 8;
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.classList.add("bracket-links");
  svg.setAttribute("aria-hidden", "true");
  svg.setAttribute("width", 4 * width + 3 * gap);
  svg.setAttribute("height", height);
  root.replaceChildren(svg);
  root.style.setProperty("--tree-width", (4*width + 3*gap + 24)+"px");
  root.style.setProperty("--lane", width+"px");
  root.style.setProperty("--gap", gap+"px");
  root.style.setProperty("--tree", height+"px");

  function entrant(c, state, prediction, empty) {
    const row = element("div", "contender "+state);
    if (!c) {
      row.append(element("span", "waiting", empty));
      return row;
    }
    const name = element("span","team-name",c.name);
    name.title = c.name;
    if (prediction?.predicted_winner_id === c.id) {
      const star = element("span","guess","★");
      star.setAttribute("aria-label","Your prediction");
      row.append(star);
    }
    row.append(picture(c),name,hear(c));
    return row;
  }

  let number = 0;
  ["Quarterfinals","Semifinals","Final","Champion"].forEach((title,r) => {
    const lane = element("section","round");
    lane.append(element("h2","",title));
    root.append(lane);
    if (r===3) {
      const trophy = entrant(current.champion,"trophy",null,"Champion");
      trophy.classList.add("match");
      lane.append(trophy);
      return;
    }
    const step = pitch * 2**r;
    current.rounds[r].matches.forEach((m,i) => {
      ++number;
      const active = current.chapter?.match_id === m.id;
      const complete = m.status==="complete";
      const playable = !!(m.left && m.right);
      const state = complete ? "complete" : active ? "active" : playable ? "ready" : "pending";
      const match = element("div","match "+state);
      match.dataset.match = m.id;
      match.setAttribute("role","group");
      match.setAttribute("aria-label","Battle "+number+" · "+state);
      if (active) match.setAttribute("aria-current","step");
      if (m.battle_id) {
        match.dataset.battle = m.battle_id;
        if (m.battle_id===window.PersistentChapters?.completedBattle()) match.classList.add("just-completed");
      }
      const center = (2*i+1)*step;
      match.style.top = (center-step/2-22)+"px";
      match.style.height = (step+44)+"px";
      const prediction = current.history?.find(h=>h.battle_id && h.battle_id===m.battle_id)?.prediction ||
        (active && current.chapter?.prediction);
      [m.left,m.right].forEach((c,j)=>{
        const result = m.winner && c ? (m.winner.id===c.id ? "winner":"loser") : "";
        const source = (r===1?"Q":"S")+(2*i+j+1);
        match.append(entrant(c,result,prediction,"Winner "+source));
      });
      const x = r*(width+gap)+width;
      const path = document.createElementNS(svg.namespaceURI,"path");
      path.setAttribute("d",`M${x} ${center-step/2} h${gap/2} v${step} h${-gap/2} M${x+gap/2} ${center} h${gap/2}`);
      path.setAttribute("class","link-"+state);
      svg.append(path);
      if (current.id) {
        const label = complete?"Replay Battle":playable?"Play Battle":"Waiting for winners";
        const launch = element("button","match-play",complete?"↻":"▶︎");
        launch.title = label;
        launch.setAttribute("aria-label",label);
        launch.disabled = !playable;
        launch.onclick = ()=>PersistentChapters.open(m.battle_id);
        match.append(launch);
      }
      lane.append(match);
    });
  });
  $("story").hidden = !current.chapter;
  requestAnimationFrame(updateRoundNav);
}

function focusMatch() {
  const target = $("rounds").querySelector(".active,.trophy");
  if (!target || screen !== "bracket") return;
  const panel = $("bracket-scroll");
  const lane=target.closest(".round");
  panel.scrollLeft = lane.getBoundingClientRect().left - panel.getBoundingClientRect().left + panel.scrollLeft - 12;
  (target.querySelector(".match-play") || target).scrollIntoView({behavior:"instant",block:"nearest",inline:"nearest"});
}

// Keep native momentum scrolling. If a horizontal gesture ends without moving
// the viewport, advance one lane. Never intercept vertical scrolling or zoom.
const bracketPanel = document.getElementById("bracket-scroll");
const roundButtons = [...document.getElementById("round-nav").querySelectorAll("button")];
function roundOffset(lane) {
  return lane.getBoundingClientRect().left - bracketPanel.getBoundingClientRect().left
    + bracketPanel.scrollLeft - 12;
}
function updateRoundNav() {
  if (!bracketPanel.clientWidth) return;
  const lanes = [...$("rounds").querySelectorAll(".round")];
  const limit = bracketPanel.scrollWidth - bracketPanel.clientWidth;
  $("round-nav").hidden = limit <= 1;
  roundButtons.forEach((button,i) => {
    const x = lanes[i]?.getBoundingClientRect();
    const panel = bracketPanel.getBoundingClientRect();
    if (x && x.left >= panel.left-1 && x.right <= panel.right+1)
      button.setAttribute("aria-current","true");
    else button.removeAttribute("aria-current");
  });
}
roundButtons.forEach((button,i) => {
  button.onclick = () => {
    bracketPanel.scrollLeft = roundOffset($("rounds").querySelectorAll(".round")[i]);
    updateRoundNav();
  };
});
bracketPanel.addEventListener("scroll",updateRoundNav,{passive:true});
window.addEventListener("resize",updateRoundNav);
let swipeStart;
bracketPanel.addEventListener("touchstart",event => {
  const t = event.touches[0];
  swipeStart = event.touches.length === 1 ?
    {x:t.clientX,y:t.clientY,left:bracketPanel.scrollLeft} : null;
},{passive:true});
bracketPanel.addEventListener("touchcancel",() => { swipeStart = null; });
bracketPanel.addEventListener("touchend",event => {
  const start = swipeStart;
  swipeStart = null;
  if (!start || event.touches.length || Math.abs(bracketPanel.scrollLeft-start.left)>2) return;
  const t = event.changedTouches[0];
  const dx = start.x-t.clientX;
  if (Math.abs(dx)<40 || Math.abs(dx)<1.5*Math.abs(start.y-t.clientY)) return;
  const lanes = $("rounds").querySelectorAll(".round");
  bracketPanel.scrollLeft += Math.sign(dx)*(roundOffset(lanes[1])-roundOffset(lanes[0]));
},{passive:true});
