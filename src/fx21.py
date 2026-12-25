# Batch 21: 21 new effects, 7 each in Cards, Charts & Data and Image & Media.
# All original work: no brands, no external libraries, no network requests and no
# photos (every image is painted at runtime with gradients, SVG or canvas). Every
# interactive demo runs an auto-demo that stops for good on the first real input.
import json
from fx1 import fx, FX
from fx8 import page

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
EZ = "cubic-bezier(.16,1,.3,1)"

BASE = ("*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}"
        "button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}"
        ".sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}")

# Shared JS prelude: reduced-motion flag, a demo scheduler that stops on real input,
# a frame loop that sleeps while the tab is hidden, and small helpers.
PRE = r'''const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
'''


def D(slug, name, cat, summary, tags, params, style, html, js="", bg="#0b0c10", fg="#eef0f6", center=True, font=SANS):
    st = (BASE + "body{background:" + bg + ";color:" + fg + ";font-family:" + font + ";-webkit-font-smoothing:antialiased;margin:0}"
          + ("body{display:grid;place-items:center}" if center else "") + style)
    fx(slug, name, cat, summary, tags, params, page(st, html, (PRE + js.strip()) if js else ""))


CARD = "Cards"
CHART = "Charts & Data"
MEDIA = "Image & Media"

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

# ============================================================================ CARDS
FAN = [("Salt &amp; Stone", "Vol. 01", "#d9c3a5", "#6b4f3a", "#f4e9da"), ("Night Garden", "Vol. 02", "#1f3b34", "#8fbfa6", "#e7f2ea"),
       ("Paper Moon", "Vol. 03", "#2a2742", "#c9b7ff", "#efeaff"), ("Low Tide", "Vol. 04", "#20384f", "#9cc7e0", "#e6f2fa"),
       ("Ember Hours", "Vol. 05", "#4a2320", "#ffb38a", "#fff0e6")]


def fan_card(i, t, v, a, b, ink):
    return (f'<button class="fc" style="--a:{a};--b:{b};--ink:{ink}" aria-label="{t.replace("&amp;", "and")}, {v}">'
            f'<span class="art"><i class="o1"></i><i class="o2"></i><i class="o3"></i></span>'
            f'<span class="meta"><small>{v}</small><b>{t}</b><em>Field recordings · 12 tracks</em></span></button>')


D("card-magnetic-fan-stack", "Magnetic Fan Stack", CARD,
  "A tidy stack of collection cards that fans out into an arc when the pointer arrives, with the card under the cursor lifting and its neighbours leaning toward it; click any card to send it to the front.",
  ["cards", "stack", "fan", "magnetic", "spring"],
  [("FAN", "titles, volume labels and the three colours of each card"), ("spread (2.6 card widths)", "how wide the arc opens"), ("rot (28deg)", "total rotation across the arc"),
   ("lift (26px) / falloff (3.2)", "how high the hovered card rises and how quickly neighbours drop off"), ("spring (.12)", "follow speed of the fan and the lean")],
  ".stage{position:relative;width:min(96vw,760px);height:min(86vh,440px);display:grid;place-items:center;touch-action:none}"
  ".fc{position:absolute;left:50%;top:50%;width:clamp(118px,22vmin,200px);aspect-ratio:3/4.2;margin:0;padding:0;border:0;border-radius:clamp(12px,2vmin,18px);background:var(--a);color:var(--ink);text-align:left;"
  "transform-origin:50% 135%;translate:-50% -50%;box-shadow:0 1px 0 #ffffff1a inset,0 24px 48px -22px #000d,0 2px 6px #0006;overflow:hidden;will-change:transform}"
  ".art{position:absolute;inset:0;background:radial-gradient(120% 80% at 20% 0,color-mix(in srgb,var(--b) 55%,transparent),transparent 60%),linear-gradient(170deg,var(--a),color-mix(in srgb,var(--a) 70%,#000))}"
  ".art i{position:absolute;border-radius:50%}.o1{width:70%;aspect-ratio:1;left:-12%;top:14%;background:radial-gradient(circle at 35% 35%,var(--b),color-mix(in srgb,var(--b) 30%,var(--a)) 70%);opacity:.9}"
  ".o2{width:36%;aspect-ratio:1;right:10%;top:9%;border:1.5px solid color-mix(in srgb,var(--ink) 55%,transparent)}.o3{width:120%;height:40%;left:-10%;bottom:-18%;border-radius:50% 50% 0 0!important;background:color-mix(in srgb,var(--a) 60%,#000)}"
  ".meta{position:absolute;left:0;right:0;bottom:0;padding:clamp(10px,1.8vmin,16px);display:grid;gap:2px;background:linear-gradient(transparent,#0008)}"
  ".meta small{font:600 clamp(8px,1.3vmin,10px) " + MONO + ";letter-spacing:.18em;text-transform:uppercase;opacity:.75}.meta b{font:400 clamp(14px,2.6vmin,21px)/1.1 " + SERIF + ";letter-spacing:-.01em}.meta em{font-style:normal;font-size:clamp(8px,1.3vmin,11px);opacity:.7}"
  ".hint{position:fixed;bottom:clamp(8px,3vh,22px);left:0;right:0;text-align:center;font-size:12px;letter-spacing:.08em;color:#9aa0ae}",
  '<div class="stage" id="st" role="group" aria-label="Collections">' + ''.join(fan_card(i, *f) for i, f in enumerate(FAN))
  + '</div><p class="hint" aria-hidden="true">Hover to fan · click to bring forward</p><p class="sr" id="live" aria-live="polite"></p>',
  r'''const st=$('#st'),C=$$('.fc',st),N=C.length;let order=C.map((_,i)=>i),fan=0,fanT=0,px=.5,pxT=.5;
const S=C.map(()=>({x:0,y:0,r:0,s:1}));
function bring(ci){order=order.filter(i=>i!==ci).concat(ci);$('#live').textContent=C[ci].getAttribute('aria-label')+' moved to the front'}
st.addEventListener('pointermove',e=>{const r=st.getBoundingClientRect();fanT=1;pxT=clamp((e.clientX-r.left)/r.width,0,1)});
st.addEventListener('pointerleave',()=>{fanT=0;pxT=.5});
C.forEach((c,ci)=>{c.addEventListener('click',()=>bring(ci));c.addEventListener('focus',()=>{fanT=1;pxT=order.indexOf(ci)/(N-1)});c.addEventListener('blur',()=>{fanT=0})});
loop(()=>{const k=RM?1:.12;fan=lerp(fan,fanT,k);px=lerp(px,pxT,RM?1:.15);const cw=C[0].offsetWidth,spread=Math.min(st.clientWidth*.66,cw*2.6);
 order.forEach((ci,pos)=>{const t=pos/(N-1)-.5,back=N-1-pos,d=Math.abs(t+.5-px),near=Math.max(0,1-d*3.2);
  const tx=t*spread*fan+(px-.5)*14*fan*(1-near),ty=-near*26*fan+(1-fan)*back*-7,tr=t*28*fan+(px-.5)*4*fan,ts=1-(1-fan)*back*.035+near*.04*fan;
  const s=S[ci];s.x=lerp(s.x,tx,k);s.y=lerp(s.y,ty,k);s.r=lerp(s.r,tr,k);s.s=lerp(s.s,ts,k);
  C[ci].style.transform=`translate(${s.x.toFixed(2)}px,${s.y.toFixed(2)}px) rotate(${s.r.toFixed(3)}deg) scale(${s.s.toFixed(4)})`;C[ci].style.zIndex=fan>.5&&near>.7?50:pos+1})});
let ph=0;demo(()=>{ph=(ph+1)%220;if(ph<36||ph>=190)fanT=0;else{fanT=1;pxT=.5+.46*Math.sin((ph-36)/154*Math.PI*2)}if(ph===205)bring(order[0])},45);''')

D("card-glass-light-pricing", "Light Sweep Glass Pricing", CARD,
  "A frosted glass pricing card over soft colour fields: a specular highlight and a bright edge follow the pointer across the glass, the card tilts a few degrees, and switching billing rolls the price digits like a counter.",
  ["cards", "pricing", "glassmorphism", "specular", "toggle"],
  [("PRICE {month, year}", "the two prices the digits roll between"), ("--mx / --my", "highlight position, set from the pointer"), ("tilt (6deg)", "maximum card tilt"),
   ("blur(22px) saturate(1.4)", "glass frosting strength"), ("orb colours", "the three blurred fields behind the glass")],
  ".bgo{position:fixed;inset:0;overflow:hidden;background:#0a0b12}.bgo i{position:absolute;border-radius:50%;filter:blur(48px);opacity:.75}"
  ".bgo i:nth-child(1){width:46vmax;height:46vmax;left:-8vmax;top:-12vmax;background:#3d4bd6}.bgo i:nth-child(2){width:38vmax;height:38vmax;right:-6vmax;bottom:-14vmax;background:#c2417a}.bgo i:nth-child(3){width:26vmax;height:26vmax;left:44%;top:30%;background:#1f9e8f;opacity:.5}"
  "@media (prefers-reduced-motion:no-preference){.bgo i{animation:dr 18s ease-in-out infinite alternate}.bgo i:nth-child(2){animation-duration:22s}@keyframes dr{to{transform:translate(6vmax,4vmax)}}}"
  ".wrap{perspective:900px;position:relative}.gc{--mx:30%;--my:20%;position:relative;width:min(90vw,340px);max-height:94vh;padding:clamp(14px,3.4vmin,28px);border-radius:24px;"
  "background:linear-gradient(155deg,#ffffff1f,#ffffff08);backdrop-filter:blur(22px) saturate(1.4);-webkit-backdrop-filter:blur(22px) saturate(1.4);box-shadow:inset 0 1px 0 #ffffff40,0 40px 80px -30px #000c;"
  "transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .5s " + EZ + ";overflow:hidden}"
  ".gc::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(240px circle at var(--mx) var(--my),#ffffffd0,#ffffff22 45%,#ffffff12);"
  "-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}"
  ".gc::after{content:'';position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx) var(--my),#ffffff26,transparent 40%);pointer-events:none;mix-blend-mode:screen}"
  ".row{display:flex;justify-content:space-between;align-items:center}.pl{font:600 12px " + SANS + ";letter-spacing:.16em;text-transform:uppercase;color:#e6e8f5}"
  ".tg{display:flex;padding:3px;border-radius:99px;background:#00000040;box-shadow:inset 0 0 0 1px #ffffff1a;position:relative}.tg button{position:relative;z-index:1;border:0;background:none;padding:6px 11px;font-size:12px;color:#d9dbea;border-radius:99px;transition:color .3s}"
  ".tg button[aria-pressed=true]{color:#12131c}.tg .pill{position:absolute;top:3px;bottom:3px;left:3px;border-radius:99px;background:#f2f3fa;transition:transform .5s " + EZ + ",width .5s " + EZ + "}"
  ".pr{display:flex;align-items:flex-start;gap:4px;margin:clamp(10px,3vmin,22px) 0 4px;font:300 clamp(40px,11vmin,64px)/1 " + SANS + ";letter-spacing:-.04em}.pr sup{font-size:.36em;margin-top:.35em;opacity:.8}"
  ".dg{display:inline-block;height:1em;overflow:hidden}.dg span{display:block;transition:transform .9s " + EZ + "}.dg span i{display:block;font-style:normal;height:1em}"
  ".per{font-size:13px;color:#c9ccdc}.save{display:inline-block;margin-left:8px;padding:2px 8px;border-radius:99px;font-size:11px;background:#1f9e8f40;color:#bff3ea;opacity:0;transform:translateY(4px);transition:.4s " + EZ + "}.save.on{opacity:1;transform:none}"
  ".ft{list-style:none;padding:0;margin:clamp(10px,2.6vmin,20px) 0;display:grid;gap:clamp(4px,1.2vmin,10px);font-size:clamp(12px,2vmin,14px);color:#e3e5f1}.ft li{display:flex;gap:10px;align-items:center}"
  ".ft svg{flex:none;width:16px;height:16px;padding:3px;border-radius:50%;background:#ffffff1f;stroke:#fff;stroke-width:2.4;fill:none}"
  "@media (max-height:300px){.ft li:nth-child(n+3){display:none}}.cta{width:100%;border:0;border-radius:14px;padding:clamp(9px,2vmin,13px);font-weight:600;font-size:14px;background:#f2f3fa;color:#12131c;transition:transform .3s " + EZ + ",box-shadow .3s}.cta:hover{transform:translateY(-1px);box-shadow:0 10px 24px -10px #fff8}",
  '<div class="bgo" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap"><article class="gc" id="gc" aria-label="Studio plan">'
  '<div class="row"><span class="pl">Studio</span><div class="tg" role="group" aria-label="Billing period"><i class="pill" id="pill"></i><button aria-pressed="true" data-p="m">Monthly</button><button aria-pressed="false" data-p="y">Yearly</button></div></div>'
  '<div class="pr" aria-hidden="true"><sup>$</sup><span id="dg"></span></div><div class="per"><span id="pt">per seat, per month</span><span class="save" id="sv">Save 20%</span></div><p class="sr" id="lv" aria-live="polite"></p>'
  '<ul class="ft">' + ''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>{t}</li>' for t in ["Unlimited projects and guests", "Version history for a year", "Priority rendering queue", "Shared brand libraries"])
  + '</ul><button class="cta">Start 14-day trial</button></article></div>',
  r'''const gc=$('#gc'),dgw=$('#dg'),B=$$('.tg button'),pill=$('#pill');const PRICE={m:'24',y:'19'};let cur='m';
function digits(v){if(dgw.children.length!==v.length){dgw.innerHTML=[...v].map(()=>'<span class="dg"><span>'+[...'0123456789'].map(d=>'<i>'+d+'</i>').join('')+'</span></span>').join('')}
 [...v].forEach((d,i)=>{dgw.children[i].firstChild.style.transform=`translateY(${-d}em)`})}
function setP(p){cur=p;B.forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p));const b=B.find(b=>b.dataset.p===p);pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-3}px)`;
 digits(PRICE[p]);$('#pt').textContent=p==='m'?'per seat, per month':'per seat, per month, billed yearly';$('#sv').classList.toggle('on',p==='y');$('#lv').textContent='$'+PRICE[p]+' '+$('#pt').textContent}
B.forEach(b=>b.onclick=()=>setP(b.dataset.p));setP('m');addEventListener('resize',()=>setP(cur));
function aim(x,y){const r=gc.getBoundingClientRect(),u=(x-r.left)/r.width,v=(y-r.top)/r.height;gc.style.setProperty('--mx',(u*100).toFixed(1)+'%');gc.style.setProperty('--my',(v*100).toFixed(1)+'%');
 if(!RM){gc.style.setProperty('--ry',(clamp(u-.5,-.6,.6)*12).toFixed(2)+'deg');gc.style.setProperty('--rx',(clamp(.5-v,-.6,.6)*12).toFixed(2)+'deg')}}
addEventListener('pointermove',e=>aim(e.clientX,e.clientY));document.addEventListener('pointerleave',()=>{gc.style.setProperty('--rx','0deg');gc.style.setProperty('--ry','0deg')});
let t=0;if(!RM)loop(dt=>{if(!LIVE)return;t+=dt;const r=gc.getBoundingClientRect();aim(r.left+r.width*(.5+.55*Math.sin(t*.7)),r.top+r.height*(.45+.5*Math.sin(t*1.1+1)))});
demo(()=>setP(cur==='m'?'y':'m'),3200);''')

TEAM = [("Ines Calloway", "Creative Director", 0), ("Theo Marchetti", "Lead Engineer", 1), ("Amara Osei", "Product Designer", 2),
        ("Ren Takahara", "Motion Designer", 3), ("Lior Bensimon", "Producer", 4), ("Maya Lindqvist", "Brand Strategist", 5)]
HUES = [("#f2b880", "#7a3e2b"), ("#9fd0c7", "#1f4f4a"), ("#c3b5f5", "#3a2f6b"), ("#f5a9b8", "#6b2a3a"), ("#b9d98a", "#334d1d"), ("#9cc4f5", "#1f3a66")]


def avatar(n, hi):
    a, b = HUES[hi]
    ini = ''.join(p[0] for p in n.split()[:2])
    return (f'<svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag{hi}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="64" height="64" rx="32" fill="url(#ag{hi})"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/>'
            f'<text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">{ini}</text></svg>')


