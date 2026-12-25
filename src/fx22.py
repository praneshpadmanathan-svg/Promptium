# Batch 22: 21 new effects, 7 each in Navigation & Menus, Page Transitions and
# Forms & Inputs. All original work: no brands, no external libraries, no network
# requests and no photos (every image is painted with gradients, SVG or canvas).
# Every interactive demo runs an auto-demo that stops for good on the first real input.
import json
from fx1 import fx, FX
from fx8 import page

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif"
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
EZ = "cubic-bezier(.16,1,.3,1)"
EZ2 = "cubic-bezier(.76,0,.24,1)"

BASE = ("*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}"
        "button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}"
        ".sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}")

PRE = r'''const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
'''

SCROLLABLE = "html,body{overflow-y:auto!important;overflow-x:hidden!important;height:auto!important}"
AUTOSCROLL = r'''(function(){let dir=1,v=0;function as(){if(!LIVE||RM)return;if(!document.hidden){v=lerp(v,dir*2.2,.04);scrollBy(0,v);const mx=document.documentElement.scrollHeight-innerHeight;if(scrollY>=mx-2&&dir>0)dir=-1;else if(scrollY<=0&&dir<0)dir=1}requestAnimationFrame(as)}requestAnimationFrame(as)})();'''

# Film grain overlay (inline SVG noise, no network)
GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")


def D(slug, name, cat, summary, tags, params, style, html, js="", bg="#0c0c0e", fg="#ece8e1", center=True, font=SANS):
    st = (BASE + "body{background:" + bg + ";color:" + fg + ";font-family:" + font + ";-webkit-font-smoothing:antialiased;margin:0}"
          + ("body{display:grid;place-items:center}" if center else "") + style)
    fx(slug, name, cat, summary, tags, params, page(st, html, (PRE + js.strip()) if js else ""))


NAV = "Navigation & Menus"
PT = "Page Transitions"
FORM = "Forms & Inputs"

# Generated artwork used across the batch: five compositions painted with gradients.
ARTV = (".v0{background:radial-gradient(circle at 66% 30%,var(--c) 0 9%,transparent 9.5%),radial-gradient(130% 55% at 18% 100%,var(--b) 0 49.5%,transparent 50%),radial-gradient(110% 46% at 88% 100%,#0000002e 0 49.5%,transparent 50%),linear-gradient(180deg,var(--a),var(--c))}"
        ".v1{background:repeating-linear-gradient(180deg,transparent 0 17px,#0000000f 17px 18px),radial-gradient(46% 34% at 50% 58%,var(--b) 0 99%,transparent 100%),linear-gradient(var(--c),var(--a))}"
        ".v2{background:radial-gradient(22% 15% at 50% 42%,var(--c) 99%,transparent 100%),linear-gradient(var(--c),var(--c)) 50% 100%/44% 58% no-repeat,linear-gradient(160deg,var(--a),var(--b))}"
        ".v3{background:radial-gradient(circle at 50% 56%,var(--c) 0 11%,var(--b) 11.5% 21%,var(--a) 21.5% 29%,var(--b) 29.5% 33%,transparent 33.5%),linear-gradient(200deg,var(--a),var(--c))}"
        ".v4{background:linear-gradient(112deg,transparent 0 40%,#ffffff5c 40% 53%,transparent 53.5%),linear-gradient(var(--c),var(--c)) 0 62%/100% 2px no-repeat,linear-gradient(180deg,var(--b) 0 62%,var(--a) 62%)}")
PRJ = [("Saltmarsh Pavilion", "Architecture", "2026", "v0", "#ecd9bd", "#a6532f", "#f7efe2"),
       ("Field Notes", "Editorial", "2025", "v1", "#d4dccf", "#36533f", "#eef2e9"),
       ("Low Tide Hotel", "Interiors", "2025", "v2", "#d8d2e8", "#4a4272", "#f3f0f8"),
       ("Kiln and Ash", "Identity", "2024", "v3", "#f0d3c3", "#86372a", "#fbf2ea"),
       ("North Light", "Photography", "2023", "v4", "#cfdbe6", "#2d4a69", "#eef4f9")]


def art(k, cls=""):
    t, _d, _y, v, a, b, c = PRJ[k]
    return f'<i class="{v} {cls}" style="--a:{a};--b:{b};--c:{c}"></i>'


# ============================================================================ NAVIGATION & MENUS
D("nav-cursor-preview-index", "Cursor Preview Index", NAV,
  "A typographic project index where hovering a title dims the rest and a framed artwork follows the cursor, tilting with its speed and wiping up to the next piece as you move between rows.",
  ["navigation", "index", "hover-preview", "editorial", "portfolio"],
  [("PRJ", "titles, discipline, year and artwork colours"), ("follow (0.12)", "how quickly the preview chases the cursor"), ("tilt (0.06, max 10deg)", "rotation from cursor speed"), ("wipe (.75s)", "clip-path reveal between artworks")],
  ARTV + ".ix{position:fixed;inset:0;display:flex;flex-direction:column;justify-content:center;padding:4vh 6vw}"
  ".hd{display:flex;justify-content:space-between;gap:12px;font:500 11px/1.4 " + MONO + ";letter-spacing:.14em;text-transform:uppercase;color:#6d665c;padding-bottom:1.6vh;border-bottom:1px solid #15131026}"
  ".ls{list-style:none;margin:0;padding:0}"
  ".row{display:grid;grid-template-columns:3em 1fr auto;align-items:baseline;gap:2vw;padding:.9vh 0;border-bottom:1px solid #1513101c;color:inherit;text-decoration:none;transition:opacity .6s " + EZ + "}"
  ".tt{font:400 min(7.2vw,9.4vh)/1.06 " + SERIF + ";letter-spacing:-.025em;transition:transform .8s " + EZ + "}"
  ".no,.mt{font:500 11px " + MONO + ";letter-spacing:.08em;color:#7a7268}"
  ".hov .row{opacity:.24}.hov .row.on{opacity:1}.row.on .tt{transform:translateX(1.4vw);font-style:italic}"
  ".row:focus-visible{outline-offset:-2px}"
  ".pv{position:fixed;left:0;top:0;width:min(28vw,250px,36vh);aspect-ratio:4/5;pointer-events:none;z-index:5;opacity:0;transition:opacity .45s}.pv.show{opacity:1}"
  ".sc{position:absolute;inset:0;overflow:hidden;border-radius:3px;transform:scale(.82);transition:transform .7s " + EZ + ";box-shadow:0 30px 60px -24px #3a2a1a66}.pv.show .sc{transform:scale(1)}"
  ".pa{position:absolute;inset:0;clip-path:inset(100% 0 0 0)}.pa.on{clip-path:inset(0);transition:clip-path .75s " + EZ + "}"
  ".pa i{position:absolute;inset:0;transform:scale(1.28);transition:transform 1.2s " + EZ + "}.pa.on i{transform:scale(1)}"
  ".pa::after{content:'';position:absolute;inset:0;background:" + GRAIN + ";opacity:.35;mix-blend-mode:multiply}"
  ".cap{position:absolute;left:10px;bottom:9px;z-index:2;font:500 10px " + MONO + ";letter-spacing:.12em;text-transform:uppercase;color:#fff;mix-blend-mode:difference}"
  "@media (max-width:520px){.mt{display:none}.row{grid-template-columns:2.4em 1fr}}",
  '<main class="ix"><header class="hd"><span>Ostrom Studio</span><span>Selected work 2023&ndash;2026</span></header><ul class="ls">'
  + ''.join(f'<li><a href="#" class="row" data-i="{k}"><span class="no">0{k + 1}</span><span class="tt">{p[0]}</span><span class="mt">{p[1]} &middot; {p[2]}</span></a></li>' for k, p in enumerate(PRJ))
  + '</ul></main><div class="pv" id="pv" aria-hidden="true"><div class="sc">'
  + ''.join(f'<div class="pa">{art(k)}</div>' for k in range(len(PRJ))) + '<span class="cap" id="cap"></span></div></div>',
  r'''const rows=$$('.row'),pv=$('#pv'),A=$$('.pa',pv),cap=$('#cap'),T=''' + json.dumps([p[1] for p in PRJ]) + r''';let act=-1,Z=1,tx=innerWidth*.62,ty=innerHeight/2,x=tx,y=ty,raf=0;
function set(i){if(i===act)return;act=i;document.body.classList.toggle('hov',i>=0);rows.forEach((r,k)=>r.classList.toggle('on',k===i));pv.classList.toggle('show',i>=0);
 if(i>=0){const a=A[i];a.classList.remove('on');void a.offsetWidth;a.style.zIndex=++Z;a.classList.add('on');cap.textContent=T[i]}}
function loop(){raf=requestAnimationFrame(loop);const k=RM?1:.12;x=lerp(x,tx,k);y=lerp(y,ty,k);const r=RM?0:clamp((tx-x)*.06,-10,10);pv.style.transform=`translate3d(${x}px,${y}px,0) translate(-50%,-50%) rotate(${r}deg)`}
loop();document.addEventListener('visibilitychange',()=>{cancelAnimationFrame(raf);if(!document.hidden)loop()});
addEventListener('pointermove',e=>{tx=e.clientX;ty=e.clientY});
rows.forEach((r,k)=>{r.addEventListener('pointerenter',()=>set(k));r.addEventListener('click',e=>e.preventDefault());
 r.addEventListener('focus',()=>{const b=r.getBoundingClientRect();tx=Math.min(innerWidth-pv.offsetWidth*.6,b.left+b.width*.7);ty=b.top+b.height/2;set(k)});
 r.addEventListener('blur',()=>setTimeout(()=>{if(!rows.includes(document.activeElement))set(-1)},0))});
$('.ls').addEventListener('pointerleave',()=>set(-1));
let d=-1;function step(){d=(d+1)%6;if(d===5){set(-1);tx=innerWidth*.85;return}const b=rows[d].getBoundingClientRect();tx=b.left+b.width*(.45+Math.random()*.3);ty=b.top+b.height/2;set(d)}
later(step,500);demo(step,1500);''',
  bg="#efebe4", fg="#151310", center=False)

MAG = ["Index", "Studio", "Work", "Journal", "Contact"]
D("nav-magnetic-indicator-bar", "Magnetic Indicator Bar", NAV,
  "A pill navigation whose items lean toward the cursor like magnets, with a soft hover highlight and a solid active indicator that stretch between items, leading edge first.",
  ["navigation", "magnetic", "indicator", "pill", "spring"],
  [("pull (0.18 / 0.12)", "magnet strength of item and label"), ("lead / trail (0.26 / 0.13)", "edge speeds that make the indicator stretch"), ("--ind", "active indicator colour"), ("1800 (ms)", "auto-demo step")],
  ".wrap{display:grid;justify-items:center;gap:26px;padding:20px}"
  ".mb{position:relative;display:flex;padding:6px;border-radius:999px;background:#17171b;box-shadow:inset 0 0 0 1px #ffffff12,0 24px 60px -30px #000}"
  ".mb button{position:relative;z-index:2;border:0;background:none;border-radius:999px;padding:11px clamp(10px,2.6vw,20px);font-size:clamp(12px,3.4vw,14px);font-weight:500;letter-spacing:.01em;color:#a3a1a8;transition:transform .5s " + EZ + ",color .35s}"
  ".mb button .lb{display:inline-block;transition:transform .5s " + EZ + "}"
  ".mb button[aria-current=page]{color:#111013}.mb button:hover:not([aria-current=page]){color:#f2eee6}.mb button:focus-visible{outline-offset:-2px}"
  ".ind,.hl{position:absolute;left:0;top:6px;bottom:6px;border-radius:999px;pointer-events:none}.ind{z-index:1;background:var(--ind,#efe9dc);box-shadow:0 6px 18px -6px #efe9dc55}"
  ".hl{z-index:0;background:#ffffff0e;opacity:0;transition:opacity .35s}.hv .hl{opacity:1}"
  ".cap{margin:0;display:flex;gap:12px;align-items:baseline;font:500 11px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#6f6d75}"
  "#cap{display:inline-grid;overflow:hidden;font:italic 400 clamp(26px,6vw,48px)/1.15 " + SERIF + ";letter-spacing:-.01em;text-transform:none;color:#ece8e1}#cap i{grid-area:1/1;font-style:inherit}"
  "body{background:radial-gradient(70% 60% at 50% 40%,#1a1a20,#0c0c0e)}",
  '<div class="wrap"><nav class="mb" id="mb" aria-label="Primary"><span class="hl" aria-hidden="true"></span><span class="ind" aria-hidden="true"></span>'
  + ''.join(f'<button type="button"><span class="lb">{t}</span></button>' for t in MAG)
  + '</nav><p class="cap"><span>Now viewing</span><b id="cap" aria-live="polite"></b></p></div>',
  r'''const nav=$('#mb'),B=$$('#mb button'),ind=$('.ind'),hl=$('.hl'),cap=$('#cap');let cur=0,L=0,R=0,tL=0,tR=0,hL=0,hR=0,thL=0,thR=0,raf=0;
const bnd=i=>[B[i].offsetLeft,B[i].offsetLeft+B[i].offsetWidth];
function kick(){if(!raf)raf=requestAnimationFrame(tick)}
function tick(){raf=0;const rt=tR>R+.5||tL>L+.5,a=RM?1:(rt?.26:.13),b=RM?1:(rt?.13:.26);R=lerp(R,tR,a);L=lerp(L,tL,b);
 const hr=thR>hR+.5||thL>hL+.5;hR=lerp(hR,thR,RM?1:(hr?.3:.17));hL=lerp(hL,thL,RM?1:(hr?.17:.3));
 ind.style.transform=`translateX(${L}px)`;ind.style.width=Math.max(0,R-L)+'px';hl.style.transform=`translateX(${hL}px)`;hl.style.width=Math.max(0,hR-hL)+'px';
 if(Math.abs(R-tR)+Math.abs(L-tL)+Math.abs(hR-thR)+Math.abs(hL-thL)>.3)kick()}
function capSet(t){const o=cap.firstElementChild;if(o&&o.textContent===t)return;const n=document.createElement('i');n.textContent=t;cap.appendChild(n);if(RM||!o){if(o)o.remove();return}
 const op={duration:650,easing:'cubic-bezier(.16,1,.3,1)'};n.animate([{transform:'translateY(100%)',opacity:0},{transform:'none',opacity:1}],op);o.animate([{transform:'none',opacity:1},{transform:'translateY(-100%)',opacity:0}],op).onfinish=()=>o.remove()}
function sel(i){cur=i;B.forEach((b,k)=>b.setAttribute('aria-current',k===i?'page':'false'));[tL,tR]=bnd(i);capSet(B[i].textContent);kick()}
B.forEach((b,i)=>{const lb=$('.lb',b);
 b.addEventListener('pointermove',e=>{if(RM)return;const r=b.getBoundingClientRect(),dx=e.clientX-r.left-r.width/2,dy=e.clientY-r.top-r.height/2;b.style.transform=`translate(${dx*.18}px,${dy*.3}px)`;lb.style.transform=`translate(${dx*.12}px,${dy*.2}px)`});
 b.addEventListener('pointerenter',()=>{[thL,thR]=bnd(i);if(!nav.classList.contains('hv')){hL=thL;hR=thR}nav.classList.add('hv');kick()});
 b.addEventListener('pointerleave',()=>{b.style.transform=lb.style.transform=''});
 b.addEventListener('click',()=>sel(i));
 b.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();B[(i+d+B.length)%B.length].focus()}})});
nav.addEventListener('pointerleave',()=>nav.classList.remove('hv'));
addEventListener('resize',()=>{[tL,tR]=bnd(cur);L=tL;R=tR;kick()});
sel(0);L=tL;R=tR;kick();
let dk=0;demo(()=>{dk=(dk+1+Math.floor(Math.random()*2))%B.length;[thL,thR]=bnd(dk);if(!nav.classList.contains('hv')){hL=thL;hR=thR}nav.classList.add('hv');kick();later(()=>{sel(dk);later(()=>nav.classList.remove('hv'),600)},500)},1900);''',
  center=True)

