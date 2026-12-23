# Focus Halo (Buttons & Hover)

> A search field whose focus ring blooms in from slightly outside, with a soft blue glow.

Source: https://promptium-jet.vercel.app/fx/focus-halo.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#focus-halo · Library: https://promptium-jet.vercel.app

Tags: css, form, input, focus

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `box-shadow on ::after`: ring width and glow
- `scale(1.08)`: how far outside the ring starts
- `transition`: bloom timing

## Code

```html
<label class="fr"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input placeholder="Search"></label>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fr{position:relative;display:flex;align-items:center;gap:10px;width:min(80vw,340px);padding:0 16px;box-sizing:border-box;border-radius:14px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14}
.fr svg{flex:none;width:18px;height:18px;fill:none;stroke:#8e8e93;stroke-width:2;stroke-linecap:round;transition:stroke .3s}
.fr input{all:unset;flex:1;padding:15px 0;font-size:17px;color:#f5f5f7}.fr input::placeholder{color:#8e8e93}
.fr::after{content:'';position:absolute;inset:-5px;border-radius:19px;box-shadow:0 0 0 3px #0a84ff,0 0 28px 2px #0a84ff55;opacity:0;transform:scale(1.08);transition:opacity .3s,transform .5s cubic-bezier(.2,.8,.2,1);pointer-events:none}
.fr:focus-within::after,.fr.demo::after{opacity:1;transform:none}.fr:focus-within svg,.fr.demo svg{stroke:#0a84ff}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
(()=>{const els=document.querySelectorAll('.fr');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1500);addEventListener('pointerdown',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
