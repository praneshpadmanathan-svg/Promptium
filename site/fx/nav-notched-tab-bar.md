# Notched Tab Bar (Navigation & Menus)

> A mobile bottom bar whose surface carves a smooth notch under the chosen tab, with a floating bubble that lifts the active icon and slides along with the notch.

Source: https://promptium-jet.vercel.app/fx/nav-notched-tab-bar.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-notched-tab-bar · Library: https://promptium-jet.vercel.app

Tags: navigation, mobile, tab-bar, svg, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NOTCH (38)`: notch radius in px
- `k .16`: spring follow factor
- `TB`: icons and labels
- `--accent`: bubble color

## Code

```html
<div class="ph"><h2>Good evening,<br>Mira</h2><p>Three new drafts are waiting.</p><div class="tiles"><i></i><i></i><i></i><i></i></div><nav class="tb" aria-label="Tabs"><svg viewBox="0 0 336 74" preserveAspectRatio="none" aria-hidden="true"><path id="np" fill="#fff"/></svg><div class="bub" id="bub" aria-hidden="true"></div><div class="row"><button data-i="0" aria-label="Home"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg><span>Home</span></button><button data-i="1" aria-label="Explore"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><span>Explore</span></button><button data-i="2" aria-label="Create"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg><span>Create</span></button><button data-i="3" aria-label="Saved"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7-4.4-9-9a4.8 4.8 0 0 1 9-3 4.8 4.8 0 0 1 9 3c-2 4.6-9 9-9 9z"/></svg><span>Saved</span></button><button data-i="4" aria-label="Profile"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/></svg><span>Profile</span></button></div></nav></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#1c1420;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ph{width:min(86vw,360px);height:min(86vh,640px);border-radius:44px;background:linear-gradient(180deg,#ffe8d6,#ffd1dc 55%,#e4d4ff);position:relative;overflow:hidden;box-shadow:0 40px 80px -30px #5a2c5a66,inset 0 0 0 8px #1c1420}.ph h2{margin:0;padding:64px 28px 0;font:700 30px/1.05 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.04em;color:#2a1730}.ph p{margin:8px 28px;color:#7a5a7e;font-size:14px}.tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:18px 24px}.tiles i{height:96px;border-radius:18px;background:#ffffff88}.tb{--accent:#ff5d8f;position:absolute;left:12px;right:12px;bottom:16px;height:74px}.tb svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 10px 18px #5a2c5a33)}.bub{position:absolute;top:-24px;left:0;width:56px;height:56px;margin-left:-28px;border-radius:50%;background:var(--accent);box-shadow:0 10px 20px -6px var(--accent);display:grid;place-items:center;color:#fff}.bub svg{position:static;width:24px;height:24px;filter:none}.row{position:absolute;inset:0;display:flex}.row button{flex:1;border:0;background:none;display:grid;place-items:center;align-content:center;gap:4px;color:#8b7690;font-size:11px;font-weight:600;padding-top:6px;transition:color .3s}.row button .ico{transition:transform .45s cubic-bezier(.3,1.4,.4,1),opacity .3s}.row button[aria-current=page]{color:var(--accent)}.row button[aria-current=page] .ico{transform:translateY(-34px);opacity:0}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const np=$('#np'),bub=$('#bub'),tb=$('.tb'),Bs=$$('.row button'),IC=Bs.map(b=>b.querySelector('svg').outerHTML);let cur=0,x=0,goal=0,W=336;const NOTCH=38;
function target(i){const r=tb.getBoundingClientRect(),b=Bs[i].getBoundingClientRect();return b.left+b.width/2-r.left}
function path(cx){const H=74,R=22,n=NOTCH,s=W/tb.clientWidth;cx*=s;const a=cx-n-14,b=cx+n+14;
 return `M${R} 0H${a}C${cx-n+2} 0 ${cx-n+4} ${n*.95} ${cx} ${n*.95}C${cx+n-4} ${n*.95} ${cx+n-2} 0 ${b} 0H${W-R}Q${W} 0 ${W} ${R}V${H-R}Q${W} ${H} ${W-R} ${H}H${R}Q0 ${H} 0 ${H-R}V${R}Q0 0 ${R} 0Z`}
function sel(i){cur=i;goal=target(i);Bs.forEach((b,k)=>k===i?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));bub.innerHTML=IC[i]}
function loop(){x+= (goal-x)*(RM?1:.16);np.setAttribute('d',path(x));bub.style.transform=`translateX(${x}px)`;requestAnimationFrame(loop)}
Bs.forEach((b,i)=>b.addEventListener('click',()=>sel(i)));addEventListener('resize',()=>{goal=target(cur)});sel(0);x=goal;loop();
let d=1;demo(()=>{let n=cur+d;if(n<0||n>=Bs.length){d=-d;n=cur+d}sel(n)},1400);
</script>
```