ROLL_FROM, ROLL_TO = "Menu\u00a0", "Close"
D("nav-rolling-label-menu", "Rolling Label Menu", NAV,
  "A studio header whose Menu label rolls letter by letter into Close while an editorial panel drops from the top, its columns drawing rules and lifting their lines in a measured stagger.",
  ["navigation", "menu", "text-roll", "editorial", "fullscreen"],
  [("labels", "Menu / Close, padded to equal length"), ("roll (.55s, 35ms stagger)", "per-letter roll timing"), ("panel (.95s cubic-bezier(.76,0,.24,1))", "drop timing"), ("--d", "per-line delay in the panel")],
  ".tb{position:fixed;top:0;left:0;right:0;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:20px 4vw;color:#ece6da;transition:color .6s .1s}"
  ".open .tb{color:#141210}.wm{font:600 15px " + SANS + ";letter-spacing:-.01em;color:inherit;text-decoration:none}.wm em{font:italic 400 17px " + SERIF + "}"
  ".mbtn{display:flex;align-items:center;gap:12px;border:0;background:none;padding:8px 2px;font:500 13px " + MONO + ";letter-spacing:.14em;text-transform:uppercase}"
  ".rl{display:flex}.ch{display:inline-block;height:1.2em;overflow:hidden;line-height:1.2em}.ch span{display:block;height:1.2em;transition:transform .55s " + EZ2 + " calc(var(--i)*35ms)}.open .ch span{transform:translateY(-100%)}"
  ".ico{position:relative;width:18px;height:10px}.ico i{position:absolute;left:0;right:0;height:1.5px;background:currentColor;transition:transform .6s " + EZ2 + ",top .6s " + EZ2 + "}.ico i:nth-child(1){top:1px}.ico i:nth-child(2){top:7px}"
  ".open .ico i:nth-child(1){top:4px;transform:rotate(45deg)}.open .ico i:nth-child(2){top:4px;transform:rotate(-45deg)}"
  ".pn{position:fixed;inset:0;z-index:4;background:#ece6da;color:#141210;clip-path:inset(0 0 100% 0);transition:clip-path .95s " + EZ2 + ";overflow:hidden}.open .pn{clip-path:inset(0)}"
  ".cols{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:4vw;padding:clamp(64px,15vh,140px) 4vw 4vh;height:100%}"
  ".c{position:relative;padding-top:14px}.c::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:#14121033;transform:scaleX(0);transform-origin:0 50%;transition:transform 1s " + EZ + "}"
  ".open .c::before{transform:none;transition-delay:calc(.35s + var(--d))}"
  ".c small{display:block;font:500 10px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#7b7468;margin-bottom:1.6vh}"
  ".ln{display:block;overflow:hidden}.ln>*{display:inline-block;transform:translateY(108%);transition:transform .5s " + EZ2 + "}.open .ln>*{transform:none;transition:transform 1s " + EZ + " calc(.42s + var(--d))}"
  ".c1 a{font:400 min(7vw,8.6vh)/1.08 " + SERIF + ";letter-spacing:-.025em;color:inherit;text-decoration:none}.c1 a sup{font:500 10px " + MONO + ";letter-spacing:.06em;margin-left:6px;vertical-align:top;color:#7b7468}"
  ".c1 a:hover,.c1 a:focus-visible{font-style:italic}.c2 a,.c3 p{font-size:14px;line-height:1.7;color:inherit;text-decoration:none;margin:0}.c2 a:hover{text-decoration:underline}"
  ".c3 .art{display:block;aspect-ratio:4/3;border-radius:3px;margin-bottom:1.6vh;max-height:26vh;width:100%}" + ARTV +
  ".hero{position:fixed;inset:0;display:flex;align-items:flex-end;padding:0 4vw 8vh}.hero h1{margin:0;font:400 min(10vw,15vh)/.98 " + SERIF + ";letter-spacing:-.035em}.hero em{color:#c8a77a}"
  "@media (max-width:640px){.cols{grid-template-columns:1fr}.c2,.c3{display:none}}",
  '<header class="tb"><a class="wm" href="#">Ostrom <em>Studio</em></a><button class="mbtn" id="mb" aria-expanded="false" aria-controls="pn"><span class="sr">Toggle menu</span><span class="rl" aria-hidden="true">'
  + ''.join(f'<span class="ch" style="--i:{k}"><span>{a}</span><span>{b}</span></span>' for k, (a, b) in enumerate(zip(ROLL_FROM, ROLL_TO)))
  + '</span><span class="ico" aria-hidden="true"><i></i><i></i></span></button></header>'
  '<div class="pn" id="pn" role="dialog" aria-label="Site menu"><div class="cols">'
  '<div class="c c1" style="--d:0ms"><small>Pages</small>'
  + ''.join(f'<span class="ln" style="--d:{k * 60}ms"><a href="#">{t}<sup>{n}</sup></a></span>' for k, (t, n) in enumerate([("Work", "24"), ("Studio", ""), ("Journal", "08"), ("Contact", "")]))
  + '</div><div class="c c2" style="--d:90ms"><small>Elsewhere</small>'
  + ''.join(f'<span class="ln" style="--d:{90 + k * 50}ms"><a href="#">{t}</a></span>' for k, t in enumerate(["Newsletter", "Instagram", "Archive", "Press kit"]))
  + '<small style="margin-top:3vh">Enquiries</small><span class="ln" style="--d:320ms"><a href="#">hello@ostrom.example</a></span></div>'
  '<div class="c c3" style="--d:180ms"><small>Visit</small><span class="ln" style="--d:200ms"><span style="display:block;width:100%">' + art(0, "art") + '</span></span>'
  '<span class="ln" style="--d:260ms"><p>14 Harbour Row, second floor</p></span><span class="ln" style="--d:300ms"><p>Open Tuesday to Friday</p></span></div>'
  '</div></div><main class="hero"><h1>Design that<br><em>takes its time.</em></h1></main>',
  r'''const mb=$('#mb'),pn=$('#pn'),first=$('.c1 a');let open=false;pn.inert=true;
function set(o,user){open=o;document.body.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);pn.inert=!o;if(user){if(o)setTimeout(()=>first.focus({preventScroll:true}),RM?0:520);else mb.focus({preventScroll:true})}}
mb.addEventListener('click',()=>set(!open,!LIVE));
addEventListener('keydown',e=>{if(e.key==='Escape'&&open)set(false,true)});
$$('.pn a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();set(false,true)}));
if(RM)$$('.pn,.ch span,.ln>*,.c').forEach(e=>e.style.transitionDuration='.01s');
later(()=>set(true),700);demo(()=>set(!open),2900);''',
  bg="#121110", fg="#ece6da", center=False)

ESSAY = [("Beginnings", "Every project starts with a walk. Before a single line is drawn we visit the site at three different hours and write down what the light does, where the wind comes from and which sounds stay after dark."),
         ("Materials", "We prefer materials that age in public: lime plaster, untreated oak, brick fired a little too long. They record the hands and weather that touch them, and they forgive the small mistakes that make a room feel lived in."),
         ("Light", "A window is a promise about time. We place openings so the morning reaches the table, the afternoon stays off the screen and the last hour of the day falls somewhere worth sitting."),
         ("Craft", "Drawings are only a proposal. The real decisions happen on site, with the joiner and the mason, in conversations that move a shelf by a hand's width or turn a wall into a bench."),
         ("Endings", "A building is finished when people stop noticing it and start noticing each other. That is the quiet we work toward, and the reason we take the time it takes.")]
D("nav-reading-segments", "Segmented Reading Bar", NAV,
  "A slim header split into one segment per chapter, each filling as you read it, with a rolling chapter label, hover titles and click-to-jump, like a story progress bar for long articles.",
  ["navigation", "progress", "scroll", "article", "chapters"],
  [("ESSAY", "chapter titles and copy"), ("anchor (35% of viewport)", "reading line used for progress"), ("--ac", "fill colour"), ("segment widths", "proportional to chapter length")],
  SCROLLABLE + ".rb{position:fixed;top:0;left:0;right:0;z-index:5;display:flex;align-items:center;gap:18px;padding:14px 5vw;background:#f4f1eadd;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid #1a191614}"
  "#lab{display:inline-grid;overflow:hidden;min-width:9.5em;font:500 11px/1.5 " + MONO + ";letter-spacing:.12em;text-transform:uppercase;color:#3b3934}#lab span{grid-area:1/1;white-space:nowrap}"
  ".sgs{flex:1;display:flex;gap:5px}.sg{position:relative;flex-basis:0;height:16px;border:0;padding:0;background:none}"
  ".sg::before,.sg i{content:'';position:absolute;left:0;right:0;top:6px;height:3px;border-radius:3px}.sg::before{background:#1a19161c}"
  ".sg i{background:var(--ac,#b4532a);transform-origin:0 50%;transform:scaleX(0)}"
  ".sg::after{content:attr(data-t);position:absolute;top:24px;left:50%;transform:translate(-50%,-4px);padding:5px 9px;border-radius:6px;background:#1a1916;color:#f4f1ea;font:500 11px " + SANS + ";white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .25s,transform .35s " + EZ + "}"
  ".sg:hover::after,.sg:focus-visible::after{opacity:1;transform:translate(-50%,0)}.sg:first-child::after{left:0;transform:translateY(-4px)}.sg:first-child:hover::after,.sg:first-child:focus-visible::after{transform:none}"
  ".sg:last-child::after{left:auto;right:0;transform:translateY(-4px)}.sg:last-child:hover::after,.sg:last-child:focus-visible::after{transform:none}"
  "article{max-width:660px;margin:0 auto;padding:110px 6vw 30vh}"
  "article>header h1{font:400 clamp(36px,7vw,72px)/1 " + SERIF + ";letter-spacing:-.03em;margin:0 0 14px}article>header p{font:500 11px " + MONO + ";letter-spacing:.14em;text-transform:uppercase;color:#77736a;margin:0 0 8vh}"
  "section.ch{min-height:80vh;padding-top:4vh}section.ch h2{font:italic 400 clamp(26px,4.4vw,40px)/1.1 " + SERIF + ";margin:0 0 18px}section.ch h2 small{display:block;font:500 11px " + MONO + ";font-style:normal;letter-spacing:.14em;color:#b4532a;margin-bottom:8px}"
  "section.ch p{font:400 17px/1.75 " + SERIF + ";color:#2d2b27;margin:0 0 1.2em}.fig{display:block;height:34vh;min-height:140px;border-radius:3px;margin:28px 0}" + ARTV,
  '<div class="rb"><span id="lab" aria-live="polite"></span><nav class="sgs" aria-label="Chapters">'
  + ''.join(f'<button class="sg" data-t="{t}" aria-label="Jump to {t}"><i></i></button>' for t, _ in ESSAY)
  + '</nav></div><article><header><h1>On making<br>slow things</h1><p>An essay in five parts &middot; 9 min read</p></header>'
  + ''.join(f'<section class="ch" id="c{k}"><h2><small>0{k + 1}</small>{t}</h2><p>{b}</p>' + art(k, "fig") + f'<p>{ESSAY[(k + 2) % 5][1]}</p><p>{ESSAY[(k + 4) % 5][1]}</p></section>' for k, (t, b) in enumerate(ESSAY))
  + '</article>',
  r'''const S=$$('section.ch'),G=$$('.sg'),F=G.map(g=>$('i',g)),lab=$('#lab'),T=''' + json.dumps([t for t, _ in ESSAY]) + r''';let cur=-2,tk=false;
function lay(){const tot=S.reduce((a,s)=>a+s.offsetHeight,0);G.forEach((g,k)=>g.style.flexGrow=S[k].offsetHeight/tot)}
function roll(t){const o=lab.firstElementChild,n=document.createElement('span');n.textContent=t;lab.appendChild(n);if(RM||!o){if(o)o.remove();return}
 const op={duration:600,easing:'cubic-bezier(.16,1,.3,1)'};n.animate([{transform:'translateY(100%)',opacity:0},{transform:'none',opacity:1}],op);o.animate([{transform:'none',opacity:1},{transform:'translateY(-100%)',opacity:0}],op).onfinish=()=>o.remove()}
function upd(){tk=false;const y=scrollY+innerHeight*.35;let c=-1;S.forEach((s,k)=>{const p=clamp((y-s.offsetTop)/s.offsetHeight,0,1);F[k].style.transform=`scaleX(${p})`;if(y>=s.offsetTop)c=k});
 if(c!==cur){cur=c;G.forEach((g,k)=>g.classList.toggle('on',k===c));roll(c<0?'Introduction':`0${c+1} / ${T[c]}`)}}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',()=>{lay();upd()});
G.forEach((g,k)=>g.addEventListener('click',()=>{stopDemo();scrollTo({top:S[k].offsetTop-64,behavior:RM?'auto':'smooth'})}));
lay();upd();''' + AUTOSCROLL,
  bg="#f4f1ea", fg="#1a1916", center=False)

