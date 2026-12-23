# Trash Lid (Buttons & Hover)

> The bin's lid tips open, a sheet drops inside, and the lid settles shut again.

Source: https://promptium-jet.vercel.app/fx/trash-lid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#trash-lid · Library: https://promptium-jet.vercel.app

Tags: css, icon, delete, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotate(28deg)`: how far the lid opens
- `transform-origin 20px 7px`: lid hinge
- `#ff453a`: sheet and hover tint

## Code

```html
<button class="fx tsh" aria-label="Delete"><svg viewBox="0 0 24 24"><rect class="pp" x="9.5" y="-6" width="5" height="6" rx="1"/><g class="lid"><path d="M4 7h16"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/></g><path d="M6 7l1 13a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1l1-13"/><path d="M10 11v6M14 11v6"/></svg></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.tsh{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14;transition:background .3s}.tsh:hover,.tsh.demo{background:#ff453a1f}
.tsh svg{width:30px;height:30px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.tsh .lid{transform-origin:20px 7px}.tsh .pp{fill:#ff453a;stroke:none;opacity:0}
.tsh:hover .lid,.tsh.demo .lid{animation:ld 1.3s cubic-bezier(.4,0,.2,1)}.tsh:hover .pp,.tsh.demo .pp{animation:fa 1.3s cubic-bezier(.5,0,.6,1)}
@keyframes ld{0%{transform:none}25%,60%{transform:translateY(-2px) rotate(28deg)}75%{transform:rotate(-4deg)}85%,100%{transform:none}}
@keyframes fa{0%,15%{transform:none;opacity:0}25%{opacity:1}60%{transform:translateY(16px);opacity:1}70%,100%{transform:translateY(18px);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
