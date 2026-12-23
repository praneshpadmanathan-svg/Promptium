# Swatch Picker (Buttons & Hover)

> Color swatches that spring up with an offset ring when chosen while a preview card melts into the new color.

Source: https://promptium-jet.vercel.app/fx/swatch-picker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#swatch-picker · Library: https://promptium-jet.vercel.app

Tags: css, color, picker, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `swatch list`: --c on each button
- `0 0 0 3px / 5px`: ring gap and ring width
- `transition .6s`: how fast the preview changes

## Code

```html
<div class="sp"><div class="pv"><b>Accent</b><span>#0A84FF</span></div><div class="sw"><button style="--c:#0a84ff" aria-label="Color #0a84ff"></button><button style="--c:#5e5ce6" aria-label="Color #5e5ce6"></button><button style="--c:#bf5af2" aria-label="Color #bf5af2"></button><button style="--c:#ff375f" aria-label="Color #ff375f"></button><button style="--c:#ff9f0a" aria-label="Color #ff9f0a"></button><button style="--c:#30d158" aria-label="Color #30d158"></button></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sp{display:grid;gap:22px;justify-items:center}
.pv{width:min(80vw,300px);height:min(150px,40vh);box-sizing:border-box;padding:18px;border-radius:22px;display:flex;flex-direction:column;justify-content:flex-end;color:#fff;background:var(--c,#0a84ff);box-shadow:0 20px 50px color-mix(in srgb,var(--c,#0a84ff) 40%,transparent);transition:background .6s cubic-bezier(.2,.8,.2,1),box-shadow .6s}
.pv b{font-size:20px}.pv span{font-size:13px;opacity:.85;letter-spacing:.04em;font-variant-numeric:tabular-nums}
.sw{display:flex;gap:12px}.sw button{all:unset;cursor:pointer;width:30px;height:30px;border-radius:50%;background:var(--c);box-shadow:0 0 0 0 #0b0b0d,0 0 0 0 var(--c);transition:transform .4s cubic-bezier(.2,1.6,.4,1),box-shadow .3s}
.sw button:hover{transform:scale(1.12)}.sw button.on{transform:scale(1.08);box-shadow:0 0 0 3px #0b0b0d,0 0 0 5px var(--c)}.sw button:focus-visible{outline:2px solid #fff;outline-offset:6px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const bs=[...document.querySelectorAll('.sw button')],pv=document.querySelector('.pv'),hx=pv.querySelector('span');let k=0;
function sel(i){k=i;const c=bs[i].style.getPropertyValue('--c');bs.forEach((b,j)=>b.classList.toggle('on',j===i));pv.style.setProperty('--c',c);hx.textContent=c.toUpperCase()}
bs.forEach((b,i)=>b.addEventListener('click',()=>sel(i)));sel(0);const it=setInterval(()=>sel((k+1)%bs.length),1300);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