ISL_PANES = [
    ('Search', '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4-4"/></svg>',
     '<label class="sr" for="iq">Search</label><div class="q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4-4"/></svg><input id="iq" placeholder="Search the archive" autocomplete="off"></div>'
     '<ul class="rs"><li><b>Reading room</b><span>Project</span></li><li><b>Lime plaster notes</b><span>Journal</span></li><li><b>Studio hours</b><span>Page</span></li></ul>'),
    ('Now playing', '<svg viewBox="0 0 24 24"><path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/></svg>',
     '<div class="np"><i class="cv"></i><div><b>Tidal Hours</b><span>Marin Okafor</span><div class="pg"><i></i></div></div></div>'
     '<div class="ctl"><button aria-label="Previous"><svg viewBox="0 0 24 24"><path d="M18 6 9 12l9 6zM6 6v12"/></svg></button><button class="pl" aria-label="Pause"><svg viewBox="0 0 24 24"><path d="M8 5v14M16 5v14"/></svg></button><button aria-label="Next"><svg viewBox="0 0 24 24"><path d="m6 6 9 6-9 6zM18 6v12"/></svg></button></div>'),
    ('Inbox', '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
     '<ul class="ib">' + ''.join(f'<li><i style="--h:{h}"></i><div><b>{n}</b><span>{m}</span></div><time>{t}</time></li>' for n, m, t, h in
                                 [("Ines", "Samples arrive Thursday", "9:41", 24), ("Theo", "Site visit moved to noon", "8:12", 200), ("Mara", "Final drawings attached", "Mon", 310)]) + '</ul>'),
    ('Profile', '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/></svg>',
     '<div class="pf"><i class="av"></i><div><b>Robin Vale</b><span>Studio lead</span></div></div>'
     '<label class="tg"><span>Focus mode</span><input type="checkbox" checked><i></i></label><label class="tg"><span>Share status</span><input type="checkbox"><i></i></label>'),
]
D("nav-morphing-island", "Morphing Island Nav", NAV,
  "A floating black island holding four icons that grows, with fluid width, height and corner changes, into a search box, a player, an inbox or a profile card, its content blurring in once the shape settles.",
  ["navigation", "island", "morph", "toolbar", "popover"],
  [("ISL_PANES", "icon and content for each mode"), ("morph (.65s cubic-bezier(.16,1,.3,1))", "size and radius timing"), ("pane width", "min(88vw, 340px)"), ("2200 (ms)", "auto-demo step")],
  "body{background:radial-gradient(60% 50% at 20% 20%,#5c4a3a,transparent 70%),radial-gradient(60% 60% at 85% 80%,#2f3d52,transparent 70%),#151517}"
  ".isl{position:fixed;top:18px;left:50%;transform:translateX(-50%);background:#050505;color:#f1ede6;border-radius:999px;overflow:hidden;box-shadow:0 20px 50px -20px #000,inset 0 0 0 1px #ffffff12;transition:width .65s " + EZ + ",height .65s " + EZ + ",border-radius .65s " + EZ + "}"
  ".isl.open{border-radius:28px}.row{position:absolute;top:0;left:50%;transform:translateX(-50%);display:flex;gap:2px;padding:6px}"
  ".row button{width:40px;height:40px;border:0;border-radius:999px;background:none;color:#9c9891;display:grid;place-items:center;transition:background .3s,color .3s}.row button:hover{color:#fff}.row button[aria-expanded=true]{background:#ffffff18;color:#fff}"
  "svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}"
  ".pp{position:absolute;top:52px;left:50%;width:min(88vw,340px);padding:6px 16px 16px;opacity:0;filter:blur(8px);transform:translate(-50%,-6px) scale(.97);transition:opacity .25s,filter .25s,transform .4s " + EZ + ";pointer-events:none}"
  ".pp.on{opacity:1;filter:none;transform:translate(-50%,0);pointer-events:auto;transition:opacity .45s .14s,filter .45s .14s,transform .65s " + EZ + " .08s}"
  ".q{display:flex;align-items:center;gap:10px;height:42px;padding:0 12px;border-radius:14px;background:#ffffff10}.q input{flex:1;min-width:0;border:0;background:none;outline:0;font-size:14px}.q input::placeholder{color:#8c887f}.q:focus-within{box-shadow:0 0 0 2px #d9b27c}"
  ".rs,.ib{list-style:none;margin:10px 0 0;padding:0}.rs li{display:flex;justify-content:space-between;padding:9px 4px;font-size:13.5px;border-top:1px solid #ffffff0d}.rs span,.ib span,.ib time,.pf span,.np span{font-size:12px;color:#8c887f}"
  ".np{display:flex;gap:14px;align-items:center}.cv{flex:none;width:60px;height:60px;border-radius:12px;background:conic-gradient(from 210deg,#d9b27c,#7a4b8c,#2f6b7a,#d9b27c)}.np>div{flex:1}.np b{display:block;font-size:15px}"
  ".pg{height:3px;border-radius:3px;background:#ffffff1c;margin-top:10px;overflow:hidden}.pg i{display:block;height:100%;background:#f1ede6;transform-origin:0 50%;animation:pr 30s linear infinite}@keyframes pr{from{transform:scaleX(.12)}to{transform:scaleX(1)}}"
  ".ctl{display:flex;justify-content:center;gap:18px;margin-top:12px}.ctl button{width:38px;height:38px;border:0;border-radius:50%;background:none;color:#f1ede6;display:grid;place-items:center}.ctl .pl{background:#f1ede6;color:#050505}"
  ".ib li{display:grid;grid-template-columns:30px 1fr auto;gap:10px;align-items:center;padding:8px 0;border-top:1px solid #ffffff0d}.ib li:first-child{border:0}.ib li>i{width:30px;height:30px;border-radius:50%;background:linear-gradient(140deg,hsl(var(--h) 45% 62%),hsl(var(--h) 40% 34%))}.ib b,.pf b{display:block;font-size:13.5px}"
  ".pf{display:flex;gap:12px;align-items:center;margin-bottom:8px}.av{width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f3d7b5,#a0623a)}"
  ".tg{display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-top:1px solid #ffffff0d;font-size:13.5px;cursor:pointer}.tg input{position:absolute;opacity:0}.tg i{width:36px;height:22px;border-radius:99px;background:#ffffff22;position:relative;transition:background .3s}"
  ".tg i::after{content:'';position:absolute;top:3px;left:3px;width:16px;height:16px;border-radius:50%;background:#fff;transition:transform .45s " + EZ + "}.tg input:checked+i{background:#d9b27c}.tg input:checked+i::after{transform:translateX(14px)}.tg input:focus-visible+i{outline:2px solid #d9b27c;outline-offset:2px}"
  ".hint{position:fixed;bottom:7vh;left:0;right:0;text-align:center;font:italic 400 clamp(22px,4.4vw,40px) " + SERIF + ";color:#ece8e1cc;margin:0}",
  '<div class="isl" id="isl"><div class="row" role="toolbar" aria-label="Quick actions">'
  + ''.join(f'<button type="button" aria-label="{n}" aria-expanded="false" aria-controls="p{k}">{i}</button>' for k, (n, i, _c) in enumerate(ISL_PANES))
  + '</div>' + ''.join(f'<section class="pp" id="p{k}" aria-label="{n}">{c}</section>' for k, (n, _i, c) in enumerate(ISL_PANES))
  + '</div><p class="hint">Everything, one tap away.</p>',
  r'''const isl=$('#isl'),row=$('.row',isl),Bt=$$('.row button'),P=$$('section.pp');let m=-1;
function size(){const rw=row.offsetWidth,rh=row.offsetHeight;if(m<0){isl.style.width=rw+'px';isl.style.height=rh+'px';return}const p=P[m];isl.style.width=Math.max(rw,p.offsetWidth)+'px';isl.style.height=(rh+p.offsetHeight)+'px'}
function set(i,user){m=i;isl.classList.toggle('open',m>=0);P.forEach((p,k)=>{p.classList.toggle('on',k===m);p.inert=k!==m});Bt.forEach((b,k)=>b.setAttribute('aria-expanded',k===m));size();
 if(user&&m===0)setTimeout(()=>$('#iq').focus({preventScroll:true}),RM?0:400)}
Bt.forEach((b,k)=>b.addEventListener('click',()=>set(m===k?-1:k,!LIVE)));
addEventListener('keydown',e=>{if(e.key==='Escape'&&m>=0){const b=Bt[m];set(-1);b.focus()}});
addEventListener('pointerdown',e=>{if(m>=0&&!isl.contains(e.target))set(-1)});addEventListener('resize',size);
$('.ctl .pl').addEventListener('click',e=>{const b=e.currentTarget,on=b.getAttribute('aria-label')==='Pause';b.setAttribute('aria-label',on?'Play':'Pause');b.innerHTML=on?'<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>':'<svg viewBox="0 0 24 24"><path d="M8 5v14M16 5v14"/></svg>';$('.np .pg i').style.animationPlayState=on?'paused':'running'});
if(RM)isl.style.transition='none';
set(-1);const seq=[0,1,2,3,-1];let s=-1;later(()=>set(0),600);s=0;demo(()=>{s=(s+1)%seq.length;set(seq[s])},2200);''',
  center=False)

D("nav-shrinking-masthead", "Shrinking Masthead", NAV,
  "A full-width wordmark that shrinks and glides into the corner of a compact sticky header as you scroll, while the links and a frosted backdrop fade in around it.",
  ["navigation", "header", "scroll", "wordmark", "sticky"],
  [("WORD", "the wordmark text"), ("range (45% of viewport)", "scroll distance for the full shrink"), ("compact size (20px)", "final wordmark height"), ("easing", "ease-in-out cubic on scroll progress")],
  SCROLLABLE + ".bar{position:fixed;top:0;left:0;right:0;height:58px;z-index:4;display:flex;justify-content:flex-end;align-items:center;gap:clamp(12px,3vw,28px);padding:0 4vw;background:#ecebe6;border-bottom:1px solid #11111100;font-size:13.5px}"
  ".bar a{color:inherit;text-decoration:none;opacity:0;transform:translateY(-6px)}.bar a:hover{text-decoration:underline}.bar .pill{padding:8px 14px;border-radius:999px;background:#111;color:#ecebe6}"
  ".wm{position:fixed;left:0;top:0;z-index:5;margin:0;font:600 100px/.8 " + SANS + ";letter-spacing:-.065em;white-space:nowrap;transform-origin:0 0;will-change:transform;color:#111}.wm a{color:inherit;text-decoration:none}"
  ".hs{padding:var(--top,40vh) 4vw 0}.tg{display:flex;justify-content:space-between;gap:16px;font:500 11px " + MONO + ";letter-spacing:.14em;text-transform:uppercase;color:#5e5d57;padding:14px 0;border-top:1px solid #1111112a}"
  ".big{display:block;height:62vh;min-height:180px;margin:3vh 0 10vh;border-radius:4px}" + ARTV +
  ".gr{display:grid;grid-template-columns:repeat(3,1fr);gap:3vw;padding:0 4vw 30vh}.gr figure{margin:0}.gr i{display:block;aspect-ratio:4/5;border-radius:3px}.gr figcaption{display:flex;justify-content:space-between;font-size:13px;padding-top:10px}.gr figcaption span{color:#77766f}"
  ".lede{padding:0 4vw 10vh;font:400 clamp(24px,4vw,44px)/1.2 " + SERIF + ";letter-spacing:-.02em;max-width:22em;margin:0}"
  "@media (max-width:560px){.gr{grid-template-columns:1fr 1fr}.bar a:not(.pill){display:none}}",
  '<h1 class="wm" id="wm"><a href="#">NORTHWALL</a></h1><nav class="bar" id="bar" aria-label="Main"><a href="#">Projects</a><a href="#">Practice</a><a href="#">Journal</a><a href="#" class="pill">Contact</a></nav>'
  '<main><div class="hs" id="hs"><div class="tg"><span>Landscape &amp; architecture</span><span>Since 2009</span></div>' + art(4, "big") + '</div>'
  '<p class="lede">We design gardens, courtyards and small public buildings that soften the edges of the city.</p><div class="gr">'
  + ''.join(f'<figure>{art(k)}<figcaption><b>{PRJ[k][0]}</b><span>{PRJ[k][2]}</span></figcaption></figure>' for k in (0, 1, 2, 3, 2, 0))
  + '</div></main>',
  r'''const wm=$('#wm'),bar=$('#bar'),hs=$('#hs'),LK=$$('#bar a');let fs=100,W0=0,H0=0,tk=false;const PAD=()=>Math.max(16,innerWidth*.04),Y0=()=>Math.min(90,innerHeight*.12),HC=20;
function fit(){wm.style.fontSize='100px';const w=wm.scrollWidth;fs=100*(innerWidth-PAD()*2)/w;wm.style.fontSize=fs+'px';W0=wm.offsetWidth;H0=wm.offsetHeight;hs.style.setProperty('--top',(Y0()+H0+18)+'px');upd()}
const ez=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
function upd(){tk=false;const p=ez(clamp(scrollY/(innerHeight*.45),0,1)),s=lerp(1,HC/H0,p),x=PAD(),y=lerp(Y0(),(58-HC)/2,p);
 wm.style.transform=`translate(${x}px,${y}px) scale(${s})`;const q=clamp((p-.55)/.45,0,1);LK.forEach((a,k)=>{const r=clamp(q*1.4-k*.12,0,1);a.style.opacity=r;a.style.transform=`translateY(${(1-r)*-6}px)`});
 bar.style.background=`rgba(236,235,230,${.6+p*.3})`;bar.style.backdropFilter=bar.style.webkitBackdropFilter=`blur(${p*12}px)`;bar.style.borderBottomColor=`rgba(17,17,17,${p*.12})`;bar.style.pointerEvents=q>.5?'auto':'none'}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',fit);
LK.forEach(a=>a.addEventListener('focus',()=>{if(scrollY<innerHeight*.45)scrollTo({top:innerHeight*.45,behavior:RM?'auto':'smooth'})}));
fit();''' + AUTOSCROLL,
  bg="#ecebe6", fg="#111", center=False)

MQ = [("Work", 0), ("Studio", 1), ("Journal", 2), ("Careers", 3), ("Contact", 4)]
D("nav-directional-marquee-menu", "Directional Marquee Menu", NAV,
  "A full-screen menu whose rows flood with a scrolling marquee band that slides in from whichever edge the cursor entered and slips out the edge it leaves by.",
  ["navigation", "menu", "marquee", "hover", "direction-aware"],
  [("MQ", "row labels and artwork"), ("band (.6s cubic-bezier(.16,1,.3,1))", "enter and exit timing"), ("marquee (14s)", "loop duration of the band text"), ("--band / --ink", "band and text colours")],
  ".mn{position:fixed;inset:0;display:flex;flex-direction:column;padding:0}"
  ".hd{display:flex;justify-content:space-between;align-items:center;padding:16px 4vw;font:500 11px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#8d877c}"
  ".ls{flex:1;display:flex;flex-direction:column;list-style:none;margin:0;padding:0;border-bottom:1px solid #ffffff1c}"
  ".ls li{flex:1;min-height:0;display:flex}"
  ".mi{position:relative;flex:1;display:grid;place-items:center;overflow:hidden;border-top:1px solid #ffffff1c;color:#ece6da;text-decoration:none;font:600 min(8.4vw,9vh)/1 " + SANS + ";letter-spacing:-.035em;text-transform:uppercase}"
  ".mi:focus-visible{outline-offset:-3px}"
  ".band,.tk{position:absolute;inset:0;transition:transform .6s " + EZ + "}.band{overflow:hidden;background:var(--band,#e8e1d3);transform:translateY(101%);pointer-events:none}.tk{transform:translateY(-101%);display:flex;align-items:center}"
  ".mq{display:flex;align-items:center;flex:none;white-space:nowrap;animation:mq 14s linear infinite;color:var(--ink,#141210)}.mq span{padding:0 .35em;font-style:italic;font-family:" + SERIF + ";font-weight:400;letter-spacing:-.02em;text-transform:none}"
  ".mq i{flex:none;width:2.3em;height:.82em;border-radius:999px;margin:0 .3em}@keyframes mq{to{transform:translateX(-50%)}}" + ARTV,
  '<nav class="mn" aria-label="Site"><div class="hd"><span>Ostrom Studio</span><span>Menu</span></div><ul class="ls">'
  + ''.join(f'<li><a href="#" class="mi">{t}<span class="band" aria-hidden="true"><span class="tk"><span class="mq">' + (f'<span>{t}</span>' + art(k)) * 8 + '</span></span></span></a></li>' for t, k in MQ)
  + '</ul></nav>',
  r'''const I=$$('.mi');const edge=(e,el)=>{const r=el.getBoundingClientRect();return e.clientY<r.top+r.height/2?-1:1};
function place(el,s,anim){const b=$('.band',el),t=$('.tk',el);if(!anim){b.style.transition=t.style.transition='none'}b.style.transform=`translateY(${s*101}%)`;t.style.transform=`translateY(${-s*101}%)`;if(!anim){void b.offsetWidth;b.style.transition=t.style.transition=''}}
function enter(el,s){place(el,s,false);requestAnimationFrame(()=>place(el,0,true))}
function leave(el,s){place(el,s,true)}
I.forEach(el=>{el.addEventListener('pointerenter',e=>enter(el,edge(e,el)));el.addEventListener('pointerleave',e=>leave(el,edge(e,el)));el.addEventListener('focus',()=>enter(el,-1));el.addEventListener('blur',()=>leave(el,1));el.addEventListener('click',e=>e.preventDefault())});
if(RM)$$('.band,.tk').forEach(e=>e.style.transitionDuration='.01s');
let c=-1,dir=1;demo(()=>{if(c>=0)leave(I[c],dir);let n=c<0?(dir>0?0:I.length-1):c+dir;if(n<0||n>=I.length){dir=-dir;c=-1;return}c=n;enter(I[c],-dir)},820);''',
  bg="#100f0e", fg="#ece6da", center=False)

