# Bell Ring (Buttons & Hover)

> A notification bell that swings with a decaying wobble, its clapper trailing, as a red dot pops in.

Source: https://promptium-jet.vercel.app/fx/bell-ring.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bell-ring · Library: https://promptium-jet.vercel.app

Tags: css, icon, notification, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `@keyframes ring`: swing angles and decay
- `transform-origin 12px 4px`: pivot at the bell's top
- `#ff453a`: badge color

## Code

```html
<button class="fx bl" aria-label="Notifications"><svg viewBox="0 0 24 24"><g class="bd"><path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path class="cl" d="M10 20.5a2 2 0 0 0 4 0"/></g></svg><i></i></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.bl{width:64px;height:64px;padding:0;border-radius:20px;background:#1c1c1e;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14}
.bl svg{width:30px;height:30px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round;stroke-linecap:round;overflow:visible}
.bl .bd,.bl .cl{transform-origin:12px 4px}
.bl:hover .bd,.bl.demo .bd{animation:ring 1.1s cubic-bezier(.36,.07,.19,.97)}.bl:hover .cl,.bl.demo .cl{animation:clap 1.1s cubic-bezier(.36,.07,.19,.97)}
@keyframes ring{10%{transform:rotate(14deg)}20%{transform:rotate(-12deg)}30%{transform:rotate(10deg)}40%{transform:rotate(-7deg)}50%{transform:rotate(4deg)}60%{transform:rotate(-2deg)}70%,100%{transform:none}}
@keyframes clap{10%{transform:translateX(-1.6px)}20%{transform:translateX(1.6px)}30%{transform:translateX(-1.2px)}40%{transform:translateX(1px)}55%,100%{transform:none}}
.bl i{position:absolute;top:15px;right:17px;width:10px;height:10px;border-radius:50%;background:#ff453a;box-shadow:0 0 0 2.5px #1c1c1e;transform:scale(0);transition:transform .45s cubic-bezier(.2,1.6,.4,1) .15s}
.bl:hover i,.bl.demo i{transform:scale(1)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
