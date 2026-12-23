# Diagonal Flip Card (Cards)

> A card that turns over around its diagonal axis instead of a flat edge, catching a moving band of light as it rotates, with a stats back face and keyboard or click control.

Source: https://promptium-jet.vercel.app/fx/card-diagonal-flip.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-diagonal-flip · Library: https://promptium-jet.vercel.app

Tags: card, flip, 3d, lighting, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotate3d(1,1,0,180deg)`: diagonal flip axis
- `900ms`: flip duration
- `sheen`: light band on .lt
- `2400 (ms)`: auto-demo flip interval

## Code

```html
<div class="sc"><button class="cd" id="cd" aria-pressed="false" aria-label="Flip card"><div class="fc fr"><small>Season 04</small><h3>Night<br>Market<br>Tour</h3><small>Tap to flip</small></div><div class="fc bk"><h4>Tour stats</h4><div class="g"><div><b>18</b><span>Cities</span></div><div><b>42k</b><span>Tickets</span></div><div><b>96%</b><span>Sold</span></div><div><b>4.8</b><span>Rating</span></div></div><small style="color:#9c93b8">Tap to flip back</small></div><i class="lt"></i></button><p class="hint">Click or press Enter</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 35%,#2a2140,#0c0a12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.sc{perspective:1000px}.cd{position:relative;width:min(74vw,280px);aspect-ratio:1;border:0;padding:0;background:none;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.5,0,.2,1)}.cd.f{transform:rotate3d(1,1,0,180deg)}.fc{position:absolute;inset:0;border-radius:28px;backface-visibility:hidden;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:24px;text-align:left}.fr{background:conic-gradient(from 210deg at 70% 30%,#ffcf70,#ff7e5f,#c2418f,#5b3aa6,#ffcf70);color:#fff}.fr::before{content:'';position:absolute;width:70%;aspect-ratio:1;right:-12%;top:-12%;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fff6,#fff0 60%)}.fr h3{position:relative;margin:0;font:800 38px/.95 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.05em}.fr small{position:relative;font-size:12px;letter-spacing:.2em;text-transform:uppercase;opacity:.85}.bk{transform:rotate3d(1,1,0,180deg);background:#15121f;color:#efe9ff;box-shadow:inset 0 0 0 1px #ffffff14}.bk h4{margin:0;font-size:15px;color:#bcaee6}.bk .g{display:grid;grid-template-columns:1fr 1fr;gap:10px}.bk .g div{padding:12px;border-radius:14px;background:#211c30}.bk b{display:block;font-size:22px}.bk span{font-size:11px;color:#9c93b8}.lt{position:absolute;inset:0;border-radius:28px;pointer-events:none;background:linear-gradient(135deg,transparent 35%,#ffffff55 50%,transparent 65%) 0 0/250% 250%;background-position:100% 100%;transition:background-position .9s cubic-bezier(.5,0,.2,1);mix-blend-mode:overlay}.cd.f .lt{background-position:0 0}.hint{margin-top:22px;text-align:center;color:#8f86ad;font-size:13px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const cd=$('#cd');if(RM)cd.style.transition='none';function flip(){const f=cd.classList.toggle('f');cd.setAttribute('aria-pressed',f)}cd.addEventListener('click',flip);demo(flip,2400);
</script>
```
