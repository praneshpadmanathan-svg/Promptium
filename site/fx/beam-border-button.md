# Beam Border Button (Buttons & Hover)

> A dark CTA whose hairline border carries two short comet beams racing around it, speeding up and blooming when hovered.

Source: https://promptium-jet.vercel.app/fx/beam-border-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#beam-border-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, ui, button

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `conic-gradient stops`: beam lengths (the 88-92deg and 268-272deg bands)
- `3.2s / 1.4s`: beam speed at rest and on hover
- `padding:1px`: border thickness

## Code

```html
<a class="bb" href="#"><span>Start building</span><i>&rarr;</i></a>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.bb{position:relative;display:inline-flex;align-items:center;gap:10px;padding:16px 26px;border-radius:12px;background:#0d0d16;color:#fff;text-decoration:none;font:600 16px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;isolation:isolate;transition:transform .3s}.bb::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:conic-gradient(from var(--a),transparent 0 70deg,#a5b4fc 88deg,#fff 90deg,transparent 92deg 250deg,#67e8f9 268deg,#fff 270deg,transparent 272deg),#ffffff1f;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:sp 3.2s linear infinite;z-index:-1}.bb::after{content:'';position:absolute;inset:-14px;border-radius:24px;background:conic-gradient(from var(--a),transparent 0 70deg,#818cf8 90deg,transparent 110deg 250deg,#22d3ee 270deg,transparent 290deg);filter:blur(18px);opacity:.25;z-index:-2;animation:sp 3.2s linear infinite;transition:opacity .3s}.bb i{font-style:normal;transition:transform .3s}.bb:hover,.bb.demo{transform:translateY(-1px)}.bb:hover::before,.bb.demo::before,.bb:hover::after,.bb.demo::after{animation-duration:1.4s}.bb:hover::after,.bb.demo::after{opacity:.7}.bb:hover i,.bb.demo i{transform:translateX(4px)}@keyframes sp{to{--a:360deg}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
(()=>{const els=document.querySelectorAll('.bb');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1800);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
