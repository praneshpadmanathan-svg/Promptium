# Connector Path Scroll (Scroll)

> A glowing path snakes down between alternating feature rows, drawing itself as you scroll and lighting each step's node as the line reaches it.

Source: https://promptium-jet.vercel.app/fx/connector-path-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#connector-path-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, svg, path, steps, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ROWS`: step titles, text and colours
- `W*.18`: how far the path swings between rows
- `innerHeight*.55`: where on screen the line's tip sits

## Code

```html
<header class="hd"><small>How it works</small><h1>Four steps to live</h1><span>Scroll &darr;</span></header><div class="cp" id="cp"><svg class="pa" id="pa" preserveAspectRatio="none"><path class="bg"/><path class="fg" pathLength="1"/></svg><div class="rw " style="--c:#818cf8"><i class="nd"></i><div class="cd"><em>Step 1</em><h2>Connect your repo</h2><p>Pick a repository and we detect the framework.</p></div></div><div class="rw r" style="--c:#22d3ee"><i class="nd"></i><div class="cd"><em>Step 2</em><h2>Preview every change</h2><p>Each pull request gets a live URL.</p></div></div><div class="rw " style="--c:#f472b6"><i class="nd"></i><div class="cd"><em>Step 3</em><h2>Ship with confidence</h2><p>Checks pass, traffic shifts gradually.</p></div></div><div class="rw r" style="--c:#4ade80"><i class="nd"></i><div class="cd"><em>Step 4</em><h2>Watch it run</h2><p>Logs, traces and alerts in one view.</p></div></div></div><footer class="ft">Live.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.cp{position:relative;padding:0 8vw}.pa{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}.pa path{fill:none;stroke-width:2}.pa .bg{stroke:#ffffff12}.pa .fg{stroke:#818cf8;stroke-dasharray:1;stroke-dashoffset:1;filter:drop-shadow(0 0 6px #818cf8)}.rw{position:relative;min-height:60vh;display:flex;align-items:center}.rw.r{justify-content:flex-end}.cd{width:min(40vw,360px);padding:24px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;opacity:.35;transform:translateY(20px);transition:opacity .5s,transform .6s cubic-bezier(.2,.8,.2,1)}.cd em{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-style:normal;color:var(--c)}.cd h2{margin:6px 0;font-size:clamp(20px,4vmin,32px);letter-spacing:-.04em}.cd p{margin:0;color:#9a9ab0}.nd{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px;border-radius:50%;background:#0e0e17;box-shadow:inset 0 0 0 2px #ffffff26;transition:.4s}.rw.on .nd{background:var(--c);box-shadow:0 0 0 5px color-mix(in srgb,var(--c) 25%,transparent),0 0 20px var(--c)}.rw.on .cd{opacity:1;transform:none;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 45%,transparent)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const cp=document.getElementById('cp'),sv=document.getElementById('pa'),bg=sv.querySelector('.bg'),fg=sv.querySelector('.fg'),Rw=[...document.querySelectorAll('.rw')];let len=1,ys=[];
function build(){const W=cp.offsetWidth,H=cp.offsetHeight;sv.setAttribute('viewBox',`0 0 ${W} ${H}`);const pts=Rw.map(r=>[W/2,r.offsetTop+r.offsetHeight/2]);let d=`M${W/2} 0`;let py=0;
 pts.forEach(([px,y],i)=>{const sw=(i%2?-1:1)*W*.18,my=(py+y)/2;d+=` C${W/2+sw} ${my} ${W/2+sw} ${my} ${px} ${y}`;py=y});d+=` L${W/2} ${H}`;bg.setAttribute('d',d);fg.setAttribute('d',d);ys=pts.map(p=>p[1]/H)}
function u(){const r=cp.getBoundingClientRect(),k=cl((innerHeight*.55-r.top)/r.height);fg.style.strokeDashoffset=(1-k).toFixed(4);Rw.forEach((w,i)=>w.classList.toggle('on',k>=ys[i]-.005))}
build();addEventListener('resize',build);addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
