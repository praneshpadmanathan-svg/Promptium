# Orbiting Label (Cursor & Trails)

> A circular text badge orbits around a dot that follows the pointer, spinning faster while pressed.

Source: https://promptium-jet.vercel.app/fx/orbiting-label.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#orbiting-label · Library: https://promptium-jet.vercel.app

Tags: css, cursor, text, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `textPath text`: the repeated label
- `9s`: spin period
- `.14`: follow smoothing

## Code

```html
<div class="cr" aria-hidden="true"><svg viewBox="0 0 100 100"><defs><path id="op" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs><text><textPath href="#op" textLength="238" lengthAdjust="spacing">EXPLORE &#183; EXPLORE &#183; EXPLORE &#183; </textPath></text></svg><i></i></div><p class="hint">Move around</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
html,body{cursor:none}.hint{margin:0;color:#ffffff40;font-size:clamp(28px,6vw,64px);font-weight:700;letter-spacing:-.03em}
.cr{position:fixed;left:0;top:0;width:120px;height:120px;margin:-60px 0 0 -60px;pointer-events:none}
.cr svg{width:100%;height:100%;fill:#f5f5f7;font:600 9.5px -apple-system,BlinkMacSystemFont,system-ui,sans-serif;animation:r 9s linear infinite}
body.dn .cr svg{animation-duration:2.5s}
.cr i{position:absolute;left:50%;top:50%;width:8px;height:8px;margin:-4px;border-radius:50%;background:#0a84ff;transition:transform .3s cubic-bezier(.2,1.6,.4,1)}body.dn .cr i{transform:scale(2)}
@keyframes r{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const cr=document.querySelector('.cr');let cx=mx,cy=my;addEventListener('pointerdown',()=>document.body.classList.add('dn'));addEventListener('pointerup',()=>document.body.classList.remove('dn'));
(function l(t){pt(t);cx+=(mx-cx)*.14;cy+=(my-cy)*.14;cr.style.transform=`translate(${cx}px,${cy}px)`;requestAnimationFrame(l)})(0);
</script>
```
