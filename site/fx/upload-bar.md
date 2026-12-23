# Upload Progress (Loaders)

> A determinate progress bar with a label and live percentage that eases forward and turns green when complete.

Source: https://promptium-jet.vercel.app/fx/upload-bar.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#upload-bar · Library: https://promptium-jet.vercel.app

Tags: loader, progress, js, determinate

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--c`: bar color
- `step()`: random demo increments; drive it from real progress
- `width`: track width

## Code

```html
<div class="u"><div class="row"><span id="lb">Uploading 3 files</span><b id="pc">0%</b></div><div class="tr"><i id="f"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.u{--c:#0a84ff;width:min(70vw,320px);font-size:14px}.row{display:flex;justify-content:space-between;margin-bottom:10px;color:#a1a1a6}.row b{color:#f5f5f7;font-weight:600;font-variant-numeric:tabular-nums;transition:color .4s}.tr{height:6px;border-radius:6px;background:#ffffff14;overflow:hidden}.tr i{display:block;height:100%;width:0;border-radius:inherit;background:linear-gradient(90deg,var(--c),#64d2ff);transition:width .5s cubic-bezier(.22,1,.36,1),background .4s}.u.done .tr i{background:#30d158}.u.done .row b{color:#30d158}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const f=document.getElementById('f'),pc=document.getElementById('pc'),lb=document.getElementById('lb'),u=document.querySelector('.u');let p=0;
function step(){if(p>=100){u.classList.add('done');lb.textContent='Upload complete';pc.textContent='100%';return setTimeout(reset,1800)}
 p=Math.min(100,p+Math.random()*14+3);f.style.width=p+'%';pc.textContent=Math.round(p)+'%';setTimeout(step,260+Math.random()*320)}
function reset(){p=0;u.classList.remove('done');lb.textContent='Uploading 3 files';f.style.transition='none';f.style.width='0';pc.textContent='0%';void f.offsetWidth;f.style.transition='';setTimeout(step,500)}
if(RM){f.style.width='64%';pc.textContent='64%'}else step();
</script>
```
