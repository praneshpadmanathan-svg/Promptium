# Hairline Progress (Loaders)

> An editorial loader: a single gold hairline crosses the screen with a serif percentage, quarter marks lighting as it passes and roman section labels beneath.

Source: https://promptium-jet.vercel.app/fx/hairline-progress.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hairline-progress · Library: https://promptium-jet.vercel.app

Tags: loader, progress, editorial, minimal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RUN`: time to complete in ms
- `curve()`: an uneven but always-forward progress curve
- `marks`: quarter positions that light up

## Code

```html
<div class="hp"><div class="rw"><small>Loading the collection</small><span id="pc">0</span></div><div class="ln"><b id="f"></b><i style="left:25%" data-v="25"></i><i style="left:50%" data-v="50"></i><i style="left:75%" data-v="75"></i><i style="left:100%" data-v="100"></i></div><div class="rw2"><span>I</span><span>II</span><span>III</span><span>IV</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.hp{width:min(72vw,620px);color:#efe6d4}.rw{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px}.rw small{font-size:10px;letter-spacing:.38em;text-transform:uppercase;color:#8d867a}.rw span{font:300 44px/1 Georgia,serif;font-variant-numeric:tabular-nums}.rw span::after{content:'%';font-size:.4em;color:#c9a96e;margin-left:4px}.ln{position:relative;height:1px;background:#ffffff22}.ln b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}.ln i{position:absolute;top:-4px;width:1px;height:9px;background:#ffffff33;transition:background .4s,box-shadow .4s}.ln i.on{background:#f1dca6;box-shadow:0 0 6px #f1dca6}.rw2{display:grid;grid-template-columns:repeat(4,1fr);margin-top:12px;font:italic 13px Georgia,serif;color:#8d867a}.rw2 span{text-align:right}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const f=document.getElementById('f'),pc=document.getElementById('pc'),M=[...document.querySelectorAll('.ln i')],RUN=4200,T=RUN+1500;
const curve=p=>{const s=p*p*(3-2*p);return Math.min(1,s+.035*Math.sin(p*Math.PI*4)*(1-p))};
(function l(t){const q=t%T,p=q<RUN?Math.max(0,curve(q/RUN)):q<RUN+900?1:1-(q-RUN-900)/600,v=Math.max(0,p)*100;f.style.transform=`scaleX(${(v/100).toFixed(4)})`;pc.textContent=Math.round(v);M.forEach(m=>m.classList.toggle('on',v>=+m.dataset.v-.5));requestAnimationFrame(l)})(0);
</script>
```
