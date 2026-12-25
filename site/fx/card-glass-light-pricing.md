# Light Sweep Glass Pricing (Cards)

> A frosted glass pricing card over soft colour fields: a specular highlight and a bright edge follow the pointer across the glass, the card tilts a few degrees, and switching billing rolls the price digits like a counter.

Source: https://promptium-jet.vercel.app/fx/card-glass-light-pricing.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-glass-light-pricing · Library: https://promptium-jet.vercel.app

Tags: cards, pricing, glassmorphism, specular, toggle

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PRICE {month, year}`: the two prices the digits roll between
- `--mx / --my`: highlight position, set from the pointer
- `tilt (6deg)`: maximum card tilt
- `blur(22px) saturate(1.4)`: glass frosting strength
- `orb colours`: the three blurred fields behind the glass

## Code

```html
<div class="bgo" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap"><article class="gc" id="gc" aria-label="Studio plan"><div class="row"><span class="pl">Studio</span><div class="tg" role="group" aria-label="Billing period"><i class="pill" id="pill"></i><button aria-pressed="true" data-p="m">Monthly</button><button aria-pressed="false" data-p="y">Yearly</button></div></div><div class="pr" aria-hidden="true"><sup>$</sup><span id="dg"></span></div><div class="per"><span id="pt">per seat, per month</span><span class="save" id="sv">Save 20%</span></div><p class="sr" id="lv" aria-live="polite"></p><ul class="ft"><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Unlimited projects and guests</li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Version history for a year</li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Priority rendering queue</li><li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Shared brand libraries</li></ul><button class="cta">Start 14-day trial</button></article></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.bgo{position:fixed;inset:0;overflow:hidden;background:#0a0b12}.bgo i{position:absolute;border-radius:50%;filter:blur(48px);opacity:.75}.bgo i:nth-child(1){width:46vmax;height:46vmax;left:-8vmax;top:-12vmax;background:#3d4bd6}.bgo i:nth-child(2){width:38vmax;height:38vmax;right:-6vmax;bottom:-14vmax;background:#c2417a}.bgo i:nth-child(3){width:26vmax;height:26vmax;left:44%;top:30%;background:#1f9e8f;opacity:.5}@media (prefers-reduced-motion:no-preference){.bgo i{animation:dr 18s ease-in-out infinite alternate}.bgo i:nth-child(2){animation-duration:22s}@keyframes dr{to{transform:translate(6vmax,4vmax)}}}.wrap{perspective:900px;position:relative}.gc{--mx:30%;--my:20%;position:relative;width:min(90vw,340px);max-height:94vh;padding:clamp(14px,3.4vmin,28px);border-radius:24px;background:linear-gradient(155deg,#ffffff1f,#ffffff08);backdrop-filter:blur(22px) saturate(1.4);-webkit-backdrop-filter:blur(22px) saturate(1.4);box-shadow:inset 0 1px 0 #ffffff40,0 40px 80px -30px #000c;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .5s cubic-bezier(.16,1,.3,1);overflow:hidden}.gc::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(240px circle at var(--mx) var(--my),#ffffffd0,#ffffff22 45%,#ffffff12);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}.gc::after{content:'';position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx) var(--my),#ffffff26,transparent 40%);pointer-events:none;mix-blend-mode:screen}.row{display:flex;justify-content:space-between;align-items:center}.pl{font:600 12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#e6e8f5}.tg{display:flex;padding:3px;border-radius:99px;background:#00000040;box-shadow:inset 0 0 0 1px #ffffff1a;position:relative}.tg button{position:relative;z-index:1;border:0;background:none;padding:6px 11px;font-size:12px;color:#d9dbea;border-radius:99px;transition:color .3s}.tg button[aria-pressed=true]{color:#12131c}.tg .pill{position:absolute;top:3px;bottom:3px;left:3px;border-radius:99px;background:#f2f3fa;transition:transform .5s cubic-bezier(.16,1,.3,1),width .5s cubic-bezier(.16,1,.3,1)}.pr{display:flex;align-items:flex-start;gap:4px;margin:clamp(10px,3vmin,22px) 0 4px;font:300 clamp(40px,11vmin,64px)/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.04em}.pr sup{font-size:.36em;margin-top:.35em;opacity:.8}.dg{display:inline-block;height:1em;overflow:hidden}.dg span{display:block;transition:transform .9s cubic-bezier(.16,1,.3,1)}.dg span i{display:block;font-style:normal;height:1em}.per{font-size:13px;color:#c9ccdc}.save{display:inline-block;margin-left:8px;padding:2px 8px;border-radius:99px;font-size:11px;background:#1f9e8f40;color:#bff3ea;opacity:0;transform:translateY(4px);transition:.4s cubic-bezier(.16,1,.3,1)}.save.on{opacity:1;transform:none}.ft{list-style:none;padding:0;margin:clamp(10px,2.6vmin,20px) 0;display:grid;gap:clamp(4px,1.2vmin,10px);font-size:clamp(12px,2vmin,14px);color:#e3e5f1}.ft li{display:flex;gap:10px;align-items:center}.ft svg{flex:none;width:16px;height:16px;padding:3px;border-radius:50%;background:#ffffff1f;stroke:#fff;stroke-width:2.4;fill:none}@media (max-height:300px){.ft li:nth-child(n+3){display:none}}.cta{width:100%;border:0;border-radius:14px;padding:clamp(9px,2vmin,13px);font-weight:600;font-size:14px;background:#f2f3fa;color:#12131c;transition:transform .3s cubic-bezier(.16,1,.3,1),box-shadow .3s}.cta:hover{transform:translateY(-1px);box-shadow:0 10px 24px -10px #fff8}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const gc=$('#gc'),dgw=$('#dg'),B=$$('.tg button'),pill=$('#pill');const PRICE={m:'24',y:'19'};let cur='m';
function digits(v){if(dgw.children.length!==v.length){dgw.innerHTML=[...v].map(()=>'<span class="dg"><span>'+[...'0123456789'].map(d=>'<i>'+d+'</i>').join('')+'</span></span>').join('')}
 [...v].forEach((d,i)=>{dgw.children[i].firstChild.style.transform=`translateY(${-d}em)`})}
