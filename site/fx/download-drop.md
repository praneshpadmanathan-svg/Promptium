# Download Drop (Buttons & Hover)

> The arrow dips and drops into the tray, the tray bounces, and a green checkmark draws itself in.

Source: https://promptium-jet.vercel.app/fx/download-drop.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#download-drop · Library: https://promptium-jet.vercel.app

Tags: css, icon, download, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `@keyframes dr`: arrow drop timing
- `#30d158`: checkmark color
- `1.3s`: whole sequence length

## Code

```html
<button class="fx dl"><svg viewBox="0 0 24 24"><g class="ar"><path d="M12 4v11"/><path d="M7 10.5l5 5 5-5"/></g><path class="tr" d="M4 15v3.5A1.5 1.5 0 0 0 5.5 20h13a1.5 1.5 0 0 0 1.5-1.5V15"/><path class="ok" d="M7.5 11.5l3 3 6-6"/></svg><span>Download</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.dl{color:#1d1d1f;background:#f5f5f7;display:inline-flex;align-items:center;gap:10px;padding:14px 24px 14px 18px}
.dl svg{width:22px;height:22px;fill:none;stroke:#1d1d1f;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;overflow:visible}.dl .ok{stroke:#30d158;stroke-dasharray:14;stroke-dashoffset:14}
.dl:hover .ar,.dl.demo .ar{animation:dr 1.3s cubic-bezier(.5,0,.2,1) forwards}.dl:hover .tr,.dl.demo .tr{animation:tb 1.3s forwards}.dl:hover .ok,.dl.demo .ok{animation:ck 1.3s forwards}
@keyframes dr{0%{transform:none}30%{transform:translateY(-3px)}55%,100%{transform:translateY(9px);opacity:0}}
@keyframes tb{0%,50%{transform:none}62%{transform:translateY(1.5px)}75%,100%{transform:none}}@keyframes ck{0%,60%{stroke-dashoffset:14}100%{stroke-dashoffset:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
