# Stacking Tilt Cards (Scroll)

> Large feature cards pin and pile up as you scroll, each earlier card shrinking, tipping back in 3D and dimming as the next one slides over it.

Source: https://promptium-jet.vercel.app/fx/stacking-tilt-cards.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stacking-tilt-cards · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, cards, 3d, stack

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CARDS`: card titles, text and colours
- `12vh + i*18px`: sticky offset so the stack shows edges
- `.08 / 10deg / .45`: shrink, tilt and dimming of covered cards

## Code

```html
<header class="hd"><small>Workflow</small><h1>From idea to production</h1><span>Scroll &darr;</span></header><div class="sw"><div class="cw" style="--i:0"><article style="--c:#818cf8"><em>01</em><h2>Plan</h2><p>Write specs together with live comments.</p><div class="ui"><i></i><i></i><i></i></div></article></div><div class="cw" style="--i:1"><article style="--c:#22d3ee"><em>02</em><h2>Build</h2><p>Branch previews for every change.</p><div class="ui"><i></i><i></i><i></i></div></article></div><div class="cw" style="--i:2"><article style="--c:#f472b6"><em>03</em><h2>Review</h2><p>Visual diffs and approvals in one place.</p><div class="ui"><i></i><i></i><i></i></div></article></div><div class="cw" style="--i:3"><article style="--c:#4ade80"><em>04</em><h2>Ship</h2><p>One click to production, instant rollback.</p><div class="ui"><i></i><i></i><i></i></div></article></div></div><footer class="ft">Every step, one workspace.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.sw{padding:0 6vw 20vh;perspective:1200px}.cw{position:sticky;top:calc(12vh + var(--i)*18px);height:72vh;margin-bottom:12vh}.cw article{height:100%;box-sizing:border-box;padding:5vmin;border-radius:24px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 22%,#11111b),#0d0d15 60%);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 40%,transparent),0 -20px 60px #000a;display:grid;grid-template-rows:auto auto auto 1fr;gap:12px;transform-origin:50% 0;will-change:transform,filter}.cw em{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:var(--c);font-style:normal}.cw h2{margin:0;font-size:clamp(28px,7vmin,64px);letter-spacing:-.05em;line-height:1}.cw p{margin:0;color:#a0a0b5;max-width:36ch}.ui{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:12px;align-self:stretch}.ui i{border-radius:14px;background:#ffffff08;box-shadow:inset 0 0 0 1px #ffffff12}.ui i:first-child{grid-row:span 2;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 25%,transparent),#ffffff05)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const W=[...document.querySelectorAll('.cw')],A=W.map(w=>w.firstElementChild);
function u(){W.forEach((w,i)=>{const nx=W[i+1];let k=0;if(nx){const r=nx.getBoundingClientRect(),top=w.getBoundingClientRect().top;k=cl(1-(r.top-top)/(innerHeight*.8))}const depth=W.length-1-i;
 A[i].style.transform=`scale(${(1-k*.08).toFixed(4)}) rotateX(${(k*10).toFixed(2)}deg)`;A[i].style.filter=`brightness(${(1-k*.45).toFixed(3)})`})}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