function setP(p){cur=p;B.forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p));const b=B.find(b=>b.dataset.p===p);pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-3}px)`;
 digits(PRICE[p]);$('#pt').textContent=p==='m'?'per seat, per month':'per seat, per month, billed yearly';$('#sv').classList.toggle('on',p==='y');$('#lv').textContent='$'+PRICE[p]+' '+$('#pt').textContent}
B.forEach(b=>b.onclick=()=>setP(b.dataset.p));setP('m');addEventListener('resize',()=>setP(cur));
function aim(x,y){const r=gc.getBoundingClientRect(),u=(x-r.left)/r.width,v=(y-r.top)/r.height;gc.style.setProperty('--mx',(u*100).toFixed(1)+'%');gc.style.setProperty('--my',(v*100).toFixed(1)+'%');
 if(!RM){gc.style.setProperty('--ry',(clamp(u-.5,-.6,.6)*12).toFixed(2)+'deg');gc.style.setProperty('--rx',(clamp(.5-v,-.6,.6)*12).toFixed(2)+'deg')}}
addEventListener('pointermove',e=>aim(e.clientX,e.clientY));document.addEventListener('pointerleave',()=>{gc.style.setProperty('--rx','0deg');gc.style.setProperty('--ry','0deg')});
let t=0;if(!RM)loop(dt=>{if(!LIVE)return;t+=dt;const r=gc.getBoundingClientRect();aim(r.left+r.width*(.5+.55*Math.sin(t*.7)),r.top+r.height*(.45+.5*Math.sin(t*1.1+1)))});
demo(()=>setP(cur==='m'?'y':'m'),3200);
</script>
```
