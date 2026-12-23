# Paper Plane Send (Buttons & Hover)

> The plane icon takes off and loops back in from the left while the label rolls from Send to Sent.

Source: https://promptium-jet.vercel.app/fx/paper-plane-send.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#paper-plane-send · Library: https://promptium-jet.vercel.app

Tags: css, icon, send, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `@keyframes fly`: the flight path
- `label words`: the two <b> elements
- `#0a84ff`: button color

## Code

```html
<button class="fx pp"><span class="ic"><svg viewBox="0 0 24 24"><path d="M21 3L3 10.5l7 2.5 2.5 7z"/><path d="M21 3L10 13"/></svg></span><span class="lb"><b>Send</b><b>Sent</b></span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.pp{color:#fff;background:#0a84ff;display:inline-flex;align-items:center;gap:10px;padding:14px 26px 14px 20px;overflow:hidden}
.pp .ic{display:block;width:20px;height:20px}.pp svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.pp .lb{display:grid;height:20px;overflow:hidden}.pp .lb b{grid-area:1/1;line-height:20px;transition:transform .45s cubic-bezier(.7,0,.2,1)}.pp .lb b+b{transform:translateY(100%)}
.pp:hover .lb b,.pp.demo .lb b{transform:translateY(-100%)}.pp:hover .lb b+b,.pp.demo .lb b+b{transform:none}
.pp:hover .ic,.pp.demo .ic{animation:fly 1.3s cubic-bezier(.5,0,.3,1) forwards}
@keyframes fly{0%{transform:none}15%{transform:translate(-3px,3px) rotate(-8deg)}50%{transform:translate(60px,-40px) rotate(-12deg) scale(.6);opacity:0}51%{transform:translate(-40px,30px) scale(.6);opacity:0}100%{transform:none;opacity:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