# ============================================================================ PAGE TRANSITIONS
# Every demo is a two-page architecture studio site (an index and a project page) that
# flips between pages on its own; the buttons inside each page run the same transition,
# and the demo loop stops on the first real input.
HERO = ("background:linear-gradient(#17130f,#17130f) 58% 72%/24% 15% no-repeat,linear-gradient(#f6e3c4,#f6e3c4) 63% 67.5%/5% 4% no-repeat,"
        "linear-gradient(#f6e3c4,#f6e3c4) 52% 67.5%/3% 4% no-repeat,radial-gradient(140% 60% at 28% 100%,#b97a4c 0 50%,transparent 50.5%),"
        "radial-gradient(120% 50% at 92% 100%,#7c4b31 0 50%,transparent 50.5%),radial-gradient(circle at 78% 28%,#fff1d8 0 6%,#fff1d855 6.5% 9%,transparent 9.5%),"
        "linear-gradient(180deg,#e7b487,#9a8aa0 70%,#6c7a9c)")
PT2_A = ('<section class="pg pa" data-i="0" aria-label="Studio index"><header class="nv"><b>Halden&nbsp;&amp;&nbsp;Roe</b><nav><span>Work</span><span>Studio</span><span>Contact</span></nav></header>'
         '<div class="hx"><small>Architecture &amp; landscape</small><h1 class="ht">Buildings that<br><em>keep their quiet.</em></h1></div><ol class="pl">'
         + ''.join(f'<li><span>0{k + 1}</span><b>{t}</b>{art(a, "th")}<span>{y}</span></li>' for k, (t, a, y) in enumerate([("House on the Dune", 0, "2025"), ("Reading Room", 1, "2024"), ("Bathhouse at Lund", 2, "2023")]))
         + '</ol><button class="go" data-go="1">View project <span aria-hidden="true">&rarr;</span></button></section>')
PT2_B = ('<section class="pg pb" data-i="1" aria-label="Project"><header class="nv"><b>Halden&nbsp;&amp;&nbsp;Roe</b><nav><span>Project 01 of 12</span></nav></header>'
         '<div class="pj"><i class="hero" style="' + HERO + '"></i><div class="tx"><small>Residential &middot; Coastal</small><h1 class="ht">House on<br><em>the Dune</em></h1>'
         '<dl><div><dt>Year</dt><dd>2025</dd></div><div><dt>Area</dt><dd>210 m&sup2;</dd></div><div><dt>Status</dt><dd>Complete</dd></div></dl>'
         '<p>A low timber house tucked behind the marram grass, with one long window facing the sea and a sheltered court for the windy months.</p></div></div>'
         '<button class="go" data-go="0"><span aria-hidden="true">&larr;</span> All projects</button></section>')
PT2_CSS = (ARTV + ".stage{position:fixed;inset:0;overflow:hidden;background:var(--bg0,#0d0c0b)}"
           ".pg{position:absolute;inset:0;padding:clamp(14px,3vh,24px) 4vw;overflow:hidden;visibility:hidden}.pg.on{visibility:visible}"
           ".pa{background:#efe9de;color:#17140f}.pb{background:#151311;color:#efe9de}"
           ".nv{display:flex;justify-content:space-between;align-items:center;font-size:13px}.nv b{font:600 15px " + SANS + ";letter-spacing:-.01em}.nv nav{display:flex;gap:18px;opacity:.65}"
           ".hx{margin:6vh 0 4vh}.hx small,.tx small{font:500 10.5px " + MONO + ";letter-spacing:.18em;text-transform:uppercase;opacity:.6}"
           ".ht{margin:10px 0 0;font:400 clamp(28px,6.2vw,76px)/1 " + SERIF + ";letter-spacing:-.03em}.ht em{color:#a5532d}.pb .ht em{color:#d9a679}"
           ".pl{list-style:none;margin:0;padding:0;border-top:1px solid #17140f22}.pl li{display:grid;grid-template-columns:2.4em 1fr 64px 3em;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid #17140f22;font-size:14px}"
           ".pl li>span{font:500 11px " + MONO + ";opacity:.55}.pl li>span:last-child{text-align:right}.th{display:block;width:64px;height:40px;border-radius:2px}"
           ".pj{display:grid;grid-template-columns:1.25fr 1fr;gap:4vw;margin-top:4vh;align-items:end}.hero{display:block;height:64vh;border-radius:3px}"
           ".tx dl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:3vh 0 2vh;padding-top:12px;border-top:1px solid #efe9de26}.tx dt{font:500 10px " + MONO + ";letter-spacing:.14em;text-transform:uppercase;opacity:.55}.tx dd{margin:4px 0 0;font-size:14px}"
           ".tx p{font-size:14px;line-height:1.65;color:#b9b0a3;max-width:44ch;margin:0}"
           ".go{position:absolute;right:4vw;bottom:clamp(12px,3vh,24px);border:0;border-radius:999px;padding:12px 20px;font-size:13px;font-weight:600;background:#17140f;color:#efe9de;transition:transform .5s " + EZ + "}.go:hover{transform:translateY(-2px)}.pb .go{background:#efe9de;color:#17140f}"
           "@media (max-width:640px){.pj{grid-template-columns:1fr;margin-top:2vh}.hero{height:30vh}.tx p,.pl li:nth-child(3){display:none}.nv nav span:not(:last-child){display:none}}"
           "@media (max-height:460px){.hx{margin:2vh 0}.pl li:nth-child(n+2){display:none}.hero{height:52vh}.tx dl,.tx p{display:none}}")
PT2_JS = r'''const P=$$('.pg'),stage=$('.stage');let cur=0,busy=false;
function show(i){P.forEach((p,k)=>{const on=k===i;p.classList.toggle('on',on);p.setAttribute('aria-hidden',!on);p.inert=!on})}
function A(el,k,o){return new Promise(r=>{const op=Object.assign({duration:600,easing:'cubic-bezier(.76,0,.24,1)',fill:'both'},o);const a=el.animate(k,op);let d=false;const f=()=>{if(!d){d=true;r(a)}};a.onfinish=f;setTimeout(f,op.duration+(op.delay||0)+150)})}
const wait=ms=>new Promise(r=>setTimeout(r,ms));const clean=(...e)=>e.forEach(el=>el&&el.getAnimations&&el.getAnimations().forEach(a=>a.cancel()));
function run(dur,f){return new Promise(res=>{const t0=performance.now();let done=false;const end=()=>{if(!done){done=true;f(1);res()}};(function st(n){if(done)return;const p=Math.min(1,(n-t0)/dur);f(p);p<1?requestAnimationFrame(st):end()})(t0);setTimeout(end,dur+250)})}
async function go(i,ev){if(busy||i===cur)return;busy=true;const from=P[cur],to=P[i];const swap=()=>{show(i);cur=i};
 try{if(RM)swap();else await T(from,to,swap,ev)}finally{clean(from,to);from.style.zIndex=to.style.zIndex='';busy=false}}
$$('[data-go]').forEach(b=>b.addEventListener('click',e=>go(+b.dataset.go,e)));show(0);
demo(()=>go(1-cur),4200);
'''


def PTX(slug, name, summary, tags, params, css, tjs, overlay="", bg0="#0d0c0b"):
    D(slug, name, PT, summary, tags, params, PT2_CSS + css,
      '<main class="stage" style="--bg0:' + bg0 + '">' + PT2_A + PT2_B + overlay + '</main>',
      PT2_JS + tjs, center=False)


PTX("pt-column-shutters", "Column Shutters", "Seven dark columns rise from the floor in a wave that starts at the centre, the destination's title slides up through the middle, then the shutters retract into the ceiling to uncover the new page.",
    ["page-transition", "shutters", "columns", "stagger", "title"],
    [("COLS (7)", "number of shutters"), ("STAGGER (55ms)", "delay per column away from the centre"), ("shutter colour", "background of .cs i"), ("titles", "label shown for each destination")],
    ".cs{position:absolute;inset:0;display:flex;pointer-events:none;z-index:5}.cs i{flex:1;margin-right:-1px;background:#191714;transform:scaleY(0);transform-origin:50% 100%}"
    ".cl{position:absolute;inset:0;z-index:6;display:grid;place-items:center;overflow:hidden;pointer-events:none}.cl span{display:block;padding:0 4vw;text-align:center;font:italic 400 clamp(30px,7.4vw,92px)/1 " + SERIF + ";letter-spacing:-.03em;color:#efe9de;transform:translateY(120%)}",
    r'''const C=$$('.cs i'),cl=$('.cl span'),MID=(C.length-1)/2,ST=55;
async function T(from,to,swap){cl.textContent=to.dataset.i==='1'?'House on the Dune':'Selected work';
 await Promise.all(C.map((c,k)=>A(c,[{transform:'scaleY(0)',transformOrigin:'50% 100%'},{transform:'scaleY(1)',transformOrigin:'50% 100%'}],{duration:650,delay:Math.abs(k-MID)*ST})));
 await A(cl,[{transform:'translateY(120%)'},{transform:'none'}],{duration:700,easing:'cubic-bezier(.16,1,.3,1)'});swap();await wait(240);
 await Promise.all([A(cl,[{transform:'none',opacity:1},{transform:'translateY(-70%)',opacity:0}],{duration:460,easing:'cubic-bezier(.7,0,.84,0)'}),
  ...C.map((c,k)=>A(c,[{transform:'scaleY(1)',transformOrigin:'50% 0%'},{transform:'scaleY(0)',transformOrigin:'50% 0%'}],{duration:700,delay:140+(MID-Math.abs(k-MID))*ST}))]);clean(...C,cl)}''',
    overlay='<div class="cs" aria-hidden="true">' + '<i></i>' * 7 + '</div><div class="cl" aria-hidden="true"><span></span></div>')

PTX("pt-grain-dissolve", "Grain Dissolve", "The page burns away in an organic, grainy noise pattern with a thin ember edge, then the same pattern dissolves in reverse to bring up the next page.",
    ["page-transition", "canvas", "noise", "dissolve", "grain"],
    [("SC (4)", "noise cell size in CSS pixels"), ("E (0.06)", "width of the glowing edge"), ("INK / EMBER", "cover and edge colours"), ("octaves", "two value-noise layers plus fine grain")],
    ".gd{position:absolute;inset:0;width:100%;height:100%;z-index:5;pointer-events:none}",
    r'''const cv=$('.gd'),g=cv.getContext('2d');const SC=4,E=.06,INK=[22,19,15],EMB=[236,170,104];let lw=0,lh=0,N=null,off,og,img;
const hs=(x,y)=>{let h=Math.imul(x|0,374761393)+Math.imul(y|0,668265263);h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967295};
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),u=x-xi,v=y-yi,a=hs(xi,yi),b=hs(xi+1,yi),c=hs(xi,yi+1),d=hs(xi+1,yi+1),su=u*u*(3-2*u),sv=v*v*(3-2*v);return a+(b-a)*su+(c-a)*sv+(a-b-c+d)*su*sv}
function build(){const dpr=Math.min(devicePixelRatio||1,2);cv.width=innerWidth*dpr;cv.height=innerHeight*dpr;lw=Math.ceil(innerWidth/SC);lh=Math.ceil(innerHeight/SC);N=new Float32Array(lw*lh);const sd=Math.floor(Math.random()*9999);let mn=9,mx=-9;
 for(let y=0;y<lh;y++)for(let x=0;x<lw;x++){const n=vn(x/22+sd,y/22)*.58+vn(x/8+sd,y/8+sd)*.27+hs(x+sd,y*7+3)*.15;N[y*lw+x]=n;if(n<mn)mn=n;if(n>mx)mx=n}
 for(let i=0;i<N.length;i++)N[i]=(N[i]-mn)/(mx-mn||1);off=document.createElement('canvas');off.width=lw;off.height=lh;og=off.getContext('2d');img=og.createImageData(lw,lh)}
function draw(p,rev){const t=p*(1+2*E)-E,d=img.data;for(let i=0,j=0;i<N.length;i++,j+=4){const s=rev?N[i]-t:t-N[i];if(s<=0){d[j+3]=0;continue}const k=s>E?1:s/E;d[j]=lerp(EMB[0],INK[0],k);d[j+1]=lerp(EMB[1],INK[1],k);d[j+2]=lerp(EMB[2],INK[2],k);d[j+3]=255}
 og.putImageData(img,0,0);g.clearRect(0,0,cv.width,cv.height);g.imageSmoothingEnabled=true;g.drawImage(off,0,0,cv.width,cv.height)}
const io=p=>p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;
async function T(from,to,swap){build();await run(950,p=>draw(io(p),false));swap();await wait(80);await run(950,p=>draw(io(p),true));g.clearRect(0,0,cv.width,cv.height)}''',
    overlay='<canvas class="gd" aria-hidden="true"></canvas>')

PTX("pt-counter-loader", "Counter Loader Handoff", "A dark loader sheet rises over the page with the destination's name and a large counter that runs from 000 to 100 beside a hairline progress bar, then lifts away as the new page settles up into place.",
    ["page-transition", "loader", "counter", "progress", "studio"],
    [("count (1000ms)", "time to run 000 to 100"), ("rise / lift (700ms / 800ms)", "sheet timings"), ("settle (12vh)", "how far the new page rises in"), ("sheet colour", ".ld background")],
    ".ld{position:absolute;inset:0;z-index:6;background:#191714;color:#efe9de;transform:translateY(100%);display:flex;flex-direction:column;justify-content:flex-end;padding:4vh 4vw;pointer-events:none}"
    ".lt{display:flex;justify-content:space-between;align-items:flex-end;gap:16px}.lt small{font:500 11px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;opacity:.7;padding-bottom:1.2vh}"
    ".lt b{font:300 clamp(64px,19vw,230px)/.78 " + SANS + ";letter-spacing:-.06em;font-variant-numeric:tabular-nums}.lb{display:block;height:1px;background:#ffffff26;margin-top:3vh}.lb i{display:block;height:100%;background:#efe9de;transform:scaleX(0);transform-origin:0 50%}",
    r'''const ld=$('.ld'),ln=$('#ldn'),ll=$('#ldl'),lb=$('.lb i');
async function T(from,to,swap){ll.textContent=to.dataset.i==='1'?'House on the Dune':'Selected work';ln.textContent='000';lb.style.transform='scaleX(0)';
 await A(ld,[{transform:'translateY(100%)'},{transform:'translateY(0)'}],{duration:700});
 await run(1000,p=>{const e=1-Math.pow(1-p,3);ln.textContent=String(Math.round(e*100)).padStart(3,'0');lb.style.transform=`scaleX(${e})`});
 swap();await wait(140);
 await Promise.all([A(ld,[{transform:'translateY(0)'},{transform:'translateY(-100%)'}],{duration:800}),A(to,[{transform:'translateY(12vh)'},{transform:'none'}],{duration:1100,easing:'cubic-bezier(.16,1,.3,1)'})]);clean(ld)}''',
    overlay='<div class="ld" aria-hidden="true"><div class="lt"><small id="ldl">Loading</small><b id="ldn">000</b></div><i class="lb"><i></i></i></div>')

