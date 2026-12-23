# Batch 20: six new UI categories (Navigation & Menus, Cards, Page Transitions,
# Forms & Inputs, Image & Media, Charts & Data). 80 effects, all original work:
# no brands, no external libraries, no network requests, no photos (every image is
# generated with gradients, SVG or canvas). Every interactive demo runs an auto-demo
# that stops for good on the first real pointer, wheel, touch or key input.
import json
from fx1 import fx, FX
from fx8 import page

_START = len(FX)

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

BASE = ("*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}"
        "button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}"
        ".sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}")

# Shared JS prelude: reduced-motion flag, a demo scheduler that stops on real input,
# and small math helpers.
PRE = r'''const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
'''

SCROLLABLE = "html,body{overflow:auto!important;height:auto!important}"
# Demo auto-scroll that ping-pongs and stops on real input.
AUTOSCROLL = r'''(function(){let dir=1,v=0;function as(){if(!LIVE||RM)return;v=lerp(v,dir*2.2,.04);scrollBy(0,v);const mx=document.documentElement.scrollHeight-innerHeight;if(scrollY>=mx-2&&dir>0)dir=-1;else if(scrollY<=0&&dir<0)dir=1;requestAnimationFrame(as)}requestAnimationFrame(as)})();'''


def D(slug, name, cat, summary, tags, params, style, html, js="", bg="#0b0c10", fg="#eef0f6", center=True, font=SANS):
    st = (BASE + "body{background:" + bg + ";color:" + fg + ";font-family:" + font + ";-webkit-font-smoothing:antialiased;margin:0}"
          + ("body{display:grid;place-items:center}" if center else "") + style)
    fx(slug, name, cat, summary, tags, params, page(st, html, (PRE + js.strip()) if js else ""))


# 24px stroke icons (original simple glyphs)
IC = {
    "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "folder": '<path d="M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "star": '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "heart": '<path d="M12 20s-7-4.4-9-9a4.8 4.8 0 0 1 9-3 4.8 4.8 0 0 1 9 3c-2 4.6-9 9-9 9z"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5zM3 13l9 5 9-5"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "doc": '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
    "play": '<path d="M7 4v16l13-8z"/>',
    "cart": '<path d="M3 4h2l2.4 11h10.2L20 7H6.2"/><circle cx="9" cy="19.5" r="1.5"/><circle cx="17" cy="19.5" r="1.5"/>',
}


def ic(n, cls="", size=20):
    return (f'<svg class="ico {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[n]}</svg>')


NAV = "Navigation & Menus"
CARD = "Cards"
PT = "Page Transitions"
FORM = "Forms & Inputs"
MEDIA = "Image & Media"
CHART = "Charts & Data"

# ============================================================================ NAVIGATION & MENUS
MM = [
    ("Products", "g2", [("Analytics", "Live dashboards for every team", "chart"), ("Automations", "Workflows that run themselves", "bolt"), ("Docs", "Write, review and publish", "doc"), ("Inbox", "Every message in one place", "mail")]),
    ("Solutions", "g3", [("Startups", "Move fast from day one", "star"), ("Agencies", "Client work, organised", "users"), ("Enterprise", "Controls at scale", "layers"), ("Education", "Classes and cohorts", "cal"), ("Nonprofits", "Discounted plans", "heart"), ("Creators", "Ship your own studio", "play")]),
    ("Resources", "g1", [("Guides", "Step-by-step tutorials", "doc"), ("Community", "Ask and answer", "chat"), ("Changelog", "What shipped this week", "bell")]),
    ("Company", "gf", [("About", "Our story and team", "user"), ("Careers", "We are hiring", "star")]),
]


def mm_sec(i, title, layout, rows):
    links = ''.join(f'<a href="#" class="ml"><span class="mi">{ic(icn)}</span><span><b>{t}</b><small>{s}</small></span></a>' for t, s, icn in rows)
    feat = '<div class="feat"><i></i><b>New: Spaces</b><small>Shared rooms for every project</small></div>' if layout in ("g1", "gf") else ''
    return f'<div class="sec {layout}" id="mm{i}" role="region" aria-label="{title}"><div class="ls">{links}</div>{feat}</div>'


D("nav-morph-mega-menu", "Morphing Mega Menu", NAV,
  "One shared dropdown panel glides and resizes between sections of a top navigation, with content sliding in from the direction you moved and a caret that tracks the active item.",
  ["navigation", "mega-menu", "dropdown", "js", "header"],
  [("MM", "sections, layout and links"), ("transition .45s cubic-bezier(.3,1,.4,1)", "panel morph timing"), ("data-dir", "sideways offset of incoming content"), ("1700 (ms)", "auto-demo step")],
  ".wrap{position:fixed;top:0;left:0;right:0;display:flex;justify-content:center;padding-top:22px}"
  ".bar{position:relative;display:flex;align-items:center;gap:6px;padding:8px 10px 8px 18px;border-radius:16px;background:#14161dcc;border:1px solid #ffffff12;backdrop-filter:blur(12px)}"
  ".logo{width:22px;height:22px;border-radius:7px;background:conic-gradient(from 200deg,#7aa2ff,#c17aff,#ff8fb1,#7aa2ff);margin-right:10px}"
  ".nv{display:flex;gap:2px}.nv button{border:0;background:none;padding:9px 14px;border-radius:10px;font-size:14px;color:#c9ccd6;transition:color .2s,background .2s}.nv button[aria-expanded=true]{color:#fff;background:#ffffff10}"
  ".cta{margin-left:10px;border:0;border-radius:10px;padding:9px 14px;font-size:14px;font-weight:600;background:#eef0f6;color:#0b0c10}"
  ".dd{position:absolute;top:calc(100% + 12px);left:0;pointer-events:none;opacity:0;transform:translateY(-8px) rotateX(-12deg);transform-origin:top;transition:opacity .25s,transform .35s cubic-bezier(.3,1,.4,1)}.dd.on{opacity:1;transform:none;pointer-events:auto}"
  ".bgp{position:absolute;left:0;top:0;border-radius:18px;background:#171a22;border:1px solid #ffffff14;box-shadow:0 30px 60px -20px #000c;transition:width .45s cubic-bezier(.3,1,.4,1),height .45s cubic-bezier(.3,1,.4,1),transform .45s cubic-bezier(.3,1,.4,1)}"
  ".car{position:absolute;top:-6px;width:12px;height:12px;background:#171a22;border-left:1px solid #ffffff14;border-top:1px solid #ffffff14;transform:rotate(45deg);transition:left .45s cubic-bezier(.3,1,.4,1);z-index:1}"
  ".sec{position:absolute;left:0;top:0;padding:14px;display:flex;gap:12px;opacity:0;transition:opacity .25s,transform .45s cubic-bezier(.3,1,.4,1);pointer-events:none}.sec.on{opacity:1;transform:none;pointer-events:auto}.sec[data-dir=l]{transform:translateX(-40px)}.sec[data-dir=r]{transform:translateX(40px)}"
  ".ls{display:grid;gap:2px}.g2 .ls{grid-template-columns:repeat(2,210px)}.g3 .ls{grid-template-columns:repeat(3,180px)}.g1 .ls,.gf .ls{grid-template-columns:200px}"
  ".ml{display:flex;gap:12px;align-items:flex-start;padding:10px;border-radius:12px;color:inherit;text-decoration:none;transition:background .2s}.ml:hover,.ml:focus-visible{background:#ffffff0c}"
  ".mi{flex:none;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:linear-gradient(140deg,#2a3150,#1c2033);color:#9fb6ff;box-shadow:inset 0 0 0 1px #ffffff14}"
  ".ml b{display:block;font-size:14px;font-weight:600}.ml small{display:block;font-size:12.5px;color:#8b90a0;margin-top:3px}"
  ".feat{width:190px;border-radius:14px;padding:14px;background:linear-gradient(160deg,#2b2f55,#1a1c2b);display:flex;flex-direction:column;justify-content:flex-end;gap:4px;min-height:150px;position:relative;overflow:hidden}.feat i{position:absolute;inset:-30% -30% auto auto;width:140px;height:140px;border-radius:50%;background:radial-gradient(#c17aff99,transparent 70%)}.feat b{font-size:14px}.feat small{font-size:12px;color:#aab}"
  ".hero{position:fixed;bottom:12vh;left:0;right:0;text-align:center;font:700 7vmin/1 " + SANS + ";letter-spacing:-.04em;color:#2a2d38}",
  '<div class="wrap" id="wrap"><nav class="bar" aria-label="Main"><i class="logo"></i><div class="nv">'
  + ''.join(f'<button aria-expanded="false" aria-controls="mm{i}">{t}</button>' for i, (t, *_r) in enumerate(MM))
  + '</div><button class="cta">Sign up</button><div class="dd" id="dd"><i class="car" id="car"></i><div class="bgp" id="bgp"></div>'
  + ''.join(mm_sec(i, *m) for i, m in enumerate(MM)) + '</div></nav></div><p class="hero">Build anything.</p>',
  r'''const B=$$('.nv button'),S=$$('.sec'),dd=$('#dd'),bgp=$('#bgp'),car=$('#car'),bar=$('.bar');let cur=-1;
function open(i){if(i===cur)return;cur=i;dd.classList.add('on');
 S.forEach((s,k)=>{s.dataset.dir=k<i?'l':k>i?'r':'';s.classList.toggle('on',k===i)});B.forEach((b,k)=>b.setAttribute('aria-expanded',k===i));
 const s=S[i],w=s.offsetWidth,h=s.offsetHeight,br=bar.getBoundingClientRect(),ib=B[i].getBoundingClientRect();
 let L=ib.left+ib.width/2-br.left-w/2;L=clamp(L,-br.left+12,innerWidth-br.left-w-12);
 bgp.style.width=w+'px';bgp.style.height=h+'px';bgp.style.transform=`translateX(${L}px)`;S.forEach(e=>e.style.left=L+'px');car.style.left=(ib.left+ib.width/2-br.left-6)+'px'}
function close(){cur=-1;dd.classList.remove('on');B.forEach(b=>b.setAttribute('aria-expanded',false))}
B.forEach((b,i)=>{b.addEventListener('pointerenter',()=>open(i));b.addEventListener('click',()=>cur===i?close():open(i));b.addEventListener('focus',()=>open(i))});
$('#wrap').addEventListener('pointerleave',close);addEventListener('keydown',e=>{if(e.key==='Escape')close()});
if(RM)$$('.bgp,.sec,.car,.dd').forEach(e=>e.style.transition='none');
let k=0;demo(()=>{k=(k+1)%5;k===4?close():open(k)},1700);later(()=>open(0),400);''',
  center=False)

D("nav-liquid-burger-overlay", "Liquid Burger Overlay", NAV,
  "The burger icon folds into a cross while a full-screen menu pours down with a bulging liquid edge, its links rising in a stagger once the surface settles.",
  ["navigation", "fullscreen-menu", "svg", "hamburger", "stagger"],
  [("bulge (.28)", "how far the liquid edge dips while moving"), ("900 (ms)", "pour duration"), ("link delays", "--i stagger in .ov a"), ("fill colors", "linearGradient #lq")],
  ".top{position:fixed;top:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:24px 28px;z-index:3}.brand{font:600 15px " + SANS + ";letter-spacing:.2em;text-transform:uppercase;transition:color .4s}"
  ".bt{width:52px;height:52px;border-radius:50%;border:1px solid #ffffff33;background:#ffffff0a;position:relative}.bt i{position:absolute;left:15px;right:15px;height:2px;border-radius:2px;background:currentColor;transition:transform .5s cubic-bezier(.7,0,.2,1),opacity .3s}"
  ".bt i:nth-child(1){top:19px}.bt i:nth-child(2){top:25px}.bt i:nth-child(3){top:31px}.open .bt i:nth-child(1){transform:translateY(6px) rotate(45deg)}.open .bt i:nth-child(2){transform:scaleX(0);opacity:0}.open .bt i:nth-child(3){transform:translateY(-6px) rotate(-45deg)}"
  ".open .brand,.open .bt{color:#10131a}.open .bt{border-color:#10131a33}.bt{color:#f4f1ea;transition:color .4s,border-color .4s}"
  "svg.lq{position:fixed;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}"
  ".ov{position:fixed;inset:0;z-index:2;display:flex;flex-direction:column;justify-content:center;padding:0 10vw;gap:1vh;pointer-events:none}.open .ov{pointer-events:auto}"
  ".ov a{font:400 9vmin/1.05 " + SERIF + ";color:#10131a;text-decoration:none;letter-spacing:-.02em;display:flex;align-items:baseline;gap:2vw;opacity:0;transform:translateY(40px);transition:opacity .5s,transform .7s cubic-bezier(.2,.8,.2,1)}.ov a small{font:500 12px " + MONO + ";opacity:.5}"
  ".ov.in a{opacity:1;transform:none;transition-delay:calc(var(--i)*70ms)}.ov a:hover,.ov a:focus-visible{font-style:italic}"
  ".bgt{position:fixed;inset:0;display:grid;place-items:center;font:400 14vmin/1 " + SERIF + ";font-style:italic;color:#ffffff10}",
  '<p class="bgt">Studio</p><svg class="lq" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="lq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4d9a6"/><stop offset=".5" stop-color="#f2b8a0"/><stop offset="1" stop-color="#d9a8d8"/></linearGradient></defs><path id="lp" fill="url(#lq)" d="M0 0H100V0Q50 0 0 0Z"/></svg>'
  '<header class="top" id="top"><span class="brand">Fieldnote</span><button class="bt" id="bt" aria-label="Open menu" aria-expanded="false" aria-controls="ov"><i></i><i></i><i></i></button></header>'
  '<nav class="ov" id="ov" aria-label="Site">' + ''.join(f'<a href="#" style="--i:{i}" tabindex="-1"><small>0{i+1}</small>{t}</a>' for i, t in enumerate(["Work", "Studio", "Journal", "Contact"])) + '</nav>',
  r'''const lp=$('#lp'),ov=$('#ov'),bt=$('#bt'),hdr=$('#top'),L=$$('#ov a');let p=0,goal=0,raf=0,from=0,t0=0;
const ease=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
function draw(){const y=p*100,b=Math.sin(p*Math.PI)*28*(goal?1:-1);lp.setAttribute('d',`M0 0H100V${y.toFixed(2)}Q50 ${(y+b).toFixed(2)} 0 ${y.toFixed(2)}Z`)}
function tick(ms){const k=Math.min(1,(ms-t0)/(RM?1:900));p=lerp(from,goal,ease(k));draw();if(k<1)raf=requestAnimationFrame(tick);else if(goal)ov.classList.add('in')}
function set(o){goal=o?1:0;from=p;t0=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(tick);hdr.classList.toggle('open',o);ov.classList.toggle('open',o);document.body.classList.toggle('open',o);
 if(!o)ov.classList.remove('in');bt.setAttribute('aria-expanded',o);bt.setAttribute('aria-label',o?'Close menu':'Open menu');L.forEach(a=>a.tabIndex=o?0:-1)}
bt.addEventListener('click',()=>set(!goal));addEventListener('keydown',e=>{if(e.key==='Escape'&&goal)set(false)});
demo(()=>set(!goal),2600);later(()=>set(true),500);''',
  bg="#10131a", fg="#f4f1ea", center=False)

TABS = [("Overview", "#7c9cff"), ("Activity", "#46d7b0"), ("Billing", "#ffb35c"), ("Team members", "#ff7ab6"), ("API", "#b38cff")]
D("nav-elastic-tab-ink", "Elastic Tab Ink", NAV,
  "A tab indicator that stretches like elastic: its leading edge races to the new tab while the trailing edge follows, and the panels slide across in step, with full arrow-key support.",
  ["navigation", "tabs", "indicator", "accessible", "elastic"],
  [("lead / trail (.28s / .5s)", "edge timings that create the stretch"), ("TABS", "labels and tint per tab"), ("1500 (ms)", "auto-demo interval")],
  ".tw{width:min(92vw,640px)}.tl{position:relative;display:flex;gap:4px;padding:6px;border-radius:16px;background:#171922;border:1px solid #ffffff10}"
  ".tl button{position:relative;z-index:1;flex:auto;border:0;background:none;padding:11px 10px;border-radius:11px;font-size:14px;font-weight:500;color:#9196a6;transition:color .3s}.tl button[aria-selected=true]{color:#0b0c10}"
  ".ink{position:absolute;top:6px;bottom:6px;left:var(--l);right:var(--r);border-radius:11px;background:var(--c);box-shadow:0 6px 24px -6px var(--c);transition:left var(--tl) cubic-bezier(.5,0,.2,1),right var(--tr) cubic-bezier(.5,0,.2,1),background .4s,box-shadow .4s}"
  ".pv{margin-top:14px;border-radius:18px;overflow:hidden;background:#13151c;border:1px solid #ffffff0d}.trk{display:flex;transition:transform .6s cubic-bezier(.6,0,.2,1)}"
  ".pn{flex:none;width:100%;padding:24px;min-height:190px;display:grid;gap:12px;align-content:start}.pn h3{margin:0;font-size:20px;letter-spacing:-.02em}.pn p{margin:0;color:#8f94a3;font-size:14px}"
  ".rows{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.rows i{height:64px;border-radius:12px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 32%,#1a1d27),#1a1d27);box-shadow:inset 0 0 0 1px #ffffff0c}",
  '<div class="tw"><div class="tl" role="tablist" aria-label="Account"><i class="ink" id="ink"></i>'
  + ''.join(f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}" data-c="{c}">{t}</button>' for i, (t, c) in enumerate(TABS))
  + '</div><div class="pv"><div class="trk" id="trk">'
  + ''.join(f'<section class="pn" role="tabpanel" id="p{i}" aria-labelledby="t{i}" style="--c:{c}"><h3>{t}</h3><p>Everything about {t.lower()} in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section>' for i, (t, c) in enumerate(TABS))
  + '</div></div></div>',
  r'''const T=$$('[role=tab]'),ink=$('#ink'),trk=$('#trk'),tl=$('.tl');let cur=0;
function sel(i,focus){const a=T[i],r=tl.getBoundingClientRect(),b=a.getBoundingClientRect(),right=i>cur;
 ink.style.setProperty('--tl',RM?'0s':right?'.5s':'.28s');ink.style.setProperty('--tr',RM?'0s':right?'.28s':'.5s');
 ink.style.setProperty('--l',(b.left-r.left)+'px');ink.style.setProperty('--r',(r.right-b.right)+'px');ink.style.setProperty('--c',a.dataset.c);
 T.forEach((t,k)=>{t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});trk.style.transform=`translateX(${-i*100}%)`;if(RM)trk.style.transition='none';cur=i;if(focus)a.focus()}
T.forEach((t,i)=>t.addEventListener('click',()=>sel(i)));
tl.addEventListener('keydown',e=>{const n=T.length;if(e.key==='ArrowRight')sel((cur+1)%n,1);else if(e.key==='ArrowLeft')sel((cur+n-1)%n,1);else if(e.key==='Home')sel(0,1);else if(e.key==='End')sel(n-1,1)});
addEventListener('resize',()=>sel(cur));sel(0);let d=1;demo(()=>{let n=cur+d;if(n<0||n>=T.length){d=-d;n=cur+d}sel(n)},1500);''')

CR = ["Home", "Workspace", "Projects", "Atlas", "Design", "Specs", "Revision 4"]
D("nav-collapsing-breadcrumbs", "Collapsing Breadcrumbs", NAV,
  "A breadcrumb path that grows one level at a time with sliding crumbs, then folds its middle levels into an ellipsis button that opens a small popover listing the hidden steps.",
  ["navigation", "breadcrumbs", "popover", "accessible", "js"],
  [("MAX (4)", "visible crumbs before the middle collapses"), ("CR", "path labels"), ("1100 (ms)", "auto-demo step")],
  ".card{width:min(92vw,680px);padding:22px 24px;border-radius:18px;background:#fff;box-shadow:0 20px 50px -20px #2a3a6633,0 0 0 1px #e8ebf2}"
  "ol{display:flex;flex-wrap:nowrap;align-items:center;gap:2px;margin:0;padding:0;list-style:none;font-size:14.5px;min-height:34px}"
  "li{display:flex;align-items:center;animation:in .45s cubic-bezier(.2,.8,.2,1) both;white-space:nowrap}li+li::before{content:'';width:7px;height:7px;border-top:1.5px solid #b5bccb;border-right:1.5px solid #b5bccb;transform:rotate(45deg);margin:0 10px 0 6px}"
  "@keyframes in{from{opacity:0;transform:translateX(-10px)}}"
  "li a,li button{border:0;background:none;padding:6px 8px;border-radius:8px;color:#5b6477;text-decoration:none;transition:background .2s,color .2s}li a:hover,li button:hover{background:#f1f3f8;color:#1b2233}"
  "li:last-child a{color:#1b2233;font-weight:600;pointer-events:none}.el{position:relative}.el button{letter-spacing:.1em;font-weight:700}"
  ".pop{position:absolute;top:calc(100% + 8px);left:0;min-width:170px;padding:6px;border-radius:12px;background:#fff;box-shadow:0 18px 40px -12px #1b223355,0 0 0 1px #e8ebf2;display:grid;opacity:0;transform:translateY(-6px) scale(.97);transform-origin:top left;transition:.2s;pointer-events:none;z-index:2}"
  ".pop.on{opacity:1;transform:none;pointer-events:auto}.pop a{padding:8px 10px;border-radius:8px;color:#3a4255;text-decoration:none;font-size:14px}.pop a:hover,.pop a:focus-visible{background:#f1f3f8}"
  ".body{margin-top:18px;display:grid;grid-template-columns:2fr 1fr;gap:12px}.body i{height:120px;border-radius:14px;background:linear-gradient(135deg,#eef2ff,#f6f0ff)}.body i+i{background:linear-gradient(135deg,#fff4ea,#ffeef3)}"
  ".ttl{margin:16px 0 0;font:600 26px/1.1 " + SANS + ";letter-spacing:-.03em;color:#1b2233}",
  '<div class="card"><nav aria-label="Breadcrumb"><ol id="ol"></ol></nav><h2 class="ttl" id="ttl">Home</h2><div class="body"><i></i><i></i></div></div>',
  r'''const CR=''' + json.dumps(CR) + r''',MAX=4,ol=$('#ol'),ttl=$('#ttl');let depth=1,pop=null;
function render(){const path=CR.slice(0,depth);let vis=path.map((t,i)=>({t,i}));let hidden=[];
 if(path.length>MAX){hidden=vis.slice(1,path.length-2);vis=[vis[0],{el:1},...vis.slice(-2)]}
 const old=new Set($$('li',ol).map(l=>l.dataset.k));ol.innerHTML='';
 vis.forEach(v=>{const li=document.createElement('li');if(v.el){li.className='el';li.dataset.k='el';li.innerHTML=`<button aria-label="Show ${hidden.length} hidden levels" aria-expanded="false">&hellip;</button><div class="pop" role="menu">${hidden.map(h=>`<a href="#" role="menuitem" data-i="${h.i}">${h.t}</a>`).join('')}</div>`}
  else{li.dataset.k=v.i;li.innerHTML=`<a href="#" data-i="${v.i}" ${v.i===depth-1?'aria-current="page"':''}>${v.t}</a>`}
  if(old.has(li.dataset.k)||RM)li.style.animation='none';ol.appendChild(li)});
 ttl.textContent=CR[depth-1];const e=$('.el',ol);if(e){const b=$('button',e),p=$('.pop',e);pop=p;b.onclick=ev=>{ev.stopPropagation();const o=!p.classList.contains('on');p.classList.toggle('on',o);b.setAttribute('aria-expanded',o);if(o)$('a',p).focus()}}else pop=null}
ol.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();depth=+a.dataset.i+1;render()});
addEventListener('click',()=>pop&&pop.classList.remove('on'));addEventListener('keydown',e=>{if(e.key==='Escape'&&pop)pop.classList.remove('on')});
render();let dir=1;demo(()=>{if(depth===CR.length&&pop&&!pop.classList.contains('on')&&dir>0){pop.classList.add('on');dir=0;return}if(dir===0){pop&&pop.classList.remove('on');dir=-1}
 depth+=dir>0?1:-2;if(depth<=1){depth=1;dir=1}render()},1100);''',
  bg="#eef1f7", fg="#1b2233")

RAIL = [("home", "Home"), ("chart", "Analytics"), ("folder", "Projects"), ("cal", "Calendar"), ("chat", "Messages"), ("users", "Team")]
D("nav-collapsible-rail", "Collapsible Nav Rail", NAV,
  "A sidebar that folds from labelled navigation into a slim icon rail: labels fade and slide away, section titles shrink to dividers, tooltips appear on the icons and the active marker glides between items.",
  ["navigation", "sidebar", "rail", "tooltip", "layout"],
  [("--wide / --slim (248px / 76px)", "the two sidebar widths"), ("RAIL", "icons and labels"), ("transition .5s", "collapse timing")],
  ".app{position:fixed;inset:14px;display:flex;gap:14px}"
  ".sb{--wide:248px;--slim:76px;width:var(--wide);flex:none;border-radius:22px;background:#12141b;border:1px solid #ffffff0e;padding:16px 14px;display:flex;flex-direction:column;gap:6px;transition:width .5s cubic-bezier(.6,0,.2,1);position:relative;overflow:visible}"
  ".sb.mini{width:var(--slim)}.hd{display:flex;align-items:center;gap:12px;padding:6px 8px 16px}.lg{flex:none;width:30px;height:30px;border-radius:10px;background:linear-gradient(135deg,#55e0c4,#4c7dff)}"
  ".lbl{white-space:nowrap;transition:opacity .3s,transform .4s;font-size:14px}.mini .lbl{opacity:0;transform:translateX(-8px);pointer-events:none}"
  ".st{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6c7184;padding:12px 12px 4px;white-space:nowrap;height:30px;transition:.4s}.mini .st{color:transparent;padding:12px 4px 4px}.mini .st::after{content:'';display:block;height:1px;background:#ffffff14;margin-top:-4px}"
  ".it{position:relative;display:flex;align-items:center;gap:14px;height:44px;padding:0 13px;border-radius:12px;border:0;background:none;color:#a2a7b6;text-align:left;width:100%;transition:color .2s,background .2s}.it:hover{background:#ffffff08;color:#fff}.it[aria-current=page]{color:#fff}"
  ".it .ico{flex:none}.mk{position:absolute;left:14px;right:14px;height:44px;border-radius:12px;background:linear-gradient(90deg,#4c7dff33,#55e0c41a);box-shadow:inset 0 0 0 1px #4c7dff55;transition:transform .45s cubic-bezier(.3,1.2,.4,1),left .5s,right .5s;pointer-events:none}"
  ".tip{position:absolute;left:calc(100% + 14px);top:50%;transform:translate(-6px,-50%);padding:6px 10px;border-radius:8px;background:#eef0f6;color:#0b0c10;font-size:12.5px;font-weight:600;white-space:nowrap;opacity:0;pointer-events:none;transition:.2s}"
  ".mini .it:hover .tip,.mini .it:focus-visible .tip,.mini .it.tp .tip{opacity:1;transform:translate(0,-50%)}"
  ".tg{margin-top:auto;display:flex;align-items:center;gap:14px;height:44px;padding:0 13px;border:0;border-radius:12px;background:#ffffff08;color:#a2a7b6}.tg svg{transition:transform .5s}.mini .tg svg{transform:rotate(180deg)}"
  ".main{flex:1;border-radius:22px;background:#0f1117;border:1px solid #ffffff0a;padding:24px;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:110px;gap:12px}.main i{border-radius:16px;background:#161922}.main i:first-child{grid-column:span 2;background:linear-gradient(135deg,#1b2340,#161922)}",
  '<div class="app"><nav class="sb" id="sb" aria-label="Sidebar"><div class="hd"><i class="lg"></i><b class="lbl">Northwind</b></div><i class="mk" id="mk"></i>'
  + '<div class="st">Workspace</div>' + ''.join(f'<button class="it" data-i="{i}">{ic(n)}<span class="lbl">{t}</span><span class="tip" role="tooltip">{t}</span></button>' for i, (n, t) in enumerate(RAIL[:4]))
  + '<div class="st">Social</div>' + ''.join(f'<button class="it" data-i="{i + 4}">{ic(n)}<span class="lbl">{t}</span><span class="tip" role="tooltip">{t}</span></button>' for i, (n, t) in enumerate(RAIL[4:]))
  + '<button class="tg" id="tg" aria-expanded="true" aria-controls="sb"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg><span class="lbl">Collapse</span></button></nav>'
  + '<main class="main">' + '<i></i>' * 6 + '</main></div>',
  r'''const sb=$('#sb'),mk=$('#mk'),I=$$('.it'),tg=$('#tg');let cur=0;
function mark(i){cur=i;I.forEach((b,k)=>k===i?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));mk.style.top='0';mk.style.transform=`translateY(${I[i].offsetTop}px)`}
function mini(o){sb.classList.toggle('mini',o);tg.setAttribute('aria-expanded',!o);tg.setAttribute('aria-label',o?'Expand sidebar':'Collapse sidebar');mk.style.left=o?'14px':'14px'}
I.forEach((b,i)=>b.addEventListener('click',()=>mark(i)));tg.addEventListener('click',()=>mini(!sb.classList.contains('mini')));
if(RM)$$('.sb,.mk,.lbl').forEach(e=>e.style.transition='none');mark(0);
let k=0;demo(()=>{k++;if(k%4===0){mini(!sb.classList.contains('mini'))}else{const n=(cur+1)%I.length;mark(n);I.forEach(b=>b.classList.remove('tp'));if(sb.classList.contains('mini'))I[n].classList.add('tp')}},1300);''',
  bg="#090a0f")

TB = [("home", "Home"), ("search", "Explore"), ("plus", "Create"), ("heart", "Saved"), ("user", "Profile")]
D("nav-notched-tab-bar", "Notched Tab Bar", NAV,
  "A mobile bottom bar whose surface carves a smooth notch under the chosen tab, with a floating bubble that lifts the active icon and slides along with the notch.",
  ["navigation", "mobile", "tab-bar", "svg", "spring"],
  [("NOTCH (38)", "notch radius in px"), ("k .16", "spring follow factor"), ("TB", "icons and labels"), ("--accent", "bubble color")],
  ".ph{width:min(86vw,360px);height:min(86vh,640px);border-radius:44px;background:linear-gradient(180deg,#ffe8d6,#ffd1dc 55%,#e4d4ff);position:relative;overflow:hidden;box-shadow:0 40px 80px -30px #5a2c5a66,inset 0 0 0 8px #1c1420}"
  ".ph h2{margin:0;padding:64px 28px 0;font:700 30px/1.05 " + SANS + ";letter-spacing:-.04em;color:#2a1730}.ph p{margin:8px 28px;color:#7a5a7e;font-size:14px}"
  ".tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:18px 24px}.tiles i{height:96px;border-radius:18px;background:#ffffff88}"
  ".tb{--accent:#ff5d8f;position:absolute;left:12px;right:12px;bottom:16px;height:74px}.tb svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 10px 18px #5a2c5a33)}"
  ".bub{position:absolute;top:-24px;left:0;width:56px;height:56px;margin-left:-28px;border-radius:50%;background:var(--accent);box-shadow:0 10px 20px -6px var(--accent);display:grid;place-items:center;color:#fff}"
  ".bub svg{position:static;width:24px;height:24px;filter:none}.row{position:absolute;inset:0;display:flex}.row button{flex:1;border:0;background:none;display:grid;place-items:center;align-content:center;gap:4px;color:#8b7690;font-size:11px;font-weight:600;padding-top:6px;transition:color .3s}"
  ".row button .ico{transition:transform .45s cubic-bezier(.3,1.4,.4,1),opacity .3s}.row button[aria-current=page]{color:var(--accent)}.row button[aria-current=page] .ico{transform:translateY(-34px);opacity:0}",
  '<div class="ph"><h2>Good evening,<br>Mira</h2><p>Three new drafts are waiting.</p><div class="tiles"><i></i><i></i><i></i><i></i></div>'
  '<nav class="tb" aria-label="Tabs"><svg viewBox="0 0 336 74" preserveAspectRatio="none" aria-hidden="true"><path id="np" fill="#fff"/></svg><div class="bub" id="bub" aria-hidden="true"></div><div class="row">'
  + ''.join(f'<button data-i="{i}" aria-label="{t}">{ic(n)}<span>{t}</span></button>' for i, (n, t) in enumerate(TB)) + '</div></nav></div>',
  r'''const np=$('#np'),bub=$('#bub'),tb=$('.tb'),Bs=$$('.row button'),IC=Bs.map(b=>b.querySelector('svg').outerHTML);let cur=0,x=0,goal=0,W=336;const NOTCH=38;
function target(i){const r=tb.getBoundingClientRect(),b=Bs[i].getBoundingClientRect();return b.left+b.width/2-r.left}
function path(cx){const H=74,R=22,n=NOTCH,s=W/tb.clientWidth;cx*=s;const a=cx-n-14,b=cx+n+14;
 return `M${R} 0H${a}C${cx-n+2} 0 ${cx-n+4} ${n*.95} ${cx} ${n*.95}C${cx+n-4} ${n*.95} ${cx+n-2} 0 ${b} 0H${W-R}Q${W} 0 ${W} ${R}V${H-R}Q${W} ${H} ${W-R} ${H}H${R}Q0 ${H} 0 ${H-R}V${R}Q0 0 ${R} 0Z`}
function sel(i){cur=i;goal=target(i);Bs.forEach((b,k)=>k===i?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));bub.innerHTML=IC[i]}
function loop(){x+= (goal-x)*(RM?1:.16);np.setAttribute('d',path(x));bub.style.transform=`translateX(${x}px)`;requestAnimationFrame(loop)}
Bs.forEach((b,i)=>b.addEventListener('click',()=>sel(i)));addEventListener('resize',()=>{goal=target(cur)});sel(0);x=goal;loop();
let d=1;demo(()=>{let n=cur+d;if(n<0||n>=Bs.length){d=-d;n=cur+d}sel(n)},1400);''',
  bg="#1c1420")

RR = [("home", "Home"), ("search", "Search"), ("mail", "Mail"), ("cal", "Calendar"), ("star", "Starred"), ("folder", "Files"), ("gear", "Settings"), ("user", "Account")]
D("nav-radial-ring-menu", "Radial Ring Menu", NAV,
  "A centre button blooms into a full ring of actions with a springy stagger; a glowing wedge sweeps to the hovered action, the hub names it, and arrow keys rotate the selection.",
  ["navigation", "radial", "menu", "keyboard", "spring"],
  [("RADIUS (118px)", "ring radius"), ("RR", "icons and labels"), ("stagger 35ms", "per-item opening delay"), ("wedge 45deg", "highlight sweep width")],
  ".rg{position:relative;width:320px;height:320px;display:grid;place-items:center}"
  ".wd{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from calc(var(--a) - 22.5deg),#7af0d7 0 45deg,transparent 45deg);-webkit-mask:radial-gradient(circle,transparent 70px,#000 71px,#000 158px,transparent 159px);mask:radial-gradient(circle,transparent 70px,#000 71px,#000 158px,transparent 159px);opacity:0;transition:opacity .3s,--a .35s cubic-bezier(.3,1,.4,1);filter:blur(.3px)}"
  "@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}.rg.open .wd{opacity:.22}"
  ".tr{position:absolute;inset:0;border-radius:50%;border:1px solid #ffffff14;transform:scale(.3);opacity:0;transition:.5s cubic-bezier(.3,1.3,.4,1)}.rg.open .tr{transform:none;opacity:1}"
  ".ri{position:absolute;width:56px;height:56px;margin:-28px;left:50%;top:50%;border-radius:50%;border:0;background:#1a1d28;color:#c6cad6;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14;transform:rotate(var(--r)) translateY(0) rotate(calc(-1*var(--r))) scale(.2);opacity:0;transition:transform .55s cubic-bezier(.3,1.5,.4,1),opacity .3s,background .25s,color .25s;transition-delay:calc(var(--i)*35ms)}"
  ".rg.open .ri{transform:rotate(var(--r)) translateY(-118px) rotate(calc(-1*var(--r))) scale(1);opacity:1}.ri.on{background:#7af0d7;color:#06201b}"
  ".hub{position:relative;z-index:2;width:96px;height:96px;border-radius:50%;border:0;background:radial-gradient(circle at 35% 30%,#2f3446,#151821);box-shadow:0 20px 40px -10px #000,inset 0 0 0 1px #ffffff1a;display:grid;place-items:center;color:#fff;font-size:12px;font-weight:600;letter-spacing:.04em}"
  ".hub svg{transition:transform .5s cubic-bezier(.3,1.4,.4,1)}.rg.open .hub svg{transform:rotate(135deg)}.hub span{position:absolute;bottom:-34px;white-space:nowrap;color:#7af0d7;opacity:0;transition:.3s}.rg.open .hub span{opacity:1}",
  '<div class="rg" id="rg" style="--a:0deg"><i class="wd"></i><i class="tr"></i>'
  + ''.join(f'<button class="ri" role="menuitem" style="--i:{i};--r:{i * 45}deg" data-i="{i}" aria-label="{t}" tabindex="-1">{ic(n)}</button>' for i, (n, t) in enumerate(RR))
  + '<button class="hub" id="hub" aria-haspopup="menu" aria-expanded="false">' + ic("plus", "", 26) + '<span id="lb" aria-live="polite"></span></button></div>',
  r'''const rg=$('#rg'),hub=$('#hub'),lb=$('#lb'),I=$$('.ri');let open=false,cur=0;
function setOpen(o){open=o;rg.classList.toggle('open',o);hub.setAttribute('aria-expanded',o);I.forEach(b=>b.tabIndex=o?0:-1);if(o)pick(cur)}
function pick(i){cur=(i+I.length)%I.length;rg.style.setProperty('--a',cur*45+'deg');I.forEach((b,k)=>b.classList.toggle('on',k===cur));lb.textContent=I[cur].getAttribute('aria-label')}
hub.addEventListener('click',()=>setOpen(!open));I.forEach((b,i)=>{b.addEventListener('pointerenter',()=>pick(i));b.addEventListener('focus',()=>pick(i));b.addEventListener('click',()=>{pick(i);setOpen(false)})});
addEventListener('keydown',e=>{if(!open)return;if(e.key==='ArrowRight'||e.key==='ArrowDown'){pick(cur+1);I[cur].focus()}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){pick(cur-1);I[cur].focus()}else if(e.key==='Escape'){setOpen(false);hub.focus()}});
let k=0;demo(()=>{k++;if(!open){setOpen(true);return}if(k%10===0){setOpen(false);return}pick(cur+1)},700);''',
  bg="radial-gradient(circle at 50% 45%,#161a26,#08090d 70%)")

ART = ''.join(f'<article class="ar"><i class="th" style="--h:{h}"></i><div><b></b><p></p><p class="s"></p></div></article>' for h in (210, 330, 30, 160, 260, 10, 190, 290, 50, 140))
D("nav-smart-hide-header", "Smart Hide Header", NAV,
  "A large page header that condenses into a compact bar as you leave the top, slips away while you read downward and glides back the moment you scroll up, with a reading-progress hairline along its edge.",
  ["navigation", "header", "scroll", "sticky", "progress"],
  [("CONDENSE (60px)", "scroll distance before the header condenses"), ("HIDE_AFTER (220px)", "distance before hide-on-scroll starts"), ("DELTA (6px)", "scroll jitter ignored before toggling")],
  SCROLLABLE + "header{position:fixed;top:0;left:0;right:0;z-index:5;padding:0 6vw;height:120px;display:flex;align-items:center;gap:20px;background:#fbfaf7e6;backdrop-filter:blur(14px);border-bottom:1px solid #00000010;transition:height .45s cubic-bezier(.3,1,.4,1),transform .45s cubic-bezier(.3,1,.4,1),box-shadow .3s}"
  "header.c{height:62px;box-shadow:0 8px 30px -18px #0004}header.h{transform:translateY(-100%)}"
  ".lg{font:700 34px/1 " + SERIF + ";letter-spacing:-.03em;transition:font-size .45s}.c .lg{font-size:22px}"
  "nav{margin-left:auto;display:flex;gap:4px}nav a{padding:8px 12px;border-radius:999px;font-size:14px;color:#3a3a3a;text-decoration:none}nav a:hover{background:#0000000a}"
  ".pg{position:absolute;left:0;bottom:-1px;height:2px;width:100%;transform-origin:left;transform:scaleX(var(--p,0));background:linear-gradient(90deg,#e0763c,#c9417b)}"
  "main{max-width:760px;margin:0 auto;padding:150px 6vw 40px;display:grid;gap:16px}.ar{display:flex;gap:16px;padding:16px;border-radius:16px;background:#fff;box-shadow:0 1px 0 #0000000d}"
  ".th{flex:none;width:110px;height:84px;border-radius:12px;background:linear-gradient(135deg,hsl(var(--h) 60% 70%),hsl(calc(var(--h) + 40) 60% 55%))}.ar div{flex:1;display:grid;gap:8px;align-content:center}.ar b,.ar p{display:block;height:12px;border-radius:6px;background:#ecebe6;margin:0}.ar b{width:60%;height:16px;background:#dcdad2}.ar p.s{width:75%}",
  '<header id="hd"><span class="lg">The Ledger</span><nav aria-label="Sections"><a href="#">World</a><a href="#">Culture</a><a href="#">Science</a><a href="#">Ideas</a></nav><i class="pg" id="pg"></i></header><main>' + ART + ART + '</main>',
  r'''const hd=$('#hd'),pg=$('#pg');let last=0;const CONDENSE=60,HIDE_AFTER=220,DELTA=6;
function upd(){const y=scrollY,mx=document.documentElement.scrollHeight-innerHeight;hd.classList.toggle('c',y>CONDENSE);
 if(Math.abs(y-last)>DELTA){hd.classList.toggle('h',y>last&&y>HIDE_AFTER);last=y}pg.style.setProperty('--p',(mx>0?y/mx:0).toFixed(4))}
addEventListener('scroll',upd,{passive:true});hd.addEventListener('focusin',()=>hd.classList.remove('h'));upd();
(function(){let t=0,v=0;const plan=[[520,1],[180,-1],[700,1],[260,-1],[900,1],[2400,-1]];let pi=0,start=0;
 function st(){if(!LIVE||RM)return;const [len,dir]=plan[pi%plan.length];v=lerp(v,dir*3,.05);scrollBy(0,v);if(Math.abs(scrollY-start)>=len||scrollY<=0&&dir<0||scrollY>=document.documentElement.scrollHeight-innerHeight-1&&dir>0){pi++;start=scrollY;v*=.3}requestAnimationFrame(st)}requestAnimationFrame(st)})();''',
  bg="#f3f1ec", fg="#1d1d1b", center=False)

TOC = [("Introduction", 0), ("Getting started", 0), ("Installation", 1), ("Configuration", 1), ("Core concepts", 0), ("State", 1), ("Effects", 1), ("Deployment", 0), ("FAQ", 0)]
D("nav-scrollspy-toc", "Scrollspy Contents", NAV,
  "A sticky table of contents whose highlight bar stretches to cover every section currently on screen, so the reader always sees exactly which part of the document is in view.",
  ["navigation", "scrollspy", "toc", "scroll", "docs"],
  [("TOC", "section titles and nesting level"), ("marker", "top/height computed from visible sections"), ("transition .35s", "bar easing")],
  SCROLLABLE + ".lay{display:grid;grid-template-columns:200px 1fr;gap:4vw;max-width:900px;margin:0 auto;padding:40px 5vw}"
  ".toc{position:sticky;top:40px;align-self:start}.toc small{display:block;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#7d8597;margin-bottom:10px}"
  ".toc ul{position:relative;list-style:none;margin:0;padding:0 0 0 14px;border-left:1px solid #2a2f3d}.toc li a{display:block;padding:5px 0;font-size:13.5px;color:#8189a0;text-decoration:none;transition:color .25s}.toc li.l1 a{padding-left:14px;font-size:13px}.toc li a.on{color:#eef1ff}"
  ".mk{position:absolute;left:-2px;width:3px;border-radius:3px;background:linear-gradient(#8ab4ff,#c18cff);box-shadow:0 0 12px #8ab4ff88;transition:top .35s cubic-bezier(.3,1,.4,1),height .35s cubic-bezier(.3,1,.4,1)}"
  "article h2{margin:0 0 12px;font-size:24px;letter-spacing:-.02em}article h3{margin:0 0 10px;font-size:18px;color:#c9cfdf}section{padding:6px 0 34px}section p{margin:0 0 10px;height:12px;border-radius:6px;background:#1a1e29}section p:nth-child(3n){width:70%}section .cb{height:90px;border-radius:12px;background:#141823;border:1px solid #232838;margin:14px 0}",
  '<div class="lay"><nav class="toc" aria-label="On this page"><small>On this page</small><ul id="ul"><i class="mk" id="mk"></i>'
  + ''.join(f'<li class="l{l}"><a href="#s{i}">{t}</a></li>' for i, (t, l) in enumerate(TOC)) + '</ul></nav><article>'
  + ''.join(f'<section id="s{i}"><h{2 + l}>{t}</h{2 + l}>' + '<p></p>' * (5 + (i * 3) % 6) + ('<div class="cb"></div>' if i % 2 else '') + '<p></p>' * 3 + '</section>' for i, (t, l) in enumerate(TOC)) + '</article></div>',
  r'''const S=$$('article section'),A=$$('.toc a'),mk=$('#mk'),ul=$('#ul');if(RM)mk.style.transition='none';
function upd(){let a=-1,b=-1;S.forEach((s,i)=>{const r=s.getBoundingClientRect();if(r.bottom>innerHeight*.08&&r.top<innerHeight*.92){if(a<0)a=i;b=i}});if(a<0)return;
 A.forEach((l,i)=>l.classList.toggle('on',i>=a&&i<=b));const t=A[a].parentNode.offsetTop,e=A[b].parentNode.offsetTop+A[b].parentNode.offsetHeight;mk.style.top=t+'px';mk.style.height=(e-t)+'px'}
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);A.forEach((l,i)=>l.addEventListener('click',e=>{e.preventDefault();S[i].scrollIntoView({behavior:RM?'auto':'smooth'})}));upd();
''' + AUTOSCROLL,
  bg="#0d0f15", fg="#dfe3ee", center=False)

DDI = [("Personal", "#7aa2ff"), ("Design team", "#ff8fb1"), ("Marketing", "#ffc26b"), ("Engineering", "#62e3b5"), ("Archive", "#a7adbd")]
D("nav-cascade-dropdown", "Cascading 3D Dropdown", NAV,
  "A workspace switcher whose options unfold downward one after another like hinged cards in 3D, with roving keyboard focus, a check on the chosen item and a reverse fold on close.",
  ["navigation", "dropdown", "3d", "keyboard", "accessible"],
  [("rotateX(-80deg)", "hinge angle of folded items"), ("40ms", "stagger between items"), ("DDI", "options and their swatch colors")],
  ".dw{position:relative;width:280px}.tr{width:100%;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;border:1px solid #ffffff14;background:#171a22;text-align:left}"
  ".sw{flex:none;width:26px;height:26px;border-radius:8px;background:var(--c);box-shadow:inset 0 0 0 1px #ffffff30}.tr b{flex:1;font-weight:600;font-size:14.5px}.tr svg{transition:transform .4s}.open .tr svg{transform:rotate(180deg)}"
  ".ls{position:absolute;top:calc(100% + 8px);left:0;right:0;margin:0;padding:6px;list-style:none;border-radius:16px;perspective:600px;pointer-events:none}.open .ls{pointer-events:auto}"
  ".ls li{display:flex;align-items:center;gap:12px;padding:11px 12px;margin-bottom:4px;border-radius:12px;background:#1b1e28;box-shadow:0 10px 20px -10px #000,inset 0 0 0 1px #ffffff0e;font-size:14px;color:#c5c9d6;transform-origin:50% 0;transform:rotateX(-80deg);opacity:0;transition:transform .45s cubic-bezier(.3,1.2,.4,1),opacity .3s,background .2s;transition-delay:calc((var(--n) - var(--i))*30ms)}"
  ".open .ls li{transform:none;opacity:1;transition-delay:calc(var(--i)*40ms)}.ls li.ac{background:#252a38;color:#fff}.ls li .ck{margin-left:auto;opacity:0;color:#62e3b5}.ls li[aria-selected=true] .ck{opacity:1}",
  '<div class="dw" id="dw"><button class="tr" id="tr" aria-haspopup="listbox" aria-expanded="false" aria-controls="ls"><i class="sw" id="sw" style="--c:#7aa2ff"></i><b id="nm">Personal</b><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>'
  '<ul class="ls" id="ls" role="listbox" aria-label="Workspace" tabindex="-1">' + ''.join(f'<li role="option" id="o{i}" style="--i:{i};--n:{len(DDI)}" aria-selected="{str(i == 0).lower()}" data-c="{c}"><i class="sw" style="--c:{c}"></i>{t}<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li>' for i, (t, c) in enumerate(DDI)) + '</ul></div>',
  r'''const dw=$('#dw'),tr=$('#tr'),ls=$('#ls'),O=$$('li',ls);let open=false,ac=0,sel=0;
function setOpen(o){open=o;dw.classList.toggle('open',o);tr.setAttribute('aria-expanded',o);if(o){active(sel);ls.focus({preventScroll:true})}}
function active(i){ac=(i+O.length)%O.length;O.forEach((o,k)=>o.classList.toggle('ac',k===ac));ls.setAttribute('aria-activedescendant',O[ac].id)}
function choose(i){sel=i;O.forEach((o,k)=>o.setAttribute('aria-selected',k===i));$('#nm').textContent=O[i].textContent;$('#sw').style.setProperty('--c',O[i].dataset.c);setOpen(false);tr.focus({preventScroll:true})}
tr.addEventListener('click',()=>setOpen(!open));O.forEach((o,i)=>{o.addEventListener('pointerenter',()=>active(i));o.addEventListener('click',()=>choose(i))});
ls.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();active(ac+1)}else if(e.key==='ArrowUp'){e.preventDefault();active(ac-1)}else if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(ac)}else if(e.key==='Escape'){setOpen(false);tr.focus()}});
tr.addEventListener('keydown',e=>{if(e.key==='ArrowDown'&&!open){e.preventDefault();setOpen(true)}});addEventListener('pointerdown',e=>{if(open&&!dw.contains(e.target))setOpen(false)});
let st=0,tg=1;demo(()=>{st++;if(!open){setOpen(true);tg=(sel+1+Math.floor(Math.random()*3))%O.length;return}if(ac!==tg){active(ac+1);return}choose(tg)},520);''',
  bg="radial-gradient(circle at 50% 30%,#1a1e2b,#090a0e 70%)")

D("nav-depth-push-drawer", "Depth Push Drawer", NAV,
  "Opening the menu pushes the whole page back into depth: it slides aside, shrinks, rounds its corners and turns slightly in 3D while the drawer's links cascade in from the left.",
  ["navigation", "drawer", "3d", "off-canvas", "layout"],
  [("translateX(58vw) scale(.82) rotateY(-14deg)", "where the page moves to"), ("perspective 1400px", "depth strength"), ("link delays", "--i stagger")],
  ".stg{position:fixed;inset:0;perspective:1400px;overflow:hidden}"
  ".dr{position:absolute;left:0;top:0;bottom:0;width:62vw;max-width:340px;padding:12vh 8vw 0 9vw;display:flex;flex-direction:column;gap:6px}"
  ".dr a{font:600 clamp(22px,4.4vmin,34px)/1.3 " + SANS + ";letter-spacing:-.03em;color:#fdf2e6;text-decoration:none;opacity:0;transform:translateX(-30px);transition:opacity .4s,transform .6s cubic-bezier(.2,.8,.2,1)}.dr a small{font-size:12px;color:#ffcf9f;margin-left:8px;vertical-align:middle}"
  ".open .dr a{opacity:1;transform:none;transition-delay:calc(.12s + var(--i)*.06s)}.dr a:hover,.dr a:focus-visible{color:#ffcf9f}.dr p{margin-top:auto;margin-bottom:8vh;font-size:12.5px;color:#f2c9a4;opacity:.7}"
  ".pg{position:absolute;inset:0;background:#fffaf4;color:#2b1d12;transform-origin:0 50%;transition:transform .7s cubic-bezier(.7,0,.2,1),border-radius .7s;overflow:hidden;box-shadow:0 40px 80px -20px #0008}"
  ".open .pg{transform:translateX(58vw) scale(.82) rotateY(-14deg);border-radius:28px;cursor:pointer}"
  ".pg header{display:flex;align-items:center;gap:14px;padding:20px 24px}.mb{width:44px;height:44px;border-radius:12px;border:1px solid #2b1d1222;background:#fff;display:grid;place-items:center}"
  ".pg h1{margin:0;padding:3vh 24px 1vh;font:700 9vmin/.95 " + SANS + ";letter-spacing:-.05em}.pg .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:18px 24px}.gr i{height:22vh;border-radius:18px;background:linear-gradient(160deg,#ffd9b3,#ffb38a)}.gr i:nth-child(2){background:linear-gradient(160deg,#e9d6ff,#c6a8ff)}.gr i:nth-child(3){background:linear-gradient(160deg,#c9f0e1,#8fdcc0)}",
  '<div class="stg" id="stg"><nav class="dr" aria-label="Menu" id="dr">' + ''.join(f'<a href="#" style="--i:{i}" tabindex="-1">{t}<small>{n}</small></a>' for i, (t, n) in enumerate([("Kitchen", "24"), ("Living", "18"), ("Outdoor", "9"), ("Lighting", "31"), ("Journal", "")])) + '<p>Free delivery on orders over 80.</p></nav>'
  '<div class="pg" id="pg"><header><button class="mb" id="mb" aria-label="Open menu" aria-expanded="false" aria-controls="dr"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h10M4 17h16"/></svg></button><b>Hearth & Co.</b></header><h1>Objects for<br>slow mornings.</h1><div class="gr"><i></i><i></i><i></i></div></div></div>',
  r'''const stg=$('#stg'),pg=$('#pg'),mb=$('#mb'),L=$$('#dr a');let o=false;
function set(v){o=v;stg.classList.toggle('open',v);mb.setAttribute('aria-expanded',v);L.forEach(a=>a.tabIndex=v?0:-1);if(v)later(()=>{},0)}
if(RM)pg.style.transition='none';mb.addEventListener('click',e=>{e.stopPropagation();set(!o)});pg.addEventListener('click',()=>{if(o)set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
demo(()=>set(!o),2400);later(()=>set(true),600);''',
  bg="linear-gradient(135deg,#7a2e17,#3b1409)", center=False)

TREE = [("Dashboard", "home", []), ("Projects", "folder", ["Atlas", "Beacon", "Cinder"]), ("Reports", "chart", ["Weekly", "Quarterly", "Custom"]), ("Team", "users", ["Members", "Roles", "Invites"]), ("Settings", "gear", ["Profile", "Billing"])]
D("nav-accordion-tree", "Accordion Menu Tree", NAV,
  "A sidebar menu whose groups open with true height animation, rotating chevrons and a threaded guide line, while the active page carries a soft pill that follows you between levels.",
  ["navigation", "accordion", "sidebar", "tree", "css-grid"],
  [("grid-template-rows 0fr/1fr", "height animation technique"), ("TREE", "groups, icons and children"), ("single (true)", "close other groups when one opens")],
  ".pn{width:270px;padding:12px;border-radius:20px;background:#fff;box-shadow:0 30px 60px -30px #3b2a6a55,0 0 0 1px #ecebf3}"
  ".gp>button{width:100%;display:flex;align-items:center;gap:12px;padding:11px 12px;border:0;border-radius:12px;background:none;color:#3c3a4a;font-size:14.5px;font-weight:500;text-align:left;transition:background .2s}.gp>button:hover{background:#f5f4fa}"
  ".gp>button .ch{margin-left:auto;transition:transform .35s cubic-bezier(.3,1.3,.4,1);color:#a3a0b5}.gp>button[aria-expanded=true] .ch{transform:rotate(90deg)}.gp>button[aria-expanded=true]{color:#17151f}"
  ".sub{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s cubic-bezier(.3,1,.4,1)}.sub.on{grid-template-rows:1fr}.sub>div{overflow:hidden}"
  ".sub ul{list-style:none;margin:2px 0 6px 23px;padding:0 0 0 14px;border-left:1.5px solid #e6e4ef}.sub a{position:relative;display:block;padding:8px 10px;border-radius:9px;font-size:13.5px;color:#6b6880;text-decoration:none;opacity:0;transform:translateX(-6px);transition:opacity .3s,transform .4s,color .2s}"
  ".sub.on a{opacity:1;transform:none;transition-delay:calc(var(--i)*50ms + 80ms)}.sub a:hover{color:#17151f}.sub a[aria-current=page]{color:#5b3df5;background:#f1edff;font-weight:600}.sub a[aria-current=page]::before{content:'';position:absolute;left:-16px;top:8px;bottom:8px;width:2px;border-radius:2px;background:#5b3df5}",
  '<nav class="pn" aria-label="Main">' + ''.join(
      f'<div class="gp"><button aria-expanded="false" {"aria-controls=" + chr(34) + "sb" + str(g) + chr(34) if kids else ""}>{ic(n)}{t}' + ('<svg class="ch" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>' if kids else '') + '</button>'
      + (f'<div class="sub" id="sb{g}"><div><ul>' + ''.join(f'<li><a href="#" style="--i:{j}" tabindex="-1">{k}</a></li>' for j, k in enumerate(kids)) + '</ul></div></div>' if kids else '') + '</div>'
      for g, (t, n, kids) in enumerate(TREE)) + '</nav>',
  r'''const G=$$('.gp').filter(g=>$('.sub',g));const single=true;
function tog(g,o){const b=$('button',g),s=$('.sub',g);b.setAttribute('aria-expanded',o);s.classList.toggle('on',o);$$('a',s).forEach(a=>a.tabIndex=o?0:-1)}
G.forEach(g=>$('button',g).addEventListener('click',()=>{const o=$('button',g).getAttribute('aria-expanded')!=='true';if(single)G.forEach(x=>x!==g&&tog(x,false));tog(g,o)}));
function cur(a){$$('.sub a').forEach(x=>x.removeAttribute('aria-current'));a.setAttribute('aria-current','page')}
$$('.sub a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();cur(a)}));if(RM)$$('.sub').forEach(s=>s.style.transition='none');
let gi=0,ai=0;tog(G[0],true);cur($('.sub a',G[0]));demo(()=>{const A=$$('.sub a',G[gi]);ai++;if(ai<A.length){cur(A[ai]);return}ai=0;tog(G[gi],false);gi=(gi+1)%G.length;tog(G[gi],true);cur($$('.sub a',G[gi])[0])},900);''',
  bg="#f4f2fb", fg="#17151f")

D("nav-snap-bottom-sheet", "Snapping Bottom Sheet", NAV,
  "A draggable bottom sheet that snaps between peek, half and full heights with a springy settle, dimming the map-like screen behind it in proportion to how far it is raised.",
  ["navigation", "bottom-sheet", "mobile", "drag", "spring"],
  [("SNAPS [.16,.5,.9]", "snap heights as a share of the screen"), ("spring k .18 / damping .72", "settle feel"), ("flick threshold .5 px/ms", "velocity that skips to the next snap")],
  ".ph{width:min(86vw,360px);height:min(88vh,660px);border-radius:44px;position:relative;overflow:hidden;background:#cfe3d6;box-shadow:0 40px 80px -30px #0007,inset 0 0 0 8px #101410;touch-action:none}"
  ".mp{position:absolute;inset:0;background:linear-gradient(90deg,#ffffff55 2px,transparent 2px) 0 0/60px 60px,linear-gradient(#ffffff55 2px,transparent 2px) 0 0/60px 60px,radial-gradient(circle at 30% 40%,#a8d4b9,transparent 30%),radial-gradient(circle at 75% 65%,#bcd9f0,transparent 35%),#d7e9dc}"
  ".pin{position:absolute;left:46%;top:34%;width:22px;height:22px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#ff5a4f;box-shadow:0 6px 12px #0004}.pin::after{content:'';position:absolute;inset:6px;border-radius:50%;background:#fff}"
  ".dim{position:absolute;inset:0;background:#0b0f0c;opacity:0;pointer-events:none}"
  ".sh{position:absolute;left:0;right:0;bottom:0;height:92%;border-radius:28px 28px 0 0;background:#fdfdfb;box-shadow:0 -10px 30px #0002;will-change:transform}"
  ".hd{padding:10px 0 4px;display:grid;place-items:center;cursor:grab}.hd i{width:40px;height:5px;border-radius:3px;background:#d3d6d0}"
  ".sh h3{margin:6px 22px 2px;font:700 21px " + SANS + ";letter-spacing:-.03em}.sh .s{margin:0 22px 14px;color:#6f766f;font-size:13.5px}"
  ".ch{display:flex;gap:8px;padding:0 22px 14px}.ch b{padding:8px 12px;border-radius:999px;background:#eef3ee;font-size:12.5px;font-weight:600;color:#2c3a2f}"
  ".rw{display:flex;gap:12px;align-items:center;padding:12px 22px;border-top:1px solid #eef0ec}.rw i{flex:none;width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#f6c99b,#ef8f6b)}.rw:nth-child(2n) i{background:linear-gradient(135deg,#a9d8ff,#6aa8ef)}.rw span{flex:1;display:grid;gap:6px}.rw span b{height:11px;width:60%;border-radius:6px;background:#dfe3dc}.rw span u{height:9px;width:40%;border-radius:6px;background:#eceee9}",
  '<div class="ph" id="ph"><div class="mp"></div><i class="pin"></i><i class="dim" id="dim"></i><section class="sh" id="sh" role="dialog" aria-label="Nearby places"><div class="hd" id="hd" role="slider" tabindex="0" aria-label="Sheet height" aria-valuemin="0" aria-valuemax="2" aria-valuenow="0" aria-valuetext="Peek"><i></i></div>'
  '<h3>Nearby coffee</h3><p class="s">12 places within a 10 minute walk</p><div class="ch"><b>Open now</b><b>Outdoor</b><b>Quiet</b></div>' + '<div class="rw"><i></i><span><b></b><u></u></span></div>' * 7 + '</section></div>',
  r'''const ph=$('#ph'),sh=$('#sh'),hd=$('#hd'),dim=$('#dim');const SNAPS=[.16,.5,.9],NAMES=['Peek','Half','Full'];let H=0,y=0,v=0,goal=0,si=0,drag=null;
function hOf(i){return ph.clientHeight*SNAPS[i]}function size(){H=sh.offsetHeight;goal=hOf(si);if(!drag&&!v)y=goal}
function snap(i){si=clamp(i,0,2);goal=hOf(si);hd.setAttribute('aria-valuenow',si);hd.setAttribute('aria-valuetext',NAMES[si])}
function loop(){if(!drag){if(RM){y=goal;v=0}else{v=(v+(goal-y)*.18)*.72;y+=v}}const ty=H-y;sh.style.transform=`translateY(${ty}px)`;dim.style.opacity=(clamp((y-hOf(0))/(hOf(2)-hOf(0)),0,1)*.45).toFixed(3);requestAnimationFrame(loop)}
hd.addEventListener('pointerdown',e=>{drag={y0:e.clientY,h0:y,t:performance.now(),ly:e.clientY,vel:0};hd.setPointerCapture(e.pointerId)});
hd.addEventListener('pointermove',e=>{if(!drag)return;const n=performance.now();drag.vel=(drag.ly-e.clientY)/Math.max(1,n-drag.t);drag.t=n;drag.ly=e.clientY;y=clamp(drag.h0+(drag.y0-e.clientY),hOf(0)*.7,hOf(2)*1.03)});
hd.addEventListener('pointerup',()=>{if(!drag)return;const vel=drag.vel;drag=null;v=0;if(Math.abs(vel)>.5)snap(si+(vel>0?1:-1));else{let b=0;SNAPS.forEach((s,i)=>{if(Math.abs(hOf(i)-y)<Math.abs(hOf(b)-y))b=i});snap(b)}});
hd.addEventListener('keydown',e=>{if(e.key==='ArrowUp'){e.preventDefault();snap(si+1)}if(e.key==='ArrowDown'){e.preventDefault();snap(si-1)}});
addEventListener('resize',size);size();y=goal;loop();const seq=[1,2,1,0];let q=0;demo(()=>{snap(seq[q++%4])},1500);''',
  bg="#0e120f")

D("nav-worm-pagination", "Worm Pagination", NAV,
  "Numbered pagination whose highlight travels like an inchworm, stretching to reach the new page before pulling its tail in, with a windowed range of numbers that shifts when you near the edges.",
  ["navigation", "pagination", "indicator", "accessible", "js"],
  [("TOTAL (20)", "number of pages"), ("WIN (5)", "numbers shown around the current page"), ("stretch / contract (.22s / .26s)", "worm phases")],
  ".pz{display:flex;align-items:center;gap:6px;padding:8px;border-radius:18px;background:#fff;box-shadow:0 20px 40px -24px #1d3a5c66,0 0 0 1px #e6ebf2}"
  ".pz button{position:relative;z-index:1;min-width:42px;height:42px;padding:0 10px;border:0;border-radius:12px;background:none;font-size:14.5px;font-weight:600;color:#5a6a80;font-variant-numeric:tabular-nums;transition:color .25s}.pz button:hover{color:#0d2440}.pz button[aria-current=page]{color:#fff}"
  ".pz button:disabled{opacity:.3;cursor:default}.pz .gap{min-width:24px;text-align:center;color:#a8b3c2;letter-spacing:.1em}.nums{position:relative;display:flex;gap:6px}"
  ".wm{position:absolute;top:0;height:42px;border-radius:12px;background:linear-gradient(135deg,#2d6cdf,#18b4c7);box-shadow:0 8px 18px -8px #2d6cdf}"
  ".info{margin-top:18px;text-align:center;color:#64758c;font-size:13px}",
  '<div><nav class="pz" aria-label="Pagination"><button id="pv" aria-label="Previous page"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg></button><div class="nums" id="nums"><i class="wm" id="wm"></i></div><button id="nx" aria-label="Next page"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button></nav><p class="info" id="info" aria-live="polite"></p></div>',
  r'''const TOTAL=20,WIN=5,nums=$('#nums'),wm=$('#wm'),info=$('#info');let cur=1,wx=0,ww=42,anim=0;
function range(){let a=Math.max(1,cur-2),b=Math.min(TOTAL,a+WIN-1);a=Math.max(1,b-WIN+1);const r=[];if(a>1){r.push(1);if(a>2)r.push('…')}for(let i=a;i<=b;i++)r.push(i);if(b<TOTAL){if(b<TOTAL-1)r.push('…');r.push(TOTAL)}return r}
function render(){$$('button,.gap',nums).forEach(e=>e.remove());range().forEach(p=>{if(p==='…'){const s=document.createElement('span');s.className='gap';s.textContent='…';s.setAttribute('aria-hidden','true');nums.appendChild(s);return}
 const b=document.createElement('button');b.textContent=p;b.setAttribute('aria-label','Page '+p);if(p===cur)b.setAttribute('aria-current','page');b.onclick=()=>go(p);nums.appendChild(b)});$('#pv').disabled=cur===1;$('#nx').disabled=cur===TOTAL;info.textContent=`Page ${cur} of ${TOTAL}`}
function place(t,anim){const b=$('[aria-current=page]',nums),nx=b.offsetLeft,nw=b.offsetWidth;if(!anim||RM){wx=nx;ww=nw;wm.style.transition='none';wm.style.left=wx+'px';wm.style.width=ww+'px';return}
 const L=Math.min(wx,nx),R=Math.max(wx+ww,nx+nw);wm.style.transition='left .22s cubic-bezier(.5,0,.5,1),width .22s cubic-bezier(.5,0,.5,1)';wm.style.left=L+'px';wm.style.width=(R-L)+'px';
 clearTimeout(anim);setTimeout(()=>{wm.style.transition='left .26s cubic-bezier(.3,1.3,.4,1),width .26s cubic-bezier(.3,1.3,.4,1)';wm.style.left=nx+'px';wm.style.width=nw+'px';wx=nx;ww=nw},220)}
function go(p){p=clamp(p,1,TOTAL);if(p===cur)return;const ob=$('[aria-current=page]',nums),ox=ob.offsetLeft;cur=p;render();
 const nb=$('[aria-current=page]',nums);wm.style.transition='none';wm.style.left=wx+'px';wm.offsetWidth;place(0,true)}
$('#pv').onclick=()=>go(cur-1);$('#nx').onclick=()=>go(cur+1);render();place(0,false);addEventListener('resize',()=>place(0,false));
let d=1;demo(()=>{const step=[1,1,2,1,3][Math.floor(Math.random()*5)];let n=cur+d*step;if(n>TOTAL||n<1){d=-d;n=cur+d*step}go(n)},1200);''',
  bg="#eef3f8", fg="#0d2440")

# ============================================================================ CARDS
D("card-holo-profile", "Holographic Profile Card", CARD,
  "A profile card that tilts toward the pointer while an iridescent foil sheen and fine diffraction lines slide across it, with a generated gradient avatar and a soft glare that tracks the light.",
  ["card", "3d", "tilt", "holographic", "profile"],
  [("max tilt (14deg)", "rotation range"), ("--hx / --hy", "foil and glare position"), ("foil gradient", "iridescent colors in .fo"), ("auto path", "figure-eight demo motion")],
  ".sc{perspective:900px}.cd{position:relative;width:min(78vw,300px);aspect-ratio:5/7;border-radius:26px;padding:26px;display:flex;flex-direction:column;background:linear-gradient(160deg,#1d2030,#0f1119);box-shadow:0 40px 80px -30px #000,inset 0 0 0 1px #ffffff1a;transform-style:preserve-3d;transform:rotateX(var(--rx)) rotateY(var(--ry));overflow:hidden;--rx:0deg;--ry:0deg;--hx:50%;--hy:50%}"
  ".fo{position:absolute;inset:0;background:repeating-linear-gradient(115deg,#ff8ad855 0,#8afff055 6%,#ffe38a55 12%,#8aa8ff55 18%,#ff8ad855 24%);background-size:300% 300%;background-position:var(--hx) var(--hy);mix-blend-mode:color-dodge;opacity:.7;filter:saturate(1.4)}"
  ".ln{position:absolute;inset:0;background:repeating-linear-gradient(90deg,#ffffff0d 0 1px,transparent 1px 4px);mix-blend-mode:overlay;-webkit-mask:radial-gradient(circle at var(--hx) var(--hy),#000,transparent 60%);mask:radial-gradient(circle at var(--hx) var(--hy),#000,transparent 60%)}"
  ".gl{position:absolute;inset:0;background:radial-gradient(circle at var(--hx) var(--hy),#ffffff44,transparent 45%);mix-blend-mode:soft-light}"
  ".av{position:relative;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffd0a8,#ff7a9a 45%,#6b5bff 100%);box-shadow:0 0 0 4px #ffffff14,0 10px 24px -6px #ff7a9a88;transform:translateZ(40px)}"
  ".av::after{content:'';position:absolute;inset:22% 30% 46% 30%;border-radius:50%;background:#ffffff40}"
  ".nm{position:relative;margin:auto 0 4px;font:700 26px/1.05 " + SANS + ";letter-spacing:-.03em;transform:translateZ(30px)}.rl{position:relative;font-size:13px;color:#a7acc2;transform:translateZ(20px)}"
  ".st{position:relative;display:flex;gap:18px;margin-top:18px;padding-top:16px;border-top:1px solid #ffffff14;transform:translateZ(16px)}.st div{display:grid;gap:2px}.st b{font-size:17px}.st small{font-size:11px;color:#8d93a8;letter-spacing:.06em;text-transform:uppercase}"
  ".bd{position:absolute;top:24px;right:24px;padding:6px 10px;border-radius:999px;font-size:11px;font-weight:700;letter-spacing:.08em;background:#ffffff14;box-shadow:inset 0 0 0 1px #ffffff26;transform:translateZ(36px)}",
  '<div class="sc"><article class="cd" id="cd" aria-label="Profile card"><i class="fo"></i><i class="ln"></i><i class="gl"></i><span class="bd">PRO</span><div class="av" aria-hidden="true"></div><h2 class="nm">Ines Calder</h2><p class="rl">Motion designer &middot; Lisbon</p><div class="st"><div><b>148</b><small>Projects</small></div><div><b>12.4k</b><small>Followers</small></div><div><b>4.9</b><small>Rating</small></div></div></article></div>',
  r'''const cd=$('#cd');let tx=.5,ty=.5,cx=.5,cy=.5,auto=true;
addEventListener('pointermove',e=>{auto=false;const r=cd.getBoundingClientRect();tx=clamp((e.clientX-r.left)/r.width,0,1);ty=clamp((e.clientY-r.top)/r.height,0,1)});
cd.addEventListener('pointerleave',()=>{tx=.5;ty=.5});
(function loop(ms){if(auto&&!RM){const t=ms/1000;tx=.5+Math.sin(t*.9)*.45;ty=.5+Math.sin(t*1.8)*.35}cx=lerp(cx,tx,.08);cy=lerp(cy,ty,.08);
 cd.style.setProperty('--ry',((cx-.5)*28).toFixed(2)+'deg');cd.style.setProperty('--rx',((.5-cy)*28).toFixed(2)+'deg');cd.style.setProperty('--hx',(cx*100).toFixed(1)+'%');cd.style.setProperty('--hy',(cy*100).toFixed(1)+'%');
 if(!RM||!auto)requestAnimationFrame(loop)})(0);''',
  bg="radial-gradient(circle at 50% 40%,#22263a,#07080c 70%)")

EXP = [("Alpine lake", "#7fc8f8", "#3b6fd1", "Trail 14"), ("Desert dunes", "#ffc58a", "#e0703c", "Route 9"), ("Pine valley", "#9be3b4", "#2f8f63", "Loop 3"), ("Coastal cliffs", "#d5b8ff", "#7a4ee0", "Path 21")]
D("card-expand-detail", "Expand to Detail Card", CARD,
  "Tapping a card in a grid grows it smoothly into a full detail view with the FLIP technique: the artwork, title and badge stay attached while the extra content fades in, then it folds back into place.",
  ["card", "flip", "expand", "shared-element", "grid"],
  [("FLIP duration (620ms)", "expand and collapse timing"), ("EXP", "card titles and gradient colors"), ("Escape / close button", "collapse")],
  ".gr{display:grid;grid-template-columns:repeat(2,min(40vw,200px));gap:14px}"
  ".cd{position:relative;height:min(30vh,170px);border-radius:22px;overflow:hidden;border:0;padding:0;text-align:left;background:#fff;box-shadow:0 18px 40px -22px #1c2a4a66;color:#121725}"
  ".cd .art{position:absolute;inset:0;background:radial-gradient(circle at 70% 20%,#ffffffaa,transparent 30%),linear-gradient(160deg,var(--a),var(--b))}"
  ".cd .art::after{content:'';position:absolute;left:0;right:0;bottom:0;height:45%;background:linear-gradient(transparent,#00000055)}"
  ".cd h3{position:absolute;left:16px;bottom:14px;margin:0;color:#fff;font:700 18px/1.1 " + SANS + ";letter-spacing:-.02em}.cd small{position:absolute;top:14px;left:16px;padding:5px 9px;border-radius:999px;background:#ffffff33;backdrop-filter:blur(6px);color:#fff;font-size:11px;font-weight:700}"
  ".ov{position:fixed;inset:0;background:#0b1020;opacity:0;pointer-events:none;transition:opacity .4s}.ov.on{opacity:.45;pointer-events:auto}"
  ".dt{position:fixed;z-index:5;border-radius:26px;overflow:hidden;background:#fff;box-shadow:0 40px 90px -30px #0b1020;display:none;color:#121725}.dt.on{display:block}"
  ".dt .art{position:absolute;left:0;right:0;top:0;height:46%;background:radial-gradient(circle at 70% 20%,#ffffffaa,transparent 30%),linear-gradient(160deg,var(--a),var(--b))}"
  ".dt h3{position:absolute;left:22px;top:calc(46% - 46px);margin:0;color:#fff;font:700 26px/1.1 " + SANS + ";letter-spacing:-.03em}.dt small{position:absolute;top:18px;left:22px;padding:5px 9px;border-radius:999px;background:#ffffff33;color:#fff;font-size:11px;font-weight:700}"
  ".dt .bd{position:absolute;left:22px;right:22px;top:calc(46% + 18px);opacity:0;transform:translateY(12px);transition:opacity .35s .25s,transform .45s .25s}.dt.full .bd{opacity:1;transform:none}"
  ".bd p{margin:0 0 14px;color:#5a6276;font-size:14px;line-height:1.5}.bd .m{display:flex;gap:10px}.bd .m b{flex:1;padding:12px;border-radius:14px;background:#f2f4f9;font-size:13px}.bd .m b u{display:block;text-decoration:none;color:#8a92a6;font-size:11px;font-weight:500;margin-bottom:2px}"
  ".x{position:absolute;top:14px;right:14px;width:38px;height:38px;border-radius:50%;border:0;background:#ffffff33;color:#fff;font-size:20px;line-height:1;opacity:0;transition:opacity .3s .2s}.dt.full .x{opacity:1}",
  '<div class="gr" id="gr">' + ''.join(f'<button class="cd" data-i="{i}" style="--a:{a};--b:{b}" aria-label="Open {t}"><i class="art"></i><small>{tag}</small><h3>{t}</h3></button>' for i, (t, a, b, tag) in enumerate(EXP)) + '</div>'
  '<i class="ov" id="ov"></i><section class="dt" id="dt" role="dialog" aria-modal="true" aria-labelledby="dh"><i class="art"></i><small id="dg"></small><h3 id="dh"></h3><div class="bd"><p>A gentle day route with wide views, two shaded rest points and a short scramble near the top. Best early, before the light flattens.</p><div class="m"><b><u>Distance</u>11.4 km</b><b><u>Climb</u>620 m</b><b><u>Time</u>4 h 10</b></div></div><button class="x" id="x" aria-label="Close">&times;</button></section>',
  r'''const C=$$('.cd'),dt=$('#dt'),ov=$('#ov');let open=-1,busy=false;const D=RM?1:620,EZ='cubic-bezier(.3,1,.3,1)';
function target(){const w=Math.min(innerWidth-32,440),h=Math.min(innerHeight-40,520);return{l:(innerWidth-w)/2,t:(innerHeight-h)/2,w,h}}
function rect(e){const r=e.getBoundingClientRect();return{l:r.left,t:r.top,w:r.width,h:r.height}}
function place(r){Object.assign(dt.style,{left:r.l+'px',top:r.t+'px',width:r.w+'px',height:r.h+'px'})}
function expand(i){if(busy||open>=0)return;busy=true;open=i;const c=C[i],a=rect(c),b=target();['--a','--b'].forEach(k=>dt.style.setProperty(k,c.style.getPropertyValue(k)));$('#dh').textContent=$('h3',c).textContent;$('#dg').textContent=$('small',c).textContent;
 place(b);dt.classList.add('on');c.style.visibility='hidden';ov.classList.add('on');
 const an=dt.animate([{transform:`translate(${a.l-b.l}px,${a.t-b.t}px) scale(${a.w/b.w},${a.h/b.h})`,borderRadius:'60px'},{transform:'none',borderRadius:'26px'}],{duration:D,easing:EZ});
 an.onfinish=()=>{dt.classList.add('full');$('#x').focus({preventScroll:true});busy=false}}
function collapse(){if(busy||open<0)return;busy=true;const c=C[open],a=rect(c),b=target();dt.classList.remove('full');ov.classList.remove('on');
 const an=dt.animate([{transform:'none'},{transform:`translate(${a.l-b.l}px,${a.t-b.t}px) scale(${a.w/b.w},${a.h/b.h})`}],{duration:D*.8,easing:EZ,fill:'forwards'});
 an.onfinish=()=>{dt.classList.remove('on');an.cancel();c.style.visibility='';c.focus({preventScroll:true});open=-1;busy=false}}
C.forEach((c,i)=>c.addEventListener('click',()=>expand(i)));$('#x').addEventListener('click',collapse);ov.addEventListener('click',collapse);addEventListener('keydown',e=>{if(e.key==='Escape')collapse()});
let k=0;demo(()=>{if(open>=0)collapse();else expand(k++%C.length)},2300);''',
  bg="#e9edf5", fg="#121725")

SWP = [("Kyoto", "Temples at dawn", "#ffb199", "#ff6a88"), ("Reykjavik", "Northern lights", "#9be7ff", "#4f6dff"), ("Marrakesh", "Spice markets", "#ffd36e", "#ff8a3d"), ("Queenstown", "Lakes and peaks", "#a8f0c6", "#2fb38a"), ("Lisbon", "Tiled hills", "#d9c2ff", "#8b5cf6")]
D("card-swipe-deck", "Swipe Deck", CARD,
  "A stack of cards you can drag and fling left or right: the top card rotates with your drag, a Keep or Skip stamp fades in by direction, and the next card rises from the pile with a spring.",
  ["card", "swipe", "drag", "gesture", "stack"],
  [("FLING (110px)", "drag distance that commits a swipe"), ("rotation (drag/14 deg)", "tilt while dragging"), ("SWP", "cards: title, line and gradient"), ("arrow keys", "swipe from the keyboard")],
  ".dk{position:relative;width:min(76vw,290px);aspect-ratio:3/4;touch-action:none}"
  ".cd{position:absolute;inset:0;border-radius:26px;overflow:hidden;background:linear-gradient(165deg,var(--a),var(--b));box-shadow:0 26px 50px -24px #2a1440aa;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:22px;user-select:none;cursor:grab;will-change:transform}"
  ".cd::before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 75% 22%,#ffffffb0 0 9%,transparent 10%),radial-gradient(ellipse at 50% 120%,#00000055,transparent 60%)}"
  ".cd::after{content:'';position:absolute;left:-10%;right:-10%;bottom:28%;height:38%;background:linear-gradient(#ffffff2a,#ffffff10);clip-path:polygon(0 100%,18% 40%,32% 70%,52% 10%,70% 60%,84% 35%,100% 100%)}"
  ".cd h3,.cd p{position:relative;z-index:1;margin:0}.cd h3{font:800 30px/1 " + SANS + ";letter-spacing:-.04em}.cd p{opacity:.85;margin-top:6px;font-size:14px}"
  ".sp{position:absolute;top:22px;z-index:2;padding:6px 12px;border:3px solid;border-radius:10px;font:800 20px " + SANS + ";letter-spacing:.08em;opacity:0}.sp.k{left:20px;color:#d6ffe9;transform:rotate(-14deg)}.sp.s{right:20px;color:#ffe0e6;transform:rotate(14deg)}"
  ".ac{display:flex;justify-content:center;gap:18px;margin-top:22px}.ac button{width:58px;height:58px;border-radius:50%;border:0;background:#fff;box-shadow:0 12px 24px -12px #2a144088;font-size:22px;font-weight:700;color:#ff5a7a}.ac button+button{color:#22b57a}",
  '<div><div class="dk" id="dk" aria-live="polite"></div><div class="ac"><button id="no" aria-label="Skip">&#10005;</button><button id="ok" aria-label="Keep">&#10003;</button></div></div>',
  r'''const SWP=''' + json.dumps(SWP) + r''',dk=$('#dk');const FLING=110;let q=0,drag=null;
function mk(i){const [t,l,a,b]=SWP[i%SWP.length],e=document.createElement('article');e.className='cd';e.style.setProperty('--a',a);e.style.setProperty('--b',b);e.setAttribute('aria-label',t+', '+l);e.innerHTML=`<span class="sp k">KEEP</span><span class="sp s">SKIP</span><h3>${t}</h3><p>${l}</p>`;return e}
function layout(){$$('.cd',dk).forEach((c,i,a)=>{const d=a.length-1-i;c.style.zIndex=10-d;if(c!==drag?.el){c.style.transition=RM?'none':'transform .5s cubic-bezier(.3,1.4,.4,1)';c.style.transform=`translateY(${d*14}px) scale(${1-d*.05})`;c.style.opacity=d>2?0:1}})}
function fill(){while($$('.cd',dk).length<4){dk.prepend(mk(q++))}layout()}
function topCard(){const a=$$('.cd',dk);return a[a.length-1]}
function fling(dir){const c=topCard();if(!c)return;c.style.transition=RM?'none':'transform .45s cubic-bezier(.3,.6,.4,1),opacity .45s';c.style.transform=`translate(${dir*innerWidth}px,-40px) rotate(${dir*28}deg)`;c.style.opacity=0;$(dir>0?'.sp.k':'.sp.s',c).style.opacity=1;setTimeout(()=>{c.remove();fill()},RM?0:430)}
function move(c,dx,dy){c.style.transform=`translate(${dx}px,${dy}px) rotate(${dx/14}deg)`;$('.sp.k',c).style.opacity=clamp(dx/FLING,0,1);$('.sp.s',c).style.opacity=clamp(-dx/FLING,0,1)}
dk.addEventListener('pointerdown',e=>{const c=topCard();if(!c)return;drag={el:c,x:e.clientX,y:e.clientY};c.style.transition='none';dk.setPointerCapture(e.pointerId)});
dk.addEventListener('pointermove',e=>{if(drag)move(drag.el,e.clientX-drag.x,(e.clientY-drag.y)*.4)});
dk.addEventListener('pointerup',e=>{if(!drag)return;const dx=e.clientX-drag.x,c=drag.el;drag=null;if(Math.abs(dx)>FLING)fling(Math.sign(dx));else{move(c,0,0);layout()}});
$('#no').onclick=()=>fling(-1);$('#ok').onclick=()=>fling(1);addEventListener('keydown',e=>{if(e.key==='ArrowLeft')fling(-1);if(e.key==='ArrowRight')fling(1)});fill();
let ph=0;demo(()=>{const c=topCard();if(!c)return;const dir=ph++%3===1?-1:1;c.style.transition='transform .6s cubic-bezier(.3,1,.4,1)';move(c,dir*60,-6);later(()=>fling(dir),650)},1900);''',
  bg="linear-gradient(160deg,#fff1ea,#f1e9ff)")

TIERS = [("Starter", 0, 0, "For side projects", ["3 projects", "Basic analytics", "Community support"], False), ("Studio", 24, 19, "For growing teams", ["Unlimited projects", "Advanced analytics", "Priority support", "Custom domains"], True), ("Scale", 64, 51, "For organisations", ["Everything in Studio", "SSO and audit logs", "Dedicated manager"], False)]


def tier(t, m, y, d, feats, hot):
    li = ''.join(f'<li>{f}</li>' for f in feats)
    return (f'<article class="tr{" hot" if hot else ""}">' + ('<span class="pop">Most popular</span>' if hot else '') +
            f'<h3>{t}</h3><p class="d">{d}</p><p class="pr"><span class="cu">$</span><b data-m="{m}" data-y="{y}">{m}</b><span class="per">/mo</span></p><ul>{li}</ul><button>{"Start free" if not m else "Choose " + t}</button></article>')


D("card-glow-pricing-tiers", "Glow Border Pricing Tiers", CARD,
  "Three pricing tiers whose borders light up where the pointer passes, a featured plan wrapped in a slowly turning conic halo, and prices that roll smoothly when switching between monthly and yearly billing.",
  ["card", "pricing", "glow", "conic-gradient", "toggle"],
  [("TIERS", "names, monthly and yearly prices, features"), ("--gx / --gy", "pointer light position"), ("halo speed (6s)", "featured border rotation"), ("roll (500ms)", "price count duration")],
  ".wr{display:grid;justify-items:center;gap:22px}.bill{display:flex;padding:4px;border-radius:999px;background:#151821;border:1px solid #ffffff12;position:relative}.bill button{position:relative;z-index:1;border:0;background:none;padding:8px 16px;border-radius:999px;font-size:13px;font-weight:600;color:#9aa0b3}.bill button[aria-pressed=true]{color:#0a0b10}"
  ".bill i{position:absolute;top:4px;bottom:4px;left:4px;width:var(--w,80px);border-radius:999px;background:#e9ecf5;transition:transform .4s cubic-bezier(.3,1.3,.4,1),width .4s}.bill em{font-style:normal;color:#4fe0a8;font-size:11px;margin-left:4px}"
  ".row{display:flex;gap:14px;align-items:stretch}.tr{--gx:-200px;--gy:-200px;position:relative;width:min(29vw,210px);padding:22px 18px;border-radius:22px;background:radial-gradient(240px circle at var(--gx) var(--gy),#ffffff12,transparent 45%),#10121a;display:flex;flex-direction:column;gap:8px}"
  ".tr::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(200px circle at var(--gx) var(--gy),#9fb8ff,transparent 60%),#ffffff14;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none}"
  ".hot{transform:translateY(-10px);background:radial-gradient(240px circle at var(--gx) var(--gy),#ffffff14,transparent 45%),linear-gradient(170deg,#191c2c,#10121a)}"
  ".hot::after{content:'';position:absolute;inset:-1px;border-radius:23px;padding:1.5px;background:conic-gradient(from var(--ha),#7c9cff,#c06bff,#ff7ab6,#ffcf6b,#7c9cff);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:ha 6s linear infinite;filter:drop-shadow(0 0 8px #c06bff88)}"
  "@property --ha{syntax:'<angle>';inherits:false;initial-value:0deg}@keyframes ha{to{--ha:360deg}}"
  ".pop{position:absolute;top:-11px;left:50%;transform:translateX(-50%);padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;background:linear-gradient(90deg,#7c9cff,#c06bff);white-space:nowrap}"
  ".tr h3{margin:0;font-size:16px}.tr .d{margin:0;font-size:12.5px;color:#8b91a5}.pr{margin:8px 0 4px;display:flex;align-items:baseline;gap:2px}.pr b{font:800 34px/1 " + SANS + ";letter-spacing:-.04em;font-variant-numeric:tabular-nums}.cu{color:#9aa0b3}.per{color:#8b91a5;font-size:13px}"
  ".tr ul{list-style:none;margin:6px 0 10px;padding:0;display:grid;gap:7px;font-size:12.5px;color:#c4c8d6}.tr li::before{content:'';display:inline-block;width:12px;height:7px;border-left:2px solid #4fe0a8;border-bottom:2px solid #4fe0a8;transform:rotate(-45deg) translateY(-2px);margin-right:8px}"
  ".tr button{margin-top:auto;border:0;border-radius:12px;padding:11px;font-size:13.5px;font-weight:700;background:#1d2130;color:#e9ecf5}.hot button{background:linear-gradient(90deg,#7c9cff,#c06bff);color:#fff}"
  "@media (max-width:620px){.row{flex-direction:column}.tr{width:78vw}.hot{transform:none}}",
  '<div class="wr"><div class="bill" role="group" aria-label="Billing period"><i id="bi"></i><button aria-pressed="true" data-p="m">Monthly</button><button aria-pressed="false" data-p="y">Yearly<em>-20%</em></button></div><div class="row" id="row">' + ''.join(tier(*t) for t in TIERS) + '</div></div>',
  r'''const T=$$('.tr'),P=$$('.bill button'),bi=$('#bi');let per='m',auto=true;
function light(x,y){T.forEach(t=>{const r=t.getBoundingClientRect();t.style.setProperty('--gx',x-r.left+'px');t.style.setProperty('--gy',y-r.top+'px')})}
addEventListener('pointermove',e=>{auto=false;light(e.clientX,e.clientY)});
function roll(el,to){const from=+el.textContent;if(RM||from===to){el.textContent=to;return}const t0=performance.now();(function s(n){const k=Math.min(1,(n-t0)/500),e=1-Math.pow(1-k,3);el.textContent=Math.round(from+(to-from)*e);if(k<1)requestAnimationFrame(s)})(t0)}
function setP(p){per=p;P.forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p));const b=P.find(b=>b.dataset.p===p);bi.style.width=b.offsetWidth+'px';bi.style.transform=`translateX(${b.offsetLeft-4}px)`;$$('.pr b').forEach(e=>roll(e,+e.dataset[p]))}
P.forEach(b=>b.onclick=()=>setP(b.dataset.p));setP('m');addEventListener('resize',()=>setP(per));
(function loop(ms){if(!auto)return;const t=ms/1000;light(innerWidth/2+Math.sin(t*.8)*innerWidth*.38,innerHeight/2+Math.sin(t*1.3)*innerHeight*.22);if(!RM)requestAnimationFrame(loop)})(1200);
demo(()=>setP(per==='m'?'y':'m'),2600);''',
  bg="#07080c")

D("card-diagonal-flip", "Diagonal Flip Card", CARD,
  "A card that turns over around its diagonal axis instead of a flat edge, catching a moving band of light as it rotates, with a stats back face and keyboard or click control.",
  ["card", "flip", "3d", "lighting", "css"],
  [("rotate3d(1,1,0,180deg)", "diagonal flip axis"), ("900ms", "flip duration"), ("sheen", "light band on .lt"), ("2400 (ms)", "auto-demo flip interval")],
  ".sc{perspective:1000px}.cd{position:relative;width:min(74vw,280px);aspect-ratio:1;border:0;padding:0;background:none;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.5,0,.2,1)}.cd.f{transform:rotate3d(1,1,0,180deg)}"
  ".fc{position:absolute;inset:0;border-radius:28px;backface-visibility:hidden;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:24px;text-align:left}"
  ".fr{background:conic-gradient(from 210deg at 70% 30%,#ffcf70,#ff7e5f,#c2418f,#5b3aa6,#ffcf70);color:#fff}.fr::before{content:'';position:absolute;width:70%;aspect-ratio:1;right:-12%;top:-12%;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fff6,#fff0 60%)}"
  ".fr h3{position:relative;margin:0;font:800 38px/.95 " + SANS + ";letter-spacing:-.05em}.fr small{position:relative;font-size:12px;letter-spacing:.2em;text-transform:uppercase;opacity:.85}"
  ".bk{transform:rotate3d(1,1,0,180deg);background:#15121f;color:#efe9ff;box-shadow:inset 0 0 0 1px #ffffff14}.bk h4{margin:0;font-size:15px;color:#bcaee6}.bk .g{display:grid;grid-template-columns:1fr 1fr;gap:10px}.bk .g div{padding:12px;border-radius:14px;background:#211c30}.bk b{display:block;font-size:22px}.bk span{font-size:11px;color:#9c93b8}"
  ".lt{position:absolute;inset:0;border-radius:28px;pointer-events:none;background:linear-gradient(135deg,transparent 35%,#ffffff55 50%,transparent 65%) 0 0/250% 250%;background-position:100% 100%;transition:background-position .9s cubic-bezier(.5,0,.2,1);mix-blend-mode:overlay}.cd.f .lt{background-position:0 0}"
  ".hint{margin-top:22px;text-align:center;color:#8f86ad;font-size:13px}",
  '<div class="sc"><button class="cd" id="cd" aria-pressed="false" aria-label="Flip card"><div class="fc fr"><small>Season 04</small><h3>Night<br>Market<br>Tour</h3><small>Tap to flip</small></div><div class="fc bk"><h4>Tour stats</h4><div class="g"><div><b>18</b><span>Cities</span></div><div><b>42k</b><span>Tickets</span></div><div><b>96%</b><span>Sold</span></div><div><b>4.8</b><span>Rating</span></div></div><small style="color:#9c93b8">Tap to flip back</small></div><i class="lt"></i></button><p class="hint">Click or press Enter</p></div>',
  r'''const cd=$('#cd');if(RM)cd.style.transition='none';function flip(){const f=cd.classList.toggle('f');cd.setAttribute('aria-pressed',f)}cd.addEventListener('click',flip);demo(flip,2400);''',
  bg="radial-gradient(circle at 50% 35%,#2a2140,#0c0a12 70%)")

D("card-tear-off-ticket", "Tear-off Ticket", CARD,
  "An event ticket card with a perforated stub: drag or press the stub and it tears away along the dotted line with a slight rotation and fall, then a fresh ticket slides back in.",
  ["card", "ticket", "drag", "physics", "svg"],
  [("TEAR (70px)", "drag distance that tears the stub"), ("perforation radial-gradient", "hole size and spacing"), ("fall rotation (18deg)", "stub tumble")],
  ".tk{position:relative;display:flex;width:min(92vw,520px);height:190px;filter:drop-shadow(0 24px 30px #3a2a1866)}"
  ".mn,.stb{position:relative;background:#fff8ee;color:#2a1f14}.mn{flex:1;border-radius:20px 0 0 20px;padding:22px 24px;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(120deg,#fff8ee 60%,#ffe9cc)}"
  ".mn::after,.stb::before{content:'';position:absolute;top:0;bottom:0;width:10px;background:radial-gradient(circle at 10px 50%,#00000000 5px,#fff8ee 5.5px) 0 0/10px 16px}.mn::after{right:-10px;transform:scaleX(-1)}"
  ".mn small{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#a0744a}.mn h3{margin:4px 0 0;font:400 30px/1 " + SERIF + ";letter-spacing:-.01em}.mn .r{display:flex;gap:22px}.mn .r b{display:block;font-size:15px}.mn .r span{font-size:11px;color:#9a8470}"
  ".stb{width:130px;border-radius:0 20px 20px 0;display:grid;place-items:center;align-content:center;gap:8px;border-left:2px dashed #d9c0a0;cursor:grab;touch-action:none;transform-origin:0 100%;will-change:transform}.stb::before{left:-10px}"
  ".stb .q{width:70px;height:70px;background:conic-gradient(#2a1f14 25%,#fff8ee 0 50%,#2a1f14 0 75%,#fff8ee 0) 0 0/14px 14px;border-radius:8px;box-shadow:inset 0 0 0 4px #fff8ee}.stb span{font:700 13px " + MONO + ";letter-spacing:.08em}"
  ".stb:focus-visible{outline:2px solid #e07a2c}.msg{position:absolute;right:20px;top:50%;transform:translateY(-50%);font:600 13px " + SANS + ";color:#a0744a;opacity:0;transition:opacity .4s}.msg.on{opacity:1}",
  '<div class="tk" id="tk"><div class="mn"><div><small>Hall C &middot; Row 7 &middot; Seat 14</small><h3>A Night of Strings</h3></div><div class="r"><div><b>Fri 12 Jun</b><span>Date</span></div><div><b>19:30</b><span>Doors</span></div><div><b>Gate 3</b><span>Entry</span></div></div></div>'
  '<div class="stb" id="stb" role="button" tabindex="0" aria-label="Tear off stub"><i class="q" aria-hidden="true"></i><span>ADMIT 1</span></div><p class="msg" id="msg" aria-live="polite">Enjoy the show</p></div>',
  r'''const stb=$('#stb'),msg=$('#msg');const TEAR=70;let drag=null,torn=false;
function pose(dx,dy){const a=clamp(dx/6,0,14);stb.style.transform=`translate(${Math.max(0,dx)}px,${Math.max(0,dy)*.3}px) rotate(${a}deg)`}
function tear(){if(torn)return;torn=true;msg.classList.add('on');stb.setAttribute('aria-label','Stub torn');if(RM){stb.style.opacity=0}else stb.animate([{transform:getComputedStyle(stb).transform==='none'?'none':getComputedStyle(stb).transform},{transform:'translate(140px,240px) rotate(18deg)',opacity:0}],{duration:900,easing:'cubic-bezier(.5,0,.7,.4)',fill:'forwards'});later(reset,1800)}
function reset(){torn=false;stb.getAnimations().forEach(a=>a.cancel());stb.style.opacity='';stb.style.transform='translateX(60px)';stb.style.opacity=0;msg.classList.remove('on');stb.setAttribute('aria-label','Tear off stub');requestAnimationFrame(()=>{stb.style.transition='transform .6s cubic-bezier(.3,1.3,.4,1),opacity .4s';stb.style.transform='none';stb.style.opacity=1;setTimeout(()=>stb.style.transition='',650)})}
stb.addEventListener('pointerdown',e=>{if(torn)return;drag={x:e.clientX,y:e.clientY};stb.setPointerCapture(e.pointerId)});
stb.addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;pose(dx,dy);if(dx>TEAR){drag=null;tear()}});
stb.addEventListener('pointerup',()=>{if(!drag)return;drag=null;stb.style.transition='transform .4s cubic-bezier(.3,1.5,.4,1)';stb.style.transform='none';setTimeout(()=>stb.style.transition='',420)});
stb.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();torn?reset():tear()}});
demo(()=>{if(torn)return;let s=0;const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}s+=6;pose(s,s*.4);if(s>=TEAR+6){clearInterval(id);tear()}},16)},3600);later(()=>{},0);''',
  bg="#f0e4d2", fg="#2a1f14")

# ---------------------------------------------------------------- more cards
D("card-parallax-layer-tilt", "Parallax Layer Tilt Card", CARD,
  "A poster card that tilts toward the pointer while its sky, two mountain ridges and title float at different depths, with a soft glare that slides across the surface.",
  ["card", "3d", "parallax", "tilt", "pointer"],
  [("MAX_TILT (24deg / 20deg)", "rotation range on each axis"), ("--z per layer", "depth of sky, ridges and title"), ("spring 0.08", "how quickly the card follows")],
  ".sc{perspective:1100px}"
  ".cd{--rx:0deg;--ry:0deg;--gx:50%;--gy:30%;position:relative;width:min(78vw,300px);aspect-ratio:3/4;border-radius:26px;transform-style:preserve-3d;transform:rotateX(var(--rx)) rotateY(var(--ry));box-shadow:0 40px 70px -30px #000c,0 0 0 1px #ffffff14}"
  ".ly{position:absolute;inset:0;border-radius:26px;clip-path:inset(0 round 26px);transform:translateZ(var(--z,0px))}"
  ".sky{background:radial-gradient(circle at 68% 30%,#ffe2b0 0 9%,#ffb27a55 10%,transparent 32%),linear-gradient(#23173f,#6b3a6e 55%,#f08a5d)}"
  ".ly svg{position:absolute;left:-6%;width:112%;bottom:0}"
  ".tx{display:flex;flex-direction:column;justify-content:flex-end;padding:24px;color:#fff;clip-path:none}.tx small{font-size:11px;letter-spacing:.28em;text-transform:uppercase;opacity:.75}.tx h3{margin:6px 0 0;font:700 34px/1 " + SERIF + ";text-shadow:0 8px 24px #0008}"
  ".gl{background:radial-gradient(circle at var(--gx) var(--gy),#ffffff40,transparent 45%);mix-blend-mode:soft-light}"
  ".bd{position:absolute;top:18px;right:18px;padding:6px 10px;border-radius:99px;background:#ffffff22;backdrop-filter:blur(6px);font-size:11px;color:#fff;letter-spacing:.1em;clip-path:none;inset:auto 18px auto auto}",
  '<div class="sc"><div class="cd" id="cd" role="img" aria-label="Poster card: Summit Hours, a mountain sunset">'
  '<div class="ly sky" style="--z:0px"></div>'
  '<div class="ly" style="--z:24px"><svg viewBox="0 0 300 160" preserveAspectRatio="none" height="55%"><path d="M0 160V90l40-30 34 22 46-52 44 40 30-18 46 36 60-30v102z" fill="#3a2550"/></svg></div>'
  '<div class="ly" style="--z:48px"><svg viewBox="0 0 300 120" preserveAspectRatio="none" height="34%"><path d="M0 120V70l52-34 38 26 50-40 58 46 40-22 62 30v44z" fill="#1a1230"/></svg></div>'
  '<div class="ly tx" style="--z:80px"><small>Edition 07</small><h3>Summit<br>Hours</h3></div>'
  '<span class="ly bd" style="--z:60px">LIMITED</span><div class="ly gl" style="--z:1px"></div></div></div>',
  r'''const cd=$('#cd');let tx=0,ty=0,x=0,y=0,t=0;
function aim(cx,cy){const r=cd.getBoundingClientRect();tx=clamp((cx-r.left)/r.width-.5,-.6,.6);ty=clamp((cy-r.top)/r.height-.5,-.6,.6)}
addEventListener('pointermove',e=>aim(e.clientX,e.clientY));document.documentElement.addEventListener('pointerleave',()=>{tx=ty=0});
function loop(){if(LIVE){t+=.016;tx=Math.sin(t*1.1)*.42;ty=Math.sin(t*1.7+1)*.3}x=lerp(x,tx,.08);y=lerp(y,ty,.08);
 cd.style.setProperty('--ry',(x*24).toFixed(2)+'deg');cd.style.setProperty('--rx',(-y*20).toFixed(2)+'deg');cd.style.setProperty('--gx',(50+x*120)+'%');cd.style.setProperty('--gy',(40+y*120)+'%');requestAnimationFrame(loop)}
if(!RM)loop();''',
  bg="radial-gradient(circle at 50% 40%,#2b1d40,#09070f 70%)")

GLW = [("Library pass", "No. 0042 7781", "#8fd3ff", "#6b7dff"), ("Studio access", "Member since 2021", "#ffb4d0", "#b36bff"), ("Transit card", "Zones 1 to 4", "#9ff2c8", "#2fb3a0")]
D("card-glass-wallet-stack", "Frosted Wallet Stack", CARD,
  "Three frosted-glass pass cards rest in a neat stack over drifting colour; open the stack to fan them out, pick one and it glides to the front as the rest tuck back in.",
  ["card", "glassmorphism", "stack", "wallet", "spring"],
  [("GLW", "card titles, lines and gradient colours"), ("FAN (118px)", "spacing when the stack is open"), ("backdrop-filter blur(18px)", "frost strength")],
  ".bl{position:fixed;inset:0;filter:blur(50px);opacity:.75}.bl i{position:absolute;width:46vmin;height:46vmin;border-radius:50%;animation:dr 14s ease-in-out infinite alternate}.bl i:nth-child(1){background:#6b7dff;left:8%;top:10%}.bl i:nth-child(2){background:#ff7ab6;right:6%;top:30%;animation-delay:-5s}.bl i:nth-child(3){background:#2fd3a0;left:30%;bottom:0;animation-delay:-9s}@keyframes dr{to{transform:translate(8vmin,-6vmin) scale(1.2)}}"
  ".wl{position:relative;width:min(84vw,330px);height:210px}"
  ".pc{position:absolute;left:0;top:0;width:100%;height:200px;border-radius:22px;border:0;padding:20px 22px;text-align:left;display:flex;flex-direction:column;justify-content:space-between;color:#fff;background:linear-gradient(135deg,color-mix(in srgb,var(--a) 45%,transparent),color-mix(in srgb,var(--b) 30%,transparent));backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%);box-shadow:inset 0 0 0 1px #ffffff40,inset 0 1px 0 #ffffff70,0 24px 40px -20px #0009;transition:transform .7s cubic-bezier(.3,1.3,.4,1),filter .5s}"
  ".pc b{font-size:19px;letter-spacing:-.01em}.pc span{font:500 13px " + MONO + ";opacity:.85}.pc .ch{width:42px;height:30px;border-radius:7px;background:linear-gradient(135deg,#fff8,#fff2);box-shadow:inset 0 0 0 1px #fff6}"
  ".pc .r{display:flex;justify-content:space-between;align-items:center}",
  '<div class="bl" aria-hidden="true"><i></i><i></i><i></i></div><div class="wl" id="wl">' + ''.join(
      f'<button class="pc" style="--a:{a};--b:{b}" aria-label="{t}"><div class="r"><b>{t}</b><i class="ch"></i></div><span>{l}</span></button>' for t, l, a, b in GLW) + '</div>',
  r'''const wl=$('#wl'),C=$$('.pc',wl);const FAN=118;let order=C.map((_,i)=>i),open=false;
function lay(){const n=order.length;order.forEach((ci,pos)=>{const c=C[ci];c.style.zIndex=n-pos;if(open){c.style.transform=`translateY(${(pos-1)*FAN*.62}px) rotate(${(pos-1)*-3}deg) scale(.92)`;c.style.filter='none'}else{c.style.transform=`translateY(${pos*-14}px) scale(${1-pos*.06})`;c.style.filter=pos?'brightness(.8)':'none'}c.setAttribute('aria-expanded',open)})}
C.forEach((c,ci)=>c.addEventListener('click',()=>{if(!open){open=true}else{order=[ci,...order.filter(k=>k!==ci)];open=false}lay()}));
if(RM)C.forEach(c=>c.style.transition='none');lay();
let k=0;demo(()=>{if(!open){open=true;lay()}else{const ci=order[(k++%2)+1];order=[ci,...order.filter(v=>v!==ci)];open=false;lay()}},1700);''',
  bg="#0d0b18")

BEAM = [("Realtime sync", "Edits land everywhere in under 80 ms.", "bolt"), ("Version history", "Rewind any file to any moment.", "layers"), ("Shared inbox", "One queue for the whole team.", "mail"), ("Smart scheduling", "Find time without the back and forth.", "cal"), ("Role controls", "Decide who sees what, per folder.", "users"), ("Insights", "Weekly reports that write themselves.", "chart")]
D("card-border-beam-grid", "Border Beam Cards", CARD,
  "A grid of feature cards whose borders carry a travelling comet of light; each beam runs on its own phase and the hovered card brightens, speeds up and lifts.",
  ["card", "border", "conic-gradient", "css", "features"],
  [("--speed (6s)", "lap time of the beam"), ("--beam colour", "comet colour"), ("BEAM", "card titles, copy and icons")],
  "@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}"
  ".gd{display:grid;grid-template-columns:repeat(3,minmax(0,190px));gap:14px;padding:18px}@media (max-width:620px){.gd{grid-template-columns:repeat(2,minmax(0,1fr))}}"
  ".fc{--speed:6s;--beam:#8ab4ff;position:relative;padding:18px;border-radius:18px;background:#10131c;color:#dfe5f5;isolation:isolate;transition:transform .4s cubic-bezier(.3,1.4,.4,1)}"
  ".fc::before{content:'';position:absolute;inset:0;padding:1px;border-radius:inherit;background:conic-gradient(from var(--a),transparent 0 70%,var(--beam) 84%,#fff 88%,transparent 92%),linear-gradient(#ffffff14,#ffffff14);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:sp var(--speed) linear infinite;animation-delay:var(--d);z-index:-1}"
  ".fc::after{content:'';position:absolute;inset:0;border-radius:inherit;background:radial-gradient(120% 80% at 50% 0,#8ab4ff1a,transparent 60%);opacity:0;transition:opacity .4s;z-index:-1}"
  ".fc:hover,.fc.hot,.fc:focus-within{transform:translateY(-4px)}.fc:hover::after,.fc.hot::after{opacity:1}.fc:hover::before,.fc.hot::before{--speed:2.4s}"
  "@keyframes sp{to{--a:360deg}}.fc .ico{color:var(--beam)}.fc h4{margin:12px 0 4px;font-size:15px}.fc p{margin:0;font-size:13px;line-height:1.45;color:#98a2bb}",
  '<div class="gd">' + ''.join(f'<article class="fc" tabindex="0" style="--d:-{i*1.1:.1f}s;--beam:{c}">{ic(n)}<h4>{t}</h4><p>{p}</p></article>' for i, ((t, p, n), c) in enumerate(zip(BEAM, ["#8ab4ff", "#c18cff", "#62e3b5", "#ffb35c", "#ff7ab6", "#7fe0ff"]))) + '</div>',
  r'''const F=$$('.fc');let i=0;demo(()=>{F.forEach(f=>f.classList.remove('hot'));F[i++%F.length].classList.add('hot')},1500);_stop.push(()=>F.forEach(f=>f.classList.remove('hot')));''',
  bg="#07080c")

KPI = [("Revenue", 48210, "$", "", "+12.4%"), ("Active users", 9384, "", "", "+3.1%"), ("Churn", 2.4, "", "%", "-0.6%")]
D("card-odometer-kpi", "Odometer KPI Cards", CARD,
  "Dashboard stat cards whose digits roll like a mechanical odometer to each new value while a sparkline redraws beneath and the change chip flips colour.",
  ["card", "dashboard", "numbers", "odometer", "sparkline"],
  [("KPI", "label, start value, prefix, suffix"), ("roll .9s cubic-bezier", "digit roll timing"), ("REFRESH (3200ms)", "demo update interval")],
  ".rw{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;padding:16px}"
  ".kc{width:200px;padding:18px 18px 12px;border-radius:20px;background:linear-gradient(#ffffff,#f6f7fb);box-shadow:0 1px 0 #fff inset,0 18px 40px -24px #2b3a6b55,0 0 0 1px #e4e8f2}"
  ".kc small{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#6a7390;font-weight:600}"
  ".ch{padding:3px 8px;border-radius:99px;font-size:11px;background:#e2f8ee;color:#0f8a5f;transition:background .4s,color .4s}.ch.dn{background:#fde8ea;color:#c33a4c}"
  ".nm{display:flex;margin:10px 0 6px;font:700 30px/1 " + SANS + ";letter-spacing:-.03em;color:#141a2e;height:32px;overflow:hidden;font-variant-numeric:tabular-nums}"
  ".dg{display:inline-block;height:32px;overflow:hidden}.dg span{display:flex;flex-direction:column;transition:transform .9s cubic-bezier(.2,.9,.2,1)}.dg span i{font-style:normal;height:32px;line-height:32px}"
  "svg{width:100%;height:44px;display:block}svg path.l{fill:none;stroke:#5468ff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:stroke-dashoffset 1s ease}svg path.f{fill:url(#kg);transition:opacity .6s}",
  '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="kg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5468ff" stop-opacity=".25"/><stop offset="1" stop-color="#5468ff" stop-opacity="0"/></linearGradient></defs></svg>'
  '<div class="rw" id="rw"></div>',
  r'''const KPI=''' + json.dumps(KPI) + r''',rw=$('#rw');
const fmt=(v,dec)=>dec?v.toFixed(1):Math.round(v).toLocaleString('en-US');
const cards=KPI.map(([lab,v,pre,suf,ch])=>{const e=document.createElement('article');e.className='kc';e.innerHTML=`<small>${lab}<b class="ch">${ch}</b></small><div class="nm" aria-hidden="true"></div><p class="sr" aria-live="polite"></p><svg viewBox="0 0 160 44" preserveAspectRatio="none"><path class="f"/><path class="l"/></svg>`;rw.appendChild(e);return{e,v,pre,suf,dec:v%1!==0,pts:Array.from({length:12},()=>Math.random())}});
function digits(el,str){const old=[...el.children];el.innerHTML='';[...str].forEach((ch,i)=>{if(/\d/.test(ch)){const d=document.createElement('b');d.className='dg';d.innerHTML='<span>'+Array.from({length:10},(_,k)=>'<i>'+k+'</i>').join('')+'</span>';const s=d.firstChild;const prev=old[i]&&old[i].dataset.v;s.style.transform=`translateY(${-(prev?+prev:0)*32}px)`;d.dataset.v=ch;el.appendChild(d);requestAnimationFrame(()=>requestAnimationFrame(()=>{s.style.transform=`translateY(${-ch*32}px)`}))}else{const t=document.createElement('b');t.textContent=ch;t.style.fontWeight='inherit';el.appendChild(t)}})}
function spark(c){const P=c.pts,W=160,H=44;const d=P.map((p,i)=>(i?'L':'M')+(i/(P.length-1)*W).toFixed(1)+' '+(H-4-p*(H-10)).toFixed(1)).join(' ');const l=$('path.l',c.e),f=$('path.f',c.e);l.setAttribute('d',d);f.setAttribute('d',d+` L${W} ${H} L0 ${H}Z`);const len=l.getTotalLength?l.getTotalLength():300;l.style.transition='none';l.style.strokeDasharray=len;l.style.strokeDashoffset=RM?0:len;l.getBoundingClientRect();l.style.transition='';l.style.strokeDashoffset=0}
function show(c,delta){const s=c.pre+fmt(c.v,c.dec)+c.suf;digits($('.nm',c.e),s);$('.sr',c.e).textContent=s;if(delta!=null){const ch=$('.ch',c.e);ch.textContent=(delta>=0?'+':'')+delta.toFixed(1)+'%';ch.classList.toggle('dn',delta<0)}spark(c)}
cards.forEach(c=>show(c));
demo(()=>cards.forEach(c=>{const d=(Math.random()-.4)*8;c.v=Math.max(0,c.v*(1+d/100));c.pts.shift();c.pts.push(clamp(c.pts[c.pts.length-1]+(Math.random()-.45)*.5,0,1));show(c,d)}),3200);''',
  bg="#eef1f8", fg="#141a2e")

SW = [("Clay", "#c9785a"), ("Sage", "#8aa883"), ("Ink", "#2f3a5a"), ("Sand", "#d9b98a")]
D("card-quick-view-product", "Quick-View Product Card", CARD,
  "A product card for a hand-thrown vase: swatches recolour the generated vase with a soft ink sweep, size chips slide a pill, and the add button morphs into a tick as a dot flies to the bag.",
  ["card", "ecommerce", "swatches", "micro-interaction", "svg"],
  [("SW", "swatch names and colours"), ("sizes", "chip labels"), ("fly curve .7s", "dot flight to the bag")],
  ".pd{position:relative;width:min(88vw,320px);border-radius:26px;background:#fffdf9;box-shadow:0 30px 60px -30px #5a3a2a55,0 0 0 1px #eee3d6;overflow:hidden;color:#2b211a}"
  ".im{position:relative;height:220px;background:radial-gradient(circle at 50% 110%,#00000014,transparent 55%),linear-gradient(#f6ede2,#efe2d2);display:grid;place-items:center;overflow:hidden}"
  ".im svg{height:180px;filter:drop-shadow(0 18px 14px #5a3a2a33)}.im .sw{position:absolute;inset:0;background:var(--c);clip-path:circle(0 at 50% 50%);opacity:.18}"
  ".bag{position:absolute;top:14px;right:14px;width:40px;height:40px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 6px 16px -8px #5a3a2a66}.bag b{position:absolute;top:-4px;right:-4px;min-width:18px;height:18px;border-radius:9px;background:#2b211a;color:#fff;font-size:11px;display:grid;place-items:center;transform:scale(0);transition:transform .4s cubic-bezier(.3,1.8,.4,1)}.bag b.on{transform:scale(1)}"
  ".bd{padding:18px 20px 20px}.bd h3{margin:0;font:600 20px " + SERIF + "}.bd .pr{display:flex;justify-content:space-between;align-items:baseline;margin-top:4px;color:#8a7563;font-size:13px}.bd .pr b{color:#2b211a;font-size:18px}"
  "fieldset{border:0;margin:14px 0 0;padding:0;display:flex;gap:10px;align-items:center}legend{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#8a7563;margin-bottom:8px;padding:0}"
  ".sws label{width:26px;height:26px;border-radius:50%;background:var(--c);box-shadow:0 0 0 2px #fffdf9,0 0 0 3px transparent;transition:box-shadow .3s;cursor:pointer}.sws input:checked+label{box-shadow:0 0 0 2px #fffdf9,0 0 0 4px var(--c)}.sws input:focus-visible+label{outline:2px solid #2b211a;outline-offset:4px}"
  ".sz{position:relative;background:#f3ebe1;border-radius:12px;padding:3px;gap:0}.sz label{position:relative;z-index:1;padding:7px 14px;font-size:13px;cursor:pointer;transition:color .3s}.sz input:checked+label{color:#fff}.sz input:focus-visible+label{outline:2px solid #2b211a;border-radius:9px}.sz .pl{position:absolute;top:3px;bottom:3px;left:3px;border-radius:9px;background:#2b211a;transition:transform .45s cubic-bezier(.3,1.3,.4,1),width .45s}"
  ".ad{margin-top:16px;width:100%;height:48px;border:0;border-radius:14px;background:#2b211a;color:#fff;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;transition:background .4s,width .5s cubic-bezier(.3,1.2,.4,1)}.ad.ok{background:#4f8a5b}.ad svg{width:20px;height:20px}.ad path{stroke-dasharray:24;stroke-dashoffset:24;transition:stroke-dashoffset .5s .15s}.ad.ok path{stroke-dashoffset:0}"
  ".dot{position:fixed;width:14px;height:14px;border-radius:50%;pointer-events:none;z-index:9}",
  '<article class="pd" style="--c:#c9785a"><div class="im"><i class="sw" id="swp"></i><svg viewBox="0 0 120 180" aria-hidden="true"><defs><linearGradient id="vg" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".45" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs><path id="vs" d="M44 6h32v10c0 8 22 22 22 62 0 46-14 92-38 96-24-4-38-50-38-96 0-40 22-54 22-62z" fill="#c9785a" style="transition:fill .6s"/><path d="M44 6h32v10c0 8 22 22 22 62 0 46-14 92-38 96-24-4-38-50-38-96 0-40 22-54 22-62z" fill="url(#vg)"/><ellipse cx="60" cy="8" rx="16" ry="3" fill="#0003"/></svg>'
  '<span class="bag" id="bag" aria-label="Bag">' + ic("cart") + '<b id="bc" aria-live="polite">0</b></span></div>'
  '<div class="bd"><h3>Hand-thrown vase</h3><div class="pr"><span>Stoneware, 28 cm</span><b>$64</b></div>'
  '<fieldset class="sws"><legend class="sr">Colour</legend>' + ''.join(f'<input class="sr" type="radio" name="c" id="c{i}" value="{n}" data-c="{c}"{" checked" if i == 0 else ""}><label for="c{i}" style="--c:{c}" title="{n}"><span class="sr">{n}</span></label>' for i, (n, c) in enumerate(SW)) + '</fieldset>'
  '<fieldset class="sz"><legend class="sr">Size</legend><i class="pl" id="pl"></i>' + ''.join(f'<input class="sr" type="radio" name="s" id="s{i}" value="{s}"{" checked" if i == 1 else ""}><label for="s{i}">{s}</label>' for i, s in enumerate(["Small", "Medium", "Large"])) + '</fieldset>'
  '<button class="ad" id="ad"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span id="al">Add to bag</span></button></div></article>',
  r'''const vs=$('#vs'),swp=$('#swp'),pl=$('#pl'),ad=$('#ad'),al=$('#al'),bc=$('#bc'),bag=$('#bag');let n=0;
function colour(c){vs.setAttribute('fill',c);swp.style.setProperty('--c',c);if(!RM)swp.animate([{clipPath:'circle(0 at 50% 60%)',opacity:.35},{clipPath:'circle(75% at 50% 60%)',opacity:0}],{duration:800,easing:'ease-out'})}
$$('.sws input').forEach(r=>r.addEventListener('change',()=>colour(r.dataset.c)));
function pill(){const r=$('.sz input:checked+label'),p=r.parentNode.getBoundingClientRect(),b=r.getBoundingClientRect();pl.style.width=b.width+'px';pl.style.transform=`translateX(${b.left-p.left-3}px)`}
$$('.sz input').forEach(r=>r.addEventListener('change',pill));addEventListener('resize',pill);pill();
function add(){if(ad.classList.contains('ok'))return;ad.classList.add('ok');al.textContent='Added';const a=ad.getBoundingClientRect(),b=bag.getBoundingClientRect();
 const done=()=>{n++;bc.textContent=n;bc.classList.add('on')};
 if(RM)done();else{const d=document.createElement('i');d.className='dot';d.style.background=vs.getAttribute('fill');d.style.left=a.left+a.width/2+'px';d.style.top=a.top+'px';document.body.appendChild(d);const dx=b.left+b.width/2-(a.left+a.width/2),dy=b.top+b.height/2-a.top;
  const an=d.animate([{transform:'translate(0,0) scale(1)'},{transform:`translate(${dx*.5}px,${dy-80}px) scale(1.3)`},{transform:`translate(${dx}px,${dy}px) scale(.4)`}],{duration:700,easing:'cubic-bezier(.5,0,.6,1)'});an.onfinish=()=>{d.remove();done()};setTimeout(()=>{if(d.isConnected){d.remove();done()}},900)}
 setTimeout(()=>{ad.classList.remove('ok');al.textContent='Add to bag'},1800)}
ad.addEventListener('click',add);
let k=0;demo(()=>{const s=k++%4;if(s<3){const R=$$('.sws input'),r=R[(k)%R.length];r.checked=true;colour(r.dataset.c);const Z=$$('.sz input');Z[k%3].checked=true;pill()}else add()},1500);''',
  bg="#efe6da", fg="#2b211a")

NOTE = [("Build finished", "Release 4.2 is ready to ship", "bolt", "#7c9cff"), ("New comment", "Ana replied in Design review", "chat", "#ff8fb1"), ("Calendar", "Standup moves to 10:30", "cal", "#ffc26b"), ("Invite accepted", "Theo joined the workspace", "users", "#62e3b5"), ("Weekly report", "Traffic up 14% this week", "chart", "#b38cff")]
D("card-notification-stack", "Stacking Notification Cards", CARD,
  "Incoming notifications slide in on top of a compact stack; tap the stack and every card springs out into a list with a stagger, then folds back into a neat pile.",
  ["card", "notifications", "stack", "spring", "list"],
  [("NOTE", "titles, lines, icons and accent colours"), ("GAP (78px)", "spacing in the expanded list"), ("MAX (6)", "cards kept before the oldest drops")],
  ".ns{position:relative;width:min(90vw,340px);height:330px}"
  ".hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;color:#c9cfe0;font-size:13px}.hd button{border:0;background:#ffffff14;border-radius:99px;padding:6px 12px;color:#e8ecf7;font-size:12px}"
  ".st{position:relative;width:100%;border:0;padding:0;background:none;display:block;text-align:left;height:280px}"
  ".nt{position:absolute;left:0;right:0;top:0;display:flex;gap:12px;align-items:center;padding:14px;border-radius:18px;background:#1b1f2bee;backdrop-filter:blur(14px);box-shadow:inset 0 0 0 1px #ffffff12,0 18px 30px -18px #000;color:#eef1f8;transition:transform .6s cubic-bezier(.3,1.3,.4,1),opacity .4s;transform-origin:50% 0}"
  ".nt .ib{flex:none;width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 22%,transparent);color:var(--c)}.nt b{display:block;font-size:14px}.nt span{font-size:12.5px;color:#a3abc2}.nt time{margin-left:auto;align-self:flex-start;font-size:11px;color:#7d859c}",
  '<div class="ns"><div class="hd"><span id="cnt" aria-live="polite">Notifications</span><button id="tg" aria-expanded="false">Show all</button></div><div class="st" id="st" role="list"></div></div>',
  r'''const NOTE=''' + json.dumps(NOTE) + r''',ICO=''' + json.dumps({k: ic(k) for k in ["bolt", "chat", "cal", "users", "chart"]}) + r''',st=$('#st'),tg=$('#tg'),cnt=$('#cnt');const GAP=78,MAX=6;let open=false,q=0,items=[];
function lay(){items.forEach((e,i)=>{const z=items.length-i;e.style.zIndex=z;if(open){e.style.transform=`translateY(${i*GAP}px)`;e.style.opacity=1;e.style.transitionDelay=(i*.045)+'s'}else{e.style.transform=`translateY(${Math.min(i,2)*12}px) scale(${1-Math.min(i,2)*.05})`;e.style.opacity=i>2?0:1;e.style.transitionDelay='0s'}});tg.textContent=open?'Collapse':'Show all';tg.setAttribute('aria-expanded',open);cnt.textContent=items.length+' notifications'}
function push(){const [t,l,i,c]=NOTE[q++%NOTE.length],e=document.createElement('div');e.className='nt';e.setAttribute('role','listitem');e.style.setProperty('--c',c);e.innerHTML=`<span class="ib">${ICO[i]}</span><div><b>${t}</b><span>${l}</span></div><time>now</time>`;e.style.transform='translateY(-40px) scale(.96)';e.style.opacity=0;if(RM)e.style.transition='none';st.prepend(e);items.unshift(e);if(items.length>MAX){items.pop().remove()}e.getBoundingClientRect();lay()}
tg.addEventListener('click',()=>{open=!open;lay()});st.addEventListener('click',()=>{open=!open;lay()});
push();push();push();let k=0;demo(()=>{if(k++%3===2){open=!open;lay()}else push()},1700);''',
  bg="radial-gradient(circle at 30% 0,#24304f,#090b12 70%)")

PAN = [("Fjord", "Glass-still water at first light", "#9ad7ff", "#2a5bd7"), ("Canyon", "Rust walls and a ribbon of river", "#ffc08a", "#c2452f"), ("Grove", "Moss, mist and ancient trunks", "#b9f0b0", "#2f7a4a"), ("Tundra", "Wide quiet under violet skies", "#e2c8ff", "#5b3fc2"), ("Reef", "Warm shallows and coral gardens", "#a5fff0", "#0f9e98")]
D("card-expanding-panels", "Expanding Panel Cards", CARD,
  "A row of tall destination cards where the active one widens to reveal its story while the others shrink into slim panels with rotated titles; it cycles and responds to click and arrow keys.",
  ["card", "gallery", "flex", "accordion", "keyboard"],
  [("PAN", "titles, captions and gradient colours"), ("flex-grow 5", "width of the open panel"), ("CYCLE (2600ms)", "demo interval")],
  ".rw{display:flex;gap:10px;width:min(94vw,720px);height:min(70vh,360px)}"
  ".pn{position:relative;flex:1;min-width:52px;border:0;border-radius:22px;overflow:hidden;padding:0;background:linear-gradient(170deg,var(--a),var(--b));color:#fff;text-align:left;transition:flex-grow .8s cubic-bezier(.3,1,.3,1)}"
  ".pn[aria-expanded=true]{flex-grow:5}"
  ".pn::before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 70% 25%,#ffffffaa 0 6%,transparent 7%),linear-gradient(transparent 40%,#0008)}"
  ".pn::after{content:'';position:absolute;left:-10%;right:-10%;bottom:20%;height:40%;background:#00000030;clip-path:polygon(0 100%,15% 50%,30% 70%,50% 20%,68% 60%,85% 40%,100% 100%)}"
  ".pn .v{position:absolute;left:50%;bottom:22px;z-index:1;transform:translateX(-50%) rotate(-90deg);transform-origin:50% 50%;white-space:nowrap;font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:13px;transition:opacity .4s}"
  ".pn .ct{position:absolute;left:22px;right:22px;bottom:22px;z-index:1;opacity:0;transform:translateY(16px);transition:opacity .5s,transform .6s cubic-bezier(.3,1,.3,1)}"
  ".pn .ct h3{margin:0;font:700 30px/1 " + SERIF + "}.pn .ct p{margin:6px 0 0;font-size:14px;opacity:.9}"
  ".pn[aria-expanded=true] .v{opacity:0}.pn[aria-expanded=true] .ct{opacity:1;transform:none;transition-delay:.25s}",
  '<div class="rw" id="rw">' + ''.join(f'<button class="pn" style="--a:{a};--b:{b}" aria-expanded="{"true" if i == 0 else "false"}"><span class="v">{t}</span><div class="ct"><h3>{t}</h3><p>{p}</p></div></button>' for i, (t, p, a, b) in enumerate(PAN)) + '</div>',
  r'''const P=$$('.pn');let cur=0;function sel(i){cur=(i+P.length)%P.length;P.forEach((p,k)=>p.setAttribute('aria-expanded',k===cur))}
P.forEach((p,i)=>{p.addEventListener('click',()=>sel(i));p.addEventListener('mouseenter',()=>{if(!LIVE)sel(i)})});
addEventListener('keydown',e=>{if(e.key==='ArrowRight'){sel(cur+1);P[cur].focus()}if(e.key==='ArrowLeft'){sel(cur-1);P[cur].focus()}});
if(RM)P.forEach(p=>p.style.transition='none');demo(()=>sel(cur+1),2600);''',
  bg="#0c0d12")

WX = [("Larkhaven", "sun", 24, "Clear and bright"), ("Mistral Bay", "rain", 13, "Light rain"), ("Frostmere", "snow", -3, "Snow showers"), ("Oakridge", "cloud", 17, "Drifting cloud")]
D("card-living-weather", "Living Weather Card", CARD,
  "A weather card whose sky is alive: sunbeams turn, rain slants, snow drifts or clouds roll behind the reading, and the temperature counts to each new city as it cycles.",
  ["card", "weather", "canvas", "ambient", "widget"],
  [("WX", "city, condition, temperature, caption"), ("DROPS (90)", "rain and snow particle count"), ("CYCLE (3400ms)", "demo interval")],
  ".wc{position:relative;width:min(86vw,320px);height:400px;border-radius:30px;overflow:hidden;color:#fff;box-shadow:0 40px 70px -34px #000c;transition:background 1s;background:var(--sky)}"
  ".wc canvas{position:absolute;inset:0;width:100%;height:100%}"
  ".in{position:absolute;inset:0;padding:26px;display:flex;flex-direction:column;justify-content:space-between}"
  ".in small{font-size:12px;letter-spacing:.2em;text-transform:uppercase;opacity:.8}.in h3{margin:4px 0 0;font-size:24px;font-weight:600}"
  ".tp{font:200 96px/1 " + SANS + ";letter-spacing:-.06em;font-variant-numeric:tabular-nums}.tp sup{font-size:34px;vertical-align:top;margin-left:4px}"
  ".nx{display:flex;gap:6px}.nx button{flex:1;border:0;border-radius:12px;padding:8px 0;background:#ffffff22;color:#fff;font-size:12px;backdrop-filter:blur(6px)}.nx button[aria-pressed=true]{background:#ffffff55}",
  '<article class="wc" id="wc"><canvas id="cv" aria-hidden="true"></canvas><div class="in"><div><small id="cn">Now</small><h3 id="ct"></h3></div><div><div class="tp" aria-live="polite"><span id="tv">0</span><sup>&deg;</sup></div><p id="cp" style="margin:0;opacity:.85"></p></div>'
  '<div class="nx" role="group" aria-label="City">' + ''.join(f'<button aria-pressed="false" data-i="{i}">{c.split()[0]}</button>' for i, (c, *_r) in enumerate(WX)) + '</div></div></article>',
  r'''const WX=''' + json.dumps(WX) + r''',SKY={sun:'linear-gradient(170deg,#3b8cff,#7cc4ff 60%,#ffd59a)',rain:'linear-gradient(170deg,#2b3550,#53627f)',snow:'linear-gradient(170deg,#7d93b8,#c7d4ea)',cloud:'linear-gradient(170deg,#5d7aa6,#a5b8d6)'};
const wc=$('#wc'),cv=$('#cv'),x=cv.getContext('2d'),tv=$('#tv');let W,H,dpr,mode='sun',cur=-1,temp=0,P=[],t=0;const DROPS=90;
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wc.getBoundingClientRect();W=cv.width=Math.max(1,r.width*dpr);H=cv.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
for(let i=0;i<DROPS;i++)P.push({x:Math.random(),y:Math.random(),s:.4+Math.random()*.6,p:Math.random()*6});
function set(i){if(i===cur)return;cur=i;const [c,m,tg,cap]=WX[i];mode=m;wc.style.setProperty('--sky',SKY[m]);$('#ct').textContent=c;$('#cp').textContent=cap;$$('.nx button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
 const a=temp,t0=performance.now();(function st(now){const k=RM?1:Math.min(1,(now-t0)/900),e=1-Math.pow(1-k,3);temp=Math.round(lerp(a,tg,e));tv.textContent=temp;if(k<1)requestAnimationFrame(st)})(t0)}
function draw(){t+=RM?0:.016;x.clearRect(0,0,W,H);
 if(mode==='sun'){const cx=W*.78,cy=H*.18;x.save();x.translate(cx,cy);x.rotate(t*.15);for(let i=0;i<12;i++){x.rotate(Math.PI/6);const g=x.createLinearGradient(0,0,0,H*.7);g.addColorStop(0,'rgba(255,240,200,.35)');g.addColorStop(1,'rgba(255,240,200,0)');x.fillStyle=g;x.beginPath();x.moveTo(-8*dpr,0);x.lineTo(8*dpr,0);x.lineTo(40*dpr,H*.7);x.lineTo(-40*dpr,H*.7);x.fill()}x.restore();const g=x.createRadialGradient(cx,cy,0,cx,cy,60*dpr);g.addColorStop(0,'rgba(255,250,225,1)');g.addColorStop(.35,'rgba(255,230,160,.9)');g.addColorStop(1,'rgba(255,220,150,0)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,60*dpr,0,7);x.fill()}
 if(mode==='cloud'||mode==='rain'||mode==='snow'){for(let i=0;i<5;i++){const cx=((i*.27+t*.012*(1+i*.2))%1.4-.2)*W,cy=H*(.1+i*.07);x.fillStyle=mode==='rain'?'rgba(40,50,75,.55)':'rgba(255,255,255,.35)';for(let k=0;k<4;k++){x.beginPath();x.arc(cx+k*26*dpr,cy+Math.sin(k*2)*6*dpr,(28+k%2*12)*dpr,0,7);x.fill()}}}
 if(mode==='rain'){x.strokeStyle='rgba(200,220,255,.5)';x.lineWidth=1.2*dpr;x.beginPath();for(const p of P){p.y+=.02*p.s*(RM?0:1);if(p.y>1){p.y=-.05;p.x=Math.random()}const px=p.x*W,py=p.y*H;x.moveTo(px,py);x.lineTo(px-4*dpr,py+16*dpr*p.s)}x.stroke()}
 if(mode==='snow'){x.fillStyle='rgba(255,255,255,.9)';for(const p of P){p.y+=.003*p.s*(RM?0:1);if(p.y>1){p.y=-.02;p.x=Math.random()}const px=(p.x+Math.sin(t+p.p)*.02)*W;x.beginPath();x.arc(px,p.y*H,(1+p.s*2)*dpr,0,7);x.fill()}}
 requestAnimationFrame(draw)}
$$('.nx button').forEach(b=>b.addEventListener('click',()=>set(+b.dataset.i)));set(0);draw();demo(()=>set((cur+1)%WX.length),3400);''',
  bg="#0e1220")

# ============================================================================ PAGE TRANSITIONS
# Every demo is a two-page mini site (a journal index and a story page) that flips between
# the pages on its own every few seconds; the buttons inside each page trigger the same
# transition, and the demo loop stops on the first real input.
PT_STORIES = [("Salt flats at noon", "#ffd6a5", "#ff7a59"), ("Night ferry north", "#a0c4ff", "#4f5bd5"), ("The orchard year", "#caffbf", "#3a9d5d")]
PT_A = ('<section class="pg pa" data-i="0" aria-label="Journal index"><header class="nv"><b>Field Journal</b><span>Issue 12</span></header>'
        '<div class="hx"><small>Stories from the road</small><h1 class="ht">Slow travel,<br>written down.</h1></div><div class="gr">'
        + ''.join(f'<article class="sc"><i class="art" style="--a:{a};--b:{b}"></i><b>{t}</b><span>{6 + i * 3} min read</span></article>' for i, (t, a, b) in enumerate(PT_STORIES))
        + '</div><button class="go" data-go="1">Read the story &rarr;</button></section>')
PT_B = ('<section class="pg pb" data-i="1" aria-label="Story"><header class="nv"><b>Field Journal</b><span>Story</span></header>'
        '<i class="hero" style="--a:#ffd6a5;--b:#ff7a59"></i><div class="bdy"><small>Essay &middot; 6 min read</small><h1 class="ht">Salt flats at noon</h1>'
        '<p>The horizon dissolves first. By midday the ground and the sky are the same pale colour, and the only way to tell up from down is the small shadow under your boots.</p>'
        '<p class="s2">We walked until the car was a single dark grain behind us, then sat and listened to nothing at all.</p></div>'
        '<button class="go" data-go="0">&larr; Back to journal</button></section>')
PT_CSS = (".stage{position:fixed;inset:0;overflow:hidden;background:var(--bg0,#0b0c10)}"
          ".pg{position:absolute;inset:0;padding:22px 28px;overflow:hidden;visibility:hidden}.pg.on{visibility:visible}"
          ".pa{background:#f6f1e8;color:#1f1a14}.pb{background:#12131a;color:#eef0f6}"
          ".nv{display:flex;justify-content:space-between;align-items:center;font-size:13px;letter-spacing:.02em}.nv b{font:700 16px " + SERIF + "}.nv span{opacity:.6}"
          ".hx{margin:5vh 0 3vh}.hx small,.bdy small{font-size:11px;letter-spacing:.24em;text-transform:uppercase;opacity:.6}"
          ".ht{margin:8px 0 0;font:600 clamp(28px,6vw,54px)/1.02 " + SERIF + ";letter-spacing:-.02em}"
          ".gr{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.sc b{display:block;margin-top:8px;font-size:14px}.sc span{font-size:12px;opacity:.6}"
          ".art,.hero{display:block;border-radius:14px;background:radial-gradient(circle at 70% 30%,#fff9 0 8%,transparent 9%),linear-gradient(160deg,var(--a),var(--b))}.art{aspect-ratio:4/3}"
          ".hero{height:34vh;margin:16px 0 18px;border-radius:18px}.bdy p{max-width:62ch;font-size:15px;line-height:1.6;color:#b9bfd0;margin:10px 0 0}"
          ".go{position:absolute;right:28px;bottom:22px;border:0;border-radius:99px;padding:12px 20px;font-weight:600;background:#1f1a14;color:#f6f1e8}.pb .go{background:#eef0f6;color:#12131a}"
          "@media (max-width:560px){.gr{grid-template-columns:1fr 1fr}.gr .sc:nth-child(3){display:none}}")
PT_JS = r'''const P=$$('.pg'),stage=$('.stage');let cur=0,busy=false;
function show(i){P.forEach((p,k)=>{const on=k===i;p.classList.toggle('on',on);p.setAttribute('aria-hidden',!on);p.inert=!on})}
function A(el,k,o){return new Promise(r=>{const op=Object.assign({duration:600,easing:'cubic-bezier(.7,0,.2,1)',fill:'both'},o);const a=el.animate(k,op);let d=false;const f=()=>{if(!d){d=true;r(a)}};a.onfinish=f;setTimeout(f,op.duration+(op.delay||0)+120)})}
const wait=ms=>new Promise(r=>setTimeout(r,ms));const clean=(...e)=>e.forEach(el=>el&&el.getAnimations&&el.getAnimations().forEach(a=>a.cancel()));
async function go(i,ev){if(busy||i===cur)return;busy=true;const from=P[cur],to=P[i];const swap=()=>{show(i);cur=i};
 try{if(RM)swap();else await T(from,to,swap,ev)}finally{clean(from,to);busy=false}}
$$('[data-go]').forEach(b=>b.addEventListener('click',e=>go(+b.dataset.go,e)));show(0);
demo(()=>go(1-cur),3600);
'''


def PTX(slug, name, summary, tags, params, css, tjs, overlay="", bg0="#0b0c10"):
    D(slug, name, PT, summary, tags, params, PT_CSS + css,
      '<main class="stage" style="--bg0:' + bg0 + '">' + PT_A + PT_B + overlay + '</main>',
      PT_JS + tjs, center=False)


PTX("pt-tri-panel-sweep", "Tri-Panel Sweep", "Three coloured panels race across the screen in a tight stagger, the last one carrying the destination's name, then peel away the other side to reveal the new page.",
    ["page-transition", "wipe", "stagger", "panels", "waapi"],
    [("--p1/--p2/--p3", "panel colours"), ("STAGGER (90ms)", "delay between panels"), ("duration (520ms)", "time per sweep")],
    ".sw{position:absolute;inset:0;pointer-events:none;z-index:5}.sw i{position:absolute;inset:0;transform:translateX(-101%)}.sw i:nth-child(1){background:#ff7a59}.sw i:nth-child(2){background:#ffd166}.sw i:nth-child(3){background:#1f1a14;display:grid;place-items:center;color:#f6f1e8;font:600 clamp(22px,5vw,44px) " + SERIF + "}",
    r'''const L=$$('.sw i'),lab=L[2];const STAGGER=90;
async function T(from,to,swap){lab.textContent=to.dataset.i==='1'?'Salt flats at noon':'Field Journal';
 await Promise.all(L.map((l,k)=>A(l,[{transform:'translateX(-101%)'},{transform:'translateX(0)'}],{duration:520,delay:k*STAGGER})));swap();await wait(160);
 await Promise.all(L.map((l,k)=>A(l,[{transform:'translateX(0)'},{transform:'translateX(101%)'}],{duration:520,delay:(2-k)*STAGGER})));clean(...L)}''',
    overlay='<div class="sw" aria-hidden="true"><i></i><i></i><i></i></div>')

PTX("pt-origin-ripple", "Origin Ripple Reveal", "The next page opens as a circle from the exact point you pressed, chased by two thin echo rings, so the new view feels like it grew out of the button.",
    ["page-transition", "clip-path", "circle", "origin", "ripple"],
    [("origin", "pointer position, or the button centre"), ("duration (750ms)", "reveal time"), ("ring colour", "echo stroke colour")],
    ".rg{position:absolute;width:20px;height:20px;margin:-10px;border-radius:50%;border:1.5px solid #ff7a59;pointer-events:none;z-index:6;opacity:0}",
    r'''const R=$$('.rg');
async function T(from,to,swap,ev){const b=$('.go',from).getBoundingClientRect();const ox=ev&&ev.clientX?ev.clientX:b.left+b.width/2,oy=ev&&ev.clientY?ev.clientY:b.top+b.height/2;
 const rad=Math.hypot(Math.max(ox,innerWidth-ox),Math.max(oy,innerHeight-oy));to.classList.add('on');to.style.zIndex=3;
 R.forEach((r,k)=>{r.style.left=ox+'px';r.style.top=oy+'px';A(r,[{transform:'scale(0)',opacity:.9},{transform:`scale(${rad/8})`,opacity:0}],{duration:900,delay:k*120,easing:'cubic-bezier(.2,.7,.3,1)',fill:'none'})});
 await A(to,[{clipPath:`circle(0px at ${ox}px ${oy}px)`},{clipPath:`circle(${rad}px at ${ox}px ${oy}px)`}],{duration:750,easing:'cubic-bezier(.65,0,.25,1)'});to.style.zIndex='';swap()}''',
    overlay='<i class="rg" aria-hidden="true"></i><i class="rg" aria-hidden="true"></i>')

PTX("pt-zoom-portal", "Zoom Through Portal", "The camera dives into the first story's artwork: the index scales up around that picture until the artwork fills the screen and becomes the story page's hero.",
    ["page-transition", "zoom", "portal", "camera", "transform"],
    [("target", "the element zoomed into (.art)"), ("duration (900ms)", "dive time"), ("blur(6px)", "motion blur at peak speed")],
    "",
    r'''async function T(from,to,swap){if(from.dataset.i==='0'){const a=$('.art',from).getBoundingClientRect(),s=Math.max(innerWidth/a.width,innerHeight/a.height)*1.15,cx=a.left+a.width/2,cy=a.top+a.height/2;
  from.style.transformOrigin=`${cx}px ${cy}px`;await A(from,[{transform:'scale(1)',filter:'blur(0)'},{transform:`scale(${s})`,filter:'blur(6px)',offset:.85},{transform:`scale(${s})`,filter:'blur(0)'}],{duration:900,easing:'cubic-bezier(.7,0,.3,1)'});
  swap();await A(to,[{opacity:0,transform:'scale(1.08)'},{opacity:1,transform:'scale(1)'}],{duration:500,easing:'ease-out'})}
 else{to.classList.add('on');to.style.zIndex=0;from.style.zIndex=2;await Promise.all([A(from,[{transform:'scale(1)',opacity:1},{transform:'scale(.6)',opacity:0}],{duration:700}),A(to,[{transform:'scale(1.6)',filter:'blur(4px)'},{transform:'scale(1)',filter:'blur(0)'}],{duration:700})]);from.style.zIndex=to.style.zIndex='';swap()}}''')

PTX("pt-ink-bleed", "Ink Bleed Takeover", "Wobbly blots of ink drop onto the page, spread and merge until the screen is soaked, then the stain evaporates from the centre outward to uncover the next page.",
    ["page-transition", "canvas", "ink", "organic", "blob"],
    [("BLOTS (9)", "number of ink drops"), ("INK", "ink colour"), ("WOBBLE (0.18)", "edge irregularity")],
    ".ink{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:5}",
    r'''const cv=$('.ink'),g=cv.getContext('2d');const BLOTS=9,INK='#1b1430',WOBBLE=.18;let dpr=1;
function fit(){dpr=Math.min(devicePixelRatio||1,2);cv.width=innerWidth*dpr;cv.height=innerHeight*dpr}fit();addEventListener('resize',fit);
function blob(x,y,r,seed){g.beginPath();for(let a=0;a<=64;a++){const t=a/64*Math.PI*2,k=1+WOBBLE*(Math.sin(t*3+seed)*.6+Math.sin(t*7+seed*2)*.4);const px=x+Math.cos(t)*r*k,py=y+Math.sin(t)*r*k;a?g.lineTo(px,py):g.moveTo(px,py)}g.fill()}
function run(dur,f){return new Promise(res=>{const t0=performance.now();(function st(n){const p=Math.min(1,(n-t0)/dur);f(p);p<1?requestAnimationFrame(st):res()})(t0);setTimeout(res,dur+200)})}
async function T(from,to,swap){const W=cv.width,H=cv.height,D=Math.hypot(W,H);const B=Array.from({length:BLOTS},(_,i)=>({x:Math.random()*W,y:Math.random()*H,d:i/BLOTS*.45,s:Math.random()*9}));
 await run(900,p=>{g.clearRect(0,0,W,H);g.fillStyle=INK;for(const b of B){const k=clamp((p-b.d)/(1-b.d),0,1);if(k>0)blob(b.x,b.y,D*.55*(1-Math.pow(1-k,3)),b.s+p*2)}});
 swap();
 await run(800,p=>{g.clearRect(0,0,W,H);g.fillStyle=INK;g.fillRect(0,0,W,H);g.globalCompositeOperation='destination-out';blob(W/2,H/2,D*.62*(1-Math.pow(1-p,3)),p*3);g.globalCompositeOperation='source-over'});g.clearRect(0,0,W,H)}''',
    overlay='<canvas class="ink" aria-hidden="true"></canvas>')

PTX("pt-pixel-dissolve", "Pixel Dissolve Swap", "A grid of square tiles pops in at random across the page in a soft wave, holds for a beat and then dissolves tile by tile in a new random order to reveal the other page.",
    ["page-transition", "pixels", "grid", "dissolve", "random"],
    [("COLS (16)", "tiles across; rows follow the aspect ratio"), ("TILE colour", "tile background"), ("SPREAD (520ms)", "time over which tiles start")],
    ".px{position:absolute;inset:0;display:grid;pointer-events:none;z-index:5}.px i{background:#ff7a59;transform:scale(0)}",
    r'''const px=$('.px');const COLS=16,SPREAD=520;let tiles=[];
function build(){const rows=Math.ceil(COLS*innerHeight/innerWidth);px.style.gridTemplateColumns=`repeat(${COLS},1fr)`;px.style.gridTemplateRows=`repeat(${rows},1fr)`;px.innerHTML='<i></i>'.repeat(COLS*rows);tiles=$$('i',px)}build();addEventListener('resize',build);
async function T(from,to,swap){const n=tiles.length;await Promise.all(tiles.map((t,k)=>A(t,[{transform:'scale(0)',borderRadius:'50%'},{transform:'scale(1.02)',borderRadius:'0'}],{duration:260,delay:Math.random()*SPREAD+(k%COLS)/COLS*120,easing:'cubic-bezier(.3,1.4,.5,1)'})));
 swap();await wait(120);await Promise.all(tiles.map(t=>A(t,[{transform:'scale(1.02)'},{transform:'scale(0)'}],{duration:240,delay:Math.random()*SPREAD,easing:'ease-in'})));clean(...tiles)}''',
    overlay='<div class="px" aria-hidden="true"></div>')

PTX("pt-shared-element", "Shared Element Morph", "The first story's thumbnail lifts out of the grid and morphs, size, position and corner radius, into the story page's hero, while the surrounding content fades and settles around it.",
    ["page-transition", "flip", "shared-element", "morph", "hero"],
    [("source / target", ".art in the grid and .hero on the story page"), ("duration (720ms)", "morph time"), ("easing", "cubic-bezier(.6,0,.2,1)")],
    ".fly{position:fixed;z-index:8;border-radius:14px;pointer-events:none;background:radial-gradient(circle at 70% 30%,#fff9 0 8%,transparent 9%),linear-gradient(160deg,#ffd6a5,#ff7a59)}",
    r'''async function T(from,to,swap){const thumb=$('.art',P[0]),hero=$('.hero',P[1]);const fwd=from.dataset.i==='0';
 to.classList.add('on');const a=(fwd?thumb:hero).getBoundingClientRect(),b=(fwd?hero:thumb).getBoundingClientRect();to.classList.remove('on');
 const f=document.createElement('i');f.className='fly';Object.assign(f.style,{left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px'});document.body.appendChild(f);(fwd?thumb:hero).style.visibility='hidden';
 const fade=A(from,[{opacity:1},{opacity:0}],{duration:360,easing:'ease-in'});
 await A(f,[{transform:'none',borderRadius:fwd?'14px':'18px'},{transform:`translate(${b.left-a.left}px,${b.top-a.top}px) scale(${b.width/a.width},${b.height/a.height})`,borderRadius:fwd?'18px':'14px'}],{duration:720,easing:'cubic-bezier(.6,0,.2,1)'});
 await fade;swap();(fwd?hero:thumb).style.visibility='';thumb.style.visibility='';hero.style.visibility='';
 await A(to,[{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:380,easing:'ease-out'});f.remove()}''')

PTX("pt-cube-turn", "Cube Turn Pages", "The two pages sit on adjacent faces of a cube; going forward turns the cube left, going back turns it right, with a gentle dip in scale at the midpoint for depth.",
    ["page-transition", "3d", "cube", "perspective", "rotate"],
    [("perspective (1400px)", "3D strength"), ("duration (850ms)", "turn time"), ("dip scale (0.88)", "how far the cube pulls back")],
    ".stage{perspective:1400px}",
    r'''async function T(from,to,swap){const fwd=from.dataset.i==='0',d=fwd?1:-1;to.classList.add('on');const o={duration:850,easing:'cubic-bezier(.6,0,.3,1)'};
 from.style.transformOrigin=fwd?'100% 50%':'0% 50%';to.style.transformOrigin=fwd?'0% 50%':'100% 50%';from.style.backfaceVisibility=to.style.backfaceVisibility='hidden';
 await Promise.all([A(from,[{transform:'translateX(0) rotateY(0) scale(1)'},{transform:`translateX(${-d*50}%) rotateY(${-d*45}deg) scale(.88)`,offset:.5},{transform:`translateX(${-d*100}%) rotateY(${-d*90}deg) scale(1)`}],o),
  A(to,[{transform:`translateX(${d*100}%) rotateY(${d*90}deg) scale(1)`},{transform:`translateX(${d*50}%) rotateY(${d*45}deg) scale(.88)`,offset:.5},{transform:'translateX(0) rotateY(0) scale(1)'}],o)]);swap()}''',
    bg0="#050507")

PTX("pt-diagonal-shear", "Diagonal Shear Split", "The current page is sliced along a diagonal and the two halves shear apart in opposite directions, uncovering the next page waiting underneath.",
    ["page-transition", "split", "clip-path", "diagonal", "reveal"],
    [("cut angle", "polygon points of each half"), ("travel (60%)", "how far halves slide"), ("duration (800ms)", "split time")],
    ".hf{position:absolute;inset:0;z-index:4;pointer-events:none;visibility:hidden}",
    r'''const H=$$('.hf');
async function T(from,to,swap){const c1=from.cloneNode(true),c2=from.cloneNode(true);[c1,c2].forEach((c,k)=>{c.removeAttribute('data-i');c.setAttribute('aria-hidden','true');c.inert=true;H[k].innerHTML='';H[k].appendChild(c);H[k].style.visibility='visible'});
 H[0].style.clipPath='polygon(0 0,100% 0,0 100%)';H[1].style.clipPath='polygon(100% 0,100% 100%,0 100%)';swap();
 await Promise.all([A(H[0],[{transform:'none'},{transform:'translate(-60%,-60%) rotate(-4deg)'}],{duration:800}),A(H[1],[{transform:'none'},{transform:'translate(60%,60%) rotate(-4deg)'}],{duration:800}),A(to,[{transform:'scale(.94)',filter:'brightness(.6)'},{transform:'scale(1)',filter:'brightness(1)'}],{duration:800,easing:'cubic-bezier(.3,0,.2,1)'})]);
 H.forEach(h=>{clean(h);h.style.visibility='hidden';h.innerHTML=''})}''',
    overlay='<div class="hf" aria-hidden="true"></div><div class="hf" aria-hidden="true"></div>')

PTX("pt-focus-pull", "Focus Pull Crossfade", "Like a camera racking focus, the current page drifts back and blurs out while the next one sharpens forward from a soft haze.",
    ["page-transition", "blur", "crossfade", "depth", "cinematic"],
    [("blur (14px)", "maximum defocus"), ("scale (0.94 / 1.06)", "depth push of each page"), ("duration (900ms)", "rack time")],
    "",
    r'''async function T(from,to,swap){to.classList.add('on');to.style.zIndex=2;const o={duration:900,easing:'cubic-bezier(.5,0,.2,1)'};
 await Promise.all([A(from,[{filter:'blur(0)',transform:'scale(1)',opacity:1},{filter:'blur(14px)',transform:'scale(.94)',opacity:0}],o),A(to,[{filter:'blur(14px)',transform:'scale(1.06)',opacity:0},{filter:'blur(0)',transform:'scale(1)',opacity:1}],o)]);to.style.zIndex='';swap()}''')

PTX("pt-liquid-rise", "Liquid Rise Wipe", "A body of liquid with a rolling, wavy surface floods up from the bottom of the screen, then drains away upward to leave the next page behind.",
    ["page-transition", "svg", "wave", "liquid", "wipe"],
    [("AMP (26px)", "wave height"), ("FREQ (2.2)", "waves across the screen"), ("--liquid", "fill colour")],
    ".lq{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:5}",
    r'''const lq=$('.lq path');const AMP=26,FREQ=2.2;
function edge(y,ph,dir){let s='';const W=innerWidth;for(let i=0;i<=40;i++){const x=dir>0?i/40*W:W-i/40*W;const yy=y+Math.sin(x/W*Math.PI*2*FREQ+ph)*AMP*(y>-AMP&&y<innerHeight+AMP?1:0);s+=(s?'L':'')+x.toFixed(1)+' '+yy.toFixed(1)+' '}return s}
function run(dur,f){return new Promise(res=>{const t0=performance.now();(function st(n){const p=Math.min(1,(n-t0)/dur);f(p,n/180);p<1?requestAnimationFrame(st):res()})(t0);setTimeout(res,dur+200)})}
const ease=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
async function T(from,to,swap){const Hh=innerHeight+AMP*2;
 await run(900,(p,ph)=>{const top=Hh-ease(p)*(Hh+AMP);lq.setAttribute('d','M'+edge(top,ph,1)+'L'+innerWidth+' '+Hh+' L0 '+Hh+'Z')});swap();
 await run(800,(p,ph)=>{const bot=Hh-ease(p)*(Hh+AMP*2);lq.setAttribute('d','M'+edge(-AMP*2,ph,1)+'L'+edge(bot,ph+1,-1)+'Z')});lq.setAttribute('d','')}''',
    overlay='<svg class="lq" aria-hidden="true"><path fill="#4f5bd5"/></svg>')

PTX("pt-stagger-cascade", "Staggered Content Cascade", "Instead of moving the whole page, every block, header, title, cards and button, leaves on its own beat and the next page's blocks arrive in a matching cascade.",
    ["page-transition", "stagger", "choreography", "content", "waapi"],
    [("STEP (55ms)", "delay between blocks"), ("blocks", "selector of choreographed elements"), ("rise (28px)", "travel of each block")],
    "",
    r'''const SEL='.nv,.hx,.sc,.hero,.bdy small,.bdy .ht,.bdy p,.go';const STEP=55;
async function T(from,to,swap){const O=$$(SEL,from);await Promise.all(O.map((e,k)=>A(e,[{opacity:1,transform:'none'},{opacity:0,transform:'translateY(-28px)'}],{duration:340,delay:k*STEP,easing:'cubic-bezier(.6,0,.8,.4)'})));
 const N=$$(SEL,to);N.forEach(e=>e.style.opacity=0);swap();await Promise.all(N.map((e,k)=>A(e,[{opacity:0,transform:'translateY(28px)'},{opacity:1,transform:'none'}],{duration:520,delay:k*STEP,easing:'cubic-bezier(.2,.8,.2,1)'})));N.forEach(e=>e.style.opacity='');clean(...O,...N)}''')

PTX("pt-card-stack-push", "Card Stack Push", "Opening the story shrinks the index into a rounded card that sinks back into a dimmed stack while the story slides up over it like a sheet; going back reverses the motion.",
    ["page-transition", "sheet", "stack", "modal", "depth"],
    [("sink scale (0.9)", "how far the page recedes"), ("radius (22px)", "corner radius while stacked"), ("duration (700ms)", "push time")],
    ".stage{background:#050507}",
    r'''async function T(from,to,swap){const fwd=from.dataset.i==='0';to.classList.add('on');const o={duration:700,easing:'cubic-bezier(.3,0,.1,1)'};
 if(fwd){to.style.zIndex=2;await Promise.all([A(from,[{transform:'none',borderRadius:'0',filter:'brightness(1)'},{transform:'translateY(18px) scale(.9)',borderRadius:'22px',filter:'brightness(.5)'}],o),A(to,[{transform:'translateY(100%)',borderRadius:'22px 22px 0 0'},{transform:'translateY(36px)',borderRadius:'22px 22px 0 0',offset:.85},{transform:'none',borderRadius:'0'}],o)])}
 else{from.style.zIndex=2;await Promise.all([A(from,[{transform:'none'},{transform:'translateY(100%)',borderRadius:'22px 22px 0 0'}],o),A(to,[{transform:'translateY(18px) scale(.9)',borderRadius:'22px',filter:'brightness(.5)'},{transform:'none',borderRadius:'0',filter:'brightness(1)'}],o)])}
 from.style.zIndex=to.style.zIndex='';swap()}''')

PTX("pt-title-takeover", "Title Takeover", "A dark curtain rises with the destination's title set huge across it, then the curtain lifts away as the title shrinks and flies into place as the new page's heading.",
    ["page-transition", "typography", "curtain", "headline", "flip"],
    [("titles", "word shown for each destination"), ("curtain colour", "overlay background"), ("duration (600ms / 700ms)", "rise and handoff time")],
    ".tt{position:absolute;inset:0;z-index:6;background:#1f1a14;color:#f6f1e8;display:grid;place-items:center;pointer-events:none;clip-path:inset(100% 0 0 0)}.tt b{font:600 clamp(48px,13vw,150px)/1 " + SERIF + ";letter-spacing:-.04em;transform-origin:0 0;white-space:nowrap}",
    r'''const tt=$('.tt'),tb=$('.tt b');
async function T(from,to,swap){tb.textContent=to.dataset.i==='1'?'Salt flats':'Journal';
 await A(tt,[{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:600});
 await A(tb,[{transform:'translateY(40%)',opacity:0},{transform:'none',opacity:1}],{duration:480,easing:'cubic-bezier(.2,.8,.2,1)'});
 swap();const h=$('.ht',to).getBoundingClientRect(),r=tb.getBoundingClientRect();const s=h.height/Math.max(1,r.height)*.9;
 await Promise.all([A(tb,[{transform:'none',opacity:1},{transform:`translate(${h.left-r.left}px,${h.top-r.top}px) scale(${s})`,opacity:0}],{duration:700}),A(tt,[{clipPath:'inset(0 0 0 0)'},{clipPath:'inset(0 0 100% 0)'}],{duration:700,delay:120})]);clean(tt,tb)}''',
    overlay='<div class="tt" aria-hidden="true"><b></b></div>')

# ============================================================================ FORMS & INPUTS
# Shared typing helper for auto-demos: types into a field, firing real input events.
TYPE = r'''function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
'''
FBG = "radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%)"
FCARD = ".fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}"


def F(slug, name, summary, tags, params, style, html, js, bg=FBG, fg="#eef0f6"):
    D(slug, name, FORM, summary, tags, params, FCARD + style, html, TYPE + js, bg=bg, fg=fg)


F("form-floating-signup", "Floating Label Sign-up Form",
  "A sign-up form whose labels float into the border on focus, an accent underline grows from the caret side, and each field validates live with an animated tick or a gentle shake and message.",
  ["form", "floating-label", "validation", "inputs", "accessible"],
  [("--ac", "accent colour"), ("rules", "per-field validation in CHECK"), ("shake (6px)", "error nudge distance")],
  ".fd{position:relative;margin-bottom:16px}.fd input{width:100%;height:54px;padding:20px 40px 6px 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;transition:border-color .3s,box-shadow .3s}"
  ".fd label{position:absolute;left:14px;top:17px;font-size:15px;color:#7d86a0;pointer-events:none;transform-origin:0 0;transition:transform .25s cubic-bezier(.3,1,.4,1),color .25s}"
  ".fd input:focus+label,.fd input:not(:placeholder-shown)+label{transform:translateY(-10px) scale(.74);color:var(--ac,#8ab4ff)}"
  ".fd input:focus{border-color:var(--ac,#8ab4ff);box-shadow:0 0 0 4px #8ab4ff22}"
  ".fd .ok{position:absolute;right:14px;top:17px;width:20px;height:20px;color:#5ee0a0}.fd .ok path{stroke-dasharray:20;stroke-dashoffset:20;transition:stroke-dashoffset .4s}.fd.good .ok path{stroke-dashoffset:0}"
  ".fd.bad input{border-color:#ff6b81}.fd .er{display:block;height:0;overflow:hidden;font-size:12px;color:#ff8a9b;transition:height .3s,margin .3s}.fd.bad .er{height:16px;margin-top:6px}"
  ".fd.shake{animation:sk .4s}@keyframes sk{25%{transform:translateX(-6px)}50%{transform:translateX(5px)}75%{transform:translateX(-3px)}}"
  ".sb{width:100%;height:50px;border:0;border-radius:14px;background:linear-gradient(90deg,#6b8cff,#a98bff);color:#fff;font-weight:600}",
  '<form class="fm" id="fm" novalidate><h2>Create your account</h2><p>It takes under a minute.</p>'
  + ''.join(f'<div class="fd" data-k="{k}"><input id="{k}" name="{k}" type="{t}" placeholder=" " autocomplete="{a}" aria-describedby="{k}e"><label for="{k}">{l}</label><svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span class="er" id="{k}e" aria-live="polite"></span></div>'
            for k, t, l, a in [("nm", "text", "Full name", "name"), ("em", "email", "Email address", "email"), ("co", "text", "Company (optional)", "organization")])
  + '<button class="sb" type="submit">Continue</button></form>',
  r'''const CHECK={nm:v=>v.trim().length>1||'Please enter your name',em:v=>/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v)||'That email looks incomplete',co:()=>true};
function val(fd,show){const k=fd.dataset.k,i=$('input',fd),r=CHECK[k](i.value),ok=r===true&&i.value!=='';fd.classList.toggle('good',ok);const bad=show&&r!==true;fd.classList.toggle('bad',bad);i.setAttribute('aria-invalid',bad);$('.er',fd).textContent=bad?r:'';if(bad&&!RM){fd.classList.remove('shake');void fd.offsetWidth;fd.classList.add('shake')}return r===true}
$$('.fd').forEach(fd=>{const i=$('input',fd);i.addEventListener('input',()=>val(fd,fd.classList.contains('bad')));i.addEventListener('blur',()=>{if(i.value)val(fd,true)})});
$('#fm').addEventListener('submit',e=>{e.preventDefault();$$('.fd').map(fd=>val(fd,true))});
const nm=$('#nm'),em=$('#em');function run(){typeInto(nm,'Robin Vale',70,()=>later(()=>typeInto(em,'robin@vale',70,()=>{val(em.parentNode,true);later(()=>typeInto(em,'robin@vale.studio',55,()=>later(()=>{nm.value=em.value='';$$('.fd').forEach(f=>{f.className='fd';$('.er',f).textContent=''})},1800)),900)}),300))}
run();demo(run,7400);''')

F("form-password-strength", "Password Strength Meter",
  "A password field with a four-segment meter that fills and changes colour as rules are met, a checklist whose items tick themselves off, and a show or hide toggle with an eye that blinks shut.",
  ["form", "password", "strength", "checklist", "accessible"],
  [("RULES", "regex and label for each requirement"), ("COLORS", "segment colour per strength level"), ("demo phrases", "sample text typed in the preview")],
  ".pw{position:relative}.pw input{width:100%;height:52px;padding:0 48px 0 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;font-size:15px;letter-spacing:.04em}.pw input:focus{border-color:#8ab4ff}"
  ".ey{position:absolute;right:8px;top:8px;width:36px;height:36px;border:0;border-radius:10px;background:none;color:#a3abc2;display:grid;place-items:center}.ey .lid{transition:transform .25s;transform-origin:12px 12px}.ey[aria-pressed=false] .lid{transform:scaleY(.12)}"
  ".mt{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:14px 0 6px}.mt i{height:6px;border-radius:3px;background:#232838;overflow:hidden}.mt i::after{content:'';display:block;height:100%;width:100%;background:var(--c,#232838);transform:scaleX(0);transform-origin:0 50%;transition:transform .45s cubic-bezier(.3,1,.4,1),background .3s}.mt i.on::after{transform:none}"
  ".lv{font-size:12px;color:#8d95ad;height:16px}.rl{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px;font-size:13px;color:#8d95ad}.rl li{display:flex;gap:10px;align-items:center;transition:color .3s}.rl li i{width:18px;height:18px;border-radius:50%;border:1.5px solid #3a4157;display:grid;place-items:center;transition:background .3s,border-color .3s}.rl li i::after{content:'';width:5px;height:9px;border:solid #0d0f16;border-width:0 2px 2px 0;transform:rotate(45deg) scale(0);transition:transform .3s cubic-bezier(.3,1.8,.4,1);margin-top:-2px}.rl li.ok{color:#dfe5f5}.rl li.ok i{background:#5ee0a0;border-color:#5ee0a0}.rl li.ok i::after{transform:rotate(45deg) scale(1)}",
  '<div class="fm"><h2>Choose a password</h2><p>Use a phrase you will remember.</p><label class="sr" for="pw">Password</label><div class="pw"><input id="pw" type="password" autocomplete="new-password" aria-describedby="lv rl">'
  '<button class="ey" id="ey" type="button" aria-label="Show password" aria-pressed="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><g class="lid"><path d="M2 12s3.6-6 10-6 10 6 10 6-3.6 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></g></svg></button></div>'
  '<div class="mt" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="lv" id="lv" aria-live="polite"></div><ul class="rl" id="rl"></ul></div>',
  r'''const RULES=[[/.{12,}/,'At least 12 characters'],[/[A-Z]/,'An uppercase letter'],[/\d/,'A number'],[/[^A-Za-z0-9]/,'A symbol']],COLORS=['#ff6b81','#ffb35c','#ffd84d','#5ee0a0'],NAMES=['Weak','Fair','Good','Strong'];
const pw=$('#pw'),ey=$('#ey'),rl=$('#rl'),lv=$('#lv'),seg=$$('.mt i');rl.innerHTML=RULES.map(r=>`<li><i></i>${r[1]}</li>`).join('');const li=$$('li',rl);
function upd(){const v=pw.value;let n=0;RULES.forEach((r,k)=>{const ok=r[0].test(v);n+=ok;li[k].classList.toggle('ok',ok)});const lvl=v?Math.max(1,n):0;seg.forEach((s,k)=>{s.classList.toggle('on',k<lvl);s.style.setProperty('--c',COLORS[lvl-1]||'#232838')});lv.textContent=v?'Strength: '+NAMES[lvl-1]:''}
pw.addEventListener('input',upd);ey.addEventListener('click',()=>{const on=ey.getAttribute('aria-pressed')!=='true';ey.setAttribute('aria-pressed',on);pw.type=on?'text':'password';ey.setAttribute('aria-label',on?'Hide password':'Show password')});
const PH=['lantern','lantern harbour','Lantern harbour 7','Lantern harbour 7!'];let k=0;
function run(){ey.setAttribute('aria-pressed','true');pw.type='text';typeInto(pw,PH[k++%PH.length],60)}run();demo(run,2600);''')

F("form-rolling-code", "Rolling Digit Code Entry",
  "A six-box verification code field where each digit rolls up into its slot, focus glides between boxes, paste fills them all, and a correct code ripples a green wave across the row.",
  ["form", "otp", "verification", "digits", "accessible"],
  [("LEN (6)", "number of digits"), ("CODE", "demo code that counts as correct"), ("wave delay (60ms)", "stagger of the success ripple")],
  ".rw{display:flex;gap:10px;justify-content:center;margin:8px 0 18px}.bx{position:relative;width:48px;height:60px}.bx input{width:100%;height:100%;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;text-align:center;font:600 26px " + MONO + ";caret-color:transparent;outline:0;color:transparent;transition:border-color .25s,box-shadow .25s,transform .3s}"
  ".bx input:focus{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}.bx b{position:absolute;inset:0;display:grid;place-items:center;font:600 26px " + MONO + ";pointer-events:none}.bx b.in{animation:ru .35s cubic-bezier(.3,1.5,.4,1)}@keyframes ru{from{transform:translateY(60%);opacity:0}}"
  ".bx.ok input{border-color:#5ee0a0;background:#0f2a20;animation:wv .5s var(--d) both}@keyframes wv{50%{transform:translateY(-6px)}}.bx.no input{border-color:#ff6b81}.msg{text-align:center;font-size:13px;color:#8d95ad;height:18px}",
  '<div class="fm" style="text-align:center"><h2>Check your inbox</h2><p>Enter the 6-digit code we sent you.</p><div class="rw" id="rw" role="group" aria-label="Verification code"></div><p class="msg" id="msg" aria-live="polite"></p></div>',
  r'''const LEN=6,CODE='482913',rw=$('#rw'),msg=$('#msg');
for(let i=0;i<LEN;i++){rw.insertAdjacentHTML('beforeend',`<div class="bx" style="--d:${i*60}ms"><input inputmode="numeric" maxlength="1" autocomplete="${i?'off':'one-time-code'}" aria-label="Digit ${i+1} of ${LEN}"><b aria-hidden="true"></b></div>`)}
const B=$$('.bx',rw),I=B.map(b=>$('input',b));
function put(i,ch){I[i].value=ch;const g=$('b',B[i]);g.textContent=ch;g.classList.remove('in');if(ch&&!RM){void g.offsetWidth;g.classList.add('in')}}
function check(){const v=I.map(i=>i.value).join('');B.forEach(b=>b.classList.remove('ok','no'));if(v.length<LEN){msg.textContent='';return}const ok=v===CODE;B.forEach(b=>b.classList.add(ok?'ok':'no'));msg.textContent=ok?'Verified, welcome back':'That code did not match'}
I.forEach((inp,i)=>{inp.addEventListener('input',()=>{const d=inp.value.replace(/\D/g,'').slice(-1);put(i,d);if(d&&i<LEN-1)I[i+1].focus();check()});
 inp.addEventListener('keydown',e=>{if(e.key==='Backspace'&&!inp.value&&i){put(i-1,'');I[i-1].focus();check()}if(e.key==='ArrowLeft'&&i)I[i-1].focus();if(e.key==='ArrowRight'&&i<LEN-1)I[i+1].focus()});
 inp.addEventListener('paste',e=>{const t=(e.clipboardData||{getData:()=>''}).getData('text').replace(/\D/g,'').slice(0,LEN);if(!t)return;e.preventDefault();[...t].forEach((c,k)=>put(k,c));I[Math.min(t.length,LEN-1)].focus();check()})});
function run(){I.forEach((_,k)=>put(k,''));check();let k=0;const wrong=Math.random()<.35;const code=wrong?'482193':CODE;const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}put(k,code[k]);k++;if(k>=LEN){clearInterval(id);check()}},220);_stop.push(()=>clearInterval(id))}
run();demo(run,3600);''')

F("form-morphing-switches", "Morphing Switch Set",
  "Three settings switches with distinct personalities: a liquid knob that stretches as it travels, a sun that eclipses into a moon, and a cross that redraws itself into a tick.",
  ["form", "toggle", "switch", "svg", "accessible"],
  [("--on colours", "track colour per switch"), ("stretch (1.35)", "knob squash during travel"), ("role=switch", "native button with aria-checked")],
  ".ls{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ls li{display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border-radius:16px;background:#0d0f16;box-shadow:inset 0 0 0 1px #ffffff0d}.ls b{display:block;font-size:14px}.ls span{font-size:12px;color:#8d95ad}"
  ".sw{position:relative;width:62px;height:34px;border:0;border-radius:99px;background:#2a2f40;padding:0;transition:background .4s}.sw[aria-checked=true]{background:var(--on)}"
  ".sw .k{position:absolute;top:4px;left:4px;width:26px;height:26px;border-radius:13px;background:#fff;box-shadow:0 2px 6px #0006;transition:left .45s cubic-bezier(.5,1.6,.4,1),width .25s}.sw[aria-checked=true] .k{left:32px}.sw.mv .k{width:34px}.sw.mv[aria-checked=true] .k{left:24px}"
  ".sun .k{background:#ffd84d;box-shadow:0 0 12px #ffd84d88}.sun .k::after{content:'';position:absolute;width:22px;height:22px;border-radius:50%;background:#2a2f40;top:-4px;left:22px;transition:left .5s cubic-bezier(.3,1,.4,1),background .4s}.sun[aria-checked=true]{background:#2b3160}.sun[aria-checked=true] .k{background:#e8ecff;box-shadow:0 0 12px #c9d2ff99}.sun[aria-checked=true] .k::after{left:9px;background:#2b3160}.sun .k{overflow:hidden}"
  ".xk .k{display:grid;place-items:center}.xk svg{width:14px;height:14px}.xk path{fill:none;stroke-width:3;stroke-linecap:round;transition:d .4s,stroke .4s;stroke:#ff6b81}.xk[aria-checked=true] path{stroke:#18a06a}",
  '<div class="fm"><h2>Preferences</h2><p>Changes save automatically.</p><ul class="ls">'
  '<li><div><b id="l1">Sync over cellular</b><span>Uses mobile data when away from Wi-Fi</span></div><button class="sw liq" role="switch" aria-checked="false" aria-labelledby="l1" style="--on:#6b8cff"><i class="k"></i></button></li>'
  '<li><div><b id="l2">Dark appearance</b><span>Follows sunset in your time zone</span></div><button class="sw sun" role="switch" aria-checked="false" aria-labelledby="l2"><i class="k"></i></button></li>'
  '<li><div><b id="l3">Weekly digest</b><span>A short summary every Monday</span></div><button class="sw xk" role="switch" aria-checked="false" aria-labelledby="l3" style="--on:#5ee0a0"><i class="k"><svg viewBox="0 0 14 14" aria-hidden="true"><path class="a" d="M3 3L11 11"/><path class="b" d="M11 3L3 11"/></svg></i></button></li></ul></div>',
  r'''const S=$$('.sw');function flip(s){const on=s.getAttribute('aria-checked')!=='true';s.setAttribute('aria-checked',on);if(s.classList.contains('liq')&&!RM){s.classList.add('mv');setTimeout(()=>s.classList.remove('mv'),220)}
 if(s.classList.contains('xk')){const a=$('.a',s),b=$('.b',s);a.setAttribute('d',on?'M2.5 7.5L5.5 10.5':'M3 3L11 11');b.setAttribute('d',on?'M5.5 10.5L11.5 3.5':'M11 3L3 11')}}
S.forEach(s=>s.addEventListener('click',()=>flip(s)));if(RM)$$('.sw,.k').forEach(e=>e.style.transition='none');let k=0;demo(()=>flip(S[k++%S.length]),1100);''')

F("form-tilting-range", "Tilting Bubble Range",
  "A range slider whose value bubble rides above the thumb and tilts with how fast you drag, then swings back level like a hanging sign, over a gradient track with tick marks.",
  ["form", "range", "slider", "physics", "accessible"],
  [("min / max / step", "native range attributes"), ("TILT (2.2)", "bubble tilt per pixel of speed"), ("spring (0.12 / 0.82)", "stiffness and damping of the swing")],
  ".rg{position:relative;padding:56px 4px 10px}.rg input{-webkit-appearance:none;appearance:none;width:100%;height:8px;border-radius:4px;background:linear-gradient(90deg,#6b8cff var(--p),#2a2f40 var(--p));outline:0;margin:0}"
  ".rg input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #6b8cff33,0 4px 10px #0007;cursor:grab}.rg input::-moz-range-thumb{width:26px;height:26px;border:0;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #6b8cff33}"
  ".rg input:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 6px #8ab4ff88}"
  ".bu{position:absolute;top:0;left:0;width:56px;height:40px;margin-left:-28px;transform-origin:50% 140%;border-radius:12px;background:#6b8cff;color:#fff;display:grid;place-items:center;font:700 15px " + SANS + ";pointer-events:none;box-shadow:0 10px 20px -10px #6b8cffaa}.bu::after{content:'';position:absolute;bottom:-6px;left:50%;margin-left:-7px;border:7px solid transparent;border-bottom:0;border-top-color:#6b8cff}"
  ".tk{display:flex;justify-content:space-between;margin-top:10px;font-size:11px;color:#6a7390}",
  '<div class="fm"><h2>Monthly budget</h2><p>Drag to set a spending limit.</p><div class="rg"><span class="bu" id="bu" aria-hidden="true">$0</span><label class="sr" for="rg">Monthly budget in dollars</label><input id="rg" type="range" min="0" max="2000" step="50" value="600"></div><div class="tk"><span>$0</span><span>$500</span><span>$1k</span><span>$1.5k</span><span>$2k</span></div></div>',
  r'''const rg=$('#rg'),bu=$('#bu');const TILT=2.2;let lastX=null,ang=0,vel=0,x=0;
function pos(){const p=(rg.value-rg.min)/(rg.max-rg.min);rg.style.setProperty('--p',p*100+'%');const w=rg.getBoundingClientRect().width;x=13+p*(w-26)+4;bu.textContent='$'+(+rg.value).toLocaleString('en-US');rg.setAttribute('aria-valuetext','$'+rg.value)}
rg.addEventListener('input',pos);addEventListener('resize',pos);pos();
function loop(){if(lastX!==null){const dx=x-lastX;vel+=-dx*TILT*.12}lastX=x;vel+=-ang*.12;vel*=.82;ang+=vel;ang=clamp(ang,-35,35);bu.style.transform=`translateX(${x}px) rotate(${RM?0:ang.toFixed(2)}deg)`;requestAnimationFrame(loop)}loop();
let tgt=1600,t0=0;function run(){tgt=tgt===1600?250:1600;const a=+rg.value,s=performance.now();(function st(n){if(!LIVE)return;const k=Math.min(1,(n-s)/900),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;rg.value=Math.round(lerp(a,tgt,e)/50)*50;pos();if(k<1)requestAnimationFrame(st)})(s)}
later(run,400);demo(run,2400);''')

F("form-upload-queue", "Upload Queue Dropzone",
  "A dashed drop zone that breathes when files hover over it, then lists each file with a type badge, a filling progress ring and a size readout that resolves into a tick when done.",
  ["form", "upload", "drag-and-drop", "progress", "file-input"],
  [("accept", "file input accept attribute"), ("SPEED", "simulated upload rate"), ("ring r=11", "progress ring radius")],
  ".dz{position:relative;display:grid;place-items:center;gap:6px;padding:28px 16px;border-radius:18px;border:1.5px dashed #3a4157;background:#0d0f16;text-align:center;cursor:pointer;transition:border-color .3s,background .3s,transform .4s cubic-bezier(.3,1.4,.4,1)}"
  ".dz.ov{border-color:#8ab4ff;background:#131a2e;transform:scale(1.02)}.dz.ov .cl{animation:br 1s ease-in-out infinite}@keyframes br{50%{transform:translateY(-6px)}}.dz b{font-size:14px}.dz span{font-size:12px;color:#8d95ad}.dz:focus-within{border-color:#8ab4ff}"
  ".cl{width:46px;height:46px;border-radius:14px;background:#1c2236;display:grid;place-items:center;color:#8ab4ff}"
  ".q{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}.q li{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:14px;background:#0d0f16;animation:qi .45s cubic-bezier(.3,1.3,.4,1)}@keyframes qi{from{opacity:0;transform:translateY(-8px)}}"
  ".q .tg{width:36px;height:36px;border-radius:10px;display:grid;place-items:center;font:700 10px " + MONO + ";background:var(--c);color:#0d0f16}.q .nf{flex:1;min-width:0}.q .nf b{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.q .nf span{font-size:11px;color:#8d95ad}"
  ".q svg{width:28px;height:28px;transform:rotate(-90deg)}.q circle{fill:none;stroke-width:3}.q .bg{stroke:#232838}.q .fg{stroke:#8ab4ff;stroke-linecap:round;stroke-dasharray:69.1;transition:stroke-dashoffset .2s}.q li.done .fg{stroke:#5ee0a0}",
  '<div class="fm"><h2>Upload assets</h2><p>Images, PDFs or zip archives up to 50 MB.</p><label class="dz" id="dz"><input class="sr" id="fi" type="file" multiple><i class="cl">' + ic("folder", "", 24) + '</i><b>Drop files here or browse</b><span>Up to 10 files at once</span></label><ul class="q" id="q" aria-live="polite"></ul></div>',
  r'''const dz=$('#dz'),fi=$('#fi'),q=$('#q');const TYPES={png:'#8ab4ff',jpg:'#ffb35c',pdf:'#ff8fb1',zip:'#b38cff',svg:'#62e3b5'},SPEED=1.6;
function human(b){return b>1e6?(b/1e6).toFixed(1)+' MB':Math.max(1,Math.round(b/1e3))+' KB'}
function add(name,size){const ext=(name.split('.').pop()||'').toLowerCase(),li=document.createElement('li');li.innerHTML=`<i class="tg" style="--c:${TYPES[ext]||'#a7adbd'}">${ext.slice(0,3).toUpperCase()}</i><div class="nf"><b>${name.replace(/</g,'&lt;')}</b><span>0 of ${human(size)}</span></div><svg viewBox="0 0 28 28" aria-hidden="true"><circle class="bg" cx="14" cy="14" r="11"/><circle class="fg" cx="14" cy="14" r="11" style="stroke-dashoffset:69.1"/></svg>`;q.prepend(li);while(q.children.length>4)q.lastChild.remove();
 let p=0;const fg=$('.fg',li),sp=$('span',li);const id=setInterval(()=>{p=Math.min(1,p+(.02+Math.random()*.05)*SPEED);fg.style.strokeDashoffset=69.1*(1-p);sp.textContent=p<1?human(size*p)+' of '+human(size):human(size)+' uploaded';if(p>=1){clearInterval(id);li.classList.add('done')}},90)}
['dragenter','dragover'].forEach(t=>dz.addEventListener(t,e=>{e.preventDefault();dz.classList.add('ov')}));['dragleave','drop'].forEach(t=>dz.addEventListener(t,e=>{e.preventDefault();dz.classList.remove('ov')}));
dz.addEventListener('drop',e=>{[...(e.dataTransfer&&e.dataTransfer.files||[])].forEach(f=>add(f.name,f.size))});fi.addEventListener('change',()=>{[...fi.files].forEach(f=>add(f.name,f.size));fi.value=''});
const DEMO=[['hero-banner.png',2.4e6],['brand-guide.pdf',8.1e6],['icons.zip',14.2e6],['texture.jpg',1.3e6],['logo-mark.svg',4.8e4]];let k=0;
function run(){dz.classList.add('ov');later(()=>{dz.classList.remove('ov');const [n,s]=DEMO[k++%DEMO.length];add(n,s)},700)}run();demo(run,2200);''')

F("form-submit-success-morph", "Submit Success Morph",
  "A submit button that squeezes into a circle, spins a progress arc while the request runs, then bursts into a drawn checkmark with a soft ring pulse before relaxing back into a button.",
  ["form", "button", "loading", "success", "morph"],
  [("WAIT (1400ms)", "simulated request time"), ("--ok colour", "success colour"), ("ring pulse", "scale of the success halo")],
  ".em{width:100%;height:50px;padding:0 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;margin-bottom:14px}.em:focus{border-color:#8ab4ff}"
  ".wrap{display:grid;place-items:center;height:56px}.sb{position:relative;width:100%;height:52px;border:0;border-radius:26px;background:#6b8cff;color:#fff;font-weight:600;transition:width .5s cubic-bezier(.5,0,.2,1),background .4s,border-radius .5s}"
  ".sb span{transition:opacity .2s}.sb.ld,.sb.ok{width:52px}.sb.ld span,.sb.ok span{opacity:0}.sb.ok{background:#3ccf8e}"
  ".sb svg{position:absolute;inset:0;margin:auto;width:52px;height:52px;pointer-events:none}.sb .arc{fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-dasharray:30 200;opacity:0;transform-origin:26px 26px}.sb.ld .arc{opacity:1;animation:sp .9s linear infinite}@keyframes sp{to{transform:rotate(1turn)}}"
  ".sb .ck{fill:none;stroke:#fff;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:26;stroke-dashoffset:26;transition:stroke-dashoffset .45s .15s}.sb.ok .ck{stroke-dashoffset:0}"
  ".sb::after{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:0 0 0 0 #3ccf8e88}.sb.ok::after{animation:pu .9s ease-out}@keyframes pu{to{box-shadow:0 0 0 18px #3ccf8e00}}.st{text-align:center;font-size:13px;color:#8d95ad;height:18px;margin-top:10px}",
  '<form class="fm" id="fm"><h2>Join the waitlist</h2><p>We will email you when a spot opens.</p><label class="sr" for="em">Email</label><input class="em" id="em" type="email" placeholder="you@example.com" autocomplete="email" required>'
  '<div class="wrap"><button class="sb" id="sb" type="submit"><span>Request invite</span><svg viewBox="0 0 52 52" aria-hidden="true"><circle class="arc" cx="26" cy="26" r="15"/><path class="ck" d="M17 27l6 6 12-13"/></svg></button></div><p class="st" id="st" aria-live="polite"></p></form>',
  r'''const fm=$('#fm'),sb=$('#sb'),st=$('#st'),em=$('#em');const WAIT=1400;let busy=false;
function go(){if(busy)return;busy=true;sb.classList.add('ld');sb.setAttribute('aria-busy','true');st.textContent='Sending';setTimeout(()=>{sb.classList.remove('ld');sb.classList.add('ok');sb.removeAttribute('aria-busy');st.textContent='You are on the list';setTimeout(()=>{sb.classList.remove('ok');st.textContent='';busy=false},2000)},RM?200:WAIT)}
fm.addEventListener('submit',e=>{e.preventDefault();if(!em.value){em.focus();return}go()});
function run(){typeInto(em,'sam@example.com',45,()=>later(go,250))}run();demo(run,5200);''')

SUG = ["Design", "Development", "Data science", "DevOps", "Documentation", "Marketing", "Motion", "Machine learning", "Product", "Photography", "Research", "Writing"]
F("form-chip-combobox", "Chip Combobox",
  "A skills field that suggests matches as you type with the matched letters highlighted; Enter or a click turns a suggestion into a chip that pops in, and Backspace nibbles the last chip away.",
  ["form", "combobox", "chips", "autocomplete", "accessible"],
  [("SUG", "suggestion list"), ("MAX (6)", "maximum chips"), ("listbox", "ARIA combobox pattern with arrow keys")],
  ".cb{position:relative}.bx{display:flex;flex-wrap:wrap;gap:6px;align-items:center;min-height:52px;padding:8px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;cursor:text}.bx:focus-within{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}"
  ".ch{display:inline-flex;align-items:center;gap:6px;padding:6px 6px 6px 12px;border-radius:99px;background:#1f2a4a;color:#cfe0ff;font-size:13px;animation:pp .35s cubic-bezier(.3,1.8,.4,1)}@keyframes pp{from{transform:scale(.4);opacity:0}}.ch.out{animation:po .2s forwards}@keyframes po{to{transform:scale(.3);opacity:0}}"
  ".ch button{width:20px;height:20px;border:0;border-radius:50%;background:#ffffff18;font-size:12px;line-height:1;padding:0}"
  ".bx input{flex:1;min-width:100px;border:0;background:none;outline:0;height:32px}"
  ".ls{position:absolute;left:0;right:0;top:calc(100% + 6px);margin:0;padding:6px;list-style:none;border-radius:14px;background:#161a26;box-shadow:0 20px 40px -16px #000,inset 0 0 0 1px #ffffff10;max-height:180px;overflow:auto;z-index:2;transform-origin:50% 0;animation:op .2s}@keyframes op{from{opacity:0;transform:scaleY(.9)}}.ls[hidden]{display:none}"
  ".ls li{padding:9px 12px;border-radius:9px;font-size:14px;cursor:pointer;color:#b9c1d6}.ls li mark{background:none;color:#fff;font-weight:700}.ls li[aria-selected=true]{background:#24304f;color:#fff}",
  '<div class="fm"><h2>Your skills</h2><p>Add up to six.</p><div class="cb"><div class="bx" id="bx"><input id="in" role="combobox" aria-expanded="false" aria-controls="ls" aria-autocomplete="list" aria-label="Add a skill" placeholder="Type a skill"></div><ul class="ls" id="ls" role="listbox" hidden></ul></div></div>',
  r'''const SUG=''' + json.dumps(SUG) + r''',bx=$('#bx'),inp=$('#in'),ls=$('#ls');const MAX=6;let chips=[],act=0,opts=[];
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){const v=inp.value.trim().toLowerCase();opts=v?SUG.filter(s=>s.toLowerCase().includes(v)&&!chips.includes(s)).slice(0,6):[];act=0;ls.hidden=!opts.length;inp.setAttribute('aria-expanded',!!opts.length);
 ls.innerHTML=opts.map((s,i)=>{const k=s.toLowerCase().indexOf(v);return `<li role="option" id="o${i}" aria-selected="${i===act}">${esc(s.slice(0,k))}<mark>${esc(s.slice(k,k+v.length))}</mark>${esc(s.slice(k+v.length))}</li>`}).join('');
 $$('li',ls).forEach((li,i)=>li.addEventListener('mousedown',e=>{e.preventDefault();addChip(opts[i])}));if(opts.length)inp.setAttribute('aria-activedescendant','o0');else inp.removeAttribute('aria-activedescendant')}
function mark(){$$('li',ls).forEach((li,i)=>li.setAttribute('aria-selected',i===act));inp.setAttribute('aria-activedescendant','o'+act)}
function addChip(s){if(!s||chips.includes(s)||chips.length>=MAX)return;chips.push(s);const c=document.createElement('span');c.className='ch';c.innerHTML=`${esc(s)}<button type="button" aria-label="Remove ${esc(s)}">&times;</button>`;$('button',c).onclick=()=>drop(s);bx.insertBefore(c,inp);inp.value='';render()}
function drop(s){const i=chips.indexOf(s);if(i<0)return;chips.splice(i,1);const c=$$('.ch',bx)[i];c.classList.add('out');setTimeout(()=>c.remove(),RM?0:200)}
inp.addEventListener('input',render);inp.addEventListener('keydown',e=>{if(e.key==='ArrowDown'&&opts.length){e.preventDefault();act=(act+1)%opts.length;mark()}else if(e.key==='ArrowUp'&&opts.length){e.preventDefault();act=(act-1+opts.length)%opts.length;mark()}else if(e.key==='Enter'){e.preventDefault();addChip(opts[act]||SUG.find(s=>s.toLowerCase()===inp.value.trim().toLowerCase()))}else if(e.key==='Backspace'&&!inp.value&&chips.length)drop(chips[chips.length-1]);else if(e.key==='Escape'){ls.hidden=true}});
bx.addEventListener('click',()=>inp.focus());inp.addEventListener('blur',()=>setTimeout(()=>{ls.hidden=true},120));
const SEQ=['des','mot','res','dat'];let k=0;function run(){if(chips.length>=4){[...chips].forEach((s,i)=>later(()=>drop(s),i*150));return}typeInto(inp,SEQ[k++%SEQ.length],120,()=>later(()=>addChip(opts[0]),500))}run();demo(run,2300);''')

F("form-step-wizard", "Multi-Step Form Wizard",
  "A three-step form with a progress rail whose connector fills between numbered steps; panels slide in from the side you are heading, finished steps flip to ticks and Back reverses everything.",
  ["form", "wizard", "steps", "progress", "slide"],
  [("STEPS", "step titles and fields"), ("slide (40px)", "panel travel distance"), ("rail fill .5s", "connector timing")],
  ".rl{position:relative;display:flex;justify-content:space-between;margin:4px 0 22px}.rl::before,.rl .fl{content:'';position:absolute;left:18px;right:18px;top:17px;height:2px;background:#2a2f40}.rl .fl{right:auto;width:0;background:#8ab4ff;transition:width .5s cubic-bezier(.3,1,.4,1)}"
  ".rl li{position:relative;z-index:1;list-style:none;display:grid;justify-items:center;gap:6px;font-size:11px;color:#6a7390;width:72px}.rl li i{width:36px;height:36px;border-radius:50%;background:#12141d;border:2px solid #2a2f40;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:13px;transition:background .3s,border-color .3s,color .3s}.rl li.on i{border-color:#8ab4ff;color:#8ab4ff}.rl li.on{color:#dfe5f5}.rl li.dn i{background:#8ab4ff;border-color:#8ab4ff;color:#0d0f16}"
  ".vw{position:relative;min-height:150px}.pn{display:grid;gap:10px}.pn[hidden]{display:none}.pn label{font-size:12px;color:#8d95ad}.pn input,.pn select{width:100%;height:44px;padding:0 12px;border-radius:12px;border:1px solid #2a2f40;background:#0d0f16;outline:0}.pn input:focus,.pn select:focus{border-color:#8ab4ff}"
  ".ft{display:flex;justify-content:space-between;margin-top:18px}.ft button{height:44px;padding:0 20px;border-radius:12px;border:0;font-weight:600}.ft .bk{background:#1c2030;color:#b9c1d6}.ft .nx{background:#6b8cff;color:#fff}.ft button:disabled{opacity:.35;cursor:default}",
  '<form class="fm" id="fm"><ol class="rl" id="rl" style="padding:0"><span class="fl" id="fl"></span><li class="on"><i>1</i>Account</li><li><i>2</i>Profile</li><li><i>3</i>Plan</li></ol><div class="vw" id="vw">'
  '<div class="pn"><label for="w1">Work email</label><input id="w1" type="email" autocomplete="email"><label for="w2">Team name</label><input id="w2" type="text"></div>'
  '<div class="pn" hidden><label for="w3">Your role</label><select id="w3"><option>Designer</option><option>Engineer</option><option>Founder</option></select><label for="w4">Team size</label><select id="w4"><option>Just me</option><option>2 to 10</option><option>11 to 50</option></select></div>'
  '<div class="pn" hidden><label for="w5">Plan</label><select id="w5"><option>Starter, free</option><option>Studio, $19 a month</option></select><label for="w6">Promo code (optional)</label><input id="w6" type="text"></div>'
  '</div><div class="ft"><button type="button" class="bk" id="bk" disabled>Back</button><button type="button" class="nx" id="nx">Next</button></div><p class="sr" id="lv" aria-live="polite">Step 1 of 3</p></form>',
  r'''const Pn=$$('.pn'),L=$$('#rl li'),fl=$('#fl'),bk=$('#bk'),nx=$('#nx'),lv=$('#lv');let s=0;
function go(n){if(n<0||n>2)return;const d=n>s?1:-1,old=Pn[s];s=n;Pn.forEach((p,i)=>p.hidden=i!==s);if(!RM){Pn[s].animate([{opacity:0,transform:`translateX(${d*40}px)`},{opacity:1,transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.8,.2,1)'})}
 L.forEach((l,i)=>{l.className=i<s?'dn':i===s?'on':'';$('i',l).textContent=i<s?'\u2713':i+1});fl.style.width=`calc(${s/2*100}% - ${s/2*36}px)`;bk.disabled=s===0;nx.textContent=s===2?'Finish':'Next';lv.textContent=`Step ${s+1} of 3`}
nx.addEventListener('click',()=>s<2?go(s+1):(nx.textContent='Done',L[2].className='dn',$('i',L[2]).textContent='\u2713'));bk.addEventListener('click',()=>go(s-1));
let dir=1;demo(()=>{if(s===2)dir=-1;if(s===0)dir=1;go(s+dir)},1800);''')

F("form-hue-ring-picker", "Hue Ring Colour Picker",
  "A colour picker with a draggable knob on a hue ring around a saturation and lightness square, live swatch and hex readout, all mirrored by accessible sliders for keyboard use.",
  ["form", "color-picker", "canvas", "drag", "accessible"],
  [("RING (18px)", "hue ring thickness"), ("SIZE (220px)", "picker diameter"), ("sliders", "hue, saturation and lightness range inputs")],
  ".pk{display:flex;gap:20px;align-items:center;flex-wrap:wrap;justify-content:center}.cvw{position:relative;width:220px;height:220px;touch-action:none}.cvw canvas{width:100%;height:100%;display:block}"
  ".kn{position:absolute;width:20px;height:20px;margin:-10px;border-radius:50%;border:3px solid #fff;box-shadow:0 2px 8px #0008;pointer-events:none}"
  ".sd{display:grid;gap:10px;min-width:150px}.sw{height:56px;border-radius:14px;box-shadow:inset 0 0 0 1px #ffffff22}.hx{font:600 15px " + MONO + ";letter-spacing:.06em}.sd label{display:grid;gap:4px;font-size:11px;color:#8d95ad}.sd input{width:100%;accent-color:#8ab4ff}",
  '<div class="fm" style="width:min(94vw,460px)"><h2>Accent colour</h2><p>Drag the ring and the square, or use the sliders.</p><div class="pk"><div class="cvw" id="cvw"><canvas id="cv" aria-hidden="true"></canvas><i class="kn" id="kh"></i><i class="kn" id="ks"></i></div>'
  '<div class="sd"><div class="sw" id="sw"></div><div class="hx" id="hx" aria-live="polite">#000000</div><label>Hue<input id="h" type="range" min="0" max="359" value="225"></label><label>Saturation<input id="s" type="range" min="0" max="100" value="72"></label><label>Lightness<input id="l" type="range" min="0" max="100" value="62"></label></div></div></div>',
  r'''const cv=$('#cv'),g=cv.getContext('2d'),wrap=$('#cvw'),kh=$('#kh'),ks=$('#ks'),H=$('#h'),S=$('#s'),Lg=$('#l');const SIZE=220,RING=18;let dpr=Math.min(devicePixelRatio||1,2);cv.width=cv.height=SIZE*dpr;
const R=SIZE/2,ri=R-RING,sq=ri*1.3,s0=R-sq/2;
function hsl2hex(h,s,l){s/=100;l/=100;const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l),f=n=>l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1));return '#'+[f(0),f(8),f(4)].map(v=>Math.round(v*255).toString(16).padStart(2,'0')).join('')}
function draw(){g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,SIZE,SIZE);for(let a=0;a<360;a+=1){g.beginPath();g.strokeStyle=`hsl(${a},90%,55%)`;g.lineWidth=RING;g.arc(R,R,R-RING/2,(a-91)*Math.PI/180,(a-89)*Math.PI/180);g.stroke()}
 const h=+H.value;let gr=g.createLinearGradient(s0,0,s0+sq,0);gr.addColorStop(0,`hsl(${h},0%,50%)`);gr.addColorStop(1,`hsl(${h},100%,50%)`);g.fillStyle=gr;g.fillRect(s0,s0,sq,sq);gr=g.createLinearGradient(0,s0,0,s0+sq);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.5,'rgba(255,255,255,0)');gr.addColorStop(.5,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(0,0,0,1)');g.fillStyle=gr;g.fillRect(s0,s0,sq,sq)}
function upd(){const h=+H.value,s=+S.value,l=+Lg.value;draw();const a=(h-90)*Math.PI/180;kh.style.left=R+Math.cos(a)*(R-RING/2)+'px';kh.style.top=R+Math.sin(a)*(R-RING/2)+'px';kh.style.background=`hsl(${h},90%,55%)`;ks.style.left=s0+s/100*sq+'px';ks.style.top=s0+(1-l/100)*sq+'px';const hex=hsl2hex(h,s,l);ks.style.background=hex;$('#sw').style.background=hex;$('#hx').textContent=hex.toUpperCase();document.documentElement.style.setProperty('--ring',hex)}
[H,S,Lg].forEach(i=>i.addEventListener('input',upd));let mode=null;
function pick(e){const r=wrap.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,d=Math.hypot(x-R,y-R);if(e.type==='pointerdown')mode=d>ri?'h':(x>=s0&&x<=s0+sq&&y>=s0&&y<=s0+sq?'s':null);if(mode==='h'){H.value=Math.round((Math.atan2(y-R,x-R)*180/Math.PI+90+360)%360)}if(mode==='s'){S.value=Math.round(clamp((x-s0)/sq,0,1)*100);Lg.value=Math.round((1-clamp((y-s0)/sq,0,1))*100)}upd()}
wrap.addEventListener('pointerdown',e=>{wrap.setPointerCapture(e.pointerId);pick(e)});wrap.addEventListener('pointermove',e=>{if(mode)pick(e)});wrap.addEventListener('pointerup',()=>mode=null);upd();
let t=0;(function dm(){if(!LIVE||RM)return;t+=.01;H.value=Math.round((225+t*60)%360);S.value=Math.round(60+Math.sin(t*2)*30);Lg.value=Math.round(55+Math.sin(t*1.3)*15);upd();requestAnimationFrame(dm)})();''')

F("form-mood-face-rating", "Mood Face Rating",
  "A feedback rating where a friendly face reshapes its mouth and brows from frown to grin as you pick one to five, its colour warms, and the label underneath updates with a little pop.",
  ["form", "rating", "svg", "feedback", "radio"],
  [("MOODS", "label, colour and mouth curve per score"), ("radio group", "native inputs, arrow keys work"), ("morph .45s", "face transition time")],
  ".fc{display:block;width:120px;height:120px;margin:0 auto 14px}.fc .hd{transition:fill .45s}.fc path{transition:d .45s cubic-bezier(.3,1.4,.4,1)}"
  ".rt{display:flex;gap:8px;justify-content:center;border:0;padding:0;margin:0}.rt legend{width:100%;text-align:center;margin-bottom:10px;font-size:13px;color:#8d95ad}.rt label{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;background:#0d0f16;box-shadow:inset 0 0 0 1px #2a2f40;font-weight:700;cursor:pointer;transition:transform .3s cubic-bezier(.3,1.8,.4,1),background .3s}"
  ".rt input:checked+label{background:var(--c);color:#12141d;transform:translateY(-4px)}.rt input:focus-visible+label{outline:2px solid #8ab4ff;outline-offset:3px}.lb{text-align:center;margin-top:14px;font-weight:600;font-size:16px}.lb.pop{animation:lp .35s cubic-bezier(.3,1.8,.4,1)}@keyframes lp{from{transform:scale(.7)}}",
  '<div class="fm"><h2 style="text-align:center">How was your visit?</h2><p style="text-align:center">Your answer helps the team.</p><svg class="fc" viewBox="0 0 120 120" aria-hidden="true"><circle class="hd" id="hd" cx="60" cy="60" r="54" fill="#ffd84d"/><circle cx="42" cy="54" r="6" fill="#2a1f14"/><circle cx="78" cy="54" r="6" fill="#2a1f14"/><path id="b1" d="M32 38 L50 40" stroke="#2a1f14" stroke-width="4" stroke-linecap="round" fill="none"/><path id="b2" d="M70 40 L88 38" stroke="#2a1f14" stroke-width="4" stroke-linecap="round" fill="none"/><path id="mo" d="M38 80 Q60 92 82 80" stroke="#2a1f14" stroke-width="5" stroke-linecap="round" fill="none"/></svg>'
  '<fieldset class="rt" id="rt"><legend>Rate from 1 to 5</legend></fieldset><p class="lb" id="lb" aria-live="polite"></p></div>',
  r'''const MOODS=[['Awful','#ff6b81',-14,8],['Not great','#ff9f6b',-7,4],['Okay','#ffd84d',0,0],['Good','#b6e86b',10,-2],['Loved it','#5ee0a0',18,-5]];const rt=$('#rt'),lb=$('#lb'),hd=$('#hd'),mo=$('#mo'),b1=$('#b1'),b2=$('#b2');
MOODS.forEach((m,i)=>rt.insertAdjacentHTML('beforeend',`<input class="sr" type="radio" name="r" id="r${i}" value="${i+1}"${i===2?' checked':''}><label for="r${i}" style="--c:${m[1]}">${i+1}<span class="sr"> ${m[0]}</span></label>`));
function set(i){const [n,c,curve,brow]=MOODS[i];hd.setAttribute('fill',c);mo.setAttribute('d',`M38 ${82-curve*.3} Q60 ${82+curve} 82 ${82-curve*.3}`);b1.setAttribute('d',`M32 ${38+brow} L50 ${40-brow*.5}`);b2.setAttribute('d',`M70 ${40-brow*.5} L88 ${38+brow}`);lb.textContent=n;lb.classList.remove('pop');if(!RM){void lb.offsetWidth;lb.classList.add('pop')}}
$$('input',rt).forEach((r,i)=>r.addEventListener('change',()=>set(i)));set(2);
const SEQ=[3,4,1,0,2];let k=0;demo(()=>{const i=SEQ[k++%SEQ.length];$('#r'+i).checked=true;set(i)},1400);''')

SRCH = [("Dashboard", "Page"), ("Design tokens", "Doc"), ("Deploy to production", "Action"), ("Invite teammates", "Action"), ("Billing settings", "Page"), ("Brand guidelines", "Doc"), ("Release notes", "Doc"), ("Reports", "Page"), ("Roadmap", "Doc"), ("Theme editor", "Page"), ("Team directory", "Page"), ("Keyboard shortcuts", "Doc")]
F("form-instant-search", "Instant Search Suggestions",
  "A search field that filters as you type with the matching letters underlined, groups results by type with counts, and lets you move through them with the arrow keys under a gliding highlight.",
  ["form", "search", "autocomplete", "keyboard", "combobox"],
  [("SRCH", "items and their group"), ("LIMIT (6)", "results shown"), ("glide .25s", "highlight movement")],
  ".sb{position:relative}.sb input{width:100%;height:52px;padding:0 14px 0 44px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;font-size:15px}.sb input:focus{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}.sb .ico{position:absolute;left:14px;top:16px;color:#8d95ad}"
  ".rs{position:relative;margin:10px 0 0;padding:6px;list-style:none;border-radius:14px;background:#0d0f16;min-height:60px}.rs .hl{position:absolute;left:6px;right:6px;height:40px;border-radius:10px;background:#1f2a4a;transition:transform .25s cubic-bezier(.3,1.2,.4,1),opacity .2s;opacity:0}"
  ".rs li[role=option]{position:relative;display:flex;justify-content:space-between;align-items:center;height:40px;padding:0 12px;font-size:14px;color:#b9c1d6;cursor:pointer}.rs li[aria-selected=true]{color:#fff}.rs li u{text-decoration-color:#8ab4ff;text-decoration-thickness:2px;text-underline-offset:3px;color:#fff}.rs li span{font-size:11px;color:#6a7390;padding:3px 8px;border-radius:6px;background:#ffffff0a}"
  ".em{padding:18px;text-align:center;color:#6a7390;font-size:13px}",
  '<div class="fm"><h2>Search</h2><p>Pages, docs and actions.</p><div class="sb">' + ic("search") + '<input id="q" role="combobox" aria-expanded="true" aria-controls="rs" aria-autocomplete="list" aria-label="Search" placeholder="Search everything"></div><ul class="rs" id="rs" role="listbox" aria-label="Results"><i class="hl" id="hl" aria-hidden="true"></i></ul><p class="sr" id="ct" aria-live="polite"></p></div>',
  r'''const SRCH=''' + json.dumps(SRCH) + r''',q=$('#q'),rs=$('#rs'),hl=$('#hl'),ct=$('#ct');const LIMIT=6;let act=0,res=[];
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){const v=q.value.trim().toLowerCase();res=SRCH.filter(([n])=>!v||n.toLowerCase().includes(v)).slice(0,LIMIT);act=0;$$('li',rs).forEach(l=>l.remove());
 if(!res.length){rs.insertAdjacentHTML('beforeend','<li class="em">No matches</li>');hl.style.opacity=0}
 res.forEach(([n,g],i)=>{const k=v?n.toLowerCase().indexOf(v):-1;const lab=k<0?esc(n):esc(n.slice(0,k))+'<u>'+esc(n.slice(k,k+v.length))+'</u>'+esc(n.slice(k+v.length));rs.insertAdjacentHTML('beforeend',`<li role="option" id="s${i}" aria-selected="false">${lab}<span>${g}</span></li>`)});
 $$('li[role=option]',rs).forEach((li,i)=>{li.addEventListener('mouseenter',()=>{act=i;mark()});li.addEventListener('click',()=>{q.value=res[i][0];render()})});ct.textContent=res.length+' results';mark()}
function mark(){const O=$$('li[role=option]',rs);O.forEach((o,i)=>o.setAttribute('aria-selected',i===act));if(O[act]){hl.style.opacity=1;hl.style.transform=`translateY(${O[act].offsetTop-6}px)`;q.setAttribute('aria-activedescendant','s'+act)}}
q.addEventListener('input',render);q.addEventListener('keydown',e=>{if(!res.length)return;if(e.key==='ArrowDown'){e.preventDefault();act=(act+1)%res.length;mark()}if(e.key==='ArrowUp'){e.preventDefault();act=(act-1+res.length)%res.length;mark()}if(e.key==='Enter'){q.value=res[act][0];render()}});render();
const SEQ=['de','re','t','doc'];let k=0;function run(){typeInto(q,SEQ[k++%SEQ.length],140,()=>{let n=0;const id=setInterval(()=>{if(!LIVE||n++>2||!res.length){clearInterval(id);return}act=(act+1)%res.length;mark()},380);_stop.push(()=>clearInterval(id))})}run();demo(run,3000);''')

F("form-range-date-picker", "Sliding Range Date Picker",
  "A month calendar for picking a stay: choose a start and end day and the range fills with a soft band, months slide left or right as you page, and the summary counts the nights.",
  ["form", "date-picker", "calendar", "range", "keyboard"],
  [("start month", "first month shown"), ("week start", "Monday-first grid"), ("slide (30px)", "month change travel")],
  ".hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}.hd b{font-size:15px}.hd button{width:34px;height:34px;border-radius:10px;border:0;background:#1c2030;color:#cfd6ea}"
  ".gw{display:grid;grid-template-columns:repeat(7,1fr);gap:2px 0;text-align:center;font-size:11px;color:#6a7390;margin-bottom:4px}"
  ".gd{display:grid;grid-template-columns:repeat(7,1fr);gap:2px 0}.gd button{position:relative;height:40px;border:0;background:none;font-size:13px;color:#cfd6ea;border-radius:0;padding:0}.gd button:disabled{color:#3a4157;cursor:default}"
  ".gd button span{position:relative;z-index:1;display:grid;place-items:center;width:36px;height:36px;margin:auto;border-radius:50%;transition:background .2s}.gd button:not(:disabled):hover span{background:#ffffff12}"
  ".gd button.in{background:#24304f}.gd button.st{background:linear-gradient(90deg,transparent 50%,#24304f 50%)}.gd button.en{background:linear-gradient(90deg,#24304f 50%,transparent 50%)}.gd button.st.en{background:none}.gd button.st span,.gd button.en span{background:#6b8cff;color:#fff}"
  ".sm{margin-top:14px;padding:12px 14px;border-radius:14px;background:#0d0f16;font-size:13px;color:#b9c1d6;min-height:44px}",
  '<div class="fm"><div class="hd"><button id="pv" aria-label="Previous month">&lsaquo;</button><b id="mt" aria-live="polite"></b><button id="nx" aria-label="Next month">&rsaquo;</button></div><div class="gw" aria-hidden="true"><span>Mo</span><span>Tu</span><span>We</span><span>Th</span><span>Fr</span><span>Sa</span><span>Su</span></div><div class="gd" id="gd" role="grid"></div><p class="sm" id="sm" aria-live="polite">Pick a check-in day</p></div>',
  r'''const gd=$('#gd'),mt=$('#mt'),sm=$('#sm');const MN=['January','February','March','April','May','June','July','August','September','October','November','December'];let y=2027,m=4,a=null,b=null;
const key=d=>d.getFullYear()*1e4+d.getMonth()*100+d.getDate(),fmt=d=>d.getDate()+' '+MN[d.getMonth()].slice(0,3);
function render(dir){mt.textContent=MN[m]+' '+y;gd.innerHTML='';const f=new Date(y,m,1),off=(f.getDay()+6)%7,n=new Date(y,m+1,0).getDate();
 for(let i=0;i<off;i++)gd.insertAdjacentHTML('beforeend','<button disabled aria-hidden="true" tabindex="-1"></button>');
 for(let d=1;d<=n;d++){const dt=new Date(y,m,d),k=key(dt),bt=document.createElement('button');bt.innerHTML='<span>'+d+'</span>';bt.setAttribute('aria-label',fmt(dt)+' '+y);
  if(a&&k===key(a))bt.classList.add('st');if(b&&k===key(b))bt.classList.add('en');if(a&&b&&k>key(a)&&k<key(b))bt.classList.add('in');if(a&&!b&&k===key(a))bt.classList.add('en');
  bt.setAttribute('aria-pressed',bt.classList.contains('st')||bt.classList.contains('en'));bt.onclick=()=>pick(dt);gd.appendChild(bt)}
 if(dir&&!RM)gd.animate([{opacity:0,transform:`translateX(${dir*30}px)`},{opacity:1,transform:'none'}],{duration:350,easing:'cubic-bezier(.2,.8,.2,1)'});
 sm.textContent=!a?'Pick a check-in day':!b?'Check-in '+fmt(a)+', now pick check-out':fmt(a)+' to '+fmt(b)+', '+Math.round((b-a)/864e5)+' nights'}
function pick(d){if(!a||b){a=d;b=null}else if(d<=a){a=d}else b=d;render()}
function page(d){m+=d;if(m<0){m=11;y--}if(m>11){m=0;y++}render(d)}$('#pv').onclick=()=>page(-1);$('#nx').onclick=()=>page(1);render();
let k=0;demo(()=>{const s=k++%4;if(s===0){a=null;b=null;pick(new Date(y,m,9))}else if(s===1)pick(new Date(y,m,14));else if(s===2)page(1);else page(-1)},1500);''')

# ============================================================================ IMAGE & MEDIA
# No photos anywhere: every picture is a landscape painted at runtime on a canvas
# (seeded, so each one is stable) and handed to the page as a canvas or a data URL.
SCENE = r'''const PALS=[['#1d2b64','#f8a5c2','#ffd29d','#fff4d6','#3c2a6b','#120d2a'],['#0f4c75','#7fd3e8','#f6f1d1','#ffffff','#1b6f6a','#062b2b'],['#2d1b4e','#e96479','#f5b971','#ffe7b3','#5a2a4f','#1a0f24'],['#123524','#9cd3a8','#f1f7d4','#fffbe6','#2f6b3e','#0b1f14'],['#3a1c71','#d76d77','#ffaf7b','#fff0dc','#47295e','#170d26'],['#0b132b','#5bc0be','#e0fbfc','#ffffff','#1c2541','#05080f']];
function hx(h){return [1,3,5].map(i=>parseInt(h.slice(i,i+2),16))}function mixc(a,b,k){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
function scene(w,h,seed,pi){const pal=PALS[pi%PALS.length],c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');let s=(seed*9301+49297)%233280||1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,pal[0]);sk.addColorStop(.55,pal[1]);sk.addColorStop(1,pal[2]);g.fillStyle=sk;g.fillRect(0,0,w,h);
 const sx=w*(.2+rnd()*.6),sy=h*(.18+rnd()*.22),sr=h*.075;const sg=g.createRadialGradient(sx,sy,0,sx,sy,sr*5);sg.addColorStop(0,pal[3]+'cc');sg.addColorStop(1,pal[3]+'00');g.fillStyle=sg;g.fillRect(0,0,w,h);g.fillStyle=pal[3];g.beginPath();g.arc(sx,sy,sr,0,7);g.fill();
 for(let i=0;i<40;i++){g.fillStyle='rgba(255,255,255,'+(rnd()*.5)+')';g.fillRect(rnd()*w,rnd()*h*.4,1.2,1.2)}
 for(let L=0;L<4;L++){const base=h*(.46+L*.13),amp=h*(.17-L*.03),p1=rnd()*9,p2=rnd()*9;g.fillStyle=mixc(pal[4],pal[5],L/3);g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=w/90){g.lineTo(x,base-Math.abs(Math.sin(x/w*(2+L)+p1))*amp*.7-Math.sin(x/w*11+p2)*amp*.2-rnd()*amp*.06)}g.lineTo(w,h);g.closePath();g.fill()}
 return c}
const sceneURL=(w,h,seed,pi)=>scene(w,h,seed,pi).toDataURL('image/jpeg',.86);
'''
MBG = "#0a0b10"


def M(slug, name, summary, tags, params, style, html, js, bg=MBG, fg="#eef0f6", center=True):
    D(slug, name, MEDIA, summary, tags, params, style, html, SCENE + js, bg=bg, fg=fg, center=center)


M("media-grade-compare", "Colour Grade Compare",
  "A before and after viewer for a colour grade: drag the handle (or use the arrow keys) to wipe between the flat raw frame and the warm graded version, with labels that fade as the divider passes.",
  ["media", "before-after", "slider", "canvas", "accessible"],
  [("RAW / GRADED filters", "CSS filter chains for each side"), ("start (50%)", "initial divider position"), ("step (2%)", "arrow key increment")],
  ".cmp{position:relative;width:min(94vw,720px);aspect-ratio:16/10;border-radius:20px;overflow:hidden;touch-action:none;cursor:ew-resize;box-shadow:0 40px 80px -40px #000}"
  ".cmp canvas{position:absolute;inset:0;width:100%;height:100%}.cmp .g{filter:saturate(1.35) contrast(1.12) sepia(.12) brightness(1.02)}.cmp .r{filter:saturate(.35) contrast(.82) brightness(1.08);clip-path:inset(0 calc(100% - var(--x)) 0 0)}"
  ".hd{position:absolute;top:0;bottom:0;left:var(--x);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 12px #0008}.hd b{position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px;border-radius:50%;background:#fff;color:#111;display:grid;place-items:center;font-size:14px;box-shadow:0 6px 18px #0006}"
  ".tg{position:absolute;top:14px;padding:6px 10px;border-radius:8px;background:#000a;font-size:11px;letter-spacing:.16em;text-transform:uppercase;transition:opacity .3s}.tg.l{left:14px}.tg.rt{right:14px}.cmp:focus-visible{outline:3px solid #8ab4ff}",
  '<div class="cmp" id="cmp" style="--x:50%" role="slider" tabindex="0" aria-label="Comparison position" aria-valuemin="0" aria-valuemax="100" aria-valuenow="50" aria-valuetext="50% raw"><canvas class="g" id="c1" aria-hidden="true"></canvas><canvas class="r" id="c2" aria-hidden="true"></canvas><span class="tg l" id="tl">Raw</span><span class="tg rt" id="tr">Graded</span><i class="hd"><b aria-hidden="true">&#8596;</b></i></div>',
  r'''const cmp=$('#cmp');const src=scene(1280,800,7,2);[$('#c1'),$('#c2')].forEach(c=>{c.width=1280;c.height=800;c.getContext('2d').drawImage(src,0,0)});let p=50;
function set(v){p=clamp(v,0,100);cmp.style.setProperty('--x',p+'%');cmp.setAttribute('aria-valuenow',Math.round(p));cmp.setAttribute('aria-valuetext',Math.round(p)+'% raw');$('#tl').style.opacity=p<12?0:1;$('#tr').style.opacity=p>88?0:1}
let drag=false;const at=e=>{const r=cmp.getBoundingClientRect();set((e.clientX-r.left)/r.width*100)};
cmp.addEventListener('pointerdown',e=>{drag=true;cmp.setPointerCapture(e.pointerId);at(e)});cmp.addEventListener('pointermove',e=>{if(drag)at(e)});cmp.addEventListener('pointerup',()=>drag=false);
cmp.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')set(p-2);if(e.key==='ArrowRight')set(p+2);if(e.key==='Home')set(0);if(e.key==='End')set(100)});
let t=0;(function dm(){if(!LIVE||RM)return;t+=.012;set(50+Math.sin(t)*38);requestAnimationFrame(dm)})();''')

KB = [("Dawn over the inlet", 3, 0), ("Harbour at blue hour", 11, 1), ("The long ridge", 19, 2), ("Valley mist", 27, 3)]
M("media-ken-burns", "Ken Burns Slideshow",
  "A full-bleed slideshow where each frame slowly pans and zooms along its own path, crossfades into the next, and slides a caption and a filling progress dot in with it.",
  ["media", "slideshow", "ken-burns", "crossfade", "gallery"],
  [("KB", "caption, seed and palette per slide"), ("HOLD (5200ms)", "time per slide"), ("zoom 1.0 to 1.18", "scale range of each move")],
  ".ss{position:fixed;inset:0;overflow:hidden;background:#000}.sl{position:absolute;inset:-4%;background-size:cover;background-position:center;opacity:0;transition:opacity 1.4s ease}.sl.on{opacity:1}"
  ".cap{position:absolute;left:28px;bottom:54px;z-index:2;max-width:70%}.cap small{display:block;font-size:11px;letter-spacing:.24em;text-transform:uppercase;opacity:.75}.cap h2{margin:6px 0 0;font:600 clamp(26px,5vw,46px)/1.05 " + SERIF + ";text-shadow:0 6px 24px #0008}.cap.in{animation:ci 1s cubic-bezier(.2,.8,.2,1)}@keyframes ci{from{opacity:0;transform:translateY(16px)}}"
  ".dots{position:absolute;left:28px;bottom:26px;z-index:2;display:flex;gap:8px}.dots button{position:relative;width:34px;height:4px;border:0;border-radius:2px;background:#ffffff40;overflow:hidden;padding:0}.dots button i{position:absolute;inset:0;background:#fff;transform:scaleX(0);transform-origin:0 50%}.dots button.on i{animation:pg var(--hold) linear forwards}@keyframes pg{to{transform:none}}"
  ".ss::after{content:'';position:absolute;inset:0;background:linear-gradient(transparent 50%,#0009);pointer-events:none}",
  '<div class="ss" id="ss" style="--hold:5200ms" role="region" aria-roledescription="carousel" aria-label="Slideshow"><div class="cap" id="cap" aria-live="polite"><small id="cn"></small><h2 id="ct"></h2></div><div class="dots" id="dots"></div></div>',
  r'''const KB=''' + json.dumps(KB) + r''',ss=$('#ss'),dots=$('#dots');const HOLD=5200;let cur=-1,timer=0;
const S=KB.map(([t,seed,pi],i)=>{const d=document.createElement('div');d.className='sl';d.style.backgroundImage=`url(${sceneURL(1280,800,seed,pi)})`;ss.prepend(d);const b=document.createElement('button');b.setAttribute('aria-label','Slide '+(i+1)+': '+t);b.innerHTML='<i></i>';b.onclick=()=>{clearTimeout(timer);go(i,true)};dots.appendChild(b);return d});
function go(i,manual){cur=i;const d=S[i];S.forEach((s,k)=>s.classList.toggle('on',k===i));const B=$$('button',dots);B.forEach((b,k)=>{b.classList.remove('on');b.setAttribute('aria-current',k===i)});void dots.offsetWidth;B[i].classList.add('on');
 $('#cn').textContent=String(i+1).padStart(2,'0')+' / '+String(S.length).padStart(2,'0');$('#ct').textContent=KB[i][0];const cap=$('#cap');cap.classList.remove('in');void cap.offsetWidth;cap.classList.add('in');
 if(!RM){const ox=(Math.random()-.5)*6,oy=(Math.random()-.5)*6;d.animate([{transform:`scale(1) translate(${ox}%,${oy}%)`},{transform:`scale(1.18) translate(${-ox}%,${-oy}%)`}],{duration:HOLD+1600,easing:'linear',fill:'forwards'})}
 timer=setTimeout(()=>go((cur+1)%S.length),HOLD)}
go(0);''', center=False)

M("media-shape-reveals", "Shape Mask Reveals",
  "Pictures are unveiled through a rotating cast of animated masks, an iris, a diamond, venetian slats and a soft diagonal sweep, each settling cleanly before the next image arrives.",
  ["media", "clip-path", "mask", "reveal", "gallery"],
  [("REVEALS", "keyframe pairs of clip-path per mask style"), ("duration (1100ms)", "reveal time"), ("HOLD (2400ms)", "pause before the next image")],
  ".fr{position:relative;width:min(92vw,640px);aspect-ratio:16/10;border-radius:20px;overflow:hidden;background:#111;box-shadow:0 40px 80px -40px #000}.fr .im{position:absolute;inset:0;background-size:cover;background-position:center}"
  ".lb{position:absolute;left:16px;bottom:14px;z-index:3;padding:6px 10px;border-radius:8px;background:#000a;font-size:12px;letter-spacing:.08em}"
  ".nx{position:absolute;right:14px;bottom:12px;z-index:3;border:0;border-radius:99px;padding:8px 14px;background:#fff;color:#111;font-weight:600;font-size:13px}",
  '<div class="fr" id="fr"><span class="lb" id="lb" aria-live="polite"></span><button class="nx" id="nx">Next image</button></div>',
  r'''const fr=$('#fr'),lb=$('#lb');const REVEALS=[['Iris',[{clipPath:'circle(0% at 50% 50%)'},{clipPath:'circle(75% at 50% 50%)'}]],['Diamond',[{clipPath:'polygon(50% 50%,50% 50%,50% 50%,50% 50%)'},{clipPath:'polygon(50% -50%,150% 50%,50% 150%,-50% 50%)'}]],['Slats',null],['Sweep',[{clipPath:'polygon(0 0,0 0,0 0,0 0)'},{clipPath:'polygon(0 0,200% 0,100% 100%,0 200%)'}]]];
const IMG=[[5,0],[13,3],[21,4],[29,1],[37,5]].map(([s,p])=>sceneURL(1100,700,s,p));let k=0,busy=false;
function next(){if(busy)return;busy=true;const [name,kf]=REVEALS[k%REVEALS.length];const im=document.createElement('div');im.className='im';im.style.backgroundImage=`url(${IMG[k%IMG.length]})`;im.setAttribute('role','img');im.setAttribute('aria-label','Landscape '+(k%IMG.length+1));fr.insertBefore(im,lb);lb.textContent=name+' reveal';k++;
 const done=()=>{$$('.im',fr).slice(0,-1).forEach(e=>e.remove());busy=false};if(RM){done();return}
 if(!kf){const N=8;im.style.clipPath='none';im.style.opacity=0;const sl=[];for(let i=0;i<N;i++){const s=document.createElement('div');s.className='im';s.style.backgroundImage=im.style.backgroundImage;s.style.clipPath=`inset(0 ${100-(i+1)*100/N}% 0 ${i*100/N}%)`;fr.insertBefore(s,lb);sl.push(s);s.animate([{transform:'scaleX(0)',opacity:0},{transform:'scaleX(1)',opacity:1}],{duration:700,delay:i*60,easing:'cubic-bezier(.3,1,.3,1)',fill:'both'})}setTimeout(()=>{im.style.opacity=1;sl.forEach(s=>s.remove());done()},700+N*60+60);return}
 const a=im.animate(kf,{duration:1100,easing:'cubic-bezier(.6,0,.2,1)',fill:'both'});let f=false;const fin=()=>{if(!f){f=true;done()}};a.onfinish=fin;setTimeout(fin,1250)}
$('#nx').onclick=next;next();demo(next,2400);''')

M("media-cinema-player", "Cinema Player Controls",
  "A video player shell over a living painted scene: play and pause morph into each other, the scrubber shows buffered and played ranges with a time tooltip, volume slides, and the controls tuck away when idle.",
  ["media", "video-player", "controls", "canvas", "accessible"],
  [("DUR (94s)", "length of the demo clip"), ("IDLE (2400ms)", "time before controls hide"), ("buffer", "how far ahead the buffered bar runs")],
  ".pl{position:relative;width:min(94vw,720px);aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#000;box-shadow:0 40px 80px -40px #000}.pl canvas{position:absolute;inset:0;width:100%;height:100%}"
  ".ui{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 12px;background:linear-gradient(transparent,#000c);transition:opacity .4s,transform .4s}.pl.idle .ui{opacity:0;transform:translateY(10px)}.pl.idle{cursor:none}"
  ".sc{position:relative;height:16px;display:flex;align-items:center;cursor:pointer}.sc .tr{position:relative;width:100%;height:4px;border-radius:2px;background:#ffffff30;transition:height .2s}.sc:hover .tr,.sc:focus-visible .tr{height:6px}.sc .bf,.sc .pd{position:absolute;left:0;top:0;bottom:0;border-radius:2px}.sc .bf{background:#ffffff55}.sc .pd{background:#ff5a5f}.sc .th{position:absolute;top:50%;width:14px;height:14px;margin:-7px;border-radius:50%;background:#fff;transform:scale(0);transition:transform .2s}.sc:hover .th,.sc:focus-visible .th{transform:scale(1)}"
  ".tip{position:absolute;bottom:20px;padding:4px 8px;border-radius:6px;background:#000d;font:600 11px " + MONO + ";transform:translateX(-50%);opacity:0;pointer-events:none;transition:opacity .2s}.sc:hover .tip{opacity:1}"
  ".rw{display:flex;align-items:center;gap:12px;margin-top:8px}.rw button{width:36px;height:36px;border:0;border-radius:10px;background:none;color:#fff;display:grid;place-items:center}.rw button:hover{background:#ffffff1a}.tm{font:500 12px " + MONO + ";color:#dfe3ee}.vl{display:flex;align-items:center;gap:6px}.vl input{width:80px;accent-color:#fff}.sp{flex:1}"
  ".pp path{transition:d .3s}.big{position:absolute;inset:0;margin:auto;width:72px;height:72px;border-radius:50%;background:#0008;display:grid;place-items:center;opacity:0;transform:scale(.6);pointer-events:none}.big.fl{animation:bf .6s ease-out}@keyframes bf{30%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(1.3)}}",
  '<div class="pl" id="pl"><canvas id="cv" aria-hidden="true"></canvas><i class="big" id="big" aria-hidden="true"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path id="bp" d="M7 4v16l13-8z"/></svg></i><div class="ui"><div class="sc" id="sc" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="94" aria-valuenow="0"><div class="tr"><i class="bf" id="bf"></i><i class="pd" id="pd"></i><i class="th" id="th"></i></div><span class="tip" id="tip">0:00</span></div>'
  '<div class="rw"><button class="pp" id="pp" aria-label="Play"><svg width="22" height="22" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path id="pi" d="M7 4L7 20L20 12L20 12Z"/></svg></button><span class="tm" id="tm">0:00 / 1:34</span><span class="sp"></span><div class="vl"><button id="mu" aria-label="Mute">' + ic("bell") + '</button><label class="sr" for="vo">Volume</label><input id="vo" type="range" min="0" max="100" value="70"></div></div></div></div>',
  r'''const pl=$('#pl'),cv=$('#cv'),g=cv.getContext('2d'),sc=$('#sc');const DUR=94,IDLE=2400;let t=0,playing=false,last=0,idle=0,buf=12;const bg=scene(960,540,17,4);cv.width=960;cv.height=540;
const f=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function paint(){const k=t/DUR;g.drawImage(bg,-k*120,0,1080,540);g.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<4;i++){const x=((i*260+t*14*(1+i*.3))%1300)-200;g.beginPath();g.ellipse(x,80+i*30,120,22,0,0,7);g.fill()}}
function ui(){const k=t/DUR;$('#pd').style.width=k*100+'%';$('#th').style.left=k*100+'%';$('#bf').style.width=Math.min(100,(t+buf)/DUR*100)+'%';$('#tm').textContent=f(t)+' / '+f(DUR);sc.setAttribute('aria-valuenow',Math.round(t));sc.setAttribute('aria-valuetext',f(t))}
function setPlay(p){playing=p;$('#pi').setAttribute('d',p?'M6 4L10 4L10 20L6 20Z M14 4L18 4L18 20L14 20Z':'M7 4L7 20L20 12L20 12Z');$('#pp').setAttribute('aria-label',p?'Pause':'Play');$('#bp').setAttribute('d',p?'M7 4v16l13-8z':'M6 4h4v16H6zM14 4h4v16h-4z');const b=$('#big');b.classList.remove('fl');void b.offsetWidth;b.classList.add('fl');wake()}
function wake(){pl.classList.remove('idle');idle=performance.now()}
function loop(n){const dt=Math.min(.1,(n-(last||n))/1000);last=n;if(playing){t+=dt;if(t>=DUR){t=0}buf=Math.min(DUR,buf+dt*1.6)}if(playing&&n-idle>IDLE)pl.classList.add('idle');paint();ui();requestAnimationFrame(loop)}requestAnimationFrame(loop);
$('#pp').onclick=()=>setPlay(!playing);cv.addEventListener('click',()=>setPlay(!playing));pl.addEventListener('pointermove',wake);
const seek=e=>{const r=sc.getBoundingClientRect();t=clamp((e.clientX-r.left)/r.width,0,1)*DUR;ui()};let dr=false;sc.addEventListener('pointerdown',e=>{dr=true;sc.setPointerCapture(e.pointerId);seek(e)});sc.addEventListener('pointermove',e=>{const r=sc.getBoundingClientRect(),k=clamp((e.clientX-r.left)/r.width,0,1);$('#tip').style.left=k*100+'%';$('#tip').textContent=f(k*DUR);if(dr)seek(e)});sc.addEventListener('pointerup',()=>dr=false);
sc.addEventListener('keydown',e=>{if(e.key==='ArrowRight')t=Math.min(DUR,t+5);if(e.key==='ArrowLeft')t=Math.max(0,t-5);ui()});addEventListener('keydown',e=>{if(e.key===' '&&e.target===document.body){e.preventDefault();setPlay(!playing)}});
$('#mu').onclick=()=>{const v=$('#vo');v.value=v.value>0?0:70;$('#mu').setAttribute('aria-label',v.value>0?'Mute':'Unmute')};
later(()=>setPlay(true),600);demo(()=>{if(Math.random()<.3){t=Math.random()*DUR*.8;ui()}},2800);''')

M("media-zoom-lightbox", "Zoom Lightbox Gallery",
  "A thumbnail grid whose pictures zoom straight out of their tile into a blurred-backdrop lightbox, with arrow keys, swipe, a caption and counter, then shrink back into the exact tile on close.",
  ["media", "lightbox", "gallery", "flip", "keyboard"],
  [("count (6)", "thumbnails in the grid"), ("duration (520ms)", "zoom time"), ("backdrop blur(14px)", "lightbox backdrop")],
  ".gr{display:grid;grid-template-columns:repeat(3,minmax(0,170px));gap:10px}.gr button{padding:0;border:0;border-radius:14px;overflow:hidden;aspect-ratio:1;background:#111;transition:transform .3s}.gr button:hover{transform:scale(1.03)}.gr img{width:100%;height:100%;object-fit:cover;display:block}"
  ".lx{position:fixed;inset:0;z-index:5;display:grid;place-items:center;background:#05060acc;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);opacity:0;pointer-events:none;transition:opacity .35s}.lx.on{opacity:1;pointer-events:auto}"
  ".lx img{max-width:86vw;max-height:72vh;border-radius:14px;box-shadow:0 30px 80px #000}.lx p{margin:14px 0 0;text-align:center;font-size:13px;color:#c5cad8}.lx .ar{position:absolute;top:50%;width:46px;height:46px;margin-top:-23px;border:0;border-radius:50%;background:#ffffff1a;color:#fff;font-size:22px}.lx .pv{left:16px}.lx .nx{right:16px}.lx .x{position:absolute;top:14px;right:14px;width:40px;height:40px;border:0;border-radius:50%;background:#ffffff1a;color:#fff;font-size:20px}"
  ".fly{position:fixed;z-index:6;border-radius:14px;object-fit:cover;pointer-events:none}",
  '<div class="gr" id="gr"></div><div class="lx" id="lx" role="dialog" aria-modal="true" aria-label="Image viewer"><figure style="margin:0"><img id="li" alt=""><p id="lc" aria-live="polite"></p></figure><button class="ar pv" id="pv" aria-label="Previous">&lsaquo;</button><button class="ar nx" id="nx" aria-label="Next">&rsaquo;</button><button class="x" id="x" aria-label="Close">&times;</button></div>',
  r'''const gr=$('#gr'),lx=$('#lx'),li=$('#li'),lc=$('#lc');const NAMES=['Inlet at dawn','Glass bay','Rose ridge','Green hollow','Ember peaks','Night shore'];const SRC=NAMES.map((_,i)=>sceneURL(900,900,40+i*7,i));let cur=-1,lastBtn=null;
SRC.forEach((s,i)=>{const b=document.createElement('button');b.setAttribute('aria-label','Open '+NAMES[i]);b.innerHTML=`<img src="${s}" alt="">`;b.onclick=()=>open(i,b);gr.appendChild(b)});const T=$$('button',gr);
function flyFrom(a,b,img,done){if(RM){done();return}const f=document.createElement('img');f.className='fly';f.src=img;Object.assign(f.style,{left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px'});document.body.appendChild(f);
 const an=f.animate([{transform:'none'},{transform:`translate(${b.left-a.left}px,${b.top-a.top}px) scale(${b.width/a.width},${b.height/a.height})`}],{duration:520,easing:'cubic-bezier(.3,0,.1,1)',fill:'forwards'});let d=false;const fin=()=>{if(!d){d=true;f.remove();done()}};an.onfinish=fin;setTimeout(fin,640)}
function show(i){cur=(i+SRC.length)%SRC.length;li.src=SRC[cur];li.alt=NAMES[cur];lc.textContent=NAMES[cur]+'  ·  '+(cur+1)+' of '+SRC.length}
function open(i,btn){lastBtn=btn||T[i];show(i);lx.classList.add('on');li.style.visibility='hidden';requestAnimationFrame(()=>{flyFrom(T[i].getBoundingClientRect(),li.getBoundingClientRect(),SRC[i],()=>{li.style.visibility=''});$('#x').focus()})}
function close(){if(!lx.classList.contains('on'))return;const a=li.getBoundingClientRect(),b=T[cur].getBoundingClientRect();li.style.visibility='hidden';lx.classList.remove('on');flyFrom(a,b,SRC[cur],()=>{li.style.visibility=''});if(lastBtn)lastBtn.focus({preventScroll:true})}
$('#pv').onclick=()=>show(cur-1);$('#nx').onclick=()=>show(cur+1);$('#x').onclick=close;lx.addEventListener('click',e=>{if(e.target===lx)close()});
addEventListener('keydown',e=>{if(!lx.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
let sx=null;lx.addEventListener('pointerdown',e=>sx=e.clientX);lx.addEventListener('pointerup',e=>{if(sx!==null&&Math.abs(e.clientX-sx)>50)show(cur+(e.clientX<sx?1:-1));sx=null});
let k=0;demo(()=>{const s=k++%4;if(s===0)open(Math.floor(Math.random()*SRC.length));else if(s<3)show(cur+1);else close()},1700);''')

M("media-loupe-inspector", "Loupe Detail Inspector",
  "A jeweller's loupe glides over a finely engraved generated map, magnifying the linework inside a glass ring with a soft chromatic edge; scroll or press plus and minus to change the zoom.",
  ["media", "magnifier", "canvas", "zoom", "pointer"],
  [("ZOOM (2.5, 1.5 to 5)", "magnification"), ("R (80px)", "loupe radius"), ("detail seed", "generated artwork")],
  ".wr{position:relative;width:min(94vw,700px);aspect-ratio:16/10;border-radius:18px;overflow:hidden;cursor:none;touch-action:none;box-shadow:0 40px 80px -40px #000}.wr canvas{position:absolute;inset:0;width:100%;height:100%}"
  ".zm{position:absolute;right:14px;top:14px;padding:6px 10px;border-radius:8px;background:#000a;font:600 12px " + MONO + "}",
  '<div class="wr" id="wr" tabindex="0" role="img" aria-label="Engraved topographic map with a magnifying loupe. Use plus and minus to zoom."><canvas id="base"></canvas><canvas id="lp"></canvas><span class="zm" id="zm" aria-live="polite">2.5x</span></div>',
  r'''const wr=$('#wr'),base=$('#base'),lp=$('#lp'),bx=base.getContext('2d'),lx=lp.getContext('2d');let W,H,dpr,ZOOM=2.5,R=80,mx=.5,my=.5,art;
function makeArt(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.fillStyle='#f3ead8';g.fillRect(0,0,w,h);const f=(x,y)=>Math.sin(x*.011)*Math.cos(y*.013)+Math.sin((x+y)*.006)*.8+Math.cos(x*.023-y*.017)*.35;
 g.strokeStyle='#5a4632';for(let lv=-2.2;lv<2.2;lv+=.12){g.lineWidth=Math.abs(lv%0.6)<.07?1.6:.6;g.globalAlpha=.75;g.beginPath();for(let x=0;x<w;x+=4){for(let y=0;y<h;y+=4){const a=f(x,y)-lv,b=f(x+4,y)-lv;if(a*b<0){g.moveTo(x,y);g.lineTo(x+4,y+2)}}}g.stroke()}
 g.globalAlpha=1;g.fillStyle='#8a2f1f';g.font=`italic ${h*.03}px Georgia`;[['Mount Orrin',.3,.35],['Lake Teal',.66,.6],['Ashwood',.2,.75],['Pellam Pass',.74,.25]].forEach(([t,x,y])=>{g.beginPath();g.arc(x*w,y*h,3,0,7);g.fill();g.fillText(t,x*w+8,y*h+4)});return c}
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wr.getBoundingClientRect();W=Math.max(1,r.width*dpr);H=Math.max(1,r.height*dpr);base.width=lp.width=W;base.height=lp.height=H;art=makeArt(Math.round(W),Math.round(H));bx.drawImage(art,0,0)}size();addEventListener('resize',size);
function draw(){lx.clearRect(0,0,W,H);const x=mx*W,y=my*H,r=R*dpr;lx.save();lx.beginPath();lx.arc(x,y,r,0,7);lx.clip();lx.fillStyle='#f3ead8';lx.fillRect(x-r,y-r,r*2,r*2);lx.drawImage(art,x-x*ZOOM,y-y*ZOOM,W*ZOOM,H*ZOOM);const gl=lx.createRadialGradient(x-r*.3,y-r*.4,0,x,y,r);gl.addColorStop(0,'rgba(255,255,255,.25)');gl.addColorStop(.7,'rgba(255,255,255,0)');gl.addColorStop(1,'rgba(0,40,80,.25)');lx.fillStyle=gl;lx.fillRect(x-r,y-r,r*2,r*2);lx.restore();
 lx.lineWidth=6*dpr;lx.strokeStyle='rgba(30,24,18,.85)';lx.beginPath();lx.arc(x,y,r,0,7);lx.stroke();lx.lineWidth=1.5*dpr;lx.strokeStyle='rgba(120,200,255,.5)';lx.beginPath();lx.arc(x,y,r-4*dpr,0,7);lx.stroke()}
function zoom(z){ZOOM=clamp(z,1.5,5);$('#zm').textContent=ZOOM.toFixed(1)+'x';draw()}
wr.addEventListener('pointermove',e=>{const r=wr.getBoundingClientRect();mx=(e.clientX-r.left)/r.width;my=(e.clientY-r.top)/r.height;draw()});wr.addEventListener('wheel',e=>{e.preventDefault();zoom(ZOOM-e.deltaY*.003)},{passive:false});
wr.addEventListener('keydown',e=>{if(e.key==='+'||e.key==='=')zoom(ZOOM+.5);if(e.key==='-')zoom(ZOOM-.5);const s=.03;if(e.key==='ArrowLeft')mx-=s;if(e.key==='ArrowRight')mx+=s;if(e.key==='ArrowUp')my-=s;if(e.key==='ArrowDown')my+=s;mx=clamp(mx,0,1);my=clamp(my,0,1);draw()});draw();
let t=0;(function dm(){if(!LIVE)return;t+=RM?0:.008;mx=.5+Math.cos(t)*.3;my=.5+Math.sin(t*1.6)*.28;if(!RM)zoom(2.6+Math.sin(t*.7)*.9);else draw();if(!RM)requestAnimationFrame(dm)})();''')

M("media-waveform-scrubber", "Waveform Audio Scrubber",
  "A podcast-style player whose waveform is drawn from rounded bars; the played part glows in the accent colour, hovering previews a seek point, and chapter marks sit along the timeline.",
  ["media", "audio", "waveform", "player", "canvas"],
  [("BARS (96)", "number of waveform bars"), ("DUR (1260s)", "episode length"), ("CHAPTERS", "chapter start times and titles")],
  ".ap{width:min(94vw,620px);padding:20px;border-radius:24px;background:linear-gradient(160deg,#171a26,#10121a);box-shadow:inset 0 0 0 1px #ffffff10,0 40px 80px -40px #000}"
  ".tp{display:flex;gap:14px;align-items:center}.cv{width:64px;height:64px;border-radius:16px;background-size:cover}.tp b{display:block;font-size:16px}.tp span{font-size:12px;color:#8d95ad}"
  ".wf{position:relative;margin:18px 0 8px;height:72px;cursor:pointer;touch-action:none}.wf canvas{width:100%;height:100%;display:block}.wf:focus-visible{outline:2px solid #8ab4ff;border-radius:8px}"
  ".ct{display:flex;align-items:center;gap:12px}.ct button{width:48px;height:48px;border-radius:50%;border:0;background:#ff9a5a;color:#1a0f08;display:grid;place-items:center}.ct .tm{font:500 12px " + MONO + ";color:#a3abc2}.ct .ch{margin-left:auto;font-size:12px;color:#ffcfaf}",
  '<div class="ap"><div class="tp"><i class="cv" id="cv"></i><div><b>The Long Way Round</b><span>Episode 41 &middot; Slow mornings</span></div></div><div class="wf" id="wf" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0" aria-valuemax="1260"><canvas id="c"></canvas></div><div class="ct"><button id="pp" aria-label="Play"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path id="pi" d="M7 4L7 20L20 12L20 12Z"/></svg></button><span class="tm" id="tm">0:00 / 21:00</span><span class="ch" id="ch" aria-live="polite"></span></div></div>',
  r'''const wf=$('#wf'),c=$('#c'),g=c.getContext('2d');const BARS=96,DUR=1260,CHAPTERS=[[0,'Cold open'],[180,'The ferry'],[520,'Market day'],[930,'Coming home']];let t=0,hover=-1,playing=false,last=0,dpr,W,H;$('#cv').style.backgroundImage=`url(${sceneURL(200,200,61,4)})`;
let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;const A=Array.from({length:BARS},(_,i)=>.25+.75*Math.abs(Math.sin(i*.37)*.6+Math.sin(i*.11)*.4)*(.6+rnd()*.4));
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wf.getBoundingClientRect();W=c.width=Math.max(1,r.width*dpr);H=c.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
const f=x=>Math.floor(x/60)+':'+String(Math.floor(x%60)).padStart(2,'0');
function draw(){g.clearRect(0,0,W,H);const bw=W/BARS,k=t/DUR;CHAPTERS.forEach(([cs])=>{if(!cs)return;g.fillStyle='rgba(255,255,255,.18)';g.fillRect(cs/DUR*W-1,0,2*dpr,H)});
 A.forEach((a,i)=>{const x=i*bw+bw*.2,w=bw*.6,h=a*H*.86,p=i/BARS;g.fillStyle=p<k?'#ff9a5a':hover>=0&&p<hover?'rgba(255,154,90,.45)':'rgba(255,255,255,.22)';const y=(H-h)/2;g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,w/2);else g.rect(x,y,w,h);g.fill()});
 $('#tm').textContent=f(t)+' / '+f(DUR);wf.setAttribute('aria-valuenow',Math.round(t));wf.setAttribute('aria-valuetext',f(t));const ch=[...CHAPTERS].reverse().find(([cs])=>t>=cs);$('#ch').textContent=ch?ch[1]:''}
function loop(n){const dt=Math.min(.1,(n-(last||n))/1000);last=n;if(playing){t+=dt*12;if(t>DUR)t=0}draw();requestAnimationFrame(loop)}requestAnimationFrame(loop);
function setPlay(p){playing=p;$('#pi').setAttribute('d',p?'M6 4L10 4L10 20L6 20Z M14 4L18 4L18 20L14 20Z':'M7 4L7 20L20 12L20 12Z');$('#pp').setAttribute('aria-label',p?'Pause':'Play')}
$('#pp').onclick=()=>setPlay(!playing);const at=e=>{const r=wf.getBoundingClientRect();return clamp((e.clientX-r.left)/r.width,0,1)};
wf.addEventListener('pointermove',e=>{hover=at(e)});wf.addEventListener('pointerleave',()=>hover=-1);wf.addEventListener('pointerdown',e=>{t=at(e)*DUR});wf.addEventListener('keydown',e=>{if(e.key==='ArrowRight')t=Math.min(DUR,t+15);if(e.key==='ArrowLeft')t=Math.max(0,t-15)});
later(()=>setPlay(true),500);demo(()=>{hover=Math.random()*.9;later(()=>{t=hover*DUR;hover=-1},600)},3400);''')

M("media-blur-up-masonry", "Blur-Up Masonry Gallery",
  "A masonry grid that loads like a polished photo site: each tile appears as a tiny blurred colour preview, then the sharp picture fades in over it with a slight scale settle, in a staggered wave.",
  ["media", "masonry", "lazy-load", "blur-up", "gallery"],
  [("COUNT (12)", "tiles in the grid"), ("columns (3)", "column-count, 2 on narrow screens"), ("LOAD delay", "simulated network time per tile")],
  SCROLLABLE + "body{padding:18px}.ms{column-count:3;column-gap:12px;max-width:760px;margin:auto}@media (max-width:560px){.ms{column-count:2}}"
  ".tl{position:relative;break-inside:avoid;margin:0 0 12px;border-radius:14px;overflow:hidden;background:#15171f}.tl .ph,.tl .hi{display:block;width:100%;height:100%;position:absolute;inset:0;background-size:cover;background-position:center}"
  ".tl .ph{filter:blur(14px);transform:scale(1.15)}.tl .hi{opacity:0;transform:scale(1.04);transition:opacity .9s ease,transform 1.2s cubic-bezier(.2,.8,.2,1)}.tl.ld .hi{opacity:1;transform:none}"
  ".tl figcaption{position:absolute;left:10px;bottom:8px;z-index:1;font-size:11px;letter-spacing:.06em;padding:4px 8px;border-radius:6px;background:#0008;opacity:0;transition:opacity .4s .5s}.tl.ld figcaption{opacity:1}",
  '<div class="ms" id="ms"></div>',
  r'''const ms=$('#ms');const COUNT=12,ASP=[1.3,.75,1,1.5,.8,1.2];const T=[];
for(let i=0;i<COUNT;i++){const a=ASP[i%ASP.length],w=360,h=Math.round(w*a);const f=document.createElement('figure');f.className='tl';f.style.aspectRatio=`1/${a}`;const lo=scene(12,Math.round(12*a),90+i*13,i).toDataURL();f.innerHTML=`<i class="ph" style="background-image:url(${lo})"></i><i class="hi" role="img" aria-label="Landscape ${i+1}"></i><figcaption>Frame ${String(i+1).padStart(2,'0')}</figcaption>`;f.dataset.seed=90+i*13;f.dataset.w=w;f.dataset.h=h;f.dataset.p=i;ms.appendChild(f);T.push(f)}
function load(f,d){setTimeout(()=>{const hi=$('.hi',f);if(!hi.style.backgroundImage)hi.style.backgroundImage=`url(${sceneURL(+f.dataset.w,+f.dataset.h,+f.dataset.seed,+f.dataset.p)})`;requestAnimationFrame(()=>f.classList.add('ld'))},d)}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);load(e.target,RM?0:300+T.indexOf(e.target)%3*180+Math.random()*400)}}),{rootMargin:'100px'});T.forEach(f=>io.observe(f));
demo(()=>{T.forEach(f=>f.classList.remove('ld'));T.forEach((f,i)=>load(f,500+i*140))},9000);
''' + AUTOSCROLL, center=False)

M("media-instant-print-table", "Instant Print Table Scatter",
  "Instant-photo prints lie scattered across a desk at loose angles; drag any print around, click to lift it to the top with a straightened tilt, or shuffle to toss them all into a new pile.",
  ["media", "photos", "drag", "scatter", "physics"],
  [("COUNT (7)", "number of prints"), ("tilt range (±16deg)", "scatter rotation"), ("lift scale (1.08)", "size of a lifted print")],
  ".tb{position:fixed;inset:0;overflow:hidden;background:radial-gradient(circle at 50% 40%,#5b4634,#2a1f17 75%)}"
  ".pr{position:absolute;left:0;top:0;width:170px;padding:10px 10px 36px;background:#fbf8f1;border-radius:4px;box-shadow:0 14px 26px -10px #000a,0 2px 4px #0005;cursor:grab;touch-action:none;transition:transform .7s cubic-bezier(.3,1.2,.4,1),box-shadow .3s;will-change:transform;border:0;text-align:center}"
  ".pr.dr{transition:box-shadow .3s;cursor:grabbing;box-shadow:0 30px 40px -14px #000c}.pr i{display:block;width:100%;aspect-ratio:1;background-size:cover;filter:saturate(.9) contrast(1.05) sepia(.08)}.pr span{position:absolute;left:0;right:0;bottom:9px;font:italic 15px " + SERIF + ";color:#4a3b2a}"
  ".sh{position:fixed;right:16px;bottom:16px;z-index:99;border:0;border-radius:99px;padding:10px 16px;background:#fbf8f1;color:#2a1f17;font-weight:600}",
  '<div class="tb" id="tb"></div><button class="sh" id="sh">Shuffle prints</button>',
  r'''const tb=$('#tb');const NAMES=['Pier, July','Night swim','Ridge walk','Picnic','Ferry deck','Last light','Campfire'];let z=10;
const P=NAMES.map((n,i)=>{const b=document.createElement('button');b.className='pr';b.setAttribute('aria-label','Print: '+n);b.innerHTML=`<i style="background-image:url(${sceneURL(300,300,140+i*11,i)})"></i><span>${n}</span>`;tb.appendChild(b);return{b,x:0,y:0,r:0,s:1}});
function place(p){p.b.style.transform=`translate(${p.x}px,${p.y}px) rotate(${p.r}deg) scale(${p.s})`}
function scatter(){P.forEach(p=>{p.x=40+Math.random()*Math.max(60,innerWidth-260);p.y=30+Math.random()*Math.max(60,innerHeight-300);p.r=(Math.random()-.5)*32;p.s=1;p.b.style.zIndex=++z;place(p)})}
function lift(p){P.forEach(q=>{if(q.s!==1){q.s=1;place(q)}});p.b.style.zIndex=++z;p.r=(Math.random()-.5)*4;p.s=1.08;place(p)}
P.forEach(p=>{let d=null;p.b.addEventListener('pointerdown',e=>{d={x:e.clientX-p.x,y:e.clientY-p.y,m:0};p.b.setPointerCapture(e.pointerId);p.b.classList.add('dr');p.b.style.zIndex=++z});
 p.b.addEventListener('pointermove',e=>{if(!d)return;d.m++;p.x=e.clientX-d.x;p.y=e.clientY-d.y;place(p)});p.b.addEventListener('pointerup',()=>{if(d&&d.m<3)lift(p);d=null;p.b.classList.remove('dr')});p.b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();lift(p)}})});
$('#sh').onclick=scatter;if(RM)P.forEach(p=>p.b.style.transition='none');scatter();let k=0;demo(()=>{k++%4===3?scatter():lift(P[Math.floor(Math.random()*P.length)])},1600);''', center=False)

M("media-duotone-gallery", "Duotone Hover Gallery",
  "A row of pictures rendered in a two-ink duotone through SVG colour matrices; hovering or focusing one floods it back to full colour while its neighbours dim, and the ink pair can be switched.",
  ["media", "duotone", "svg-filter", "hover", "gallery"],
  [("INKS", "shadow and highlight colours per preset"), ("feColorMatrix", "duotone mapping"), ("fade .6s", "colour flood timing")],
  ".dg{display:grid;grid-template-columns:repeat(4,minmax(0,160px));gap:10px}@media (max-width:620px){.dg{grid-template-columns:repeat(2,minmax(0,1fr))}}"
  ".it{position:relative;aspect-ratio:3/4;border-radius:14px;overflow:hidden;border:0;padding:0;background:#111;transition:transform .5s cubic-bezier(.3,1.3,.4,1),opacity .5s}.it img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.it .du{filter:url(#duo)}.it .co{opacity:0;transition:opacity .6s}"
  ".dg:hover .it:not(:hover),.dg.dm .it:not(.hot){opacity:.55}.it:hover,.it:focus-visible,.it.hot{transform:translateY(-6px)}.it:hover .co,.it:focus-visible .co,.it.hot .co{opacity:1}"
  ".ik{display:flex;gap:8px;justify-content:center;margin-top:18px}.ik button{width:56px;height:28px;border-radius:99px;border:2px solid transparent;background:linear-gradient(90deg,var(--a) 50%,var(--b) 50%)}.ik button[aria-pressed=true]{border-color:#fff}",
  '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="duo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 1 0"/><feComponentTransfer><feFuncR id="fr" type="table" tableValues="0.1 1"/><feFuncG id="fg" type="table" tableValues="0.1 0.8"/><feFuncB id="fb" type="table" tableValues="0.4 0.6"/></feComponentTransfer></filter></svg>'
  '<div><div class="dg" id="dg"></div><div class="ik" id="ik" role="group" aria-label="Ink colours"></div></div>',
  r'''const dg=$('#dg'),ik=$('#ik');const INKS=[['#1b1446','#ff8a6b'],['#0b2b26','#ffe08a'],['#2a0f2e','#7fe0ff'],['#111111','#f2efe6']];const NAMES=['Rose dusk','Tide','Ember','Pine'];
NAMES.forEach((n,i)=>{const u=sceneURL(480,640,200+i*9,i+1);const b=document.createElement('button');b.className='it';b.setAttribute('aria-label',n);b.innerHTML=`<img class="du" src="${u}" alt=""><img class="co" src="${u}" alt="">`;dg.appendChild(b)});
const hex=h=>[1,3,5].map(i=>(parseInt(h.slice(i,i+2),16)/255).toFixed(3));
function ink(i){const [a,b]=INKS[i].map(hex);$('#fr').setAttribute('tableValues',a[0]+' '+b[0]);$('#fg').setAttribute('tableValues',a[1]+' '+b[1]);$('#fb').setAttribute('tableValues',a[2]+' '+b[2]);$$('button',ik).forEach((x,k)=>x.setAttribute('aria-pressed',k===i))}
INKS.forEach(([a,b],i)=>{const x=document.createElement('button');x.style.setProperty('--a',a);x.style.setProperty('--b',b);x.setAttribute('aria-label','Ink pair '+(i+1));x.onclick=()=>ink(i);ik.appendChild(x)});ink(0);
const I=$$('.it',dg);let k=0;demo(()=>{dg.classList.add('dm');I.forEach(x=>x.classList.remove('hot'));I[k%I.length].classList.add('hot');if(k%I.length===I.length-1)ink((k/I.length+1|0)%INKS.length);k++},1300);_stop.push(()=>{dg.classList.remove('dm');I.forEach(x=>x.classList.remove('hot'))});''')

M("media-filmstrip-scrub", "Filmstrip Hover Scrub",
  "A video thumbnail you scrub by moving across it: a time-lapse of the sun crossing a valley plays frame by frame under the pointer, with a filmstrip and progress bar that track the current frame.",
  ["media", "thumbnail", "scrub", "time-lapse", "canvas"],
  [("FRAMES (16)", "number of generated frames"), ("strip", "filmstrip thumbnails below"), ("keyboard", "arrow keys step one frame")],
  ".cd{width:min(92vw,520px)}.th{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;cursor:ew-resize;touch-action:none;box-shadow:0 30px 60px -30px #000}.th canvas{width:100%;height:100%;display:block}.th:focus-visible{outline:3px solid #8ab4ff}"
  ".th .pb{position:absolute;left:0;bottom:0;height:3px;background:#ffcf5c;transition:width .08s}.th .tc{position:absolute;right:10px;top:10px;padding:4px 8px;border-radius:6px;background:#000a;font:600 11px " + MONO + "}"
  ".fs{display:grid;grid-auto-flow:column;gap:3px;margin-top:10px;padding:5px;border-radius:10px;background:#15171f}.fs canvas{width:100%;aspect-ratio:16/9;border-radius:3px;opacity:.45;transition:opacity .2s,transform .2s}.fs canvas.on{opacity:1;transform:translateY(-2px);outline:2px solid #ffcf5c}"
  ".mt{display:flex;justify-content:space-between;margin-top:10px;font-size:13px;color:#a3abc2}.mt b{color:#eef0f6}",
  '<div class="cd"><div class="th" id="th" tabindex="0" role="slider" aria-label="Scrub time-lapse" aria-valuemin="1" aria-valuemax="16" aria-valuenow="1"><canvas id="cv" aria-hidden="true"></canvas><i class="pb" id="pb"></i><span class="tc" id="tc">05:00</span></div><div class="fs" id="fs" aria-hidden="true"></div><div class="mt"><b>Valley, dawn to dusk</b><span>Time-lapse &middot; 0:42</span></div></div>',
  r'''const th=$('#th'),cv=$('#cv'),g=cv.getContext('2d'),fs=$('#fs');const FRAMES=16,W=640,H=360;cv.width=W;cv.height=H;
function frame(i){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),k=i/(FRAMES-1),day=Math.sin(k*Math.PI);
 const sky=x.createLinearGradient(0,0,0,H);sky.addColorStop(0,mixc('#0b1030','#3b8cff',day));sky.addColorStop(.7,mixc('#ff7a59','#bfe6ff',day));sky.addColorStop(1,mixc('#ffb36b','#f4f9ff',day));x.fillStyle=sky;x.fillRect(0,0,W,H);
 const sx=W*(.08+k*.84),sy=H*(.8-day*.62);const sg=x.createRadialGradient(sx,sy,0,sx,sy,90);sg.addColorStop(0,'rgba(255,240,200,.9)');sg.addColorStop(1,'rgba(255,240,200,0)');x.fillStyle=sg;x.fillRect(0,0,W,H);x.fillStyle='#fff6dd';x.beginPath();x.arc(sx,sy,22,0,7);x.fill();
 [['#2c3a5a','#5b8a5a',.55,60,3],['#1e2840','#3d6b46',.68,46,5],['#121a2c','#244a33',.8,30,8]].forEach(([n,d,b,a,f])=>{x.fillStyle=mixc(n,d,day);x.beginPath();x.moveTo(0,H);for(let px=0;px<=W;px+=8)x.lineTo(px,H*b-Math.abs(Math.sin(px/W*f+b*9))*a);x.lineTo(W,H);x.fill()});return c}
const F=Array.from({length:FRAMES},(_,i)=>frame(i));F.forEach((f,i)=>{if(i%2)return;const t=document.createElement('canvas');t.width=96;t.height=54;t.getContext('2d').drawImage(f,0,0,96,54);t.dataset.i=i;fs.appendChild(t)});let cur=-1;
function show(i){i=clamp(Math.round(i),0,FRAMES-1);if(i===cur)return;cur=i;g.drawImage(F[i],0,0);$('#pb').style.width=(i/(FRAMES-1)*100)+'%';const m=300+i*56;$('#tc').textContent=String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0');th.setAttribute('aria-valuenow',i+1);$$('canvas',fs).forEach(t=>t.classList.toggle('on',Math.abs(+t.dataset.i-i)<=1&&+t.dataset.i<=i))}
th.addEventListener('pointermove',e=>{const r=th.getBoundingClientRect();show((e.clientX-r.left)/r.width*(FRAMES-1))});th.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});show(0);
let t=0;(function dm(){if(!LIVE)return;t+=RM?.02:.006;show((Math.sin(t*2-Math.PI/2)*.5+.5)*(FRAMES-1));requestAnimationFrame(dm)})();''')

M("media-layered-depth", "Layered Depth Photo",
  "A landscape built from separate SVG planes, sky, sun, three ridges, mist and a foreground pine, that shift against each other with the pointer, so the still picture opens up with real depth.",
  ["media", "parallax", "svg", "depth", "pointer"],
  [("depth per layer", "data-d multiplier, 0 to 1"), ("RANGE (28px)", "maximum travel of the nearest layer"), ("spring 0.06", "follow smoothness")],
  ".pf{position:relative;width:min(94vw,720px);aspect-ratio:16/10;border-radius:22px;overflow:hidden;box-shadow:0 40px 80px -40px #000;background:linear-gradient(#ffb48a,#ffd9a8 55%,#ffe9c9)}.pf svg{position:absolute;left:-5%;top:-5%;width:110%;height:110%;will-change:transform}"
  ".pf .mist{position:absolute;inset:0;background:linear-gradient(transparent 50%,#fff2df99 70%,transparent 85%);mix-blend-mode:screen;animation:ms 14s ease-in-out infinite alternate}@keyframes ms{to{transform:translateX(-6%)}}"
  ".cp{position:absolute;left:20px;bottom:16px;color:#fff;font:600 14px " + SANS + ";letter-spacing:.06em;text-shadow:0 2px 10px #0008}",
  '<div class="pf" id="pf" role="img" aria-label="Layered mountain landscape at sunset">'
  '<svg data-d="0.1" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="640" cy="230" r="70" fill="#fff3d6"/><circle cx="640" cy="230" r="120" fill="#fff3d6" opacity=".25"/></svg>'
  '<svg data-d="0.25" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 400 L120 300 L210 350 L330 240 L450 330 L560 260 L700 340 L820 270 L1000 360 V625 H0Z" fill="#d9849a"/></svg>'
  '<div class="mist"></div>'
  '<svg data-d="0.5" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 460 L150 370 L260 430 L400 340 L520 420 L660 360 L800 440 L1000 380 V625 H0Z" fill="#9b5a83"/></svg>'
  '<svg data-d="0.75" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 520 L180 450 L320 500 L470 430 L640 510 L780 460 L1000 520 V625 H0Z" fill="#5a3466"/></svg>'
  '<svg data-d="1" viewBox="0 0 1000 625" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path d="M0 590 Q250 540 500 580 T1000 570 V625 H0Z" fill="#2a1638"/><path d="M110 600 L150 380 L190 600Z M125 480 L150 420 L175 480Z" fill="#1c0e27"/><path d="M860 610 L890 450 L920 610Z" fill="#1c0e27"/></svg>'
  '<span class="cp">Rose Valley &middot; 18:42</span></div>',
  r'''const pf=$('#pf'),L=$$('svg',pf).map(s=>({s,d:+s.dataset.d}));const RANGE=28;let tx=0,ty=0,x=0,y=0,t=0;
pf.addEventListener('pointermove',e=>{const r=pf.getBoundingClientRect();tx=(e.clientX-r.left)/r.width-.5;ty=(e.clientY-r.top)/r.height-.5});pf.addEventListener('pointerleave',()=>{tx=ty=0});
function loop(){if(LIVE){t+=.01;tx=Math.sin(t)*.45;ty=Math.sin(t*1.4)*.25}x=lerp(x,tx,.06);y=lerp(y,ty,.06);L.forEach(l=>l.s.style.transform=`translate(${(-x*RANGE*2*l.d).toFixed(2)}px,${(-y*RANGE*l.d).toFixed(2)}px)`);requestAnimationFrame(loop)}if(!RM)loop();''')

M("media-crop-frame", "Crop Frame Tool",
  "An image cropper with a draggable frame, corner handles, a rule-of-thirds grid that fades in while you adjust, a dimmed surround, and aspect presets that animate the frame to the new shape.",
  ["media", "crop", "editor", "drag", "tool"],
  [("ASPECTS", "preset ratios: free, 1:1, 4:5, 16:9"), ("MIN (60px)", "smallest crop size"), ("animate .45s", "preset transition")],
  ".ed{width:min(94vw,640px)}.cw{position:relative;aspect-ratio:16/10;border-radius:14px;overflow:hidden;touch-action:none;user-select:none}.cw canvas{width:100%;height:100%;display:block}"
  ".fr{position:absolute;box-shadow:0 0 0 9999px #000a;outline:1.5px solid #fff;cursor:move}.fr.anim{transition:left .45s cubic-bezier(.3,1,.3,1),top .45s cubic-bezier(.3,1,.3,1),width .45s cubic-bezier(.3,1,.3,1),height .45s cubic-bezier(.3,1,.3,1)}"
  ".fr .gd{position:absolute;inset:0;opacity:0;transition:opacity .3s;background:linear-gradient(90deg,transparent calc(33.33% - .5px),#fff8 0 calc(33.33% + .5px),transparent 0 calc(66.66% - .5px),#fff8 0 calc(66.66% + .5px),transparent 0),linear-gradient(transparent calc(33.33% - .5px),#fff8 0 calc(33.33% + .5px),transparent 0 calc(66.66% - .5px),#fff8 0 calc(66.66% + .5px),transparent 0)}.fr.act .gd{opacity:1}"
  ".fr b{position:absolute;width:18px;height:18px;border:3px solid #fff}.fr b.nw{left:-3px;top:-3px;border-width:3px 0 0 3px;cursor:nwse-resize}.fr b.ne{right:-3px;top:-3px;border-width:3px 3px 0 0;cursor:nesw-resize}.fr b.sw{left:-3px;bottom:-3px;border-width:0 0 3px 3px;cursor:nesw-resize}.fr b.se{right:-3px;bottom:-3px;border-width:0 3px 3px 0;cursor:nwse-resize}"
  ".tl{display:flex;gap:6px;margin-top:12px;align-items:center}.tl button{border:0;border-radius:10px;padding:8px 12px;background:#1c2030;color:#cfd6ea;font-size:13px}.tl button[aria-pressed=true]{background:#eef0f6;color:#111}.tl span{margin-left:auto;font:500 12px " + MONO + ";color:#8d95ad}",
  '<div class="ed"><div class="cw" id="cw"><canvas id="cv" aria-hidden="true"></canvas><div class="fr" id="fr" tabindex="0" role="group" aria-label="Crop area, arrow keys move it"><i class="gd"></i><b class="nw" data-h="nw"></b><b class="ne" data-h="ne"></b><b class="sw" data-h="sw"></b><b class="se" data-h="se"></b></div></div>'
  '<div class="tl" id="tl" role="group" aria-label="Aspect ratio"></div><p class="sr" id="lv" aria-live="polite"></p></div>',
  r'''const cw=$('#cw'),fr=$('#fr'),cv=$('#cv'),tl=$('#tl');cv.width=1280;cv.height=800;cv.getContext('2d').drawImage(scene(1280,800,77,0),0,0);
const ASPECTS=[['Free',0],['1:1',1],['4:5',.8],['16:9',16/9]];const MIN=60;let R={x:.15,y:.15,w:.7,h:.7},asp=0,act=null;
function px(){const b=cw.getBoundingClientRect();return{W:b.width,H:b.height,b}}
function apply(){const {W,H}=px();Object.assign(fr.style,{left:R.x*W+'px',top:R.y*H+'px',width:R.w*W+'px',height:R.h*H+'px'});const s=tl.querySelector('span');if(s)s.textContent=Math.round(R.w*1280)+' x '+Math.round(R.h*800)}
function fit(a,anim){const {W,H}=px();if(a){let w=R.w*W,h=w/a;if(h>H*.9){h=H*.9;w=h*a}if(w>W*.9){w=W*.9;h=w/a}const cx=(R.x+R.w/2)*W,cy=(R.y+R.h/2)*H;R={x:clamp(cx-w/2,0,W-w)/W,y:clamp(cy-h/2,0,H-h)/H,w:w/W,h:h/H}}fr.classList.toggle('anim',!!anim&&!RM);apply();setTimeout(()=>fr.classList.remove('anim'),480)}
ASPECTS.forEach(([n,a],i)=>{const b=document.createElement('button');b.textContent=n;b.setAttribute('aria-pressed',i===0);b.onclick=()=>{asp=a;$$('button',tl).forEach((x,k)=>x.setAttribute('aria-pressed',k===i));fit(a,true);$('#lv').textContent='Aspect '+n};tl.appendChild(b)});tl.insertAdjacentHTML('beforeend','<span></span>');
cw.addEventListener('pointerdown',e=>{const h=e.target.dataset&&e.target.dataset.h;if(!(h||e.target===fr||e.target.classList.contains('gd')))return;act={h:h||'move',sx:e.clientX,sy:e.clientY,r:{...R}};cw.setPointerCapture(e.pointerId);fr.classList.add('act')});
cw.addEventListener('pointermove',e=>{if(!act)return;const {W,H}=px(),dx=(e.clientX-act.sx)/W,dy=(e.clientY-act.sy)/H,o=act.r;let r={...o};
 if(act.h==='move'){r.x=clamp(o.x+dx,0,1-o.w);r.y=clamp(o.y+dy,0,1-o.h)}else{const L=act.h.includes('w'),T=act.h.includes('n');let w=clamp(o.w+(L?-dx:dx),MIN/W,L?o.x+o.w:1-o.x),h=clamp(o.h+(T?-dy:dy),MIN/H,T?o.y+o.h:1-o.y);if(asp){h=w*W/asp/H;if(T?h>o.y+o.h:h>1-o.y){h=T?o.y+o.h:1-o.y;w=h*H*asp/W}}r.w=w;r.h=h;r.x=L?o.x+o.w-w:o.x;r.y=T?o.y+o.h-h:o.y}R=r;apply()});
cw.addEventListener('pointerup',()=>{act=null;fr.classList.remove('act')});fr.addEventListener('keydown',e=>{const s=.02;if(e.key==='ArrowLeft')R.x=clamp(R.x-s,0,1-R.w);if(e.key==='ArrowRight')R.x=clamp(R.x+s,0,1-R.w);if(e.key==='ArrowUp')R.y=clamp(R.y-s,0,1-R.h);if(e.key==='ArrowDown')R.y=clamp(R.y+s,0,1-R.h);apply()});
addEventListener('resize',apply);apply();let k=0;demo(()=>{const B=$$('button',tl);B[++k%B.length].click();fr.classList.add('act');later(()=>fr.classList.remove('act'),900)},1800);''')

# ============================================================================ CHARTS & DATA
# All data is invented sample data. Every chart animates in, respects reduced motion,
# exposes a text summary for screen readers and keeps redrawing with fresh numbers.
CBG = "#0b0d14"
CCARD = (".cc{width:min(94vw,680px);padding:22px;border-radius:22px;background:#11141d;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000}"
         ".cc header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.cc h2{margin:0;font-size:17px}.cc header span{font-size:12px;color:#8d95ad}")
EASE = r'''const ease=k=>1-Math.pow(1-k,3);function tween(dur,f){return new Promise(r=>{if(RM){f(1);r();return}const t0=performance.now();(function st(n){const k=Math.min(1,(n-t0)/dur);f(ease(k));k<1?requestAnimationFrame(st):r()})(t0);setTimeout(()=>{f(1);r()},dur+150)})}
'''


def C(slug, name, summary, tags, params, style, html, js, bg=CBG, fg="#eef0f6"):
    D(slug, name, CHART, summary, tags, params, CCARD + style, html, EASE + js, bg=bg, fg=fg)


RACE = [("Port Ellis", "#7c9cff"), ("Marrowvale", "#ff8fb1"), ("Kestrel Bay", "#ffc26b"), ("Underhill", "#62e3b5"), ("Saltmere", "#b38cff"), ("Brightwater", "#7fe0ff"), ("Ashby Cross", "#ff9a5a")]
C("chart-bar-race", "Bar Chart Race",
  "Horizontal bars for seven fictional towns grow year by year and overtake each other, sliding smoothly into their new rank while values count up and a large year label ticks behind them.",
  ["chart", "bar-race", "ranking", "animation", "data"],
  [("RACE", "series names and colours"), ("STEP (1400ms)", "time per year"), ("TOP (6)", "bars shown at once")],
  ".rc{position:relative;height:300px}.br{position:absolute;left:0;right:0;height:38px;display:flex;align-items:center;transition:transform .9s cubic-bezier(.4,0,.2,1),opacity .6s}"
  ".br .lb{width:110px;flex:none;font-size:13px;color:#cfd6ea;text-align:right;padding-right:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.br .tr{flex:1;position:relative;height:28px}.br i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,var(--c),color-mix(in srgb,var(--c) 70%,#fff));transition:width .9s cubic-bezier(.4,0,.2,1)}"
  ".br b{position:absolute;top:5px;font:600 13px " + MONO + ";color:#eef0f6;transition:left .9s cubic-bezier(.4,0,.2,1);padding-left:8px}.yr{position:absolute;right:6px;bottom:0;font:800 64px/1 " + SANS + ";color:#ffffff10;letter-spacing:-.04em}",
  '<div class="cc"><header><h2>Population by town</h2><span>Thousands, sample data</span></header><div class="rc" id="rc"><span class="yr" id="yr" aria-hidden="true"></span></div><p class="sr" id="sm" aria-live="polite"></p></div>',
  r'''const RACE=''' + json.dumps(RACE) + r''',rc=$('#rc'),yr=$('#yr');const STEP=1400,TOP=6;let year=1990,V=RACE.map(()=>20+Math.random()*30),shown=V.slice();
const B=RACE.map(([n,c])=>{const e=document.createElement('div');e.className='br';e.style.setProperty('--c',c);e.innerHTML=`<span class="lb">${n}</span><span class="tr"><i></i><b></b></span>`;rc.appendChild(e);return e});
function draw(){const ord=V.map((v,i)=>[v,i]).sort((a,b)=>b[0]-a[0]);const mx=ord[0][0];ord.forEach(([v,i],r)=>{const e=B[i];e.style.transform=`translateY(${r*44}px)`;e.style.opacity=r<TOP?1:0;const w=v/mx*80;$('i',e).style.width=w+'%';$('b',e).style.left=w+'%'});yr.textContent=year;
 const from=shown.slice();tween(900,k=>{shown=from.map((f,i)=>lerp(f,V[i],k));B.forEach((e,i)=>$('b',e).textContent=shown[i].toFixed(0))});$('#sm').textContent=year+': '+ord.slice(0,3).map(([v,i])=>RACE[i][0]+' '+v.toFixed(0)).join(', ')}
function step(){year=year>=2030?1990:year+5;if(year===1990)V=RACE.map(()=>20+Math.random()*30);else V=V.map(v=>v*(1+(Math.random()*.45-.05)));draw()}
if(RM)B.forEach(e=>{e.style.transition='none';$('i',e).style.transition='none'});draw();demo(step,STEP);''')

DON = [("Direct", 38, "#7c9cff"), ("Search", 27, "#62e3b5"), ("Social", 18, "#ff8fb1"), ("Referral", 11, "#ffc26b"), ("Email", 6, "#b38cff")]
C("chart-donut-draw", "Donut Draw Chart",
  "A donut chart whose segments draw themselves around the ring one after another; hover, focus or tap a slice or its legend row and it eases outward while the centre shows its share.",
  ["chart", "donut", "svg", "legend", "interactive"],
  [("DON", "label, value and colour per slice"), ("GAP (2deg)", "space between slices"), ("pop (8px)", "how far the active slice moves out")],
  ".dw{display:flex;gap:26px;align-items:center;flex-wrap:wrap;justify-content:center}.dw svg{width:230px;height:230px;overflow:visible}.dw path{fill:none;stroke-width:30;stroke-linecap:butt;transition:transform .35s cubic-bezier(.3,1.4,.4,1),opacity .3s;cursor:pointer;outline:0}"
  ".dw svg.hv path:not(.on){opacity:.35}.ctr{font:700 34px " + SANS + ";fill:#eef0f6;text-anchor:middle}.ctl{font:500 12px " + SANS + ";fill:#8d95ad;text-anchor:middle}"
  ".lg{list-style:none;margin:0;padding:0;display:grid;gap:6px;min-width:180px}.lg li button{display:flex;width:100%;align-items:center;gap:10px;padding:8px 10px;border:0;border-radius:10px;background:none;text-align:left;font-size:13px;color:#cfd6ea}.lg li button:hover,.lg li button.on{background:#ffffff0d}.lg i{width:10px;height:10px;border-radius:3px;background:var(--c)}.lg b{margin-left:auto;font:600 13px " + MONO + "}",
  '<div class="cc"><header><h2>Traffic sources</h2><span>Last 30 days</span></header><div class="dw"><svg id="sv" viewBox="-120 -120 240 240" role="img" aria-labelledby="dsum"><title id="dsum">Traffic share by source</title><g id="sg"></g><text class="ctr" id="cv" y="6">100%</text><text class="ctl" id="cl" y="26">All sources</text></svg><ul class="lg" id="lg"></ul></div></div>',
  r'''const DON=''' + json.dumps(DON) + r''',sg=$('#sg'),sv=$('#sv'),lg=$('#lg');const GAP=2,R=90,TOT=DON.reduce((s,d)=>s+d[1],0);const NS='http://www.w3.org/2000/svg';
const arc=(a0,a1)=>{const p=a=>[Math.cos((a-90)*Math.PI/180)*R,Math.sin((a-90)*Math.PI/180)*R];const [x0,y0]=p(a0),[x1,y1]=p(a1);return `M${x0.toFixed(2)} ${y0.toFixed(2)} A${R} ${R} 0 ${a1-a0>180?1:0} 1 ${x1.toFixed(2)} ${y1.toFixed(2)}`};
let a=0;const S=DON.map(([n,v,c],i)=>{const sp=v/TOT*360,a0=a+GAP/2,a1=a+sp-GAP/2,mid=(a0+a1)/2;a+=sp;const p=document.createElementNS(NS,'path');p.setAttribute('d',arc(a0,a1));p.setAttribute('stroke',c);p.setAttribute('tabindex','0');p.setAttribute('role','img');p.setAttribute('aria-label',`${n}: ${v}%`);sg.appendChild(p);
 const li=document.createElement('li');li.innerHTML=`<button style="--c:${c}"><i></i>${n}<b>${v}%</b></button>`;lg.appendChild(li);const bt=$('button',li);const m=(mid-90)*Math.PI/180;return{p,bt,n,v,dx:Math.cos(m)*8,dy:Math.sin(m)*8,len:sp/360*2*Math.PI*R}});
function on(i){sv.classList.toggle('hv',i>=0);S.forEach((s,k)=>{const o=k===i;s.p.classList.toggle('on',o);s.bt.classList.toggle('on',o);s.p.style.transform=o?`translate(${s.dx}px,${s.dy}px)`:''});$('#cv').textContent=i>=0?S[i].v+'%':'100%';$('#cl').textContent=i>=0?S[i].n:'All sources'}
S.forEach((s,i)=>{[s.p,s.bt].forEach(el=>{el.addEventListener('mouseenter',()=>on(i));el.addEventListener('focus',()=>on(i));el.addEventListener('mouseleave',()=>on(-1));el.addEventListener('blur',()=>on(-1));el.addEventListener('click',()=>on(i))})});
async function drawIn(){on(-1);S.forEach(s=>{s.p.style.strokeDasharray=s.len+' '+(s.len+10);s.p.style.strokeDashoffset=s.len});for(const s of S){await tween(380,k=>{s.p.style.strokeDashoffset=s.len*(1-k)})}}
drawIn();let k=0;demo(()=>{const s=k++%(S.length+2);if(s<S.length)on(s);else if(s===S.length)on(-1);else drawIn()},1300);''')

C("chart-line-crosshair", "Gradient Line Chart with Crosshair",
  "A smooth line chart that draws itself left to right over a fading gradient fill, with a crosshair that snaps to the nearest point and a tooltip card that glides along with it.",
  ["chart", "line", "crosshair", "tooltip", "svg"],
  [("N (24)", "data points"), ("curve", "Catmull-Rom smoothing tension"), ("tooltip format", "label and value text")],
  ".lc{position:relative;height:280px}.lc svg{width:100%;height:100%;overflow:visible;touch-action:none}.lc .ln{fill:none;stroke:url(#lg2);stroke-width:2.6;stroke-linecap:round}.lc .ar{fill:url(#fa)}.lc .gx line{stroke:#ffffff10}.lc .gx text{fill:#6a7390;font:11px " + SANS + "}"
  ".lc .ch{opacity:0;transition:opacity .2s}.lc .ch.on{opacity:1}.lc .ch line{stroke:#ffffff55;stroke-dasharray:3 4}.lc .ch circle{fill:#0b0d14;stroke:#9b8cff;stroke-width:3}"
  ".tp{position:absolute;top:0;left:0;padding:8px 12px;border-radius:10px;background:#1b2030;box-shadow:0 10px 24px -10px #000;font-size:12px;pointer-events:none;opacity:0;transition:opacity .2s,transform .15s cubic-bezier(.3,1,.4,1);white-space:nowrap}.tp.on{opacity:1}.tp b{display:block;font:700 15px " + MONO + "}.tp span{color:#8d95ad}",
  '<div class="cc"><header><h2>Weekly active users</h2><span id="tot">sample data</span></header><div class="lc" id="lc"><svg id="sv" role="img" aria-label="Line chart of weekly active users over 24 weeks"><defs><linearGradient id="lg2" x1="0" x2="1"><stop offset="0" stop-color="#62e3b5"/><stop offset="1" stop-color="#9b8cff"/></linearGradient><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9b8cff" stop-opacity=".35"/><stop offset="1" stop-color="#9b8cff" stop-opacity="0"/></linearGradient><clipPath id="cp"><rect id="cr" x="0" y="-20" width="0" height="400"/></clipPath></defs><g class="gx" id="gx"></g><g clip-path="url(#cp)"><path class="ar" id="ar"/><path class="ln" id="ln"/></g><g class="ch" id="ch"><line id="cl" y1="0"/><circle id="cc" r="6"/></g></svg><div class="tp" id="tp"><span id="tl"></span><b id="tv"></b></div></div></div>',
  r'''const lc=$('#lc'),sv=$('#sv');const N=24,PAD={l:36,r:10,t:10,b:24};let D=[],W,H,X,Y,mx;
function gen(){let v=1200;D=Array.from({length:N},()=>v=Math.max(300,v+(Math.random()-.35)*320))}
function path(P){let d=`M${P[0][0]} ${P[0][1]}`;for(let i=0;i<P.length-1;i++){const p0=P[i-1]||P[i],p1=P[i],p2=P[i+1],p3=P[i+2]||p2;d+=` C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}return d}
function layout(){const r=lc.getBoundingClientRect();W=Math.max(200,r.width);H=Math.max(160,r.height);mx=Math.max(...D)*1.15;X=i=>PAD.l+i/(N-1)*(W-PAD.l-PAD.r);Y=v=>PAD.t+(1-v/mx)*(H-PAD.t-PAD.b);
 const P=D.map((v,i)=>[X(i),Y(v)]);const d=path(P);$('#ln').setAttribute('d',d);$('#ar').setAttribute('d',d+` L${X(N-1)} ${H-PAD.b} L${X(0)} ${H-PAD.b}Z`);
 $('#gx').innerHTML=[0,.25,.5,.75,1].map(k=>{const y=Y(mx*k);return `<line x1="${PAD.l}" x2="${W-PAD.r}" y1="${y}" y2="${y}"/><text x="0" y="${y+4}">${Math.round(mx*k/100)/10}k</text>`}).join('')+[0,6,12,18,23].map(i=>`<text x="${X(i)-8}" y="${H-6}">W${i+1}</text>`).join('');$('#cl').setAttribute('y2',H-PAD.b);$('#tot').textContent='Peak '+Math.round(Math.max(...D)).toLocaleString('en-US')}
function hover(i){if(i<0){$('#ch').classList.remove('on');$('#tp').classList.remove('on');return}const x=X(i),y=Y(D[i]);$('#ch').classList.add('on');$('#cl').setAttribute('x1',x);$('#cl').setAttribute('x2',x);$('#cc').setAttribute('cx',x);$('#cc').setAttribute('cy',y);const tp=$('#tp');$('#tl').textContent='Week '+(i+1);$('#tv').textContent=Math.round(D[i]).toLocaleString('en-US');tp.classList.add('on');tp.style.transform=`translate(${clamp(x-50,0,W-110)}px,${Math.max(0,y-64)}px)`}
sv.addEventListener('pointermove',e=>{const r=sv.getBoundingClientRect();hover(clamp(Math.round((e.clientX-r.left-PAD.l)/(W-PAD.l-PAD.r)*(N-1)),0,N-1))});sv.addEventListener('pointerleave',()=>hover(-1));
async function draw(){gen();layout();hover(-1);await tween(1400,k=>$('#cr').setAttribute('width',k*(W+20)))}
addEventListener('resize',()=>{layout();$('#cr').setAttribute('width',W+20)});draw();
let i=0,ph=0;demo(()=>{ph++;if(ph%30===0){draw();i=0;return}if(ph%30>4){hover(i);i=(i+1)%N}},160);''')

STK = [("Product", "#7c9cff"), ("Services", "#62e3b5"), ("Licensing", "#ffc26b")]
C("chart-stacked-columns", "Stacked Column Chart",
  "Quarterly stacked columns rise segment by segment from the baseline; toggling a series in the legend collapses or restores its layer and every column re-stacks smoothly around the change.",
  ["chart", "stacked-bar", "legend", "toggle", "svg"],
  [("STK", "series names and colours"), ("Q (8)", "number of columns"), ("stagger (40ms)", "delay between columns")],
  ".sk{height:260px;display:flex;align-items:flex-end;gap:10px;padding:0 4px;border-bottom:1px solid #ffffff14;position:relative}.col{flex:1;display:flex;flex-direction:column-reverse;height:100%;position:relative}.col .sg{width:100%;background:var(--c);transition:height .7s cubic-bezier(.3,1,.3,1);transition-delay:var(--d)}.col .sg:first-child{border-radius:0 0 4px 4px}.col .sg.top{border-radius:6px 6px 0 0}"
  ".col span{position:absolute;bottom:-22px;left:0;right:0;text-align:center;font-size:11px;color:#6a7390}.col b{position:absolute;left:0;right:0;text-align:center;font:600 11px " + MONO + ";color:#cfd6ea;transition:bottom .7s cubic-bezier(.3,1,.3,1);transition-delay:var(--d)}"
  ".lg{display:flex;gap:8px;margin-top:34px;flex-wrap:wrap}.lg button{display:flex;align-items:center;gap:8px;border:0;border-radius:99px;padding:7px 12px;background:#ffffff0a;color:#cfd6ea;font-size:12px}.lg button i{width:10px;height:10px;border-radius:3px;background:var(--c);transition:transform .3s}.lg button[aria-pressed=false]{opacity:.45}.lg button[aria-pressed=false] i{transform:scale(.5)}",
  '<div class="cc"><header><h2>Revenue by stream</h2><span>$k per quarter, sample data</span></header><div class="sk" id="sk"></div><div class="lg" id="lg" role="group" aria-label="Series"></div><p class="sr" id="sm" aria-live="polite"></p></div>',
  r'''const STK=''' + json.dumps(STK) + r''',sk=$('#sk'),lg=$('#lg');const Q=8;let D=[],on=STK.map(()=>true);
const cols=Array.from({length:Q},(_,q)=>{const c=document.createElement('div');c.className='col';c.style.setProperty('--d',q*40+'ms');c.innerHTML=STK.map(([n,col])=>`<i class="sg" style="--c:${col};height:0"></i>`).join('')+`<b></b><span>Q${q%4+1} '${26+Math.floor(q/4)}</span>`;sk.appendChild(c);return c});
STK.forEach(([n,c],i)=>{const b=document.createElement('button');b.style.setProperty('--c',c);b.setAttribute('aria-pressed','true');b.innerHTML=`<i></i>${n}`;b.onclick=()=>{on[i]=!on[i];b.setAttribute('aria-pressed',on[i]);draw()};lg.appendChild(b)});
function gen(){D=Array.from({length:Q},(_,q)=>STK.map((_,s)=>Math.round((40+q*8)*(1-s*.3)*(.7+Math.random()*.5))))}
function draw(){const tot=D.map(r=>r.reduce((a,v,s)=>a+(on[s]?v:0),0)),mx=Math.max(1,...D.map(r=>r.reduce((a,v)=>a+v,0)));cols.forEach((c,q)=>{const S=$$('.sg',c);let last=-1;S.forEach((e,s)=>{const h=on[s]?D[q][s]/mx*88:0;e.style.height=h+'%';e.classList.remove('top');if(h>0)last=s});if(last>=0)S[last].classList.add('top');$('b',c).style.bottom=(tot[q]/mx*88+2)+'%';$('b',c).textContent=tot[q]});$('#sm').textContent='Totals: '+tot.join(', ')}
function reset(){cols.forEach(c=>$$('.sg',c).forEach(e=>e.style.height=0));cols.forEach(c=>$('b',c).style.bottom='0');gen();setTimeout(draw,RM?0:60)}
reset();let k=0;demo(()=>{const s=k++%5;if(s<3){const i=s%STK.length;$$('button',lg)[i].click()}else if(s===3){on=on.map(()=>true);$$('button',lg).forEach(b=>b.setAttribute('aria-pressed','true'));draw()}else reset()},1500);''')

RINGS = [("Move", 0.82, "#ff5a7a"), ("Focus", 0.64, "#7cf26b"), ("Rest", 0.91, "#5ad1ff")]
C("chart-concentric-rings", "Concentric Progress Rings",
  "Three nested progress rings sweep to their daily goals with rounded caps and a soft glow, overshoot into a second lap when a goal is beaten, and count their percentages alongside.",
  ["chart", "progress", "rings", "svg", "dashboard"],
  [("RINGS", "label, progress (0 to 1.5) and colour"), ("STROKE (18)", "ring thickness"), ("duration (1400ms)", "sweep time")],
  ".rg{display:flex;gap:28px;align-items:center;justify-content:center;flex-wrap:wrap}.rg svg{width:220px;height:220px;transform:rotate(-90deg);overflow:visible}.rg circle{fill:none;stroke-width:18;stroke-linecap:round}.rg .bk{opacity:.16}.rg .fg{filter:drop-shadow(0 0 6px var(--c))}"
  ".ls{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ls li{display:grid;grid-template-columns:12px 1fr auto;gap:10px;align-items:center;min-width:170px}.ls i{width:12px;height:12px;border-radius:50%;background:var(--c)}.ls span{font-size:13px;color:#a3abc2}.ls b{font:700 20px " + MONO + "}",
  '<div class="cc" style="width:min(94vw,560px)"><header><h2>Today</h2><span>Daily goals, sample data</span></header><div class="rg"><svg id="sv" viewBox="-110 -110 220 220" aria-hidden="true"></svg><ul class="ls" id="ls" aria-live="polite"></ul></div></div>',
  r'''const RINGS=''' + json.dumps(RINGS) + r''',sv=$('#sv'),ls=$('#ls');const STROKE=18,NS='http://www.w3.org/2000/svg';
const R=RINGS.map(([n,v,c],i)=>{const r=92-i*(STROKE+4),L=2*Math.PI*r;const mk=cls=>{const e=document.createElementNS(NS,'circle');e.setAttribute('r',r);e.setAttribute('class',cls);e.setAttribute('stroke',c);e.style.setProperty('--c',c);sv.appendChild(e);return e};const bk=mk('bk'),fg=mk('fg'),lap=mk('fg');
 const li=document.createElement('li');li.style.setProperty('--c',c);li.innerHTML=`<i></i><span>${n}</span><b>0%</b>`;ls.appendChild(li);return{fg,lap,L,v,b:$('b',li)}});
function set(r,p){const a=Math.min(p,1),b=Math.max(0,p-1);r.fg.style.strokeDasharray=`${a*r.L} ${r.L}`;r.lap.style.strokeDasharray=`${b*r.L} ${r.L}`;r.lap.style.opacity=b>0?1:0;r.b.textContent=Math.round(p*100)+'%'}
function run(){R.forEach(r=>{r.v=clamp(r.v+(Math.random()-.4)*.5,.25,1.45)});tween(1400,k=>R.forEach(r=>set(r,r.v*k)))}
R.forEach(r=>set(r,0));run();demo(run,3200);''')

C("chart-heatmap-calendar", "Contribution Heatmap Calendar",
  "A year of daily activity as a grid of rounded cells that fade in along a diagonal wave, with month labels, a five-step colour legend and a tooltip that names the day and count.",
  ["chart", "heatmap", "calendar", "grid", "tooltip"],
  [("WEEKS (52)", "columns in the grid"), ("LEVELS", "five colour steps"), ("wave delay", "diagonal fade-in timing")],
  ".hm{position:relative;overflow-x:auto;padding-bottom:6px}.hm .mo{display:grid;grid-template-columns:repeat(52,11px);gap:3px;font-size:10px;color:#6a7390;margin-left:24px;height:14px}.hm .bd{display:flex;gap:6px}.hm .dy{display:grid;grid-template-rows:repeat(7,11px);gap:3px;font-size:9px;color:#6a7390;width:18px}"
  ".hm .gr{display:grid;grid-template-rows:repeat(7,11px);grid-auto-flow:column;grid-auto-columns:11px;gap:3px}.hm .gr i{border-radius:3px;background:var(--c);opacity:0;transform:scale(.4);transition:opacity .4s,transform .4s cubic-bezier(.3,1.6,.4,1);transition-delay:var(--d)}.hm.in .gr i{opacity:1;transform:none}.hm .gr i:hover{outline:1.5px solid #fff;outline-offset:1px}"
  ".ft{display:flex;justify-content:space-between;align-items:center;margin-top:10px;font-size:11px;color:#6a7390}.ft .lv{display:flex;gap:3px;align-items:center}.ft .lv i{width:11px;height:11px;border-radius:3px}"
  ".tp{position:fixed;z-index:5;padding:6px 10px;border-radius:8px;background:#1b2030;font-size:12px;pointer-events:none;opacity:0;transform:translate(-50%,-130%);transition:opacity .15s;white-space:nowrap}.tp.on{opacity:1}",
  '<div class="cc" style="width:min(96vw,760px)"><header><h2 id="tt">Contributions</h2><span>Sample data</span></header><div class="hm" id="hm"><div class="mo" id="mo" aria-hidden="true"></div><div class="bd"><div class="dy" aria-hidden="true"><span></span><span>Mon</span><span></span><span>Wed</span><span></span><span>Fri</span><span></span></div><div class="gr" id="gr" role="img" aria-label="Heatmap of daily activity for the past year"></div></div></div>'
  '<div class="ft"><span id="sm"></span><span class="lv">Less <i style="background:#1a2030"></i><i style="background:#1f4a3a"></i><i style="background:#2a7a55"></i><i style="background:#3fb87a"></i><i style="background:#7cf2a8"></i> More</span></div></div><div class="tp" id="tp"></div>',
  r'''const hm=$('#hm'),gr=$('#gr'),tp=$('#tp');const WEEKS=52,LEVELS=['#1a2030','#1f4a3a','#2a7a55','#3fb87a','#7cf2a8'],MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];const start=new Date(2026,0,4);
for(let w=0;w<WEEKS;w++)for(let d=0;d<7;d++){const i=document.createElement('i');i.style.setProperty('--d',((w+d)*9)+'ms');i.dataset.w=w;i.dataset.d=d;gr.appendChild(i)}const C=$$('i',gr);
$('#mo').innerHTML=Array.from({length:WEEKS},(_,w)=>{const dt=new Date(start.getTime()+w*7*864e5);return dt.getDate()<=7?`<span>${MN[dt.getMonth()]}</span>`:'<span></span>'}).join('');
function gen(){let tot=0;C.forEach(c=>{const w=+c.dataset.w,d=+c.dataset.d,base=(Math.sin(w*.3)+1)*.5*(d>0&&d<6?1:.4),n=Math.random()<.18?0:Math.round(base*9*Math.random()+Math.random()*3);tot+=n;c.dataset.n=n;c.style.setProperty('--c',LEVELS[n===0?0:Math.min(4,1+Math.floor(n/3))])});$('#sm').textContent=tot.toLocaleString('en-US')+' contributions in the last year';$('#tt').textContent='Contributions'}
function show(){hm.classList.remove('in');gen();void hm.offsetWidth;requestAnimationFrame(()=>hm.classList.add('in'))}
gr.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('i');if(!c||!gr.contains(c)){tp.classList.remove('on');return}const dt=new Date(start.getTime()+(+c.dataset.w*7+ +c.dataset.d)*864e5);const r=c.getBoundingClientRect();tp.textContent=`${c.dataset.n} on ${MN[dt.getMonth()]} ${dt.getDate()}`;tp.style.left=r.left+r.width/2+'px';tp.style.top=r.top+'px';tp.classList.add('on')});gr.addEventListener('pointerleave',()=>tp.classList.remove('on'));
if(RM)C.forEach(c=>c.style.transition='none');show();demo(show,5200);''')

C("chart-live-metric-stream", "Live Metric Stream",
  "A streaming line chart for a server metric that scrolls continuously as new samples arrive, with a glowing head dot, a value flag pinned to the right edge and a threshold band that tints breaches.",
  ["chart", "realtime", "streaming", "canvas", "monitoring"],
  [("WINDOW (120)", "samples visible"), ("RATE (8/s)", "new samples per second"), ("THRESH (780)", "alert line value")],
  ".lv{position:relative;height:260px;border-radius:14px;overflow:hidden;background:linear-gradient(#0f1320,#0c0f18)}.lv canvas{width:100%;height:100%;display:block}"
  ".fl{position:absolute;right:8px;padding:4px 8px;border-radius:6px;background:#62e3b5;color:#08110d;font:700 12px " + MONO + ";transform:translateY(-50%);transition:background .3s}.fl.hot{background:#ff6b81;color:#fff}"
  ".st{display:flex;gap:18px;margin-top:12px;font-size:12px;color:#8d95ad}.st b{display:block;font:700 16px " + MONO + ";color:#eef0f6}",
  '<div class="cc"><header><h2>Requests per second</h2><span><i style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#62e3b5;margin-right:6px;animation:none"></i>Live, simulated</span></header><div class="lv" id="lv"><canvas id="cv" aria-hidden="true"></canvas><span class="fl" id="fl">0</span></div><div class="st"><div>Now<b id="sn" aria-live="off">0</b></div><div>Average<b id="sa">0</b></div><div>Peak<b id="sp">0</b></div></div><p class="sr" id="sr" aria-live="polite"></p></div>',
  r'''const lv=$('#lv'),cv=$('#cv'),g=cv.getContext('2d'),fl=$('#fl');const WINDOW=120,RATE=8,THRESH=780,MAX=1000;let W,H,dpr,S=[],v=520,acc=0,last=0,off=0,peak=0,tick=0;
for(let i=0;i<WINDOW;i++){v=clamp(v+(Math.random()-.5)*60,200,950);S.push(v)}
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=lv.getBoundingClientRect();W=cv.width=Math.max(1,r.width*dpr);H=cv.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
const yv=x=>H-(x/MAX)*H*.9-H*.05;
function draw(){g.clearRect(0,0,W,H);const ty=yv(THRESH);g.fillStyle='rgba(255,107,129,.06)';g.fillRect(0,0,W,ty);g.strokeStyle='rgba(255,107,129,.45)';g.setLineDash([4*dpr,5*dpr]);g.lineWidth=dpr;g.beginPath();g.moveTo(0,ty);g.lineTo(W,ty);g.stroke();g.setLineDash([]);
 g.strokeStyle='rgba(255,255,255,.05)';for(let i=1;i<4;i++){g.beginPath();g.moveTo(0,H*i/4);g.lineTo(W,H*i/4);g.stroke()}
 const step=(W-60*dpr)/(WINDOW-1),x0=-off*step;const pts=S.map((s,i)=>[x0+i*step,yv(s)]);
 const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(98,227,181,.28)');gr.addColorStop(1,'rgba(98,227,181,0)');g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.lineTo(pts[pts.length-1][0],H);g.lineTo(pts[0][0],H);g.fillStyle=gr;g.fill();
 g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.strokeStyle='#62e3b5';g.lineWidth=2*dpr;g.lineJoin='round';g.stroke();
 const [hx,hy]=pts[pts.length-1];const hot=S[S.length-1]>THRESH;g.fillStyle=hot?'#ff6b81':'#62e3b5';g.shadowColor=g.fillStyle;g.shadowBlur=14*dpr;g.beginPath();g.arc(hx,hy,4.5*dpr,0,7);g.fill();g.shadowBlur=0;fl.style.top=hy/dpr+'px';fl.textContent=Math.round(S[S.length-1]);fl.classList.toggle('hot',hot)}
function push(){v=clamp(v+(Math.random()-.5)*90+(Math.random()<.03?240:0),150,980);S.push(v);S.shift();peak=Math.max(peak,v);$('#sn').textContent=Math.round(v);$('#sa').textContent=Math.round(S.reduce((a,b)=>a+b,0)/S.length);$('#sp').textContent=Math.round(peak);if(++tick%40===0)$('#sr').textContent='Current '+Math.round(v)+' requests per second'}
function loop(n){const dt=Math.min(.2,(n-(last||n))/1000);last=n;if(!RM){acc+=dt*RATE;while(acc>=1){acc--;push()}off=acc}else{acc+=dt*RATE;if(acc>=4){acc=0;push()}off=0}draw();requestAnimationFrame(loop)}requestAnimationFrame(loop);''')

STR = [("Video", "#7c9cff"), ("Audio", "#ff8fb1"), ("Articles", "#ffc26b"), ("Courses", "#62e3b5"), ("Events", "#b38cff")]
C("chart-streamgraph-flow", "Streamgraph Flow",
  "Five content categories flow as a centred streamgraph of smooth, organic layers; every few seconds the data shifts and each layer morphs into its new shape, and hovering a layer names it.",
  ["chart", "streamgraph", "area", "svg", "morph"],
  [("STR", "series names and colours"), ("N (20)", "time steps across"), ("wiggle", "baseline offset that centres the stream")],
  ".sg{position:relative;height:260px}.sg svg{width:100%;height:100%;overflow:visible}.sg path{transition:opacity .3s;stroke:#0b0d14;stroke-width:1;cursor:pointer}.sg svg.hv path:not(.on){opacity:.3}"
  ".lb{position:absolute;left:12px;top:8px;font-size:13px;color:#cfd6ea;padding:6px 10px;border-radius:8px;background:#ffffff0d;opacity:0;transition:opacity .2s}.lb.on{opacity:1}"
  ".lg{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px;font-size:12px;color:#a3abc2}.lg span{display:flex;align-items:center;gap:6px}.lg i{width:10px;height:10px;border-radius:3px;background:var(--c)}",
  '<div class="cc"><header><h2>Time spent by format</h2><span>Hours per week, sample data</span></header><div class="sg" id="sg"><svg id="sv" viewBox="0 0 600 260" preserveAspectRatio="none" role="img" aria-label="Streamgraph of time spent by content format"></svg><span class="lb" id="lb" aria-live="polite"></span></div><div class="lg" id="lg"></div></div>',
  r'''const STR=''' + json.dumps(STR) + r''',sv=$('#sv'),lb=$('#lb');const N=20,NS='http://www.w3.org/2000/svg';let cur=null;
const P=STR.map(([n,c],i)=>{const p=document.createElementNS(NS,'path');p.setAttribute('fill',c);sv.appendChild(p);p.addEventListener('mouseenter',()=>hl(i));p.addEventListener('mouseleave',()=>hl(-1));$('#lg').insertAdjacentHTML('beforeend',`<span style="--c:${c}"><i></i>${n}</span>`);return p});
function hl(i){sv.classList.toggle('hv',i>=0);P.forEach((p,k)=>p.classList.toggle('on',k===i));lb.classList.toggle('on',i>=0);if(i>=0)lb.textContent=STR[i][0]}
function gen(){const ph=Math.random()*9;return STR.map((_,s)=>Array.from({length:N},(_,t)=>Math.max(.2,2+Math.sin(t*.45+s*1.3+ph)*1.6+Math.sin(t*.17+s+ph*2)*1.1+Math.random()*.6)))}
function shape(D){const tot=Array.from({length:N},(_,t)=>D.reduce((a,s)=>a+s[t],0)),mx=Math.max(...tot);const X=t=>t/(N-1)*600,K=240/mx;let base=tot.map(v=>130-v*K/2);return D.map(s=>{const lo=base.slice(),hi=base.map((b,t)=>b+s[t]*K);base=hi;return [lo,hi]})}
function curve(pts){let d='';pts.forEach(([x,y],i)=>{if(!i){d+=`M${x} ${y}`;return}const [px,py]=pts[i-1],mx=(px+x)/2;d+=` C${mx} ${py} ${mx} ${y} ${x} ${y}`});return d}
function render(S){S.forEach(([lo,hi],i)=>{const top=hi.map((y,t)=>[t/(N-1)*600,y]),bot=lo.map((y,t)=>[t/(N-1)*600,y]).reverse();P[i].setAttribute('d',curve(top)+' L'+curve(bot).slice(1)+'Z')})}
function next(){const D=gen(),to=shape(D),from=cur||to.map(([lo,hi])=>[lo.map(()=>130),hi.map(()=>130)]);tween(1400,k=>render(to.map(([lo,hi],i)=>[lo.map((y,t)=>lerp(from[i][0][t],y,k)),hi.map((y,t)=>lerp(from[i][1][t],y,k))])));cur=to}
next();let k=0;demo(()=>{if(k++%3===2){hl(-1);next()}else hl(Math.floor(Math.random()*STR.length))},1500);''')

C("chart-needle-gauge", "Needle Gauge Dial",
  "A semicircular gauge with graded colour zones, fine and major ticks and a weighted needle that swings to each reading on a damped spring, overshooting slightly before it settles.",
  ["chart", "gauge", "dial", "svg", "physics"],
  [("MIN / MAX (0 / 100)", "scale range"), ("ZONES", "colour bands and their limits"), ("spring (0.09 / 0.82)", "needle stiffness and damping")],
  ".gw{display:grid;place-items:center}.gw svg{width:min(80vw,360px);overflow:visible}.gw .tk{stroke:#ffffff40}.gw .tk.mj{stroke:#ffffffaa;stroke-width:2}.gw text{fill:#8d95ad;font:11px " + SANS + ";text-anchor:middle}.gw .rd{font:700 40px " + MONO + ";fill:#eef0f6}.gw .un{font:500 12px " + SANS + ";fill:#8d95ad}",
  '<div class="cc" style="width:min(94vw,480px)"><header><h2>CPU load</h2><span>Simulated</span></header><div class="gw"><svg viewBox="-150 -140 300 170" id="sv" role="meter" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="CPU load"><g id="zn"></g><g id="tk"></g><g id="nd"><path d="M-5 0 L0 -112 L5 0 Z" fill="#eef0f6"/><circle r="11" fill="#eef0f6"/><circle r="5" fill="#11141d"/></g><text class="rd" id="rd" y="-30">0</text><text class="un" y="-12">percent</text></svg></div></div>',
  r'''const sv=$('#sv'),nd=$('#nd');const MIN=0,MAX=100,ZONES=[[0,60,'#62e3b5'],[60,85,'#ffc26b'],[85,100,'#ff6b81']],NS='http://www.w3.org/2000/svg';
const ang=v=>-90+(v-MIN)/(MAX-MIN)*180;const pt=(a,r)=>[Math.cos((a-90)*Math.PI/180)*r,Math.sin((a-90)*Math.PI/180)*r];
ZONES.forEach(([a,b,c])=>{const [x0,y0]=pt(ang(a),122),[x1,y1]=pt(ang(b),122);const p=document.createElementNS(NS,'path');p.setAttribute('d',`M${x0} ${y0} A122 122 0 0 1 ${x1} ${y1}`);p.setAttribute('fill','none');p.setAttribute('stroke',c);p.setAttribute('stroke-width','14');p.setAttribute('opacity','.85');$('#zn').appendChild(p)});
for(let v=0;v<=100;v+=2){const mj=v%10===0,[x0,y0]=pt(ang(v),mj?100:106),[x1,y1]=pt(ang(v),112);$('#tk').insertAdjacentHTML('beforeend',`<line class="tk${mj?' mj':''}" x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}"/>`+(mj&&v%20===0?`<text x="${pt(ang(v),86)[0]}" y="${pt(ang(v),86)[1]+4}">${v}</text>`:''))}
let a=ang(0),va=0,target=35;function set(v){target=v;sv.setAttribute('aria-valuenow',Math.round(v))}
function loop(){const ta=ang(target);if(RM){a=ta}else{va+=(ta-a)*.09;va*=.82;a+=va}nd.setAttribute('transform',`rotate(${a.toFixed(2)})`);const val=MIN+(a+90)/180*(MAX-MIN);$('#rd').textContent=Math.round(clamp(val,MIN,MAX));requestAnimationFrame(loop)}loop();
set(35);demo(()=>set(clamp(target+(Math.random()-.45)*50,5,97)),1600);''')

FUN = [("Visited site", 48200), ("Viewed pricing", 21600), ("Started trial", 8400), ("Activated", 5100), ("Became customer", 1900)]
C("chart-funnel-stages", "Funnel Stage Chart",
  "A horizontal funnel of tapering bands whose widths ease in stage by stage, with conversion and drop-off percentages that count up between bands and a highlighted largest leak.",
  ["chart", "funnel", "conversion", "svg", "analytics"],
  [("FUN", "stage labels and counts"), ("taper", "band height follows the count"), ("stagger (220ms)", "delay between stages")],
  ".fn svg{width:100%;height:auto;overflow:visible}.fn .bd{transition:opacity .3s}.fn text{font:12px " + SANS + ";fill:#cfd6ea}.fn .ct{font:700 15px " + MONO + ";fill:#eef0f6}.fn .pc{font:600 11px " + MONO + "}.fn .lk{fill:#ff6b81}.fn .ok{fill:#62e3b5}",
  '<div class="cc"><header><h2>Signup funnel</h2><span>Last quarter, sample data</span></header><div class="fn"><svg id="sv" viewBox="0 0 640 230" role="img" aria-labelledby="fsum"><title id="fsum"></title><defs><linearGradient id="fg" x1="0" x2="1"><stop offset="0" stop-color="#7c9cff"/><stop offset="1" stop-color="#b38cff"/></linearGradient></defs><g id="g"></g></svg></div></div>',
  r'''const FUN=''' + json.dumps(FUN) + r''',g=$('#g');const NS='http://www.w3.org/2000/svg',W=640,BW=W/FUN.length,CY=120,HMAX=150;let D=FUN.map(f=>f[1]);
function build(){g.innerHTML='';const mx=D[0];const h=D.map(v=>Math.max(14,v/mx*HMAX));let worst=1,wv=1;for(let i=1;i<D.length;i++){const r=D[i]/D[i-1];if(r<wv){wv=r;worst=i}}
 D.forEach((v,i)=>{const x0=i*BW,x1=x0+BW-18,h0=h[i],h1=h[i+1]||h[i]*.8;const p=document.createElementNS(NS,'path');p.setAttribute('class','bd');p.setAttribute('fill','url(#fg)');p.setAttribute('opacity',(1-i*.12).toFixed(2));p.dataset.d=`M${x0} ${CY-h0/2} L${x1} ${CY-h1/2} L${x1} ${CY+h1/2} L${x0} ${CY+h0/2}Z`;p.setAttribute('d',`M${x0} ${CY} L${x0} ${CY} L${x0} ${CY} L${x0} ${CY}Z`);g.appendChild(p);
  g.insertAdjacentHTML('beforeend',`<text x="${x0}" y="20">${FUN[i][0]}</text><text class="ct" x="${x0}" y="${CY+HMAX/2+38}" data-v="${v}">0</text>`+(i?`<text class="pc ${i===worst?'lk':'ok'}" x="${x0-14}" y="${CY+4}" text-anchor="middle">${Math.round(v/D[i-1]*100)}%</text>`:''))});
 $('#fsum').textContent='Funnel: '+FUN.map((f,i)=>f[0]+' '+D[i]).join(', ')}
async function run(){build();const B=$$('.bd',g),T=$$('.ct',g);for(let i=0;i<B.length;i++){const tgt=B[i].dataset.d,from=B[i].getAttribute('d');const nums=s=>s.match(/-?[\d.]+/g).map(Number);const a=nums(from),b=nums(tgt);const v=+T[i].dataset.v;
  await tween(RM?0:420,k=>{let j=0;B[i].setAttribute('d',tgt.replace(/-?[\d.]+/g,()=>{const r=lerp(a[j],b[j],k).toFixed(1);j++;return r}));T[i].textContent=Math.round(v*k).toLocaleString('en-US')})}}
run();demo(()=>{D=FUN.map((f,i)=>Math.round(f[1]*(.8+Math.random()*.4)));for(let i=1;i<D.length;i++)D[i]=Math.min(D[i],Math.round(D[i-1]*.85));run()},4200);''')

RAD = [("Speed", "Craft", "Range", "Comfort", "Value", "Support"), [("This year", "#7c9cff", [8, 6, 7, 5, 9, 6]), ("Last year", "#ff8fb1", [5, 8, 4, 7, 6, 8])]]
C("chart-radar-compare", "Radar Comparison Chart",
  "A six-axis radar chart comparing two profiles as translucent polygons that grow out from the centre, then morph between datasets while vertices pulse and the legend toggles each layer.",
  ["chart", "radar", "spider", "svg", "comparison"],
  [("axes", "six axis labels"), ("series", "name, colour and 0 to 10 values"), ("LEVELS (5)", "concentric grid rings")],
  ".rd{display:flex;gap:20px;align-items:center;justify-content:center;flex-wrap:wrap}.rd svg{width:min(80vw,300px);overflow:visible}.rd .gr polygon{fill:none;stroke:#ffffff14}.rd .gr line{stroke:#ffffff14}.rd text{fill:#a3abc2;font:12px " + SANS + ";text-anchor:middle}"
  ".rd .sr2 polygon{stroke-width:2;fill-opacity:.22;transition:opacity .3s}.rd .sr2 circle{r:3.5;stroke:#11141d;stroke-width:2}.rd .sr2.off{opacity:0}"
  ".lg{display:grid;gap:8px}.lg button{display:flex;gap:10px;align-items:center;border:0;border-radius:10px;padding:8px 12px;background:#ffffff0a;color:#cfd6ea;font-size:13px}.lg i{width:12px;height:12px;border-radius:3px;background:var(--c)}.lg button[aria-pressed=false]{opacity:.4}",
  '<div class="cc" style="width:min(94vw,560px)"><header><h2>Product scorecard</h2><span>Out of 10, sample data</span></header><div class="rd"><svg id="sv" viewBox="-150 -140 300 280" role="img" aria-labelledby="rsum"><title id="rsum"></title><g class="gr" id="gr"></g><g id="sr"></g></svg><div class="lg" id="lg" role="group" aria-label="Series"></div></div></div>',
  r'''const [AX,SER]=''' + json.dumps(RAD) + r''';const NS='http://www.w3.org/2000/svg',R=110,LEVELS=5,n=AX.length;const pt=(i,v)=>{const a=(i/n)*Math.PI*2-Math.PI/2;return[Math.cos(a)*R*v/10,Math.sin(a)*R*v/10]};
let gh='';for(let l=1;l<=LEVELS;l++)gh+=`<polygon points="${AX.map((_,i)=>pt(i,l*10/LEVELS).join(',')).join(' ')}"/>`;AX.forEach((a,i)=>{const [x,y]=pt(i,10),[tx,ty]=pt(i,12.2);gh+=`<line x1="0" y1="0" x2="${x}" y2="${y}"/><text x="${tx}" y="${ty+4}">${a}</text>`});$('#gr').innerHTML=gh;
const S=SER.map(([nm,c,v])=>{const g=document.createElementNS(NS,'g');g.setAttribute('class','sr2');g.innerHTML=`<polygon fill="${c}" stroke="${c}"/>`+AX.map(()=>`<circle r="3.5" fill="${c}"/>`).join('');$('#sr').appendChild(g);const b=document.createElement('button');b.style.setProperty('--c',c);b.setAttribute('aria-pressed','true');b.innerHTML=`<i></i>${nm}`;b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);g.classList.toggle('off',!on)};$('#lg').appendChild(b);return{g,v:v.slice(),cur:v.map(()=>0),nm}});
function render(){S.forEach(s=>{const P=s.cur.map((v,i)=>pt(i,v));$('polygon',s.g).setAttribute('points',P.map(p=>p.join(',')).join(' '));$$('circle',s.g).forEach((c,i)=>{c.setAttribute('cx',P[i][0]);c.setAttribute('cy',P[i][1])})});$('#rsum').textContent=S.map(s=>s.nm+': '+AX.map((a,i)=>a+' '+s.v[i]).join(', ')).join('. ')}
function morph(){const from=S.map(s=>s.cur.slice());tween(1100,k=>{S.forEach((s,j)=>s.cur=s.v.map((v,i)=>lerp(from[j][i],v,k)));render()})}
morph();demo(()=>{S.forEach(s=>s.v=s.v.map(v=>clamp(Math.round(v+(Math.random()-.5)*5),2,10)));morph()},2600);''')

C("chart-bubble-scatter", "Bubble Scatter Plot",
  "A scatter plot of fictional teams where bubble size is headcount; bubbles float into position with springy easing, glide to new coordinates when the metric changes and lift with a tooltip on hover.",
  ["chart", "scatter", "bubble", "svg", "tooltip"],
  [("N (14)", "number of bubbles"), ("METRICS", "x-axis options you can switch between"), ("radius scale", "sqrt of headcount")],
  ".bs{position:relative}.bs svg{width:100%;height:290px;overflow:visible}.bs .ax line{stroke:#ffffff14}.bs .ax text{fill:#6a7390;font:11px " + SANS + "}.bs circle{fill-opacity:.7;stroke-width:1.5;transition:fill-opacity .2s;cursor:pointer}.bs circle:hover,.bs circle.on{fill-opacity:1}"
  ".tp{position:absolute;padding:8px 10px;border-radius:10px;background:#1b2030;font-size:12px;pointer-events:none;opacity:0;transform:translate(-50%,-120%);transition:opacity .15s;white-space:nowrap}.tp.on{opacity:1}.tp b{display:block;font-size:13px}"
  ".sw{display:flex;gap:6px;margin-top:6px}.sw button{border:0;border-radius:99px;padding:7px 12px;background:#ffffff0a;color:#cfd6ea;font-size:12px}.sw button[aria-pressed=true]{background:#eef0f6;color:#11141d}",
  '<div class="cc"><header><h2>Team health</h2><span>Satisfaction vs. metric, sample data</span></header><div class="bs" id="bs"><svg id="sv" viewBox="0 0 640 290" role="img" aria-label="Bubble chart of teams"><g class="ax" id="ax"></g><g id="bb"></g></svg><div class="tp" id="tp"></div></div><div class="sw" id="sw" role="group" aria-label="X axis metric"></div></div>',
  r'''const NS='http://www.w3.org/2000/svg',tp=$('#tp');const N=14,METRICS=['Velocity','Tenure','Meetings'],COL=['#7c9cff','#62e3b5','#ffc26b','#ff8fb1','#b38cff'];const PAD=40,W=640,H=290;let m=0;
const T=Array.from({length:N},(_,i)=>({n:['Atlas','Beacon','Cinder','Delta','Ember','Fable','Grove','Harbor','Iris','Juniper','Kite','Lumen','Moss','Nova'][i],hc:4+Math.round(Math.random()*36),y:30+Math.random()*65,x:METRICS.map(()=>10+Math.random()*85),c:COL[i%COL.length],cx:W/2,cy:H/2,r:0}));
$('#ax').innerHTML=[0,25,50,75,100].map(v=>{const y=H-PAD-v/100*(H-PAD*1.6);return `<line x1="${PAD}" x2="${W-10}" y1="${y}" y2="${y}"/><text x="4" y="${y+4}">${v}</text>`}).join('')+'<text id="xl" x="'+(W/2)+'" y="'+(H-6)+'" text-anchor="middle"></text>';
const C=T.map((t,i)=>{const c=document.createElementNS(NS,'circle');c.setAttribute('fill',t.c);c.setAttribute('stroke',t.c);c.setAttribute('tabindex','0');c.setAttribute('aria-label',`${t.n}: ${t.hc} people`);$('#bb').appendChild(c);const sh=()=>{tp.innerHTML=`<b>${t.n}</b>${t.hc} people · ${Math.round(t.y)} satisfaction`;const r=$('#sv').getBoundingClientRect();tp.style.left=(t.cx/W*r.width)+'px';tp.style.top=((t.cy-t.r)/H*r.height)+'px';tp.classList.add('on');c.classList.add('on')},hd=()=>{tp.classList.remove('on');c.classList.remove('on')};c.addEventListener('mouseenter',sh);c.addEventListener('focus',sh);c.addEventListener('mouseleave',hd);c.addEventListener('blur',hd);t.sh=sh;t.hd=hd;return c});
function render(){T.forEach((t,i)=>{C[i].setAttribute('cx',t.cx.toFixed(1));C[i].setAttribute('cy',t.cy.toFixed(1));C[i].setAttribute('r',Math.max(0,t.r).toFixed(1))})}
function go(k){m=k;$('#xl').textContent=METRICS[m]+' (index)';$$('button',$('#sw')).forEach((b,j)=>b.setAttribute('aria-pressed',j===m));const from=T.map(t=>[t.cx,t.cy,t.r]);tween(1000,e=>{T.forEach((t,i)=>{const tx=PAD+t.x[m]/100*(W-PAD-20),ty=H-PAD-t.y/100*(H-PAD*1.6),tr=Math.sqrt(t.hc)*3.2;const s=e+Math.sin(e*Math.PI)*.08;t.cx=lerp(from[i][0],tx,s);t.cy=lerp(from[i][1],ty,s);t.r=lerp(from[i][2],tr,e)});render()})}
METRICS.forEach((n,i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>go(i);$('#sw').appendChild(b)});go(0);
let k=0;demo(()=>{const s=k++%4;if(s===3){T.forEach(t=>t.hd());go((m+1)%METRICS.length)}else{T.forEach(t=>t.hd());T[Math.floor(Math.random()*N)].sh()}},1400);''')

WAT = [("Opening", 120, "t"), ("New sales", 64, "d"), ("Upgrades", 28, "d"), ("Refunds", -18, "d"), ("Churn", -36, "d"), ("Expansion", 22, "d"), ("Closing", 0, "t")]
C("chart-waterfall-bridge", "Waterfall Bridge Chart",
  "A waterfall chart that walks from an opening total to a closing total: each change drops in from its predecessor's level as a green rise or red fall, joined by dashed connector lines.",
  ["chart", "waterfall", "finance", "svg", "sequence"],
  [("WAT", "label, change and type (total or delta)"), ("stagger (260ms)", "time between bars"), ("colours", "rise, fall and total fills")],
  ".wf svg{width:100%;height:auto;overflow:visible}.wf text{font:11px " + SANS + ";fill:#8d95ad;text-anchor:middle}.wf .vl{font:700 12px " + MONO + ";fill:#eef0f6}.wf .cn{stroke:#ffffff40;stroke-dasharray:3 3}.wf .ax{stroke:#ffffff14}",
  '<div class="cc"><header><h2>Recurring revenue bridge</h2><span>$k, sample data</span></header><div class="wf"><svg id="sv" viewBox="0 0 640 280" role="img" aria-labelledby="wsum"><title id="wsum"></title><g id="g"></g></svg></div></div>',
  r'''const WAT=''' + json.dumps(WAT) + r''',g=$('#g');const W=640,H=280,PAD=30,BW=(W-PAD)/WAT.length;let D=WAT.map(w=>w.slice());
async function run(){g.innerHTML=`<line class="ax" x1="${PAD}" x2="${W}" y1="${H-40}" y2="${H-40}"/>`;let acc=0;const steps=D.map(([n,v,t])=>{let a,b;if(t==='t'){if(n==='Closing')v=acc;a=0;b=v;acc=v}else{a=acc;b=acc+v;acc=b}return{n,v,t,a,b}});
 const mx=Math.max(...steps.map(s=>Math.max(s.a,s.b)))*1.12,Y=v=>H-40-v/mx*(H-70);$('#wsum').textContent=steps.map(s=>s.n+' '+(s.t==='t'?s.b:(s.v>0?'+':'')+s.v)).join(', ');
 for(let i=0;i<steps.length;i++){const s=steps[i],x=PAD+i*BW+BW*.18,w=BW*.64,col=s.t==='t'?'#7c9cff':s.v>=0?'#62e3b5':'#ff6b81';const top=Y(Math.max(s.a,s.b)),bot=Y(Math.min(s.a,s.b));
  g.insertAdjacentHTML('beforeend',`<text x="${x+w/2}" y="${H-22}">${s.n}</text>`);const r=document.createElementNS('http://www.w3.org/2000/svg','rect');r.setAttribute('x',x);r.setAttribute('width',w);r.setAttribute('rx',4);r.setAttribute('fill',col);g.appendChild(r);
  const lab=document.createElementNS('http://www.w3.org/2000/svg','text');lab.setAttribute('class','vl');lab.setAttribute('x',x+w/2);lab.setAttribute('y',top-8);lab.textContent=s.t==='t'?s.b:(s.v>0?'+':'')+s.v;lab.style.opacity=0;g.appendChild(lab);
  const start=s.t==='t'?Y(0):Y(s.a);await tween(RM?0:340,k=>{const y0=lerp(start,top,k),y1=lerp(start,bot,k);r.setAttribute('y',Math.min(y0,y1));r.setAttribute('height',Math.max(.5,Math.abs(y1-y0)));lab.style.opacity=k});
  if(i<steps.length-1)g.insertAdjacentHTML('beforeend',`<line class="cn" x1="${x+w}" x2="${x+BW}" y1="${Y(s.b)}" y2="${Y(s.b)}"/>`)}}
run();demo(()=>{D=WAT.map(([n,v,t])=>[n,t==='t'?Math.round(v*(.85+Math.random()*.3)):Math.round(v*(.5+Math.random()))||5,t]);run()},4800);''')
