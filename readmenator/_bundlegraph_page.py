"""HTML page template for the edge bundle explorer.

The template is one self-contained document with placeholders
(__TITLE__, __HOME__, __EXPLORER__, __DATA__, __SETTINGS__, __LOADER__) filled
by BundleGraphRenderer.render in a single regex pass; the bundle payload is a
payload script element (plain JSON, or gzip+base64 when large). Everything is drawn
on one canvas with no external requests: the 2D view lays files on a
circle grouped by community, the 3D view lays them on a sphere of
community caps projected through a small perspective camera, and in
both every import is routed through the community hierarchy as a
B-spline whose bundling strength (beta) is recomputed live in the page.
"""

from __future__ import annotations

BUNDLEGRAPH_PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__ | Edge Bundles</title>
<style>
:root{--canvas:#020617;--stage:#030a1c;--mask:#0b1224;--mask2:#111c33;--ink:#f8fafc;--muted:#94a3b8;--faint:#475569;--border:#1e293b;--accent:#22d3ee;--accent2:#f472b6;--warn:#fb7185;--ok:#34d399;--caution:#fbbf24;--glow:rgba(34,211,238,.16);--label-bg:rgba(2,6,23,.80);--label-ink:#e2e8f0;--sphere:rgba(148,163,184,.10)}
html[data-theme="light"]{--canvas:#f8fafc;--stage:#eef2f7;--mask:#ffffff;--mask2:#f1f5f9;--ink:#0f172a;--muted:#475569;--faint:#94a3b8;--border:#e2e8f0;--accent:#0891b2;--accent2:#db2777;--warn:#e11d48;--ok:#059669;--caution:#b45309;--glow:rgba(8,145,178,.10);--label-bg:rgba(255,255,255,.90);--label-ink:#0f172a;--sphere:rgba(71,85,105,.14)}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--canvas);color:var(--ink);font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:13px;line-height:1.5;display:flex;flex-direction:column}
a{color:var(--accent)}
button{font:inherit;font-size:12px;background:var(--mask);border:1px solid var(--border);border-radius:9px;padding:6px 10px;color:var(--ink);cursor:pointer;transition:border-color .15s,background .15s}
button:hover,button:focus-visible{border-color:var(--accent);outline:none}
button[aria-pressed="true"]{background:color-mix(in srgb,var(--accent) 18%,var(--mask));border-color:var(--accent)}
kbd{border:1px solid var(--border);border-bottom-width:2px;border-radius:5px;padding:0 5px;font-size:10.5px;color:var(--muted)}
[hidden]{display:none!important}
.topbar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px 16px;border-bottom:1px solid var(--border);background:color-mix(in srgb,var(--mask) 92%,transparent);backdrop-filter:blur(8px);position:relative;z-index:10}
.brand{display:flex;flex-direction:column;min-width:0;margin-right:6px}
.brand b{font-size:14px;background:linear-gradient(90deg,var(--ink),var(--accent) 70%,var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:36ch}
.brand span{font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.home{font-size:12px;text-decoration:none;border:1px solid var(--border);border-radius:9px;padding:6px 10px;color:var(--ink)}
.home:hover{border-color:var(--accent)}
.searchbox{position:relative;flex:1;min-width:200px;max-width:420px}
.searchbox input{width:100%;background:var(--canvas);border:1px solid var(--border);border-radius:10px;color:var(--ink);padding:8px 10px;font:inherit;font-size:12px}
.searchbox input:focus{border-color:var(--accent);outline:none;box-shadow:0 0 0 3px var(--glow)}
.results{position:absolute;left:0;right:0;top:calc(100% + 4px);background:var(--mask);border:1px solid var(--border);border-radius:10px;box-shadow:0 18px 40px rgba(0,0,0,.35);overflow:hidden;display:none;z-index:20}
.results.open{display:block}
.result{display:flex;gap:8px;align-items:center;padding:7px 10px;cursor:pointer;border-bottom:1px solid var(--border);width:100%;border-radius:0;border-left:none;border-right:none;border-top:none;text-align:left}
.result:last-child{border-bottom:none}
.result:hover,.result:focus-visible{background:var(--mask2)}
.result i{flex:none;width:9px;height:9px;border-radius:3px}
.result span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.result em{margin-left:auto;font-style:normal;color:var(--muted);font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:50%}
.seg{display:inline-flex;border:1px solid var(--border);border-radius:10px;overflow:hidden;flex:none}
.seg button{border:none;border-radius:0;border-right:1px solid var(--border)}
.seg button:last-child{border-right:none}
.beta{display:inline-flex;align-items:center;gap:6px;font-size:11px;color:var(--muted);border:1px solid var(--border);border-radius:10px;padding:4px 10px}
.beta input{width:110px;accent-color:var(--accent)}
.beta b{color:var(--ink);min-width:3ch}
.app{flex:1;display:grid;grid-template-columns:minmax(0,1fr) 370px;min-height:0}
#stage{position:relative;background:radial-gradient(900px 600px at 50% 45%,var(--glow),transparent 72%),var(--stage);overflow:hidden;min-height:420px;touch-action:none;cursor:grab}
#stage.dragging{cursor:grabbing}
#stage.pointing{cursor:pointer}
#c{position:absolute;inset:0;width:100%;height:100%;display:block}
.overlay{position:absolute;z-index:3;background:color-mix(in srgb,var(--mask) 88%,transparent);border:1px solid var(--border);border-radius:12px;backdrop-filter:blur(14px) saturate(150%);box-shadow:0 10px 34px rgba(0,0,0,.38),inset 0 1px 0 color-mix(in srgb,var(--ink) 7%,transparent)}
#stage::before{content:"";position:absolute;inset:-20%;pointer-events:none;background:radial-gradient(38% 34% at 22% 28%,color-mix(in srgb,var(--accent) 17%,transparent),transparent 70%),radial-gradient(34% 30% at 78% 70%,color-mix(in srgb,var(--accent2) 15%,transparent),transparent 70%),radial-gradient(30% 28% at 62% 16%,rgba(124,90,239,.14),transparent 70%);filter:blur(24px);animation:rm-drift 46s ease-in-out infinite alternate}
html[data-theme="light"] #stage::before{opacity:.45}
@keyframes rm-drift{from{transform:translate3d(-3%,-2%,0) scale(1)}to{transform:translate3d(3%,2%,0) scale(1.08)}}
.topbar::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:linear-gradient(90deg,transparent,var(--accent) 30%,var(--accent2) 70%,transparent);opacity:.75}
button{transition:border-color .15s,background .15s,box-shadow .2s,transform .12s}
button:hover{box-shadow:0 0 0 1px color-mix(in srgb,var(--accent) 35%,transparent),0 6px 18px color-mix(in srgb,var(--accent) 16%,transparent)}
button[aria-pressed="true"]{box-shadow:inset 0 0 12px color-mix(in srgb,var(--accent) 22%,transparent),0 0 14px color-mix(in srgb,var(--accent) 28%,transparent)}
@media (prefers-reduced-motion:reduce){#stage::before{animation:none}}
#hud{left:12px;top:12px;padding:6px 10px;font-size:11px;color:var(--muted);display:flex;gap:12px;align-items:center;flex-wrap:wrap;max-width:calc(100% - 24px)}
#hud b{color:var(--ink)}
#legend{left:12px;bottom:12px;width:270px;max-height:min(55%,480px);overflow:auto;padding:8px 10px;font-size:11.5px}
#legend.collapsed{width:auto}
#legend.collapsed .lg-body{display:none}
.lg-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.lg-top h3{margin:0;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);font-weight:600}
.lg-top button{padding:1px 8px;font-size:10.5px}
.key{display:flex;align-items:center;gap:7px;width:100%;text-align:left;border:1px solid transparent;background:transparent;padding:3px 5px;border-radius:7px}
.key:hover,.key[aria-pressed="true"]{border-color:var(--border);background:var(--mask2)}
.key i{flex:none;width:10px;height:10px;border-radius:3px;box-shadow:0 0 8px currentColor}
.key span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.key em{margin-left:auto;font-style:normal;color:var(--muted)}
#tip{position:fixed;z-index:30;pointer-events:none;display:none;max-width:340px;background:var(--mask);color:var(--ink);border:1px solid var(--border);border-radius:10px;padding:8px 10px;font-size:11.5px;line-height:1.55;box-shadow:0 12px 30px rgba(0,0,0,.35)}
#tip b{font-size:12.5px}
#tip .m{color:var(--muted)}
#tip .o{color:var(--accent)}
#tip .i{color:var(--accent2)}
#panel{border-left:1px solid var(--border);background:var(--mask);overflow:auto;min-height:0}
.p-head{padding:16px 18px 12px;border-bottom:1px solid var(--border)}
.p-head .type{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);display:flex;align-items:center;gap:6px}
.p-head .type i{width:10px;height:10px;border-radius:3px}
.p-head h2{margin:4px 0;font-size:16px;word-break:break-word}
.p-head .path{color:var(--muted);font-size:11px;word-break:break-all}
.badges{display:flex;gap:5px;flex-wrap:wrap;margin-top:10px}
.badge{font-size:10.5px;border:1px solid var(--border);border-radius:999px;padding:1px 8px;color:var(--ink);background:transparent}
button.badge{cursor:pointer}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:12px 18px;border-bottom:1px solid var(--border)}
.metric{background:var(--mask2);border:1px solid var(--border);border-radius:10px;padding:8px}
.metric b{display:block;font-size:17px}
.metric span{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.1em}
.doc{padding:12px 18px;border-bottom:1px solid var(--border);font-size:12.5px;line-height:1.7}
.actions{display:flex;gap:6px;flex-wrap:wrap;padding:10px 18px;border-bottom:1px solid var(--border)}
.actions a{font-size:12px;text-decoration:none;border:1px solid var(--accent);border-radius:9px;padding:6px 10px;color:var(--ink);background:color-mix(in srgb,var(--accent) 12%,var(--mask))}
.sec{padding:10px 18px 6px;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);display:flex;justify-content:space-between}
.sec .o{color:var(--accent)}
.sec .i{color:var(--accent2)}
.list{padding:0 12px 10px;border-bottom:1px solid var(--border)}
.nb{display:flex;align-items:center;gap:8px;width:100%;text-align:left;border:1px solid transparent;background:transparent;padding:4px 6px;border-radius:7px}
.nb:hover,.nb:focus-visible{border-color:var(--border);background:var(--mask2)}
.nb i{flex:none;width:8px;height:8px;border-radius:2px}
.nb span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nb em{margin-left:auto;font-style:normal;color:var(--muted);font-size:10.5px;flex:none}
.more{color:var(--muted);font-size:11px;padding:4px 6px}
.intro{padding:18px;color:var(--muted);font-size:12px;line-height:1.8;border-bottom:1px solid var(--border)}
.intro h2{color:var(--ink);font-size:14px;margin:0 0 8px}
.intro p{margin:0 0 8px}
.intro b{color:var(--ink)}
.bar{height:5px;border-radius:999px;background:var(--border);margin:3px 6px 6px;overflow:hidden}
.bar i{display:block;height:100%}
:root{--code:#0b1224;--kw:#7dd3fc;--str:#86efac;--cm:#64748b;--fn:#fbbf24;--num:#f472b6;--dec:#c4b5fd}
html[data-theme="light"]{--code:#f1f5f9;--kw:#0369a1;--str:#15803d;--cm:#94a3b8;--fn:#b45309;--num:#be185d;--dec:#6d28d9}
#src-scrim{position:fixed;inset:0;z-index:39;background:rgba(2,6,23,.55);opacity:0;pointer-events:none;transition:opacity .25s}
#src-scrim.open{opacity:1;pointer-events:auto}
#src-viewer{position:fixed;top:0;right:0;bottom:0;width:min(880px,100%);z-index:40;background:var(--mask);border-left:1px solid var(--border);box-shadow:-20px 0 60px rgba(0,0,0,.45);transform:translateX(100%);transition:transform .28s ease;display:flex;flex-direction:column}
#src-viewer.open{transform:none}
.src-bar{display:flex;gap:8px;align-items:center;padding:12px 16px;border-bottom:1px solid var(--border)}
.src-bar h2{font-size:13px;margin:0;flex:1;word-break:break-all}
.src-bar button{background:transparent;color:var(--ink);border:1px solid var(--border);border-radius:8px;padding:6px 10px;font-size:12px;cursor:pointer}
.src-meta{padding:8px 16px;border-bottom:1px solid var(--border);color:var(--muted);font-size:11px}
.src-body{flex:1;overflow:auto;background:var(--code);padding:0 0 24px;font-size:12px;line-height:1.65}
.src-line{display:flex;min-width:max-content}
.src-line:hover{background:color-mix(in srgb,var(--accent) 8%,transparent)}
.src-line.hl{background:color-mix(in srgb,var(--caution) 22%,transparent)}
.src-no{flex:none;width:52px;text-align:right;padding-right:12px;color:var(--faint);user-select:none}
.src-code{white-space:pre;padding-right:24px;flex:1}
.tok-kw{color:var(--kw)}.tok-str{color:var(--str)}.tok-cm{color:var(--cm);font-style:italic}.tok-fn{color:var(--fn)}.tok-num{color:var(--num)}.tok-dec{color:var(--dec);font-weight:600}
.tok-sym{color:var(--dec);text-decoration:underline dotted;cursor:pointer;border-radius:4px}
.tok-sym:hover{background:color-mix(in srgb,var(--accent) 18%,transparent)}
.src-hint{padding:8px 16px;border-top:1px solid var(--border);color:var(--muted);font-size:11px}
#src-tip{position:fixed;z-index:50;pointer-events:none;display:none;max-width:360px;background:var(--mask);color:var(--ink);border:1px solid var(--border);border-radius:10px;padding:8px 10px;font-size:11.5px;line-height:1.55;box-shadow:0 12px 30px rgba(0,0,0,.4)}
#src-tip b{font-size:12px;color:var(--dec)}
#src-tip .m{color:var(--muted)}#src-tip code{color:var(--muted);font-size:10.5px;display:block;margin-top:4px;white-space:pre-wrap;word-break:break-word}
.btn-view{border-color:var(--accent)!important;background:color-mix(in srgb,var(--accent) 14%,var(--mask))!important}
@media (max-width:900px){.app{grid-template-columns:1fr;grid-template-rows:minmax(420px,62vh) auto}#panel{border-left:none;border-top:1px solid var(--border)}.beta input{width:80px}}
__VIEWER_CSS__
</style>
</head>
<body>
<header class="topbar">
  <div class="brand"><b>__TITLE__</b><span>Edge bundle explorer</span></div>
  __HOME__
  __EXPLORER__
  <div class="searchbox"><input id="q" type="search" placeholder="Find a file  ( / )" autocomplete="off" aria-label="Find a file"><div id="results" class="results" role="listbox"></div></div>
  <div class="seg" role="group" aria-label="View">
    <button data-view="2d" title="Circle: files on a ring grouped by community (key 2)">Circle 2D</button>
    <button data-view="3d" title="Sphere: every community owns a cap of the globe (key 3)">Sphere 3D</button>
  </div>
  <div class="seg" role="group" aria-label="Color by">
    <button data-color="community" title="Color wires and files by community (key C cycles)">Community</button>
    <button data-color="layer" title="Color by architectural layer">Layer</button>
    <button data-color="language" title="Color by language">Language</button>
  </div>
  <div class="seg" role="group" aria-label="Direction">
    <button data-dir="both" title="Show imports in both directions">Both</button>
    <button data-dir="out" title="Only what the focus imports (cyan)">Imports</button>
    <button data-dir="in" title="Only what imports the focus (pink)">Imported by</button>
  </div>
  <label class="beta" title="Bundling strength: 0 draws straight chords, 1 routes every wire fully through the community tree ([ and ] keys)">beta <input id="beta" type="range" min="0" max="1" step="0.01"><b id="betav"></b></label>
  <button id="cross" aria-pressed="false" title="Hide wires inside a community and keep only the seams between communities (key X)">Crossing only</button>
  <button id="rotate" aria-pressed="false" title="Auto-rotate the sphere (key R)">Rotate</button>
  <button id="reset" title="Reset camera and focus (double-click the canvas)">Reset</button>
  <button id="png" title="Save the current view as PNG">PNG</button>
  <button id="theme" title="Toggle light and dark theme">Theme</button>
  <button type="button" data-rm-config title="Viewer config (no reload)">Config</button>
</header>
<main class="app">
  <section id="stage" aria-label="Edge bundle canvas">
    <canvas id="c"></canvas>
    <div id="hud" class="overlay"></div>
    <div id="legend" class="overlay"><div class="lg-top"><h3 id="lgtitle">Communities</h3><button id="lgtoggle" title="Collapse or expand the legend">-</button></div><div id="lgbody" class="lg-body"></div></div>
  </section>
  <aside id="panel" aria-live="polite"></aside>
</main>
<div id="tip" role="tooltip"></div>
<div id="src-scrim"></div>
<aside id="src-viewer" role="dialog" aria-modal="true" aria-labelledby="src-title" aria-hidden="true"><div class="src-bar"><h2 id="src-title">Source</h2><span id="src-lang" class="badge"></span><button type="button" id="src-close" title="Close source viewer ( Esc )">Close</button></div><div id="src-meta" class="src-meta">Pick View on any file to read it here with syntax colors.</div><div id="src-body" class="src-body" tabindex="0"></div><div class="src-hint">Hover a symbol for docs &middot; Ctrl+Click jumps to its definition &middot; Esc closes</div></aside>
<div id="src-tip" role="tooltip"></div>
__VIEWER_MODAL__
<script>__LOADER__</script>
__DATA__
<script>
readmenatorPayload("bundle-data",{}).then(function(__rmPayload){
"use strict";
const DATA=__rmPayload;
const CFG=__SETTINGS__;
const NODES=DATA.nodes||[],GROUPS=DATA.groups||[],EDGES=DATA.edges||[];
const $=id=>document.getElementById(id);
const mediaReduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
let reduce=mediaReduce||CFG.motionEnabled===false;
const canvas=$("c"),ctx=canvas.getContext("2d"),stage=$("stage");
const S={view:CFG.mode==="3d"?"3d":"2d",beta:CFG.beta,color:"community",dir:"both",cross:false,rotate:!reduce,focus:-1,group:-1,key:null,hover:-1,hoverGroup:-1,yaw:0.7,pitch:-0.32,zoom:1,panX:0,panY:0,reveal:reduce?1:0,revealStart:0,focusAt:0,w:0,h:0,dpr:1};
const OUT=NODES.map(()=>[]),INN=NODES.map(()=>[]);
EDGES.forEach((e,k)=>{OUT[e[0]].push(k);INN[e[1]].push(k);});
const byId={};NODES.forEach((n,i)=>{byId[n.id]=i;});
const groupByKey={};GROUPS.forEach((g,i)=>{groupByKey[g.k]=i;});
const maxRank=Math.max(1e-9,...NODES.map(n=>n.r||0));
const byRank=NODES.map((n,i)=>i).sort((a,b)=>(NODES[b].r-NODES[a].r)||(NODES[a].f<NODES[b].f?-1:1));
const topSet=new Set(byRank.slice(0,CFG.labelTopN));
let C2=[],C3=[],INK=null,proj=null,labelMargin=40;
const INSIDE=EDGES.filter(e=>NODES[e[0]].g===NODES[e[1]].g).length;

function mk(tag,cls,text){const el=document.createElement(tag);if(cls)el.className=cls;if(text!=null)el.textContent=String(text);return el;}
function clip(text,max){text=String(text||"");return text.length>max?text.slice(0,Math.max(1,max-1))+"…":text;}
function base(path){const s=String(path||"");const i=s.lastIndexOf("/");return i>=0?s.slice(i+1):s;}
function ink(){if(!INK){const cs=getComputedStyle(document.documentElement);const v=k=>cs.getPropertyValue(k).trim();INK={accent:v("--accent"),accent2:v("--accent2"),ink:v("--ink"),muted:v("--muted"),faint:v("--faint"),labelBg:v("--label-bg"),labelInk:v("--label-ink"),sphere:v("--sphere"),stage:v("--stage"),light:document.documentElement.getAttribute("data-theme")==="light"};}return INK;}
function colorOf(i){const n=NODES[i];if(S.color==="layer")return (CFG.groupColors.layer||{})[n.ly]||n.c;if(S.color==="language")return (CFG.groupColors.language||{})[n.lg]||n.c;return n.c;}
function keyOf(i){const n=NODES[i];return S.color==="layer"?n.ly:S.color==="language"?n.lg:String(n.g);}

function bspline(ctrl,samples,dims){
  const out=[];
  if(ctrl.length<3){const a=ctrl[0],b=ctrl[ctrl.length-1];for(let k=0;k<=samples;k++)for(let d=0;d<dims;d++)out.push(a[d]+(b[d]-a[d])*k/samples);return out;}
  const pts=[ctrl[0],ctrl[0]].concat(ctrl,[ctrl[ctrl.length-1],ctrl[ctrl.length-1]]);
  const segs=pts.length-3,per=Math.max(2,Math.floor(samples/Math.max(1,segs)));
  for(let s=0;s<segs;s++){
    const p0=pts[s],p1=pts[s+1],p2=pts[s+2],p3=pts[s+3];
    const last=s===segs-1?1:0;
    for(let k=0;k<per+last;k++){
      const t=k/per,t2=t*t,t3=t2*t;
      const b0=(1-t)*(1-t)*(1-t)/6,b1=(3*t3-6*t2+4)/6,b2=(-3*t3+3*t2+3*t+1)/6,b3=t3/6;
      for(let d=0;d<dims;d++)out.push(b0*p0[d]+b1*p1[d]+b2*p2[d]+b3*p3[d]);
    }
  }
  return out;
}
function curve(la,lb,ga,gb,hub,root,dims){
  let ctrl;
  if(ga===gb){const h=hub(ga);const inner=[];for(let d=0;d<dims;d++)inner.push((h[d]+la[d]+lb[d])/3);ctrl=[la,inner,lb];}
  else ctrl=[la,hub(ga),root,hub(gb),lb];
  const m=ctrl.length-1,beta=Math.max(0,Math.min(1,S.beta));
  const st=ctrl.map((p,j)=>{const q=[];for(let d=0;d<dims;d++)q.push(beta*p[d]+(1-beta)*(la[d]+j/m*(lb[d]-la[d])));return q;});
  return new Float32Array(bspline(st,CFG.samples,dims));
}
function buildCurves(){
  C2=EDGES.map(e=>{const a=NODES[e[0]],b=NODES[e[1]];return curve([Math.cos(a.a),Math.sin(a.a)],[Math.cos(b.a),Math.sin(b.a)],a.g,b.g,g=>GROUPS[g].h2,[0,0],2);});
  C3=EDGES.map(e=>{const a=NODES[e[0]],b=NODES[e[1]];return curve(a.p,b.p,a.g,b.g,g=>GROUPS[g].h3,[0,0,0],3);});
}

function resize(){
  const r=stage.getBoundingClientRect();S.dpr=window.devicePixelRatio||1;S.w=Math.max(1,r.width);S.h=Math.max(1,r.height);
  canvas.width=Math.round(S.w*S.dpr);canvas.height=Math.round(S.h*S.dpr);
  ctx.font="11px ui-monospace,Menlo,Consolas,monospace";
  const showAll=NODES.length<=CFG.labelAllMax;
  let widest=0;if(showAll)NODES.forEach(n=>{widest=Math.max(widest,ctx.measureText(clip(n.l,CFG.labelMax)).width);});
  labelMargin=showAll?Math.min(widest+34,Math.min(S.w,S.h)*0.26):46;
  draw();
}
function radius(){const fit=S.view==="2d"?1:Math.max(0.2,(CFG.perspective-1)/CFG.perspective);return Math.max(40,(Math.min(S.w,S.h)/2-(S.view==="2d"?labelMargin:28))*fit)*S.zoom;}
function center(){return [S.w/2+S.panX,S.h/2+S.panY];}
function makeProjector(){
  const [cx,cy]=center(),R=radius();
  if(S.view==="2d")return (x,y)=>[cx+x*R,cy+y*R,0,1];
  const cyw=Math.cos(S.yaw),syw=Math.sin(S.yaw),cp=Math.cos(S.pitch),sp=Math.sin(S.pitch),f=CFG.perspective;
  return (x,y,z)=>{const x1=x*cyw+z*syw,z1=-x*syw+z*cyw,y2=y*cp-z1*sp,z2=y*sp+z1*cp,s=f/(f+z2);return [cx+x1*R*s,cy+y2*R*s,z2,s];};
}
function depthAlpha(z){return S.view==="3d"?1-CFG.depthFade*(z+1)/2:1;}

function focusState(){
  const f=S.focus>=0?S.focus:S.hover;
  if(f>=0)return {node:f};
  const g=S.group>=0?S.group:S.hoverGroup;
  if(g>=0)return {group:g};
  if(S.key!=null)return {key:S.key};
  return null;
}
function edgeState(k,fs){
  const e=EDGES[k],a=NODES[e[0]],b=NODES[e[1]];
  if(S.cross&&a.g===b.g)return 0;
  if(!fs)return 2;
  if(fs.node!=null){if(e[0]===fs.node&&S.dir!=="in")return 3;if(e[1]===fs.node&&S.dir!=="out")return 4;return 1;}
  if(fs.group!=null){const sa=a.g===fs.group,sb=b.g===fs.group;if(sa&&sb)return S.dir==="both"?5:1;if(sa&&S.dir!=="in")return 3;if(sb&&S.dir!=="out")return 4;return 1;}
  const ka=keyOf(e[0])===fs.key,kb=keyOf(e[1])===fs.key;
  if((ka&&S.dir!=="in")||(kb&&S.dir!=="out"))return 5;
  return 1;
}
function nodeLit(i,fs){
  if(!fs)return true;
  if(fs.node!=null){if(i===fs.node)return true;return OUT[fs.node].some(k=>EDGES[k][1]===i)||INN[fs.node].some(k=>EDGES[k][0]===i);}
  if(fs.group!=null)return NODES[i].g===fs.group;
  return keyOf(i)===fs.key;
}

function strokeCurve(pts,dims,prefix){
  const n=pts.length/dims,stop=Math.max(2,Math.ceil(n*prefix));
  let p=proj(pts[0],pts[1],dims===3?pts[2]:0);ctx.moveTo(p[0],p[1]);let zs=p[2];
  for(let j=1;j<stop;j++){p=proj(pts[j*dims],pts[j*dims+1],dims===3?pts[j*dims+2]:0);ctx.lineTo(p[0],p[1]);zs+=p[2];}
  return zs/stop;
}
function pointOn(pts,dims,t){
  const n=pts.length/dims,f=t*(n-1),j=Math.min(n-2,Math.floor(f)),u=f-j;
  const g=d=>pts[j*dims+d]+(pts[(j+1)*dims+d]-pts[j*dims+d])*u;
  return proj(g(0),g(1),dims===3?g(2):0);
}
function draw(now){
  if(!S.w)return;
  const K=ink(),fs=focusState(),dims=S.view==="3d"?3:2,curves=dims===3?C3:C2;
  proj=makeProjector();
  ctx.setTransform(S.dpr,0,0,S.dpr,0,0);
  ctx.clearRect(0,0,S.w,S.h);
  const [cx,cy]=center(),R=radius();
  const fx=CFG.glow&&!K.light;
  if(fx&&dims===3)drawStars(now);
  if(fx){
    const halo=ctx.createRadialGradient(cx,cy,R*0.82,cx,cy,R*1.3);
    halo.addColorStop(0,"rgba(0,0,0,0)");halo.addColorStop(0.42,K.accent);halo.addColorStop(0.62,K.accent2);halo.addColorStop(1,"rgba(0,0,0,0)");
    ctx.save();ctx.globalCompositeOperation="lighter";ctx.globalAlpha=CFG.haloAlpha*(0.85+(reduce?0:0.15*Math.sin((now||0)/1400)));ctx.fillStyle=halo;ctx.beginPath();ctx.arc(cx,cy,R*1.3,0,Math.PI*2);ctx.fill();ctx.restore();
  }
  if(dims===3){
    ctx.beginPath();ctx.arc(cx,cy,R,0,Math.PI*2);ctx.fillStyle=K.sphere;ctx.globalAlpha=0.35;ctx.fill();ctx.globalAlpha=1;
    ctx.strokeStyle=K.sphere;ctx.lineWidth=1;
    for(let lat=-60;lat<=60;lat+=30){ctx.beginPath();for(let s=0;s<=48;s++){const t=s/48*Math.PI*2,c=Math.cos(lat*Math.PI/180),p=proj(c*Math.cos(t),Math.sin(lat*Math.PI/180),c*Math.sin(t));if(s)ctx.lineTo(p[0],p[1]);else ctx.moveTo(p[0],p[1]);}ctx.stroke();}
  }
  const prefix=S.reveal,order=[];
  for(let k=0;k<EDGES.length;k++){const st=edgeState(k,fs);if(st)order.push([k,st]);}
  const blend=!K.light;
  ctx.lineCap="round";
  const dimA=CFG.dimAlpha,baseA=CFG.edgeAlpha;
  if(blend)ctx.globalCompositeOperation="lighter";
  for(const [k,st] of order){
    if(st>2)continue;
    ctx.beginPath();const z=strokeCurve(curves[k],dims,prefix);
    const a=(st===1?dimA:baseA*(fs?1:Math.min(1,0.55+60/Math.max(60,EDGES.length))))*depthAlpha(z);
    ctx.strokeStyle=colorOf(EDGES[k][0]);ctx.globalAlpha=Math.max(0.01,a);ctx.lineWidth=1;ctx.stroke();
  }
  const lit=order.filter(o=>o[1]>2);
  if(fx)for(const [k,st] of lit.slice(0,CFG.glowCurves)){
    ctx.beginPath();const z=strokeCurve(curves[k],dims,prefix);
    ctx.strokeStyle=st===3?K.accent:st===4?K.accent2:colorOf(EDGES[k][0]);
    ctx.globalAlpha=0.16*depthAlpha(z);ctx.lineWidth=7;ctx.stroke();
  }
  for(const [k,st] of lit){
    ctx.beginPath();const z=strokeCurve(curves[k],dims,prefix);
    ctx.strokeStyle=st===3?K.accent:st===4?K.accent2:colorOf(EDGES[k][0]);
    ctx.globalAlpha=Math.min(1,0.85*depthAlpha(z)+0.15);ctx.lineWidth=st===5?1.3:1.8;ctx.stroke();
  }
  if(fs&&!reduce&&CFG.particles>0&&S.reveal>=1){
    const t0=(now||0)/1000;ctx.fillStyle=K.light?K.ink:"#ffffff";
    lit.slice(0,400).forEach(([k],idx)=>{const speed=0.25+0.35*((NODES[EDGES[k][0]].r||0)/maxRank);for(let p=0;p<CFG.particles;p++){const t=((t0*speed)+p/CFG.particles+((k*0.6180339)%1))%1;const q=pointOn(curves[k],dims,t);ctx.globalAlpha=0.85*depthAlpha(q[2]);ctx.beginPath();ctx.arc(q[0],q[1],1.8,0,Math.PI*2);ctx.fill();}});
  }
  if(!fs&&!reduce&&CFG.ambientParticles>0&&S.reveal>=1){
    const t0=(now||0)/1000;
    AMBIENT.forEach((k,idx)=>{
      if(!edgeState(k,fs))return;
      const speed=0.16+0.22*((NODES[EDGES[k][0]].r||0)/maxRank);
      const t=((t0*speed)+((k*0.6180339)%1))%1,q=pointOn(curves[k],dims,t),a=Math.sin(Math.PI*t)*depthAlpha(q[2]);
      ctx.fillStyle=colorOf(EDGES[k][0]);ctx.globalAlpha=0.9*a;ctx.beginPath();ctx.arc(q[0],q[1],1.9,0,Math.PI*2);ctx.fill();
      if(fx){ctx.globalAlpha=0.5*a;ctx.drawImage(glowSprite(colorOf(EDGES[k][0])),q[0]-9,q[1]-9,18,18);}
    });
  }
  ctx.globalCompositeOperation="source-over";ctx.globalAlpha=1;
  drawGroups(K,fs,cx,cy,R);
  drawNodes(K,fs);
  drawLabels(K,fs,cx,cy,R);
  drawHud(order.length);
}
function drawGroups(K,fs,cx,cy,R){
  if(S.view==="2d"){
    GROUPS.forEach((g,i)=>{
      const lit=!fs||(fs.group===i)||(fs.node!=null&&NODES[fs.node].g===i)||fs.key!=null;
      const hot=S.hoverGroup===i||S.group===i;
      ctx.save();
      if(hot){ctx.shadowColor=g.c;ctx.shadowBlur=18;}
      ctx.beginPath();ctx.arc(cx,cy,R+7,g.a0,g.a1);ctx.strokeStyle=g.c;ctx.globalAlpha=lit?0.95:0.3;ctx.lineWidth=hot?7:4;ctx.stroke();
      if(hot&&CFG.ringDash&&!reduce){ctx.setLineDash([6,5]);ctx.lineDashOffset=-((performance.now()/40)%11);ctx.globalAlpha=0.9;ctx.lineWidth=2;ctx.stroke();}
      ctx.restore();
    });
    ctx.globalAlpha=1;
    if(NODES.length>CFG.labelAllMax){
      ctx.font="600 11px ui-monospace,Menlo,Consolas,monospace";
      GROUPS.forEach((g,i)=>{if(g.n<2&&S.group!==i)return;const mid=(g.a0+g.a1)/2,x=cx+(R+20)*Math.cos(mid),y=cy+(R+20)*Math.sin(mid);ctx.textAlign=Math.cos(mid)>=0?"left":"right";ctx.textBaseline="middle";ctx.fillStyle=g.c;ctx.globalAlpha=(!fs||fs.group===i)?0.95:0.4;ctx.fillText(clip(g.l,22)+" ("+g.n+")",x,y);});
      ctx.globalAlpha=1;
    }
    return;
  }
  ctx.font="600 11px ui-monospace,Menlo,Consolas,monospace";ctx.textAlign="center";ctx.textBaseline="middle";
  PLACED=[];
  GROUPS.forEach((g,i)=>{
    const p=proj(g.u[0]*1.08,g.u[1]*1.08,g.u[2]*1.08);if(p[2]>0.25)return;
    if(g.n<2&&S.group!==i)return;
    const lit=!fs||fs.group===i;
    const text=clip(g.l,22),w=ctx.measureText(text).width+12;
    const box=[p[0]-w/2,p[1]-9,p[0]+w/2,p[1]+9];
    if(PLACED.some(b=>!(box[2]<b[0]||b[2]<box[0]||box[3]<b[1]||b[3]<box[1])))return;
    PLACED.push(box);
    ctx.globalAlpha=(lit?0.95:0.35)*depthAlpha(p[2]);
    ctx.fillStyle=K.labelBg;ctx.fillRect(p[0]-w/2,p[1]-9,w,18);
    ctx.strokeStyle=g.c;ctx.lineWidth=1;ctx.strokeRect(p[0]-w/2,p[1]-9,w,18);
    ctx.fillStyle=g.c;ctx.fillText(text,p[0],p[1]);
  });
  ctx.globalAlpha=1;
}
const GLOW_SPRITES={};
function glowSprite(col){
  let c=GLOW_SPRITES[col];if(c)return c;
  c=document.createElement("canvas");c.width=c.height=64;const x=c.getContext("2d"),g=x.createRadialGradient(32,32,0,32,32,32);
  g.addColorStop(0,col);g.addColorStop(0.25,col);g.addColorStop(1,"rgba(0,0,0,0)");
  x.globalAlpha=0.9;x.fillStyle=g;x.fillRect(0,0,64,64);GLOW_SPRITES[col]=c;return c;
}
let STARS=null;
function drawStars(now){
  if(!STARS){let seed=7;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;},N=CFG.stars;STARS=[];
    for(let i=0;i<N;i++){const z=1-2*(i+0.5)/N,r=Math.sqrt(1-z*z),a=rnd()*2*Math.PI;STARS.push([r*Math.cos(a),r*Math.sin(a),z,0.2+0.8*rnd()*rnd(),rnd()*2*Math.PI,0.4+rnd()]);}}
  const t=reduce?0:(now||0)/1000,cyw=Math.cos(S.yaw),syw=Math.sin(S.yaw),cp=Math.cos(S.pitch),sp=Math.sin(S.pitch),reach=0.75*Math.hypot(S.w,S.h);
  ctx.save();ctx.fillStyle=CFG.starColor;
  for(const s of STARS){
    const x1=s[0]*cyw+s[2]*syw,z1=-s[0]*syw+s[2]*cyw,y2=s[1]*cp-z1*sp;if(s[1]*sp+z1*cp<=0)continue;
    const x=S.w/2+x1*reach,y=S.h/2+y2*reach;if(x<0||x>S.w||y<0||y>S.h)continue;
    ctx.globalAlpha=s[3]*(0.65+0.35*Math.sin(t*s[5]+s[4]));const d=s[3]>0.6?1.7:1;ctx.fillRect(x,y,d,d);
  }
  ctx.restore();
}
const AMBIENT=EDGES.map((e,k)=>k).filter(k=>NODES[EDGES[k][0]].g!==NODES[EDGES[k][1]].g).sort((a,b)=>(NODES[EDGES[b][1]].r+NODES[EDGES[b][0]].r)-(NODES[EDGES[a][1]].r+NODES[EDGES[a][0]].r)||a-b).slice(0,CFG.ambientParticles);
function nodeRadius(i){return (CFG.nodeMin+(CFG.nodeMax-CFG.nodeMin)*Math.sqrt((NODES[i].r||0)/maxRank))*(S.view==="3d"?1:Math.min(1.6,Math.sqrt(S.zoom)));}
function screenNodes(){
  return NODES.map((n,i)=>{const p=S.view==="3d"?proj(n.p[0],n.p[1],n.p[2]):proj(Math.cos(n.a),Math.sin(n.a),0);return {i,x:p[0],y:p[1],z:p[2],s:p[3],r:nodeRadius(i)*(S.view==="3d"?p[3]:1)};});
}
let SCREEN=[],PLACED=[];
function drawNodes(K,fs){
  SCREEN=screenNodes();
  const order=SCREEN.slice().sort((a,b)=>b.z-a.z);
  const born=1-Math.pow(1-Math.min(1,S.reveal*1.5),3);
  for(const q of order){
    const lit=nodeLit(q.i,fs);
    q.r*=0.25+0.75*born;
    if(lit&&CFG.glow&&!K.light){const gr=q.r*CFG.glowSpread*(q.i===S.focus||q.i===S.hover?1.5:1);ctx.globalCompositeOperation="lighter";ctx.globalAlpha=CFG.glowAlpha*depthAlpha(q.z);ctx.drawImage(glowSprite(colorOf(q.i)),q.x-gr,q.y-gr,gr*2,gr*2);ctx.globalCompositeOperation="source-over";}
    ctx.globalAlpha=(lit?1:0.22)*depthAlpha(q.z);
    ctx.beginPath();ctx.arc(q.x,q.y,q.r,0,Math.PI*2);ctx.fillStyle=colorOf(q.i);ctx.fill();
    if(lit&&q.r>=3){ctx.beginPath();ctx.arc(q.x,q.y,q.r*0.4,0,Math.PI*2);ctx.fillStyle="#ffffff";ctx.globalAlpha*=0.75;ctx.fill();}
    if(q.i===S.focus||q.i===S.hover){ctx.lineWidth=2;ctx.strokeStyle=K.ink;ctx.stroke();}
    if(q.i===S.focus&&!reduce){
      const age=(performance.now()-S.focusAt)/Math.max(1,CFG.focusPulseMs);
      if(age>=0&&age<1){ctx.save();ctx.beginPath();ctx.arc(q.x,q.y,q.r+age*26,0,Math.PI*2);ctx.strokeStyle=K.accent;ctx.globalAlpha=(1-age)*0.8;ctx.lineWidth=1.5;ctx.stroke();ctx.restore();}
    }
  }
  ctx.globalAlpha=1;
}
function labelSet(fs){
  const set=new Set();
  if(NODES.length<=CFG.labelAllMax&&S.view==="2d"){NODES.forEach((n,i)=>set.add(i));return set;}
  topSet.forEach(i=>set.add(i));
  if(fs&&fs.node!=null){set.add(fs.node);OUT[fs.node].forEach(k=>set.add(EDGES[k][1]));INN[fs.node].forEach(k=>set.add(EDGES[k][0]));}
  if(S.hover>=0)set.add(S.hover);
  return set;
}
function drawLabels(K,fs,cx,cy,R){
  const set=labelSet(fs);
  ctx.font="11px ui-monospace,Menlo,Consolas,monospace";ctx.textBaseline="middle";
  if(S.view==="2d"){
    set.forEach(i=>{
      const n=NODES[i],a=n.a,flip=Math.cos(a)<0,lit=nodeLit(i,fs);
      ctx.save();ctx.translate(cx+(R+16)*Math.cos(a),cy+(R+16)*Math.sin(a));ctx.rotate(flip?a+Math.PI:a);
      ctx.textAlign=flip?"right":"left";ctx.globalAlpha=lit?(i===S.focus||i===S.hover?1:0.85):0.25;
      ctx.fillStyle=(i===S.focus||i===S.hover)?K.ink:(lit&&fs?colorOf(i):K.labelInk);
      ctx.fillText(clip(n.l,CFG.labelMax),0,0);ctx.restore();
    });
    ctx.globalAlpha=1;return;
  }
  const placed=PLACED.slice(),items=[];
  set.forEach(i=>{const q=SCREEN[i];if(q.z>0.35&&i!==S.focus&&i!==S.hover)return;items.push(q);});
  items.sort((a,b)=>((b.i===S.focus)-(a.i===S.focus))||(NODES[b.i].r-NODES[a.i].r));
  for(const q of items){
    const text=clip(NODES[q.i].l,CFG.labelMax),w=ctx.measureText(text).width+10,x=q.x+q.r+4,y=q.y;
    const box=[x,y-8,x+w,y+8];
    if(placed.some(b=>!(box[2]<b[0]||b[2]<box[0]||box[3]<b[1]||b[3]<box[1])))continue;
    placed.push(box);
    const lit=nodeLit(q.i,fs);
    ctx.globalAlpha=(lit?0.95:0.35)*depthAlpha(q.z);
    ctx.fillStyle=K.labelBg;ctx.fillRect(box[0],box[1],w,16);
    ctx.fillStyle=(q.i===S.focus||q.i===S.hover)?K.ink:K.labelInk;ctx.textAlign="left";ctx.fillText(text,x+5,y);
  }
  ctx.globalAlpha=1;
}
function drawHud(visible){
  const hud=$("hud");hud.textContent="";
  const inside=INSIDE;
  const add=(label,value)=>{const s=mk("span");s.append(mk("b",null,value)," "+label);hud.append(s);};
  add("files",NODES.length);add("imports",EDGES.length);add("communities",GROUPS.filter(g=>g.k!==CFG.unassignedKey).length);
  add("inside",inside);add("crossing",EDGES.length-inside);
  if(visible!==EDGES.length)add("shown",visible);
  hud.append(mk("span",null,S.view==="3d"?"drag rotates, wheel zooms":"drag pans, wheel zooms, click a file or arc"));
}

function hitNode(x,y){
  let best=-1,bd=Infinity;
  for(const q of SCREEN){const d=Math.hypot(q.x-x,q.y-y)-q.r;const lim=Math.max(CFG.hitPx,q.r);if(d<lim){const score=d+(S.view==="3d"?q.z*20:0);if(score<bd){bd=score;best=q.i;}}}
  if(best<0&&S.view==="2d"){
    const [cx,cy]=center(),R=radius(),r=Math.hypot(x-cx,y-cy);
    if(r>R&&r<R+labelMargin){let ang=Math.atan2(y-cy,x-cx);let bestA=Infinity;NODES.forEach((n,i)=>{let d=Math.abs(Math.atan2(Math.sin(ang-n.a),Math.cos(ang-n.a)));if(d<bestA){bestA=d;best=i;}});const step=Math.PI*2/Math.max(1,NODES.length);if(bestA>Math.max(step,0.02)||r<R+12)best=-1;}
  }
  return best;
}
function hitGroup(x,y){
  if(S.view==="2d"){
    const [cx,cy]=center(),R=radius(),r=Math.hypot(x-cx,y-cy);
    if(r<R+2||r>R+13)return -1;
    let ang=Math.atan2(y-cy,x-cx);if(ang<-Math.PI/2)ang+=Math.PI*2;
    return GROUPS.findIndex(g=>ang>=g.a0&&ang<=g.a1);
  }
  let best=-1,bd=24;
  GROUPS.forEach((g,i)=>{const p=proj(g.u[0]*1.08,g.u[1]*1.08,g.u[2]*1.08);if(p[2]>0.25)return;const d=Math.hypot(p[0]-x,p[1]-y);if(d<bd){bd=d;best=i;}});
  return best;
}

function tipFor(x,y,i,g){
  const tip=$("tip");tip.textContent="";
  if(i<0&&g<0){tip.style.display="none";return;}
  if(i>=0){
    const n=NODES[i];
    tip.append(mk("b",null,n.l),mk("br"),mk("span","m",n.f),mk("br"));
    tip.append(mk("span","m",GROUPS[n.g].l+"  |  "+n.ly+"  |  "+n.lg),mk("br"));
    tip.append(mk("span","o",OUT[i].length+" imports"),"  ",mk("span","i",INN[i].length+" imported by"));
    if(n.d){tip.append(mk("br"),mk("span",null,clip(n.d,CFG.tipDocChars)));}
  }else{
    const gr=GROUPS[g];tip.append(mk("b",null,gr.l),mk("br"),mk("span","m",gr.n+" files"));
    const f=flowsOf(g);tip.append(mk("br"),mk("span","o",f.outTotal+" out"),"  ",mk("span","i",f.inTotal+" in"),"  ",mk("span","m",f.inside+" inside"));
  }
  tip.style.display="block";
  const r=tip.getBoundingClientRect();
  tip.style.left=Math.min(window.innerWidth-r.width-8,x+14)+"px";tip.style.top=Math.min(window.innerHeight-r.height-8,y+14)+"px";
}
function flowsOf(g){
  const out={},inn={};let inside=0,outTotal=0,inTotal=0;
  EDGES.forEach(e=>{const a=NODES[e[0]].g,b=NODES[e[1]].g;if(a===g&&b===g)inside++;else if(a===g){out[b]=(out[b]||0)+1;outTotal++;}else if(b===g){inn[a]=(inn[a]||0)+1;inTotal++;}});
  const rank=o=>Object.keys(o).map(k=>[+k,o[k]]).sort((x,y)=>(y[1]-x[1])||(x[0]-y[0]));
  return {out:rank(out),inn:rank(inn),inside,outTotal,inTotal};
}

function explorerLink(id,view3d){
  if(!CFG.explorerHref)return null;
  const a=mk("a",null,view3d?"Open in Force Graph 3D":"Open in Force Graph");
  a.href=CFG.explorerHref+"#node="+encodeURIComponent(id)+(view3d?"&view=3d":"");
  a.title="Jump to this file in the force-graph explorer";
  return a;
}
const DEFINDEX={};NODES.forEach((n,i)=>{(n.syms||[]).forEach(s=>{if(!s.n)return;(DEFINDEX[s.n]=DEFINDEX[s.n]||[]).push({i,file:n.f,line:s.l,kind:s.k,sig:s.s||"",doc:s.d||""});});});
const SRC_KW="break|case|catch|class|const|continue|def|delete|do|elif|else|enum|except|export|extends|finally|fn|for|from|function|if|impl|import|in|interface|let|match|mut|new|pass|pub|raise|record|return|self|static|struct|trait|try|type|typeof|var|void|while|with|yield|None|True|False|null|true|false|this|super|async|await|switch|default|namespace|using|public|private|protected|package";
const SRC_RE=new RegExp("(/\\*[\\s\\S]*?\\*/|//[^\\n]*|#[^\\n]*)|(\"(?:[^\"\\\\\\n]|\\\\.)*\"|'(?:[^'\\\\\\n]|\\\\.)*'|`(?:[^`\\\\]|\\\\.)*`)|\\b(\\d+(?:\\.\\d+)?)\\b|\\b("+SRC_KW+")\\b|\\b([A-Za-z_][A-Za-z0-9_]*)(?=\\s*\\()|\\b([A-Za-z_][A-Za-z0-9_]*)","g");
const SRC={open:false,file:-1,lines:[],job:0};
function closeSource(){SRC.open=false;SRC.job++;$("src-viewer").classList.remove("open");$("src-scrim").classList.remove("open");$("src-viewer").setAttribute("aria-hidden","true");$("src-tip").style.display="none";}
function openSource(i,opts){
  opts=opts||{};
  if(i<0||!NODES[i])return;
  if(!CFG.srcEnabled)return;
  const n=NODES[i],text=n.src||"";
  SRC.open=true;SRC.file=i;SRC.job++;
  const my=SRC.job;
  $("src-viewer").classList.add("open");$("src-scrim").classList.add("open");$("src-viewer").setAttribute("aria-hidden","false");
  $("src-title").textContent=n.f;$("src-lang").textContent=n.lg||"?";
  const body=$("src-body");body.textContent="";
  if(!text){
    if(!CFG.srcEnabled){$("src-meta").textContent=n.f+" · source viewer disabled (privacy mode or SOURCEVIEW_ENABLED off)";return;}
    const why=n.src_why||"";
    if(why==="budget"){$("src-meta").textContent=n.f+" · cut by SOURCEVIEW budgets (raise [maps] sourceview_max_files / sourceview_max_total_chars in readmenator.toml, or in the Config modal, and rebuild)";return;}
    if(why==="empty"){$("src-meta").textContent=n.f+" · file is empty";return;}
    const stale=()=>{if(my===SRC.job&&SRC.open)$("src-meta").textContent=n.f+" · no embedded source (file added or changed after the last build; rebuild: readmenator . --rebuild, republish Pages with readmenator . pages)";};
    if(CFG.srcLive&&location.protocol.indexOf("http")===0&&typeof fetch==="function"){
      $("src-meta").textContent=n.f+" · loading live source…";
      fetch("api/source?file="+encodeURIComponent(n.f)).then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json();}).then(d=>{
        if(my!==SRC.job||!SRC.open)return;
        if(d&&d.text){n.src=d.text;n.src_lines=d.lines||d.text.split("\n").length;n.src_cut=d.truncated?1:0;n.src_why="";openSource(i,opts);return;}
        stale();
      }).catch(stale);
      return;
    }
    stale();return;
  }
  SRC.lines=text.split("\n");
  const total=SRC.lines.length,shown=n.src_lines||total;
  $("src-meta").textContent=n.f+" · "+shown+" lines"+(n.src_cut?" · truncated":"")+" · loading…";
  const chunk=Math.max(50,CFG.srcChunk||300);
  let at=0;
  const step=()=>{
    if(my!==SRC.job||!SRC.open)return;
    const frag=document.createDocumentFragment();
    const end=Math.min(total,at+chunk);
    for(let k=at;k<end;k++)frag.appendChild(srcLine(SRC.lines[k],k+1));
    body.appendChild(frag);
    at=end;
    $("src-meta").textContent=n.f+" · "+shown+" lines"+(n.src_cut?" · truncated":"")+" · "+Math.min(at,total)+"/"+total;
    if(at<total){requestAnimationFrame(step);return;}
    $("src-meta").textContent=n.f+" · "+shown+" lines"+(n.src_cut?" · truncated":"")+" · "+Object.keys(DEFINDEX).length+" known symbols";
    if(opts.line)revealLine(opts.line);
  };
  requestAnimationFrame(step);
  if(!reduce)$("src-close").focus({preventScroll:true});
}
function srcLine(text,lineno){
  const row=document.createElement("div");row.className="src-line";row.id="srcl-"+lineno;
  const no=document.createElement("span");no.className="src-no";no.textContent=String(lineno);row.appendChild(no);
  const code=document.createElement("span");code.className="src-code";
  SRC_RE.lastIndex=0;let last=0,m;
  const push=t=>{if(t)code.appendChild(document.createTextNode(t));};
  while((m=SRC_RE.exec(text))){
    if(m.index>last)push(text.slice(last,m.index));
    const tok=m[0];
    if(m[1]){const s=document.createElement("span");s.className="tok-cm";s.textContent=tok;code.appendChild(s);}
    else if(m[2]){const s=document.createElement("span");s.className="tok-str";s.textContent=tok;code.appendChild(s);}
    else if(m[3]){const s=document.createElement("span");s.className="tok-num";s.textContent=tok;code.appendChild(s);}
    else if(m[4]){const s=document.createElement("span");s.className="tok-kw";s.textContent=tok;code.appendChild(s);}
    else if(m[5]){const s=document.createElement("span");s.className="tok-fn";s.textContent=tok;code.appendChild(s);}
    else{const name=m[6]||tok;if(DEFINDEX[name]){const s=document.createElement("span");s.className="tok-sym";s.textContent=name;s.dataset.sym=name;s.title=name+" · Ctrl+Click to jump";code.appendChild(s);}else push(tok);}
    last=m.index+tok.length;
    if(!tok.length)SRC_RE.lastIndex++;
  }
  if(last<text.length)push(text.slice(last));
  if(!code.childNodes.length)code.appendChild(document.createTextNode(text||" "));
  row.appendChild(code);return row;
}
function revealLine(lineno){const el=document.getElementById("srcl-"+lineno);if(!el)return;document.querySelectorAll(".src-line.hl").forEach(e=>e.classList.remove("hl"));el.classList.add("hl");el.scrollIntoView({block:"center"});}
function srcHover(name,cx,cy){
  const tip=$("src-tip"),defs=DEFINDEX[name]||[];
  if(!defs.length){tip.style.display="none";return;}
  tip.textContent="";
  const first=defs[0];
  const head=document.createElement("div");head.appendChild(mk("b",null,name));head.appendChild(mk("span","m","  "+first.kind+" · L"+first.line));tip.appendChild(head);
  tip.appendChild(mk("div","m",first.file));
  if(first.sig)tip.appendChild(mk("code",null,clip(first.sig,220)));
  if(first.doc)tip.appendChild(mk("div",null,clip(first.doc,220)));
  if(defs.length>1)tip.appendChild(mk("div","m","+"+(defs.length-1)+" more · Ctrl+Click follows the first"));
  else tip.appendChild(mk("div","m","Ctrl+Click to jump to L"+first.line));
  tip.style.display="block";
  const w=tip.offsetWidth,h=tip.offsetHeight;
  tip.style.left=Math.max(8,Math.min(window.innerWidth-w-8,cx+14))+"px";
  tip.style.top=Math.max(8,Math.min(window.innerHeight-h-8,cy+14))+"px";
}
function srcFollow(name,fromI){
  const defs=DEFINDEX[name]||[];
  if(!defs.length)return;
  const same=defs.find(d=>d.i===fromI);
  if(same&&SRC.file===fromI){revealLine(same.line);return;}
  const target=same||defs[0];
  if(target.i!==SRC.file)openSource(target.i,{line:target.line});
  else revealLine(target.line);
  focusNode(target.i);
}
function nodeButton(i,extra){
  const b=mk("button","nb");const dot=mk("i");dot.style.background=colorOf(i);
  b.append(dot,mk("span",null,NODES[i].l),mk("em",null,extra!=null?extra:GROUPS[NODES[i].g].l));
  b.title=NODES[i].f;b.addEventListener("click",()=>focusNode(i));return b;
}
function groupButton(g,count){
  const b=mk("button","nb");const dot=mk("i");dot.style.background=GROUPS[g].c;
  b.append(dot,mk("span",null,GROUPS[g].l),mk("em",null,String(count)));
  b.addEventListener("click",()=>focusGroup(g));return b;
}
function listInto(panel,title,cls,items,render){
  const sec=mk("div","sec");sec.append(mk("span",cls,title),mk("span",null,String(items.length)));panel.append(sec);
  const list=mk("div","list");
  items.slice(0,CFG.listMax).forEach(it=>list.append(render(it)));
  if(items.length>CFG.listMax)list.append(mk("div","more","+"+(items.length-CFG.listMax)+" more"));
  if(!items.length)list.append(mk("div","more","none"));
  panel.append(list);
}
function renderPanel(){
  const panel=$("panel");panel.textContent="";
  if(S.focus>=0){
    const i=S.focus,n=NODES[i];
    const head=mk("div","p-head");const type=mk("div","type");const dot=mk("i");dot.style.background=colorOf(i);type.append(dot,"file");
    head.append(type,mk("h2",null,n.l),mk("div","path",n.f));
    const badges=mk("div","badges");const gb=mk("button","badge",GROUPS[n.g].l);gb.title="Focus this community";gb.addEventListener("click",()=>focusGroup(n.g));
    badges.append(gb,mk("span","badge",n.ly),mk("span","badge",n.lg));if(n.fd)badges.append(mk("span","badge",n.fd+" findings"));
    head.append(badges);panel.append(head);
    const m=mk("div","metrics");[["#"+n.rp,"pagerank"],[OUT[i].length,"imports"],[INN[i].length,"used by"]].forEach(([v,l])=>{const c=mk("div","metric");c.append(mk("b",null,v),mk("span",null,l));m.append(c);});panel.append(m);
    if(n.d)panel.append(mk("div","doc",n.d));
    if(CFG.srcEnabled){const va=mk("div","actions");const vb=mk("button",null,"View");vb.className="btn-view";vb.title="Read this file with syntax colors ( S )";vb.addEventListener("click",()=>openSource(i,{}));va.append(vb);va.append(mk("span","badge",n.src_lines?n.src_lines+" lines":"no embedded text"));panel.append(va);}
    if((n.syms||[]).length){const sec=mk("div","sec");sec.append(mk("span",null,"Symbols"),mk("span",null,String(n.syms.length)));panel.append(sec);const list=mk("div","list");n.syms.slice(0,CFG.listMax).forEach(s=>{const b=mk("button","nb");b.append(mk("span",null,s.k+" "+s.n),mk("em",null,"L"+s.l));b.title=(s.s||"")+(s.d?" · "+s.d:"");b.addEventListener("click",()=>openSource(i,{line:s.l}));list.append(b);});panel.append(list);}
    const act=mk("div","actions");const l1=explorerLink(n.id,false),l2=explorerLink(n.id,true);if(l1)act.append(l1);if(l2)act.append(l2);if(act.childNodes.length)panel.append(act);
    const outs=OUT[i].map(k=>EDGES[k][1]).sort((a,b)=>NODES[b].r-NODES[a].r);
    const ins=INN[i].map(k=>EDGES[k][0]).sort((a,b)=>NODES[b].r-NODES[a].r);
    listInto(panel,"Imports","o",outs,j=>nodeButton(j));
    listInto(panel,"Imported by","i",ins,j=>nodeButton(j));
    return;
  }
  if(S.group>=0){
    const g=S.group,gr=GROUPS[g],f=flowsOf(g);
    const head=mk("div","p-head");const type=mk("div","type");const dot=mk("i");dot.style.background=gr.c;type.append(dot,"community");
    head.append(type,mk("h2",null,gr.l),mk("div","path",gr.n+" files"));panel.append(head);
    const total=f.inside+f.outTotal+f.inTotal;
    const m=mk("div","metrics");[[f.inside,"inside"],[f.outTotal,"out"],[f.inTotal,"in"]].forEach(([v,l])=>{const c=mk("div","metric");c.append(mk("b",null,v),mk("span",null,l));m.append(c);});panel.append(m);
    panel.append(mk("div","doc","Cohesion "+(total?Math.round(100*f.inside/total):0)+"%: share of this community's wires that stay inside it. Cyan wires leave it, pink wires arrive."));
    listInto(panel,"Imports from","o",f.out.slice(0,CFG.flowTopN),([h,c])=>groupButton(h,c));
    listInto(panel,"Imported by","i",f.inn.slice(0,CFG.flowTopN),([h,c])=>groupButton(h,c));
    const members=NODES.map((n,i)=>i).filter(i=>NODES[i].g===g).sort((a,b)=>NODES[b].r-NODES[a].r);
    listInto(panel,"Files by pagerank",null,members,j=>nodeButton(j,"#"+NODES[j].rp));
    return;
  }
  const intro=mk("div","intro");
  intro.append(mk("h2",null,"Hierarchical edge bundling"));
  intro.append(mk("p",null,"Every file sits on the rim, grouped into its community arc. Every resolved import is drawn as a curve routed through the community tree: wires that leave a community travel together, so thick bundles are the real seams between subsystems."));
  intro.append(mk("p",null,"Hover a file to light its wires: cyan is what it imports, pink is what imports it. Click to pin it, click an arc or a legend row to focus a community. Beta 0 draws straight chords; 1 bundles fully. The sphere puts every community on its own cap of a globe."));
  panel.append(intro);
  const flows={};EDGES.forEach(e=>{const a=NODES[e[0]].g,b=NODES[e[1]].g;if(a!==b){const k=a+">"+b;flows[k]=(flows[k]||0)+1;}});
  const top=Object.keys(flows).map(k=>[k,flows[k]]).sort((x,y)=>(y[1]-x[1])||(x[0]<y[0]?-1:1)).slice(0,CFG.flowTopN);
  const sec=mk("div","sec");sec.append(mk("span",null,"Thickest seams"),mk("span",null,String(top.length)));panel.append(sec);
  const list=mk("div","list");const peak=top.length?top[0][1]:1;
  top.forEach(([k,c])=>{const [a,b]=k.split(">").map(Number);const btn=mk("button","nb");const dot=mk("i");dot.style.background=GROUPS[a].c;btn.append(dot,mk("span",null,clip(GROUPS[a].l,16)+" → "+clip(GROUPS[b].l,16)),mk("em",null,String(c)));btn.addEventListener("click",()=>focusGroup(a));list.append(btn);const bar=mk("div","bar");const fill=mk("i");fill.style.width=(100*c/peak)+"%";fill.style.background=GROUPS[a].c;bar.append(fill);list.append(bar);});
  if(!top.length)list.append(mk("div","more","no imports cross communities"));
  panel.append(list);
}
function renderLegend(){
  const body=$("lgbody");body.textContent="";
  const titles={community:"Communities",layer:"Layers",language:"Languages"};$("lgtitle").textContent=titles[S.color];
  if(S.color==="community"){GROUPS.forEach((g,i)=>{const b=mk("button","key");const dot=mk("i");dot.style.background=g.c;dot.style.color=g.c;b.append(dot,mk("span",null,g.l),mk("em",null,String(g.n)));b.setAttribute("aria-pressed",String(S.group===i));b.addEventListener("click",()=>focusGroup(S.group===i?-1:i));body.append(b);});return;}
  const counts={};NODES.forEach((n,i)=>{const k=keyOf(i);counts[k]=(counts[k]||0)+1;});
  const palette=CFG.groupColors[S.color]||{};
  Object.keys(counts).sort((a,b)=>(counts[b]-counts[a])||(a<b?-1:1)).forEach(k=>{const b=mk("button","key");const dot=mk("i");dot.style.background=palette[k]||ink().muted;dot.style.color=palette[k]||ink().muted;b.append(dot,mk("span",null,k),mk("em",null,String(counts[k])));b.setAttribute("aria-pressed",String(S.key===k));b.addEventListener("click",()=>{S.key=S.key===k?null:k;S.focus=-1;S.group=-1;sync();});body.append(b);});
}

function focusNode(i){S.focus=i;S.group=-1;S.key=null;S.focusAt=performance.now();if(S.view==="3d"&&i>=0)aimAt(NODES[i].p);sync();}
function focusGroup(g){S.group=g;S.focus=-1;S.key=null;S.focusAt=performance.now();if(S.view==="3d"&&g>=0)aimAt(GROUPS[g].u);sync();}
let aim=null;
function facing(p){return {yaw:Math.PI-Math.atan2(p[0],p[2]),pitch:Math.max(-1.2,Math.min(1.2,-Math.asin(Math.max(-1,Math.min(1,p[1])))))};}
function aimAt(p){const f=facing(p);S.rotate=false;if(reduce){S.yaw=f.yaw;S.pitch=f.pitch;return;}aim={yaw:f.yaw,pitch:f.pitch,t0:performance.now(),y0:S.yaw,p0:S.pitch};}
function setView(v){S.view=v==="3d"?"3d":"2d";S.panX=S.panY=0;S.zoom=1;resize();sync();}
function setColor(c){if(!["community","layer","language"].includes(c))return;S.color=c;S.key=null;sync();}
function setDir(d){if(!["both","out","in"].includes(d))return;S.dir=d;sync();}
function setBeta(b){S.beta=Math.max(0,Math.min(1,+b||0));$("beta").value=String(S.beta);$("betav").textContent=S.beta.toFixed(2);buildCurves();sync();}
function sync(){
  document.querySelectorAll("[data-view]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.view===S.view)));
  document.querySelectorAll("[data-color]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.color===S.color)));
  document.querySelectorAll("[data-dir]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.dir===S.dir)));
  $("cross").setAttribute("aria-pressed",String(S.cross));$("rotate").setAttribute("aria-pressed",String(S.rotate));$("rotate").hidden=S.view!=="3d";
  $("betav").textContent=S.beta.toFixed(2);
  renderPanel();renderLegend();writeHash();draw(performance.now());
}
function writeHash(){
  const p=new URLSearchParams();
  if(S.view==="3d")p.set("view","3d");
  if(S.focus>=0)p.set("node",NODES[S.focus].id);
  if(S.group>=0)p.set("group",GROUPS[S.group].k);
  if(Math.abs(S.beta-CFG.beta)>1e-9)p.set("beta",S.beta.toFixed(2));
  if(S.color!=="community")p.set("color",S.color);
  if(S.dir!=="both")p.set("dir",S.dir);
  if(S.cross)p.set("cross","1");
  try{history.replaceState(null,"","#"+p.toString());}catch(e){}
}
function readHash(){
  let p;try{p=new URLSearchParams((location.hash||"").slice(1));}catch(e){return;}
  if(p.get("view")==="3d"||p.get("view")==="2d")S.view=p.get("view");
  const b=parseFloat(p.get("beta"));if(!isNaN(b))S.beta=Math.max(0,Math.min(1,b));
  const c=p.get("color");if(["community","layer","language"].includes(c))S.color=c;
  const d=p.get("dir");if(["both","out","in"].includes(d))S.dir=d;
  S.cross=p.get("cross")==="1";
  const n=p.get("node");if(n!=null&&byId[n]!=null)S.focus=byId[n];
  const g=p.get("group");if(g!=null&&groupByKey[g]!=null&&S.focus<0)S.group=groupByKey[g];
}

let drag=null,last=performance.now();
stage.addEventListener("pointerdown",ev=>{if(ev.target!==canvas)return;drag={x:ev.clientX,y:ev.clientY,moved:false,yaw:S.yaw,pitch:S.pitch,px:S.panX,py:S.panY};stage.setPointerCapture(ev.pointerId);});
stage.addEventListener("pointermove",ev=>{
  const r=stage.getBoundingClientRect(),x=ev.clientX-r.left,y=ev.clientY-r.top;
  if(drag){
    const dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;
    if(!drag.moved&&Math.hypot(dx,dy)>CFG.dragPx){drag.moved=true;stage.classList.add("dragging");aim=null;}
    if(drag.moved){if(S.view==="3d"){S.yaw=drag.yaw+dx*0.008;S.pitch=Math.max(-1.4,Math.min(1.4,drag.pitch+dy*0.008));}else{S.panX=drag.px+dx;S.panY=drag.py+dy;}$("tip").style.display="none";draw(performance.now());return;}
  }
  const i=hitNode(x,y),g=i<0?hitGroup(x,y):-1;
  if(i!==S.hover||g!==S.hoverGroup){S.hover=i;S.hoverGroup=g;draw(performance.now());}
  stage.classList.toggle("pointing",i>=0||g>=0);
  tipFor(ev.clientX,ev.clientY,i,g);
});
stage.addEventListener("pointerup",ev=>{
  const was=drag;drag=null;stage.classList.remove("dragging");
  if(was&&!was.moved){const r=stage.getBoundingClientRect(),x=ev.clientX-r.left,y=ev.clientY-r.top;const i=hitNode(x,y);if(i>=0){focusNode(i);return;}const g=hitGroup(x,y);if(g>=0){focusGroup(g);return;}if(S.focus>=0||S.group>=0||S.key!=null){S.focus=-1;S.group=-1;S.key=null;sync();}}
});
stage.addEventListener("pointerleave",()=>{S.hover=-1;S.hoverGroup=-1;$("tip").style.display="none";draw(performance.now());});
stage.addEventListener("wheel",ev=>{ev.preventDefault();S.zoom=Math.max(0.4,Math.min(6,S.zoom*Math.exp(-ev.deltaY*0.0015)));draw(performance.now());},{passive:false});
stage.addEventListener("dblclick",()=>{S.zoom=1;S.panX=S.panY=0;S.yaw=0.7;S.pitch=-0.32;S.focus=-1;S.group=-1;S.key=null;sync();});
document.querySelectorAll("[data-view]").forEach(b=>b.addEventListener("click",()=>setView(b.dataset.view)));
document.querySelectorAll("[data-color]").forEach(b=>b.addEventListener("click",()=>setColor(b.dataset.color)));
document.querySelectorAll("[data-dir]").forEach(b=>b.addEventListener("click",()=>setDir(b.dataset.dir)));
$("beta").addEventListener("input",ev=>setBeta(ev.target.value));
$("cross").addEventListener("click",()=>{S.cross=!S.cross;sync();});
$("rotate").addEventListener("click",()=>{S.rotate=!S.rotate;aim=null;sync();});
$("reset").addEventListener("click",()=>{S.zoom=1;S.panX=S.panY=0;S.yaw=0.7;S.pitch=-0.32;S.focus=-1;S.group=-1;S.key=null;S.cross=false;S.dir="both";setBeta(CFG.beta);});
$("png").addEventListener("click",()=>{try{const a=document.createElement("a");a.download="graph-bundle-"+S.view+".png";a.href=canvas.toDataURL("image/png");a.click();}catch(e){}});
$("theme").addEventListener("click",()=>{const root=document.documentElement,next=root.getAttribute("data-theme")==="light"?"dark":"light";root.setAttribute("data-theme",next);INK=null;try{localStorage.setItem("readmenator-theme",next);}catch(e){}renderLegend();draw(performance.now());});
$("lgtoggle").addEventListener("click",()=>{const l=$("legend");l.classList.toggle("collapsed");$("lgtoggle").textContent=l.classList.contains("collapsed")?"+":"-";});
const q=$("q"),results=$("results");
function search(text){
  results.textContent="";const t=text.trim().toLowerCase();if(!t){results.classList.remove("open");return [];}
  const hits=NODES.map((n,i)=>i).filter(i=>NODES[i].f.toLowerCase().includes(t)).sort((a,b)=>((NODES[b].l.toLowerCase().startsWith(t))-(NODES[a].l.toLowerCase().startsWith(t)))||(NODES[b].r-NODES[a].r)).slice(0,CFG.searchResults);
  hits.forEach(i=>{const b=mk("button","result");const dot=mk("i");dot.style.background=colorOf(i);b.append(dot,mk("span",null,NODES[i].l),mk("em",null,NODES[i].f));b.addEventListener("click",()=>{focusNode(i);results.classList.remove("open");q.blur();});results.append(b);});
  results.classList.toggle("open",hits.length>0);return hits;
}
q.addEventListener("input",()=>search(q.value));
q.addEventListener("keydown",ev=>{if(ev.key==="Enter"){const h=search(q.value);if(h.length){focusNode(h[0]);results.classList.remove("open");q.blur();}}else if(ev.key==="Escape"){q.value="";search("");q.blur();}});
document.addEventListener("keydown",ev=>{
  if(ev.target===q){if(ev.key!=="Escape")return;}
  if(ev.ctrlKey||ev.metaKey||ev.altKey)return;
  const k=ev.key;
  if(k==="/"){ev.preventDefault();q.focus();}
  else if(k==="Escape"){if(SRC.open)closeSource();else{S.focus=-1;S.group=-1;S.key=null;sync();}}
  else if(k==="s"||k==="S"){if(S.focus>=0&&!SRC.open)openSource(S.focus,{});}
  else if(k==="2")setView("2d");else if(k==="3")setView("3d");
  else if(k==="r"&&S.view==="3d"){S.rotate=!S.rotate;aim=null;sync();}
  else if(k==="c"){const modes=["community","layer","language"];setColor(modes[(modes.indexOf(S.color)+1)%modes.length]);}
  else if(k==="x"){S.cross=!S.cross;sync();}
  else if(k==="["||k==="]")setBeta(S.beta+(k==="]"?0.05:-0.05));
});
function frame(now){
  const dt=Math.min(0.1,(now-last)/1000);last=now;let busy=false;
  if(S.reveal<1){if(!S.revealStart)S.revealStart=now;const u=Math.min(1,(now-S.revealStart)/Math.max(1,CFG.revealMs));S.reveal=u*u*(3-2*u);busy=true;}
  if(S.view==="3d"&&aim){const u=Math.min(1,(now-aim.t0)/Math.max(1,CFG.flyMs)),e=u<0.5?2*u*u:1-Math.pow(-2*u+2,2)/2;let dy=Math.atan2(Math.sin(aim.yaw-aim.y0),Math.cos(aim.yaw-aim.y0));S.yaw=aim.y0+dy*e;S.pitch=aim.p0+(aim.pitch-aim.p0)*e;if(u>=1)aim=null;busy=true;}
  else if(S.view==="3d"&&S.rotate&&!drag){S.yaw+=dt*CFG.rotateSpeed*Math.PI*2/6;busy=true;}
  if(!reduce&&CFG.particles>0&&focusState())busy=true;
  if(!reduce&&(CFG.ambientParticles>0||CFG.glow))busy=true;
  if(busy)draw(now);
  requestAnimationFrame(frame);
}
try{const saved=localStorage.getItem("readmenator-theme");if(saved==="light"||saved==="dark")document.documentElement.setAttribute("data-theme",saved);}catch(e){}
readHash();
if(S.view==="3d"){const p=S.focus>=0?NODES[S.focus].p:S.group>=0?GROUPS[S.group].u:null;if(p){const f=facing(p);S.yaw=f.yaw;S.pitch=f.pitch;S.rotate=false;}}
$("beta").value=String(S.beta);
buildCurves();
if(typeof ResizeObserver!=="undefined")new ResizeObserver(()=>resize()).observe(stage);
window.addEventListener("resize",resize);
resize();sync();
setTimeout(()=>{if(S.reveal<1){S.reveal=1;draw(performance.now());}},CFG.revealMs+250);
$("src-close").addEventListener("click",closeSource);
$("src-scrim").addEventListener("click",closeSource);
$("src-body").addEventListener("mousemove",ev=>{const t=ev.target.closest?ev.target.closest(".tok-sym"):null;if(t&&t.dataset.sym)srcHover(t.dataset.sym,ev.clientX,ev.clientY);else $("src-tip").style.display="none";});
$("src-body").addEventListener("mouseleave",()=>{$("src-tip").style.display="none";});
$("src-body").addEventListener("click",ev=>{const t=ev.target.closest?ev.target.closest(".tok-sym"):null;if(!t)return;if(ev.ctrlKey||ev.metaKey){ev.preventDefault();srcFollow(t.dataset.sym,SRC.file);}else srcHover(t.dataset.sym,ev.clientX,ev.clientY);});
window.__RM_VIEWER__={theme:CFG.theme||"dark",preset:"classic",motion_enabled:!reduce,mode:CFG.mode||"2d",label_top_n:CFG.labelTopN||24,label_zoom:1.6,charge:-300,link_distance:120,link_strength:0.3,hulls_enabled:true,particles:CFG.particles||0,bundle_beta:CFG.beta||0.85,html_style:"dark"};
try{var __rmStored=localStorage.getItem("readmenator.viewer.v1");if(__rmStored){var __rmP=JSON.parse(__rmStored);if(__rmP.bundle_beta!=null)setBeta(Number(__rmP.bundle_beta));if(__rmP.theme)document.documentElement.setAttribute("data-theme",__rmP.theme);}}catch(__rmE){}
window.ReadmenatorViewerApply=function(patch){
  patch=patch||{};const handled=[];
  if(patch.bundle_beta!=null){setBeta(Number(patch.bundle_beta));handled.push("bundle_beta");}
  if(patch.particles!=null){CFG.particles=Math.max(0,Math.round(Number(patch.particles)));handled.push("particles");}
  if(patch.motion_enabled!=null){
    reduce=mediaReduce||patch.motion_enabled===false;
    if(reduce)S.rotate=false;
    handled.push("motion_enabled");
  }
  if(patch.label_top_n!=null){
    try{
      topSet.clear();
      byRank.slice(0,Math.max(0,Math.round(Number(patch.label_top_n)))).forEach(i=>topSet.add(i));
    }catch(e){}
    handled.push("label_top_n");
  }
  if(patch.theme||patch.html_style||patch.accent||patch.accent2){
    INK=null;
    try{renderLegend();draw(performance.now());}catch(e){}
    ["theme","html_style","accent","accent2"].forEach(k=>{if(k in patch&&handled.indexOf(k)<0)handled.push(k);});
  }
  return handled;
};
window.ReadmenatorBundles=Object.freeze({state:S,focusNode,focusGroup,setView,setBeta,setColor,setDir,openSource,closeSource});
requestAnimationFrame(frame);
},readmenatorPayloadError);
</script>
<script>__VIEWER_JS__</script>
</body>
</html>
"""
