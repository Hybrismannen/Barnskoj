/* BDH-WX-WP02 · Read-only Barnskoj dashboard, no credentials, writes, publishing, or third-party image embeds. */
const $ = id => document.getElementById(id);
const escapeHtml = s => String(s ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const ICONS={overview:"◉",research:"⌕",motifs:"◇",production:"▦",rights:"⚑",systems:"▤"};
const lanes=[
  {id:"overview",name:"Översikt",description:"Vad finns, vad saknas och vad kan göras härnäst?",kind:null},
  {id:"research",name:"Research",description:"Undersök kulturhistoriska referenser utan att förväxla katalogdata med evidens.",kind:"entity"},
  {id:"motifs",name:"Originalmotiv",description:"Utforska självständiga motividéer och deras föreslagna kopplingar.",kind:"original_motif_concept"},
  {id:"production",name:"Produktion",description:"Granska prototyper och samlingar, inte publicerade produkter.",kind:["activity_prototype","book_collection"]},
  {id:"rights",name:"Rättigheter",description:"Visa osäkerheter i källor, bildproveniens, Wiki och publiceringsgrindar.",kind:null},
  {id:"systems",name:"System",description:"Se datakällor, arkitektur och exakta revisionsankare.",kind:null}
];
const state={lane:"overview",mode:"BRIEF",id:null,query:"",era:"",grade:"",page:0};
let data;
function urlFor(path){if(!path||path.startsWith("/")||path.includes("..")||/^[a-z]+:/i.test(path))return null;return "https://github.com/Hybrismannen/Barnskoj/blob/"+data.source_revision+"/"+path.split("/").map(encodeURIComponent).join("/");}
function count(k){return data.objects.filter(o=>o.type===k).length;}
function kind(o){return ({entity:"Kulturreferens",original_motif_concept:"Originalmotiv",activity_prototype:"Aktivitetsprototyp",book_collection:"Planerad samling"})[o.type]||o.type;}
function grade(o){return o.grade?o.grade.slice(0,2):"—";}
function displayState(o){if(o.type==="entity")return "RÄTTIGHET: HOLD";if(o.type==="activity_prototype")return "EJ PUBLICERAD";if(o.type==="original_motif_concept")return "KONCEPT";return "PLANERAD";}
function filtered(){
 const lane=lanes.find(x=>x.id===state.lane)||lanes[0];
 return data.objects.filter(o=>{
  if(lane.kind && !(Array.isArray(lane.kind)?lane.kind.includes(o.type):o.type===lane.kind))return false;
  if(state.era && !o.era.includes(state.era))return false;
  if(state.grade && !(o.grade||"").startsWith(state.grade))return false;
  if(state.query && ![o.id,o.name,...o.themes,...o.era].join(" ").toLocaleLowerCase("sv").includes(state.query.toLocaleLowerCase("sv")))return false;
  return true;
 });
}
function route(){const p=new URLSearchParams(location.hash.slice(1));if(lanes.some(l=>l.id===p.get("view")))state.lane=p.get("view");if(["BRIEF","MAP","AUDIT"].includes(p.get("mode")))state.mode=p.get("mode");const id=p.get("id");if(id&&data.objects.some(o=>o.id===id))state.id=id;}
function setRoute(){const p=new URLSearchParams({view:state.lane,mode:state.mode});if(state.id)p.set("id",state.id);history.replaceState(null,"","#"+p.toString());}
function select(id){state.id=id;renderResults();renderDetail();setRoute();}
function laneChange(id){state.lane=id;state.query="";state.era="";state.grade="";state.page=0;$("search").value="";$("era").value="";$("grade").value="";const list=filtered();if(!list.find(o=>o.id===state.id))state.id=list[0]?.id||null;closeMenu();render();setRoute();}
function modeChange(mode){state.mode=mode;renderDetail();setRoute();}
function notify(s){$("toast").textContent=s;$("toast").hidden=false;clearTimeout(notify.timeout);notify.timeout=setTimeout(()=>$("toast").hidden=true,2500);}
function syncMenuAccessibility(){const closedOnMobile=window.matchMedia("(max-width: 840px)").matches&&!$("sidebar").classList.contains("open");$("sidebar").inert=closedOnMobile;}
function closeMenu(){$("sidebar").classList.remove("open");$("scrim").hidden=true;$("menu").setAttribute("aria-expanded","false");$("menu").setAttribute("aria-label","Öppna meny");syncMenuAccessibility();}
function renderNav(){
 $("navigation").innerHTML=lanes.map(l=>`<button type="button" data-lane="${l.id}" ${l.id===state.lane?'aria-current="page"':""}><span aria-hidden="true">${ICONS[l.id]}</span>${l.name}</button>`).join("");
 $("navigation").querySelectorAll("button").forEach(b=>b.onclick=()=>laneChange(b.dataset.lane));
}
function renderMetrics(){
 const m=data.metrics,g=data.gate;
 const cards=[
 ["Kulturreferenser",m.entities,"Katalog, inte rättighetsklarering"],
 ["Originalmotiv",m.original_motif_concepts,"Koncept, inte färdig aktivitet"],
 ["Aktivitetsprototyper",m.activity_prototypes,"Ej godkända för publicering"],
 ["Publicerade trycksaker",m.print_assets_published,"Bekräftat antal i snapshot"]
 ];
 $("metrics").innerHTML=cards.map(([label,n,note])=>`<div class="metric"><span>${escapeHtml(label)}</span><strong>${n}</strong><small>${escapeHtml(note)}</small></div>`).join("");
 $("gate-badge").textContent=g.readiness;
 $("gate-detail").innerHTML=`<div class="gate-item"><span>Wiki remote och SHA</span><strong class="gate-warning">${g.wiki_remote_publication_verified?"Verifierad":"Ej verifierad"}</strong></div>
 <div class="gate-item"><span>Historiska bildkällor (frivillig research)</span><strong class="gate-warning">${g.original_images_confirmed} / ${g.original_image_requirements}</strong></div>
 <div class="gate-item"><span>Publiceringsrätt</span><strong class="gate-warning">Inte beviljad</strong></div>
 <div class="callout">Repositoryt, forskning, innehåll och prototyper får utvecklas utan att alla 526 historiska bildkällor är verifierade. Publicering och försäljning kräver separata rättighets- och kvalitetsbeslut för de bilder och material som faktiskt används.</div>`;
 const grades=m.research_grades||{};const total=m.entities;
 $("quality").innerHTML=["Q0","Q1","Q2","Q3"].map(q=>`<div class="qrow"><span>${q}</span><div class="track" role="img" aria-label="${q}: ${grades[q]||0} av ${total}"><span style="width:${100*(grades[q]||0)/Math.max(total,1)}%"></span></div><b>${grades[q]||0}</b></div>`).join("");
}
function renderFilters(){
 const eras=[...new Set(data.objects.flatMap(x=>x.era))].filter(Boolean).sort();
 $("era").innerHTML='<option value="">Alla epoker</option>'+eras.map(era=>`<option value="${escapeHtml(era)}">${escapeHtml(era.replace("era:",""))}</option>`).join("");
 $("era").value=state.era;
 $("grade").value=state.grade;
 $("search").value=state.query;
}
function renderResults(){
 const list=filtered(),pages=Math.max(1,Math.ceil(list.length/30));state.page=Math.max(0,Math.min(state.page,pages-1));
 $("results-count").textContent=`${list.length} objekt visas · sida ${state.page+1} av ${pages}`;
 $("results").innerHTML=list.length?list.slice(state.page*30,(state.page+1)*30).map(o=>`<button class="record" type="button" data-record="${escapeHtml(o.id)}" aria-pressed="${o.id===state.id}"><span class="record-meta"><b>${escapeHtml(o.id)}</b> · ${escapeHtml(kind(o))} · ${escapeHtml(grade(o))}</span><strong>${escapeHtml(o.name)}</strong><span class="tags">${escapeHtml(o.era.map(e=>e.replace("era:","")).slice(0,2).join(", ")||"Epok ej angiven")} ${o.themes.length?"· "+escapeHtml(o.themes.slice(0,3).join(", ")):""}</span></button>`).join(""):'<div class="empty">Inga objekt matchar filtret. Ändra sökning, epok eller forskningsnivå.</div>';
 $("results").querySelectorAll("[data-record]").forEach(b=>b.onclick=()=>select(b.dataset.record));
 $("pagecount").textContent=`${state.page+1} / ${pages}`;
 $("previous").disabled=state.page===0;$("next").disabled=state.page>=pages-1;
}
function facts(rows){return '<dl class="facts">'+rows.map(([name,value])=>`<div><dt>${escapeHtml(name)}</dt><dd>${escapeHtml(value??"Ej registrerat")}</dd></div>`).join("")+"</dl>";}
function detailBrief(o){
 const activity=o.activity;
 let h=`<p>${escapeHtml(kind(o))}: <strong>${escapeHtml(o.name)}</strong>. Uppgiften är en katalog-/arbetsuppgift, inte ett intyg om publicerings- eller bildrättigheter.</p>`;
 h+=facts([["Forskningsnivå",o.grade||"Ej tillämplig"],["Epok",o.era.join(", ")||"Okänd"],["Tema",o.themes.join(", ")||"Ej kategoriserat"],["Status",displayState(o)],["Rättslig status",o.rights||"Ej registrerad"]]);
 if(activity)h+=`<div class="callout"><strong>Aktivitetsstatus: ${escapeHtml(activity.status)}</strong><p>Rättighetsgranskning: ${escapeHtml(activity.rights_review)} · Tryck: ${escapeHtml(activity.print_review)} · Tillgänglighet: ${escapeHtml(activity.accessibility_review)} · Mänsklig granskning: ${escapeHtml(activity.human_review)}.</p><p>De registrerade SVG-filerna kan inspekteras som källobjekt via GitHub, men förhandsvisas inte här eftersom distribution och rättigheter ännu inte godkänts.</p></div>`;
 if(o.warning)h+=`<div class="callout">Motivgräns: ${escapeHtml(o.warning)}</div>`;
 return h;
}
function detailMap(o){
 const edges=o.relations;
 if(!edges.length)return '<p>Inga explicita relationer i denna vy. Avsaknad av relation är inte ett bevis om historisk isolering.</p>';
 return '<p>Typade relationer från det genererade discovery-registret. <strong>Redaktionellt förslag är inte historisk evidens.</strong></p><ul class="relation-list">'+edges.map(e=>{const target=data.objects.find(x=>x.id===e.to);return `<li><button type="button" data-neighbor="${escapeHtml(e.to)}" ${!target?'disabled':''}><strong>${escapeHtml(e.relation)} → ${escapeHtml(target?.name||e.to)}</strong><small>${escapeHtml(e.provenance)} · ${escapeHtml(e.rights_boundary)}</small></button></li>`;}).join("")+"</ul>";
}
function detailAudit(o){
 let h=facts([["ID",o.id],["Källa",o.source],["Källrevision",data.source_revision],["Datastatus",data.source_kind],["Snapshotdatum",data.snapshot_date],["Forskningsnivå",o.grade||"Ej tillämplig"],["Rättighetsstatus",o.rights||"Ej angiven"],["Relaterade objekt",o.relations.length]]);
 if(o.activity){h+='<h3>Registrerade tillgångar (endast källspår)</h3><ul class="relation-list">'+o.activity.assets.map(a=>`<li><strong>${escapeHtml(a.kind)}</strong><small> — ${escapeHtml(a.id)} · ${escapeHtml(a.rights)}</small><p><a target="_blank" rel="noopener noreferrer" href="${escapeHtml(urlFor(a.path)||"#")}">Källfil i GitHub (ej för distribution) ↗</a></p></li>`).join("")+"</ul>";}
 return h+'<div class="callout">En källreferens, automatisk SVG-kontroll eller forskningsnivå utgör inte mänskligt licensgodkännande.</div>';
}
function renderDetail(){
 const o=data.objects.find(x=>x.id===state.id);
 $("selected-id").textContent=o?`VALT OBJEKT · ${o.id}`:"INGET OBJEKT VALT";
 $("selected-title").textContent=o?.name||"Välj ett objekt";
 $("selected-state").textContent=o?displayState(o):"";
 $("selected-state").className="stage "+(o&&(o.type==="entity"||o.type==="activity_prototype")?"alert":"");
 $("detail").innerHTML=o?(state.mode==="MAP"?detailMap(o):state.mode==="AUDIT"?detailAudit(o):detailBrief(o)):'<p>Välj ett objekt för att granska dess status, relationer och källunderlag.</p>';
 $("detail").querySelectorAll("[data-neighbor]").forEach(b=>b.onclick=()=>{state.id=b.dataset.neighbor;renderDetail();renderResults();setRoute();});
 $("source-link").href=o?urlFor(o.source)||"#":"#";
 $("source-link").hidden=!o;
 document.querySelectorAll(".modes button").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.mode===state.mode)));
}
function render(){
 renderNav();
 const lane=lanes.find(l=>l.id===state.lane)||lanes[0];
 $("crumb").textContent=lane.name;$("page-title").textContent=lane.name;$("subtitle").textContent=lane.description;
 $("browser-heading").textContent=lane.id==="rights"?"Kontrollera käll- och rättighetsstatus":lane.id==="systems"?"Inspektera systemobjekt":"Utforska registret";
 renderMetrics();renderFilters();renderResults();renderDetail();
}
async function start(){
 try{
  const response=await fetch("./data.json",{cache:"no-store"});
  if(!response.ok)throw Error(`data.json HTTP ${response.status}`);
  data=await response.json();
  if(data.schema!=="barnskoj.dashboard/v1"||!Array.isArray(data.objects)||data.read_only!==true||!/^\w{40}$/.test(data.source_revision)||data.gate.original_image_requirements!==526)throw Error("Ogiltigt eller inkonsekvent dashboard-underlag");
  $("freshness").textContent="Snapshot "+data.snapshot_date;
  $("policy-link").href="https://github.com/Hybrismannen/Barnskoj/pull/6";
  route();
  if(!data.objects.some(x=>x.id===state.id))state.id=data.objects[0]?.id||null;
  render();setRoute();
  $("search").addEventListener("input",e=>{state.query=e.target.value.trim();state.page=0;renderResults();});
  for(const name of ["era","grade"])$(name).addEventListener("change",e=>{state[name]=e.target.value;state.page=0;renderResults();});
  $("previous").onclick=()=>{state.page--;renderResults();};$("next").onclick=()=>{state.page++;renderResults();};
  document.querySelectorAll("[data-mode]").forEach(b=>b.onclick=()=>modeChange(b.dataset.mode));
  $("copy").onclick=async()=>{try{await navigator.clipboard.writeText(location.href);notify("Vyadressen kopierad");}catch{notify("Kopiera adressen från webbläsarens adressfält");}};
  $("menu").onclick=()=>{const open=!$("sidebar").classList.contains("open");$("sidebar").classList.toggle("open",open);$("scrim").hidden=!open;$("menu").setAttribute("aria-expanded",String(open));$("menu").setAttribute("aria-label",open?"Stäng meny":"Öppna meny");syncMenuAccessibility();};
  window.addEventListener("resize",syncMenuAccessibility);
  syncMenuAccessibility();
  $("scrim").onclick=closeMenu;
  window.addEventListener("keydown",e=>{if(e.key==="Escape")closeMenu();});
 }catch(err){
   $("main").innerHTML=`<section class="notice" role="alert"><h1>Dashboarddata kunde inte laddas</h1><p>${escapeHtml(err.message)}</p><p>Detta är inte en tom eller färdig katalog. Kontrollera källsnapshot och byggprocess.</p></section>`;
 }
}
start();