D("card-spotlight-team-grid", "Shared Spotlight Team Grid", CARD,
  "A grid of team cards lit by one shared spotlight: as the pointer moves, a soft glow and a bright rim travel across every card border at once, so neighbouring cards catch the edge of the same light.",
  ["cards", "grid", "spotlight", "team", "hover"],
  [("TEAM", "names, roles and avatar colour pairs"), ("rim (220px circle)", "size of the light on the borders"), ("glow (360px circle, #ffffff10)", "size and strength of the inner wash"),
   ("columns (3)", "grid columns; rows follow"), ("demo path", "the orbit the light follows before you touch it")],
  ".tg{width:min(94vw,820px);display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(6px,1.6vmin,14px)}"
  ".tc{--x:-999px;--y:-999px;position:relative;border-radius:clamp(12px,2vmin,18px);padding:clamp(10px,2.6vmin,22px);background:#12141b;overflow:hidden;display:flex;flex-direction:column;gap:clamp(4px,1.2vmin,10px);min-width:0}"
  ".tc::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(220px circle at var(--x) var(--y),#ffffffb8,#ffffff14 60%),#ffffff10;"
  "-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}"
  ".tc::after{content:'';position:absolute;inset:0;background:radial-gradient(360px circle at var(--x) var(--y),#ffffff10,transparent 50%);pointer-events:none}"
  ".av{width:clamp(28px,8vmin,56px);height:auto;flex:none}.tc b{display:block;font:400 clamp(13px,2.4vmin,18px)/1.15 " + SERIF + ";letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".tc small{display:block;font-size:clamp(10px,1.6vmin,12.5px);color:#9ea4b5;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".tc .ln{margin-top:auto;display:flex;gap:6px}.tc .ln a{font-size:clamp(9px,1.5vmin,11px);letter-spacing:.08em;text-transform:uppercase;color:#c9cede;text-decoration:none;padding:4px 8px;border-radius:99px;background:#ffffff0a;transition:background .3s}.tc .ln a:hover,.tc .ln a:focus-visible{background:#ffffff1c}"
  "@media (max-width:520px){.tc .ln{display:none}}",
  '<section class="tg" id="tg" aria-label="Team">' + ''.join(
      f'<article class="tc">{avatar(n, h)}<div><b>{n}</b><small>{r}</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article>' for n, r, h in TEAM)
  + '</section>',
  r'''const T=$$('.tc');function light(x,y){T.forEach(c=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',(x-r.left).toFixed(1)+'px');c.style.setProperty('--y',(y-r.top).toFixed(1)+'px')})}
addEventListener('pointermove',e=>light(e.clientX,e.clientY));
const g=$('#tg');let t=0,ax=0,ay=0;if(!RM)loop(dt=>{if(!LIVE)return;t+=dt;const r=g.getBoundingClientRect(),tx=r.left+r.width*(.5+.48*Math.sin(t*.55)),ty=r.top+r.height*(.5+.55*Math.sin(t*.9+.6));
 ax=ax?lerp(ax,tx,.08):tx;ay=ay?lerp(ay,ty,.08):ty;light(ax,ay)});else{const r=g.getBoundingClientRect();light(r.left+r.width*.3,r.top+r.height*.3)}''')

D("card-boarding-pass-unfold", "Unfolding Boarding Pass", CARD,
  "A paper boarding pass folded in thirds: open it and the lower panels swing down one after another on real 3D hinges, with shading that lifts as each fold flattens, revealing seat details and a perforated barcode stub.",
  ["cards", "3d", "fold", "ticket", "hinge"],
  [("--ph (26vh)", "height of each folded panel"), ("hinge timing (.85s, second panel +.32s)", "how the folds follow each other"), ("fold angle (178deg)", "how far each panel tucks behind"),
   ("fields", "passenger, flight, gate, seat and boarding values"), ("paper colours", "#f6f2ea face, #e4ddcf back")],
  ".bp{--ph:clamp(70px,26vh,124px);position:relative;width:min(92vw,430px);height:calc(var(--ph)*3);perspective:1100px;transform:translateY(var(--ph));transition:transform .9s " + EZ + "}.bp.open{transform:none}"
  ".pp{position:absolute;left:0;right:0;height:var(--ph);background:#f6f2ea;color:#1c1b19;padding:clamp(10px,2.4vmin,18px) clamp(14px,3vmin,22px);backface-visibility:hidden;-webkit-backface-visibility:hidden}"
  ".p1{top:0;border-radius:18px 18px 0 0;z-index:3;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 30px 60px -30px #000c}"
  ".h{position:absolute;left:0;right:0;height:var(--ph);transform-origin:50% 0;transform-style:preserve-3d;transition:transform .85s " + EZ + "}"
  ".h2{top:var(--ph);transform:rotateX(-178deg);transition-delay:.32s}.h3{top:100%;transform:rotateX(178deg);transition-delay:0s}"
  ".open .h2{transform:none;transition-delay:0s}.open .h3{transform:none;transition-delay:.32s}"
  ".h>.pp{top:0}.bk{position:absolute;inset:0;background:#e4ddcf;transform:rotateX(180deg);backface-visibility:hidden;-webkit-backface-visibility:hidden}.h3>.pp,.h3>.bk{border-radius:0 0 18px 18px}"
  ".pp::after{content:'';position:absolute;inset:0;background:linear-gradient(#0000,#0000004d);opacity:1;transition:opacity .85s " + EZ + ";pointer-events:none;border-radius:inherit}.open .pp::after{opacity:0}.p1::after{display:none}"
  ".rt{display:flex;align-items:center;justify-content:space-between;gap:10px}.cd{font:300 clamp(26px,8vmin,46px)/1 " + SANS + ";letter-spacing:-.03em}.cd small{display:block;font:500 clamp(9px,1.6vmin,11px) " + SANS + ";letter-spacing:.12em;text-transform:uppercase;color:#7a756b;margin-top:4px}"
  ".arc{flex:1;height:34px;min-width:40px}.arc path{fill:none;stroke:#b5ad9d;stroke-dasharray:3 4}.arc circle{fill:#1c1b19}"
  ".tp{display:flex;justify-content:space-between;align-items:center;font:600 clamp(8px,1.4vmin,10px) " + MONO + ";letter-spacing:.18em;text-transform:uppercase;color:#7a756b}"
  ".tp button{border:0;border-radius:99px;padding:5px 11px;background:#1c1b19;color:#f6f2ea;font:600 11px " + SANS + ";letter-spacing:.04em;text-transform:none}"
  ".fl{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(4px,1.4vmin,12px) 10px;height:100%;align-content:center}.fl div{min-width:0}.fl small{display:block;font:600 clamp(8px,1.3vmin,9.5px) " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#8a8478}"
  ".fl b{display:block;font:500 clamp(13px,2.8vmin,18px) " + SANS + ";white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".p3{display:flex;align-items:center;gap:14px;border-top:2px dashed #cfc7b6}.p3::before,.p3 .n2{content:'';position:absolute;top:-9px;left:-9px;width:16px;height:16px;border-radius:50%;background:#0b0c10}.p3 .n2{left:auto;right:-9px}"
  ".bc{flex:1;height:70%;min-width:0}.bc rect{fill:#1c1b19}.p3 p{margin:0;font:500 clamp(9px,1.6vmin,11px)/1.4 " + SANS + ";color:#6f6a60;max-width:9em}",
  '<div class="bp" id="bp"><section class="pp p1" aria-label="Flight summary"><div class="tp"><span>Boarding pass</span><button id="tg" aria-expanded="false" aria-controls="det">Details</button></div>'
  '<div class="rt"><div class="cd">LIS<small>Lisbon · 07:40</small></div><svg class="arc" viewBox="0 0 120 34" preserveAspectRatio="none" aria-hidden="true"><path d="M4 30 Q60 -8 116 30"/><circle cx="4" cy="30" r="3"/><circle cx="116" cy="30" r="3"/></svg><div class="cd" style="text-align:right">KEF<small>Reykjavik · 10:15</small></div></div></section>'
  '<div class="h h2" id="det"><section class="pp" aria-label="Seat details"><div class="fl">'
  + ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in [("Passenger", "A. Osei"), ("Flight", "NX 214"), ("Gate", "B12"), ("Seat", "14A"), ("Boards", "07:05"), ("Zone", "2")])
  + '</div></section><i class="bk"></i><div class="h h3"><section class="pp p3" aria-label="Barcode"><i class="n2"></i><svg class="bc" id="bc" viewBox="0 0 200 40" preserveAspectRatio="none" role="img" aria-label="Barcode"></svg><p>Scan at the gate. Doors close 15 min before departure.</p></section><i class="bk"></i></div></div></div>',
  r'''const bp=$('#bp'),tg=$('#tg');let s=7,x=0,h='';const rnd=()=>(s=(s*16807)%2147483647)/2147483647;while(x<196){const w=1+Math.floor(rnd()*3.2);h+=`<rect x="${x}" y="0" width="${w}" height="40"/>`;x+=w+1+Math.floor(rnd()*2.4)}$('#bc').innerHTML=h;
function set(o){bp.classList.toggle('open',o);tg.setAttribute('aria-expanded',o);tg.textContent=o?'Close':'Details'}
tg.onclick=()=>set(!bp.classList.contains('open'));if(RM)$$('.bp,.h,.pp').forEach(e=>e.style.transition='none');
later(()=>set(true),700);demo(()=>set(!bp.classList.contains('open')),3400);''')


def lens_layers():
    return ('<svg class="ly paint" id="lp" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg>'
            '<svg class="ly blue" id="lb" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg>')


D("card-lens-reveal-project", "Blueprint Lens Project Card", CARD,
  "A portfolio case-study card whose finished rendering hides its own blueprint: a glass lens follows the pointer and shows the measured line drawing underneath through a soft circular window that springs open on hover.",
  ["cards", "portfolio", "reveal", "clip-path", "svg"],
  [("GEO", "the shared shapes drawn once as paint and once as blueprint"), ("--r (88px)", "lens radius when open"), ("spring (.14)", "how closely the lens trails the pointer"),
   ("blueprint colours", "#0e2a4a paper, #cfe3ff lines"), ("caption text", "case study number, title and summary")],
  ".pc{width:min(92vw,560px);border-radius:22px;background:#f3f1ec;color:#191815;overflow:hidden;box-shadow:0 40px 80px -40px #000d}"
  ".im{position:relative;height:min(58vh,330px);overflow:hidden;cursor:none;touch-action:none}.ly{position:absolute;inset:0;width:100%;height:100%}"
  ".blue{clip-path:circle(var(--r,0px) at var(--x,50%) var(--y,50%))}"
  ".ring{position:absolute;left:0;top:0;width:calc(var(--r,0px)*2);height:calc(var(--r,0px)*2);border-radius:50%;transform:translate(calc(var(--x,50%) - var(--r,0px)),calc(var(--y,50%) - var(--r,0px)));"
  "box-shadow:inset 0 0 0 1.5px #ffffffd0,inset 0 0 22px #ffffff50,0 12px 30px -8px #0008;pointer-events:none}"
  ".ring b{position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);font:600 10px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#fff;background:#0e2a4acc;padding:3px 7px;border-radius:6px;white-space:nowrap;opacity:calc(var(--o,0))}"
  ".cap{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;padding:clamp(12px,3vmin,22px)}.cap small{font:600 10px " + MONO + ";letter-spacing:.18em;text-transform:uppercase;color:#8a857a}"
  ".cap h2{margin:4px 0 4px;font:400 clamp(18px,4vmin,28px)/1.1 " + SERIF + ";letter-spacing:-.015em}.cap p{margin:0;font-size:clamp(11px,1.9vmin,13.5px);color:#5e5a52;max-width:34ch}"
  ".cap a{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#191815;color:#f3f1ec;text-decoration:none;transition:transform .4s " + EZ + "}.cap a:hover,.cap a:focus-visible{transform:rotate(-45deg)}"
  "@media (max-height:300px){.cap p{display:none}}",
  '<article class="pc"><div class="im" id="im">' + lens_layers() + '<i class="ring" id="ring"><b>Blueprint</b></i></div>'
  '<div class="cap"><div><small>Case study 04</small><h2>Harbor Residence</h2><p>A cliffside house stepped into three cantilevered volumes, opening every room to the sea.</p></div><a href="#" aria-label="View project">&#8594;</a></div></article>',
  r'''const im=$('#im');
const GEO=[['r',90,250,260,70],['r',300,190,300,60],['r',220,250,250,80],['r',470,250,140,80],['c',640,120,44],['p','M0 330 C160 300 260 340 400 330 S650 300 800 320 L800 500 L0 500Z'],['r',340,340,220,22],['t',150,300,28],['t',190,312,20],['t',680,290,34]];
function draw(el,blue){const N='http://www.w3.org/2000/svg';let h='';
 if(blue){h+='<defs><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#ffffff14"/></pattern></defs><rect width="800" height="500" fill="#0e2a4a"/><rect width="800" height="500" fill="url(#gp)"/>'}
 else{h+='<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d8c4"/><stop offset=".7" stop-color="#f6e7d3"/></linearGradient><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c9a96"/><stop offset="1" stop-color="#3f5d5c"/></linearGradient></defs><rect width="800" height="500" fill="url(#sk)"/><rect y="300" width="800" height="200" fill="url(#sea)"/>'}
 const st='fill="none" stroke="#cfe3ff" stroke-width="1.6"';const fills=['#2a2723','#ece6dc','#3a3530','#d9d1c4'];let fi=0;
 GEO.forEach(g=>{const[k,...a]=g;if(k==='r')h+=blue?`<rect x="${a[0]}" y="${a[1]}" width="${a[2]}" height="${a[3]}" ${st}/><line x1="${a[0]}" y1="${a[1]-10}" x2="${a[0]+a[2]}" y2="${a[1]-10}" stroke="#7fb0ff" stroke-width="1"/><text x="${a[0]+a[2]/2}" y="${a[1]-14}" fill="#9cc4ff" font-size="11" font-family="monospace" text-anchor="middle">${(a[2]/24).toFixed(1)} m</text>`:`<rect x="${a[0]}" y="${a[1]}" width="${a[2]}" height="${a[3]}" fill="${fills[fi++%4]}"/><rect x="${a[0]+8}" y="${a[1]+a[3]*.25}" width="${a[2]-16}" height="${a[3]*.45}" fill="#f7d9a8" opacity=".55"/>`;
  else if(k==='c')h+=blue?`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" ${st} stroke-dasharray="4 5"/><path d="M${a[0]-60} ${a[1]}h120M${a[0]} ${a[1]-60}v120" stroke="#7fb0ff" stroke-width=".8"/>`:`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" fill="#f4b183"/>`;
  else if(k==='p')h+=blue?`<path d="${a[0]}" ${st}/>`:`<path d="${a[0]}" fill="#5b5145"/>`;
  else if(k==='t')h+=blue?`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" ${st}/><line x1="${a[0]}" y1="${a[1]}" x2="${a[0]}" y2="${a[1]+a[2]+16}" stroke="#cfe3ff"/>`:`<circle cx="${a[0]}" cy="${a[1]}" r="${a[2]}" fill="#4d6b4f"/><rect x="${a[0]-2}" y="${a[1]+a[2]-4}" width="4" height="20" fill="#3a3028"/>`});
 if(blue)h+='<text x="24" y="476" fill="#9cc4ff" font-size="12" font-family="monospace" letter-spacing="2">SECTION A-A · 1:200</text>';el.innerHTML=h}
draw($('#lp'),false);draw($('#lb'),true);
let x=0,y=0,tx=0,ty=0,r=0,tr=0;const R=()=>Math.min(88,im.clientHeight*.3);
im.addEventListener('pointermove',e=>{const b=im.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;tr=R()});im.addEventListener('pointerleave',()=>tr=0);im.addEventListener('pointerdown',e=>{const b=im.getBoundingClientRect();tx=e.clientX-b.left;ty=e.clientY-b.top;tr=R()});
let t=0;loop(dt=>{t+=dt;if(LIVE){const w=im.clientWidth,h=im.clientHeight;tx=w*(.5+.36*Math.sin(t*.6));ty=h*(.5+.28*Math.sin(t*1.05+.8));tr=R()}
 const k=RM?1:.14;x=lerp(x||tx,tx,k);y=lerp(y||ty,ty,k);r=lerp(r,tr,RM?1:.1);im.style.setProperty('--x',x.toFixed(1)+'px');im.style.setProperty('--y',y.toFixed(1)+'px');im.style.setProperty('--r',r.toFixed(1)+'px');im.style.setProperty('--o',(r/R()).toFixed(2))});''',
  bg="#0d0e10")

QUO = [("The new identity did something rare: it made a forty-year-old company feel like it had only just started.", "Hana Ellery", "Head of Brand, a furniture maker", "#c9a27e"),
       ("They treated our launch like a film premiere. Every frame had a reason to be there.", "Jonas Petrov", "Founder, an audio hardware studio", "#8fb5a8"),
       ("Clear thinking, calm delivery and not a single missed date across nine months.", "Priya Raman", "VP Product, a travel platform", "#a6a0d6"),
       ("Our sign-ups doubled in a month, and the site still feels quiet and confident.", "Mateo Ruiz", "COO, a learning nonprofit", "#d69a9a")]

D("card-testimonial-shuffle", "Shuffling Testimonial Deck", CARD,
  "Testimonials on a deck of paper-toned cards: the top card slides off to the side, tucks behind the pile and the rest step forward, with a serif quote, a star rating and a dot index that keeps pace.",
  ["cards", "testimonials", "deck", "carousel", "shuffle"],
  [("QUO", "quote, name, role and accent colour of each card"), ("shuffle (.95s)", "duration of the slide-out and tuck"), ("depth step (12px, 4%)", "offset and shrink of each card behind"),
   ("auto-advance (3.6s)", "demo cadence before you interact"), ("arrow keys", "previous and next")],
  ".dk{position:relative;width:min(90vw,520px);height:min(70vh,300px)}"
  ".qc{position:absolute;inset:0;border-radius:22px;padding:clamp(14px,3.6vmin,30px);background:#f5f1ea;color:#1d1b18;display:flex;flex-direction:column;justify-content:space-between;"
  "box-shadow:0 1px 0 #fff inset,0 30px 60px -30px #000c;transition:transform .7s " + EZ + ",opacity .5s;transform-origin:50% 100%}"
  ".qc .st{color:var(--a);letter-spacing:3px;font-size:13px}.qc blockquote{margin:0;font:400 clamp(15px,3.4vmin,24px)/1.32 " + SERIF + ";letter-spacing:-.01em;overflow:hidden}"
  ".qc blockquote::before{content:'\\201C';display:block;font-size:2.2em;line-height:.6;color:var(--a);margin-bottom:6px}"
  ".who{display:flex;align-items:center;gap:12px}.who i{flex:none;width:clamp(28px,6vmin,40px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 30% 30%,#fff8,transparent 55%),var(--a);display:grid;place-items:center;font:600 13px " + SANS + ";font-style:normal;color:#1d1b18}"
  ".who b{display:block;font-size:clamp(12px,2vmin,14px)}.who small{display:block;font-size:clamp(10px,1.7vmin,12px);color:#6b665d}"
  ".ct{display:flex;justify-content:space-between;align-items:center;width:min(90vw,520px);margin-top:clamp(14px,3vh,26px)}.ct button{width:40px;height:40px;border-radius:50%;border:1px solid #ffffff30;background:#ffffff08;color:#eee;transition:background .3s}.ct button:hover{background:#ffffff1a}"
  ".dots{display:flex;gap:6px}.dots i{width:6px;height:6px;border-radius:99px;background:#ffffff40;transition:width .5s " + EZ + ",background .5s}.dots i.on{width:22px;background:#f5f1ea}"
  ".col{display:flex;flex-direction:column;align-items:center}@media (max-height:300px){.qc .st{display:none}}",
  '<div class="col"><div class="dk" id="dk" role="region" aria-roledescription="carousel" aria-label="Client testimonials">'
  + ''.join(f'<figure class="qc" style="--a:{a}" aria-label="{i + 1} of {len(QUO)}"><span class="st" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>{q}</blockquote><figcaption class="who"><i>{"".join(p[0] for p in n.split())}</i><span><b>{n}</b><small>{r}</small></span></figcaption></figure>' for i, (q, n, r, a) in enumerate(QUO))
  + '</div><div class="ct"><button id="pv" aria-label="Previous testimonial">&#8592;</button><div class="dots" id="dots" aria-hidden="true"></div><button id="nx" aria-label="Next testimonial">&#8594;</button></div></div>',
  r'''const Q=$$('.qc'),N=Q.length;let order=Q.map((_,i)=>i),busy=false;$('#dots').innerHTML=Q.map(()=>'<i></i>').join('');const DT=$$('#dots i');
const pos=p=>`translateY(${-p*12}px) scale(${1-p*.04})`;
function layout(){order.forEach((ci,p)=>{const q=Q[ci];q.style.zIndex=N-p;q.style.transform=pos(p);q.style.opacity=p>2?0:1;q.setAttribute('aria-hidden',p!==0)});DT.forEach((d,i)=>d.classList.toggle('on',i===order[0]))}
function next(){if(busy)return;busy=true;const top=Q[order[0]];order.push(order.shift());
 if(RM){layout();busy=false;return}
 top.animate([{transform:pos(0),zIndex:N},{transform:'translate(-78%,-6%) rotate(-8deg)',zIndex:N,offset:.45},{transform:'translate(-60%,-10%) rotate(-6deg)',zIndex:0,offset:.5},{transform:pos(N-1),zIndex:0}],{duration:950,easing:'cubic-bezier(.65,0,.35,1)'});
 setTimeout(layout,0);setTimeout(()=>busy=false,950)}
function prev(){if(busy)return;busy=true;const ci=order.pop();order.unshift(ci);const c=Q[ci];
 if(RM){layout();busy=false;return}
 c.animate([{transform:pos(N-1),zIndex:0},{transform:'translate(60%,-10%) rotate(6deg)',zIndex:0,offset:.5},{transform:'translate(70%,-6%) rotate(7deg)',zIndex:N+1,offset:.55},{transform:pos(0),zIndex:N+1}],{duration:950,easing:'cubic-bezier(.65,0,.35,1)'});
 setTimeout(layout,0);setTimeout(()=>busy=false,950)}
layout();$('#nx').onclick=next;$('#pv').onclick=prev;addEventListener('keydown',e=>{if(e.key==='ArrowRight')next();if(e.key==='ArrowLeft')prev()});
demo(next,3600);''')

TRK = [("Glasshouse", "Odile Moreau", 214, "#e8b77c", "#7a4a2c"), ("Northern Line", "The Quiet Year", 188, "#9cc9c0", "#1f4b47"), ("Satellite Hymn", "Kasimir Vale", 243, "#c7b3f2", "#3b2d6e")]

D("card-now-playing-vinyl", "Now Playing Vinyl Card", CARD,
  "A music player card where the record slides out from behind the sleeve and spins while a track plays, with a scrubbable progress bar, a gentle equaliser and the whole palette shifting to each new cover.",
  ["cards", "music", "player", "vinyl", "media-controls"],
  [("TRK", "title, artist, length in seconds and the two sleeve colours"), ("slide (46%)", "how far the record comes out when playing"), ("spin (2.4s per turn)", "record speed"),
   ("progress", "drag or arrow keys on the bar to scrub"), ("palette transition (.8s)", "how the card retints between tracks")],
  ".np{--a:#e8b77c;--b:#7a4a2c;width:min(94vw,520px);display:flex;align-items:center;gap:clamp(14px,4vmin,34px);padding:clamp(12px,3vmin,22px);padding-right:clamp(14px,4vmin,28px);border-radius:24px;"
  "background:linear-gradient(135deg,color-mix(in srgb,var(--b) 55%,#111),#121215 70%);box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000;transition:background .8s}"
  ".cv{position:relative;flex:none;width:clamp(96px,30vmin,180px);aspect-ratio:1}"
  ".vy{position:absolute;inset:4%;border-radius:50%;background:radial-gradient(circle,var(--a) 0 15%,#111 15.5% 17%,transparent 17.5%),repeating-radial-gradient(circle,#161616 0 1.5px,#222 2px 3px),#111;"
  "box-shadow:0 10px 30px #0009;transition:transform .9s " + EZ + "}.vy::after{content:'';position:absolute;inset:0;border-radius:50%;background:conic-gradient(from 30deg,transparent,#ffffff18 10%,transparent 22%,transparent 50%,#ffffff12 60%,transparent 72%)}"
  ".vy i{position:absolute;inset:0;border-radius:50%;animation:sp 2.4s linear infinite;animation-play-state:paused}.vy i::before{content:'';position:absolute;left:50%;top:38%;width:3px;height:6%;background:#0006;border-radius:2px}"
  ".play .vy{transform:translateX(46%)}.play .vy i{animation-play-state:running}@keyframes sp{to{transform:rotate(1turn)}}"
  ".sl{position:absolute;inset:0;border-radius:8px;background:radial-gradient(90% 70% at 25% 20%,color-mix(in srgb,var(--a) 85%,#fff),transparent 60%),linear-gradient(150deg,var(--a),var(--b));box-shadow:0 18px 36px -12px #000c,inset 0 0 0 1px #ffffff20;overflow:hidden;transition:background .8s}"
  ".sl::before{content:'';position:absolute;width:62%;aspect-ratio:1;right:-14%;bottom:-14%;border-radius:50%;border:1.5px solid #ffffff60}.sl::after{content:'';position:absolute;left:10%;top:12%;width:26%;height:4%;background:#ffffffaa;border-radius:2px;box-shadow:0 10px 0 -1px #ffffff60}"
  ".inf{flex:1;min-width:0;padding-left:clamp(0px,8vmin,46px);transition:padding .9s " + EZ + "}.inf small{font:600 10px " + MONO + ";letter-spacing:.18em;text-transform:uppercase;color:#a9a7b0;display:flex;align-items:center;gap:8px}"
  ".eq{display:inline-flex;gap:2px;align-items:flex-end;height:10px}.eq i{width:2px;height:30%;background:var(--a);border-radius:1px}.play .eq i{animation:eq .9s ease-in-out infinite alternate}.eq i:nth-child(2){animation-delay:-.3s}.eq i:nth-child(3){animation-delay:-.6s}@keyframes eq{to{height:100%}}"
  ".inf h2{margin:8px 0 2px;font:400 clamp(18px,4.4vmin,28px)/1.1 " + SERIF + ";letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.inf p{margin:0;font-size:clamp(11px,2vmin,13.5px);color:#bdbbc5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}"
  ".pg{margin-top:clamp(10px,2.6vmin,18px);height:18px;display:flex;align-items:center;cursor:pointer;touch-action:none}.pg b{position:relative;display:block;width:100%;height:3px;border-radius:2px;background:#ffffff24}"
  ".pg b i{position:absolute;left:0;top:0;bottom:0;width:var(--p,0%);border-radius:2px;background:var(--a);transition:background .8s}.pg b i::after{content:'';position:absolute;right:-5px;top:-4px;width:11px;height:11px;border-radius:50%;background:#fff;box-shadow:0 2px 6px #0008}"
  ".tm{display:flex;justify-content:space-between;font:11px " + MONO + ";color:#9d9ba6}.cl{display:flex;align-items:center;gap:clamp(6px,2vmin,14px);margin-top:clamp(6px,1.6vmin,12px)}"
  ".cl button{border:0;background:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:#e9e8ee}.cl button svg{width:18px;height:18px;fill:currentColor}"
  ".cl .pp{width:44px;height:44px;background:#f1f0f5;color:#16151a;transition:transform .3s " + EZ + "}.cl .pp:active{transform:scale(.92)}",
  '<article class="np" id="np" aria-label="Music player"><div class="cv" aria-hidden="true"><div class="vy"><i></i></div><div class="sl"></div></div>'
  '<div class="inf"><small><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><span id="stt">Paused</span></small><h2 id="ti"></h2><p id="ar"></p>'
  '<div class="pg" id="pg" role="slider" tabindex="0" aria-label="Seek" aria-valuemin="0"><b><i></i></b></div><div class="tm"><span id="t0">0:00</span><span id="t1">0:00</span></div>'
  '<div class="cl"><button id="pv" aria-label="Previous track"><svg viewBox="0 0 24 24"><path d="M6 5h2v14H6zM20 5v14L9 12z"/></svg></button>'
  '<button class="pp" id="pp" aria-label="Play"><svg viewBox="0 0 24 24" id="ppi"><path d="M8 5v14l11-7z"/></svg></button>'
  '<button id="nx" aria-label="Next track"><svg viewBox="0 0 24 24"><path d="M16 5h2v14h-2zM4 5v14l11-7z"/></svg></button></div></div></article>',
  r'''const TRK=''' + json.dumps(TRK) + r''',np=$('#np'),pg=$('#pg');let ti=0,pos=0,playing=false;
const fmt=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function load(i){ti=(i+TRK.length)%TRK.length;const[t,a,len,c1,c2]=TRK[ti];pos=0;np.style.setProperty('--a',c1);np.style.setProperty('--b',c2);$('#ti').textContent=t;$('#ar').textContent=a;$('#t1').textContent=fmt(len);pg.setAttribute('aria-valuemax',len);paint()}
function paint(){const len=TRK[ti][2];pg.style.setProperty('--p',(pos/len*100).toFixed(2)+'%');$('#t0').textContent=fmt(pos);pg.setAttribute('aria-valuenow',Math.floor(pos));pg.setAttribute('aria-valuetext',fmt(pos)+' of '+fmt(len))}
function play(p){playing=p;np.classList.toggle('play',p);$('#pp').setAttribute('aria-label',p?'Pause':'Play');$('#ppi').innerHTML=p?'<path d="M7 5h4v14H7zM13 5h4v14h-4z"/>':'<path d="M8 5v14l11-7z"/>';$('#stt').textContent=p?'Now playing':'Paused'}
$('#pp').onclick=()=>play(!playing);$('#nx').onclick=()=>load(ti+1);$('#pv').onclick=()=>pos>3?(pos=0,paint()):load(ti-1);
function seek(e){const r=pg.getBoundingClientRect();pos=clamp((e.clientX-r.left)/r.width,0,1)*TRK[ti][2];paint()}
pg.addEventListener('pointerdown',e=>{pg.setPointerCapture(e.pointerId);seek(e);pg.onpointermove=seek});pg.addEventListener('pointerup',()=>pg.onpointermove=null);
pg.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){pos=Math.min(TRK[ti][2],pos+5);paint()}if(e.key==='ArrowLeft'){pos=Math.max(0,pos-5);paint()}});
load(0);let acc=0;loop(dt=>{if(!playing)return;pos+=dt*(LIVE?6:1);if(pos>=TRK[ti][2]){load(ti+1)}acc+=dt;if(acc>.25){acc=0;paint()}});
later(()=>play(true),600);let k=0;demo(()=>{k++;if(k%3===0)load(ti+1);else if(k%7===0)play(!playing);else if(!playing)play(true)},2600);''')

# ============================================================================ CHARTS & DATA
# Invented sample data throughout. Each chart animates in, honours reduced motion and
# carries a text summary for screen readers.
CBG = "radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%)"
CC = (".cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}"
      ".cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 " + SERIF + ";letter-spacing:-.01em}"
      ".cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}"
      ".seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}")


def C(slug, name, summary, tags, params, style, html, js, bg=CBG):
    D(slug, name, CHART, summary, tags, params, CC + style, html, js, bg=bg)


SK_NODES = [("Search", 0, "#8fb3ff"), ("Paid", 0, "#f0a6ca"), ("Referral", 0, "#f6c98b"), ("Social", 0, "#8fdcc1"),
            ("Home", 1, "#c9ced9"), ("Pricing", 1, "#c9ced9"), ("Docs", 1, "#c9ced9"),
            ("Trial", 2, "#7fe0b0"), ("Signup", 2, "#9fd0ff"), ("Left", 2, "#6b7285")]
SK_LINKS = [(0, 4, 200), (0, 6, 140), (0, 5, 80), (1, 5, 160), (1, 4, 100), (2, 4, 90), (2, 6, 70), (3, 4, 110), (3, 5, 30),
            (4, 7, 140), (4, 9, 360), (5, 7, 120), (5, 8, 110), (5, 9, 40), (6, 7, 60), (6, 8, 30), (6, 9, 120)]

C("chart-sankey-flow", "Sankey Flow Diagram",
  "A three-stage Sankey diagram of visitors flowing from traffic sources through landing pages to outcomes: ribbons draw in stage by stage, and pointing at any node or ribbon isolates its whole path while the rest recede.",
  ["chart", "sankey", "flow", "svg", "funnel"],
  [("SK_NODES", "label, column and colour of each node"), ("SK_LINKS", "source, target and value of each ribbon"), ("node gap (12)", "vertical space between nodes in a column"),
   ("curvature (.5)", "how far the ribbon control points sit between columns"), ("draw-in (stagger 220ms per column)", "entrance pacing")],
  ".sk path.l{fill:none;stroke-opacity:.34;transition:stroke-opacity .45s,opacity .45s}.sk path.l.on{stroke-opacity:.72}.sk .dim path.l:not(.on){stroke-opacity:.08}"
  ".sk rect{transition:opacity .45s}.sk .dim rect:not(.on){opacity:.3}.sk text{font:12px " + SANS + ";fill:#dfe3ee;paint-order:stroke;stroke:#10131b;stroke-width:4px;stroke-linejoin:round}.sk text tspan{fill:#8b93a8;font-size:11px}"
  ".sk .dim text:not(.on){opacity:.35}.sk path.l{stroke-dasharray:1;stroke-dashoffset:1;animation:dr 1.1s " + EZ + " forwards;animation-delay:var(--d)}@keyframes dr{to{stroke-dashoffset:0}}"
  "@media (prefers-reduced-motion:reduce){.sk path.l{stroke-dashoffset:0}}",
  '<div class="cc"><header><h2>Where visitors go</h2><span>Sessions, last 30 days · sample data</span></header><svg class="sk" id="sv" viewBox="0 0 680 320" role="img" aria-labelledby="sks"><title id="sks"></title><g id="g"></g></svg></div>',
  r'''const NODES=''' + json.dumps(SK_NODES) + r''',LINKS=''' + json.dumps(SK_LINKS) + r''';const W=680,H=320,NW=12,GAP=12,PAD=8,COLX=[110,334,558];
const nd=NODES.map(([n,c,col],i)=>({i,n,c,col,in:0,out:0,v:0}));LINKS.forEach(([s,t,v])=>{nd[s].out+=v;nd[t].in+=v});nd.forEach(d=>d.v=Math.max(d.in,d.out));
const cols=[0,1,2].map(c=>nd.filter(d=>d.c===c));const k=Math.min(...cols.map(cs=>(H-2*PAD-GAP*(cs.length-1))/cs.reduce((a,d)=>a+d.v,0)));
cols.forEach(cs=>{const tot=cs.reduce((a,d)=>a+d.v*k,0)+GAP*(cs.length-1);let y=(H-tot)/2;cs.forEach(d=>{d.x=COLX[d.c];d.y=y;d.h=d.v*k;d.so=0;d.ti=0;y+=d.h+GAP})});
const L=LINKS.map(([s,t,v])=>({s:nd[s],t:nd[t],v,w:v*k}));
L.slice().sort((a,b)=>a.t.y-b.t.y).forEach(l=>{l.y0=l.s.y+l.s.so+l.w/2;l.s.so+=l.w});L.slice().sort((a,b)=>a.s.y-b.s.y).forEach(l=>{l.y1=l.t.y+l.t.ti+l.w/2;l.t.ti+=l.w});
let h='';L.forEach((l,i)=>{const x0=l.s.x+NW,x1=l.t.x,xm=(x0+x1)/2;h+=`<path class="l" data-i="${i}" pathLength="1" style="--d:${(l.s.c*220+i*18)}ms" stroke="${l.s.c===0?l.s.col:l.t.col}" stroke-width="${l.w.toFixed(2)}" d="M${x0} ${l.y0.toFixed(1)}C${xm} ${l.y0.toFixed(1)} ${xm} ${l.y1.toFixed(1)} ${x1} ${l.y1.toFixed(1)}"><title>${l.s.n} to ${l.t.n}: ${l.v}</title></path>`});
nd.forEach(d=>{h+=`<rect data-n="${d.i}" x="${d.x}" y="${d.y.toFixed(1)}" width="${NW}" height="${d.h.toFixed(1)}" rx="3" fill="${d.col}" tabindex="0" aria-label="${d.n}: ${d.v}"/>`;
 const lx=d.c===2?d.x+NW+8:d.c===0?d.x-8:d.x+NW+8,an=d.c===0?'end':'start';h+=`<text data-t="${d.i}" x="${lx}" y="${(d.y+d.h/2+4).toFixed(1)}" text-anchor="${an}">${d.n} <tspan>${d.v}</tspan></text>`});
const g=$('#g');g.innerHTML=h;$('#sks').textContent='Sankey: '+L.map(l=>l.s.n+' to '+l.t.n+' '+l.v).join(', ');
const P=$$('path.l',g),R=$$('rect',g),T=$$('text',g);
function focusSet(links,nodes){g.classList.toggle('dim',!!links);P.forEach((p,i)=>p.classList.toggle('on',!!links&&links.has(i)));R.forEach((r,i)=>r.classList.toggle('on',!!nodes&&nodes.has(i)));T.forEach((t,i)=>t.classList.toggle('on',!!nodes&&nodes.has(i)))}
function pathOf(n){const ls=new Set(),ns=new Set([n]);const walk=(id,dir)=>L.forEach((l,i)=>{if(dir>0&&l.s.i===id){ls.add(i);ns.add(l.t.i);walk(l.t.i,1)}if(dir<0&&l.t.i===id){ls.add(i);ns.add(l.s.i);walk(l.s.i,-1)}});walk(n,1);walk(n,-1);return[ls,ns]}
function linkPath(i){const l=L[i],[a,an]=pathOf(l.s.i),[b,bn]=pathOf(l.t.i);const ls=new Set([i]),ns=new Set([l.s.i,l.t.i]);
 L.forEach((m,j)=>{if(m.t.i===l.s.i&&l.s.c===1)ls.add(j),ns.add(m.s.i);if(m.s.i===l.t.i&&l.t.c===1)ls.add(j),ns.add(m.t.i)});return[ls,ns]}
R.forEach((r,i)=>{const on=()=>focusSet(...pathOf(i));r.addEventListener('pointerenter',on);r.addEventListener('focus',on);r.addEventListener('pointerleave',()=>focusSet());r.addEventListener('blur',()=>focusSet())});
P.forEach((p,i)=>{p.addEventListener('pointerenter',()=>focusSet(...linkPath(i)));p.addEventListener('pointerleave',()=>focusSet())});
const seq=[0,1,5,7,9,2,6,3,-1];let q=0;later(()=>demo(()=>{const n=seq[q++%seq.length];n<0?focusSet():focusSet(...pathOf(n))},1700),1600);''')

LIK = [("The onboarding was easy to follow", [4, 9, 14, 41, 32]), ("I can find what I need quickly", [9, 18, 21, 34, 18]), ("Pricing feels fair for the value", [14, 22, 24, 28, 12]),
       ("Support answers within a day", [3, 7, 16, 38, 36]), ("I would recommend it to a colleague", [6, 10, 18, 36, 30]), ("The mobile app is reliable", [18, 24, 20, 26, 12])]
LIK2 = [[3, 6, 12, 42, 37], [6, 14, 20, 38, 22], [10, 20, 26, 30, 14], [5, 9, 18, 36, 32], [4, 8, 16, 38, 34], [12, 18, 22, 32, 16]]

C("chart-diverging-likert", "Diverging Survey Bars",
  "Survey answers as diverging stacked bars centred on neutral: disagreement grows left and agreement right, rows can be re-sorted by net score with a smooth slide, and switching survey waves morphs every segment into place.",
  ["chart", "likert", "diverging", "survey", "sort"],
  [("LIK / LIK2", "statements and the five answer shares for each wave"), ("DOMAIN (±80%)", "how much of the track a side may fill"), ("colours", "two coral shades, neutral grey, two teal shades"),
   ("row height (14% of the chart)", "row spacing; rows slide with transform"), ("sort", "statement order or net agreement")],
  ".lk{position:relative;height:clamp(130px,50vh,300px)}.rw{position:absolute;left:0;right:0;height:calc(100%/6);display:flex;align-items:center;gap:12px;transition:transform .8s " + EZ + "}"
  ".rw .q{flex:0 0 36%;font-size:clamp(10px,1.9vmin,13px);color:#cfd5e4;text-align:right;line-height:1.25;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}"
  ".rw .tr{position:relative;flex:1;height:58%;min-height:10px}.rw .tr i{position:absolute;top:0;bottom:0;left:50%;width:0;transition:left .9s " + EZ + ",width .9s " + EZ + "}"
  ".rw .tr i:first-child{border-radius:5px 0 0 5px}.rw .tr i:last-child{border-radius:0 5px 5px 0}.rw .nt{flex:0 0 3.2em;font:600 clamp(10px,1.8vmin,12px) " + MONO + ";color:#9fe3c9;text-align:right}.rw .nt.ng{color:#ffb3a7}"
  ".rw .tr::after{content:'';position:absolute;left:50%;top:-22%;bottom:-22%;width:1px;background:#ffffff59}"
  ".lg{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:clamp(8px,2vmin,14px);font-size:11px;color:#9aa2b6}.lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}"
  ".ctl{display:flex;gap:8px;flex-wrap:wrap}@media (max-height:320px){.lg{display:none}}",
  '<div class="cc"><header><h2>How customers feel</h2><div class="ctl"><div class="seg" id="wv" role="group" aria-label="Survey wave"><button aria-pressed="true">Spring</button><button aria-pressed="false">Autumn</button></div>'
  '<div class="seg" id="so" role="group" aria-label="Sort rows"><button aria-pressed="true">As asked</button><button aria-pressed="false">By net</button></div></div></header>'
  '<div class="lk" id="lk"></div><div class="lg" aria-hidden="true">'
  + ''.join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in [("#e8735f", "Strongly disagree"), ("#f2ab9c", "Disagree"), ("#5d6476", "Neutral"), ("#8fd6bd", "Agree"), ("#36b38a", "Strongly agree")])
  + '</div><p class="sr" id="sm" aria-live="polite"></p></div>',
  r'''const LIK=''' + json.dumps(LIK) + r''',LIK2=''' + json.dumps(LIK2) + r''',COL=['#e8735f','#f2ab9c','#5d6476','#8fd6bd','#36b38a'],DOM=80;const lk=$('#lk');let wave=0,byNet=false;
const rows=LIK.map(([q])=>{const r=document.createElement('div');r.className='rw';r.innerHTML=`<span class="q">${q}</span><span class="tr">${COL.map(c=>`<i style="background:${c}"></i>`).join('')}</span><span class="nt"></span>`;lk.appendChild(r);return r});
function vals(i){return wave?LIK2[i]:LIK[i][1]}const net=v=>v[3]+v[4]-v[0]-v[1];
function render(){const ord=rows.map((_,i)=>i);if(byNet)ord.sort((a,b)=>net(vals(b))-net(vals(a)));
 ord.forEach((ri,p)=>{rows[ri].style.transform=`translateY(${p*100}%)`});
 rows.forEach((r,i)=>{const v=vals(i),S=$$('.tr i',r),sc=x=>50+x/DOM*50;let left=-(v[0]+v[1]+v[2]/2);v.forEach((p,j)=>{S[j].style.left=sc(left)+'%';S[j].style.width=(p/DOM*50)+'%';S[j].title=p+'%';left+=p});
  const n=net(v),e=$('.nt',r);e.textContent=(n>0?'+':'')+n;e.classList.toggle('ng',n<0)});
 $('#sm').textContent=(wave?'Autumn':'Spring')+' wave. '+LIK.map(([q],i)=>q+': net '+net(vals(i))).join('; ')}
function seg(id,fn){$$('button',$(id)).forEach((b,i)=>b.onclick=()=>{$$('button',$(id)).forEach((x,j)=>x.setAttribute('aria-pressed',i===j));fn(i);render()})}
seg('#wv',i=>wave=i);seg('#so',i=>byNet=!!i);
rows.forEach(r=>$$('.tr i',r).forEach(s=>{s.style.left='50%';s.style.width='0'}));requestAnimationFrame(()=>requestAnimationFrame(render));
let k=0;demo(()=>{k++;const b=k%2?$$('#so button')[byNet?0:1]:$$('#wv button')[wave?0:1];b.click()},2800);''')