PTX("pt-parallax-push", "Parallax Push", "The new page slides in over the old one with a long soft shadow while the old page drifts a third of the way back and dims, and the incoming headline travels a little further for depth.",
    ["page-transition", "push", "parallax", "slide", "depth"],
    [("drift (30%)", "how far the outgoing page moves"), ("dim (0.45)", "brightness of the outgoing page"), ("headline lag (12vw)", "extra travel of the title"), ("duration (950ms)", "push time")],
    "",
    r'''async function T(from,to,swap){const fwd=from.dataset.i==='0',o={duration:950,easing:'cubic-bezier(.65,0,.15,1)'},h=$('.ht',to);to.classList.add('on');
 const lag=A(h,[{transform:`translateX(${fwd?12:-12}vw)`},{transform:'none'}],o);
 if(fwd){to.style.zIndex=2;await Promise.all([lag,A(from,[{transform:'none',filter:'brightness(1)'},{transform:'translateX(-30%)',filter:'brightness(.45)'}],o),A(to,[{transform:'translateX(100%)',boxShadow:'0 0 0 #0000'},{transform:'none',boxShadow:'-40px 0 80px #0008'}],o)])}
 else{from.style.zIndex=2;await Promise.all([lag,A(from,[{transform:'none',boxShadow:'-40px 0 80px #0008'},{transform:'translateX(100%)',boxShadow:'0 0 0 #0000'}],o),A(to,[{transform:'translateX(-30%)',filter:'brightness(.45)'},{transform:'none',filter:'brightness(1)'}],o)])}
 swap();clean(h)}''')

PTX("pt-overview-pan", "Overview Pan", "The camera pulls back until the current page becomes a card beside the next one on a dotted canvas, pans across to it, then pushes in until it fills the screen.",
    ["page-transition", "zoom-out", "pan", "camera", "overview"],
    [("S (0.44)", "card scale in the overview"), ("gap (28px)", "space between the two cards"), ("duration (1500ms)", "three equal beats: pull back, pan, push in"), ("canvas", "dotted stage background")],
    ".stage{background:#0d0c0b radial-gradient(#ffffff1a 1px,transparent 1.3px) 0 0/22px 22px}",
    r'''async function T(from,to,swap){const f=from.dataset.i==='0'?1:-1,S=.44,dx=(innerWidth*S+28)*f,R='30px',e='cubic-bezier(.76,0,.24,1)',o={duration:1500,easing:'linear'};to.classList.add('on');
 const sh='0 40px 80px -30px #000';
 await Promise.all([A(from,[{transform:'translateX(0) scale(1)',borderRadius:'0',boxShadow:'none',easing:e},{transform:`translateX(0) scale(${S})`,borderRadius:R,boxShadow:sh,offset:.34,easing:e},{transform:`translateX(${-dx}px) scale(${S})`,borderRadius:R,boxShadow:sh,offset:.67},{transform:`translateX(${-dx}px) scale(${S})`,borderRadius:R,boxShadow:sh}],o),
  A(to,[{transform:`translateX(${dx}px) scale(${S})`,borderRadius:R,opacity:0,boxShadow:sh,easing:e},{transform:`translateX(${dx}px) scale(${S})`,borderRadius:R,opacity:1,boxShadow:sh,offset:.34,easing:e},{transform:`translateX(0) scale(${S})`,borderRadius:R,opacity:1,boxShadow:sh,offset:.67,easing:e},{transform:'translateX(0) scale(1)',borderRadius:'0',opacity:1,boxShadow:'none'}],o)]);swap()}''')

PTX("pt-diamond-wave", "Diamond Wave Wipe", "A lattice of diamonds blooms outward from the point you pressed until it closes over the screen, then shrinks away in the same rippling order to reveal the next page.",
    ["page-transition", "diamonds", "grid", "ripple", "origin"],
    [("cell (width / 16, min 44px)", "lattice spacing"), ("SPREAD (620ms)", "time for the wave to cross the screen"), ("diamond colour", ".dw i background"), ("origin", "pointer position or the button centre")],
    ".dw{position:absolute;inset:0;z-index:5;pointer-events:none;overflow:hidden}.dw i{position:absolute;background:#a5532d;transform:rotate(45deg) scale(0)}",
    r'''const dw=$('.dw'),SPREAD=620;let cells=[];
function build(){const cs=Math.max(44,Math.round(innerWidth/16)),sz=cs*1.42,cols=Math.ceil(innerWidth/cs)+1,rows=Math.ceil(innerHeight/cs)+1;let h='';const pos=[];
 for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const x=c*cs+cs/2,y=r*cs+cs/2;pos.push([x,y]);h+=`<i style="left:${x-sz/2}px;top:${y-sz/2}px;width:${sz}px;height:${sz}px"></i>`}
 dw.innerHTML=h;cells=$$('i',dw).map((e,k)=>({e,x:pos[k][0],y:pos[k][1]}))}
build();addEventListener('resize',build);
async function T(from,to,swap,ev){const b=$('.go',from).getBoundingClientRect(),ox=ev&&ev.clientX?ev.clientX:b.left+b.width/2,oy=ev&&ev.clientY?ev.clientY:b.top+b.height/2;
 const far=Math.max(...cells.map(c=>Math.hypot(c.x-ox,c.y-oy)))||1,dl=c=>Math.hypot(c.x-ox,c.y-oy)/far*SPREAD;
 await Promise.all(cells.map(c=>A(c.e,[{transform:'rotate(45deg) scale(0)'},{transform:'rotate(45deg) scale(1.03)'}],{duration:420,delay:dl(c),easing:'cubic-bezier(.16,1,.3,1)'})));
 swap();await wait(90);
 await Promise.all(cells.map(c=>A(c.e,[{transform:'rotate(45deg) scale(1.03)'},{transform:'rotate(45deg) scale(0)'}],{duration:440,delay:dl(c),easing:'cubic-bezier(.7,0,.84,0)'})));cells.forEach(c=>clean(c.e))}''',
    overlay='<div class="dw" aria-hidden="true"></div>')

PTX("pt-paper-fold", "Paper Fold Away", "The current page is cut into four horizontal strips that fold back like paper, one after another with deepening shade, while the next page eases forward underneath.",
    ["page-transition", "3d", "fold", "strips", "perspective"],
    [("NS (4)", "number of strips"), ("fold (92deg, 110ms stagger)", "fold angle and delay between strips"), ("perspective (1600px)", "3D depth"), ("shade (0.6)", "darkness at full fold")],
    ".pf{position:absolute;inset:0;z-index:4;pointer-events:none;perspective:1600px;visibility:hidden}.pf .st{position:absolute;left:0;right:0;overflow:hidden;backface-visibility:hidden}"
    ".pf .st>.pg{bottom:auto;height:100vh;visibility:visible}.pf .sh{position:absolute;inset:0;background:#000;opacity:0}",
    r'''const pf=$('.pf'),NS=4;
async function T(from,to,swap){const H=innerHeight,h=H/NS,up=from.dataset.i==='0',S=[];pf.innerHTML='';
 for(let k=0;k<NS;k++){const st=document.createElement('div');st.className='st';st.style.top=(k*h)+'px';st.style.height=(Math.ceil(h)+1)+'px';const c=from.cloneNode(true);c.removeAttribute('data-i');c.inert=true;c.style.top=(-k*h)+'px';st.appendChild(c);const sh=document.createElement('i');sh.className='sh';st.appendChild(sh);pf.appendChild(st);S.push([st,sh])}
 pf.style.visibility='visible';swap();
 await Promise.all([A(to,[{transform:'scale(.94)',filter:'brightness(.65)'},{transform:'none',filter:'brightness(1)'}],{duration:1100,delay:180,easing:'cubic-bezier(.16,1,.3,1)'}),
  ...S.map(([st,sh],k)=>{const i=up?NS-1-k:k;st.style.transformOrigin=up?'50% 0%':'50% 100%';const o={duration:720,delay:i*110,easing:'cubic-bezier(.65,0,.35,1)'};return Promise.all([A(st,[{transform:'rotateX(0deg)'},{transform:`rotateX(${up?-92:92}deg)`}],o),A(sh,[{opacity:0},{opacity:.6}],o)])})]);
 pf.style.visibility='hidden';pf.innerHTML='';clean(to)}''',
    overlay='<div class="pf" aria-hidden="true"></div>')

# ============================================================================ FORMS & INPUTS
TYPE = r'''function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
'''
# Shared drag physics for the ruler and the wheel picker: drag, fling with friction, snap.
INERT = r'''function Inertia(o){const s={p:o.v,vel:0,drag:false,tgt:null};let raf=0;const kick=()=>{if(!raf)raf=requestAnimationFrame(frame)};
 function frame(){raf=0;if(s.drag)return;if(s.tgt!==null){s.p+=(s.tgt-s.p)*(RM?1:.18);if(Math.abs(s.tgt-s.p)<.002){s.p=s.tgt;s.tgt=null;o.render(s.p,true);return}}
  else{s.p+=s.vel;s.vel*=.9;if(s.p<o.min||s.p>o.max){s.p=clamp(s.p,o.min,o.max);s.vel=0}if(Math.abs(s.vel)<.05)s.tgt=clamp(Math.round(s.p),o.min,o.max)}o.render(s.p,false);kick()}
 return{s,kick,to(v){s.vel=0;s.tgt=clamp(Math.round(v),o.min,o.max);kick()},
  bind(el,axis,px){let last=0;el.addEventListener('pointerdown',e=>{s.drag=true;s.tgt=null;s.vel=0;last=axis==='x'?e.clientX:e.clientY;try{el.setPointerCapture(e.pointerId)}catch(_){}});
   el.addEventListener('pointermove',e=>{if(!s.drag)return;const c=axis==='x'?e.clientX:e.clientY,d=-(c-last)/px();last=c;s.p=clamp(s.p+d,o.min-.45,o.max+.45);s.vel=s.vel*.4+d*.6;o.render(s.p,false)});
   const up=()=>{if(!s.drag)return;s.drag=false;if(RM)s.vel=0;kick()};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
   el.addEventListener('wheel',e=>{e.preventDefault();s.tgt=null;const d=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;s.vel=clamp(s.vel+d/px()*.12,-3,3);if(RM){s.vel=0;s.tgt=clamp(Math.round(s.p+Math.sign(d)),o.min,o.max)}kick()},{passive:false})}}}
'''
FBG = "radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%)"
FCARD = (":root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}"
         ".fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}"
         ".fm h2{margin:0 0 4px;font:600 18px " + SANS + ";letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}"
         ".fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}"
         ".fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}"
         ".fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}"
         ".btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s " + EZ + ",background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}")


def F(slug, name, summary, tags, params, style, html, js, bg=FBG, fg="#ece8e1"):
    D(slug, name, FORM, summary, tags, params, FCARD + style, html, TYPE + js, bg=bg, fg=fg)


