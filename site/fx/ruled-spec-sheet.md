# Ruled Spec Sheet (Scroll)

> A watch's technical sheet assembles as you scroll: each gold rule draws across, its label slides in and its figure counts up to the exact value.

Source: https://promptium-jet.vercel.app/fx/ruled-spec-sheet.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ruled-spec-sheet · Library: https://promptium-jet.vercel.app

Tags: scroll, counter, data, watchmaking

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SPEC`: label, value, decimals and unit per row
- `1400 (ms)`: count-up duration
- `threshold`: how much of a row must show before it draws

## Code

```html
<header class="hd"><small>Calibre 7.21</small><h1>Technical sheet</h1><span>Scroll</span></header><section class="sh"><dl><div class="rw"><dt>Diameter</dt><dd data-v="39.5" data-d="1">0</dd><span class="un">mm</span></div><div class="rw"><dt>Thickness</dt><dd data-v="8.9" data-d="1">0</dd><span class="un">mm</span></div><div class="rw"><dt>Components</dt><dd data-v="212" data-d="0">0</dd><span class="un"></span></div><div class="rw"><dt>Jewels</dt><dd data-v="31" data-d="0">0</dd><span class="un"></span></div><div class="rw"><dt>Power reserve</dt><dd data-v="72" data-d="0">0</dd><span class="un">h</span></div><div class="rw"><dt>Frequency</dt><dd data-v="28800" data-d="0">0</dd><span class="un">vph</span></div><div class="rw"><dt>Water resistance</dt><dd data-v="50" data-d="0">0</dd><span class="un">m</span></div><div class="rw"><dt>Hand finishing</dt><dd data-v="140" data-d="0">0</dd><span class="un">hrs</span></div></dl></section><footer class="ft">Specifications subject to the watchmaker's patience.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.sh{width:min(84vw,720px);margin:0 auto}.sh dl{margin:0}.rw{position:relative;display:grid;grid-template-columns:1fr auto 3.4em;align-items:baseline;gap:14px;padding:3vh 0}.rw::after{content:'';position:absolute;left:0;right:0;bottom:0;height:1px;background:#c9a96e77;transform:scaleX(0);transform-origin:left;transition:transform 1.2s cubic-bezier(.2,.8,.2,1)}.rw dt{font-size:12px;letter-spacing:.25em;text-transform:uppercase;color:#a99f8c;opacity:0;transform:translateX(-14px);transition:opacity .8s .2s,transform .8s .2s cubic-bezier(.2,.8,.2,1)}.rw dd{margin:0;font:400 clamp(26px,5vmin,48px)/1 Georgia,Times New Roman,serif;font-variant-numeric:tabular-nums}.un{font-size:12px;color:#c9a96e}.rw.in::after{transform:none}.rw.in dt{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const fm=(v,d)=>v.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const io=new IntersectionObserver(es=>es.forEach(e=>{const r=e.target,dd=r.querySelector('dd'),v=+dd.dataset.v,d=+dd.dataset.d;r.classList.toggle('in',e.isIntersecting);cancelAnimationFrame(r._f);
 if(e.isIntersecting){const t0=performance.now();const st=t=>{const p=Math.min(1,(t-t0)/1400),q=1-Math.pow(1-p,4);dd.textContent=fm(v*q,d);if(p<1)r._f=requestAnimationFrame(st)};r._f=requestAnimationFrame(st)}else dd.textContent=fm(0,d)}),{threshold:.6});
document.querySelectorAll('.rw').forEach(r=>io.observe(r));let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