C("chart-candlestick-live", "Live Candlestick Chart",
  "A canvas candlestick chart that ticks in real time: the newest candle breathes as the price moves, a fresh one opens every few seconds, the scale glides to fit and a crosshair reads out open, high, low and close.",
  ["chart", "candlestick", "finance", "canvas", "realtime"],
  [("N (42)", "candles on screen"), ("TICK (240ms) / PER (14 ticks)", "update rate and ticks per candle"), ("vol (.9)", "size of each random step"),
   ("up / down colours", "#4fd1a5 and #ff7a8a"), ("scale glide (.08)", "how quickly the y-axis follows the range")],
  ".wrap{position:relative}.wrap canvas{display:block;width:100%;height:clamp(120px,52vh,320px);touch-action:none;cursor:crosshair}"
  ".ohlc{display:flex;gap:12px;font:12px " + MONO + ";color:#8b93a8;margin-top:8px;flex-wrap:wrap}.ohlc b{color:#e9ecf5;font-weight:500}.px{font:500 clamp(18px,4vmin,26px) " + MONO + ";letter-spacing:-.02em}.px small{font-size:.5em;margin-left:8px}",
  '<div class="cc"><header><div><h2>Index NX-40</h2><span class="px" id="px"></span></div><span>Sample feed · 5s candles</span></header><div class="wrap"><canvas id="cv" role="img" aria-label="Live candlestick chart of sample prices"></canvas></div><div class="ohlc" id="oh" aria-live="off"></div></div>',
  r'''const cv=$('#cv'),g=cv.getContext('2d'),N=42,PER=14;let dpr=1,W=0,H=0;
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);
let price=1840,C=[],tick=0;function rnd(){return(Math.random()+Math.random()+Math.random()-1.5)}
for(let i=0;i<N;i++){const o=price;let h=o,l=o;for(let j=0;j<PER;j++){price+=rnd()*.9*3+(Math.sin(i/7)*.4);h=Math.max(h,price);l=Math.min(l,price)}C.push({o,h,l,c:price,v:20+Math.random()*60})}
let lo=Math.min(...C.map(c=>c.l)),hi=Math.max(...C.map(c=>c.h)),hov=-1;
function step(){const c=C[C.length-1];price+=rnd()*.9*3;c.c=price;c.h=Math.max(c.h,price);c.l=Math.min(c.l,price);c.v+=Math.random()*4;if(++tick%PER===0){C.push({o:price,h:price,l:price,c:price,v:4});if(C.length>N)C.shift()}}
setInterval(()=>{if(!document.hidden)step()},240);
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();hov=clamp(Math.floor((e.clientX-r.left)/(r.width-56)*N),0,C.length-1)});cv.addEventListener('pointerleave',()=>hov=-1);
const UP='#4fd1a5',DN='#ff7a8a';let shown=-2;
loop(()=>{const tl=Math.min(...C.map(c=>c.l)),th=Math.max(...C.map(c=>c.h)),pad=(th-tl)*.12+1;lo=lerp(lo,tl-pad,RM?1:.08);hi=lerp(hi,th+pad,RM?1:.08);
 const PW=W-56,VH=H*.16,CH=H-VH-6,Y=v=>(hi-v)/(hi-lo)*CH,bw=PW/N;g.clearRect(0,0,W,H);
 g.strokeStyle='#ffffff0d';g.fillStyle='#6f7890';g.font='11px ui-monospace,monospace';g.lineWidth=1;const raw=(hi-lo)/4,mag=Math.pow(10,Math.floor(Math.log10(raw))),nn=raw/mag,stp=(nn<1.5?1:nn<3.5?2:nn<7.5?5:10)*mag;
 for(let v=Math.ceil(lo/stp)*stp;v<hi;v+=stp){const y=Math.round(Y(v))+.5;g.beginPath();g.moveTo(0,y);g.lineTo(PW,y);g.stroke();g.fillText(v.toFixed(0),PW+8,y+4)}
 const vm=Math.max(...C.map(c=>c.v));C.forEach((c,i)=>{const x=i*bw+bw/2,up=c.c>=c.o;g.fillStyle=up?UP:DN;g.strokeStyle=g.fillStyle;g.globalAlpha=hov>=0&&hov!==i?.45:1;
  g.beginPath();g.moveTo(Math.round(x)+.5,Y(c.h));g.lineTo(Math.round(x)+.5,Y(c.l));g.stroke();const y0=Y(Math.max(c.o,c.c)),y1=Y(Math.min(c.o,c.c));g.fillRect(x-bw*.32,y0,bw*.64,Math.max(1,y1-y0));
  g.globalAlpha=(hov>=0&&hov!==i?.2:.35);g.fillRect(x-bw*.32,H-c.v/vm*VH,bw*.64,c.v/vm*VH)});g.globalAlpha=1;
 const last=C[C.length-1],ly=Y(last.c);g.setLineDash([3,4]);g.strokeStyle='#ffffff55';g.beginPath();g.moveTo(0,ly);g.lineTo(PW,ly);g.stroke();g.setLineDash([]);
 g.fillStyle=last.c>=last.o?UP:DN;g.beginPath();g.roundRect?g.roundRect(PW+2,ly-10,54,20,5):g.rect(PW+2,ly-10,54,20);g.fill();g.fillStyle='#0b0d12';g.fillText(last.c.toFixed(1),PW+7,ly+4);
 if(hov>=0){const x=hov*bw+bw/2;g.strokeStyle='#ffffff40';g.beginPath();g.moveTo(Math.round(x)+.5,0);g.lineTo(Math.round(x)+.5,H);g.stroke()}
 const sel=hov>=0?hov:C.length-1;if(sel!==shown||tick%4===0){shown=sel;const c=C[sel],f=v=>v.toFixed(1);$('#oh').innerHTML=`O <b>${f(c.o)}</b> H <b>${f(c.h)}</b> L <b>${f(c.l)}</b> C <b>${f(c.c)}</b>`;
  const ch=last.c-C[0].o;$('#px').innerHTML=`${f(last.c)}<small style="color:${ch>=0?UP:DN}">${ch>=0?'+':''}${(ch/C[0].o*100).toFixed(2)}%</small>`}});
let d=0;demo(()=>{d=(d+1)%60;hov=d<20?-1:Math.round(N*.25+(d-20)/40*N*.7)%C.length},120);_stop.push(()=>hov=-1);''')

