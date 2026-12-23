# Title Takeover (Page Transitions)

> A dark curtain rises with the destination's title set huge across it, then the curtain lifts away as the title shrinks and flies into place as the new page's heading.

Source: https://promptium-jet.vercel.app/fx/pt-title-takeover.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pt-title-takeover · Library: https://promptium-jet.vercel.app

Tags: page-transition, typography, curtain, headline, flip

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `titles`: word shown for each destination
- `curtain colour`: overlay background
- `duration (600ms / 700ms)`: rise and handoff time

## Code

```html
<main class="stage" style="--bg0:#0b0c10"><section class="pg pa" data-i="0" aria-label="Journal index"><header class="nv"><b>Field Journal</b><span>Issue 12</span></header><div class="hx"><small>Stories from the road</small><h1 class="ht">Slow travel,<br>written down.</h1></div><div class="gr"><article class="sc"><i class="art" style="--a:#ffd6a5;--b:#ff7a59"></i><b>Salt flats at noon</b><span>6 min read</span></article><article class="sc"><i class="art" style="--a:#a0c4ff;--b:#4f5bd5"></i><b>Night ferry north</b><span>9 min read</span></article><article class="sc"><i class="art" style="--a:#caffbf;--b:#3a9d5d"></i><b>The orchard year</b><span>12 min read</span></article></div><button class="go" data-go="1">Read the story &rarr;</button></section><section class="pg pb" data-i="1" aria-label="Story"><header class="nv"><b>Field Journal</b><span>Story</span></header><i class="hero" style="--a:#ffd6a5;--b:#ff7a59"></i><div class="bdy"><small>Essay &middot; 6 min read</small><h1 class="ht">Salt flats at noon</h1><p>The horizon dissolves first. By midday the ground and the sky are the same pale colour, and the only way to tell up from down is the small shadow under your boots.</p><p class="s2">We walked until the car was a single dark grain behind us, then sat and listened to nothing at all.</p></div><button class="go" data-go="0">&larr; Back to journal</button></section><div class="tt" aria-hidden="true"><b></b></div></main>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.stage{position:fixed;inset:0;overflow:hidden;background:var(--bg0,#0b0c10)}.pg{position:absolute;inset:0;padding:22px 28px;overflow:hidden;visibility:hidden}.pg.on{visibility:visible}.pa{background:#f6f1e8;color:#1f1a14}.pb{background:#12131a;color:#eef0f6}.nv{display:flex;justify-content:space-between;align-items:center;font-size:13px;letter-spacing:.02em}.nv b{font:700 16px Georgia,'Times New Roman',serif}.nv span{opacity:.6}.hx{margin:5vh 0 3vh}.hx small,.bdy small{font-size:11px;letter-spacing:.24em;text-transform:uppercase;opacity:.6}.ht{margin:8px 0 0;font:600 clamp(28px,6vw,54px)/1.02 Georgia,'Times New Roman',serif;letter-spacing:-.02em}.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.sc b{display:block;margin-top:8px;font-size:14px}.sc span{font-size:12px;opacity:.6}.art,.hero{display:block;border-radius:14px;background:radial-gradient(circle at 70% 30%,#fff9 0 8%,transparent 9%),linear-gradient(160deg,var(--a),var(--b))}.art{aspect-ratio:4/3}.hero{height:34vh;margin:16px 0 18px;border-radius:18px}.bdy p{max-width:62ch;font-size:15px;line-height:1.6;color:#b9bfd0;margin:10px 0 0}.go{position:absolute;right:28px;bottom:22px;border:0;border-radius:99px;padding:12px 20px;font-weight:600;background:#1f1a14;color:#f6f1e8}.pb .go{background:#eef0f6;color:#12131a}@media (max-width:560px){.gr{grid-template-columns:1fr 1fr}.gr .sc:nth-child(3){display:none}}.tt{position:absolute;inset:0;z-index:6;background:#1f1a14;color:#f6f1e8;display:grid;place-items:center;pointer-events:none;clip-path:inset(100% 0 0 0)}.tt b{font:600 clamp(48px,13vw,150px)/1 Georgia,'Times New Roman',serif;letter-spacing:-.04em;transform-origin:0 0;white-space:nowrap}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const P=$$('.pg'),stage=$('.stage');let cur=0,busy=false;
function show(i){P.forEach((p,k)=>{const on=k===i;p.classList.toggle('on',on);p.setAttribute('aria-hidden',!on);p.inert=!on})}
function A(el,k,o){return new Promise(r=>{const op=Object.assign({duration:600,easing:'cubic-bezier(.7,0,.2,1)',fill:'both'},o);const a=el.animate(k,op);let d=false;const f=()=>{if(!d){d=true;r(a)}};a.onfinish=f;setTimeout(f,op.duration+(op.delay||0)+120)})}
const wait=ms=>new Promise(r=>setTimeout(r,ms));const clean=(...e)=>e.forEach(el=>el&&el.getAnimations&&el.getAnimations().forEach(a=>a.cancel()));
async function go(i,ev){if(busy||i===cur)return;busy=true;const from=P[cur],to=P[i];const swap=()=>{show(i);cur=i};
 try{if(RM)swap();else await T(from,to,swap,ev)}finally{clean(from,to);busy=false}}
$$('[data-go]').forEach(b=>b.addEventListener('click',e=>go(+b.dataset.go,e)));show(0);
demo(()=>go(1-cur),3600);
const tt=$('.tt'),tb=$('.tt b');
async function T(from,to,swap){tb.textContent=to.dataset.i==='1'?'Salt flats':'Journal';
 await A(tt,[{clipPath:'inset(100% 0 0 0)'},{clipPath:'inset(0 0 0 0)'}],{duration:600});
 await A(tb,[{transform:'translateY(40%)',opacity:0},{transform:'none',opacity:1}],{duration:480,easing:'cubic-bezier(.2,.8,.2,1)'});
 swap();const h=$('.ht',to).getBoundingClientRect(),r=tb.getBoundingClientRect();const s=h.height/Math.max(1,r.height)*.9;
 await Promise.all([A(tb,[{transform:'none',opacity:1},{transform:`translate(${h.left-r.left}px,${h.top-r.top}px) scale(${s})`,opacity:0}],{duration:700}),A(tt,[{clipPath:'inset(0 0 0 0)'},{clipPath:'inset(0 0 100% 0)'}],{duration:700,delay:120})]);clean(tt,tb)}
</script>
```
