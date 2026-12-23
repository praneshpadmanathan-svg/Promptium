# Focus Lens (Cursor & Trails)

> A paragraph rests out of focus while a soft circular lens around the pointer brings the words into crisp view.

Source: https://promptium-jet.vercel.app/fx/focus-lens.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#focus-lens · Library: https://promptium-jet.vercel.app

Tags: css, cursor, blur, text

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `130px`: lens radius (also the ring size)
- `blur(5px)`: how out of focus the rest is
- `.14`: lens smoothing

## Code

```html
<div class="tx b" aria-hidden="true">Good interfaces get out of the way. They keep attention on what matters, reveal detail only when it helps, and stay quiet the rest of the time.</div><div class="tx s">Good interfaces get out of the way. They keep attention on what matters, reveal detail only when it helps, and stay quiet the rest of the time.</div><i class="ring" aria-hidden="true"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tx{position:fixed;inset:0;display:grid;place-items:center;padding:6vw 8vw;box-sizing:border-box;font-size:clamp(20px,3.8vw,42px);font-weight:600;line-height:1.3;letter-spacing:-.02em;text-align:center}
.b{filter:blur(5px);opacity:.35}.s{-webkit-mask:radial-gradient(circle 130px at var(--x,50%) var(--y,50%),#000 55%,transparent 100%);mask:radial-gradient(circle 130px at var(--x,50%) var(--y,50%),#000 55%,transparent 100%)}
.ring{position:fixed;left:0;top:0;width:260px;height:260px;margin:-130px;border-radius:50%;box-shadow:inset 0 0 0 1px #ffffff1f,0 0 60px #0a84ff14;pointer-events:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const s=document.querySelector('.s'),ring=document.querySelector('.ring');let cx=mx,cy=my;
(function l(t){pt(t);cx+=(mx-cx)*.14;cy+=(my-cy)*.14;s.style.setProperty('--x',cx+'px');s.style.setProperty('--y',cy+'px');ring.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(l)})(0);
</script>
```