TMD = [("People", "#8fb3ff", [("Engineering", 610), ("Design", 420), ("Research", 180), ("Operations", 140)]),
       ("Space", "#f6c98b", [("Rent", 260), ("Utilities", 60), ("Furniture", 50)]),
       ("Tools", "#8fdcc1", [("Cloud", 140), ("Software", 120), ("Hardware", 90)]),
       ("Growth", "#f0a6ca", [("Ads", 150), ("Events", 80), ("Content", 70)])]

C("chart-treemap-drill", "Zoomable Treemap",
  "A squarified treemap of a studio budget: choose any category and the whole map zooms so that category fills the frame, its line items growing into readable tiles, then a breadcrumb or Escape zooms back out.",
  ["chart", "treemap", "zoom", "drill-down", "budget"],
  [("TMD", "categories, colours and line items with values"), ("zoom (.9s " + "ease-out-expo)", "duration and curve of the drill"), ("label threshold (70x34px)", "smallest tile that shows a label"),
   ("tile gap (2px)", "space between tiles"), ("shade step (14%)", "how much darker each item in a category gets")],
  ".tm{position:relative;height:clamp(120px,56vh,330px);border-radius:12px;overflow:hidden;background:#0c0f16}"
  ".lf{position:absolute;padding:8px;border:0;border-radius:6px;text-align:left;color:#0d1017;overflow:hidden;transition:left .9s " + EZ + ",top .9s " + EZ + ",width .9s " + EZ + ",height .9s " + EZ + ",opacity .6s,filter .3s}"
  ".lf:hover,.lf:focus-visible{filter:brightness(1.12)}.lf b{display:block;font:600 clamp(11px,1.9vmin,13px) " + SANS + ";white-space:nowrap;overflow:hidden;text-overflow:ellipsis;transition:opacity .4s}"
  ".lf.tl{padding-top:32px}.lf small{display:block;font:12px " + MONO + ";opacity:.75;transition:opacity .4s}.lf.q b,.lf.q small{opacity:0}"
  ".cl{position:absolute;pointer-events:none;padding:6px 9px;transition:left .9s " + EZ + ",top .9s " + EZ + ",opacity .5s}.cl span{font:600 10px " + MONO + ";letter-spacing:.16em;text-transform:uppercase;color:#0d1017;background:#ffffffc8;padding:3px 7px;border-radius:5px}"
  ".tm.z .cl{opacity:0}.bc{display:flex;gap:6px;align-items:center;font-size:13px;color:#8b93a8}.bc button{border:0;background:none;padding:2px 0;color:#e9ecf5;text-decoration:underline;text-underline-offset:3px}.bc button[disabled]{text-decoration:none;color:#8b93a8;cursor:default}",
  '<div class="cc"><header><h2>Studio budget</h2><nav class="bc" aria-label="Treemap level"><button id="up" disabled>All spending</button><span id="crumb"></span></nav></header><div class="tm" id="tm" role="group" aria-label="Budget treemap"></div><p class="sr" id="sm" aria-live="polite"></p></div>',
  r'''const TMD=''' + json.dumps(TMD) + r''',tm=$('#tm');let focus=-1,CR=[],LR=[];
const total=TMD.reduce((a,c)=>a+c[2].reduce((s,x)=>s+x[1],0),0);
const LF=[],CL=[];TMD.forEach(([cn,col,items],ci)=>{const c=document.createElement('div');c.className='cl';c.innerHTML=`<span>${cn}</span>`;tm.appendChild(c);CL.push(c);
 items.forEach(([n,v],k)=>{const b=document.createElement('button');b.className='lf';b.style.background=`color-mix(in srgb,${col} ${100-k*14}%,#10131b)`;b.innerHTML=`<b>${n}</b><small>$${v}k</small>`;b.setAttribute('aria-label',`${cn}, ${n}: $${v}k`);b.onclick=()=>zoom(focus===ci?-1:ci);tm.appendChild(b);LF.push({b,ci,v})})});
function squarify(items,x,y,w,h){const out=[],rest=items.slice().sort((a,b)=>b.v-a.v),tot=rest.reduce((s,i)=>s+i.v,0),sc=w*h/tot;let row=[];
 const worst=(r,len)=>{const s=r.reduce((a,i)=>a+i.v*sc,0),mx=Math.max(...r.map(i=>i.v*sc)),mn=Math.min(...r.map(i=>i.v*sc));return Math.max(len*len*mx/(s*s),s*s/(len*len*mn))};
 const lay=()=>{const s=row.reduce((a,i)=>a+i.v*sc,0);if(w>=h){const cw=s/h;let yy=y;row.forEach(i=>{const hh=i.v*sc/cw;out.push({i,x,y:yy,w:cw,h:hh});yy+=hh});x+=cw;w-=cw}else{const ch=s/w;let xx=x;row.forEach(i=>{const ww=i.v*sc/ch;out.push({i,x:xx,y,w:ww,h:ch});xx+=ww});y+=ch;h-=ch}row=[]};
 while(rest.length){const len=Math.min(w,h),it=rest[0];if(!row.length||worst(row.concat(it),len)<=worst(row,len)){row.push(it);rest.shift()}else lay()}if(row.length)lay();return out}
function layout(){const W=tm.clientWidth,H=tm.clientHeight;CR=[];LR=[];
 squarify(TMD.map((c,ci)=>({ci,v:c[2].reduce((s,x)=>s+x[1],0)})),0,0,W,H).forEach(r=>{CR[r.i.ci]=r;
  const its=LF.map((l,j)=>({j,v:l.v,ci:l.ci})).filter(l=>l.ci===r.i.ci);squarify(its,r.x,r.y,r.w,r.h).forEach(q=>LR[q.i.j]=q)});apply()}
function apply(){const W=tm.clientWidth,H=tm.clientHeight,f=focus>=0?CR[focus]:{x:0,y:0,w:W,h:H},sx=W/f.w,sy=H/f.h,M=r=>({x:(r.x-f.x)*sx,y:(r.y-f.y)*sy,w:r.w*sx,h:r.h*sy});
 LF.forEach((l,j)=>{const r=M(LR[j]),b=l.b;b.style.left=(r.x+1).toFixed(1)+'px';b.style.top=(r.y+1).toFixed(1)+'px';b.style.width=Math.max(0,r.w-2).toFixed(1)+'px';b.style.height=Math.max(0,r.h-2).toFixed(1)+'px';
  const vis=focus<0||l.ci===focus;b.style.opacity=vis?1:0;b.tabIndex=vis?0:-1;const tl=focus<0&&r.y-M(CR[l.ci]).y<4&&r.x-M(CR[l.ci]).x<4;b.classList.toggle('tl',tl);b.classList.toggle('q',r.w<70||r.h<(tl?60:34))});
 CL.forEach((c,ci)=>{const r=M(CR[ci]);c.style.left=r.x+'px';c.style.top=r.y+'px'});tm.classList.toggle('z',focus>=0);
 $('#up').disabled=focus<0;$('#crumb').textContent=focus>=0?'/ '+TMD[focus][0]:'';
 $('#sm').textContent=focus<0?'All spending, $'+total+'k: '+TMD.map(c=>c[0]+' $'+c[2].reduce((s,x)=>s+x[1],0)+'k').join(', '):TMD[focus][0]+': '+TMD[focus][2].map(x=>x[0]+' $'+x[1]+'k').join(', ')}
function zoom(ci){focus=ci;apply()}$('#up').onclick=()=>zoom(-1);addEventListener('keydown',e=>{if(e.key==='Escape')zoom(-1)});
if(RM)LF.forEach(l=>l.b.style.transition='none');layout();addEventListener('resize',layout);
const seq=[0,-1,2,-1,1,-1,3,-1];let q=0;demo(()=>zoom(seq[q++%seq.length]),2300);''')

