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

function matchCard(match, number) {
  const active = match.id === current.chapter?.match_id;
  const done = match.status === "complete";
  const ready = match.left && match.right;
  const card = element("article", "match " + (done ? "complete" : active ? "active" : ready ? "ready" : "pending"));
  card.dataset.match = match.id;
  if (match.battle_id) card.dataset.battle = match.battle_id;
  if (match.battle_id && match.battle_id === window.PersistentChapters?.completedBattle()) card.classList.add("just-completed");
  if (active) card.setAttribute("aria-current", "step");
  const history = current.history?.find(h => h.battle_id && h.battle_id === match.battle_id);
  const prediction = history?.prediction || (active && current.chapter?.prediction);
  const status = done ? "Finished" : active ? "Up next" : ready ? "Ready" : "Waiting";
  card.append(element("div", "match-label", "Battle " + number + " · " + status));
  [match.left, match.right].forEach((c, i) => {
    const won = c && match.winner?.id === c.id;
    const row = element("div", "contender" + (c && match.winner ? won ? " winner" : " loser" : ""));
    if (c) {
      const label = element("span", "", (won ? "✓ " : "") + c.name);
      if (prediction?.predicted_winner_id === c.id) {
        const star = element("small", "guess", " ★");
        star.setAttribute("aria-label", "Your prediction");
        label.append(star);
      }
      row.append(picture(c), label, hear(c));
    } else {
      row.append(element("span","waiting","Winner of battle " + (number === 7 ? 5+i : 2*(number-5)+1+i)));
    }
    card.append(row);
  });
  if (current.id) {
    const launch = element("button","match-play" + (active ? " primary" : ""),done ? "Replay Battle" : ready ? "Play Battle" : "Waiting");
    launch.disabled = !ready;
    launch.onclick = () => PersistentChapters.open(match.battle_id);
    card.append(launch);
  }
  return card;
}

function tournamentTree() {
  let number = 0;
  const columns = ["Quarterfinals","Semifinals","Final","Champion"].map((title,index) => {
    const column = element("section","round");
    const list = element("div","round-matches");
    column.append(element("h2","",title),list);
    if (index < 3) {
      for (const match of current.rounds[index].matches) list.append(matchCard(match,++number));
    } else {
      const winner = element("article","match trophy");
      const c = current.champion;
      if (c) winner.append(picture(c),element("strong","",c.name),hear(c));
      else winner.append(element("span","","☆"),"Winner of the final");
      list.append(winner);
    }
    return column;
  });
  $("rounds").replaceChildren(...columns);
  $("story").hidden = !current.chapter;
  requestAnimationFrame(drawConnectors);
}

function focusMatch() {
  const target = $("rounds").querySelector(".active") || $("rounds").querySelector(".trophy");
  if (!target || screen !== "bracket") return;
  const panel = $("bracket-scroll");
  panel.scrollLeft = target.offsetLeft + target.closest(".round").offsetLeft - 12;
  target.scrollIntoView({behavior:"instant",block:"nearest",inline:"nearest"});
}
