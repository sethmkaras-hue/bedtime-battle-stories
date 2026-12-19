const $ = id => document.getElementById(id);
const endpoint = "/api/admin/battles";
let data, csrf, offset = 0, page = [];
const name = id => data.profiles[id].name;
const label = ([, a, b]) => name(a) + " vs " + name(b);
const node = (tag, text) => {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
};
async function request(path, method = "GET", body) {
  const r = await fetch(path, {method, headers: {"Content-Type":"application/json","X-Parent-CSRF":csrf || ""}, body:JSON.stringify(body)});
  const result = await r.json();
  if (!r.ok) throw Error(r.status === 401 ? "Unlock grown-up controls in Settings first." : JSON.stringify(result.detail));
  return result;
}
function handle(fn) {
  return async () => {
    try { await fn(); }
    catch(e) { $("message").textContent = e.message; $("message").scrollIntoView(); }
  };
}
async function save(body, method) {
  const result = await request(endpoint, method, body);
  await load();
  $("message").textContent = ["Saved.", ...result.warnings].join("\n");
  $("message").scrollIntoView();
}
function card(id) {
  const [,a,b,w,v] = id.split("-");
  const story = data.stories[id];
  const box = node("article","");
  box.append(node("h2",label(["",a,b])),node("p",name(w.slice(1))+" wins · Variation "+v.slice(1)+" · "+(story?.review || "missing")));
  if (!story) { box.append(node("code",id)); return box; }
  const text = node("textarea",story.text);
  text.rows = 6;
  text.setAttribute("aria-label","Story "+id);
  const count = node("span","");
  text.oninput = () => count.textContent = (text.value.match(/\S+/g)||[]).length+" words · target 50–65";
  text.oninput();
  const actions = node("nav","");
  for (const [title,review] of Object.entries({Save:"pending",Approve:"approved",Reject:"rejected","Flag for replacement":"replace"})) {
    const button = node("button",title);
    button.onclick = handle(()=>save({...story,text:text.value.trim(),word_count:(text.value.match(/\S+/g)||[]).length,review,version:story.version+1},"PUT"));
    actions.append(button);
  }
  box.append(text,count,actions);
  for (const clip of data.audio.filter(x=>x.story_id===id)) {
    box.append(node("p",clip.engine+" · "+clip.voice+" · "+clip.status));
    if(clip.status==="ready"){
      const audio = document.createElement("audio");
      audio.controls = true;
      audio.preload = "none";
      audio.src = endpoint+"/audio/"+clip.rowid;
      box.append(audio);
    }
  }
  return box;
}
function render() {
  const [creature,winner,pair,review] = ["creature","winner","pair","review"].map(k=>$(k).value);
  const ids = data.slots.filter(id=>{
    const [env,a,b,w] = id.split("-");
    const s = data.stories[id];
    return (!creature || [a,b].includes(creature)) && (!winner || w==="w"+winner)
      && (!pair || pair===[env,a,b].join("-")) && (review ? (s?.review || "missing")===review : !!s);
  });
  if(offset>=ids.length) offset=0;
  page = ids.slice(offset,offset+50);
  $("prev").disabled = !offset;
  $("next").disabled = offset+50>=ids.length;
  $("export").disabled = !page.length || review==="missing";
  $("count").textContent = ids.length ? (offset+1)+"–"+(offset+page.length)+" of "+ids.length : "No results";
  $("stories").replaceChildren(...page.map(card));
}
async function load(){
  data = await request(endpoint);
  const rows = Object.values(data.stories);
  $("progress").textContent = rows.length+" / "+data.slots.length+" written · "+(data.slots.length-rows.length)+" missing · "+rows.filter(s=>s.review==="approved").length+" approved · "+data.audio.filter(a=>a.status==="ready").length+" recordings ready · "+data.active+" roster entries";
  render();
}
$("prev").onclick=()=>{offset-=50;render()};
$("next").onclick=()=>{offset+=50;render()};
$("upload").onchange=handle(async()=>{
  const file=$("upload").files[0];
  $("upload").value="";
  if(file) await save(JSON.parse(await file.text()),"POST");
});
$("export").onclick=()=>{
  const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([JSON.stringify(page.map(id=>data.stories[id]),null,2)],{type:"application/json"}));
  a.download="battle-batch.json";
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
};
handle(async()=>{
  csrf=(await request("/api/admin/session")).csrf;
  await load();
  for(const p of Object.values(data.profiles).sort((a,b)=>a.name.localeCompare(b.name))){
    for(const key of ["creature","winner"]) $(key).add(new Option(p.name,p.id));
  }
  for(const id of data.slots.filter(s=>s.endsWith("-v1"))){
    const parts=id.split("-");
    if(parts[3]==="w"+parts[1]) $("pair").add(new Option(label(parts),parts.slice(0,3).join("-")));
  }
  document.querySelectorAll("select").forEach(s=>s.onchange=()=>{offset=0;render()});
  $("message").textContent="Save each story before moving on. Edits require fresh narration.";
  document.querySelector("main").hidden=false;
})();