HRS_A = [14, 11, 9, 8, 8, 10, 18, 34, 42, 38, 33, 30, 31, 29, 27, 26, 30, 44, 58, 61, 52, 40, 28, 19]
HRS_B = [18, 15, 12, 10, 9, 9, 11, 16, 24, 32, 38, 41, 43, 40, 37, 35, 36, 42, 50, 54, 50, 42, 33, 24]

C("chart-radial-hours", "Radial Hour Chart",
  "Twenty-four bars arranged like a clock face show energy use through the day: they grow outward in a sweeping stagger, glow warmer as values rise, and pointing at an hour reads its value in the centre.",
  ["chart", "radial", "polar", "clock", "svg"],
  [("HRS_A / HRS_B", "weekday and weekend values for each hour"), ("inner / outer radius (64 / 176)", "the hole and the longest bar"), ("wedge (11 of 15 degrees)", "bar width per hour"),
   ("cool / warm colours", "#4a6fd1 to #ffcf7a by value"), ("sweep stagger (22ms per hour)", "entrance timing")],
  ".rd{display:grid;place-items:center}.rd svg{width:min(100%,calc(96vh - 110px));max-height:none}.rd path{transition:opacity .3s;cursor:pointer}.rd .dim path:not(.on){opacity:.35}"
  ".rd text{font:11px " + MONO + ";fill:#7d859b;text-anchor:middle}.rd .big{font:300 34px " + SANS + ";fill:#eef1f8;letter-spacing:-.03em}.rd .lab{font:11px " + SANS + ";fill:#8b93a8}.rd circle{fill:none;stroke:#ffffff10}",
  '<div class="cc"><header><h2>Energy through the day</h2><div class="seg" id="sg" role="group" aria-label="Day type"><button aria-pressed="true">Weekday</button><button aria-pressed="false">Weekend</button></div></header>'
  '<div class="rd"><svg id="sv" viewBox="0 0 400 400" role="img" aria-labelledby="rds"><title id="rds"></title><g id="g"></g><text class="big" id="cv" x="200" y="204"></text><text class="lab" id="cl" x="200" y="226"></text></svg></div></div>',
  r'''const A=''' + json.dumps(HRS_A) + r''',B=''' + json.dumps(HRS_B) + r''',g=$('#g'),NS='http://www.w3.org/2000/svg',R0=64,R1=176,MX=64;let D=A,cur=A.map(()=>0),hov=-1;
g.innerHTML=[R0,R0+(R1-R0)/2,R1].map(r=>`<circle cx="200" cy="200" r="${r}"/>`).join('')+[0,6,12,18].map(h=>{const a=(h/24)*Math.PI*2-Math.PI/2;return `<text x="${200+Math.cos(a)*(R1+14)}" y="${200+Math.sin(a)*(R1+14)+4}">${String(h).padStart(2,'0')}</text>`}).join('');
const P=A.map((_,i)=>{const p=document.createElementNS(NS,'path');p.setAttribute('tabindex','0');g.appendChild(p);const on=()=>{hov=i;show()},off=()=>{hov=-1;show()};p.addEventListener('pointerenter',on);p.addEventListener('focus',on);p.addEventListener('pointerleave',off);p.addEventListener('blur',off);return p});
function arc(i,r){const a0=(i/24)*Math.PI*2-Math.PI/2-(5.5/360)*Math.PI*2,a1=a0+(11/360)*Math.PI*2,c=Math.cos,s=Math.sin,X=(a,rr)=>(200+c(a)*rr).toFixed(2),Y=(a,rr)=>(200+s(a)*rr).toFixed(2);
 return `M${X(a0,R0)} ${Y(a0,R0)}L${X(a0,r)} ${Y(a0,r)}A${r} ${r} 0 0 1 ${X(a1,r)} ${Y(a1,r)}L${X(a1,R0)} ${Y(a1,R0)}A${R0} ${R0} 0 0 0 ${X(a0,R0)} ${Y(a0,R0)}Z`}
const mix=k=>{const a=[74,111,209],b=[255,207,122];return 'rgb('+a.map((v,j)=>Math.round(v+(b[j]-v)*k)).join(',')+')'};
function draw(){cur.forEach((v,i)=>{const r=R0+Math.max(.5,v/MX*(R1-R0));P[i].setAttribute('d',arc(i,r));P[i].setAttribute('fill',mix(clamp(v/MX,0,1)));P[i].classList.toggle('on',i===hov)});$('#g').classList.toggle('dim',hov>=0)}
function show(){draw();const tot=D.reduce((a,b)=>a+b,0);if(hov>=0){$('#cv').textContent=D[hov]+' kWh';$('#cl').textContent='at '+String(hov).padStart(2,'0')+':00'}else{$('#cv').textContent=tot+' kWh';$('#cl').textContent='across the day'}}
function go(nd){D=nd;$('#rds').textContent='Energy by hour: '+D.map((v,i)=>i+':00 '+v).join(', ');const from=cur.slice(),t0=performance.now(),dur=RM?0:900;
 (function st(n){const t=n-t0;cur=from.map((f,i)=>{const k=dur?clamp((t-i*22)/dur,0,1):1;return f+(D[i]-f)*(1-Math.pow(1-k,4))});show();if(dur&&t<dur+24*22)requestAnimationFrame(st)})(t0);if(!dur){cur=D.slice();show()}}
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));go(i?B:A)});go(A);
let k=0;demo(()=>{k++;if(k%5===0){$$('#sg button')[D===A?1:0].click();hov=-1}else{hov=(hov<0?17:hov+1)%24;show()}},1300);_stop.push(()=>{hov=-1;show()});''')

C("chart-beeswarm-settle", "Settling Beeswarm",
  "One dot per request drops into a beeswarm and jostles into place with light collision physics, so you can see the shape of each region's response times; switch between one combined swarm and three regional rows and every dot travels to its new home.",
  ["chart", "beeswarm", "distribution", "physics", "canvas"],
  [("GROUPS", "region names, colours, mean and spread of the sample"), ("PER (60)", "dots per region"), ("pull x / y (.09 / .03)", "how hard dots chase their value and their row"),
   ("damping (.8)", "how quickly the swarm calms"), ("collision passes (2)", "how strictly dots avoid overlap")],
  ".bw canvas{display:block;width:100%;height:clamp(120px,52vh,310px);touch-action:none}.ft{display:flex;justify-content:space-between;align-items:center;margin-top:8px;font-size:12px;color:#8b93a8}",
  '<div class="cc"><header><h2>Response times</h2><div class="seg" id="sg" role="group" aria-label="Grouping"><button aria-pressed="false">Combined</button><button aria-pressed="true">By region</button></div></header>'
  '<div class="bw"><canvas id="cv" role="img" aria-label="Beeswarm of response times by region, sample data"></canvas></div><div class="ft"><span id="tip">Point at a dot for its value</span><span>milliseconds · sample data</span></div></div>',
  r'''const GROUPS=[['North','#8fb3ff',120,28],['Central','#8fdcc1',165,40],['South','#f0a6ca',210,55]],PER=60,cv=$('#cv'),g=cv.getContext('2d');let dpr=1,W=0,H=0,split=true,hov=-1;
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0)}size();addEventListener('resize',size);
const nrm=()=>{let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
let P=[];function sample(){P=[];GROUPS.forEach(([n,c,m,s],gi)=>{for(let i=0;i<PER;i++){const v=clamp(m+nrm()*s,40,380);P.push({gi,v,x:W*(.1+Math.random()*.8),y:-20-Math.random()*H,vx:0,vy:0})}})}sample();
const L=70,X=v=>L+(v-40)/(380-40)*(W-L-14),rowY=gi=>split?24+(gi+.5)*(H-48)/3:H/2-10;
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));split=!!i});
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top;let b=-1,bd=196;P.forEach((p,i)=>{const d=(p.x-mx)**2+(p.y-my)**2;if(d<bd){bd=d;b=i}});hov=b});cv.addEventListener('pointerleave',()=>hov=-1);
loop(()=>{const r=clamp(W/150,2.4,4.6),D2=(r*2+1)**2;
 const iters=RM?40:1;for(let it=0;it<iters;it++){P.forEach(p=>{p.vx+=(X(p.v)-p.x)*.09;p.vy+=(rowY(p.gi)-p.y)*.03;p.vx*=.8;p.vy*=.8;p.x+=p.vx;p.y+=p.vy});
 for(let pass=0;pass<2;pass++)for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const a=P[i],b=P[j],dx=b.x-a.x,dy=b.y-a.y,d2=dx*dx+dy*dy;if(d2<D2&&d2>1e-6){const d=Math.sqrt(d2),o=(r*2+1-d)/2,ux=dx/d,uy=dy/d;a.x-=ux*o*.3;b.x+=ux*o*.3;a.y-=uy*o;b.y+=uy*o}}}
 g.clearRect(0,0,W,H);g.font='11px ui-monospace,monospace';g.fillStyle='#6f7890';g.strokeStyle='#ffffff10';
 for(let v=50;v<=350;v+=50){const x=Math.round(X(v))+.5;g.beginPath();g.moveTo(x,8);g.lineTo(x,H-18);g.stroke();g.fillText(v,x-10,H-4)}
 g.font='12px system-ui,sans-serif';GROUPS.forEach(([n,c,m],gi)=>{const y=rowY(gi);if(split){g.fillStyle='#cfd5e4';g.fillText(n,4,y+4)}
  const vs=P.filter(p=>p.gi===gi).map(p=>p.v).sort((a,b)=>a-b),md=vs[vs.length>>1];if(split){g.strokeStyle=c;g.globalAlpha=.6;g.beginPath();g.moveTo(X(md),y-(H-48)/6+6);g.lineTo(X(md),y+(H-48)/6-6);g.stroke();g.globalAlpha=1}});
 if(!split){g.fillStyle='#cfd5e4';g.fillText('All',4,H/2-6)}
 P.forEach((p,i)=>{g.fillStyle=GROUPS[p.gi][1];g.globalAlpha=hov>=0&&i!==hov?.55:.95;g.beginPath();g.arc(p.x,p.y,i===hov?r+2:r,0,7);g.fill()});g.globalAlpha=1;
 if(hov>=0){const p=P[hov];g.strokeStyle='#fff';g.lineWidth=1.5;g.beginPath();g.arc(p.x,p.y,r+3.5,0,7);g.stroke();g.lineWidth=1;$('#tip').textContent=GROUPS[p.gi][0]+': '+Math.round(p.v)+' ms'}});
let k=0;demo(()=>{k++;if(k%3===0){$$('#sg button')[split?0:1].click()}else if(k%7===0)sample();else{hov=Math.floor(Math.random()*P.length)}},1800);_stop.push(()=>hov=-1);''')

