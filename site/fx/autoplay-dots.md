# Autoplay Dots (Buttons & Hover)

> Carousel indicators where the active dot stretches into a pill that fills up as the slide plays.

Source: https://promptium-jet.vercel.app/fx/autoplay-dots.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#autoplay-dots · Library: https://promptium-jet.vercel.app

Tags: css, carousel, pagination, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `2600 (ms)`: slide duration; keep it equal to the fill animation
- `width:32px`: length of the active pill
- `slide gradients`: --a / --b on each slide

## Code

```html
<div class="w"><div class="sl"><div class="row"><b style="--a:#5e5ce6;--b:#0a84ff"></b><b style="--a:#ff375f;--b:#ff9f0a"></b><b style="--a:#30d158;--b:#64d2ff"></b><b style="--a:#bf5af2;--b:#ff375f"></b></div></div><div class="dots"><i></i><i></i><i></i><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{display:grid;gap:22px;justify-items:center}
.sl{width:min(80vw,380px,110vh);aspect-ratio:16/10;border-radius:22px;overflow:hidden;box-shadow:0 20px 50px #0006}
.row{display:flex;height:100%;transition:transform .8s cubic-bezier(.7,0,.2,1)}.row b{flex:none;width:100%;height:100%;background:linear-gradient(135deg,var(--a),var(--b))}
.dots{display:flex;gap:8px}.dots i{position:relative;width:8px;height:8px;border-radius:4px;background:#ffffff40;overflow:hidden;cursor:pointer;transition:width .5s cubic-bezier(.2,.8,.2,1)}
.dots i.on{width:32px}.dots i.on::after{content:'';position:absolute;inset:0;border-radius:inherit;background:#fff;transform-origin:left;animation:f 2.6s linear forwards}@keyframes f{from{transform:scaleX(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const ds=[...document.querySelectorAll('.dots i')],row=document.querySelector('.row');let k=0,tm;
function go(i){k=i;row.style.transform=`translateX(${-i*100}%)`;ds.forEach((d,j)=>d.classList.toggle('on',j===i));clearTimeout(tm);tm=setTimeout(()=>go((k+1)%ds.length),2600)}
ds.forEach((d,i)=>d.addEventListener('click',()=>go(i)));go(0);
</script>
```