F("form-live-card-preview", "Live Card Preview Form",
  "A card details form with a live preview above it: digits roll into place as you type, a soft frame glides to whichever part of the card you are editing, and the card turns over for the security code.",
  ["form", "card", "preview", "flip", "formatting"],
  [("slots (16)", "number placeholders, grouped in fours"), ("flip (.9s cubic-bezier(.16,1,.3,1))", "turn for the security code"), ("frame", "focus outline that follows the active field"), ("sample data", "demo types 4242 4242 4242 4242 only; nothing is sent")],
  ".wrap{width:min(92vw,400px);display:grid;gap:18px}.cdw{perspective:1200px;width:100%;max-width:340px;justify-self:center}"
  ".cd{position:relative;aspect-ratio:1.586;transform-style:preserve-3d;transition:transform .9s " + EZ + "}.cd.flip{transform:rotateY(180deg)}"
  ".fc{position:absolute;inset:0;border-radius:16px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;color:#f1ece3;padding:7% 7.5%;"
  "background:repeating-radial-gradient(circle at 115% 50%,#ffffff07 0 1px,transparent 1px 9px),radial-gradient(120% 90% at 0 0,#47434f,transparent 60%),radial-gradient(90% 120% at 100% 100%,#6a4f33,transparent 60%),linear-gradient(135deg,#1d1c22,#2c2721);box-shadow:0 30px 60px -28px #000,inset 0 0 0 1px #ffffff14}"
  ".fc::after{content:'';position:absolute;inset:0;background:" + GRAIN + ";opacity:.25;mix-blend-mode:overlay;pointer-events:none}"
  ".bk{transform:rotateY(180deg);padding:0}.sheen{position:absolute;inset:-40%;background:linear-gradient(115deg,transparent 40%,#ffffff12 50%,transparent 60%);animation:sh 7s ease-in-out infinite;pointer-events:none}@keyframes sh{0%,100%{transform:translateX(-30%)}50%{transform:translateX(30%)}}"
  ".top{display:flex;justify-content:space-between;align-items:center}.chip{width:15%;aspect-ratio:1.3;border-radius:6px;background:linear-gradient(90deg,transparent 32%,#0003 33% 34%,transparent 35% 65%,#0003 66% 67%,transparent 68%),linear-gradient(#0000 45%,#0003 46% 54%,#0000 55%),linear-gradient(135deg,#e9cf98,#a8834a)}"
  ".top svg{width:9%;fill:none;stroke:#f1ece3aa;stroke-width:1.6;stroke-linecap:round}.top b{font:600 11px " + MONO + ";letter-spacing:.2em;opacity:.7}"
  ".num{margin-top:13%;font:500 clamp(15px,4.6vw,21px) " + MONO + ";letter-spacing:.04em;display:flex;gap:.7em;white-space:nowrap}.gp{display:flex}.sl{display:inline-grid;width:1ch;height:1.3em;overflow:hidden}.sl i{grid-area:1/1;font-style:normal;line-height:1.3em}"
  ".sl i.in{animation:si .45s " + EZ + "}.sl i.out{animation:so .35s forwards}@keyframes si{from{transform:translateY(90%);opacity:0}}@keyframes so{to{transform:translateY(-90%);opacity:0}}"
  ".bot{position:absolute;left:7.5%;right:7.5%;bottom:9%;display:flex;justify-content:space-between;gap:12px}.bot small,.bk small{display:block;font:500 9px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;opacity:.55;margin-bottom:4px}"
  ".bot b{font:500 clamp(11px,3.4vw,14px) " + MONO + ";letter-spacing:.06em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block;max-width:12em}"
  ".fo{position:absolute;left:0;top:0;width:0;height:0;border:1px solid #f1ece380;border-radius:9px;opacity:0;pointer-events:none;transition:all .55s " + EZ + "}"
  ".mag{display:block;height:20%;margin-top:9%;background:#0b0b0d}.sig{display:flex;align-items:center;justify-content:flex-end;margin:7% 7.5% 0;height:17%;padding:0 12px;border-radius:5px;background:repeating-linear-gradient(-45deg,#ece5d6 0 6px,#ddd3c0 6px 12px);color:#17130d;font:600 15px " + MONO + ";letter-spacing:.18em}.bk small{margin:6% 7.5% 0}"
  ".fm{width:100%}.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.note{margin:10px 0 0;text-align:center;font-size:11.5px;color:#77747d}",
  '<div class="wrap"><div class="cdw" aria-hidden="true"><div class="cd" id="cd"><div class="fc fr"><i class="sheen"></i><div class="top"><span class="chip"></span><b>DEMO</b><svg viewBox="0 0 24 24"><path d="M8 7a7 7 0 0 1 0 10M12 5a10 10 0 0 1 0 14M16 3a13 13 0 0 1 0 18"/></svg></div>'
  '<div class="num" id="num">' + ''.join('<span class="gp">' + '<span class="sl"><i>&bull;</i></span>' * 4 + '</span>' for _ in range(4)) + '</div>'
  '<div class="bot"><div id="nmb"><small>Card holder</small><b id="nmv">Your name</b></div><div id="exb"><small>Expires</small><b id="exv">MM/YY</b></div></div><i class="fo" id="fo"></i></div>'
  '<div class="fc bk"><i class="mag"></i><div class="sig"><b id="cvv">&bull;&bull;&bull;</b></div><small>Sample card for demonstration only</small></div></div></div>'
  '<form class="fm" id="fm" novalidate autocomplete="off"><h2>Add a card</h2><p>The preview updates as you type.</p>'
  '<label class="fl" data-k="cn"><span>Card number</span><input id="cn" inputmode="numeric" maxlength="19" placeholder="0000 0000 0000 0000"></label>'
  '<label class="fl" data-k="nm"><span>Name on card</span><input id="nm" placeholder="As printed on the card"></label>'
  '<div class="two"><label class="fl" data-k="ex"><span>Expiry</span><input id="ex" inputmode="numeric" maxlength="5" placeholder="MM/YY"></label><label class="fl" data-k="cv"><span>Security code</span><input id="cv" inputmode="numeric" maxlength="4" placeholder="123"></label></div>'
  '<button class="btn" id="sb" type="submit">Save card</button><p class="note">Sample form. Nothing you type is stored or sent.</p></form></div>',
  r'''const cn=$('#cn'),nm=$('#nm'),ex=$('#ex'),cv=$('#cv'),cd=$('#cd'),fo=$('#fo'),SL=$$('.sl'),sb=$('#sb');
function roll(s,ch){const o=s.lastElementChild;if(o&&o.textContent===ch&&!o.classList.contains('out'))return;const i=document.createElement('i');i.textContent=ch;s.appendChild(i);if(o){if(RM)o.remove();else{o.classList.add('out');setTimeout(()=>o.remove(),380)}}if(!RM)i.classList.add('in')}
function upNum(){const d=cn.value.replace(/\D/g,'').slice(0,16);cn.value=d.replace(/(.{4})(?=.)/g,'$1 ');SL.forEach((s,k)=>roll(s,d[k]||'\u2022'))}
function upEx(){let d=ex.value.replace(/\D/g,'').slice(0,4);if(d.length===1&&+d>1)d='0'+d;ex.value=d.length>2?d.slice(0,2)+'/'+d.slice(2):d;$('#exv').textContent=ex.value||'MM/YY'}
cn.addEventListener('input',upNum);ex.addEventListener('input',upEx);
nm.addEventListener('input',()=>{$('#nmv').textContent=nm.value.trim()||'Your name'});
cv.addEventListener('input',()=>{cv.value=cv.value.replace(/\D/g,'').slice(0,4);$('#cvv').textContent=cv.value?cv.value.replace(/./g,'\u2022').slice(0,-1)+cv.value.slice(-1):'\u2022\u2022\u2022'});
const TG={cn:$('#num'),nm:$('#nmb'),ex:$('#exb')};
function act(k){$$('.fl').forEach(f=>f.classList.toggle('is',f.dataset.k===k&&LIVE));cd.classList.toggle('flip',k==='cv');const el=TG[k];
 if(!el){fo.style.opacity=0;return}fo.style.left=(el.offsetLeft-8)+'px';fo.style.top=(el.offsetTop-6)+'px';fo.style.width=(el.offsetWidth+16)+'px';fo.style.height=(el.offsetHeight+12)+'px';fo.style.opacity=1}
[cn,nm,ex,cv].forEach(i=>{const k=i.closest('.fl').dataset.k;i.addEventListener('focus',()=>act(k));i.addEventListener('blur',()=>setTimeout(()=>{if(![cn,nm,ex,cv].includes(document.activeElement))act(null)},0))});
$('#fm').addEventListener('submit',e=>{e.preventDefault();act(null);sb.textContent='Saved (demo)';setTimeout(()=>sb.textContent='Save card',1800)});
if(RM)cd.style.transition=fo.style.transition='none';
function reset(){[cn,nm,ex,cv].forEach(i=>{i.value='';i.dispatchEvent(new Event('input'))});act(null)}
function run(){reset();later(()=>{act('cn');typeInto(cn,'4242424242424242',65,()=>later(()=>{act('nm');typeInto(nm,'Avery Lin',75,()=>later(()=>{act('ex');typeInto(ex,'0829',120,()=>later(()=>{act('cv');typeInto(cv,'123',150,()=>later(()=>act(null),1100))},450))},450))},450))},400)}
run();demo(run,9400);''')

F("form-ruler-scale-picker", "Ruler Scale Picker",
  "A budget picker built like a measuring tape: drag or fling the ruler under a fixed needle, it glides with friction and snaps to the nearest step while the large figure counts along.",
  ["form", "slider", "ruler", "inertia", "canvas"],
  [("STEP ($50)", "value per tick"), ("PX (12)", "pixels between ticks"), ("range ($0 to $10,000)", "min and max"), ("friction (0.9)", "fling decay per frame")],
  ".val{display:flex;align-items:baseline;justify-content:center;gap:6px;margin:6px 0 16px;font-variant-numeric:tabular-nums}.val span{font:400 26px " + SERIF + ";color:#8d8a93}"
  ".val b{font:400 clamp(44px,13vw,64px)/1 " + SERIF + ";letter-spacing:-.03em}.val small{font-size:13px;color:#8d8a93}"
  ".rl{position:relative;height:76px;border-radius:14px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;touch-action:none;cursor:grab;outline-offset:3px;-webkit-mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent);mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)}"
  ".rl:active{cursor:grabbing}.rl canvas{position:absolute;inset:0;width:100%;height:100%}.nd{position:absolute;left:50%;top:8px;bottom:8px;width:2px;margin-left:-1px;border-radius:2px;background:var(--ac);box-shadow:0 0 14px #d9b27c88}"
  ".nd::before{content:'';position:absolute;top:-6px;left:-4px;border:5px solid transparent;border-top-color:var(--ac)}"
  ".pr{display:flex;gap:8px;margin-top:16px}.pr button{flex:1;height:36px;border-radius:10px;border:1px solid #2a2a31;background:none;font-size:13px;color:#b8b4bd;transition:border-color .3s,color .3s,background .3s}.pr button:hover{border-color:#d9b27c88;color:#fff}.pr button[aria-pressed=true]{background:#d9b27c1c;border-color:var(--ac);color:#fff}",
  '<div class="fm"><h2>Monthly budget</h2><p>Drag or fling the ruler, or focus it and use the arrow keys.</p><div class="val" aria-hidden="true"><span>$</span><b id="vb">2,400</b><small>/ month</small></div>'
  '<div class="rl" id="rl" role="slider" tabindex="0" aria-label="Monthly budget" aria-valuemin="0" aria-valuemax="10000" aria-valuenow="2400"><canvas id="rc"></canvas><i class="nd"></i></div>'
  '<div class="pr">' + ''.join(f'<button type="button" data-v="{v}" aria-pressed="false">${l}</button>' for v, l in [(1000, "1k"), (2500, "2.5k"), (5000, "5k"), (8000, "8k")]) + '</div></div>',
  INERT + r'''const rl=$('#rl'),cv=$('#rc'),g=cv.getContext('2d'),vb=$('#vb'),PB=$$('.pr button');const STEP=50,PX=12,MAX=10000/STEP;let W=0,H=0,dpr=1;
const fmt=v=>v.toLocaleString('en-US');
function fit(){dpr=Math.min(devicePixelRatio||1,2);W=rl.clientWidth;H=rl.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);render(I.s.p,true)}
function render(p,settled){g.clearRect(0,0,W,H);const c=W/2,span=Math.ceil(c/PX)+1;g.textAlign='center';g.font='500 10px ui-monospace,Menlo,monospace';
 for(let u=Math.floor(p)-span;u<=Math.ceil(p)+span;u++){if(u<0||u>MAX)continue;const x=c+(u-p)*PX,dist=Math.abs(x-c)/c,a=clamp(1-dist*.85,0,1),mj=u%10===0,md=u%5===0,h=mj?30:md?20:12;
  g.strokeStyle=`rgba(236,232,225,${(mj?.9:.45)*a})`;g.lineWidth=mj?1.5:1;g.beginPath();g.moveTo(x,H-12);g.lineTo(x,H-12-h);g.stroke();
  if(mj){g.fillStyle=`rgba(236,232,225,${.7*a})`;g.fillText((u*STEP/1000)+'k',x,16)}}
 const v=clamp(Math.round(p),0,MAX)*STEP;vb.textContent=fmt(v);if(settled){rl.setAttribute('aria-valuenow',v);rl.setAttribute('aria-valuetext','$'+fmt(v)+' per month');PB.forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===v))}}
const I=Inertia({v:2400/STEP,min:0,max:MAX,render});I.bind(rl,'x',()=>PX);
rl.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1,PageUp:10,PageDown:-10}[e.key];const cur=I.s.tgt!==null?I.s.tgt:Math.round(I.s.p);
 if(m){e.preventDefault();I.to(cur+m)}else if(e.key==='Home'){e.preventDefault();I.to(0)}else if(e.key==='End'){e.preventDefault();I.to(MAX)}});
PB.forEach(b=>b.addEventListener('click',()=>I.to(+b.dataset.v/STEP)));
addEventListener('resize',fit);fit();
demo(()=>I.to(Math.round(Math.random()*160+10)),2300);''')

S_FULL = "Spent the morning sketching the new reading room. North light, oak shelves, one long table, and nowhere to plug in a laptop. Calmest room we have drawn in years."
S_CUT = "Spent the morning sketching the new reading room. North light, oak shelves, one long table, and nowhere to plug in a laptop."
F("form-char-ring-composer", "Character Ring Composer",
  "A post composer with a growing text area and a ring that fills as you write, turning amber with a countdown near the limit, red when over, while the overflowing characters are highlighted in place.",
  ["form", "textarea", "counter", "ring", "composer"],
  [("LIMIT (140)", "maximum characters"), ("WARN (20)", "characters left when the ring turns amber"), ("ring (r 15)", "SVG progress ring size"), ("feed", "posted items kept above the composer (2)")],
  ".feed{display:grid;gap:10px}.fi{display:flex;gap:12px;padding:12px;border-radius:14px;background:#1b1b20;font-size:14px;line-height:1.5;overflow:hidden}.fi small{display:block;font-size:11.5px;color:#77747d;margin-bottom:3px}"
  ".cp{display:flex;gap:12px;margin-top:12px;padding:12px;border-radius:16px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;transition:box-shadow .3s}.cp:focus-within{box-shadow:inset 0 0 0 1px var(--ac),0 0 0 4px #d9b27c1f}"
  ".av{flex:none;width:36px;height:36px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f3d7b5,#a0623a)}.ta{position:relative;flex:1;min-width:0}"
  ".ta textarea,.mir{display:block;width:100%;margin:0;padding:7px 0;border:0;font:400 15.5px/1.5 " + SANS + ";white-space:pre-wrap;overflow-wrap:anywhere;word-break:normal}"
  ".ta textarea{position:relative;z-index:1;resize:none;background:none;outline:0;overflow:hidden;min-height:38px}.ta textarea::placeholder{color:#5d5a63}"
  ".mir{position:absolute;inset:0;color:transparent;pointer-events:none}.mir mark{background:#ff6b7a44;color:transparent;border-radius:3px}"
  ".tl{display:flex;justify-content:space-between;align-items:center;margin-top:12px}.tools{display:flex;gap:4px}.tools button{width:34px;height:34px;border:0;border-radius:10px;background:none;color:var(--ac);display:grid;place-items:center}.tools button:hover{background:#d9b27c18}"
  ".tools svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}"
  ".ct{display:flex;align-items:center;gap:12px}.rg{position:relative;width:30px;height:30px;transition:transform .45s " + EZ + "}.rg svg{width:100%;height:100%;transform:rotate(-90deg)}.rg circle{fill:none;stroke-width:2.6}.rg .bgc{stroke:#2a2a31}"
  ".rg .fg{stroke:var(--ac);stroke-linecap:round;stroke-dasharray:94.25;stroke-dashoffset:94.25;transition:stroke-dashoffset .3s " + EZ + ",stroke .3s}"
  ".rg span{position:absolute;inset:0;display:grid;place-items:center;font:600 10px " + MONO + ";opacity:0;transition:opacity .3s}.warn .rg{transform:scale(1.22)}.warn .rg span{opacity:1}.warn .rg .fg{stroke:#f0b24a}"
  ".over .rg .fg{stroke:#ff6b7a}.over .rg span{color:#ff8a96}.bump{animation:bp .35s}@keyframes bp{40%{transform:scale(1.4)}}"
  ".sep{width:1px;height:22px;background:#2a2a31}.ct .btn{width:auto;height:36px;padding:0 18px;border-radius:999px;font-size:14px}",
  '<form class="fm" id="fm"><h2>New post</h2><p>Keep it short. Posts are limited to 140 characters.</p><div class="feed" id="feed" aria-live="polite"></div>'
  '<div class="cp"><i class="av" aria-hidden="true"></i><div class="ta"><div class="mir" id="mir" aria-hidden="true"></div><textarea id="tx" rows="1" placeholder="What are you working on?" aria-label="Write a post" aria-describedby="left"></textarea></div></div>'
  '<div class="tl"><div class="tools"><button type="button" aria-label="Add image"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/></svg></button>'
  '<button type="button" aria-label="Add poll"><svg viewBox="0 0 24 24"><path d="M5 20V10M12 20V4M19 20v-7"/></svg></button><button type="button" aria-label="Add location"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></button></div>'
  '<div class="ct" id="ct"><div class="rg" id="rg"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="bgc" cx="18" cy="18" r="15"/><circle class="fg" id="fg" cx="18" cy="18" r="15"/></svg><span id="left"></span></div><i class="sep"></i><button class="btn" id="post" type="submit" disabled>Post</button></div></div></form>',
  r'''const LIMIT=140,WARN=20,C=94.25,tx=$('#tx'),mir=$('#mir'),fg=$('#fg'),lf=$('#left'),ct=$('#ct'),rg=$('#rg'),post=$('#post'),feed=$('#feed');let wasOver=false;
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function upd(){const v=tx.value,n=[...v].length,left=LIMIT-n;tx.style.height='auto';tx.style.height=tx.scrollHeight+'px';
 mir.innerHTML=esc(v.slice(0,LIMIT))+(n>LIMIT?'<mark>'+esc(v.slice(LIMIT))+'</mark>':'')+'\u200b';
 fg.style.strokeDashoffset=C*(1-Math.min(n/LIMIT,1));ct.classList.toggle('warn',left<=WARN);ct.classList.toggle('over',left<0);lf.textContent=left<=WARN?left:'';
 lf.setAttribute('aria-label',left>=0?left+' characters left':(-left)+' characters over the limit');
 if(left<0&&!wasOver&&!RM){rg.classList.remove('bump');void rg.offsetWidth;rg.classList.add('bump')}wasOver=left<0;post.disabled=!v.trim()||left<0}
tx.addEventListener('input',upd);
$('#fm').addEventListener('submit',e=>{e.preventDefault();if(post.disabled)return;const it=document.createElement('div');it.className='fi';it.innerHTML='<i class="av"></i><div><small>You &middot; just now</small></div>';$('div',it).appendChild(document.createTextNode(tx.value.trim()));
 feed.prepend(it);while(feed.children.length>2)feed.lastElementChild.remove();if(!RM){const h=it.offsetHeight;it.animate([{height:'0px',opacity:0,transform:'translateY(10px)',paddingTop:'0px',paddingBottom:'0px'},{height:h+'px',opacity:1,transform:'none'}],{duration:600,easing:'cubic-bezier(.16,1,.3,1)'})}
 tx.value='';upd()});
tx.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.metaKey||e.ctrlKey)){e.preventDefault();$('#fm').requestSubmit()}});
upd();const FULL=''' + json.dumps(S_FULL) + r''',CUT=''' + json.dumps(S_CUT) + r''';
function back(done){const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}tx.value=tx.value.slice(0,-1);upd();if(tx.value.length<=CUT.length){clearInterval(id);later(done,500)}},28);_stop.push(()=>clearInterval(id))}
function run(){typeInto(tx,FULL,34,()=>later(()=>back(()=>$('#fm').requestSubmit()),1300))}
later(run,500);demo(run,12000);''')