SLP = [("Harbourside", 62, 71, 48, 63), ("Old Market", 74, 69, 35, 39), ("Riverbend", 51, 66, 60, 72), ("North Hill", 58, 55, 72, 70),
       ("Canal Quarter", 80, 84, 28, 41), ("Elm Park", 45, 52, 77, 81), ("Station Row", 67, 58, 22, 30), ("Westgate", 39, 47, 54, 50)]

C("chart-slope-compare", "Slope Comparison Chart",
  "A slope chart comparing eight neighbourhoods between two surveys: lines draw from the earlier score to the later one, rises and falls take their own colours, labels nudge apart so none collide, and choosing a row isolates its line.",
  ["chart", "slope", "comparison", "svg", "labels"],
  [("SLP", "name and the two scores for each of two metrics"), ("x positions (190 / 450)", "where the two columns sit"), ("label spacing (15)", "minimum vertical gap the label solver keeps"),
   ("rise / fall colours", "#7fe0b0 and #ff9a8a"), ("morph (900ms)", "transition when the metric changes")],
  ".sl text{font:12px " + SANS + ";fill:#cfd5e4;transition:opacity .35s}.sl text.v{font:12px " + MONO + ";fill:#8b93a8}.sl line.ln{stroke-width:2.2;stroke-linecap:round;transition:opacity .35s,stroke-width .35s}"
  ".sl circle{transition:opacity .35s}.sl .hd{font:600 11px " + MONO + ";letter-spacing:.16em;fill:#6f7890;text-transform:uppercase}.sl .dim .r:not(.on){opacity:.16}.sl .r.on line.ln{stroke-width:3.4}.sl .r{cursor:pointer}",
  '<div class="cc"><header><h2>Neighbourhood scores</h2><div class="seg" id="sg" role="group" aria-label="Metric"><button aria-pressed="true">Walkability</button><button aria-pressed="false">Green space</button></div></header>'
  '<svg class="sl" id="sv" viewBox="0 0 640 330" role="img" aria-labelledby="sls"><title id="sls"></title><text class="hd" x="190" y="18" text-anchor="middle">2021</text><text class="hd" x="450" y="18" text-anchor="middle">2025</text>'
  '<line x1="190" x2="190" y1="28" y2="318" stroke="#ffffff14"/><line x1="450" x2="450" y1="28" y2="318" stroke="#ffffff14"/><g id="g"></g></svg></div>',
  r'''const SLP=''' + json.dumps(SLP) + r''',g=$('#g'),NS='http://www.w3.org/2000/svg',XL=190,XR=450,Y0=40,Y1=310;let m=0,cur=SLP.map(()=>[50,50]),hov=-1;
const Y=v=>Y1-(v-20)/(90-20)*(Y1-Y0);
const R=SLP.map((s,i)=>{const e=document.createElementNS(NS,'g');e.setAttribute('class','r');e.setAttribute('tabindex','0');e.innerHTML='<line class="ln"/><circle r="4"/><circle r="4"/><text text-anchor="end"></text><text class="v" text-anchor="end"></text><text></text><text class="v"></text>';g.appendChild(e);
 const on=()=>{hov=i;paint()},off=()=>{hov=-1;paint()};e.addEventListener('pointerenter',on);e.addEventListener('focus',on);e.addEventListener('pointerleave',off);e.addEventListener('blur',off);return e});
function spread(ys){const o=ys.map((y,i)=>({y,i})).sort((a,b)=>a.y-b.y);for(let it=0;it<30;it++)for(let k=1;k<o.length;k++){const d=o[k].y-o[k-1].y;if(d<15){const p=(15-d)/2;o[k].y+=p;o[k-1].y-=p}}const out=[];o.forEach(q=>out[q.i]=q.y);return out}
function paint(){const yl=cur.map(c=>Y(c[0])),yr=cur.map(c=>Y(c[1])),ll=spread(yl),lr=spread(yr);
 R.forEach((e,i)=>{const[a,b]=cur[i],col=b>=a?'#7fe0b0':'#ff9a8a',[ln,c1,c2,t1,v1,t2,v2]=e.children;
  ln.setAttribute('x1',XL);ln.setAttribute('x2',XR);ln.setAttribute('y1',yl[i]);ln.setAttribute('y2',yr[i]);ln.setAttribute('stroke',col);
  c1.setAttribute('cx',XL);c1.setAttribute('cy',yl[i]);c2.setAttribute('cx',XR);c2.setAttribute('cy',yr[i]);c1.setAttribute('fill',col);c2.setAttribute('fill',col);
  t1.setAttribute('x',XL-40);t1.setAttribute('y',ll[i]+4);t1.textContent=SLP[i][0];v1.setAttribute('x',XL-12);v1.setAttribute('y',ll[i]+4);v1.textContent=Math.round(a);
  v2.setAttribute('x',XR+12);v2.setAttribute('y',lr[i]+4);v2.textContent=Math.round(b);t2.setAttribute('x',XR+40);t2.setAttribute('y',lr[i]+4);t2.textContent=SLP[i][0];
  e.classList.toggle('on',i===hov);e.setAttribute('aria-label',`${SLP[i][0]}: ${Math.round(a)} to ${Math.round(b)}`)});g.classList.toggle('dim',hov>=0)}
function go(k){m=k;const to=SLP.map(s=>[s[1+m*2],s[2+m*2]]),from=cur.map(c=>c.slice());$('#sls').textContent=['Walkability','Green space'][m]+', 2021 to 2025: '+SLP.map((s,i)=>s[0]+' '+to[i][0]+' to '+to[i][1]).join(', ');
 tween(900,e=>{cur=from.map((f,i)=>[lerp(f[0],to[i][0],e),lerp(f[1],to[i][1],e)]);paint()})}
$$('#sg button').forEach((b,i)=>b.onclick=()=>{$$('#sg button').forEach((x,j)=>x.setAttribute('aria-pressed',i===j));go(i)});go(0);
let k=0;demo(()=>{k++;if(k%6===0){hov=-1;$$('#sg button')[m?0:1].click()}else{hov=(hov+1)%SLP.length;paint()}},1500);_stop.push(()=>{hov=-1;paint()});''')

# ============================================================================ IMAGE & MEDIA
# No photos: every picture is a seeded landscape painted at runtime on a canvas.
MBG = "#08090c"


def M(slug, name, summary, tags, params, style, html, js, bg=MBG, center=True):
    D(slug, name, MEDIA, summary, tags, params, style, html, SCENE + js, bg=bg, center=center)


CHAP = [("I", "The Long Coast", "Forty miles of shoreline, walked in a single autumn.", 3, 0), ("II", "Salt Country", "Where the marsh gives way to white flats.", 8, 1),
        ("III", "Red Hours", "The last light, held for as long as it would stay.", 14, 2), ("IV", "Pine Valley", "A week without a road in sight.", 21, 3), ("V", "Night Shore", "Low tide under a cold, clear sky.", 30, 5)]

M("media-letterbox-carousel", "Cinematic Letterbox Carousel",
  "A full-bleed chapter carousel framed like a film: the letterbox bars close to a cut between scenes and open on the next, the frame drifts in from a slight zoom, and each title rises from behind a mask with its chapter numeral.",
  ["media", "carousel", "cinematic", "letterbox", "fullscreen"],
  [("CHAP", "numeral, title, line and scene seed of each chapter"), ("aspect (2.39)", "frame ratio the bars open to"), ("cut (.7s)", "how long the bars take to close and open"),
   ("drift (scale 1.08 to 1, 7s)", "slow push-in on each new frame"), ("HOLD (5.2s)", "time per chapter while the demo runs")],
  ".lb{position:fixed;inset:0;overflow:hidden;--bh:max(7vh,calc((100vh - 100vw/2.39)/2))}.im{position:absolute;inset:0;background:center/cover no-repeat;opacity:0;transform:scale(1.08);transition:opacity .01s .7s,transform 7s cubic-bezier(.2,.6,.2,1)}"
  ".im.on{opacity:1;transform:scale(1);transition:opacity .01s,transform 7s cubic-bezier(.2,.6,.2,1)}.im::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#000a,#0000 55%),linear-gradient(0deg,#0008,#0000 40%)}"
  ".bar{position:absolute;left:0;right:0;height:var(--bh);background:#050506;z-index:3;transition:height .7s cubic-bezier(.75,0,.2,1)}.bar.t{top:0}.bar.b{bottom:0}.cut .bar{height:50.5vh}"
  ".ti{position:absolute;left:clamp(16px,6vw,80px);bottom:calc(var(--bh) + clamp(10px,5vh,48px));z-index:2;max-width:min(80vw,640px)}"
  ".ti small,.ti h2,.ti p{display:block;overflow:hidden;margin:0}.ti small span{display:block;font:600 clamp(9px,1.4vmin,12px) " + MONO + ";letter-spacing:.32em;text-transform:uppercase;color:#e8dcc8}"
  ".ti h2 span{display:block;font:400 clamp(26px,7.5vmin,84px)/1.02 " + SERIF + ";letter-spacing:-.02em;color:#f7f3ec;padding-bottom:.08em}.ti p span{display:block;font-size:clamp(11px,2vmin,16px);color:#d6d2cb;margin-top:6px}"
  ".ti span{transform:translateY(110%);transition:transform .9s " + EZ + "}.ti.in span{transform:none}.ti.in h2 span{transition-delay:.08s}.ti.in p span{transition-delay:.16s}"
  ".nv{position:absolute;left:0;right:0;bottom:0;height:var(--bh);z-index:4;display:flex;align-items:center;gap:clamp(8px,2vw,18px);padding:0 clamp(16px,6vw,80px);transition:opacity .3s}.cut .nv{opacity:0}"
  ".nv button{flex:none;width:30px;height:30px;border-radius:50%;border:1px solid #ffffff38;background:none;color:#eee;font-size:13px}.tk{flex:1;display:flex;gap:6px}.tk i{flex:1;height:2px;background:#ffffff26;border-radius:1px;overflow:hidden}"
  ".tk i b{display:block;height:100%;width:0;background:#f0e6d6}.tk i.done b{width:100%}.tc{font:11px " + MONO + ";color:#a8a49c;letter-spacing:.1em}"
  ".hd{position:absolute;top:0;left:0;right:0;height:var(--bh);z-index:4;display:flex;align-items:center;justify-content:space-between;padding:0 clamp(16px,6vw,80px);font:600 10px " + MONO + ";letter-spacing:.3em;text-transform:uppercase;color:#8e8a83}",
  '<section class="lb" id="lb" aria-roledescription="carousel" aria-label="Chapters"><div class="im" id="ia"></div><div class="im" id="ib"></div><i class="bar t"></i><i class="bar b"></i>'
  '<header class="hd"><span>A film in five parts</span><span id="tc0">00:00:00</span></header>'
  '<div class="ti" id="ti" aria-live="polite"><small><span id="no"></span></small><h2><span id="hd"></span></h2><p><span id="sb"></span></p></div>'
  '<div class="nv"><button id="pv" aria-label="Previous chapter">&#8592;</button><div class="tk" id="tk" aria-hidden="true"></div><button id="nx" aria-label="Next chapter">&#8594;</button><span class="tc" id="ct"></span></div></section>',
  r'''const CHAP=''' + json.dumps(CHAP) + r''',lb=$('#lb'),L=[$('#ia'),$('#ib')],ti=$('#ti'),HOLD=5200;let cur=-1,lay=0,busy=false,t0=performance.now();
const IMGS=CHAP.map(c=>sceneURL(1600,680,c[3],c[4]));$('#tk').innerHTML=CHAP.map(()=>'<i><b></b></i>').join('');const TK=$$('#tk i');
function show(i){cur=(i+CHAP.length)%CHAP.length;const c=CHAP[cur];lay^=1;L[lay].style.backgroundImage=`url(${IMGS[cur]})`;L[lay].style.zIndex=1;L[lay^1].style.zIndex=0;L[lay^1].classList.remove('on');void L[lay].offsetWidth;L[lay].classList.add('on');
 $('#no').textContent='Chapter '+c[0];$('#hd').textContent=c[1];$('#sb').textContent=c[2];$('#ct').textContent=String(cur+1).padStart(2,'0')+' / '+String(CHAP.length).padStart(2,'0');
 TK.forEach((t,k)=>{t.classList.toggle('done',k<cur);t.firstChild.style.width=k<cur?'100%':'0'});t0=performance.now();requestAnimationFrame(()=>ti.classList.add('in'))}
function go(i){if(busy)return;busy=true;ti.classList.remove('in');if(RM){show(i);busy=false;return}lb.classList.add('cut');setTimeout(()=>{show(i);lb.classList.remove('cut');setTimeout(()=>busy=false,700)},760)}
$('#nx').onclick=()=>go(cur+1);$('#pv').onclick=()=>go(cur-1);addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
show(0);let tc=0;loop(dt=>{tc+=dt;const s=Math.floor(tc),f=Math.floor((tc%1)*24);$('#tc0').textContent='00:'+String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')+':'+String(f).padStart(2,'0');
 if(LIVE&&!busy){const p=clamp((performance.now()-t0)/HOLD,0,1);TK[cur].firstChild.style.width=(p*100)+'%';if(p>=1)go(cur+1)}else if(!LIVE)TK[cur].firstChild.style.width='0'});''',
  center=False)

