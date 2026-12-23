from fx1 import fx
from fx5 import css
from fx6 import btn, BP, JS

L = "#f5f5f7"; D = "#1d1d1f"; BK = "#0b0b0d"
UP = [("colors","edit the hex values in the CSS"),("transition","timing and easing curves"),("auto-demo script","cycles the states for the preview; delete it in production")]

def TOG(sel, ms=1400, stop="pointermove"):
    return ("(()=>{const els=document.querySelectorAll('%s');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},%d);"
            "addEventListener('%s',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();") % (sel, ms, stop)

def B(slug, name, summary, html, style, *rest, tags=None, params=None):
    js = ""; pos = []
    for r in rest:
        if isinstance(r, JS): js = r.s
        else: pos.append(r)
    fx(slug, name, "Buttons & Hover", summary, tags or ["css","hover","ui","button"], params or BP, btn(html, style, *pos, js=js))

def C(slug, name, cat, summary, html, style, js="", bg=BK, fg=L, tags=None, params=None):
    code = css(html, style, bg, fg) + (("<script>\n" + js.strip() + "\n</script>\n") if js else "")
    fx(slug, name, cat, summary, tags or ["css","ui","interactive"], params or UP, code)

def U(slug, name, summary, html, style, js="", bg=BK, fg=L, tags=None, params=None):
    C(slug, name, "Buttons & Hover", summary, html, style, js, bg, fg, tags, params)

def FIT(w, h):
    return "const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/%d,innerHeight/%d));addEventListener('resize',fit);fit();" % (w, h)

E = "cubic-bezier(.2,.8,.2,1)"

# ---------------------------------------------------------------- inputs
U("float-label-input","Floating Label Field","A text field whose placeholder label glides up and shrinks into a caption when the field is focused or filled.",
 r'''<label class="fl"><input placeholder=" " autocomplete="off"><span>Email address</span></label>''',
 r'''.fl{position:relative;display:block;width:min(80vw,340px);border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;transition:box-shadow .3s cubic-bezier(.2,.8,.2,1)}
.fl input{all:unset;box-sizing:border-box;width:100%;padding:26px 16px 10px;font-size:17px;color:#1d1d1f;caret-color:#0071e3}
.fl span{position:absolute;left:16px;top:18px;font-size:17px;color:#86868b;transform-origin:0 0;transition:transform .35s cubic-bezier(.2,.8,.2,1),color .3s;pointer-events:none}
.fl:focus-within,.fl.demo{box-shadow:inset 0 0 0 2px #0071e3,0 0 0 4px #0071e324}
.fl:focus-within span,.fl.demo span,.fl input:not(:placeholder-shown)+span{transform:translateY(-10px) scale(.75)}
.fl:focus-within span,.fl.demo span{color:#0071e3}''', TOG('.fl',1600,'pointerdown'), "#f5f5f7", D,
 ["css","form","input","ui"], [("--accent (#0071e3)","focus ring and label color"),("scale(.75)","size of the floated label"),("transition","glide timing")])

U("focus-halo","Focus Halo","A search field whose focus ring blooms in from slightly outside, with a soft blue glow.",
 r'''<label class="fr"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input placeholder="Search"></label>''',
 r'''.fr{position:relative;display:flex;align-items:center;gap:10px;width:min(80vw,340px);padding:0 16px;box-sizing:border-box;border-radius:14px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14}
.fr svg{flex:none;width:18px;height:18px;fill:none;stroke:#8e8e93;stroke-width:2;stroke-linecap:round;transition:stroke .3s}
.fr input{all:unset;flex:1;padding:15px 0;font-size:17px;color:#f5f5f7}.fr input::placeholder{color:#8e8e93}
.fr::after{content:'';position:absolute;inset:-5px;border-radius:19px;box-shadow:0 0 0 3px #0a84ff,0 0 28px 2px #0a84ff55;opacity:0;transform:scale(1.08);transition:opacity .3s,transform .5s cubic-bezier(.2,.8,.2,1);pointer-events:none}
.fr:focus-within::after,.fr.demo::after{opacity:1;transform:none}.fr:focus-within svg,.fr.demo svg{stroke:#0a84ff}''',
 TOG('.fr',1500,'pointerdown'), tags=["css","form","input","focus"], params=[("box-shadow on ::after","ring width and glow"),("scale(1.08)","how far outside the ring starts"),("transition","bloom timing")])

U("center-underline-field","Center Underline Field","A minimal field whose underline draws outward from the middle when focused, and its caption darkens.",
 r'''<label class="ul"><span>Full name</span><input placeholder="Type here"></label>''',
 r'''.ul{position:relative;display:block;width:min(80vw,320px)}
.ul span{display:block;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#86868b;transition:color .3s}
.ul input{all:unset;box-sizing:border-box;width:100%;padding:10px 0 12px;font-size:22px;color:#1d1d1f;border-bottom:1px solid #d2d2d7}.ul input::placeholder{color:#c7c7cc}
.ul::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2px;background:#1d1d1f;transform:scaleX(0);transition:transform .55s cubic-bezier(.7,0,.2,1)}
.ul:focus-within::after,.ul.demo::after{transform:scaleX(1)}.ul:focus-within span,.ul.demo span{color:#1d1d1f}''',
 TOG('.ul',1500,'pointerdown'), "#fff", D, ["css","form","input","minimal"], [("::after height","underline thickness"),("transform-origin","where the line grows from (default center)"),("transition","draw timing")])

U("value-bubble-slider","Value Bubble Slider","A range slider with a filled track and a floating value bubble that rides along with the thumb.",
 r'''<div class="rs"><output>50</output><input type="range" min="0" max="100" step="any" value="50" aria-label="Value"></div>''',
 r'''.rs{position:relative;width:min(80vw,340px);padding-top:44px;--p:50%;--v:.5}
.rs input{-webkit-appearance:none;appearance:none;display:block;width:100%;height:6px;margin:0;border-radius:9px;background:linear-gradient(90deg,#0a84ff var(--p),#ffffff1f var(--p));outline:none}
.rs input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 2px 8px #0006;cursor:grab;transition:transform .25s cubic-bezier(.3,1.5,.5,1)}
.rs input:active::-webkit-slider-thumb{transform:scale(1.2)}
.rs input::-moz-range-thumb{width:26px;height:26px;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 8px #0006;cursor:grab}
.rs output{position:absolute;top:0;left:calc(13px + (100% - 26px)*var(--v));transform:translateX(-50%);min-width:24px;text-align:center;padding:6px 9px;border-radius:9px;background:#0a84ff;color:#fff;font-size:13px;font-weight:600;font-variant-numeric:tabular-nums}
.rs output::after{content:'';position:absolute;left:50%;bottom:-4px;width:8px;height:8px;margin-left:-4px;background:inherit;transform:rotate(45deg)}''',
 r'''const r=document.querySelector('.rs input'),o=document.querySelector('.rs output'),w=document.querySelector('.rs');
function set(v){r.value=v;w.style.setProperty('--p',v+'%');w.style.setProperty('--v',v/100);o.textContent=Math.round(v)}
r.addEventListener('input',()=>set(+r.value));let auto=true;addEventListener('pointerdown',()=>auto=false,{once:true});
(function l(t){if(auto){set(50+Math.sin(t/900)*40);requestAnimationFrame(l)}})(0);''',
 tags=["css","form","slider","ui"], params=[("min / max","range of the slider"),("#0a84ff","track fill and bubble color"),("thumb size (26px)","update the 13px / 26px offsets to match")])