HRS = [str(h) for h in range(1, 13)]
MINS = [f"{m:02d}" for m in range(0, 60, 5)]
D("form-wheel-time-picker", "3D Wheel Time Picker", FORM,
  "A pickup time picker made of three rotating drums for hour, minute and AM or PM: drag, fling or scroll each one and it spins on a cylinder with friction and settles on the nearest value under a glass lens.",
  ["form", "time-picker", "3d", "wheel", "inertia"],
  [("ITEM (36px)", "row height on the drum"), ("ANG (20deg)", "angle between rows"), ("R", "drum radius, from row height and angle"), ("values", "hours 1 to 12, minutes in steps of 5, AM and PM")],
  FCARD + ".wh{position:relative;display:flex;justify-content:center;align-items:center;gap:6px;height:min(190px,52vh);margin:4px 0 18px;border-radius:16px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;overflow:hidden;"
  "-webkit-mask:linear-gradient(transparent,#000 22%,#000 78%,transparent);mask:linear-gradient(transparent,#000 22%,#000 78%,transparent)}"
  ".col{position:relative;width:70px;height:100%;perspective:700px;touch-action:none;cursor:grab;border-radius:10px;outline-offset:-4px}.col.ap{width:60px}.col:active{cursor:grabbing}"
  ".col span{position:absolute;left:0;right:0;top:50%;height:36px;margin-top:-18px;display:grid;place-items:center;font:400 24px " + SERIF + ";font-variant-numeric:tabular-nums;color:#77747d;backface-visibility:hidden;transition:color .2s}.col span.on{color:#f4efe6}.ap span{font:600 15px " + SANS + ";letter-spacing:.06em}"
  ".colon{font:400 24px " + SERIF + ";color:#77747d;margin:0 -2px 4px}.lens{position:absolute;left:10px;right:10px;top:50%;height:40px;margin-top:-20px;border-radius:10px;background:#ffffff09;box-shadow:inset 0 0 0 1px #ffffff14;pointer-events:none}"
  "#sum{font-size:14px;color:#b8b4bd}#sum b{color:#f4efe6;font-weight:600}",
  '<div class="fm"><h2>Pickup time</h2><p id="sum" aria-live="polite">Ready at <b>7:30 PM</b></p><div class="wh"><i class="lens" aria-hidden="true"></i>'
  '<div class="col" id="c0" role="spinbutton" tabindex="0" aria-label="Hour"></div><span class="colon" aria-hidden="true">:</span><div class="col" id="c1" role="spinbutton" tabindex="0" aria-label="Minute"></div><div class="col ap" id="c2" role="spinbutton" tabindex="0" aria-label="AM or PM"></div></div>'
  '<button class="btn" id="cf" type="button">Confirm pickup</button></div>',
  (TYPE + INERT + r'''const V=[''' + json.dumps(HRS) + ',' + json.dumps(MINS) + r''',["AM","PM"]],ITEM=36,ANG=20,R=ITEM/2/Math.tan(ANG/2*Math.PI/180),sum=$('#sum'),cf=$('#cf');
const cols=V.map((vals,c)=>{const el=$('#c'+c);el.innerHTML=vals.map(v=>`<span>${v}</span>`).join('');const it=$$('span',el);
 const o={el,vals,it,render(p,settled){it.forEach((s,k)=>{const a=(k-p)*ANG;if(Math.abs(a)>95){s.style.visibility='hidden';return}s.style.visibility='';s.style.transform=`translateZ(${-R}px) rotateX(${-a}deg) translateZ(${R}px)`;s.style.opacity=Math.max(.08,Math.cos(a*Math.PI/180)**2);s.classList.toggle('on',Math.abs(k-p)<.5)});
  const i=clamp(Math.round(p),0,vals.length-1);el.setAttribute('aria-valuenow',i);el.setAttribute('aria-valuetext',vals[i]);el.setAttribute('aria-valuemin',0);el.setAttribute('aria-valuemax',vals.length-1);summary()}};
 o.I=Inertia({v:[6,6,1][c],min:0,max:vals.length-1,render:(p,s)=>o.render(p,s)});o.I.bind(el,'y',()=>ITEM);
 el.addEventListener('keydown',e=>{const m={ArrowDown:1,ArrowUp:-1,PageDown:3,PageUp:-3}[e.key];const cur=o.I.s.tgt!==null?o.I.s.tgt:Math.round(o.I.s.p);if(m){e.preventDefault();o.I.to(cur+m)}else if(e.key==='Home'){e.preventDefault();o.I.to(0)}else if(e.key==='End'){e.preventDefault();o.I.to(vals.length-1)}});
 return o});
function val(o){return o.vals[clamp(Math.round(o.I?o.I.s.p:0),0,o.vals.length-1)]}
function summary(){if(cols.length<3||!cols[2].I)return;sum.innerHTML=`Ready at <b>${val(cols[0])}:${val(cols[1])} ${val(cols[2])}</b>`}
cols.forEach(o=>o.render(o.I.s.p,true));
cf.addEventListener('click',()=>{cf.textContent=`Confirmed for ${val(cols[0])}:${val(cols[1])} ${val(cols[2])}`;setTimeout(()=>cf.textContent='Confirm pickup',2000)});
demo(()=>cols.forEach((o,c)=>later(()=>o.I.to(c===2?Math.round(Math.random()):Math.floor(Math.random()*12)),c*160)),2500);'''),
  bg=FBG)