M("media-water-ripple-photo", "Water Ripple Photo",
  "A still landscape you can touch like the surface of a pond: the pointer leaves a wake and each tap drops a stone, with a real height-field ripple simulation bending and catching light across the picture.",
  ["media", "canvas", "ripple", "simulation", "interactive"],
  [("SW x SH (360 x 225)", "simulation and render resolution"), ("damping (.975)", "how long ripples last"), ("refraction (.06)", "how far the picture bends under a wave"),
   ("highlight (.35)", "light caught on wave slopes"), ("drop (r 6, strength 520)", "size and force of a tap; the wake uses r 3, strength 140")],
  ".fr{position:relative;width:min(94vw,900px);aspect-ratio:16/10;max-height:90vh;border-radius:18px;overflow:hidden;box-shadow:0 40px 80px -40px #000;touch-action:none;cursor:crosshair}"
  ".fr canvas{position:absolute;inset:0;width:100%;height:100%}.cp{position:absolute;left:clamp(12px,3vmin,24px);bottom:clamp(12px,3vmin,22px);pointer-events:none;color:#fff;text-shadow:0 1px 12px #0008}"
  ".cp small{display:block;font:600 10px " + MONO + ";letter-spacing:.24em;text-transform:uppercase;opacity:.8}.cp b{display:block;font:400 clamp(18px,4.2vmin,34px) " + SERIF + ";letter-spacing:-.01em;margin-top:2px}",
  '<div class="fr" id="fr"><canvas id="cv" role="img" aria-label="Landscape with a rippling water surface"></canvas><div class="cp"><small>Still water · No. 07</small><b>Touch the surface</b></div></div>',
  r'''const cv=$('#cv'),g=cv.getContext('2d'),fr=$('#fr'),SW=360,SH=225;cv.width=SW;cv.height=SH;
const src=scene(SW,SH,11,1).getContext('2d').getImageData(0,0,SW,SH).data,out=g.createImageData(SW,SH),od=out.data;let A=new Float32Array(SW*SH),B=new Float32Array(SW*SH),act=0;
function drop(x,y,r,s){x=Math.round(x);y=Math.round(y);for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++){const d=i*i+j*j;if(d>r*r)continue;const xx=x+i,yy=y+j;if(xx>0&&xx<SW-1&&yy>0&&yy<SH-1)A[yy*SW+xx]+=s*(1-d/(r*r))}act=360}
function step(){for(let y=1;y<SH-1;y++){let i=y*SW+1;for(let x=1;x<SW-1;x++,i++)B[i]=((A[i-1]+A[i+1]+A[i-SW]+A[i+SW])*.5-B[i])*.975}const t=A;A=B;B=t}
function render(){for(let y=0;y<SH;y++){for(let x=0;x<SW;x++){const i=y*SW+x,dx=(x>0&&x<SW-1)?A[i-1]-A[i+1]:0,dy=(y>0&&y<SH-1)?A[i-SW]-A[i+SW]:0;
 let sx=(x+dx*.06)|0,sy=(y+dy*.06)|0;sx=sx<0?0:sx>=SW?SW-1:sx;sy=sy<0?0:sy>=SH?SH-1:sy;const si=(sy*SW+sx)*4,o=i*4,l=(dx+dy)*.35;od[o]=src[si]+l;od[o+1]=src[si+1]+l;od[o+2]=src[si+2]+l;od[o+3]=255}}g.putImageData(out,0,0)}
render();const P=e=>{const r=fr.getBoundingClientRect();return[(e.clientX-r.left)/r.width*SW,(e.clientY-r.top)/r.height*SH]};let lx=-1,ly=-1;
fr.addEventListener('pointermove',e=>{if(RM)return;const[x,y]=P(e);if(lx<0||Math.hypot(x-lx,y-ly)>2){drop(x,y,3,140);lx=x;ly=y}});fr.addEventListener('pointerdown',e=>{if(RM)return;const[x,y]=P(e);drop(x,y,6,520)});
if(!RM){loop(()=>{if(act>0){step();render();act--}});let t=0;demo(()=>{t+=.05;drop(SW*(.5+.38*Math.sin(t*1.3)),SH*(.55+.3*Math.sin(t*2.1)),3,150);if(Math.random()<.06)drop(Math.random()*SW,Math.random()*SH,6,480)},50)}''')

M("media-palette-extract", "Palette Extractor",
  "Each generated frame is read pixel by pixel and reduced to its five defining colours with k-means; the swatches glide to their new shades as frames change, and pointing at a swatch dims everything in the picture except where that colour lives.",
  ["media", "palette", "colour", "canvas", "k-means"],
  [("K (5)", "number of colours extracted"), ("sample grid (96 x 60)", "pixels read for clustering"), ("mask grid (192 x 120)", "resolution of the highlight overlay"),
   ("dim (rgba(8,9,12,.8))", "how strongly other colours recede"), ("frame cycle (4.6s)", "demo cadence")],
  ".px{display:flex;gap:clamp(10px,2.4vmin,20px);width:min(95vw,860px);align-items:stretch}.im{position:relative;flex:1;min-width:0;aspect-ratio:16/10;max-height:86vh;border-radius:16px;overflow:hidden;box-shadow:0 30px 60px -30px #000}"
  ".im canvas{position:absolute;inset:0;width:100%;height:100%}#ov{opacity:0;transition:opacity .4s}#ov.on{opacity:1}"
  ".sw{flex:0 0 clamp(92px,22vmin,170px);display:flex;flex-direction:column;gap:clamp(4px,1vmin,8px)}.sw button{flex:1;min-height:0;display:flex;align-items:flex-end;justify-content:space-between;gap:6px;border:0;border-radius:12px;padding:clamp(5px,1.2vmin,10px);background:var(--c);color:var(--t);transition:background .9s " + EZ + ",color .9s,transform .4s " + EZ + "}"
  ".sw button:hover,.sw button:focus-visible{transform:translateX(-4px)}.sw b{font:600 clamp(9px,1.6vmin,12px) " + MONO + ";letter-spacing:.04em}.sw small{font:clamp(9px,1.4vmin,11px) " + MONO + ";opacity:.75}"
  ".nx{position:absolute;right:10px;top:10px;border:0;border-radius:99px;padding:6px 12px;background:#000a;color:#fff;font-size:12px;backdrop-filter:blur(6px)}"
  "@media (max-aspect-ratio:1/1){.px{flex-direction:column}.sw{flex-direction:row;flex-basis:auto;height:clamp(46px,12vh,80px)}.sw small{display:none}}",
  '<div class="px"><div class="im"><canvas id="cv" role="img" aria-label="Generated landscape"></canvas><canvas id="ov" aria-hidden="true"></canvas><button class="nx" id="nx">Next frame</button></div><div class="sw" id="sw" role="list" aria-label="Extracted palette"></div></div><p class="sr" id="sm" aria-live="polite"></p>',
  r'''const cv=$('#cv'),ov=$('#ov'),K=5,MW=192,MH=120;cv.width=960;cv.height=600;ov.width=MW;ov.height=MH;const g=cv.getContext('2d'),og=ov.getContext('2d');let fi=0,C=[],lab=null,sel=-1;
const SW=Array.from({length:K},()=>{const b=document.createElement('button');b.setAttribute('role','listitem');b.innerHTML='<b></b><small></small>';$('#sw').appendChild(b);return b});
const hex=c=>'#'+c.map(v=>Math.round(v).toString(16).padStart(2,'0')).join('');
function extract(){const s=document.createElement('canvas');s.width=96;s.height=60;const sg=s.getContext('2d');sg.drawImage(cv,0,0,96,60);const d=sg.getImageData(0,0,96,60).data,px=[];for(let i=0;i<d.length;i+=4)px.push([d[i],d[i+1],d[i+2]]);
 let c=Array.from({length:K},(_,k)=>px[Math.floor((k+.5)/K*px.length)].slice()),as=new Array(px.length).fill(0);
 for(let it=0;it<10;it++){px.forEach((p,i)=>{let b=0,bd=1e9;c.forEach((q,k)=>{const dd=(p[0]-q[0])**2+(p[1]-q[1])**2+(p[2]-q[2])**2;if(dd<bd){bd=dd;b=k}});as[i]=b});
  const sm=c.map(()=>[0,0,0,0]);px.forEach((p,i)=>{const s=sm[as[i]];s[0]+=p[0];s[1]+=p[1];s[2]+=p[2];s[3]++});sm.forEach((s,k)=>{if(s[3])c[k]=[s[0]/s[3],s[1]/s[3],s[2]/s[3]]})}
 const cnt=c.map((_,k)=>as.filter(a=>a===k).length);const o=c.map((q,k)=>({q,n:cnt[k]})).sort((a,b)=>b.n-a.n);C=o.map(x=>x.q);
 const m=document.createElement('canvas');m.width=MW;m.height=MH;const mg=m.getContext('2d');mg.drawImage(cv,0,0,MW,MH);const md=mg.getImageData(0,0,MW,MH).data;lab=new Uint8Array(MW*MH);
 for(let i=0;i<MW*MH;i++){let b=0,bd=1e9;C.forEach((q,k)=>{const dd=(md[i*4]-q[0])**2+(md[i*4+1]-q[1])**2+(md[i*4+2]-q[2])**2;if(dd<bd){bd=dd;b=k}});lab[i]=b}
 SW.forEach((b,k)=>{const q=C[k],L=(.299*q[0]+.587*q[1]+.114*q[2])/255;b.style.setProperty('--c',hex(q));b.style.setProperty('--t',L>.55?'#101114':'#f6f6f8');b.firstChild.textContent=hex(q).toUpperCase();b.lastChild.textContent=Math.round(o[k].n/px.length*100)+'%';b.setAttribute('aria-label',`${hex(q)}, ${Math.round(o[k].n/px.length*100)} percent`)});
 $('#sm').textContent='Palette: '+C.map(hex).join(', ');mask()}
function mask(){if(sel<0||!lab){ov.classList.remove('on');return}const im=og.createImageData(MW,MH),d=im.data;for(let i=0;i<MW*MH;i++){if(lab[i]!==sel){d[i*4]=8;d[i*4+1]=9;d[i*4+2]=12;d[i*4+3]=205}}og.putImageData(im,0,0);ov.classList.add('on')}
function frame(){g.drawImage(scene(960,600,5+fi*7,fi),0,0);extract();fi++}
SW.forEach((b,k)=>{const on=()=>{sel=k;mask()},off=()=>{sel=-1;mask()};b.addEventListener('pointerenter',on);b.addEventListener('focus',on);b.addEventListener('pointerleave',off);b.addEventListener('blur',off);
 b.addEventListener('click',()=>{try{navigator.clipboard&&navigator.clipboard.writeText(b.firstChild.textContent).catch(()=>{})}catch(e){}})});
$('#nx').onclick=()=>{sel=-1;frame()};frame();
let q=0;demo(()=>{q++;if(q%4===0){sel=-1;frame()}else{sel=(q%4)-1;mask()}},1150);_stop.push(()=>{sel=-1;mask()});''')

STO = [("Day one", "We left before the light came up.", 2, 0), ("Mile 14", "The trail opens onto the salt flats.", 9, 1), ("Golden hour", "Nobody spoke for the last mile.", 16, 2),
       ("Camp", "Pines, a fire and a very cold lake.", 23, 3), ("Night", "More stars than we could name.", 41, 5)]

M("media-story-viewer", "Story Viewer",
  "A full-height story viewer with segmented progress bars: each frame plays for a few seconds with a slow push-in, tapping the right or left half moves on or back, holding anywhere pauses, and captions rise in with every frame.",
  ["media", "stories", "mobile", "progress", "gesture"],
  [("STO", "title, caption and scene seed of each frame"), ("DUR (5s)", "time each frame stays up"), ("hold (180ms)", "press length that counts as pause rather than tap"),
   ("push-in (scale 1.12, 6s)", "drift on the active frame"), ("aspect (9:16)", "shape of the viewer")],
  ".ph{--h:min(94vh,700px);position:relative;height:var(--h);aspect-ratio:9/16;max-width:94vw;border-radius:calc(var(--h)*.04);overflow:hidden;background:#000;box-shadow:0 40px 80px -30px #000;user-select:none;-webkit-user-select:none;touch-action:none;font-size:calc(var(--h)*.022)}"
  ".fr{position:absolute;inset:0;background:center/cover no-repeat;opacity:0;transform:scale(1.02);transition:opacity .45s,transform 6s linear}.fr.on{opacity:1;transform:scale(1.12)}"
  ".ph::after{content:'';position:absolute;inset:0;background:linear-gradient(#0009,#0000 22%,#0000 60%,#000b);pointer-events:none}"
  ".br{position:absolute;top:2.2%;left:3.5%;right:3.5%;display:flex;gap:4px;z-index:2}.br i{flex:1;height:2.5px;border-radius:2px;background:#ffffff52;overflow:hidden}.br b{display:block;height:100%;width:0;background:#fff}"
  ".hd{position:absolute;top:5%;left:3.5%;right:3.5%;display:flex;align-items:center;gap:.6em;z-index:2;color:#fff}.hd i{width:2.2em;height:2.2em;border-radius:50%;background:conic-gradient(#f7c58b,#f08aa6,#a59cf2,#f7c58b);padding:2px}"
  ".hd i::after{content:'';display:block;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff6,#0000 60%),#3b2f4f;border:2px solid #000}.hd b{font-weight:600}.hd small{opacity:.7}.hd .ps{margin-left:auto;opacity:0;transition:opacity .2s;font:600 .8em " + MONO + ";letter-spacing:.14em}.paused .hd .ps{opacity:1}"
  ".cp{position:absolute;left:6%;right:6%;bottom:6%;z-index:2;color:#fff}.cp small,.cp p{display:block;overflow:hidden;margin:0}.cp span{display:block;transform:translateY(105%);transition:transform .8s " + EZ + "}.cp.in span{transform:none}.cp.in p span{transition-delay:.08s}"
  ".cp small span{font:600 .78em " + MONO + ";letter-spacing:.22em;text-transform:uppercase;opacity:.85}.cp p span{font:400 1.75em/1.15 " + SERIF + ";letter-spacing:-.01em;margin-top:.3em}"
  ".tz{position:absolute;top:12%;bottom:0;width:50%;z-index:3;border:0;background:none;opacity:0}.tz.l{left:0}.tz.r{right:0}.tz:focus-visible{opacity:1;outline-offset:-4px}",
  '<div class="ph" id="ph" role="region" aria-label="Story"><div id="fs"></div><div class="br" id="br" aria-hidden="true"></div>'
  '<div class="hd"><i></i><b>Field notes</b><small>2h</small><span class="ps">Paused</span></div><div class="cp" id="cp" aria-live="polite"><small><span id="ct"></span></small><p><span id="cx"></span></p></div>'
  '<button class="tz l" id="tl" aria-label="Previous frame"></button><button class="tz r" id="tr" aria-label="Next frame"></button></div>',
  r'''const STO=''' + json.dumps(STO) + r''',ph=$('#ph'),DUR=5;let cur=0,t=0,paused=false;
const F=STO.map(s=>{const d=document.createElement('div');d.className='fr';d.style.backgroundImage=`url(${sceneURL(540,960,s[2],s[3])})`;$('#fs').appendChild(d);return d});
$('#br').innerHTML=STO.map(()=>'<i><b></b></i>').join('');const BR=$$('#br b');
function show(i){cur=(i+STO.length)%STO.length;t=0;F.forEach((f,k)=>f.classList.toggle('on',k===cur));BR.forEach((b,k)=>b.style.width=k<cur?'100%':'0');const cp=$('#cp');cp.classList.remove('in');
 $('#ct').textContent=STO[cur][0];$('#cx').textContent=STO[cur][1];void cp.offsetWidth;cp.classList.add('in')}
function pause(p){paused=p;ph.classList.toggle('paused',p);F[cur].style.transitionDuration=p?'0s':'';if(p){F[cur].style.transform=getComputedStyle(F[cur]).transform}else F[cur].style.transform=''}
let hold=null,held=false;ph.addEventListener('pointerdown',e=>{held=false;hold=setTimeout(()=>{held=true;pause(true)},180)});
addEventListener('pointerup',()=>{clearTimeout(hold);if(held){pause(false)}});
$('#tl').addEventListener('click',e=>{if(held){held=false;return}show(cur-1)});$('#tr').addEventListener('click',e=>{if(held){held=false;return}show(cur+1)});
addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(cur+1);else if(e.key==='ArrowLeft')show(cur-1);else if(e.key===' '){e.preventDefault();pause(!paused)}});
show(0);loop(dt=>{if(paused)return;t+=dt;BR[cur].style.width=(clamp(t/DUR,0,1)*100)+'%';if(t>=DUR)show(cur+1)});''')

DOF = [(-80, 12, 0, "Harbour, 06:10"), (-620, 4, 1, "Salt flats, noon"), (-300, 19, 2, "Ridge at dusk"), (-900, 27, 3, "Pine valley"), (-180, 33, 4, "Last light"), (-480, 45, 5, "Night shore"), (-760, 51, 1, "Low tide")]