U("smooth-accordion","Smooth Accordion","An accordion whose panels open with a fluid height animation, a rotating chevron and softly rising text.",
 r'''<div class="ac"><div class="it"><button>What is included?<i></i></button><div class="pn"><div><p>Everything you need to get started, with room to grow when your project does.</p></div></div></div><div class="it"><button>Can I change plans later?<i></i></button><div class="pn"><div><p>Yes. Switch at any time and the difference is worked out for you.</p></div></div></div><div class="it"><button>Is there a free trial?<i></i></button><div class="pn"><div><p>Try every feature for two weeks. No card needed to begin.</p></div></div></div></div>''',
 r'''.ac{width:min(86vw,420px);background:#fff;border-radius:18px;box-shadow:0 1px 2px #0000000d,0 8px 30px #0000000f;overflow:hidden}
.it+.it{border-top:1px solid #e8e8ed}
.it button{all:unset;box-sizing:border-box;width:100%;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 20px;font-size:16px;font-weight:600;color:#1d1d1f;cursor:pointer}
.it button:focus-visible{box-shadow:inset 0 0 0 2px #0071e3}
.it i{flex:none;width:9px;height:9px;border-right:2px solid #86868b;border-bottom:2px solid #86868b;transform:translateY(-3px) rotate(45deg);transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.it.open i{transform:translateY(2px) rotate(225deg)}
.pn{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.8,.2,1)}.pn>div{overflow:hidden}.it.open .pn{grid-template-rows:1fr}
.pn p{margin:0;padding:0 20px 18px;color:#6e6e73;font-size:15px;line-height:1.5;opacity:0;transform:translateY(-6px);transition:opacity .35s,transform .5s cubic-bezier(.2,.8,.2,1)}
.it.open .pn p{opacity:1;transform:none;transition-delay:.08s}''',
 r'''const its=[...document.querySelectorAll('.it')];let k=0;
function open(i){const was=its[i].classList.contains('open');its.forEach(e=>e.classList.remove('open'));if(!was)its[i].classList.add('open')}
its.forEach((e,i)=>e.querySelector('button').addEventListener('click',()=>{clearInterval(it);open(i)}));open(0);
const it=setInterval(()=>{k=(k+1)%its.length;open(k)},1900);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","accordion","ui","faq"], [("grid-template-rows 0fr/1fr","animates to the content's natural height"),("transition","open timing"),("open() logic","remove the reset line to allow several open panels")])

U("toast-stack","Toast Stack","Frosted notifications that spring up from the corner, stack neatly and slide away on their own.",
 r'''<button class="go">Show toast</button><div class="ts" aria-live="polite"></div>''',
 r'''.go{all:unset;cursor:pointer;padding:13px 24px;border-radius:980px;background:#f5f5f7;color:#1d1d1f;font-size:15px;font-weight:600;transition:transform .15s,background .2s}.go:hover{background:#fff}.go:active{transform:scale(.96)}
.ts{position:fixed;right:20px;bottom:20px;display:flex;flex-direction:column;width:min(80vw,300px)}
.t{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,.8,.2,1)}.t.in{grid-template-rows:1fr}
.t>div{overflow:hidden;margin:0 -20px;padding:0 20px}
.t b{display:flex;gap:12px;align-items:center;margin-top:10px;padding:13px 15px;border-radius:14px;background:#2c2c2ee6;-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);box-shadow:inset 0 0 0 1px #ffffff14;font-weight:500;font-size:15px;transform:translateY(24px) scale(.95);opacity:0;transition:transform .55s cubic-bezier(.2,1.2,.4,1),opacity .35s}
.t.in b{transform:none;opacity:1}.t.out b{transform:translateX(40px);opacity:0;transition:transform .35s cubic-bezier(.6,0,.8,.4),opacity .3s}.t.out{grid-template-rows:0fr;transition-delay:.15s}
.t i{flex:none;width:22px;height:22px;border-radius:50%;background:var(--c);display:grid;place-items:center;font-size:12px;font-weight:800;font-style:normal;color:#000}
.t small{display:block;color:#8e8e93;font-weight:400;font-size:13px;margin-top:2px}''',
 r'''const ts=document.querySelector('.ts'),M=[['Changes saved','Just now','#30d158','&#10003;'],['Upload complete','3 files','#0a84ff','&#8593;'],['New comment','On your draft','#ff9f0a','!'],['Invite sent','You will hear back soon','#bf5af2','&#10003;']];let n=0;
function toast(){const [a,b,col,ic]=M[n++%M.length],t=document.createElement('div');t.className='t';t.innerHTML=`<div><b style="--c:${col}"><i>${ic}</i><span>${a}<small>${b}</small></span></b></div>`;ts.appendChild(t);
 requestAnimationFrame(()=>requestAnimationFrame(()=>t.classList.add('in')));setTimeout(()=>{t.classList.add('out');setTimeout(()=>t.remove(),700)},4200)}
document.querySelector('.go').addEventListener('click',toast);toast();const it=setInterval(toast,1700);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 tags=["css","toast","notification","ui"], params=[("4200 (ms)","how long each toast stays"),("M list","messages, captions and icon colors"),("right / bottom","corner the stack sits in")])

U("dialog-zoom","Dialog Zoom","A dialog that springs open from slightly below while the page behind it dims and blurs.",
 r'''<main class="pg"><i></i><i></i><i class="s"></i><button class="op">Open dialog</button></main><div class="bd"></div><div class="md" role="dialog" aria-label="Notifications"><div class="ic"></div><h3>Stay in the loop?</h3><p>Get a quiet heads-up when something you follow changes.</p><div class="row"><button class="b2">Not now</button><button class="b1">Allow</button></div></div>''',
 r'''.pg{display:grid;gap:14px;width:min(84vw,420px);justify-items:center}.pg i{display:block;width:100%;height:14px;border-radius:7px;background:#e3e3e8}.pg i.s{width:60%}
.op,.row button{all:unset;cursor:pointer;font-size:15px;font-weight:600;padding:11px 20px;border-radius:980px;transition:transform .15s,background .2s}
.op{margin-top:10px;background:#0071e3;color:#fff}.op:hover,.b1:hover{background:#0077ed}.op:active,.row button:active{transform:scale(.96)}
.bd{position:fixed;inset:0;background:#0000;-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0);transition:background .4s,backdrop-filter .4s,-webkit-backdrop-filter .4s;pointer-events:none}
.open .bd{background:#0000004d;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);pointer-events:auto}
.md{position:fixed;left:50%;top:50%;width:min(84vw,330px);box-sizing:border-box;padding:28px 24px 20px;border-radius:24px;background:#fff;text-align:center;box-shadow:0 30px 80px #0004;transform:translate(-50%,-44%) scale(.9);opacity:0;transition:transform .5s cubic-bezier(.2,1.15,.3,1),opacity .25s;pointer-events:none}
.open .md{transform:translate(-50%,-50%);opacity:1;pointer-events:auto}
.ic{width:52px;height:52px;margin:0 auto 14px;border-radius:14px;background:linear-gradient(135deg,#5e5ce6,#0a84ff)}
.md h3{margin:0;font-size:19px}.md p{margin:8px 0 20px;color:#6e6e73;font-size:14px;line-height:1.45}
.row{display:flex;gap:10px}.row button{flex:1;text-align:center}.b2{background:#f2f2f7;color:#1d1d1f}.b2:hover{background:#e8e8ed}.b1{background:#0071e3;color:#fff}''',
 r'''const b=document.body,set=v=>b.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},1900);
function stop(){clearInterval(it)}addEventListener('pointerdown',stop,{once:true});
document.querySelector('.op').addEventListener('click',()=>set(true));document.querySelector('.bd').addEventListener('click',()=>set(false));
document.querySelectorAll('.row button').forEach(x=>x.addEventListener('click',()=>set(false)));addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});''',
 "#f5f5f7", D, ["css","modal","dialog","ui"], [("translate(-50%,-44%) scale(.9)","where the dialog starts"),("blur(6px)","backdrop blur"),("cubic-bezier(.2,1.15,.3,1)","spring overshoot")])

U("bottom-sheet","Bottom Sheet","A sheet that slides up from the bottom of a phone screen while the page behind recedes and dims.",
 r'''<div class="ph"><div class="scr"><div class="pg"><b></b><i></i><i></i><i class="s"></i><button class="op">Share</button></div><div class="bd"></div><div class="sh"><span class="hd"></span><h4>Share to</h4><div class="ap"><i style="--c:#30d158"></i><i style="--c:#0a84ff"></i><i style="--c:#ff9f0a"></i><i style="--c:#bf5af2"></i></div><button class="cn">Cancel</button></div></div></div>''',
 r'''.ph{height:min(88vh,560px);aspect-ratio:9/19;padding:9px;border-radius:46px;background:#1d1d1f;box-shadow:0 30px 60px #0003}
.scr{position:relative;height:100%;border-radius:38px;overflow:hidden;background:#000}
.pg{position:absolute;inset:0;background:#f5f5f7;padding:56px 20px 24px;display:flex;flex-direction:column;gap:12px;border-radius:38px;transition:transform .55s cubic-bezier(.32,.72,0,1),border-radius .55s,filter .55s}
.open .pg{transform:scale(.92) translateY(14px);border-radius:22px;filter:brightness(.8)}
.pg b{height:28%;border-radius:18px;background:linear-gradient(135deg,#ffd60a,#ff9f0a)}.pg i{height:12px;border-radius:6px;background:#e3e3e8}.pg i.s{width:60%}
.op,.cn{all:unset;cursor:pointer;box-sizing:border-box;text-align:center;padding:13px;border-radius:14px;font-weight:600;font-size:15px;transition:transform .15s}.op:active,.cn:active{transform:scale(.97)}
.op{margin-top:auto;background:#0071e3;color:#fff}
.bd{position:absolute;inset:0;background:#0006;opacity:0;transition:opacity .45s;pointer-events:none}.open .bd{opacity:1;pointer-events:auto}
.sh{position:absolute;left:0;right:0;bottom:0;padding:10px 20px 24px;border-radius:28px 28px 0 0;background:#fff;color:#1d1d1f;transform:translateY(105%);transition:transform .55s cubic-bezier(.32,.72,0,1)}.open .sh{transform:none}
.hd{display:block;width:38px;height:5px;margin:0 auto 14px;border-radius:3px;background:#d1d1d6}.sh h4{margin:0 0 16px;font-size:16px}
.ap{display:flex;justify-content:space-between;margin-bottom:20px}.ap i{width:21%;aspect-ratio:1;border-radius:28%;background:var(--c);transform:translateY(16px);opacity:0;transition:transform .5s cubic-bezier(.2,1.2,.4,1),opacity .3s}
.open .ap i{transform:none;opacity:1}.open .ap i:nth-child(2){transition-delay:.05s}.open .ap i:nth-child(3){transition-delay:.1s}.open .ap i:nth-child(4){transition-delay:.15s}
.cn{display:block;width:100%;background:#f2f2f7;color:#1d1d1f}''',
 r'''const s=document.querySelector('.scr'),set=v=>s.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},2000);
addEventListener('pointerdown',()=>clearInterval(it),{once:true});document.querySelector('.op').addEventListener('click',()=>set(true));
document.querySelector('.bd').addEventListener('click',()=>set(false));document.querySelector('.cn').addEventListener('click',()=>set(false));''',
 "#e8e8ed", D, ["css","sheet","mobile","ui"], [("cubic-bezier(.32,.72,0,1)","the native-feeling sheet curve"),("scale(.92)","how far the page recedes"),(".ap i delays","stagger of the share targets")])

# ---------------------------------------------------------------- navigation
U("autoplay-dots","Autoplay Dots","Carousel indicators where the active dot stretches into a pill that fills up as the slide plays.",
 r'''<div class="w"><div class="sl"><div class="row"><b style="--a:#5e5ce6;--b:#0a84ff"></b><b style="--a:#ff375f;--b:#ff9f0a"></b><b style="--a:#30d158;--b:#64d2ff"></b><b style="--a:#bf5af2;--b:#ff375f"></b></div></div><div class="dots"><i></i><i></i><i></i><i></i></div></div>''',
 r'''.w{display:grid;gap:22px;justify-items:center}
.sl{width:min(80vw,380px,110vh);aspect-ratio:16/10;border-radius:22px;overflow:hidden;box-shadow:0 20px 50px #0006}
.row{display:flex;height:100%;transition:transform .8s cubic-bezier(.7,0,.2,1)}.row b{flex:none;width:100%;height:100%;background:linear-gradient(135deg,var(--a),var(--b))}
.dots{display:flex;gap:8px}.dots i{position:relative;width:8px;height:8px;border-radius:4px;background:#ffffff40;overflow:hidden;cursor:pointer;transition:width .5s cubic-bezier(.2,.8,.2,1)}
.dots i.on{width:32px}.dots i.on::after{content:'';position:absolute;inset:0;border-radius:inherit;background:#fff;transform-origin:left;animation:f 2.6s linear forwards}@keyframes f{from{transform:scaleX(0)}}''',
 r'''const ds=[...document.querySelectorAll('.dots i')],row=document.querySelector('.row');let k=0,tm;
function go(i){k=i;row.style.transform=`translateX(${-i*100}%)`;ds.forEach((d,j)=>d.classList.toggle('on',j===i));clearTimeout(tm);tm=setTimeout(()=>go((k+1)%ds.length),2600)}
ds.forEach((d,i)=>d.addEventListener('click',()=>go(i)));go(0);''',
 tags=["css","carousel","pagination","ui"], params=[("2600 (ms)","slide duration; keep it equal to the fill animation"),("width:32px","length of the active pill"),("slide gradients","--a / --b on each slide")])

U("sliding-pager","Sliding Pager","Numbered pagination where a dark disc springs from page to page behind the numbers.",
 r'''<nav class="pgn" aria-label="Pages"><button class="ar" aria-label="Previous">&lsaquo;</button><div class="nums"><i></i><button>1</button><button>2</button><button>3</button><button>4</button><button>5</button></div><button class="ar" aria-label="Next">&rsaquo;</button></nav>''',
 r'''.pgn{display:flex;align-items:center;gap:4px;padding:6px;border-radius:999px;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.pgn button{all:unset;cursor:pointer;position:relative;z-index:1;width:40px;height:40px;display:grid;place-items:center;border-radius:50%;font-size:15px;font-weight:500;color:#1d1d1f;transition:color .3s,background .2s,transform .15s}
.pgn button:active{transform:scale(.92)}.pgn .ar{font-size:24px;color:#86868b}.pgn .ar:hover{background:#f2f2f7;color:#1d1d1f}
.nums{position:relative;display:flex}.nums i{position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:#1d1d1f;transition:transform .5s cubic-bezier(.3,1.3,.5,1)}
.nums button.on{color:#fff}.nums button:not(.on):hover{background:#f2f2f7}''',
 r'''const bs=[...document.querySelectorAll('.nums button')],ind=document.querySelector('.nums i'),ar=document.querySelectorAll('.ar');let k=0;
function go(i){k=(i+bs.length)%bs.length;ind.style.transform=`translateX(${k*40}px)`;bs.forEach((b,j)=>{b.classList.toggle('on',j===k);b.setAttribute('aria-current',j===k?'page':'false')})}
bs.forEach((b,i)=>b.addEventListener('click',()=>go(i)));ar[0].addEventListener('click',()=>go(k-1));ar[1].addEventListener('click',()=>go(k+1));go(0);
const it=setInterval(()=>go(k+1),1200);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","pagination","navigation","ui"], [("40px","button size; also used in the translateX step"),("cubic-bezier(.3,1.3,.5,1)","spring of the disc"),("#1d1d1f","disc color")])

U("breadcrumb-trail","Breadcrumb Trail","Breadcrumbs that grow and shrink as you move through levels, each crumb sliding in behind a hairline chevron.",
 r'''<nav class="bc" aria-label="Breadcrumb"></nav>''',
 r'''.bc{display:flex;align-items:center;flex-wrap:wrap;justify-content:center;font-size:clamp(15px,2.6vw,19px);min-height:30px}
.bc a{display:flex;align-items:center;color:#86868b;text-decoration:none;animation:in .5s cubic-bezier(.2,.8,.2,1);transition:color .25s,opacity .3s,transform .3s}
.bc a+a::before{content:'';width:7px;height:7px;border-top:1.5px solid #c7c7cc;border-right:1.5px solid #c7c7cc;transform:rotate(45deg);margin:0 14px 0 10px}
.bc a:hover{color:#1d1d1f}.bc a.cur{color:#1d1d1f;font-weight:600}.bc a.out{opacity:0;transform:translateX(-8px)}
@keyframes in{from{opacity:0;transform:translateX(-12px)}}''',
 r'''const P=['Home','Library','Effects','Buttons','Hover'],nav=document.querySelector('.bc');let dir=1;
const live=()=>nav.querySelectorAll('a:not(.out)');
function mark(){const a=[...live()];a.forEach((e,i)=>{e.classList.toggle('cur',i===a.length-1);e.toggleAttribute('aria-current',i===a.length-1)})}
function add(){const a=document.createElement('a');a.href='#';a.textContent=P[live().length];nav.appendChild(a);mark()}
function drop(){const a=[...live()].pop();a.classList.add('out');setTimeout(()=>a.remove(),320);mark()}
nav.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();clearInterval(it);let l=[...live()];while(l[l.length-1]!==a){drop();l=[...live()]}});
add();const it=setInterval(()=>{const k=live().length;if(k>=P.length)dir=-1;if(k<=1)dir=1;dir>0?add():drop()},1100);''',
 "#fff", D, ["css","breadcrumb","navigation","ui"], [("P list","the path labels"),("::before","chevron size and color"),("@keyframes in","entry slide distance")])

U("context-menu","Context Menu","A frosted right-click menu that scales out from the pointer with its items cascading in.",
 r'''<p class="hint">Right-click anywhere</p><div class="m" role="menu"><a href="#" role="menuitem">Open<kbd>Ctrl O</kbd></a><a href="#" role="menuitem">Duplicate<kbd>Ctrl D</kbd></a><a href="#" role="menuitem">Rename<kbd>F2</kbd></a><hr><a href="#" class="del" role="menuitem">Delete</a></div>''',
 r'''body{background:radial-gradient(circle at 30% 30%,#1c2a4a,transparent 55%),radial-gradient(circle at 80% 80%,#2a1c3a,transparent 50%),#0b0b0d!important}
.hint{margin:0;color:#ffffff59;font-size:15px;letter-spacing:.02em}
.m{position:fixed;left:0;top:0;width:200px;box-sizing:border-box;padding:6px;border-radius:12px;background:#2c2c2ed9;-webkit-backdrop-filter:blur(24px) saturate(180%);backdrop-filter:blur(24px) saturate(180%);box-shadow:inset 0 0 0 1px #ffffff1a,0 16px 40px #0007;transform-origin:var(--ox,0) var(--oy,0);transform:scale(.92);opacity:0;pointer-events:none;transition:transform .22s cubic-bezier(.2,.8,.2,1),opacity .16s}
.m.on{transform:none;opacity:1;pointer-events:auto}
.m a{display:flex;justify-content:space-between;padding:7px 10px;border-radius:7px;font-size:14px;color:#f5f5f7;text-decoration:none;transition:background .1s}
.m.on a{animation:ai .3s cubic-bezier(.2,.8,.2,1) both}.m.on a:nth-of-type(2){animation-delay:.03s}.m.on a:nth-of-type(3){animation-delay:.06s}.m.on a:nth-of-type(4){animation-delay:.09s}
@keyframes ai{from{opacity:0;transform:translateY(-4px)}}
.m a:hover,.m a.hi{background:#0a84ff}.m kbd{font:inherit;color:#ffffff73}.m a:hover kbd,.m a.hi kbd{color:#ffffffb3}
.m hr{border:0;height:1px;background:#ffffff1a;margin:5px 8px}.m a.del{color:#ff6961}.m a.del:hover,.m a.del.hi{color:#fff;background:#ff453a}''',
 r'''const m=document.querySelector('.m'),as=[...m.querySelectorAll('a')];
function open(px,py){const W=innerWidth,H=innerHeight,h=m.offsetHeight;let l=px,t=py,ox='0%',oy='0%';if(px+200>W){l=px-200;ox='100%'}if(py+h>H){t=py-h;oy='100%'}
 m.style.left=l+'px';m.style.top=t+'px';m.style.setProperty('--ox',ox);m.style.setProperty('--oy',oy);m.classList.remove('on');void m.offsetWidth;m.classList.add('on')}
function close(){m.classList.remove('on');as.forEach(a=>a.classList.remove('hi'))}
addEventListener('contextmenu',e=>{e.preventDefault();stop();open(e.clientX,e.clientY)});addEventListener('click',e=>{e.preventDefault();close()});addEventListener('keydown',e=>{if(e.key==='Escape')close()});
let ph=0;const it=setInterval(()=>{ph++;const s=ph%5;if(s===1)open(innerWidth*(.15+Math.random()*.4),innerHeight*(.1+Math.random()*.35));else if(s===0)close();else{as.forEach(a=>a.classList.remove('hi'));as[s-2].classList.add('hi')}},650);
function stop(){clearInterval(it);as.forEach(a=>a.classList.remove('hi'))}addEventListener('pointerdown',stop,{once:true});''',
 tags=["css","menu","context-menu","ui"], params=[("--ox / --oy","scale origin, flipped near screen edges"),("animation-delay per item","cascade timing"),("#0a84ff","highlight color")])

U("command-palette","Command Palette","A search-anything palette that filters its results as you type, cascading matches in and highlighting the typed letters.",
 r'''<div class="cp"><div class="q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span class="in"><span class="tx"></span><i class="caret"></i></span><kbd>esc</kbd></div><ul></ul></div>''',
 r'''body{background:radial-gradient(circle at 30% 20%,#2a2a6a,transparent 50%),radial-gradient(circle at 80% 90%,#12474f,transparent 50%),#0b0b0d!important}
.cp{width:min(88vw,460px);border-radius:16px;background:#1c1c1ee6;-webkit-backdrop-filter:blur(30px);backdrop-filter:blur(30px);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 80px #0008;overflow:hidden;animation:in .6s cubic-bezier(.2,1.1,.3,1)}
@keyframes in{from{opacity:0;transform:translateY(-12px) scale(.97)}}
.q{display:flex;align-items:center;gap:10px;padding:15px 18px;border-bottom:1px solid #ffffff14;font-size:18px}
.q svg{flex:none;width:18px;height:18px;fill:none;stroke:#8e8e93;stroke-width:2;stroke-linecap:round}.in{flex:1;white-space:nowrap}
.caret{position:relative;display:inline-block;width:2px;height:20px;vertical-align:-4px;margin-left:1px;background:#0a84ff;animation:bl 1s steps(1) infinite}
@keyframes bl{50%{background:transparent}}
.tx:empty+.caret::after{content:'Type a command';position:absolute;left:8px;top:50%;transform:translateY(-50%);color:#636366}
kbd{font:500 12px -apple-system,system-ui,sans-serif;color:#8e8e93;padding:3px 6px;border-radius:5px;background:#ffffff12}
ul{list-style:none;margin:0;padding:6px;height:226px}
li{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:10px;font-size:15px;color:#c7c7cc;animation:li .35s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d);transition:background .15s}
@keyframes li{from{opacity:0;transform:translateY(-5px)}}
li i{flex:none;width:24px;height:24px;border-radius:7px}li b{color:#fff;font-weight:700}li kbd{margin-left:auto;background:none}
li.on,li:hover{background:#ffffff14;color:#fff}li.none{justify-content:center;color:#8e8e93;background:none}''',
 r'''const I=[['New file','#0a84ff','N'],['Open recent','#30d158','R'],['Search files','#ff9f0a','F'],['Settings','#8e8e93','.'],['Share link','#bf5af2','L'],['Set theme','#64d2ff','T'],['Sign out','#ff453a','Q']];
const ul=document.querySelector('ul'),tx=document.querySelector('.tx');let q='',last=null,auto=true;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function render(){tx.textContent=q;if(q===last){const ls=[...ul.querySelectorAll('li:not(.none)')];if(ls.length>1){const i=ls.findIndex(l=>l.classList.contains('on'));ls[i].classList.remove('on');ls[(i+1)%ls.length].classList.add('on')}return}
 last=q;const lq=q.toLowerCase(),r=I.filter(i=>i[0].toLowerCase().includes(lq)).slice(0,5);
 ul.innerHTML=r.map((i,k)=>{const n=i[0],p=n.toLowerCase().indexOf(lq),h=lq?esc(n.slice(0,p))+'<b>'+esc(n.slice(p,p+lq.length))+'</b>'+esc(n.slice(p+lq.length)):esc(n);return `<li style="--d:${k*35}ms" class="${k?'':'on'}"><i style="background:${i[1]}"></i><span>${h}</span><kbd>Ctrl ${i[2]}</kbd></li>`}).join('')||'<li class="none">No results</li>'}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')q=q.slice(0,-1);else if(e.key==='Escape')q='';else if(e.key.length===1)q+=e.key;else return;render()});
const S=['','s','se','set','set','set','se','s','','','o','op','ope','ope','ope','op','o','',''];let k=0;
(function tick(){if(!auto)return;q=S[k++%S.length];render();setTimeout(tick,420)})();''',
 tags=["css","search","command","ui"], params=[("I list","commands: label, icon color, shortcut"),("S list","the auto-typed demo queries"),("animation-delay (--d)","result cascade step")])

# ---------------------------------------------------------------- chips, badges, toggles
CHK = '<svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>'
U("filter-chips","Filter Chips","Filter chips that fill in when selected while a checkmark draws itself in beside the label.",
 '<div class="cs">' + ''.join(f'<button class="ch{" on" if n=="Design" else ""}" aria-pressed="false">{CHK}{n}</button>' for n in ["All","Design","Code","Motion","Sound","Color"]) + '</div>',
 r'''.cs{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;max-width:min(90vw,460px)}
.ch{all:unset;cursor:pointer;display:inline-flex;align-items:center;padding:9px 16px;border-radius:999px;font-size:15px;font-weight:500;color:#1d1d1f;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;transition:background .3s,color .3s,box-shadow .3s,transform .15s}
.ch:hover{box-shadow:inset 0 0 0 1px #86868b}.ch:active{transform:scale(.95)}.ch:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.ch svg{width:0;height:14px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:12;stroke-dashoffset:12;transition:width .35s cubic-bezier(.2,.8,.2,1),margin .35s cubic-bezier(.2,.8,.2,1),stroke-dashoffset .3s .1s}
.ch.on{background:#1d1d1f;color:#fff;box-shadow:none}.ch.on svg{width:14px;margin-right:6px;stroke-dashoffset:0}''',
 r'''const cs=[...document.querySelectorAll('.ch')];const sync=c=>c.setAttribute('aria-pressed',c.classList.contains('on'));cs.forEach(c=>{sync(c);c.addEventListener('click',()=>{c.classList.toggle('on');sync(c)})});
const seq=[3,0,4,1,2,3,5,0,4,2,5];let k=0;const it=setInterval(()=>{const c=cs[seq[k++%seq.length]];c.classList.toggle('on');sync(c)},900);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","chips","filter","ui"], [("labels","chip names in the HTML"),("svg stroke-dashoffset","checkmark draw timing"),(".ch.on","selected colors")])

U("tag-input","Tag Input","A tag field where new tags pop in with a spring and removed ones shrink away, closing the gap smoothly.",
 r'''<div class="tg"><input placeholder="Add tag" aria-label="Add tag"></div>''',
 r'''.tg{display:flex;flex-wrap:wrap;align-items:center;gap:8px;width:min(88vw,420px);min-height:56px;box-sizing:border-box;padding:10px 12px;border-radius:14px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff1a;transition:box-shadow .3s}
.tg:focus-within{box-shadow:inset 0 0 0 2px #0a84ff}
.chip{display:inline-flex;align-items:center;gap:4px;max-width:160px;padding:6px 6px 6px 12px;border-radius:999px;background:#0a84ff26;color:#64d2ff;font-size:14px;font-weight:500;white-space:nowrap;overflow:hidden;animation:pop .45s cubic-bezier(.2,1.4,.4,1)}
.chip button{all:unset;cursor:pointer;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:15px;line-height:1;color:#64d2ffb3;transition:background .2s,color .2s}.chip button:hover{background:#64d2ff33;color:#fff}
.chip.out{animation:out .35s cubic-bezier(.6,0,.4,1) forwards}
@keyframes pop{from{transform:scale(.4);opacity:0}}@keyframes out{to{max-width:0;padding-left:0;padding-right:0;margin-right:-8px;opacity:0;transform:scale(.7)}}
.tg input{all:unset;flex:1;min-width:80px;font-size:15px;color:#f5f5f7;padding:4px}.tg input::placeholder{color:#636366}''',
 r'''const tg=document.querySelector('.tg'),inp=tg.querySelector('input'),pool=['design','motion','color','layout','type','grid','web','depth'];let n=0;
const live=()=>[...tg.querySelectorAll('.chip:not(.out)')];
function add(t){const s=document.createElement('span');s.className='chip';s.textContent=t;const b=document.createElement('button');b.innerHTML='&times;';b.setAttribute('aria-label','Remove '+t);b.addEventListener('click',()=>rm(s));s.appendChild(b);tg.insertBefore(s,inp)}
function rm(s){if(!s||s.classList.contains('out'))return;s.classList.add('out');setTimeout(()=>s.remove(),380)}
inp.addEventListener('keydown',e=>{if(e.key==='Enter'&&inp.value.trim()){add(inp.value.trim());inp.value=''}if(e.key==='Backspace'&&!inp.value)rm(live().pop())});
for(;n<3;n++)add(pool[n]);let ph=0;const it=setInterval(()=>{const l=live();if(ph++%2||l.length>4)rm(l[0]);else add(pool[n++%pool.length])},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 tags=["css","tags","input","form"], params=[("pool","demo tag words"),("@keyframes pop / out","enter and exit motion"),("#0a84ff26 / #64d2ff","chip fill and text")])

U("badge-odometer","Badge Odometer","A notification badge whose number rolls like an odometer and bumps each time the count changes.",
 r'''<button class="ib" aria-label="Inbox"><svg viewBox="0 0 24 24"><path d="M3 13l2.5-7.5A2 2 0 0 1 7.4 4h9.2a2 2 0 0 1 1.9 1.5L21 13v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 13h5l1.5 2.5h5L16 13h5"/></svg><span class="bg"><span class="d"></span><span class="d"></span></span></button>''',
 r'''.ib{all:unset;cursor:pointer;position:relative;width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14;transition:transform .15s,background .2s}
.ib:hover{background:#2c2c2e}.ib:active{transform:scale(.94)}
.ib svg{width:28px;height:28px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round}
.bg{position:absolute;top:-7px;right:-7px;display:flex;justify-content:center;height:22px;min-width:22px;padding:0 6px;box-sizing:border-box;border-radius:11px;background:#ff3b30;color:#fff;font-size:13px;font-weight:700;line-height:22px;font-variant-numeric:tabular-nums;box-shadow:0 0 0 3px #0b0b0d;overflow:hidden;transition:transform .35s cubic-bezier(.2,1.6,.4,1)}
.bg.bump{animation:bm .5s cubic-bezier(.2,1.6,.4,1)}@keyframes bm{30%{transform:scale(1.28)}}.bg.hide{transform:scale(0)}
.d{width:.62em;height:22px;overflow:hidden;transition:width .35s cubic-bezier(.2,.8,.2,1)}.d.z{width:0}
.d i{display:block;font-style:normal;text-align:center;transition:transform .6s cubic-bezier(.2,.9,.2,1)}''',
 r'''const b=document.querySelector('.bg'),ds=[...b.querySelectorAll('.d')];ds.forEach(d=>d.innerHTML='<i>'+[...'0123456789'].join('<br>')+'</i>');
function set(v){const t=Math.floor(v/10)%10,o=v%10;ds[0].classList.toggle('z',t===0);ds[0].firstChild.style.transform=`translateY(${-t*22}px)`;ds[1].firstChild.style.transform=`translateY(${-o*22}px)`;
 b.classList.toggle('hide',v===0);b.classList.remove('bump');void b.offsetWidth;if(v)b.classList.add('bump')}
let n=3;set(n);document.querySelector('.ib').addEventListener('click',()=>{clearInterval(it);n=0;set(0)});
const it=setInterval(()=>{n=n>24?1:n+1+Math.floor(Math.random()*3);set(n)},1400);''',
 tags=["css","badge","counter","ui"], params=[("22px","badge height; also the roll step"),("#ff3b30","badge color"),("set(n)","call with the new count")])

U("stretch-toggle","Stretch Toggle","Settings switches whose knob stretches as it travels and widens slightly while pressed, like a native control.",
 '<div class="ls">' + ''.join(f'<label class="rw"><span>{n}</span><input type="checkbox"{" checked" if c else ""}><i class="sw"><b></b></i></label>' for n,c in [("Notifications",True),("Auto-save",False),("Sync across devices",True)]) + '</div>',
 r'''.ls{width:min(86vw,360px);background:#fff;border-radius:16px;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f;padding:0 16px}
.rw{position:relative;display:flex;align-items:center;justify-content:space-between;padding:14px 0;font-size:16px;cursor:pointer;-webkit-tap-highlight-color:transparent}.rw+.rw{border-top:1px solid #e8e8ed}
.rw input{position:absolute;opacity:0;pointer-events:none}
.sw{position:relative;flex:none;width:52px;height:32px;border-radius:16px;background:#e9e9ea;transition:background .35s}
.sw b{position:absolute;top:2px;bottom:2px;left:2px;right:22px;border-radius:14px;background:#fff;box-shadow:0 2px 6px #0003,0 0 1px #0003;transition:left .3s cubic-bezier(.4,0,.2,1),right .3s cubic-bezier(.4,0,.2,1) .08s}
input:checked+.sw{background:#34c759}input:checked+.sw b{left:22px;right:2px;transition:right .3s cubic-bezier(.4,0,.2,1),left .3s cubic-bezier(.4,0,.2,1) .08s}
.rw:active input:not(:checked)+.sw b{right:14px}.rw:active input:checked+.sw b{left:14px}
input:focus-visible+.sw{box-shadow:0 0 0 3px #0071e366}''',
 r'''const cb=[...document.querySelectorAll('.rw input')];let k=0;const it=setInterval(()=>{cb[k++%cb.length].click()},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","toggle","switch","settings"], [("left / right transitions","the staggered edges create the stretch"),("#34c759","on color"),("52px x 32px","track size; knob insets follow")])

U("upload-dropzone","Upload Dropzone","A file dropzone whose dashed border starts marching when a file hovers, then shows a file card with a progress bar and a drawn checkmark.",
 r'''<div class="dz"><svg class="bd" aria-hidden="true"><rect width="100%" height="100%" rx="20"/></svg><div class="idle"><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/></svg></div><p class="t1">Drop files to upload</p><p class="t2">or <u>browse</u></p></div><div class="fl"><i class="doc"></i><div class="mt"><b>notes-final.pdf</b><span class="pb"><span></span></span></div><svg class="ok" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div></div>''',
 r'''.dz{position:relative;width:min(86vw,380px);height:min(70vh,250px);display:grid;place-items:center;border-radius:20px;background:#fff;transition:background .35s,transform .45s cubic-bezier(.2,.8,.2,1)}
.bd{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.bd rect{fill:none;stroke:#c7c7cc;stroke-width:1.5;stroke-dasharray:8 7;transition:stroke .3s}
.dz.over{background:#f0f6ff;transform:scale(1.02)}.dz.over .bd rect{stroke:#0071e3;animation:march .8s linear infinite}@keyframes march{to{stroke-dashoffset:-15}}
.idle{display:flex;flex-direction:column;align-items:center;transition:opacity .3s}.up .idle,.done .idle{opacity:0}
.ic{width:56px;height:56px;border-radius:16px;display:grid;place-items:center;background:#f2f2f7;transition:transform .45s cubic-bezier(.2,1.4,.4,1),background .3s}
.ic svg{width:26px;height:26px;fill:none;stroke:#86868b;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:stroke .3s}
.over .ic{transform:translateY(-6px) scale(1.08);background:#0071e3}.over .ic svg{stroke:#fff}
.t1{margin:14px 0 4px;font-weight:600;font-size:16px}.t2{margin:0;color:#86868b;font-size:14px}.t2 u{color:#0071e3;text-decoration:none;cursor:pointer}
.fl{position:absolute;left:20px;right:20px;top:50%;display:flex;align-items:center;gap:12px;padding:14px;border-radius:14px;background:#f5f5f7;opacity:0;transform:translateY(-50%) scale(.96);transition:opacity .3s,transform .45s cubic-bezier(.2,1.2,.4,1)}
.up .fl,.done .fl{opacity:1;transform:translateY(-50%)}
.doc{flex:none;width:32px;height:40px;border-radius:6px;background:linear-gradient(135deg,#ff6b5b,#ff375f)}
.mt{flex:1;min-width:0}.mt b{display:block;font-size:14px;margin-bottom:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pb{display:block;height:5px;border-radius:3px;background:#e3e3e8;overflow:hidden}.pb span{display:block;height:100%;border-radius:inherit;background:#0071e3;transform:scaleX(0);transform-origin:left}
.up .pb span{transform:scaleX(1);transition:transform 1.4s cubic-bezier(.4,0,.2,1)}.done .pb span{transform:scaleX(1);background:#34c759}
.ok{flex:none;width:24px;height:24px;fill:none;stroke:#34c759;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:22;stroke-dashoffset:22;transition:stroke-dashoffset .4s .1s}.done .ok{stroke-dashoffset:0}''',
 r'''const dz=document.querySelector('.dz');let auto=true;const st=s=>dz.className='dz '+s;
function upload(){st('up');setTimeout(()=>st('done'),1600);setTimeout(()=>st(''),3400)}
const seq=[['over',1200],['up',1700],['done',1500],['',1100]];let k=0;
(function step(){if(!auto)return;const [s,ms]=seq[k++%seq.length];st(s);setTimeout(step,ms)})();
addEventListener('pointerdown',()=>auto=false,{once:true});
dz.addEventListener('dragover',e=>{e.preventDefault();auto=false;st('over')});dz.addEventListener('dragleave',()=>st(''));
dz.addEventListener('drop',e=>{e.preventDefault();upload()});dz.querySelector('u').addEventListener('click',()=>{auto=false;upload()});''',
 "#f5f5f7", D, ["css","upload","dropzone","form"], [("stroke-dasharray","dash pattern of the border"),("1.4s","progress fill duration (replace with real upload progress)"),("states","'over', 'up' and 'done' classes on .dz")])

B("hold-to-confirm","Hold to Confirm","A destructive button that fills with red while held and only confirms once the fill completes.",
 '<button class="fx"><span>Hold to delete</span></button>',
 r'''.fx{color:#fff;background:#2c2c2e;overflow:hidden;isolation:isolate;transition:transform .2s cubic-bezier(.2,.8,.2,1),background .3s;user-select:none;-webkit-user-select:none}
.fx::before{content:'';position:absolute;inset:0;background:#ff453a;transform:scaleX(0);transform-origin:left;transition:transform .4s cubic-bezier(.2,.8,.2,1);z-index:-1}
.fx:active,.fx.demo{transform:scale(.97)}.fx:active::before,.fx.demo::before{transform:scaleX(1);transition:transform 1.2s linear}
.fx.ok{background:#30d158}.fx.ok::before{opacity:0}''',
 JS(r'''const b=document.querySelector('.fx'),s=b.querySelector('span');let tm;b.addEventListener('pointerdown',()=>{tm=setTimeout(()=>{b.classList.add('ok');s.textContent='Deleted';setTimeout(()=>{b.classList.remove('ok');s.textContent='Hold to delete'},1500)},1200)});
['pointerup','pointerleave'].forEach(ev=>b.addEventListener(ev,()=>clearTimeout(tm)));'''),
 params=[("1.2s","hold duration; keep the JS timeout equal"),("#ff453a","fill color"),(".ok","the confirmed state")])

B("sliced-label","Sliced Label","On hover the label splits along its middle, the halves sliding apart as a hairline draws between them.",
 '<button class="fx" data-t="Explore"><span>Explore</span><i></i></button>',
 r'''.fx{color:transparent;background:#f5f5f7;overflow:hidden;padding:18px 40px}
.fx::before,.fx::after{content:attr(data-t);position:absolute;inset:0;display:grid;place-items:center;color:#1d1d1f;transition:transform .55s cubic-bezier(.7,0,.2,1)}
.fx::before{clip-path:inset(0 0 50% 0)}.fx::after{clip-path:inset(50% 0 0 0)}
.fx i{position:absolute;left:24%;right:24%;top:50%;height:1px;background:#1d1d1f;transform:scaleX(0);transition:transform .55s cubic-bezier(.7,0,.2,1)}
.fx:hover::before,.fx.demo::before{transform:translateX(9px)}.fx:hover::after,.fx.demo::after{transform:translateX(-9px)}.fx:hover i,.fx.demo i{transform:scaleX(1)}''',
 params=[("data-t","the label text (keep equal to the span)"),("translateX(9px)","how far the halves part"),("transition","slice timing")])

def letters(s):
    return ''.join(f'<i style="--i:{k}">{"&nbsp;" if ch == " " else ch}</i>' for k, ch in enumerate(s))
B("blur-swap-label","Blur Swap","Each letter of the label blurs and floats away in turn while the new label focuses into place from below.",
 '<button class="fx"><span class="a">' + letters("Continue") + '</span><span class="b" aria-hidden="true">' + letters("Let's go") + '</span></button>',
 r'''.fx{color:#fff;background:#5e5ce6;overflow:hidden;min-width:170px}.fx span{display:flex;justify-content:center}.fx .b{position:absolute;inset:0;align-items:center}
.fx i{font-style:normal;display:inline-block;transition:transform .5s cubic-bezier(.2,.8,.2,1),filter .5s,opacity .5s;transition-delay:calc(var(--i)*25ms)}
.fx .b i{opacity:0;filter:blur(6px);transform:translateY(70%)}
.fx:hover .a i,.fx.demo .a i{opacity:0;filter:blur(6px);transform:translateY(-70%)}.fx:hover .b i,.fx.demo .b i{opacity:1;filter:none;transform:none}''',
 params=[("letters()","wrap each character in <i style='--i:n'>"),("25ms","per-letter stagger"),("blur(6px)","softness of the swap")])

B("stacked-layers","Stacked Layers","On hover the button lifts and two outline layers fan out behind it, like a stack of cards.",
 '<button class="fx"><i></i><i></i>Get started</button>',
 r'''.fx{color:#000;background:none;isolation:isolate;border-radius:14px;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fx::before,.fx i{content:'';position:absolute;inset:0;border-radius:inherit;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fx::before{background:#ffd60a;z-index:-1}.fx i{box-shadow:inset 0 0 0 1.5px #ffd60a;z-index:-2}.fx i+i{z-index:-3;opacity:.5}
.fx:hover,.fx.demo{transform:translate(-5px,-5px)}.fx:hover i,.fx.demo i{transform:translate(7px,7px)}.fx:hover i+i,.fx.demo i+i{transform:translate(14px,14px)}
.fx:active{transform:none}''',
 params=[("#ffd60a","face and outline color"),("translate(7px,7px)","spacing between layers"),("transition","lift timing")])

B("gooey-button","Gooey Button","Liquid blobs stretch out of the top and bottom edges on hover and snap back with an elastic, gooey join.",
 r'''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="6" result="b"/><feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 20 -9"/></filter></svg><button class="fx"><span class="g"><i></i><i></i><i></i><i></i></span><b>Download</b></button>''',
 r'''.fx{color:#fff;background:none;padding:0}.fx b{position:relative;display:block;padding:16px 34px}
.g{position:absolute;inset:-34px -10px;filter:url(#goo);pointer-events:none}
.g::before{content:'';position:absolute;inset:34px 10px;border-radius:999px;background:#0a84ff}
.g i{position:absolute;top:50%;width:22px;height:22px;margin-top:-11px;border-radius:50%;background:#0a84ff;transition:transform .7s cubic-bezier(.3,1.5,.5,1)}
.g i:nth-child(1){left:22%}.g i:nth-child(2){left:42%;transition-delay:.05s}.g i:nth-child(3){left:60%;transition-delay:.1s}.g i:nth-child(4){left:76%;transition-delay:.15s}
.fx:hover .g i:nth-child(odd),.fx.demo .g i:nth-child(odd){transform:translateY(28px) scale(.8)}.fx:hover .g i:nth-child(even),.fx.demo .g i:nth-child(even){transform:translateY(-28px) scale(.8)}''',
 params=[("stdDeviation / 20 -9","goo strength in the SVG filter"),("translateY(28px)","how far the blobs stretch"),("#0a84ff","button and blob color")])

B("corner-brackets","Corner Brackets","Four corner brackets float outside the label and close in on hover until they join into a frame.",
 '<button class="fx">View project<i></i><i></i><i></i><i></i></button>',
 r'''.fx{color:#f5f5f7;background:none;border-radius:0;padding:18px 32px;letter-spacing:.02em;transition:letter-spacing .5s cubic-bezier(.2,.8,.2,1)}
.fx i{position:absolute;box-sizing:border-box;width:12px;height:12px;border:0 solid #f5f5f7;transition:transform .5s cubic-bezier(.2,.8,.2,1),width .5s cubic-bezier(.2,.8,.2,1),height .5s cubic-bezier(.2,.8,.2,1)}
.fx i:nth-child(1){top:0;left:0;border-width:1.5px 0 0 1.5px;transform:translate(-10px,-10px)}.fx i:nth-child(2){top:0;right:0;border-width:1.5px 1.5px 0 0;transform:translate(10px,-10px)}
.fx i:nth-child(3){bottom:0;left:0;border-width:0 0 1.5px 1.5px;transform:translate(-10px,10px)}.fx i:nth-child(4){bottom:0;right:0;border-width:0 1.5px 1.5px 0;transform:translate(10px,10px)}
.fx:hover i,.fx.demo i{transform:none;width:51%;height:51%}.fx:hover,.fx.demo{letter-spacing:.1em}''',
 params=[("12px","resting bracket size"),("translate(10px)","resting distance from the label"),("1.5px","line weight")])

B("dot-expand","Dot Expand","A small dot beside the label swells to flood the whole button, flipping the text color as it spreads.",
 '<button class="fx"><i></i><span>Get in touch</span></button>',
 r'''.fx{color:#1d1d1f;background:#fff;overflow:hidden;isolation:isolate;padding:16px 30px 16px 46px;transition:color .5s cubic-bezier(.7,0,.2,1),padding .5s cubic-bezier(.7,0,.2,1)}
.fx i{position:absolute;left:22px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:#1d1d1f;z-index:-1;transition:transform .65s cubic-bezier(.7,0,.2,1)}
.fx:hover,.fx.demo{color:#fff;padding:16px 38px}.fx:hover i,.fx.demo i{transform:scale(52)}''',
 params=[("scale(52)","make it larger for wider buttons"),("padding change","keeps width constant while the label recenters"),("#1d1d1f","dot and fill color")])

B("circle-to-pill","Circle to Pill","A round arrow badge stretches into a full pill behind the label on hover, nudging the arrow forward.",
 '<button class="fx"><i><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i><span>Learn more</span></button>',
 r'''.fx{color:#f5f5f7;background:none;padding:0;height:52px;display:inline-flex;align-items:center;isolation:isolate}
.fx i{position:absolute;left:0;top:0;width:52px;height:52px;border-radius:26px;background:#0a84ff;z-index:-1;transition:width .6s cubic-bezier(.7,0,.2,1)}
.fx svg{position:absolute;left:14px;top:14px;width:24px;height:24px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .6s cubic-bezier(.7,0,.2,1)}
.fx span{padding:0 26px 0 70px}.fx:hover i,.fx.demo i{width:100%}.fx:hover svg,.fx.demo svg{transform:translateX(6px)}''',
 params=[("52px","circle diameter; the label padding follows it"),("#0a84ff","circle color"),("transition","stretch timing")])

B("shockwave-press","Shockwave Press","Each click squashes the button and sends two soft rings rippling outward from its edges.",
 '<button class="fx">Tap</button>',
 r'''.fx{color:#fff;background:#ff375f;padding:18px 44px}.fx.hit{animation:sq .55s cubic-bezier(.3,1.6,.5,1)}
.fx::before,.fx::after{content:'';position:absolute;inset:0;border-radius:inherit;pointer-events:none}
.fx.hit::before{animation:wv .8s cubic-bezier(.2,.8,.2,1)}.fx.hit::after{animation:wv .8s .12s cubic-bezier(.2,.8,.2,1) both}
@keyframes sq{0%{transform:none}20%{transform:scale(.9,.86)}}@keyframes wv{0%{box-shadow:0 0 0 0 #ff375fcc}100%{box-shadow:0 0 0 26px #ff375f00}}''',
 JS(r'''const b=document.querySelector('.fx');function hit(){b.classList.remove('hit');void b.offsetWidth;b.classList.add('hit')}b.addEventListener('pointerdown',hit);
const it=setInterval(hit,1500);addEventListener('pointermove',()=>clearInterval(it),{once:true});'''),
 params=[("scale(.9,.86)","squash depth"),("26px","ring travel distance"),("#ff375f","button and ring color")])

# ---------------------------------------------------------------- links & cards
CYC = r'''const L=[...document.querySelectorAll('.lk')];let k=0;const it=setInterval(()=>{L.forEach((l,i)=>l.classList.toggle('demo',i===k%L.length));k++},1200);
addEventListener('pointermove',()=>{clearInterval(it);L.forEach(l=>l.classList.remove('demo'))},{once:true});'''
U("ink-sweep-link","Ink Sweep Link","Inline links whose text color sweeps left to right like wet ink as a matching underline draws beneath.",
 r'''<p>Read the <a class="lk" href="#">field notes</a>, browse the <a class="lk" href="#">full archive</a>, or just say <a class="lk" href="#">hello</a>.</p>''',
 r'''p{margin:0;max-width:min(86vw,560px);font-size:clamp(20px,3.4vw,30px);font-weight:600;letter-spacing:-.02em;line-height:1.4;text-align:center;color:#1d1d1f}
.lk{position:relative;text-decoration:none;background:linear-gradient(90deg,#0071e3 0 50%,#1d1d1f 50% 100%) 100% 0/200% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;box-shadow:inset 0 -2px 0 #e3e3e8;transition:background-position .6s cubic-bezier(.7,0,.2,1)}
.lk::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2px;background:#0071e3;transform:scaleX(0);transform-origin:left;transition:transform .6s cubic-bezier(.7,0,.2,1)}
.lk:hover,.lk:focus-visible,.lk.demo{background-position:0 0}.lk:hover::after,.lk:focus-visible::after,.lk.demo::after{transform:scaleX(1)}.lk:focus-visible{outline:none}''',
 CYC, "#fff", D, ["css","link","hover","text"], [("#0071e3","sweep and underline color"),("200% background","the two-tone gradient that slides"),("transition","sweep timing")])

U("dotted-to-solid-link","Dotted to Solid Link","Navigation links with a dotted underline that a solid line sweeps over on hover.",
 r'''<nav><a class="lk" href="#">Journal</a><a class="lk" href="#">Projects</a><a class="lk" href="#">Contact</a></nav>''',
 r'''nav{display:flex;gap:clamp(20px,5vw,44px);font-size:clamp(18px,3vw,24px);font-weight:500}
.lk{color:#f5f5f7;text-decoration:none;padding-bottom:7px;background:linear-gradient(#f5f5f7,#f5f5f7) 0 100%/0% 1.5px no-repeat,radial-gradient(circle,#ffffff80 .9px,transparent 1.3px) 0 100%/6px 3px repeat-x;transition:background-size .55s cubic-bezier(.7,0,.2,1)}
.lk:hover,.lk:focus-visible,.lk.demo{background-size:100% 1.5px,6px 3px}.lk:focus-visible{outline:none}''',
 CYC, tags=["css","link","hover","navigation"], params=[("6px 3px","dot spacing and row height"),("1.5px","solid line weight"),("transition","sweep timing")])

U("card-fan","Card Fan","A neat stack of cards that fans out on hover, the top card lifting while the others swing aside.",
 r'''<div class="fan" tabindex="0"><i></i><i></i><i></i></div>''',
 r'''.fan{position:relative;width:min(36vw,150px);aspect-ratio:3/4;cursor:pointer;outline:none}
.fan i{position:absolute;inset:0;border-radius:18px;box-shadow:0 20px 40px #0007,inset 0 0 0 1px #ffffff1f;transform-origin:50% 120%;transition:transform .65s cubic-bezier(.2,.9,.2,1.1)}
.fan i::before{content:'';position:absolute;left:12%;right:30%;bottom:12%;height:6%;border-radius:4px;background:#ffffff59;box-shadow:0 -170% 0 #ffffff33}
.fan i:nth-child(1){background:linear-gradient(160deg,#5e5ce6,#2b2a7a);transform:rotate(-4deg)}.fan i:nth-child(2){background:linear-gradient(160deg,#ff9f0a,#c4500a);transform:rotate(3deg)}.fan i:nth-child(3){background:linear-gradient(160deg,#ff375f,#8a1633)}
.fan:hover i:nth-child(1),.fan:focus i:nth-child(1),.fan.demo i:nth-child(1){transform:rotate(-16deg) translateX(-28%)}
.fan:hover i:nth-child(2),.fan:focus i:nth-child(2),.fan.demo i:nth-child(2){transform:rotate(16deg) translateX(28%)}
.fan:hover i:nth-child(3),.fan:focus i:nth-child(3),.fan.demo i:nth-child(3){transform:translateY(-10%)}''',
 TOG('.fan'), tags=["css","card","hover","stack"], params=[("rotate(±16deg)","spread angle"),("transform-origin 50% 120%","pivot point below the stack"),("gradients","card colors")])

U("pressable-card","Pressable Card","A content card that lifts on hover and physically sinks with a tighter shadow when pressed.",
 r'''<a class="cd" href="#"><div class="im"></div><div class="bd"><h4>Weekend sketchbook</h4><p>12 min read</p></div></a>''',
 r'''.cd{display:block;width:min(78vw,280px);border-radius:20px;background:#fff;color:#1d1d1f;text-decoration:none;overflow:hidden;box-shadow:0 1px 2px #0000000f,0 6px 20px #00000012;transition:transform .45s cubic-bezier(.2,.8,.2,1),box-shadow .45s cubic-bezier(.2,.8,.2,1)}
.cd .im{height:min(150px,34vh);background:linear-gradient(135deg,#64d2ff,#5e5ce6);transition:transform .7s cubic-bezier(.2,.8,.2,1)}
.cd .bd{position:relative;background:#fff;padding:16px 18px 18px}.cd h4{margin:0;font-size:17px}.cd p{margin:4px 0 0;color:#86868b;font-size:14px}
.cd:hover,.cd.hv{transform:translateY(-4px);box-shadow:0 2px 4px #0000000f,0 18px 40px #0000001f}.cd:hover .im,.cd.hv .im{transform:scale(1.05)}
.cd:active,.cd.pr{transform:scale(.97);box-shadow:0 1px 2px #0000000f,0 4px 12px #00000012;transition-duration:.15s}
.cd:focus-visible{outline:2px solid #0071e3;outline-offset:3px}''',
 r'''const c=document.querySelector('.cd');let auto=true;addEventListener('pointermove',()=>{auto=false;c.classList.remove('hv','pr')},{once:true});c.addEventListener('click',e=>e.preventDefault());
const seq=[['hv',900],['hv pr',220],['hv',700],['',900]];let k=0;(function step(){if(!auto)return;const [s,ms]=seq[k++%seq.length];c.className='cd '+s;setTimeout(step,ms)})();''',
 "#f5f5f7", D, ["css","card","press","hover"], [("translateY(-4px)","hover lift"),("scale(.97)","press depth"),("shadows","resting, lifted and pressed elevations")])

U("selectable-cards","Selectable Cards","Option cards that gain a blue ring and a springy check badge when chosen while the others step back.",
 '<div class="ops">' + ''.join(f'<button class="op" aria-pressed="false"><span class="ck"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg></span><b>{a}</b><small>{b}</small><em>{c}</em></button>' for a,b,c in [("Starter","1 seat","Free"),("Standard","5 seats","$9"),("Team","Unlimited","$19")]) + '</div>',
 r'''.ops{display:grid;grid-template-columns:repeat(3,minmax(0,140px));gap:12px;width:min(92vw,460px);justify-content:center}
.op{all:unset;cursor:pointer;position:relative;padding:18px 16px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;display:flex;flex-direction:column;gap:4px;transition:box-shadow .3s,transform .35s cubic-bezier(.2,.8,.2,1),opacity .3s}
.op:hover{box-shadow:inset 0 0 0 1px #86868b}.op:active{transform:scale(.97)}.op:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.op b{font-size:16px}.op small{color:#86868b;font-size:13px}.op em{font-style:normal;font-size:22px;font-weight:700;margin-top:10px}
.op.on{box-shadow:inset 0 0 0 2px #0071e3,0 8px 24px #0071e31f}
.ck{position:absolute;top:12px;right:12px;width:22px;height:22px;border-radius:50%;background:#0071e3;display:grid;place-items:center;transform:scale(0);transition:transform .45s cubic-bezier(.2,1.6,.4,1)}
.ck svg{width:12px;height:12px;fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:12;stroke-dashoffset:12;transition:stroke-dashoffset .3s .15s}
.op.on .ck{transform:scale(1)}.op.on .ck svg{stroke-dashoffset:0}.ops:has(.on) .op:not(.on){opacity:.65}''',
 r'''const ops=[...document.querySelectorAll('.op')];let k=1;function sel(i){k=i;ops.forEach((o,j)=>{o.classList.toggle('on',j===i);o.setAttribute('aria-pressed',j===i)})}
ops.forEach((o,i)=>o.addEventListener('click',()=>sel(i)));sel(1);const it=setInterval(()=>sel((k+1)%ops.length),1500);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","card","select","form"], [("#0071e3","ring and badge color"),("opacity:.65","dimming of unselected options"),("cubic-bezier(.2,1.6,.4,1)","badge spring")])

U("swipe-row-actions","Swipe Row Actions","List rows that slide aside to reveal Archive and Delete actions, which glide in with a slight parallax.",
 '<div class="ls">' + ''.join(f'<div class="rw"><div class="ac"><button class="a1">Archive</button><button class="a2">Delete</button></div><div class="fg"><i style="--c:{c}"></i><div><b>{t}</b><small>{s}</small></div><time>{h}</time></div></div>' for c,t,s,h in [("#ff9f0a","Weekly sync","Notes and next steps from today","10:24"),("#30d158","Trip ideas","Three options for the long weekend","9:02"),("#5e5ce6","Design review","Feedback on the new layout","Mon")]) + '</div>',
 r'''.ls{width:min(90vw,400px);border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.rw{position:relative;height:68px;overflow:hidden}.rw+.rw .fg{box-shadow:inset 0 1px 0 #f0f0f2}
.ac{position:absolute;inset:0;display:flex;justify-content:flex-end}
.ac button{all:unset;cursor:pointer;width:76px;display:grid;place-items:center;color:#fff;font-size:13px;font-weight:600;transform:translateX(40px);transition:transform .55s cubic-bezier(.2,.9,.25,1)}
.a1{background:#0a84ff}.a2{background:#ff3b30}.rw.open .ac button{transform:none}
.fg{position:absolute;inset:0;display:flex;align-items:center;gap:12px;padding:0 16px;background:#fff;cursor:pointer;transition:transform .55s cubic-bezier(.2,.9,.25,1)}.rw.open .fg{transform:translateX(-152px)}
.fg i{flex:none;width:40px;height:40px;border-radius:50%;background:var(--c)}.fg div{flex:1;min-width:0}
.fg b{display:block;font-size:15px}.fg small{display:block;color:#86868b;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fg time{align-self:flex-start;margin-top:14px;color:#86868b;font-size:12px}''',
 r'''const rs=[...document.querySelectorAll('.rw')];let k=0;const open=i=>rs.forEach((r,j)=>r.classList.toggle('open',j===i&&!r.classList.contains('open')));
rs.forEach((r,i)=>{r.querySelector('.fg').addEventListener('click',()=>open(i));r.querySelectorAll('.ac button').forEach(b=>b.addEventListener('click',()=>r.classList.remove('open')))});
const it=setInterval(()=>{const o=rs.findIndex(r=>r.classList.contains('open'));if(o>=0)open(o);else open(k++%rs.length)},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","list","swipe","mobile"], [("translateX(-152px)","total width of the action buttons"),("translateX(40px)","parallax offset of the actions"),("cubic-bezier(.2,.9,.25,1)","slide curve")])

B("bell-ring","Bell Ring","A notification bell that swings with a decaying wobble, its clapper trailing, as a red dot pops in.",
 r'''<button class="fx bl" aria-label="Notifications"><svg viewBox="0 0 24 24"><g class="bd"><path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path class="cl" d="M10 20.5a2 2 0 0 0 4 0"/></g></svg><i></i></button>''',
 r'''.bl{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14}
.bl svg{width:30px;height:30px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round;stroke-linecap:round;overflow:visible}
.bl .bd,.bl .cl{transform-origin:12px 4px}
.bl:hover .bd,.bl.demo .bd{animation:ring 1.1s cubic-bezier(.36,.07,.19,.97)}.bl:hover .cl,.bl.demo .cl{animation:clap 1.1s cubic-bezier(.36,.07,.19,.97)}
@keyframes ring{10%{transform:rotate(14deg)}20%{transform:rotate(-12deg)}30%{transform:rotate(10deg)}40%{transform:rotate(-7deg)}50%{transform:rotate(4deg)}60%{transform:rotate(-2deg)}70%,100%{transform:none}}
@keyframes clap{10%{transform:translateX(-1.6px)}20%{transform:translateX(1.6px)}30%{transform:translateX(-1.2px)}40%{transform:translateX(1px)}55%,100%{transform:none}}
.bl i{position:absolute;top:15px;right:17px;width:10px;height:10px;border-radius:50%;background:#ff453a;box-shadow:0 0 0 2.5px #1c1c1e;transform:scale(0);transition:transform .45s cubic-bezier(.2,1.6,.4,1) .15s}
.bl:hover i,.bl.demo i{transform:scale(1)}''',
 tags=["css","icon","notification","hover"], params=[("@keyframes ring","swing angles and decay"),("transform-origin 12px 4px","pivot at the bell's top"),("#ff453a","badge color")])

U("live-avatar-ring","Live Avatar Ring","An avatar inside a slowly rotating gradient ring with a pulsing halo and a LIVE tag.",
 r'''<div class="av" tabindex="0"><i class="rg"></i><span class="ph">AB</span><b class="lv">LIVE</b></div>''',
 r'''@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}
.av{position:relative;width:120px;height:120px;display:grid;place-items:center;cursor:pointer;outline:none}
.rg{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from var(--a),#ff9f0a,#ff375f,#bf5af2,#5e5ce6,#ff9f0a);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3px));mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3px));animation:sp 4s linear infinite}
@keyframes sp{to{--a:360deg}}
.av::after{content:'';position:absolute;inset:-6px;border-radius:50%;border:2px solid #ff375f;opacity:0;animation:pr 2s cubic-bezier(.2,.6,.3,1) infinite}@keyframes pr{0%{transform:scale(.95);opacity:.7}100%{transform:scale(1.25);opacity:0}}
.ph{width:104px;height:104px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#3a3a3c,#1c1c1e);font-size:32px;font-weight:600;color:#f5f5f7;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.av:hover .ph,.av:focus-visible .ph{transform:scale(.93)}
.lv{position:absolute;bottom:-6px;padding:4px 10px;border-radius:6px;background:#ff375f;color:#fff;font-size:11px;letter-spacing:.08em;box-shadow:0 0 0 3px #0b0b0d;animation:pl 2s ease-in-out infinite}@keyframes pl{50%{transform:scale(1.08)}}''',
 tags=["css","avatar","status","ui"], params=[("conic-gradient colors","ring palette"),("4s","ring rotation period"),("calc(100% - 4px)","ring thickness")])

U("otp-input","One-Time Code Input","Six code boxes with a blinking caret; each digit pops in, and the row turns green once the code is complete.",
 '<div class="w"><div class="otp">' + '<span class="bx"></span>'*6 + '</div><p class="msg">Enter the 6-digit code</p></div>',
 r'''.w{display:grid;gap:18px;justify-items:center}.otp{display:flex;gap:clamp(6px,1.6vw,10px)}
.bx{width:clamp(38px,9vw,52px);height:clamp(48px,11vw,62px);border-radius:12px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff1f;display:grid;place-items:center;font-size:26px;font-weight:600;font-variant-numeric:tabular-nums;transition:box-shadow .25s,background .25s}
.bx.cur{box-shadow:inset 0 0 0 2px #0a84ff,0 0 0 4px #0a84ff26}.bx.cur::after{content:'';width:2px;height:26px;background:#0a84ff;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.bx.f{animation:pop .3s cubic-bezier(.2,1.6,.4,1)}@keyframes pop{50%{transform:scale(1.1)}}
.otp.ok .bx{box-shadow:inset 0 0 0 2px #30d158;background:#30d1581a;transition-delay:calc(var(--i)*45ms)}
.msg{margin:0;color:#8e8e93;font-size:14px;transition:color .3s}.ok+.msg{color:#30d158}''',
 r'''const bx=[...document.querySelectorAll('.bx')],otp=document.querySelector('.otp'),msg=document.querySelector('.msg');bx.forEach((b,i)=>b.style.setProperty('--i',i));let v='',auto=true;
function draw(){bx.forEach((b,i)=>{const ch=v[i]||'';if(b.textContent!==ch){b.textContent=ch;if(ch){b.classList.remove('f');void b.offsetWidth;b.classList.add('f')}}b.classList.toggle('cur',i===v.length)});const ok=v.length===6;otp.classList.toggle('ok',ok);msg.textContent=ok?'Verified':'Enter the 6-digit code'}
addEventListener('keydown',e=>{if(/^\d$/.test(e.key)&&v.length<6){auto=false;v+=e.key;draw()}else if(e.key==='Backspace'){auto=false;v=v.slice(0,-1);draw()}});
const code='482915';draw();(function tick(){if(!auto)return;if(v.length<6){v+=code[v.length];draw();setTimeout(tick,v.length===6?1800:320)}else{v='';draw();setTimeout(tick,700)}})();''',
 tags=["css","form","input","code"], params=[("6 boxes","add or remove .bx spans and update the length check"),("#0a84ff / #30d158","active and success colors"),("keydown handler","connect to your real verification step")])

U("strength-meter","Strength Meter","A secret field whose four-segment meter fills and shifts from red to green as the entry gets stronger.",
 r'''<div class="pw"><label>Password</label><div class="fd"><span class="dots"></span><i class="caret"></i></div><div class="mt"><i></i><i></i><i></i><i></i></div><p class="lb">&nbsp;</p></div>''',
 r'''.pw{width:min(84vw,340px)}.pw label{display:block;font-size:13px;font-weight:600;color:#6e6e73;margin-bottom:8px}
.fd{display:flex;align-items:center;gap:6px;height:52px;padding:0 16px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 2px #0071e3,0 0 0 4px #0071e31f;overflow:hidden}
.dots{display:flex;gap:6px}.dots b{flex:none;width:9px;height:9px;border-radius:50%;background:#1d1d1f;animation:dp .3s cubic-bezier(.2,1.6,.4,1)}@keyframes dp{from{transform:scale(0)}}
.caret{flex:none;width:2px;height:22px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.mt{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:12px}.mt i{position:relative;height:5px;border-radius:3px;background:#e3e3e8;overflow:hidden}
.mt i::after{content:'';position:absolute;inset:0;background:var(--c,#e3e3e8);transform:scaleX(0);transform-origin:left;transition:transform .45s cubic-bezier(.2,.8,.2,1),background .3s}
.mt i.on::after{transform:none}.lb{margin:8px 0 0;font-size:13px;font-weight:600;color:var(--c,#86868b);transition:color .3s}''',
 r'''const pw=document.querySelector('.pw'),dots=pw.querySelector('.dots'),seg=[...pw.querySelectorAll('.mt i')],lb=pw.querySelector('.lb');
const C=['#ff3b30','#ff9f0a','#ffcc00','#34c759'],T=['Weak','Fair','Good','Strong'];let n=0,dir=1;
function draw(){while(dots.children.length<n)dots.appendChild(document.createElement('b'));while(dots.children.length>n)dots.lastChild.remove();
 const lv=n===0?0:n<4?1:n<7?2:n<10?3:4;pw.style.setProperty('--c',lv?C[lv-1]:'#86868b');seg.forEach((s,i)=>s.classList.toggle('on',i<lv));lb.innerHTML=lv?T[lv-1]:'&nbsp;'}
(function tick(){if(dir>0){n++;if(n>=12)dir=0}else if(dir<0){n--;if(n<=0)dir=2}draw();
 if(dir===0){dir=-1;return setTimeout(tick,1600)}if(dir===2){dir=1;return setTimeout(tick,800)}setTimeout(tick,dir>0?150:45)})();''',
 "#f5f5f7", D, ["css","form","meter","ui"], [("C / T arrays","segment colors and labels"),("level thresholds","replace with your real strength check"),("transition","segment fill timing")])

U("autocomplete","Autocomplete","A search field whose suggestion list unfolds under it as you type, bolding the matched letters and moving the highlight.",
 r'''<div class="ac"><div class="fd"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span class="tx"></span><i class="caret"></i></div><ul></ul></div>''',
 r'''.ac{width:min(86vw,380px);height:300px}
.fd{display:flex;align-items:center;height:50px;padding:0 16px;border-radius:14px;background:#fff;box-shadow:0 1px 2px #0000000d,0 6px 20px #0000000f;font-size:17px}
.fd svg{flex:none;width:18px;height:18px;margin-right:10px;fill:none;stroke:#86868b;stroke-width:2;stroke-linecap:round}
.caret{width:2px;height:20px;margin-left:1px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.tx:empty::before{content:'Search';color:#aeaeb2}
ul{list-style:none;margin:8px 0 0;padding:6px;border-radius:14px;background:#fff;box-shadow:0 10px 30px #0000001a;opacity:0;transform:translateY(-6px) scale(.98);transform-origin:top;transition:opacity .25s,transform .35s cubic-bezier(.2,.8,.2,1)}
.ac.open ul{opacity:1;transform:none}
li{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:9px;font-size:15px;color:#6e6e73;animation:li .35s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d);transition:background .15s}
@keyframes li{from{opacity:0;transform:translateY(-4px)}}li b{color:#1d1d1f}li.on,li:hover{background:#f2f2f7}
li::before{content:'';width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #c7c7cc}''',
 r'''const I=['Animation','Anchor links','Angles and arcs','Annotations','Background blur','Border radius','Box shadow','Bounce easing'];
const ac=document.querySelector('.ac'),ul=ac.querySelector('ul'),tx=ac.querySelector('.tx');let q='',last=null,auto=true;
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){tx.textContent=q;ac.classList.toggle('open',!!q);if(q===last){const ls=[...ul.children];if(ls.length>1){const i=ls.findIndex(l=>l.classList.contains('on'));ls[i].classList.remove('on');ls[(i+1)%ls.length].classList.add('on')}return}
 last=q;if(!q)return;const lq=q.toLowerCase(),r=I.filter(s=>s.toLowerCase().startsWith(lq)).slice(0,5);
 ul.innerHTML=r.map((s,k)=>`<li style="--d:${k*35}ms" class="${k?'':'on'}"><span><b>${esc(s.slice(0,q.length))}</b>${esc(s.slice(q.length))}</span></li>`).join('')||'<li>No matches</li>'}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')q=q.slice(0,-1);else if(e.key.length===1)q+=e.key;else return;render()});
const S=['','a','an','an','an','an','a','','','b','bo','bo','bo','bo','b','',''];let k=0;(function tick(){if(!auto)return;q=S[k++%S.length];render();setTimeout(tick,420)})();''',
 "#f5f5f7", D, ["css","search","autocomplete","form"], [("I list","suggestion source"),("startsWith","swap for includes() to match anywhere"),("S list","demo typing script")])

U("character-ring","Character Count Ring","A compose box with a ring that fills as you type, turning amber near the limit and red past it.",
 r'''<div class="ta"><div class="tx" aria-label="Message"></div><div class="ft"><span class="ct"></span><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" class="tr"/><circle cx="18" cy="18" r="15" class="pr"/></svg></div></div>''',
 r'''.ta{width:min(88vw,420px);box-sizing:border-box;padding:18px 18px 12px;border-radius:18px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14}
.tx{min-height:104px;font-size:17px;line-height:1.5;color:#f5f5f7;overflow-wrap:break-word}.tx .over{background:#ff453a40;color:#ffb3ae;border-radius:3px}
.tx::after{content:'';display:inline-block;width:2px;height:1.1em;margin-left:1px;vertical-align:-.2em;background:#0a84ff;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.ft{display:flex;justify-content:flex-end;align-items:center;gap:10px;margin-top:8px;padding-top:10px;border-top:1px solid #ffffff14}
.ct{font-size:13px;font-variant-numeric:tabular-nums;opacity:0;transition:opacity .3s,color .3s}.warn .ct{opacity:1;color:#ff9f0a}.bad .ct{color:#ff453a}
.ft svg{width:26px;height:26px;transform:rotate(-90deg);transition:transform .45s cubic-bezier(.2,1.6,.4,1)}.warn svg{transform:rotate(-90deg) scale(1.2)}
.ft circle{fill:none;stroke-width:3}.tr{stroke:#ffffff1f}.pr{stroke:#0a84ff;stroke-linecap:round;stroke-dasharray:94.25;stroke-dashoffset:94.25;transition:stroke-dashoffset .2s,stroke .3s}
.warn .pr{stroke:#ff9f0a}.bad .pr{stroke:#ff453a}''',
 r'''const LIM=100,ta=document.querySelector('.ta'),tx=ta.querySelector('.tx'),ct=ta.querySelector('.ct'),pr=ta.querySelector('.pr');
const TEXT='Shipped the new onboarding flow today. Small details, smoother steps, and a calmer first minute for everyone who signs up.';let v='',auto=true;
function draw(){tx.textContent=v.slice(0,LIM);if(v.length>LIM){const s=document.createElement('span');s.className='over';s.textContent=v.slice(LIM);tx.appendChild(s)}
 const n=v.length,left=LIM-n;pr.style.strokeDashoffset=94.25*(1-Math.min(n/LIM,1));ta.classList.toggle('warn',left<=20);ta.classList.toggle('bad',left<0);ct.textContent=left}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')v=v.slice(0,-1);else if(e.key.length===1)v+=e.key;else return;e.preventDefault();draw()});
(function tick(){if(!auto)return;if(v.length<TEXT.length){v=TEXT.slice(0,v.length+1);draw();setTimeout(tick,v.length===TEXT.length?2000:55)}else{v='';draw();setTimeout(tick,600)}})();''',
 tags=["css","form","counter","compose"], params=[("LIM","character limit"),("20","how close to the limit the warning starts"),("94.25","ring circumference (2 x pi x r)")])

U("task-strike","Task Strike","A to-do list where checking an item springs its circle green, draws the tick and strikes a line through the text.",
 '<ul class="tl">' + ''.join(f'<li><button class="cb" aria-label="Mark done"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4L18 8"/></svg></button><span>{t}</span></li>' for t in ["Review the draft","Reply to comments","Book a meeting room","Water the plants"]) + '</ul>',
 r'''.tl{list-style:none;margin:0;padding:6px 18px;width:min(86vw,360px);border-radius:18px;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.tl li{display:flex;align-items:center;gap:14px;padding:12px 0;font-size:16px}.tl li+li{border-top:1px solid #f0f0f2}
.cb{all:unset;cursor:pointer;flex:none;width:24px;height:24px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #c7c7cc;display:grid;place-items:center;transition:background .3s,box-shadow .3s}.cb:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.cb svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:20;stroke-dashoffset:20;transition:stroke-dashoffset .35s .1s cubic-bezier(.2,.8,.2,1)}
.tl span{position:relative;transition:color .4s}.tl span::after{content:'';position:absolute;left:-2px;right:-2px;top:54%;height:1.5px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.7,0,.2,1)}
.done .cb{background:#34c759;box-shadow:none;animation:pp .45s cubic-bezier(.2,1.6,.4,1)}@keyframes pp{50%{transform:scale(1.18)}}
.done .cb svg{stroke-dashoffset:0}.done span{color:#aeaeb2}.done span::after{transform:scaleX(1)}''',
 r'''const li=[...document.querySelectorAll('.tl li')];li.forEach(l=>l.querySelector('.cb').addEventListener('click',()=>l.classList.toggle('done')));
let k=0;const it=setInterval(()=>{if(k<li.length)li[k].classList.add('done');else if(k===li.length+1)li.forEach(l=>l.classList.remove('done'));k=(k+1)%(li.length+3)},700);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#f5f5f7", D, ["css","checkbox","list","todo"], [("#34c759","done color"),("span::after","strike line weight and position"),("stroke-dasharray","tick draw length")])

U("snackbar-undo","Undo Snackbar","Deleting a row folds it away and raises a snackbar with a draining timer; Undo brings the row back.",
 r'''<ul class="ls"><li><i style="--c:#0a84ff"></i>Quarterly notes</li><li class="tg"><i style="--c:#ff9f0a"></i>Photo selects</li><li><i style="--c:#30d158"></i>Reading list</li></ul><div class="sb" role="status"><span>1 item deleted</span><button>Undo</button><b></b></div>''',
 r'''.ls{list-style:none;margin:0;padding:0;width:min(86vw,340px)}
.ls li{display:flex;align-items:center;gap:12px;height:56px;padding:0 16px;margin-bottom:8px;border-radius:14px;background:#1c1c1e;font-size:15px;cursor:pointer;overflow:hidden;transition:opacity .35s,transform .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1) .1s,margin .45s cubic-bezier(.2,.8,.2,1) .1s,background .2s}
.ls li:hover{background:#2c2c2e}.ls li i{flex:none;width:28px;height:28px;border-radius:8px;background:var(--c)}
.ls li.gone{opacity:0;transform:translateX(-30px) scale(.96);height:0;margin-bottom:0}
.sb{position:fixed;left:50%;bottom:24px;display:flex;align-items:center;gap:24px;padding:12px 12px 12px 20px;border-radius:14px;background:#f5f5f7;color:#1d1d1f;font-size:15px;box-shadow:0 16px 40px #0008;overflow:hidden;transform:translate(-50%,160%);transition:transform .5s cubic-bezier(.2,1.1,.3,1)}
.sb.on{transform:translate(-50%,0)}
.sb button{all:unset;cursor:pointer;color:#0071e3;font-weight:600;padding:6px 10px;border-radius:8px;transition:background .2s,transform .15s}.sb button:hover,.sb button.hv{background:#0071e31a}.sb button:active{transform:scale(.95)}
.sb b{position:absolute;left:0;bottom:0;height:3px;width:100%;background:#0071e3;transform-origin:left;transform:scaleX(0)}.sb.on b{animation:tm 4s linear forwards}@keyframes tm{from{transform:scaleX(1)}}''',
 r'''const ls=[...document.querySelectorAll('.ls li')],tg=document.querySelector('.tg'),sb=document.querySelector('.sb'),ub=sb.querySelector('button');let cur=null,tm,auto=true;
function del(li){if(cur&&cur!==li)cur=null;cur=li;li.classList.add('gone');sb.classList.remove('on');void sb.offsetWidth;sb.classList.add('on');clearTimeout(tm);tm=setTimeout(()=>{sb.classList.remove('on');cur=null;if(ls.every(l=>l.classList.contains('gone')))setTimeout(()=>ls.forEach(l=>l.classList.remove('gone')),600)},4000)}
function undo(){if(cur)cur.classList.remove('gone');cur=null;sb.classList.remove('on');clearTimeout(tm)}
ls.forEach(li=>li.addEventListener('click',()=>del(li)));ub.addEventListener('click',undo);addEventListener('pointerdown',()=>auto=false,{once:true});
(function loop(){if(!auto)return;del(tg);setTimeout(()=>{if(!auto)return;ub.classList.add('hv');setTimeout(()=>{ub.classList.remove('hv');if(auto){undo();setTimeout(loop,1300)}},450)},1500)})();''',
 tags=["css","snackbar","undo","ui"], params=[("4s","undo window; keep the timer animation equal"),(".gone","how the row folds away"),("#f5f5f7","snackbar surface")])

U("sliding-panels","Direction-Aware Tabs","Tabs whose content panels slide in from the side you are moving toward while an underline glides to the active tab.",
 r'''<div class="tb"><nav><button class="on">Overview</button><button>Details</button><button>Reviews</button><i></i></nav><div class="vp"><section style="--c:#0a84ff;--e:#0a4fa8"><b></b><p></p><p></p><p class="s"></p></section><section style="--c:#ff9f0a;--e:#b8580a"><b></b><p></p><p class="s"></p><p></p></section><section style="--c:#30d158;--e:#178a3a"><b></b><p class="s"></p><p></p><p></p></section></div></div>''',
 r'''.tb{width:min(88vw,400px)}nav{position:relative;display:flex;gap:4px;border-bottom:1px solid #e3e3e8}
nav button{all:unset;cursor:pointer;padding:12px 14px;font-size:15px;font-weight:500;color:#86868b;transition:color .3s}nav button.on,nav button:hover{color:#1d1d1f}nav button:focus-visible{box-shadow:inset 0 0 0 2px #0071e3;border-radius:8px}
nav i{position:absolute;bottom:-1px;left:0;height:2px;border-radius:1px;background:#1d1d1f;transition:transform .5s cubic-bezier(.2,.8,.2,1),width .5s cubic-bezier(.2,.8,.2,1)}
.vp{position:relative;height:min(190px,48vh);margin-top:16px;overflow:hidden}
section{position:absolute;inset:0;display:grid;grid-template-rows:1fr auto auto auto;gap:10px;opacity:0;transform:translateX(40px);transition:opacity .4s,transform .6s cubic-bezier(.2,.8,.2,1);pointer-events:none}
section.on{opacity:1;transform:none;pointer-events:auto}section.l{transform:translateX(-40px)}section.on.l{transform:none}
section b{border-radius:14px;background:linear-gradient(135deg,var(--c),var(--e))}section p{margin:0;height:10px;border-radius:5px;background:#e3e3e8}section p.s{width:55%}''',
 r'''const bs=[...document.querySelectorAll('nav button')],ss=[...document.querySelectorAll('section')],ind=document.querySelector('nav i');let k=0;
function go(j){k=j;bs.forEach((b,i)=>b.classList.toggle('on',i===j));ss.forEach((s,i)=>{s.classList.toggle('on',i===j);s.classList.toggle('l',i<j)});ind.style.width=bs[j].offsetWidth+'px';ind.style.transform=`translateX(${bs[j].offsetLeft}px)`}
bs.forEach((b,i)=>b.addEventListener('click',()=>{clearInterval(it);go(i)}));addEventListener('resize',()=>go(k));go(0);
const it=setInterval(()=>go((k+1)%bs.length),1600);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 "#fff", D, ["css","tabs","navigation","ui"], [("translateX(40px)","panel travel distance"),("--c / --e","panel header colors"),("transition","slide timing")])

U("keycaps","Keycaps","Soft keyboard keys that press down in sequence to type a word, with real key presses supported.",
 '<div class="kb"><div class="out"><span class="tx"></span><i></i></div><div class="keys">' + ''.join(f'<kbd data-k="{c.lower()}">{c}</kbd>' for c in "MOTIN") + '</div></div>',
 r'''.kb{display:grid;gap:28px;justify-items:center}
.out{display:flex;align-items:center;height:1.2em;font-size:clamp(28px,6vw,44px);font-weight:700;letter-spacing:.08em;color:#1d1d1f}.out i{width:3px;height:.9em;margin-left:4px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.keys{display:flex;gap:clamp(6px,1.6vw,10px)}
kbd{width:clamp(44px,10vw,62px);aspect-ratio:1;display:grid;place-items:center;border-radius:12px;font:600 18px -apple-system,system-ui,sans-serif;color:#1d1d1f;background:linear-gradient(#fff,#f2f2f5);box-shadow:inset 0 1px 0 1px #fff,0 4px 0 #c9c9cf,0 6px 12px #0000001f;cursor:pointer;user-select:none;-webkit-user-select:none;transition:transform .08s,box-shadow .08s}
kbd.dn{transform:translateY(3px);box-shadow:inset 0 1px 0 1px #fff,0 1px 0 #c9c9cf,0 2px 4px #0000001f}''',
 r'''const tx=document.querySelector('.tx'),K={};document.querySelectorAll('kbd').forEach(k=>{K[k.dataset.k]=k;k.addEventListener('pointerdown',()=>press(k.dataset.k))});let auto=true;
function press(c){const k=K[c];if(!k)return;k.classList.add('dn');setTimeout(()=>k.classList.remove('dn'),130);if(tx.textContent.length>11)tx.textContent='';tx.textContent+=c.toUpperCase()}
addEventListener('pointerdown',()=>auto=false,{once:true});addEventListener('keydown',e=>{const c=e.key.toLowerCase();if(K[c]){auto=false;press(c)}else if(e.key==='Backspace')tx.textContent=tx.textContent.slice(0,-1)});
const W='motion';let i=0;(function tick(){if(!auto)return;if(i<W.length){press(W[i++]);setTimeout(tick,i===W.length?1400:260)}else if(tx.textContent){tx.textContent=tx.textContent.slice(0,-1);setTimeout(tick,80)}else{i=0;setTimeout(tick,500)}})();''',
 "#f5f5f7", D, ["css","keyboard","press","ui"], [("keys","letters in the HTML (data-k)"),("box-shadow 0 4px 0","key depth"),("W","demo word to type")])

ticks = ''.join(f'<i style="transform:rotate({-135 + k*9}deg)"></i>' for k in range(31))
U("rotary-knob","Rotary Knob","A tactile dial with a ring of ticks that light up as you drag it, like a hardware volume knob.",
 '<div class="kn"><div class="ticks">' + ticks + '</div><div class="dial" role="slider" aria-label="Volume" aria-valuemin="0" aria-valuemax="100" tabindex="0"><i></i></div><div class="val"><b>0</b><small>Volume</small></div></div>',
 r'''.kn{position:relative;width:220px;height:220px;margin-bottom:40px;display:grid;place-items:center;touch-action:none;user-select:none;-webkit-user-select:none;transform:scale(var(--k,1))}
.ticks i{position:absolute;left:50%;top:50%;width:3px;height:12px;margin:-104px 0 0 -1.5px;border-radius:2px;background:#ffffff1f;transform-origin:50% 104px;transition:background .2s,box-shadow .2s}
.ticks i.on{background:#0a84ff;box-shadow:0 0 8px #0a84ff99}
.dial{position:relative;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 50% 30%,#3a3a3c,#1c1c1e 70%);box-shadow:0 14px 30px #000a,inset 0 1px 0 #ffffff26,inset 0 -2px 6px #0006;cursor:grab;outline:none}
.dial:focus-visible{box-shadow:0 14px 30px #000a,0 0 0 3px #0a84ff88}.dial:active{cursor:grabbing}
.dial i{position:absolute;left:50%;top:12px;width:4px;height:16px;margin-left:-2px;border-radius:2px;background:#f5f5f7}
.val{position:absolute;bottom:-44px;text-align:center}.val b{display:block;font-size:22px;font-variant-numeric:tabular-nums}.val small{color:#8e8e93;font-size:12px;letter-spacing:.06em;text-transform:uppercase}''',
 FIT(240, 300) + r'''
const dial=document.querySelector('.dial'),ts=[...document.querySelectorAll('.ticks i')],out=document.querySelector('.val b');let v=.5,auto=true,drag=null;
function set(x){v=Math.max(0,Math.min(1,x));dial.style.transform=`rotate(${-135+270*v}deg)`;const n=Math.round(v*30);ts.forEach((t,i)=>t.classList.toggle('on',i<=n&&v>0));out.textContent=Math.round(v*100);dial.setAttribute('aria-valuenow',Math.round(v*100))}
dial.addEventListener('pointerdown',e=>{auto=false;drag={y:e.clientY,v};dial.setPointerCapture(e.pointerId)});dial.addEventListener('pointermove',e=>{if(drag)set(drag.v+(drag.y-e.clientY)/200)});
dial.addEventListener('pointerup',()=>drag=null);dial.addEventListener('keydown',e=>{if(e.key==='ArrowUp'||e.key==='ArrowRight'){auto=false;set(v+.05)}if(e.key==='ArrowDown'||e.key==='ArrowLeft'){auto=false;set(v-.05)}});
(function l(t){if(auto){set(.5+Math.sin(t/1400)*.45);requestAnimationFrame(l)}})(0);''',
 tags=["css","knob","dial","slider"], params=[("31 ticks over 270deg","tick count and sweep"),("/200","drag sensitivity in pixels"),("#0a84ff","lit tick color")])

B("bookmark-fill","Bookmark Fill","A bookmark icon that fills from the top with a bounce and a small burst of sparks when saved.",
 r'''<button class="fx bm" aria-label="Save" aria-pressed="false"><svg viewBox="0 0 24 24"><defs><clipPath id="bmc"><path d="M6 3h12v18l-6-4.5L6 21z"/></clipPath></defs><g clip-path="url(#bmc)"><rect class="fl" x="0" y="0" width="24" height="24"/></g><path class="ol" d="M6 3h12v18l-6-4.5L6 21z"/></svg><i></i><i></i><i></i></button>''',
 r'''.bm{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14}
.bm svg{width:30px;height:30px;overflow:visible}.bm .ol{fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round;transition:stroke .3s}
.bm .fl{fill:#ff9f0a;transform-box:fill-box;transform:translateY(-100%);transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.bm:hover .fl,.bm.demo .fl,.bm.on .fl{transform:none}.bm:hover .ol,.bm.demo .ol,.bm.on .ol{stroke:#ff9f0a}
.bm:hover svg,.bm.demo svg,.bm.on svg{animation:bo .5s cubic-bezier(.2,1.6,.4,1)}@keyframes bo{40%{transform:scale(.85)}}
.bm i{position:absolute;left:50%;top:50%;width:2px;height:8px;margin:-4px -1px;border-radius:1px;background:#ff9f0a;opacity:0}
.bm i:nth-of-type(1){--r:-50deg}.bm i:nth-of-type(2){--r:0deg}.bm i:nth-of-type(3){--r:50deg}
.bm:hover i,.bm.demo i,.bm.on i{animation:sk .55s .15s ease-out}@keyframes sk{0%{opacity:1;transform:rotate(var(--r)) translateY(-18px) scaleY(.4)}100%{opacity:0;transform:rotate(var(--r)) translateY(-30px)}}''',
 JS(r'''const b=document.querySelector('.bm');b.addEventListener('click',()=>{b.classList.toggle('on');b.setAttribute('aria-pressed',b.classList.contains('on'))});'''),
 tags=["css","icon","save","hover"], params=[("#ff9f0a","fill and spark color"),("--r angles","spark directions"),(".on","the saved state toggled on click")])

U("side-drawer","Side Drawer","A navigation drawer that glides in from the left with its links cascading after it, dimming the app behind.",
 r'''<div class="app"><header><button class="hb" aria-label="Menu"><i></i><i></i><i></i></button><b></b></header><div class="ct"><i></i><i></i><i class="s"></i></div><div class="bd"></div><nav class="dr"><h5>Menu</h5><a href="#">Home</a><a href="#">Library</a><a href="#">Favorites</a><a href="#">Settings</a></nav></div>''',
 r'''.app{position:relative;width:min(92vw,520px);height:min(82vh,320px);border-radius:20px;background:#fff;overflow:hidden;box-shadow:0 20px 50px #0000001f}
header{display:flex;align-items:center;gap:14px;padding:14px 16px;border-bottom:1px solid #f0f0f2}
.hb{all:unset;cursor:pointer;display:grid;gap:4px;padding:8px;border-radius:8px;transition:background .2s}.hb:hover{background:#f2f2f7}.hb i{display:block;width:18px;height:2px;border-radius:1px;background:#1d1d1f}
header b{width:90px;height:10px;border-radius:5px;background:#e3e3e8}
.ct{display:grid;gap:10px;padding:18px 16px}.ct i{height:60px;border-radius:12px;background:#f2f2f7}.ct i.s{height:12px;width:50%}
.bd{position:absolute;inset:0;background:#0000;transition:background .4s;pointer-events:none}.open .bd{background:#0000002e;pointer-events:auto}
.dr{position:absolute;top:0;bottom:0;left:0;width:min(62%,240px);padding:20px 12px;box-sizing:border-box;background:#fff;box-shadow:10px 0 40px #00000026;transform:translateX(-105%);transition:transform .5s cubic-bezier(.32,.72,0,1)}
.open .dr{transform:none}.dr h5{margin:0 10px 10px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#86868b}
.dr a{display:block;padding:10px;border-radius:10px;color:#1d1d1f;text-decoration:none;font-size:16px;font-weight:500;opacity:0;transform:translateX(-14px);transition:opacity .3s,transform .45s cubic-bezier(.2,.8,.2,1),background .2s}
.open .dr a{opacity:1;transform:none}.open .dr a:nth-of-type(2){transition-delay:.05s,.05s,0s}.open .dr a:nth-of-type(3){transition-delay:.1s,.1s,0s}.open .dr a:nth-of-type(4){transition-delay:.15s,.15s,0s}
.dr a:hover{background:#f2f2f7}''',
 r'''const app=document.querySelector('.app'),set=v=>app.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},1800);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
document.querySelector('.hb').addEventListener('click',()=>set(true));document.querySelector('.bd').addEventListener('click',()=>set(false));document.querySelectorAll('.dr a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();set(false)}));''',
 "#e8e8ed", D, ["css","drawer","navigation","menu"], [("width:min(62%,240px)","drawer width"),("transition-delay per link","cascade timing"),("cubic-bezier(.32,.72,0,1)","slide curve")])

SW = ["#0a84ff","#5e5ce6","#bf5af2","#ff375f","#ff9f0a","#30d158"]
U("swatch-picker","Swatch Picker","Color swatches that spring up with an offset ring when chosen while a preview card melts into the new color.",
 '<div class="sp"><div class="pv"><b>Accent</b><span>#0A84FF</span></div><div class="sw">' + ''.join(f'<button style="--c:{c}" aria-label="Color {c}"></button>' for c in SW) + '</div></div>',
 r'''.sp{display:grid;gap:22px;justify-items:center}
.pv{width:min(80vw,300px);height:min(150px,40vh);box-sizing:border-box;padding:18px;border-radius:22px;display:flex;flex-direction:column;justify-content:flex-end;color:#fff;background:var(--c,#0a84ff);box-shadow:0 20px 50px color-mix(in srgb,var(--c,#0a84ff) 40%,transparent);transition:background .6s cubic-bezier(.2,.8,.2,1),box-shadow .6s}
.pv b{font-size:20px}.pv span{font-size:13px;opacity:.85;letter-spacing:.04em;font-variant-numeric:tabular-nums}
.sw{display:flex;gap:12px}.sw button{all:unset;cursor:pointer;width:30px;height:30px;border-radius:50%;background:var(--c);box-shadow:0 0 0 0 #0b0b0d,0 0 0 0 var(--c);transition:transform .4s cubic-bezier(.2,1.6,.4,1),box-shadow .3s}
.sw button:hover{transform:scale(1.12)}.sw button.on{transform:scale(1.08);box-shadow:0 0 0 3px #0b0b0d,0 0 0 5px var(--c)}.sw button:focus-visible{outline:2px solid #fff;outline-offset:6px}''',
 r'''const bs=[...document.querySelectorAll('.sw button')],pv=document.querySelector('.pv'),hx=pv.querySelector('span');let k=0;
function sel(i){k=i;const c=bs[i].style.getPropertyValue('--c');bs.forEach((b,j)=>b.classList.toggle('on',j===i));pv.style.setProperty('--c',c);hx.textContent=c.toUpperCase()}
bs.forEach((b,i)=>b.addEventListener('click',()=>sel(i)));sel(0);const it=setInterval(()=>sel((k+1)%bs.length),1300);addEventListener('pointerdown',()=>clearInterval(it),{once:true});''',
 tags=["css","color","picker","ui"], params=[("swatch list","--c on each button"),("0 0 0 3px / 5px","ring gap and ring width"),("transition .6s","how fast the preview changes")])

B("paper-plane-send","Paper Plane Send","The plane icon takes off and loops back in from the left while the label rolls from Send to Sent.",
 r'''<button class="fx pp"><span class="ic"><svg viewBox="0 0 24 24"><path d="M21 3L3 10.5l7 2.5 2.5 7z"/><path d="M21 3L10 13"/></svg></span><span class="lb"><b>Send</b><b>Sent</b></span></button>''',
 r'''.pp{color:#fff;background:#0a84ff;display:inline-flex;align-items:center;gap:10px;padding:14px 26px 14px 20px;overflow:hidden}
.pp .ic{display:block;width:20px;height:20px}.pp svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.pp .lb{display:grid;height:20px;overflow:hidden}.pp .lb b{grid-area:1/1;line-height:20px;transition:transform .45s cubic-bezier(.7,0,.2,1)}.pp .lb b+b{transform:translateY(100%)}
.pp:hover .lb b,.pp.demo .lb b{transform:translateY(-100%)}.pp:hover .lb b+b,.pp.demo .lb b+b{transform:none}
.pp:hover .ic,.pp.demo .ic{animation:fly 1.3s cubic-bezier(.5,0,.3,1) forwards}
@keyframes fly{0%{transform:none}15%{transform:translate(-3px,3px) rotate(-8deg)}50%{transform:translate(60px,-40px) rotate(-12deg) scale(.6);opacity:0}51%{transform:translate(-40px,30px) scale(.6);opacity:0}100%{transform:none;opacity:1}}''',
 tags=["css","icon","send","hover"], params=[("@keyframes fly","the flight path"),("label words","the two <b> elements"),("#0a84ff","button color")])

B("download-drop","Download Drop","The arrow dips and drops into the tray, the tray bounces, and a green checkmark draws itself in.",
 r'''<button class="fx dl"><svg viewBox="0 0 24 24"><g class="ar"><path d="M12 4v11"/><path d="M7 10.5l5 5 5-5"/></g><path class="tr" d="M4 15v3.5A1.5 1.5 0 0 0 5.5 20h13a1.5 1.5 0 0 0 1.5-1.5V15"/><path class="ok" d="M7.5 11.5l3 3 6-6"/></svg><span>Download</span></button>''',
 r'''.dl{color:#1d1d1f;background:#f5f5f7;display:inline-flex;align-items:center;gap:10px;padding:14px 24px 14px 18px}
.dl svg{width:22px;height:22px;fill:none;stroke:#1d1d1f;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;overflow:visible}.dl .ok{stroke:#30d158;stroke-dasharray:14;stroke-dashoffset:14}
.dl:hover .ar,.dl.demo .ar{animation:dr 1.3s cubic-bezier(.5,0,.2,1) forwards}.dl:hover .tr,.dl.demo .tr{animation:tb 1.3s forwards}.dl:hover .ok,.dl.demo .ok{animation:ck 1.3s forwards}
@keyframes dr{0%{transform:none}30%{transform:translateY(-3px)}55%,100%{transform:translateY(9px);opacity:0}}
@keyframes tb{0%,50%{transform:none}62%{transform:translateY(1.5px)}75%,100%{transform:none}}@keyframes ck{0%,60%{stroke-dashoffset:14}100%{stroke-dashoffset:0}}''',
 tags=["css","icon","download","hover"], params=[("@keyframes dr","arrow drop timing"),("#30d158","checkmark color"),("1.3s","whole sequence length")])

B("trash-lid","Trash Lid","The bin's lid tips open, a sheet drops inside, and the lid settles shut again.",
 r'''<button class="fx tsh" aria-label="Delete"><svg viewBox="0 0 24 24"><rect class="pp" x="9.5" y="-6" width="5" height="6" rx="1"/><g class="lid"><path d="M4 7h16"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/></g><path d="M6 7l1 13a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1l1-13"/><path d="M10 11v6M14 11v6"/></svg></button>''',
 r'''.tsh{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14;transition:background .3s}.tsh:hover,.tsh.demo{background:#ff453a1f}
.tsh svg{width:30px;height:30px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.tsh .lid{transform-origin:20px 7px}.tsh .pp{fill:#ff453a;stroke:none;opacity:0}
.tsh:hover .lid,.tsh.demo .lid{animation:ld 1.3s cubic-bezier(.4,0,.2,1)}.tsh:hover .pp,.tsh.demo .pp{animation:fa 1.3s cubic-bezier(.5,0,.6,1)}
@keyframes ld{0%{transform:none}25%,60%{transform:translateY(-2px) rotate(28deg)}75%{transform:rotate(-4deg)}85%,100%{transform:none}}
@keyframes fa{0%,15%{transform:none;opacity:0}25%{opacity:1}60%{transform:translateY(16px);opacity:1}70%,100%{transform:translateY(18px);opacity:0}}''',
 tags=["css","icon","delete","hover"], params=[("rotate(28deg)","how far the lid opens"),("transform-origin 20px 7px","lid hinge"),("#ff453a","sheet and hover tint")])

# ================================================================ Cursor & Trails
CV_HEAD = r'''const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
'''
CV_TAIL = "\naddEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);"

def cv(js, bg=BK, html="", style=""):
    return ('<canvas id="c"></canvas>' + html + '\n<style>html,body{margin:0;height:100%;overflow:hidden;background:' + bg +
            '}canvas{display:block;width:100vw;height:100vh;touch-action:none}' + style + '</style>\n<script>\n' + CV_HEAD + js.strip() + CV_TAIL + '\n</script>\n')

def K(slug, name, summary, js, params, bg=BK, tags=None, cat="Cursor & Trails", html="", style=""):
    fx(slug, name, cat, summary, tags or ["canvas","cursor","interactive"], params, cv(js, bg, html, style))

PTR = r'''const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
'''

K("elastic-cursor","Elastic Cursor","A ring cursor that springs after the pointer and stretches along its direction of travel, squashing back round when it stops.",
 r'''let px=W/2,py=H/2,vx=0,vy=0;
function frame(){x.clearRect(0,0,W,H);x.fillStyle='#ffffff14';for(let gx=14;gx<W;gx+=28)for(let gy=14;gy<H;gy+=28)x.fillRect(gx,gy,1.5,1.5);
 vx=(vx+(mx-px)*.16)*.7;vy=(vy+(my-py)*.16)*.7;px+=vx;py+=vy;const sp=Math.min(Math.hypot(vx,vy),40),s=1+sp/32;
 x.save();x.translate(px,py);x.rotate(Math.atan2(vy,vx));x.scale(s,1/Math.sqrt(s));x.beginPath();x.arc(0,0,20,0,7);x.fillStyle='#ffffff10';x.fill();x.lineWidth=1.5/Math.sqrt(s);x.strokeStyle='#f5f5f7';x.stroke();x.restore();
 x.fillStyle='#0a84ff';x.beginPath();x.arc(mx,my,4,0,7);x.fill()}''',
 [(".16 / .7","spring stiffness and damping"),("/32","how much speed stretches the ring"),("20","ring radius")])

K("rope-trail","Rope Trail","A soft rope hangs from the pointer and swings with real verlet physics, trailing a small weight on its end.",
 r'''const N=34,SEG=9;let P=[];
function onSize(){if(!P.length)for(let i=0;i<N;i++)P.push({x:mx,y:my+i*SEG,ox:mx,oy:my+i*SEG})}
function frame(){x.clearRect(0,0,W,H);P[0].x=mx;P[0].y=my;
 for(let i=1;i<N;i++){const p=P[i],vx=(p.x-p.ox)*.985,vy=(p.y-p.oy)*.985;p.ox=p.x;p.oy=p.y;p.x+=vx;p.y+=vy+.45}
 for(let k=0;k<8;k++)for(let i=1;i<N;i++){const a=P[i-1],b=P[i],dx=b.x-a.x,dy=b.y-a.y,dd=Math.hypot(dx,dy)||1,df=(dd-SEG)/dd;if(i===1){b.x-=dx*df;b.y-=dy*df}else{a.x+=dx*df*.5;a.y+=dy*df*.5;b.x-=dx*df*.5;b.y-=dy*df*.5}}
 x.lineCap='round';for(let i=1;i<N;i++){const a=P[i-1],b=P[i];x.strokeStyle=`hsl(${205+i*2.5},90%,${72-i*.7}%)`;x.lineWidth=6-i*.12;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke()}
 const e=P[N-1];x.fillStyle='#f5f5f7';x.beginPath();x.arc(e.x,e.y,7,0,7);x.fill();x.fillStyle='#0a84ff';x.beginPath();x.arc(mx,my,5,0,7);x.fill()}''',
 [("N / SEG","number of links and link length"),(".45","gravity"),(".985","air damping")])

K("grid-warp","Grid Warp","A fine grid that bulges outward around the pointer like a lens pressed into fabric.",
 r'''const G=34,R=120;
function disp(px,py){const dx=px-mx,dy=py-my,k=Math.exp(-(dx*dx+dy*dy)/(2*R*R))*.55;return [px+dx*k,py+dy*k]}
function frame(){x.clearRect(0,0,W,H);const g=x.createRadialGradient(mx,my,0,mx,my,R*2);g.addColorStop(0,'#0a84ff22');g.addColorStop(1,'#0a84ff00');x.fillStyle=g;x.fillRect(0,0,W,H);
 const ox=(W%G)/2,oy=(H%G)/2;x.lineWidth=1;x.strokeStyle='#ffffff2e';
 for(let gy=oy;gy<=H;gy+=G){x.beginPath();for(let gx=0;gx<=W+8;gx+=8){const [a,b]=disp(gx,gy);gx?x.lineTo(a,b):x.moveTo(a,b)}x.stroke()}
 for(let gx=ox;gx<=W;gx+=G){x.beginPath();for(let gy=0;gy<=H+8;gy+=8){const [a,b]=disp(gx,gy);gy?x.lineTo(a,b):x.moveTo(a,b)}x.stroke()}}''',
 [("G","grid spacing"),("R","lens radius"),(".55","bulge strength (negative pinches inward)")], tags=["canvas","cursor","grid","distortion"])

K("pixel-trail","Pixel Trail","Grid cells light up in cool blues wherever the pointer passes, then fade away like a slow afterimage.",
 r'''const S=26;let cols,rows,Lf,lx=null,ly=null;
function onSize(){cols=Math.ceil(W/S);rows=Math.ceil(H/S);Lf=new Float32Array(cols*rows)}
function hit(px,py){const i=Math.floor(px/S),j=Math.floor(py/S);if(i>=0&&j>=0&&i<cols&&j<rows)Lf[j*cols+i]=1}
function frame(){if(lx===null){lx=mx;ly=my}const n=Math.ceil(Math.hypot(mx-lx,my-ly)/(S/3))+1;for(let k=0;k<=n;k++)hit(lx+(mx-lx)*k/n,ly+(my-ly)*k/n);lx=mx;ly=my;
 x.clearRect(0,0,W,H);for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const k=j*cols+i,v=Lf[k];if(v<.01)continue;Lf[k]=v*.955;
  x.fillStyle=`hsla(${200+v*50},90%,${52+v*20}%,${v})`;x.beginPath();x.roundRect?x.roundRect(i*S+2,j*S+2,S-4,S-4,5):x.rect(i*S+2,j*S+2,S-4,S-4);x.fill()}}''',
 [("S","cell size"),(".955","fade speed per frame"),("hsla hue range","200 to 250, cool blues")], tags=["canvas","cursor","grid","trail"])

K("compass-field","Compass Field","A field of short needles that all turn to point at the pointer, growing brighter and longer as it nears.",
 r'''const G=30;let A=null;function onSize(){A=null}
function frame(){x.clearRect(0,0,W,H);x.lineCap='round';const cols=Math.ceil(W/G),rows=Math.ceil(H/G);if(!A||A.length!==cols*rows)A=new Float32Array(cols*rows);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const gx=i*G+G/2,gy=j*G+G/2,dx=mx-gx,dy=my-gy,dd=Math.hypot(dx,dy),k=Math.max(0,1-dd/420),idx=j*cols+i;
  let a=Math.atan2(dy,dx),cur=A[idx],df=Math.atan2(Math.sin(a-cur),Math.cos(a-cur));cur+=df*.18;A[idx]=cur;const l=5+k*8,ca=Math.cos(cur)*l,sa=Math.sin(cur)*l;
  x.strokeStyle=`rgba(${Math.round(245-k*120)},${Math.round(245-k*60)},255,${.16+k*.75})`;x.lineWidth=1.4+k*1.2;x.beginPath();x.moveTo(gx-ca,gy-sa);x.lineTo(gx+ca,gy+sa);x.stroke()}}''',
 [("G","needle spacing"),("420","reach of the pointer's influence in px"),(".18","how quickly needles turn")], tags=["canvas","cursor","field","interactive"])

K("smoke-trail","Smoke Trail","Soft wisps of smoke curl up from the pointer, drifting, widening and fading as they rise.",
 r'''const S=document.createElement('canvas');S.width=S.height=128;{const g=S.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(205,215,235,.55)');r.addColorStop(1,'rgba(205,215,235,0)');g.fillStyle=r;g.fillRect(0,0,128,128)}
let P=[],lx=null,ly=null;
function frame(t){if(lx===null){lx=mx;ly=my}const sp=Math.hypot(mx-lx,my-ly),n=Math.min(6,1+sp/6);
 for(let i=0;i<n;i++){const k=i/n;P.push({x:lx+(mx-lx)*k,y:ly+(my-ly)*k,vx:(Math.random()-.5)*.6+(mx-lx)*.03,vy:-.4-Math.random()*.6,r:8+Math.random()*10,a:1,s:Math.random()*6})}lx=mx;ly=my;
 x.clearRect(0,0,W,H);for(let i=P.length-1;i>=0;i--){const p=P[i];p.x+=p.vx+Math.sin(t*.002+p.s)*.3;p.y+=p.vy;p.r+=.55;p.a-=.012;if(p.a<=0){P.splice(i,1);continue}
  x.globalAlpha=p.a*.5;x.drawImage(S,p.x-p.r,p.y-p.r,p.r*2,p.r*2)}x.globalAlpha=1;if(P.length>700)P.splice(0,P.length-700)}''',
 [("rgba(205,215,235)","smoke tint in the sprite"),(".012","fade rate (lower = longer wisps)"),(".55","how fast puffs widen")], tags=["canvas","cursor","smoke","trail"])

K("string-art","String Art","Fine threads stretch from the top and bottom edges to the pointer, weaving a shifting string-art fan.",
 r'''const GAP=18;
function frame(){x.clearRect(0,0,W,H);x.lineWidth=1;x.globalCompositeOperation='lighter';
 for(let px=0;px<=W;px+=GAP){const u=px/W;x.strokeStyle=`hsla(${200+u*80},85%,62%,.16)`;x.beginPath();x.moveTo(px,0);x.quadraticCurveTo((px+mx)/2,my*.35,mx,my);x.stroke();
  x.strokeStyle=`hsla(${280-u*80},85%,62%,.16)`;x.beginPath();x.moveTo(px,H);x.quadraticCurveTo((px+mx)/2,my+(H-my)*.65,mx,my);x.stroke()}
 x.globalCompositeOperation='source-over';x.fillStyle='#fff';x.beginPath();x.arc(mx,my,3,0,7);x.fill()}''',
 [("GAP","thread spacing along the edges"),(".16","thread opacity"),("hue ranges","200 to 280 blue to violet")], tags=["canvas","cursor","lines","generative"])

K("water-trail","Water Trail","The pointer drags through a dark pool, leaving rippling wakes from a real wave simulation, with occasional drops.",
 r'''const R=4;let cw,ch,A,Bf,img,oc,og,lx=-1,ly=-1,last=0;
function onSize(){cw=Math.ceil(W/R);ch=Math.ceil(H/R);A=new Float32Array(cw*ch);Bf=new Float32Array(cw*ch);oc=document.createElement('canvas');oc.width=cw;oc.height=ch;og=oc.getContext('2d');img=og.createImageData(cw,ch)}
function drop(px,py,s){const i=Math.floor(px/R),j=Math.floor(py/R);for(let v=-2;v<=2;v++)for(let u=-2;u<=2;u++){const a=i+u,b=j+v;if(a>0&&b>0&&a<cw-1&&b<ch-1)A[b*cw+a]+=s*(1-(u*u+v*v)/9)}}
function frame(t){if(lx<0){lx=mx;ly=my}const n=Math.ceil(Math.hypot(mx-lx,my-ly)/6);for(let k=1;k<=n;k++)drop(lx+(mx-lx)*k/n,ly+(my-ly)*k/n,26);lx=mx;ly=my;
 if(t-last>700){last=t;drop(Math.random()*W,Math.random()*H,90)}
 for(let j=1;j<ch-1;j++)for(let i=1;i<cw-1;i++){const k=j*cw+i;Bf[k]=((A[k-1]+A[k+1]+A[k-cw]+A[k+cw])/2-Bf[k])*.975}const T=A;A=Bf;Bf=T;
 const D=img.data;for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const k=j*cw+i,sx=(i>0&&i<cw-1)?A[k-1]-A[k+1]:0,sy=(j>0&&j<ch-1)?A[k-cw]-A[k+cw]:0,l=Math.max(-60,Math.min(90,(sx+sy)*1.1)),p=k*4,g=j/ch;
  D[p]=8+l*.55+g*6;D[p+1]=22+l*.8+g*18;D[p+2]=44+l+g*36;D[p+3]=255}
 og.putImageData(img,0,0);x.imageSmoothingEnabled=true;x.drawImage(oc,0,0,W,H)}''',
 [("R","simulation cell size in px (smaller = sharper, slower)"),(".975","wave damping"),("drop strength 26 / 90","trail and raindrop size")], bg="#081626", tags=["canvas","cursor","water","simulation"])

K("orbit-swarm","Orbit Swarm","A swarm of glowing motes circles the pointer at different radii and lags behind it as it moves; press to pull them in.",
 r'''const N=200;let P=[];
function onSize(){if(!P.length)for(let i=0;i<N;i++)P.push({a:Math.random()*7,r:20+Math.random()**1.5*130,s:(.006+Math.random()*.02)*(Math.random()<.5?-1:1),x:mx,y:my,k:.03+Math.random()*.08,z:Math.random()})}
function frame(){x.fillStyle='rgba(11,11,13,.24)';x.fillRect(0,0,W,H);x.globalCompositeOperation='lighter';const f=down?.35:1;
 for(const p of P){p.a+=p.s*(RM?.4:1);const tx=mx+Math.cos(p.a)*p.r*f,ty=my+Math.sin(p.a)*p.r*f*.9;p.x+=(tx-p.x)*p.k;p.y+=(ty-p.y)*p.k;
  x.fillStyle=`hsla(${200+p.z*70},90%,${58+p.z*22}%,.9)`;x.beginPath();x.arc(p.x,p.y,.8+p.z*1.7,0,7);x.fill()}x.globalCompositeOperation='source-over'}''',
 [("N","number of motes"),("k range","how tightly each mote follows"),("down ? .35","how far a press pulls them in")], tags=["canvas","cursor","particles","swarm"])

K("letter-trail","Letter Trail","The pointer spells a word as it moves, laying letters along its path that tilt with the direction and drift away.",
 r'''const WORD='MOTION · ',GAP=30;let Ls=[],lx=null,ly=null,acc=0,n=0;
function frame(){if(lx===null){lx=mx;ly=my}const dx=mx-lx,dy=my-ly,dd=Math.hypot(dx,dy);acc+=dd;
 if(acc>GAP){acc=0;const ch=WORD[n++%WORD.length];if(ch!==' ')Ls.push({ch,x:mx,y:my,a:Math.atan2(dy,dx),l:1,h:(n*14)%360})}lx=mx;ly=my;
 x.clearRect(0,0,W,H);x.textAlign='center';x.textBaseline='middle';x.font='700 30px -apple-system,BlinkMacSystemFont,system-ui,sans-serif';
 for(let i=Ls.length-1;i>=0;i--){const p=Ls[i];p.l-=.012;p.y+=.25;if(p.l<=0){Ls.splice(i,1);continue}const e=1-(1-p.l)**3;
  x.save();x.translate(p.x,p.y);x.rotate(p.a);x.scale(.6+e*.4,.6+e*.4);x.globalAlpha=p.l;x.fillStyle=`hsl(${210+(p.h%60)},85%,72%)`;x.fillText(p.ch,0,0);x.restore()}x.globalAlpha=1}''',
 [("WORD","the text laid along the path"),("GAP","distance between letters in px"),(".012","fade speed")], tags=["canvas","cursor","text","trail"])

K("marching-trail","Marching Dots Trail","The pointer's recent path stays behind as a line of dots marching toward it and fading at the tail.",
 r'''const MAX=160,SP=12;let P=[];
function frame(t){const l=P[P.length-1];if(!l||Math.hypot(mx-l.x,my-l.y)>2)P.push({x:mx,y:my});if(P.length>MAX)P.shift();
 x.clearRect(0,0,W,H);let tot=0;for(let i=P.length-1;i>0;i--)tot+=Math.hypot(P[i].x-P[i-1].x,P[i].y-P[i-1].y);
 let off=(t*.04)%SP,dist=0,next=off;for(let i=P.length-1;i>0;i--){const a=P[i],b=P[i-1],seg=Math.hypot(a.x-b.x,a.y-b.y);
  while(next<=dist+seg){const k=(next-dist)/(seg||1),px=a.x+(b.x-a.x)*k,py=a.y+(b.y-a.y)*k,f=1-next/(tot||1);x.fillStyle=`rgba(100,210,255,${f})`;x.beginPath();x.arc(px,py,1+f*2,0,7);x.fill();next+=SP}dist+=seg}
 x.strokeStyle='#64d2ff';x.lineWidth=1.5;x.beginPath();x.arc(mx,my,8,0,7);x.stroke()}''',
 [("MAX","path history length (points)"),("SP","dot spacing in px"),(".04","marching speed")], tags=["canvas","cursor","trail","path"])

C("orbiting-label","Orbiting Label","Cursor & Trails","A circular text badge orbits around a dot that follows the pointer, spinning faster while pressed.",
 r'''<div class="cr" aria-hidden="true"><svg viewBox="0 0 100 100"><defs><path id="op" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs><text><textPath href="#op" textLength="238" lengthAdjust="spacing">EXPLORE &#183; EXPLORE &#183; EXPLORE &#183; </textPath></text></svg><i></i></div><p class="hint">Move around</p>''',
 r'''html,body{cursor:none}.hint{margin:0;color:#ffffff40;font-size:clamp(28px,6vw,64px);font-weight:700;letter-spacing:-.03em}
.cr{position:fixed;left:0;top:0;width:120px;height:120px;margin:-60px 0 0 -60px;pointer-events:none}
.cr svg{width:100%;height:100%;fill:#f5f5f7;font:600 9.5px -apple-system,BlinkMacSystemFont,system-ui,sans-serif;animation:r 9s linear infinite}
body.dn .cr svg{animation-duration:2.5s}
.cr i{position:absolute;left:50%;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;background:#0a84ff;transition:transform .3s cubic-bezier(.2,1.6,.4,1)}body.dn .cr i{transform:scale(2)}
@keyframes r{to{transform:rotate(1turn)}}''',
 PTR + r'''const cr=document.querySelector('.cr');let cx=mx,cy=my;addEventListener('pointerdown',()=>document.body.classList.add('dn'));addEventListener('pointerup',()=>document.body.classList.remove('dn'));
(function l(t){pt(t);cx+=(mx-cx)*.14;cy+=(my-cy)*.14;cr.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(l)})(0);''',
 tags=["css","cursor","text","svg"], params=[("textPath text","the repeated label"),("9s","spin period"),(".14","follow smoothing")])

C("label-cursor","Label Cursor","Cursor & Trails","A small dot cursor that swells into a labeled disc reading View whenever it passes over a card.",
 r'''<div class="g"><a class="cd" href="#" style="--a:#5e5ce6;--b:#0a84ff"></a><a class="cd" href="#" style="--a:#ff375f;--b:#ff9f0a"></a><a class="cd" href="#" style="--a:#30d158;--b:#64d2ff"></a><a class="cd" href="#" style="--a:#bf5af2;--b:#ff375f"></a></div><div class="cur" aria-hidden="true"><span>View</span></div>''',
 r'''html,body{cursor:none}.g{display:grid;grid-template-columns:repeat(2,min(38vw,200px,30vh));gap:14px}
.cd{display:block;aspect-ratio:4/3;border-radius:18px;background:linear-gradient(135deg,var(--a),var(--b));cursor:none;transition:transform .5s cubic-bezier(.2,.8,.2,1)}.cd.hot{transform:scale(.97)}
.cur{position:fixed;left:0;top:0;z-index:9;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:#f5f5f7;display:grid;place-items:center;pointer-events:none;transition:width .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1),margin .45s cubic-bezier(.2,.8,.2,1)}
.cur span{font-size:13px;font-weight:600;color:#1d1d1f;opacity:0;transform:scale(.5);transition:opacity .3s,transform .45s cubic-bezier(.2,.8,.2,1)}
.cur.big{width:84px;height:84px;margin:-42px 0 0 -42px}.cur.big span{opacity:1;transform:none}''',
 PTR + r'''const cur=document.querySelector('.cur'),cds=[...document.querySelectorAll('.cd')];let cx=mx,cy=my;cds.forEach(a=>a.addEventListener('click',e=>e.preventDefault()));
(function l(t){pt(t);cx+=(mx-cx)*.22;cy+=(my-cy)*.22;cur.style.transform=`translate(${cx}px,${cy}px)`;const el=document.elementFromPoint(mx,my),hot=el&&el.closest('.cd');
 cur.classList.toggle('big',!!hot);cds.forEach(c=>c.classList.toggle('hot',c===hot));requestAnimationFrame(l)})(0);''',
 tags=["css","cursor","hover","cards"], params=[(".cd selector","which elements trigger the label"),("84px","expanded disc size"),("View","label text")])

C("watching-eyes","Watching Eyes","Cursor & Trails","A pair of soft eyes whose pupils follow the pointer around the screen and blink every few seconds.",
 r'''<div class="eyes" aria-hidden="true"><div class="eye"><i></i></div><div class="eye"><i></i></div></div>''',
 r'''.eyes{display:flex;gap:clamp(16px,4vw,40px)}
.eye{position:relative;width:clamp(90px,18vw,150px);aspect-ratio:1;border-radius:50%;background:#fff;box-shadow:inset 0 -6px 16px #0000001a,0 18px 40px #0000001f;overflow:hidden;animation:bk 5s infinite}
.eye+.eye{animation-delay:.04s}@keyframes bk{0%,92%,100%{transform:none}95%{transform:scaleY(.08)}}
.eye i{position:absolute;left:50%;top:50%;width:42%;height:42%;margin:-21%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff 0 9%,transparent 10%),radial-gradient(circle,#1d1d1f 0 55%,#3a3a5c 56% 100%)}''',
 PTR + r'''const eyes=[...document.querySelectorAll('.eye')],S=eyes.map(()=>({x:0,y:0}));
(function l(t){pt(t);eyes.forEach((e,i)=>{const r=e.getBoundingClientRect(),dx=mx-(r.left+r.width/2),dy=my-(r.top+r.height/2),dd=Math.hypot(dx,dy)||1,m=Math.min(dd*.12,r.width*.27),s=S[i];
 s.x+=(dx/dd*m-s.x)*.2;s.y+=(dy/dd*m-s.y)*.2;e.firstChild.style.transform=`translate(${s.x}px,${s.y}px)`});requestAnimationFrame(l)})(0);''',
 "#f5f5f7", D, ["css","cursor","playful","follow"], [(".27","how far pupils travel inside the eye"),("5s","blink interval"),(".2","pupil smoothing")])

C("focus-lens","Focus Lens","Cursor & Trails","A paragraph rests out of focus while a soft circular lens around the pointer brings the words into crisp view.",
 r'''<div class="tx b" aria-hidden="true">Good interfaces get out of the way. They keep attention on what matters, reveal detail only when it helps, and stay quiet the rest of the time.</div><div class="tx s">Good interfaces get out of the way. They keep attention on what matters, reveal detail only when it helps, and stay quiet the rest of the time.</div><i class="ring" aria-hidden="true"></i>''',
 r'''.tx{position:fixed;inset:0;display:grid;place-items:center;padding:6vw 8vw;box-sizing:border-box;font-size:clamp(20px,3.8vw,42px);font-weight:600;line-height:1.3;letter-spacing:-.02em;text-align:center}
.b{filter:blur(5px);opacity:.35}.s{-webkit-mask:radial-gradient(circle 130px at var(--x,50%) var(--y,50%),#000 55%,transparent 100%);mask:radial-gradient(circle 130px at var(--x,50%) var(--y,50%),#000 55%,transparent 100%)}
.ring{position:fixed;left:0;top:0;width:260px;height:260px;margin:-130px;border-radius:50%;box-shadow:inset 0 0 0 1px #ffffff1f,0 0 60px #0a84ff14;pointer-events:none}''',
 PTR + r'''const s=document.querySelector('.s'),ring=document.querySelector('.ring');let cx=mx,cy=my;
(function l(t){pt(t);cx+=(mx-cx)*.14;cy+=(my-cy)*.14;s.style.setProperty('--x',cx+'px');s.style.setProperty('--y',cy+'px');ring.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(l)})(0);''',
 tags=["css","cursor","blur","text"], params=[("130px","lens radius (also the ring size)"),("blur(5px)","how out of focus the rest is"),(".14","lens smoothing")])

# ================================================================ 3D (CSS)
D3P = [("perspective","depth of the 3D view"),("animation duration","speed of the motion"),("colors","edit the hex values in the CSS")]
def T(slug, name, summary, html, style, js="", bg=BK, fg=L, params=None, tags=None):
    C(slug, name, "3D", summary, html, style, js, bg, fg, tags or ["css","3d","animation"], params or D3P)

T("text-prism","Text Prism","A word inside a headline sits on a three-sided prism that tumbles to show the next word, pausing on each face.",
 r'''<h1>Ideas that <span class="pr"><span class="rt"><b>move</b><b>scale</b><b>last</b></span></span></h1>''',
 r'''h1{margin:0;padding:0 5vw;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:.28em;font-size:clamp(30px,7vw,72px);font-weight:700;letter-spacing:-.035em}
.pr{display:inline-block;width:3.1em;height:1.2em;perspective:9em}
.rt{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;animation:sp 7.5s cubic-bezier(.7,0,.2,1) infinite}
.rt b{position:absolute;inset:0;display:grid;place-items:center;border-radius:.16em;background:linear-gradient(#1f1f25,#131317);box-shadow:inset 0 0 0 1px #ffffff14;backface-visibility:hidden}
.rt b:nth-child(1){color:#64d2ff;transform:rotateX(0deg) translateZ(.3464em)}.rt b:nth-child(2){color:#ff9f0a;transform:rotateX(-120deg) translateZ(.3464em)}.rt b:nth-child(3){color:#30d158;transform:rotateX(-240deg) translateZ(.3464em)}
@keyframes sp{0%,26%{transform:translateZ(-.3464em) rotateX(0)}33%,59%{transform:translateZ(-.3464em) rotateX(120deg)}66%,92%{transform:translateZ(-.3464em) rotateX(240deg)}100%{transform:translateZ(-.3464em) rotateX(360deg)}}''',
 params=[(".3464em","prism depth: face height / (2 x tan 60deg)"),("words","the three <b> faces"),("7.5s","full cycle; each face holds about a quarter")], tags=["css","3d","text","rotator"])

T("paper-fold","Paper Fold","An invitation card folds its top half down over the bottom in 3D, with soft shading as the paper bends, then opens again.",
 r'''<div class="sc"><div class="card"><div class="bot"><p>See you there</p><small>Saturday, seven o'clock</small></div><div class="top"><div class="f"><h3>You're invited</h3></div><div class="bk"></div></div></div></div>''',
 r'''.sc{perspective:1100px}.card{position:relative;width:min(70vw,280px,48vh);aspect-ratio:4/5;transform:rotateX(16deg);transform-style:preserve-3d}
.bot,.top{position:absolute;left:0;right:0;height:50%}
.bot{bottom:0;display:grid;place-content:center;text-align:center;border-radius:0 0 14px 14px;background:#fff;box-shadow:0 30px 50px #0000002a}.bot p{margin:0;font-size:18px;font-weight:600}.bot small{color:#86868b;font-size:13px}
.bot::after{content:'';position:absolute;inset:0;border-radius:inherit;background:#0000;animation:bs 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes bs{0%,15%,95%,100%{background:#0000}40%,70%{background:#0000001a}}
.top{top:0;transform-origin:bottom;transform-style:preserve-3d;animation:fold 5s cubic-bezier(.65,0,.35,1) infinite}
.f,.bk{position:absolute;inset:0;backface-visibility:hidden}
.f{display:grid;place-items:center;border-radius:14px 14px 0 0;background:linear-gradient(#fff,#f6f6f8)}.f h3{margin:0;font-size:22px;letter-spacing:-.02em}
.f::after{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(#0000,#00000033);opacity:0;animation:sh 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes sh{0%,15%,95%,100%{opacity:0}32%{opacity:1}45%{opacity:0}}
.bk{transform:rotateX(180deg);border-radius:0 0 14px 14px;background:radial-gradient(#d9d9e3 1px,transparent 1.5px) 0 0/12px 12px,linear-gradient(#ececf1,#f8f8fa)}
@keyframes fold{0%,15%{transform:rotateX(0)}45%,65%{transform:rotateX(-178deg)}95%,100%{transform:rotateX(0)}}''',
 bg="#efe9e1", fg=D, tags=["css","3d","fold","card"], params=[("rotateX(-178deg)","how far it folds"),("5s","full fold cycle"),("shade keyframes","darkening while the paper bends")])

T("page-turn","Page Turn","An open book whose right page lifts and turns over to the left in 3D, shading as it passes the spine.",
 r'''<div class="bk"><div class="pg l"></div><div class="pg r"></div><div class="fl"><div class="fr"></div><div class="bk2"></div></div></div>''',
 r'''.bk{position:relative;width:min(84vw,460px,120vh);aspect-ratio:3/2;perspective:1400px}
.bk::before{content:'';position:absolute;left:4%;right:4%;bottom:-16px;height:26px;border-radius:50%;background:#00000033;filter:blur(14px)}
.pg,.fl>div{box-sizing:border-box;padding:9% 8%;background:repeating-linear-gradient(#0000 0 14px,#e4e4ea 14px 17px) content-box,#fbfbfd}
.pg{position:absolute;top:0;bottom:0;width:50%}
.l,.bk2{border-radius:10px 2px 2px 10px;box-shadow:inset -16px 0 22px -16px #00000030}.r,.fr{border-radius:2px 10px 10px 2px;box-shadow:inset 16px 0 22px -16px #00000030}
.l{left:0}.r{right:0}
.fl{position:absolute;top:0;bottom:0;left:50%;width:50%;transform-origin:left;transform-style:preserve-3d;animation:turn 4s cubic-bezier(.6,0,.3,1) infinite}
.fl>div{position:absolute;inset:0;backface-visibility:hidden}.bk2{transform:rotateY(180deg)}
.fl>div::after{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(90deg,#00000026,#0000 60%);opacity:0;animation:sh 4s cubic-bezier(.6,0,.3,1) infinite}
@keyframes turn{0%,20%{transform:rotateY(0)}70%,100%{transform:rotateY(-180deg)}}@keyframes sh{0%,20%,70%,100%{opacity:0}45%{opacity:1}}''',
 bg="#e7e3dc", fg=D, tags=["css","3d","book","page"], params=[("4s","one page turn"),("repeating-linear-gradient","the ruled text lines"),("perspective:1400px","curl depth")])

T("depth-layers-card","Depth Layers Card","On hover a flat card tilts and its layers (shapes, title and tag) lift apart in depth like a pop-up diorama.",
 r'''<div class="sc"><div class="cd" tabindex="0"><i class="l0"></i><i class="l1"></i><i class="l2"></i><b class="l3">Depth</b><span class="l4">New</span></div></div>''',
 r'''.sc{perspective:1000px}.cd{position:relative;width:min(64vw,260px,52vh);aspect-ratio:4/5;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.2,.8,.2,1);cursor:pointer;outline:none}
.cd>*{position:absolute;transition:transform .9s cubic-bezier(.2,.8,.2,1)}
.l0{inset:0;border-radius:24px;background:linear-gradient(160deg,#1e2a78,#0b0f2e);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 60px #0008}
.l1{left:12%;top:12%;width:76%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#64d2ff,#0a84ff 45%,#0a3f8f)}
.l2{left:26%;top:28%;width:48%;aspect-ratio:1;border-radius:30%;background:linear-gradient(135deg,#ffd60a,#ff9f0a)}
.l3{left:0;right:0;bottom:11%;text-align:center;font-size:clamp(22px,5vw,30px);font-weight:700;color:#fff;letter-spacing:-.02em}
.l4{top:16px;right:16px;padding:5px 10px;border-radius:99px;background:#ffffff26;font-size:12px;font-weight:600;color:#fff}
.cd:hover,.cd:focus-visible,.cd.demo{transform:rotateX(14deg) rotateY(-22deg)}
.cd:hover .l1,.cd:focus-visible .l1,.cd.demo .l1{transform:translateZ(40px)}.cd:hover .l2,.cd:focus-visible .l2,.cd.demo .l2{transform:translateZ(80px) rotate(12deg)}
.cd:hover .l3,.cd:focus-visible .l3,.cd.demo .l3{transform:translateZ(110px)}.cd:hover .l4,.cd:focus-visible .l4,.cd.demo .l4{transform:translateZ(60px)}''',
 TOG('.cd',1600), tags=["css","3d","card","hover"], params=[("translateZ per layer","how far each layer lifts"),("rotateX / rotateY","hover tilt"),(".9s","lift timing")])

coin = ''.join(f'<i style="--z:{z*.75 - 5.25}px;background:{"#a8741c" if z%2 else "#c08a2e"}"></i>' for z in range(15))
T("spinning-coin","Spinning Coin","A gold coin with real edge thickness spins in 3D over a shadow that narrows as it turns edge-on.",
 '<div class="sc"><div class="coin">' + coin + '<b class="f"><span class="st"></span></b><b class="f k"><span class="st"></span></b></div><span class="sh"></span></div>',
 r'''.sc{position:relative;display:grid;place-items:center;perspective:800px}
.coin{position:relative;width:150px;height:150px;transform-style:preserve-3d;animation:sp 4s linear infinite}
.coin i,.coin b{position:absolute;inset:0;border-radius:50%}.coin i{transform:translateZ(var(--z))}
.coin b{transform:translateZ(5.6px);background:radial-gradient(circle at 35% 30%,#ffeeb0,#e8b74f 45%,#b07a1e 78%,#7a5212);box-shadow:inset 0 0 0 6px #c9942f,inset 0 0 0 8px #f5d27a;backface-visibility:hidden}
.coin b.k{transform:rotateY(180deg) translateZ(5.6px)}
.st{position:absolute;inset:30%;background:linear-gradient(135deg,#fff6d1,#d39a33);clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
.sh{position:absolute;top:calc(50% + 100px);width:130px;height:18px;border-radius:50%;background:#0000004d;filter:blur(8px);animation:sw 2s linear infinite}
@keyframes sp{from{transform:rotateX(8deg) rotateY(0)}to{transform:rotateX(8deg) rotateY(360deg)}}@keyframes sw{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.12)}}''',
 tags=["css","3d","coin","spin"], params=[("15 edge layers","coin thickness and ridge stripes"),("4s","one full spin"),("gold gradient","face colors")])

T("gyroscope","Gyroscope","Three nested rings spin on different axes around a glowing core, like a gimbal in motion.",
 r'''<div class="sc"><div class="r r1"><div class="r r2"><div class="r r3"><i class="core"></i></div></div></div></div>''',
 r'''.sc{perspective:900px;transform:scale(var(--k,1))}.r{position:relative;display:grid;place-items:center;box-sizing:border-box;border-radius:50%;transform-style:preserve-3d}
.r1{width:240px;height:240px;border:2px solid #f5f5f7bf;box-shadow:0 0 14px #ffffff26;animation:a1 9s linear infinite}
.r2{width:190px;height:190px;border:2px solid #64d2ffcc;box-shadow:0 0 14px #64d2ff40;animation:a2 6s linear infinite}
.r3{width:140px;height:140px;border:2px solid #bf5af2cc;box-shadow:0 0 14px #bf5af240;animation:a3 4.5s linear infinite}
.core{width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#64d2ff 40%,#0a3f8f);box-shadow:0 0 30px #64d2ff88}
@keyframes a1{from{transform:rotateX(70deg) rotateZ(0)}to{transform:rotateX(70deg) rotateZ(360deg)}}@keyframes a2{to{transform:rotateY(360deg)}}@keyframes a3{to{transform:rotateX(360deg)}}''',
 FIT(280, 280), tags=["css","3d","rings","loader"], params=[("ring durations","9s, 6s and 4.5s for the three axes"),("border colors","ring colors"),("box-shadow","ring glow")])

bars = ''.join(f'<div class="bar" style="--i:{i};--c:{212+i*10}"><i class="t"></i><i class="a"></i><i class="b"></i></div>' for i in range(6))
T("isometric-bars","Isometric Bars","An isometric 3D bar chart whose columns rise and fall to new values in a smooth staggered wave.",
 '<div class="sc"><div class="pl">' + bars + '</div></div>',
 r'''@property --h{syntax:'<length>';inherits:true;initial-value:20px}
.sc{display:grid;place-items:center;width:420px;height:340px;transform:scale(var(--k,1))}
.pl{position:relative;width:300px;height:40px;margin-top:120px;transform:rotateX(60deg) rotateZ(-45deg);transform-style:preserve-3d}
.pl::before{content:'';position:absolute;inset:-22px;border-radius:12px;background:#ffffff08;box-shadow:inset 0 0 0 1px #ffffff14}
.bar{position:absolute;top:0;left:calc(var(--i)*52px);width:40px;height:40px;transform-style:preserve-3d;--h:20px;transition:--h 1.1s cubic-bezier(.2,.9,.2,1);transition-delay:calc(var(--i)*70ms)}
.bar>i{position:absolute;display:block}
.t{inset:0;transform:translateZ(var(--h));background:hsl(var(--c) 95% 72%)}
.a{left:0;top:100%;width:100%;height:var(--h);transform-origin:top;transform:rotateX(90deg);background:hsl(var(--c) 80% 54%)}
.b{left:0;top:0;width:var(--h);height:100%;transform-origin:left;transform:rotateY(-90deg);background:hsl(var(--c) 75% 40%)}''',
 FIT(420, 340) + r'''const bs=[...document.querySelectorAll('.bar')];function roll(){bs.forEach(b=>b.style.setProperty('--h',(30+Math.random()*130|0)+'px'))}setTimeout(roll,100);setInterval(roll,2300);''',
 tags=["css","3d","chart","isometric"], params=[("--h","bar height (set it from your data)"),("--c","hue per bar"),("rotateX(60deg) rotateZ(-45deg)","the isometric camera")])

faces = ''.join(f'<i style="transform:rotateY({n*90}deg) translateZ(80px) rotateX(29.74deg)"></i>' for n in range(4))
T("glass-pyramid","Glass Pyramid","A translucent glass pyramid slowly turns and bobs above a soft glow, its faces catching light as they pass.",
 '<div class="sc"><div class="bob"><div class="py">' + faces + '<b></b></div></div><span class="gl"></span></div>',
 r'''.sc{position:relative;width:320px;height:340px;display:grid;place-items:center;perspective:900px;transform:scale(var(--k,1))}
.bob{transform-style:preserve-3d;animation:bo 4s ease-in-out infinite}@keyframes bo{50%{transform:translateY(-12px)}}
.py{position:relative;width:0;height:0;top:70px;transform-style:preserve-3d;animation:sp 14s linear infinite}
@keyframes sp{from{transform:rotateX(-16deg) rotateY(0)}to{transform:rotateX(-16deg) rotateY(360deg)}}
.py i{position:absolute;left:-80px;top:-161px;width:160px;height:161px;transform-origin:50% 100%;clip-path:polygon(50% 0,100% 100%,0 100%);background:#ffffffa6}
.py i::before{content:'';position:absolute;inset:0;clip-path:polygon(50% 3.5%,97% 98.8%,3% 98.8%);background:linear-gradient(to top,#64d2ff73,#bf5af240 55%,#ffffff59)}
.py b{position:absolute;left:-80px;top:-80px;width:160px;height:160px;transform:rotateX(90deg);background:#64d2ff26}
.gl{position:absolute;bottom:24px;width:220px;height:46px;border-radius:50%;background:radial-gradient(#64d2ff55,transparent 70%);filter:blur(6px);animation:gp 4s ease-in-out infinite}@keyframes gp{50%{transform:scale(.88);opacity:.7}}''',
 FIT(320, 340), tags=["css","3d","glass","shape"], params=[("80px / 29.74deg","half the base and face tilt (atan(80/140))"),("face gradient","glass tint"),("14s","rotation period")])

def panel(i, n):
    inner = panel(i+1, n) if i+1 < n else ''
    r = "var(--a)" if i == 0 else ("calc(var(--a) * -2)" if i % 2 else "calc(var(--a) * 2)")
    return f'<div class="p{" o" if i%2 else ""}" style="--i:{i};transform:rotateY({r})">{inner}</div>'
T("map-fold","Map Fold","A paper map folds up like an accordion along its creases, shading each panel, then opens flat again.",
 '<div class="sc"><div class="tl"><div class="mp">' + panel(0, 4) + '</div></div></div>',
 r'''@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}
.sc{perspective:1200px;transform:scale(var(--k,1))}.tl{transform:rotateX(16deg);transform-style:preserve-3d}
.mp{width:360px;transform-style:preserve-3d;animation:fo 5s cubic-bezier(.65,0,.35,1) infinite;transform:translateX(calc(180px * (1 - cos(var(--a)))))}
@keyframes fo{0%,15%{--a:0deg}45%,65%{--a:72deg}95%,100%{--a:0deg}}
.p{position:relative;width:90px;height:220px;transform-origin:left;transform-style:preserve-3d;
 background:linear-gradient(28deg,#0000 47%,#ff9f0a 47% 50%,#0000 50%) 0 0/360px 220px no-repeat,radial-gradient(circle at 70% 62%,#9fd3f5 0 16%,#0000 16.5%) 0 0/360px 220px no-repeat,radial-gradient(circle at 25% 30%,#c4e3b5 0 20%,#0000 20.5%) 0 0/360px 220px no-repeat,linear-gradient(#dcd6c6 1px,#0000 1px) 0 0/30px 30px,linear-gradient(90deg,#dcd6c6 1px,#0000 1px) 0 0/30px 30px,#f4f1e8;
 background-position:calc(var(--i) * -90px) 0}
.p:first-child{border-radius:6px 0 0 6px;box-shadow:0 30px 50px #0000003a}.p .p{position:absolute;left:100%;top:0}
.p::after{content:'';position:absolute;inset:0;background:#000;opacity:calc(sin(var(--a)) * .08);pointer-events:none}.p.o::after{opacity:calc(sin(var(--a)) * .32)}''',
 FIT(420, 300), bg="#1a1d24", tags=["css","3d","fold","map"], params=[("--a","fold angle, animated 0 to 72deg"),("90px panels","panel width; keep the background offsets equal"),("map gradients","the road, lake and park shapes")])

lines = ["Make it simple.","Make it clear.","Make it fast.","Make it yours.","Then make it better."]
T("perspective-floor-text","Perspective Floor Text","Lines of text lie on a tilted floor and glide away toward a fading horizon in an endless loop.",
 '<div class="fl"><div class="cr"><div class="mv">' + ''.join(f'<p>{l}</p>' for l in lines*2) + '</div></div></div>',
 r'''body{background:linear-gradient(#05060a,#0b1020 55%,#141a33)!important}
.fl{position:fixed;inset:0;perspective:340px;perspective-origin:50% 25%;overflow:hidden;-webkit-mask:linear-gradient(#0000 10%,#000 50%);mask:linear-gradient(#0000 10%,#000 50%)}
.cr{position:absolute;left:50%;bottom:0;width:min(84vw,600px);transform:translateX(-50%) rotateX(58deg);transform-origin:50% 100%}
.mv{animation:up 16s linear infinite}@keyframes up{to{transform:translateY(-50%)}}
.mv p{margin:0;padding:.3em 0;text-align:center;font-size:clamp(30px,7vw,64px);font-weight:700;letter-spacing:-.035em;color:#f5f5f7}''',
 tags=["css","3d","text","perspective"], params=[("rotateX(58deg)","floor tilt"),("16s","scroll speed (content is doubled for a seamless loop)"),("mask","where the horizon fades")])

helix = ''.join(f'<i style="--i:{i};--h:{200+i*11}"></i>' for i in range(16))
T("helix-cards","Helix Cards","Sixteen colored cards spiral around a vertical axis in a double-turn helix that rotates slowly.",
 '<div class="sc"><div class="hx">' + helix + '</div></div>',
 r'''.sc{perspective:1000px}.hx{position:relative;width:0;height:0;transform-style:preserve-3d;animation:sp 16s linear infinite}
@keyframes sp{from{transform:rotateX(-10deg) rotateY(0)}to{transform:rotateX(-10deg) rotateY(-360deg)}}
.hx i{position:absolute;left:-7vmin;top:-4.5vmin;width:14vmin;height:9vmin;border-radius:1.6vmin;background:linear-gradient(135deg,hsl(var(--h) 85% 64%),hsl(calc(var(--h) + 40) 80% 46%));box-shadow:inset 0 0 0 1px #ffffff40;
 transform:rotateY(calc(var(--i) * 45deg)) translateZ(27vmin) translateY(calc((var(--i) - 7.5) * 4vmin))}''',
 tags=["css","3d","helix","cards"], params=[("45deg step","cards per turn (360 / 45 = 8)"),("translateZ(27vmin)","helix radius"),("4vmin","vertical rise per card")])

tiles = '<i></i>' * 28
T("tilting-tiles","Tilting Tiles","A grid of dark tiles that tilt toward the pointer, lift and light up blue where it passes, settling back flat behind it.",
 '<div class="g">' + tiles + '</div>',
 r'''.g{display:grid;grid-template-columns:repeat(7,1fr);gap:clamp(6px,1.2vw,10px);width:min(90vw,640px,150vh);perspective:800px}
.g i{aspect-ratio:1;border-radius:22%;--k:0;background:linear-gradient(135deg,hsl(215 calc(var(--k)*90%) calc(18% + var(--k)*40%)),#18181b);box-shadow:inset 0 0 0 1px #ffffff12,0 calc(var(--k)*18px) calc(var(--k)*30px) #0008;will-change:transform}''',
 PTR + r'''const ts=[...document.querySelectorAll('.g i')],K=ts.map(()=>0);let R=[];const meas=()=>R=ts.map(t=>{const r=t.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]});addEventListener('resize',meas);meas();
(function l(t){pt(t);ts.forEach((e,i)=>{const dx=mx-R[i][0],dy=my-R[i][1],dd=Math.hypot(dx,dy)||1,k=Math.max(0,1-dd/240);K[i]+=(k-K[i])*.12;const q=K[i];
 e.style.transform=`rotateY(${dx/dd*q*32}deg) rotateX(${-dy/dd*q*32}deg) translateZ(${q*36}px)`;e.style.setProperty('--k',q.toFixed(3))});requestAnimationFrame(l)})(0);''',
 tags=["css","3d","grid","cursor"], params=[("240","pointer reach in px"),("32deg / 36px","maximum tilt and lift"),(".12","settle smoothing")])

# ================================================================ 3D (canvas)
P3 = r'''function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
'''
def K3(slug, name, summary, js, params, bg=BK, tags=None):
    K(slug, name, summary, P3 + js, params, bg, tags or ["canvas","3d","interactive"], cat="3D")

K3("morph-point-cloud","Morphing Point Cloud","Thousands of points flow between a sphere, a cube, a torus and a spiral galaxy, rotating in 3D with depth-shaded size.",
 r'''const N=2200,G=Math.PI*(3-Math.sqrt(5)),r2=[.7548776662,.5698402910];
function mk(f){const a=new Float32Array(N*3);for(let i=0;i<N;i++){const p=f(i);a.set(p,i*3)}return a}
const SH=[mk(i=>{const y=1-2*(i+.5)/N,r=Math.sqrt(1-y*y),f=i*G;return[Math.cos(f)*r,y,Math.sin(f)*r]}),
 mk(i=>{const j=Math.floor(i/6),u=((j*r2[0])%1)*2-1,v=((j*r2[1])%1)*2-1;return[[1,u,v],[-1,u,v],[u,1,v],[u,-1,v],[u,v,1],[u,v,-1]][i%6].map(z=>z*.72)}),
 mk(i=>{const u=((i*r2[0])%1)*6.2832,v=((i*r2[1])%1)*6.2832;return[(.72+.3*Math.cos(v))*Math.cos(u),.3*Math.sin(v),(.72+.3*Math.cos(v))*Math.sin(u)]}),
 mk(i=>{const r=Math.sqrt(i/N)*1.05,a=r*7+(i%3)*2.094+Math.sin(i*12.9898)*.25;return[Math.cos(a)*r,Math.sin(i*78.233)*.06*(1.2-r),Math.sin(a)*r]})];
const cur=new Float32Array(SH[0]),ST=[];for(let k=0;k<10;k++)ST.push(`hsla(${205+k*6},90%,${55+k*3}%,${.25+k*.075})`);let si=0,t0=0;
const ease=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;
function frame(t){const sp=RM?.3:1,ph=((t-t0)/1000)*sp;if(ph>4){t0=t;si=(si+1)%SH.length}
 const A=SH[si],B=SH[(si+1)%SH.length],m=Math.max(0,(ph-2.5)/1.5);
 x.fillStyle='rgba(11,11,13,.4)';x.fillRect(0,0,W,H);const ay=t*.00025*sp+(mx/W-.5)*1.4,ax=.35+(my/H-.5)*.9,R=Math.min(W,H)*.34;
 for(let i=0;i<N;i++){const o=i*3,dl=(A[o+1]+1)*.2,e=ease(Math.min(1,Math.max(0,(m-dl)/.6)));
  for(let k=0;k<3;k++)cur[o+k]=A[o+k]+(B[o+k]-A[o+k])*e;
  const q=rot([cur[o],cur[o+1],cur[o+2]],ay,ax),p=proj(q,R,3),b=Math.max(0,Math.min(9,Math.round((1-q[2])*4.5))),sz=p[2]*1.8;x.fillStyle=ST[b];x.fillRect(p[0]-sz/2,p[1]-sz/2,sz,sz)}}''',
 [("N","point count"),("SH","shape generators (each returns x, y, z in -1..1)"),("4 (seconds)","hold plus morph time per shape")], tags=["canvas","3d","particles","morph"])

K3("arc-globe","Arc Globe","A dotted globe turns slowly while glowing arcs launch between random points on its surface and fade away.",
 r'''const D=[];for(let la=-80;la<=80;la+=5){const c=Math.cos(la*Math.PI/180),n=Math.max(6,Math.floor(c*64));for(let k=0;k<n;k++){const lo=k/n*Math.PI*2;D.push([c*Math.cos(lo),Math.sin(la*Math.PI/180),c*Math.sin(lo)])}}
let ARCS=[],last=0;const rnd=()=>{const u=Math.random()*2-1,a=Math.random()*6.2832,r=Math.sqrt(1-u*u);return[r*Math.cos(a),u,r*Math.sin(a)]};
function slerp(a,b,s){const dt=Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2])),om=Math.acos(dt),so=Math.sin(om)||1,k1=Math.sin((1-s)*om)/so,k2=Math.sin(s*om)/so;return[a[0]*k1+b[0]*k2,a[1]*k1+b[1]*k2,a[2]*k1+b[2]*k2]}
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.3:1,ay=t*.00018*sp+(mx/W-.5)*1.2,ax=-.3+(my/H-.5)*.6,R=Math.min(W,H)*.36;
 const g=x.createRadialGradient(W/2,H/2,R*.6,W/2,H/2,R*1.35);g.addColorStop(0,'#0a84ff1f');g.addColorStop(1,'#0a84ff00');x.fillStyle=g;x.fillRect(0,0,W,H);
 for(const p of D){const q=rot(p,ay,ax),s=proj(q,R,4);const f=q[2]<0?.85:.12;x.fillStyle=`rgba(160,200,255,${f})`;x.fillRect(s[0]-.8,s[1]-.8,1.6*s[2],1.6*s[2])}
 if(t-last>520&&ARCS.length<9){last=t;let a=rnd(),b=rnd();ARCS.push({a,b,t0:t,dur:2200,h:200+Math.random()*60})}
 x.lineCap='round';for(let i=ARCS.length-1;i>=0;i--){const A=ARCS[i],u=(t-A.t0)/A.dur,hd=Math.min(1,u*1.6),tl=Math.max(0,(u-.45)*1.8);if(tl>=1){ARCS.splice(i,1);continue}
  const om=Math.acos(Math.max(-1,Math.min(1,A.a[0]*A.b[0]+A.a[1]*A.b[1]+A.a[2]*A.b[2])));x.beginPath();let first=true,hp=null;
  for(let k=0;k<=40;k++){const s=tl+(hd-tl)*k/40,p=slerp(A.a,A.b,s),e=1+.22*om*Math.sin(Math.PI*s),q=rot([p[0]*e,p[1]*e,p[2]*e],ay,ax),pp=proj(q,R,4);first?x.moveTo(pp[0],pp[1]):x.lineTo(pp[0],pp[1]);first=false;hp=pp}
  x.strokeStyle=`hsla(${A.h},95%,68%,.85)`;x.lineWidth=1.6;x.stroke();if(hd<1&&hp){x.fillStyle='#fff';x.beginPath();x.arc(hp[0],hp[1],2.2,0,7);x.fill()}}}''',
 [("la step (5)","density of the latitude dot rings"),("520 (ms)","how often a new arc launches"),(".22","arc height above the surface")], tags=["canvas","3d","globe","data"])

K3("strange-attractor","Strange Attractor","A Lorenz attractor draws its endless butterfly trail in glowing color while the whole figure turns in 3D.",
 r'''const MAX=4200,Sg=10,Rh=28,Bt=8/3,dt=.0055;let p=[.1,0,0];const P=[];
function frame(t){const sp=RM?2:6;for(let k=0;k<sp;k++){const [X,Y,Z]=p;p=[X+Sg*(Y-X)*dt,Y+(X*(Rh-Z)-Y)*dt,Z+(X*Y-Bt*Z)*dt];P.push([p[0]/22,-(p[2]-25)/22,p[1]/22])}while(P.length>MAX)P.shift();
 x.clearRect(0,0,W,H);const ay=t*.00022+(mx/W-.5)*1.4,ax=(my/H-.5)*.8,R=Math.min(W,H)*.42;x.globalCompositeOperation='lighter';x.lineWidth=1;const CH=60;
 for(let s=0;s<P.length-1;s+=CH){x.beginPath();for(let i=s;i<=Math.min(s+CH,P.length-1);i++){const q=proj(rot(P[i],ay,ax),R,4);i===s?x.moveTo(q[0],q[1]):x.lineTo(q[0],q[1])}const u=s/MAX;x.strokeStyle=`hsla(${190+u*130},90%,62%,${.15+u*.6})`;x.stroke()}
 const h=proj(rot(P[P.length-1],ay,ax),R,4);x.fillStyle='#fff';x.beginPath();x.arc(h[0],h[1],2.5,0,7);x.fill();x.globalCompositeOperation='source-over'}''',
 [("Sg / Rh / Bt","Lorenz parameters (10, 28, 8/3)"),("MAX","trail length in points"),("hue range","190 to 320 along the trail")], tags=["canvas","3d","math","generative"])

K3("tesseract","Tesseract","A four-dimensional hypercube rotates through 4D space and is projected to the screen, its inner and outer cubes folding through each other.",
 r'''const V=[];for(let i=0;i<16;i++)V.push([i&1?1:-1,i&2?1:-1,i&4?1:-1,i&8?1:-1]);const E=[];for(let i=0;i<16;i++)for(let j=i+1;j<16;j++){const b=i^j;if(!(b&(b-1)))E.push([i,j])}
function frame(t){x.fillStyle='rgba(11,11,13,.3)';x.fillRect(0,0,W,H);const s=RM?.3:1,a=t*.0006*s,b=t*.00037*s,R=Math.min(W,H)*.2,ay=(mx/W-.5)*1.2+.5,ax=(my/H-.5)*.8+.3;
 const P=V.map(v=>{let [X,Y,Z,Wd]=v;let c=Math.cos(a),n=Math.sin(a);[X,Wd]=[X*c-Wd*n,X*n+Wd*c];c=Math.cos(b);n=Math.sin(b);[Z,Wd]=[Z*c-Wd*n,Z*n+Wd*c];
  const k=1.6/(2.6-Wd),q=rot([X*k,Y*k,Z*k],ay,ax),p=proj(q,R,5);p.push(Wd);return p});
 x.lineWidth=1.5;for(const [i,j] of E){const A=P[i],B=P[j],w=(A[3]+B[3])/2,u=(w+1.4)/2.8;x.strokeStyle=`hsla(${200+u*80},90%,${55+u*20}%,${.35+u*.55})`;x.beginPath();x.moveTo(A[0],A[1]);x.lineTo(B[0],B[1]);x.stroke()}
 for(const p of P){x.fillStyle='#f5f5f7';x.beginPath();x.arc(p[0],p[1],2+p[2]*1.2,0,7);x.fill()}}''',
 [("a / b speeds","rotation in the XW and ZW planes"),("1.6/(2.6-W)","4D perspective strength"),("hue by w","edge color shows depth in the fourth dimension")], tags=["canvas","3d","math","4d"])

K3("icosahedron","Icosahedron","A glowing wireframe icosahedron turns with a smaller twin spinning the other way inside it.",
 r'''const PH=(1+Math.sqrt(5))/2,V0=[];[[0,1,PH],[0,-1,PH],[0,1,-PH],[0,-1,-PH],[1,PH,0],[-1,PH,0],[1,-PH,0],[-1,-PH,0],[PH,0,1],[-PH,0,1],[PH,0,-1],[-PH,0,-1]].forEach(v=>{const l=Math.hypot(...v);V0.push(v.map(z=>z/l))});
const E=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){const d=Math.hypot(V0[i][0]-V0[j][0],V0[i][1]-V0[j][1],V0[i][2]-V0[j][2]);if(d<1.1)E.push([i,j])}
function draw(sc,ay,ax,h,R){const P=V0.map(v=>{const q=rot([v[0]*sc,v[1]*sc,v[2]*sc],ay,ax);const p=proj(q,R,3.2);p.push(q[2]);return p});
 for(const [i,j] of E){const z=(P[i][3]+P[j][3])/2,f=.25+.6*(1-(z+1)/2);x.strokeStyle=`hsla(${h},90%,68%,${f})`;x.beginPath();x.moveTo(P[i][0],P[i][1]);x.lineTo(P[j][0],P[j][1]);x.stroke()}
 for(const p of P){const f=1-(p[3]+1)/2;x.fillStyle=`hsla(${h},100%,80%,${.3+f*.7})`;x.beginPath();x.arc(p[0],p[1],1.5+f*2.5,0,7);x.fill()}}
function frame(t){x.clearRect(0,0,W,H);const s=RM?.3:1,R=Math.min(W,H)*.36,px=(mx/W-.5)*1.2,py=(my/H-.5)*.8;x.lineWidth=1.4;x.globalCompositeOperation='lighter';
 draw(1,t*.0004*s+px,.4+py,205,R);draw(.48,-t*.0007*s+px,-.3+py,285,R);x.globalCompositeOperation='source-over'}''',
 [("E (edge length test)","which vertex pairs are joined"),("draw scale .48","size of the inner twin"),("hues 205 / 285","outer and inner colors")], tags=["canvas","3d","wireframe","geometry"])

K3("mobius-band","Mobius Band","A ribbon with a single twist rotates in 3D, drawn as fine ribs in shifting color with a highlight that runs along its only edge.",
 r'''const NU=150,NV=7;
function pt3(u,v){const r=1+v/2*Math.cos(u/2);return[r*Math.cos(u)*.62,v/2*Math.sin(u/2)*.62,r*Math.sin(u)*.62]}
function frame(t){x.clearRect(0,0,W,H);const s=RM?.3:1,ay=t*.0003*s+(mx/W-.5)*1.2,ax=.55+(my/H-.5)*.8,R=Math.min(W,H)*.42,hl=(t*.0009*s)%(Math.PI*4);x.lineCap='round';
 for(let i=0;i<NU;i++){const u=i/NU*Math.PI*2,a=proj(rot(pt3(u,-.55),ay,ax),R,3.5),b=proj(rot(pt3(u,.55),ay,ax),R,3.5),z=rot(pt3(u,0),ay,ax)[2],f=.2+.7*(1-(z+1)/2);
  const dh=Math.abs(((u*2-hl+Math.PI*6)%(Math.PI*4))-Math.PI*2),glow=Math.max(0,1-dh/.8);
  x.strokeStyle=`hsla(${(200+i/NU*140)%360},90%,${55+glow*30}%,${f})`;x.lineWidth=1.2+glow*1.5;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}
 for(const v of [-.55,.55]){x.beginPath();for(let i=0;i<=NU;i++){const p=proj(rot(pt3(i/NU*Math.PI*2,v),ay,ax),R,3.5);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])}x.strokeStyle='#ffffff33';x.lineWidth=1;x.stroke()}}''',
 [("NU","number of ribs"),(".55","half width of the band"),("hl speed","how fast the highlight runs")], tags=["canvas","3d","math","ribbon"])
