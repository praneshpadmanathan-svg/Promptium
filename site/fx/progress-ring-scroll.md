# Progress Ring (Scroll)

> A frosted ring in the corner fills with the reading progress of the page and shows the percentage inside.

Source: https://promptium-jet.vercel.app/fx/progress-ring-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#progress-ring-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, progress, svg, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ring position`: right/bottom of .ring
- `stroke colors`: #0a84ff in progress, #30d158 done
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="ring" id="ring"><svg viewBox="0 0 48 48"><circle class="t" cx="24" cy="24" r="20"/><circle class="p" id="pr" cx="24" cy="24" r="20" pathLength="100"/></svg><span id="pt">0%</span></div><article><h1>Field notes</h1><p>The path starts at the edge of the field and runs beside a low stone wall. A pair of herons stands still in the shallow water, waiting for something only they can see.</p><p>Morning fog sits in the hollows and lifts slowly as the light comes up. Further on, the trees close in and the sounds of the road fade away.</p><p>A pair of herons stands still in the shallow water, waiting for something only they can see. The bench at the top of the hill looks out over three villages and a winding river.</p><p>Further on, the trees close in and the sounds of the road fade away. Coming back takes half as long, as it always does on a familiar walk.</p><p>The bench at the top of the hill looks out over three villages and a winding river. The path starts at the edge of the field and runs beside a low stone wall.</p><p>Coming back takes half as long, as it always does on a familiar walk. Morning fog sits in the hollows and lifts slowly as the light comes up.</p><p>The path starts at the edge of the field and runs beside a low stone wall. A pair of herons stands still in the shallow water, waiting for something only they can see.</p><p>Morning fog sits in the hollows and lifts slowly as the light comes up. Further on, the trees close in and the sounds of the road fade away.</p><p>A pair of herons stands still in the shallow water, waiting for something only they can see. The bench at the top of the hill looks out over three villages and a winding river.</p><p>Further on, the trees close in and the sounds of the road fade away. Coming back takes half as long, as it always does on a familiar walk.</p></article>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#fbfbfd;color:#3a3a3c}article{max-width:640px;margin:0 auto;padding:10vh 8vw 20vh;font-size:18px;line-height:1.7}h1{font-size:44px;letter-spacing:-.04em;color:#1d1d1f}.ring{position:fixed;right:20px;bottom:20px;width:64px;height:64px;display:grid;place-items:center;border-radius:50%;background:#ffffffd9;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 6px 24px #0000001f}.ring svg{position:absolute;inset:6px;transform:rotate(-90deg)}.ring circle{fill:none;stroke-width:3.5}.t{stroke:#e5e5ea}.p{stroke:#0a84ff;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke .4s}.ring span{font:600 13px -apple-system,system-ui,sans-serif;color:#1d1d1f;font-variant-numeric:tabular-nums}.ring.done .p{stroke:#30d158}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const pr=document.getElementById('pr'),pt=document.getElementById('pt'),ring=document.getElementById('ring');function u(){const k=cl(scrollY/(document.documentElement.scrollHeight-innerHeight||1));pr.style.strokeDashoffset=(100-k*100).toFixed(2);pr.style.opacity=k<.005?0:1;pt.textContent=Math.round(k*100)+'%';ring.classList.toggle('done',k>.995)}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