M("media-depth-of-field-gallery", "Depth of Field Gallery",
  "Prints hang at different distances in a dark room and a virtual lens racks focus between them: the frame in focus turns crisp and bright while the others soften in proportion to their distance, with a live readout of focus distance and aperture.",
  ["media", "gallery", "blur", "3d", "focus"],
  [("DOF", "depth, seed, palette and caption of each print"), ("blur per unit (1px per 80)", "how quickly prints soften away from the focal plane"), ("max blur (9px)", "the softest a print gets"),
   ("rack spring (.09)", "how fast focus travels"), ("perspective (1100px)", "strength of the depth effect")],
  ".rm{position:fixed;inset:0;perspective:1100px;overflow:hidden;background:radial-gradient(80% 60% at 50% 40%,#1b1d24,#07080b)}.rm::after{content:'';position:absolute;left:0;right:0;bottom:0;height:30%;background:linear-gradient(#0000,#0006)}"
  ".pr{position:absolute;left:50%;top:50%;width:clamp(90px,24vmin,240px);aspect-ratio:4/5;margin:0;padding:clamp(4px,.9vmin,9px);border:0;background:#f3efe7;box-shadow:0 30px 60px -20px #000e;transform-style:preserve-3d;will-change:transform,filter}"
  ".pr span{display:block;width:100%;height:100%;background:center/cover no-repeat}.pr:focus-visible{outline:2px solid #fff;outline-offset:6px}"
  ".hud{position:fixed;left:0;right:0;bottom:clamp(10px,4vh,30px);display:flex;justify-content:center;gap:clamp(12px,3vw,28px);font:12px " + MONO + ";color:#a7abb6;letter-spacing:.08em;z-index:2000;pointer-events:none}.hud b{color:#f3efe7;font-weight:500}"
  ".cap{position:fixed;left:0;right:0;top:clamp(10px,5vh,40px);text-align:center;font:400 clamp(16px,3.6vmin,28px) " + SERIF + ";color:#f3efe7;z-index:2000;pointer-events:none;transition:opacity .4s}",
  '<div class="rm" id="rm" role="group" aria-label="Gallery"></div><p class="cap" id="cap" aria-live="polite"></p><div class="hud" aria-hidden="true"><span>Focus <b id="fd"></b></span><span>Aperture <b>f/1.8</b></span><span>85 mm</span></div>',
  r'''const DOF=''' + json.dumps(DOF) + r''',rm=$('#rm');let f=-80,ft=-80,sel=0,dirty=true;
const P=DOF.map(([z,sd,pi,c],i)=>{const b=document.createElement('button');b.className='pr';b.setAttribute('aria-label',c);b.innerHTML=`<span style="background-image:url(${sceneURL(400,500,sd,pi)})"></span>`;b.onclick=()=>pick(i);b.onfocus=()=>pick(i);rm.appendChild(b);return b});
const byDepth=DOF.map((d,i)=>i).sort((a,b)=>DOF[b][0]-DOF[a][0]);
function pick(i){sel=i;ft=DOF[i][0];$('#cap').textContent=DOF[i][3];dirty=true}
function place(){const u=Math.min(innerWidth,innerHeight)/800,n=DOF.length;P.forEach((b,i)=>{const z=DOF[i][0],x=(i-(n-1)/2)*Math.min(innerWidth*.13,230),y=Math.sin(i*1.7)*innerHeight*.06;
 const d=Math.abs(z-f),bl=Math.min(9,d/80);b.style.transform=`translate(-50%,-50%) translate3d(${x}px,${y}px,${z*u*1.2}px) rotateY(${(i-(n-1)/2)*-3}deg)`;b.style.filter=`blur(${bl.toFixed(2)}px) brightness(${(1-Math.min(.45,d/1600)).toFixed(3)})`;b.style.zIndex=1000+z})}
addEventListener('resize',()=>dirty=true);let lw=0;addEventListener('wheel',e=>{const n=performance.now();if(n-lw<260)return;lw=n;const k=byDepth.indexOf(sel);pick(byDepth[clamp(k+(e.deltaY>0?1:-1),0,P.length-1)])},{passive:true});
addEventListener('keydown',e=>{const k=byDepth.indexOf(sel);if(e.key==='ArrowRight'||e.key==='ArrowDown')pick(byDepth[Math.min(P.length-1,k+1)]);if(e.key==='ArrowLeft'||e.key==='ArrowUp')pick(byDepth[Math.max(0,k-1)])});
P.forEach((b,i)=>b.addEventListener('pointerenter',()=>pick(i)));
pick(0);loop(()=>{const nf=lerp(f,ft,RM?1:.09);if(Math.abs(nf-f)>.05||dirty){f=nf;dirty=false;place();$('#fd').textContent=(1.2+(-f)/300).toFixed(1)+' m'}});
let q=0;demo(()=>{q++;pick(byDepth[q%byDepth.length])},1700);''',
  center=False)

IRIS = [("Coastline", 6, 0), ("Marsh", 13, 1), ("Canyon", 18, 2), ("Valley", 25, 3), ("Nightfall", 37, 5)]

M("media-iris-aperture-reveal", "Iris Aperture Transition",
  "Images change through a camera iris: eight shaded metal blades swing in and close to a point, the next frame is loaded behind them and the aperture opens again, with the f-number stepping through full stops as the blades move.",
  ["media", "transition", "canvas", "camera", "gallery"],
  [("IRIS", "label, seed and palette of each frame"), ("blades (8)", "number of iris blades"), ("close / open (420 / 640ms)", "timing of each half of the transition"),
   ("twist (.85 rad)", "how far the blades rotate as they close"), ("blade tones", "#24262c and #31343b, with a #ffffff26 edge")],
  ".ir{width:min(94vw,860px)}.fm{position:relative;aspect-ratio:16/9;max-height:76vh;border-radius:16px;overflow:hidden;background:#000;box-shadow:0 40px 80px -40px #000}.fm .im{position:absolute;inset:0;background:center/cover no-repeat}"
  ".fm canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.st{position:absolute;right:12px;top:12px;font:600 12px " + MONO + ";letter-spacing:.1em;color:#fff;background:#0009;padding:5px 9px;border-radius:7px;backdrop-filter:blur(6px)}"
  ".th{display:flex;gap:clamp(4px,1vmin,8px);margin-top:clamp(8px,2vmin,14px)}.th button{flex:1;min-width:0;aspect-ratio:16/9;max-height:12vh;border:0;padding:0;border-radius:8px;background:center/cover no-repeat;opacity:.5;transition:opacity .4s,transform .4s " + EZ + ";position:relative}"
  ".th button[aria-current=true]{opacity:1;transform:translateY(-3px)}.th button:hover{opacity:.85}.th span{position:absolute;left:6px;bottom:4px;font:600 9px " + MONO + ";letter-spacing:.12em;text-transform:uppercase;color:#fff;text-shadow:0 1px 4px #000}"
  "@media (max-height:300px){.th span{display:none}}",
  '<div class="ir"><div class="fm"><div class="im" id="im" role="img"></div><canvas id="cv" aria-hidden="true"></canvas><span class="st" id="st">f/1.4</span></div><div class="th" id="th" role="group" aria-label="Frames"></div></div>',
  r'''const IRIS=''' + json.dumps(IRIS) + r''',cv=$('#cv'),g=cv.getContext('2d'),im=$('#im'),N=8;let dpr=1,W=0,H=0,cur=0,rad=0,rot=0,busy=false,RMX=1;
const IMG=IRIS.map(([l,s,p])=>sceneURL(1280,720,s,p));const STOPS=[1.4,2,2.8,4,5.6,8,11,16,22];
const TB=IRIS.map(([l],i)=>{const b=document.createElement('button');b.style.backgroundImage=`url(${IMG[i]})`;b.innerHTML=`<span>${l}</span>`;b.setAttribute('aria-label',l);b.onclick=()=>go(i);$('#th').appendChild(b);return b});
function size(){dpr=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);RMX=Math.hypot(W,H)/2/Math.cos(Math.PI/N)+4;if(!busy)rad=RMX;draw()}
function draw(){g.clearRect(0,0,W,H);const k=1-rad/RMX;$('#st').textContent='f/'+STOPS[Math.round(clamp(k,0,1)*8)];if(rad>=RMX-1)return;const cx=W/2,cy=H/2,Lg=Math.hypot(W,H)*2,a0=rot+k*.85;
 const V=[];for(let i=0;i<N;i++){const a=a0+i*Math.PI*2/N;V.push([cx+Math.cos(a)*rad,cy+Math.sin(a)*rad])}
 const dir=i=>{const p=V[i%N],q=V[(i+1)%N];let dx=q[0]-p[0],dy=q[1]-p[1];const l=Math.hypot(dx,dy)||1;if(rad<.5){const a=a0+(i+.5)*Math.PI*2/N+Math.PI/2;return[Math.cos(a),Math.sin(a)]}return[dx/l,dy/l]};
 for(let i=0;i<N;i++){const v=V[(i+1)%N],d0=dir(i),d1=dir(i+1);g.beginPath();g.moveTo(v[0],v[1]);g.lineTo(v[0]+d0[0]*Lg,v[1]+d0[1]*Lg);g.lineTo(v[0]+(d0[0]+d1[0])*Lg,v[1]+(d0[1]+d1[1])*Lg);g.lineTo(v[0]+d1[0]*Lg,v[1]+d1[1]*Lg);g.closePath();
  const gr=g.createLinearGradient(v[0],v[1],v[0]+d1[0]*300,v[1]+d1[1]*300);gr.addColorStop(0,i%2?'#31343b':'#2a2c33');gr.addColorStop(1,i%2?'#1d1f24':'#24262c');g.fillStyle=gr;g.fill();
  g.strokeStyle='#ffffff26';g.lineWidth=1;g.beginPath();g.moveTo(v[0],v[1]);g.lineTo(v[0]+d0[0]*Lg,v[1]+d0[1]*Lg);g.stroke()}
 const vg=g.createRadialGradient(cx,cy,rad*.9,cx,cy,rad*1.4+40);vg.addColorStop(0,'#0000');vg.addColorStop(1,'#0006');g.fillStyle=vg;g.fillRect(0,0,W,H)}
function setImg(i){cur=i;im.style.backgroundImage=`url(${IMG[i]})`;im.setAttribute('aria-label',IRIS[i][0]);TB.forEach((b,k)=>b.setAttribute('aria-current',k===i))}
async function go(i){if(busy||i===cur)return;busy=true;if(RM){setImg(i);busy=false;return}
 const r0=rad;await tween(420,e=>{rad=lerp(r0,0,e);draw()});rad=0;draw();setImg(i);rot+=.4;await new Promise(r=>setTimeout(r,90));await tween(640,e=>{rad=lerp(0,RMX,e);draw()});rad=RMX;draw();busy=false}
setImg(0);size();addEventListener('resize',size);addEventListener('keydown',e=>{if(e.key==='ArrowRight')go((cur+1)%IRIS.length);if(e.key==='ArrowLeft')go((cur-1+IRIS.length)%IRIS.length)});
demo(()=>go((cur+1)%IRIS.length),3400);''')

M("media-inertia-panorama", "Inertia Panorama Viewer",
  "A seamless 360 degree landscape you fling sideways: it glides on with momentum and eases to rest, wraps endlessly, and keeps a compass ruler, a heading readout and a minimap window in step with the view.",
  ["media", "panorama", "drag", "inertia", "canvas"],
  [("PW x PH (3000 x 600)", "size of the generated panorama"), ("friction (2.6 per second)", "how quickly a fling slows"), ("ridge harmonics (1, 2, 3, 5, 8, 13)", "integer frequencies that keep the horizon seamless"),
   ("ruler step (15 degrees)", "spacing of compass ticks"), ("auto-pan (34 px/s)", "demo drift speed")],
  ".pn{position:fixed;inset:0;touch-action:none;cursor:grab}.pn.dr{cursor:grabbing}.pn canvas{display:block;width:100%;height:100%}"
  ".hd{position:fixed;left:50%;top:clamp(26px,9vh,60px);transform:translateX(-50%);text-align:center;color:#fff;pointer-events:none;text-shadow:0 1px 12px #0009}.hd b{display:block;font:300 clamp(22px,6vmin,44px) " + MONO + ";letter-spacing:.04em}.hd small{font:600 10px " + MONO + ";letter-spacing:.3em;opacity:.8}"
  ".mm{position:fixed;left:50%;bottom:clamp(10px,4vh,28px);transform:translateX(-50%);width:min(70vw,420px);height:clamp(22px,7vh,46px);border-radius:8px;overflow:hidden;box-shadow:0 0 0 1px #ffffff40,0 10px 30px #0008;pointer-events:none}.mm canvas{width:100%;height:100%;display:block}",
  '<div class="pn" id="pn" role="application" aria-label="Panorama. Drag or use the arrow keys to look around" tabindex="0"><canvas id="cv"></canvas></div><div class="hd" aria-live="off"><small>Heading</small><b id="hdg">N 000&deg;</b></div><div class="mm"><canvas id="mc" aria-hidden="true"></canvas></div>',
  r'''const PW=3000,PH=600,pn=$('#pn'),cv=$('#cv'),g=cv.getContext('2d'),mc=$('#mc'),mg=mc.getContext('2d');let dpr=1,W=0,H=0,off=0,v=0,drag=null;
const pano=(()=>{const c=document.createElement('canvas');c.width=PW;c.height=PH;const x=c.getContext('2d'),T=Math.PI*2;let s=17;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=x.createLinearGradient(0,0,0,PH);sk.addColorStop(0,'#1b2350');sk.addColorStop(.45,'#c9758c');sk.addColorStop(.62,'#f6c18e');sk.addColorStop(1,'#f9dfb8');x.fillStyle=sk;x.fillRect(0,0,PW,PH);
 const sx=PW*.62,sy=PH*.5;const sg=x.createRadialGradient(sx,sy,0,sx,sy,PH*.5);sg.addColorStop(0,'#fff2d6');sg.addColorStop(.08,'#ffe1b0cc');sg.addColorStop(1,'#ffe1b000');x.fillStyle=sg;x.fillRect(0,0,PW,PH);
 for(let i=0;i<160;i++){x.fillStyle='rgba(255,255,255,'+(rnd()*.6)+')';x.fillRect(rnd()*PW,rnd()*PH*.28,1.4,1.4)}
 const cols=['#6d4a6e','#4f3858','#382a45','#211a2c'];cols.forEach((col,L)=>{const base=PH*(.5+L*.1),amp=PH*(.16-L*.025),ph=[1,2,3,5,8,13].map(()=>rnd()*T),w=[.5,.3,.18,.1,.06,.035];
  x.fillStyle=col;x.beginPath();x.moveTo(0,PH);for(let px=0;px<=PW;px+=6){let y=0;[1,2,3,5,8,13].forEach((f,j)=>y+=Math.sin(px/PW*T*f*(L+1)+ph[j])*w[j]);x.lineTo(px,base-y*amp-amp*.4)}x.lineTo(PW,PH);x.closePath();x.fill()});
 x.fillStyle='#140f1b';for(let i=0;i<90;i++){const tx=rnd()*PW,th=PH*(.04+rnd()*.07),ty=PH*.93;[tx,tx-PW,tx+PW].forEach(X=>{x.beginPath();x.moveTo(X,ty-th);x.lineTo(X+th*.28,ty);x.lineTo(X-th*.28,ty);x.closePath();x.fill()})}
 x.fillRect(0,PH*.93,PW,PH*.07);return c})();
function size(){dpr=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);mc.width=mc.clientWidth*dpr;mc.height=mc.clientHeight*dpr;
 mg.setTransform(1,0,0,1,0,0);mg.drawImage(pano,0,0,mc.width,mc.height)}size();addEventListener('resize',size);
const CARD=['N','NE','E','SE','S','SW','W','NW'];
function draw(){const sc=H/PH,vw=W/sc;off=((off%PW)+PW)%PW;let x0=-off*sc;g.imageSmoothingQuality='high';while(x0<W){g.drawImage(pano,x0,0,PW*sc,H);x0+=PW*sc}
 g.fillStyle='#0006';g.fillRect(0,0,W,22);g.font='10px ui-monospace,monospace';g.textAlign='center';const dpp=360/PW;for(let d=0;d<360;d+=15){let px=(d/dpp-off)*sc;px=((px%(PW*sc))+PW*sc)%(PW*sc);if(px>W+20)continue;
  const md=d%360,big=md%45===0;g.fillStyle=big?'#fff':'#ffffff80';g.fillRect(Math.round(px),big?12:16,1,big?10:6);if(big){g.fillText(CARD[md/45],px,10)}}
 const hd=((off+vw/2)/PW*360)%360;$('#hdg').textContent=CARD[Math.round(hd/45)%8]+' '+String(Math.round(hd)%360).padStart(3,'0')+'\u00b0';
 const mw=mc.width,mh=mc.height;mg.drawImage(pano,0,0,mw,mh);mg.fillStyle='#0007';mg.fillRect(0,0,mw,mh);const wx=off/PW*mw,ww=vw/PW*mw;
 mg.save();mg.beginPath();[wx,wx-mw].forEach(X=>mg.rect(X,0,ww,mh));mg.clip();mg.drawImage(pano,0,0,mw,mh);mg.restore();mg.strokeStyle='#fff';mg.lineWidth=1.5*dpr;[wx,wx-mw].forEach(X=>mg.strokeRect(X+.5,.5,ww-1,mh-1))}
pn.addEventListener('pointerdown',e=>{pn.setPointerCapture(e.pointerId);pn.classList.add('dr');drag={x:e.clientX,t:performance.now()};v=0});
pn.addEventListener('pointermove',e=>{if(!drag)return;const sc=H/PH,dx=e.clientX-drag.x,n=performance.now(),dt=Math.max(1,n-drag.t)/1000;off-=dx/sc;v=lerp(v,-dx/sc/dt,.5);drag={x:e.clientX,t:n}});
const end=()=>{drag=null;pn.classList.remove('dr');if(RM)v=0};pn.addEventListener('pointerup',end);pn.addEventListener('pointercancel',end);
pn.addEventListener('wheel',e=>{v+=(Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY)*6},{passive:true});
addEventListener('keydown',e=>{if(e.key==='ArrowRight')v+=500;if(e.key==='ArrowLeft')v-=500;if(RM){off+=v*.4;v=0}});
let t=0;loop(dt=>{t+=dt;if(LIVE&&!RM)v=34+Math.sin(t*.4)*30;if(!drag){off+=v*dt;v*=Math.exp(-2.6*dt);if(Math.abs(v)<.5)v=0}draw()});''',
  center=False)