RANK = [("Speed", "Pages load in under a second", 30), ("Price", "Fair, simple and predictable", 150), ("Design", "Calm, considered interfaces", 280), ("Support", "Real people, quick replies", 200), ("Privacy", "Your data stays yours", 340)]
F("form-drag-rank-list", "Drag-to-Rank List",
  "A ranking question where rows lift with a soft shadow as you drag them, the others glide out of the way and the rank numbers roll to their new values; it also works fully from the keyboard.",
  ["form", "drag-and-drop", "sortable", "ranking", "accessible"],
  [("RANK", "label, hint and hue of each row"), ("ROW (48px + 8px gap)", "row height and spacing"), ("glide (.5s cubic-bezier(.16,1,.3,1))", "reorder timing"), ("keys", "Space to grab or drop, arrows to move, Escape to drop")],
  ".ls{position:relative;list-style:none;margin:0;padding:0}"
  ".ls li{position:absolute;left:0;right:0;top:0;height:48px;display:grid;grid-template-columns:26px 28px 1fr auto;align-items:center;gap:10px;padding:0 12px;border-radius:12px;background:#1b1b20;box-shadow:inset 0 0 0 1px #ffffff0d;"
  "transition:transform .5s " + EZ + ",box-shadow .3s,background .3s;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none;outline-offset:2px}"
  ".ls li.drag,.ls li.lift,.ls li.grab{z-index:3;background:#24242a;box-shadow:inset 0 0 0 1px var(--ac),0 22px 40px -14px #000d}.ls li.drag{transition:box-shadow .3s,background .3s;cursor:grabbing}"
  ".no{display:inline-grid;overflow:hidden;width:22px;height:22px;border-radius:7px;background:#2a2a31;font:600 12px/22px " + MONO + ";text-align:center}.no i{grid-area:1/1;font-style:normal}"
  ".r1 .no{background:var(--ac);color:#17130d}.no i.in{animation:ni .45s " + EZ + "}.no i.out{animation:no .35s forwards}@keyframes ni{from{transform:translateY(100%)}}@keyframes no{to{transform:translateY(-100%)}}"
  ".ic{width:28px;height:28px;border-radius:9px;background:linear-gradient(140deg,hsl(var(--h) 50% 64%),hsl(var(--h) 42% 36%))}.ls b{font-size:14px;font-weight:600;display:block}.ls small{display:block;font-size:12px;color:#8d8a93;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".ls li>div{min-width:0}.hd{width:16px;height:16px;color:#5d5a63}.hd svg{width:100%;height:100%;fill:currentColor}",
  '<div class="fm"><h2>What matters most to you?</h2><p>Drag to rank. With a keyboard, focus a row, press Space, then use the arrow keys.</p><ol class="ls" id="ls" aria-label="Priorities, most important first">'
  + ''.join(f'<li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>{k + 1}</i></span><i class="ic" style="--h:{h}" aria-hidden="true"></i><div><b>{t}</b><small>{d}</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li>' for k, (t, d, h) in enumerate(RANK))
  + '</ol><p class="sr" id="live" aria-live="assertive"></p></div>',
  r'''const ls=$('#ls'),L=$$('li',ls),live=$('#live');let ord=L.map((_,i)=>i),grab=-1;const GAP=8;
const ROW=()=>L[0].offsetHeight+GAP,name=el=>$('b',el).textContent;
function setNo(el,n){const b=$('.no',el),o=b.lastElementChild;if(o&&o.textContent==String(n)&&!o.classList.contains('out'))return;const i=document.createElement('i');i.textContent=n;b.appendChild(i);if(o){if(RM)o.remove();else{o.classList.add('out');setTimeout(()=>o.remove(),360)}}if(!RM)i.classList.add('in');el.classList.toggle('r1',n===1)}
function lay(skip){const r=ROW();ls.style.height=(L.length*r-GAP)+'px';ord.forEach((id,pos)=>{const el=L[id];if(el!==skip)el.style.transform=`translateY(${pos*r}px)`;setNo(el,pos+1);el.setAttribute('aria-label',`${name(el)}, rank ${pos+1} of ${L.length}`)})}
function move(id,to){const from=ord.indexOf(id);to=clamp(to,0,L.length-1);if(from===to)return false;ord.splice(from,1);ord.splice(to,0,id);return true}
L.forEach((el,id)=>{let sy=0,base=0,on=false;
 el.addEventListener('pointerdown',e=>{if(e.button)return;on=true;sy=e.clientY;base=ord.indexOf(id)*ROW();el.classList.add('drag');el.style.transform=`translateY(${base}px) scale(1.02)`;try{el.setPointerCapture(e.pointerId)}catch(_){}});
 el.addEventListener('pointermove',e=>{if(!on)return;const r=ROW(),y=clamp(base+e.clientY-sy,-8,(L.length-1)*r+8);el.style.transform=`translateY(${y}px) scale(1.02)`;if(move(id,Math.round(y/r)))lay(el)});
 const up=()=>{if(!on)return;on=false;el.classList.remove('drag');lay();live.textContent=`${name(el)} moved to rank ${ord.indexOf(id)+1}`};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
 el.addEventListener('keydown',e=>{const pos=ord.indexOf(id);
  if(e.key===' '||e.key==='Enter'){e.preventDefault();if(grab===id){grab=-1;el.classList.remove('grab');live.textContent=`${name(el)} dropped at rank ${pos+1}`}else{if(grab>=0)L[grab].classList.remove('grab');grab=id;el.classList.add('grab');live.textContent=`${name(el)} grabbed, rank ${pos+1}. Use the arrow keys to move it.`}return}
  if(e.key==='Escape'&&grab===id){grab=-1;el.classList.remove('grab');return}
  const d=e.key==='ArrowUp'?-1:e.key==='ArrowDown'?1:0;if(!d)return;e.preventDefault();
  if(grab===id){if(move(id,pos+d)){lay();live.textContent=`${name(el)}, rank ${ord.indexOf(id)+1}`}}else{const n=ord[clamp(pos+d,0,L.length-1)];L[n].focus()}})});
addEventListener('resize',()=>lay());
if(RM)L.forEach(el=>el.style.transition='none');
lay();
demo(()=>{const id=Math.floor(Math.random()*L.length),pos=ord.indexOf(id);let to=Math.floor(Math.random()*L.length);if(to===pos)to=(pos+2)%L.length;const el=L[id];el.classList.add('lift');later(()=>{move(id,to);lay();later(()=>el.classList.remove('lift'),650)},260)},2100);''')

BINS = 36
F("form-histogram-range", "Histogram Price Range",
  "A two-handle price filter sitting on a histogram of results: bars inside the range light up, handles show their value, and the match count and number boxes update as you drag.",
  ["form", "range", "dual-slider", "histogram", "filter"],
  [("BINS (36)", "histogram columns"), ("range ($0 to $1,000, step 10)", "min, max and step"), ("MINGAP ($50)", "closest the handles may get"), ("data", "sample distribution generated in code")],
  ".hg{display:flex;align-items:flex-end;gap:2px;height:72px;margin:6px 4px 0}.hg i{flex:1;border-radius:2px 2px 0 0;background:#2a2a31;transition:background .3s}.hg i.on{background:linear-gradient(#e7c693,#b58c55)}"
  ".tr{position:relative;height:28px;margin:0 4px;touch-action:none;cursor:pointer}.tr::before{content:'';position:absolute;left:0;right:0;top:13px;height:2px;border-radius:2px;background:#2a2a31}"
  ".fill{position:absolute;top:13px;height:2px;background:var(--ac)}"
  ".th{position:absolute;top:4px;width:20px;height:20px;margin-left:-10px;border-radius:50%;border:0;padding:0;background:#f4efe6;box-shadow:0 0 0 5px #d9b27c26,0 4px 12px #0008;transition:box-shadow .3s,transform .3s " + EZ + ";touch-action:none}.th:hover,.th.act{transform:scale(1.12);box-shadow:0 0 0 7px #d9b27c33,0 4px 12px #0008}"
  ".tip{position:absolute;bottom:30px;left:50%;transform:translate(-50%,6px);padding:4px 8px;border-radius:7px;background:#f4efe6;color:#17130d;font:600 12px " + MONO + ";white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .25s,transform .35s " + EZ + "}"
  ".th:hover .tip,.th:focus-visible .tip,.th.act .tip{opacity:1;transform:translate(-50%,0)}"
  ".io{display:flex;align-items:center;gap:12px;margin-top:18px}.io .fl{flex:1;margin:0}.io>span{color:#5d5a63}.io .fl input{font-variant-numeric:tabular-nums}"
  "#cnt b{color:#f4efe6;font-weight:600}",
  '<div class="fm"><h2>Price per night</h2><p id="cnt" aria-live="polite"></p><div class="hg" id="hg" aria-hidden="true"></div><div class="tr" id="tr"><i class="fill" id="fill"></i>'
  '<button class="th" id="t0" type="button" role="slider" aria-label="Minimum price"><span class="tip"></span></button><button class="th" id="t1" type="button" role="slider" aria-label="Maximum price"><span class="tip"></span></button></div>'
  '<div class="io"><label class="fl"><span>Minimum ($)</span><input id="i0" inputmode="numeric"></label><span aria-hidden="true">&ndash;</span><label class="fl"><span>Maximum ($)</span><input id="i1" inputmode="numeric"></label></div></div>',
  r'''const BINS=''' + str(BINS) + r''',MAX=1000,STEP=10,MINGAP=50,hg=$('#hg'),tr=$('#tr'),fill=$('#fill'),T=[$('#t0'),$('#t1')],IN=[$('#i0'),$('#i1')],cnt=$('#cnt');
const H=Array.from({length:BINS},(_,k)=>Math.round(44*Math.exp(-(((k-10)/6)**2))+20*Math.exp(-(((k-24)/4)**2))+4+3*Math.sin(k*1.7)+2));const HM=Math.max(...H);
hg.innerHTML=H.map(h=>`<i style="height:${Math.max(4,h/HM*100)}%"></i>`).join('');const BAR=$$('i',hg);
let v=[180,620],shown=[180,620],raf=0;
function draw(){const a=shown[0]/MAX*100,b=shown[1]/MAX*100;T[0].style.left=a+'%';T[1].style.left=b+'%';fill.style.left=a+'%';fill.style.width=(b-a)+'%';
 const r0=Math.round(shown[0]/STEP)*STEP,r1=Math.round(shown[1]/STEP)*STEP;$('.tip',T[0]).textContent='$'+r0;$('.tip',T[1]).textContent='$'+r1;
 let n=0;BAR.forEach((e,k)=>{const lo=k/BINS*MAX,hi=(k+1)/BINS*MAX,ov=clamp((Math.min(hi,r1)-Math.max(lo,r0))/(hi-lo),0,1);e.classList.toggle('on',ov>.5);n+=H[k]*ov});
 cnt.innerHTML=`<b>${Math.round(n*3)}</b> stays from $${r0} to $${r1}`;
 T.forEach((t,i)=>{t.setAttribute('aria-valuemin',i?r0+MINGAP:0);t.setAttribute('aria-valuemax',i?MAX:r1-MINGAP);t.setAttribute('aria-valuenow',i?r1:r0);t.setAttribute('aria-valuetext','$'+(i?r1:r0))});
 IN.forEach((x,i)=>{if(document.activeElement!==x)x.value=i?r1:r0})}
function tick(){raf=0;let more=false;for(let i=0;i<2;i++){shown[i]=RM?v[i]:lerp(shown[i],v[i],.2);if(Math.abs(shown[i]-v[i])<.5)shown[i]=v[i];else more=true}draw();if(more)raf=requestAnimationFrame(tick)}
const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
function set(i,x,snap){x=Math.round(x/STEP)*STEP;x=i?clamp(x,v[0]+MINGAP,MAX):clamp(x,0,v[1]-MINGAP);v[i]=x;if(snap)shown[i]=x;kick()}
const at=e=>{const r=tr.getBoundingClientRect();return clamp((e.clientX-r.left)/r.width,0,1)*MAX};let dg=-1;
tr.addEventListener('pointerdown',e=>{const x=at(e);dg=Math.abs(x-v[0])<Math.abs(x-v[1])?0:1;if(e.target.closest('.th'))dg=T.indexOf(e.target.closest('.th'));T[dg].classList.add('act');T[dg].focus({preventScroll:true});set(dg,x,!!e.target.closest('.th'));try{tr.setPointerCapture(e.pointerId)}catch(_){}});
tr.addEventListener('pointermove',e=>{if(dg>=0)set(dg,at(e),true)});
const end=()=>{if(dg>=0)T[dg].classList.remove('act');dg=-1};tr.addEventListener('pointerup',end);tr.addEventListener('pointercancel',end);
T.forEach((t,i)=>t.addEventListener('keydown',e=>{const m={ArrowRight:STEP,ArrowUp:STEP,ArrowLeft:-STEP,ArrowDown:-STEP,PageUp:100,PageDown:-100}[e.key];if(m){e.preventDefault();set(i,v[i]+m)}else if(e.key==='Home'){e.preventDefault();set(i,0)}else if(e.key==='End'){e.preventDefault();set(i,MAX)}}));
IN.forEach((x,i)=>{const go=()=>{const n=parseInt(x.value.replace(/\D/g,''),10);if(!isNaN(n))set(i,n);else x.value=v[i]};x.addEventListener('change',go);x.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();go();x.blur()}})});
draw();
demo(()=>{const a=Math.round(Math.random()*45)*10,b=Math.min(MAX,a+150+Math.round(Math.random()*45)*10);T.forEach(t=>t.classList.add('act'));v[1]=Math.max(b,v[0]+MINGAP);set(0,a);set(1,b);later(()=>T.forEach(t=>t.classList.remove('act')),1200)},2600);''')

DD1 = ["a new website", "a brand identity", "a product launch", "an online shop"]
DD2 = ["under $10k", "$10k to $25k", "$25k to $50k", "over $50k"]


def ddl(i, label, opts):
    return (f'<span class="dd" id="d{i}"><button type="button" class="dv" aria-haspopup="listbox" aria-expanded="false" aria-controls="l{i}" aria-label="{label}"><span class="v">{opts[0]}</span>'
            '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="m3 4.5 3 3 3-3"/></svg></button><span class="lb" id="l' + str(i) + '" role="listbox" tabindex="-1" aria-label="' + label + '">'
            + ''.join(f'<span class="op" role="option" id="o{i}{k}" aria-selected="{str(k == 0).lower()}">{o}</span>' for k, o in enumerate(opts)) + '</span></span>')


F("form-sentence-form", "Sentence Form",
  "A conversational enquiry form written as one sentence: the blanks are inputs that grow with what you type and inline pickers that unfold beneath the words, and sending it turns the button into a personal thank-you.",
  ["form", "conversational", "inline", "listbox", "typography"],
  [("DD1 / DD2", "options for the inline pickers"), ("autosize", "inputs measure their own text or placeholder"), ("--ac", "colour of answers and underlines"), ("checks", "name required, email pattern, gentle shake on errors")],
  "body{padding:20px 0}.sf{width:min(90vw,760px)}.sn{margin:0;font:400 clamp(21px,3.7vw,40px)/1.55 " + SERIF + ";letter-spacing:-.015em;color:#cfc9bf}"
  ".fw,.dd{position:relative;display:inline-block;vertical-align:baseline}"
  ".fw input{border:0;outline:0;background:none;padding:0 2px;font:inherit;font-style:italic;color:var(--ac);min-width:2ch}.fw input::placeholder{color:#6f6a63}"
  ".ul{position:absolute;left:0;right:0;bottom:.12em;height:1px;background:repeating-linear-gradient(90deg,#77716a 0 3px,transparent 3px 6px);pointer-events:none}"
  ".ul::after{content:'';position:absolute;inset:0;background:var(--ac);transform:scaleX(0);transform-origin:0 50%;transition:transform .6s " + EZ + "}.fw:focus-within .ul::after,.fw.done .ul::after{transform:none}"
  ".bad .ul::after{background:#ff7a85;transform:none}.bad{animation:sk .45s}@keyframes sk{20%{transform:translateX(-5px)}45%{transform:translateX(4px)}70%{transform:translateX(-2px)}}"
  ".ms{position:absolute;visibility:hidden;white-space:pre;font:inherit;font-style:italic;padding:0 2px}"
  ".dv{display:inline-flex;align-items:baseline;gap:.2em;border:0;background:none;padding:0 2px;font:inherit;font-style:italic;color:var(--ac);border-bottom:1px solid #d9b27c66;border-radius:0;overflow:hidden;white-space:nowrap;vertical-align:baseline}"
  ".dv .v{display:inline-block}.dv svg{width:.5em;height:.5em;fill:none;stroke:currentColor;stroke-width:1.6;transition:transform .45s " + EZ + "}.dv[aria-expanded=true] svg{transform:rotate(180deg)}"
  ".lb{display:block;position:absolute;left:-10px;top:calc(100% + 6px);z-index:5;min-width:calc(100% + 20px);list-style:none;margin:0;padding:6px;border-radius:14px;background:#1d1c20;box-shadow:0 30px 60px -20px #000,inset 0 0 0 1px #ffffff12;"
  "font:400 15px/1.3 " + SANS + ";letter-spacing:0;color:#ece8e1;opacity:0;transform:translateY(-6px) scale(.97);transform-origin:10% 0;pointer-events:none;visibility:hidden;transition:opacity .25s,transform .45s " + EZ + ",visibility 0s .45s;white-space:nowrap;outline:0}"
  ".dd.open .lb{opacity:1;transform:none;pointer-events:auto;visibility:visible;transition:opacity .25s,transform .45s " + EZ + "}"
  ".lb .op{display:block;padding:9px 12px;border-radius:9px;cursor:pointer;transition:background .2s}.lb .op.act{background:#ffffff12}.lb .op[aria-selected=true]{color:var(--ac)}.lb .op[aria-selected=true]::after{content:' \\2713';font-size:12px}"
  ".ft{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:5vh}.ft small{font-size:13px;color:#77716a}"
  ".sb{position:relative;height:52px;padding:0 26px;border:0;border-radius:999px;background:var(--ac);color:#17130d;font-size:15px;font-weight:650;overflow:hidden;transition:transform .4s " + EZ + "}.sb:hover{transform:translateY(-2px)}"
  ".sb .t2{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:8px;padding:0 26px;white-space:nowrap;transform:translateY(100%)}.sb .t1{display:inline-block}"
  ".sb.ok .t1{transform:translateY(-160%)}.sb.ok .t2{transform:none}.sb .t1,.sb .t2{transition:transform .6s " + EZ + "}",
  '<form class="sf" id="sf" novalidate><p class="sn">Hello, my name is <span class="fw" id="fwn"><input id="nm" placeholder="your name" aria-label="Your name" autocomplete="off"><i class="ul"></i></span>,'
  ' and I&rsquo;d like help with ' + ddl(1, "Project type", DD1) + ' on a budget of ' + ddl(2, "Budget", DD2) + '. You can reach me at '
  '<span class="fw" id="fwe"><input id="em" type="email" placeholder="your email" aria-label="Your email" autocomplete="off"><i class="ul"></i></span>.</p>'
  '<span class="ms" id="ms" aria-hidden="true"></span><div class="ft"><button class="sb" id="sb" type="submit"><span class="t1">Send enquiry</span><span class="t2" id="t2" aria-hidden="true"></span></button><small id="sm" aria-live="polite">We reply within one working day.</small></div></form>',
  r'''const sf=$('#sf'),ms=$('#ms'),nm=$('#nm'),em=$('#em'),sb=$('#sb'),sm=$('#sm'),sn=$('.sn');
function fit(i){ms.style.font=getComputedStyle(i).font;ms.textContent=i.value||i.placeholder;i.style.width=(ms.offsetWidth+4)+'px';i.closest('.fw').classList.toggle('done',!!i.value)}
[nm,em].forEach(i=>{i.addEventListener('input',()=>{fit(i);i.closest('.fw').classList.remove('bad')});fit(i)});addEventListener('resize',()=>[nm,em].forEach(fit));
function DD(root){const b=$('.dv',root),lb=$('.lb',root),O=$$('.op',lb),v=$('.v',b);let a=0,open=false;
 function hi(k){a=clamp(k,0,O.length-1);O.forEach((o,j)=>o.classList.toggle('act',j===a));lb.setAttribute('aria-activedescendant',O[a].id)}
 function set(o){open=o;root.classList.toggle('open',o);b.setAttribute('aria-expanded',o);if(o){hi(O.findIndex(x=>x.getAttribute('aria-selected')==='true'));if(!LIVE)lb.focus({preventScroll:true})}}
 function pick(k){O.forEach((o,j)=>o.setAttribute('aria-selected',j===k));const w0=b.offsetWidth,old=v.textContent;v.textContent=O[k].textContent;const w1=b.offsetWidth;
  if(!RM&&old!==v.textContent){b.animate([{width:w0+'px'},{width:w1+'px'}],{duration:500,easing:'cubic-bezier(.16,1,.3,1)'});v.animate([{transform:'translateY(60%)',opacity:0},{transform:'none',opacity:1}],{duration:500,easing:'cubic-bezier(.16,1,.3,1)'})}set(false);if(!LIVE)b.focus({preventScroll:true})}
 b.addEventListener('click',()=>set(!open));O.forEach((o,k)=>{o.addEventListener('click',()=>pick(k));o.addEventListener('pointerenter',()=>hi(k))});
 lb.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();hi(a+1)}else if(e.key==='ArrowUp'){e.preventDefault();hi(a-1)}else if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(a)}else if(e.key==='Escape'||e.key==='Tab'){set(false);if(e.key==='Escape')b.focus()}});
 b.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();set(true)}});
 addEventListener('pointerdown',e=>{if(open&&!root.contains(e.target))set(false)});
 return{set,hi,pick,get a(){return a}}}
const D1=DD($('#d1')),D2=DD($('#d2'));
function bad(i){const f=i.closest('.fw');f.classList.remove('bad');void f.offsetWidth;f.classList.add('bad');}
sf.addEventListener('submit',e=>{e.preventDefault();const okN=nm.value.trim().length>1,okE=/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(em.value);
 if(!okN)bad(nm);if(!okE)bad(em);if(!okN||!okE){sm.textContent=!okN?'Please add your name.':'That email address looks incomplete.';if(!LIVE)(!okN?nm:em).focus();return}
 const first=nm.value.trim().split(/\s+/)[0];$('#t2').innerHTML='Thanks, '+first.replace(/[<>&]/g,'')+'. Talk soon <span aria-hidden="true">&#10003;</span>';const w0=sb.offsetWidth;sb.classList.add('ok');
 const w1=Math.max(w0,$('#t2').scrollWidth);sb.style.width=w1+'px';if(!RM)sb.animate([{width:w0+'px'},{width:w1+'px'}],{duration:600,easing:'cubic-bezier(.16,1,.3,1)'});sm.textContent=`Sent. We will write back to ${em.value} within one working day.`});
function reset(){nm.value=em.value='';[nm,em].forEach(fit);D1.pick(0);D2.pick(0);sb.classList.remove('ok');sb.style.width='';sm.textContent='We reply within one working day.'}
function walk(Dd,to,done){Dd.set(true);let k=0;const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}if(k<to){Dd.hi(++k)}else{clearInterval(id);later(()=>{Dd.pick(to);later(done,500)},350)}},320);_stop.push(()=>clearInterval(id))}
function run(){reset();later(()=>typeInto(nm,'Robin Vale',85,()=>later(()=>walk(D1,2,()=>walk(D2,1,()=>typeInto(em,'robin@vale.studio',60,()=>later(()=>{sf.requestSubmit()},600)))),400)),500)}
run();demo(run,14000);''')
