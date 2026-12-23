# Flip Clock (3D)

> A split-flap style clock showing the time, flipping each second.

Source: https://promptium-jet.vercel.app/fx/flip-numbers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#flip-numbers · Library: https://promptium-jet.vercel.app

Tags: 3d, css, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `perspective`: depth of the 3D camera
- `rotation speed`: animation duration
- `colors`: hex values

## Code

```html
<div class="clk" id="k"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#1c1c1e;display:grid;place-items:center;font-family:-apple-system,system-ui,sans-serif}.clk{display:flex;gap:8px}.cl{width:12vmin;height:17vmin;border-radius:10px;background:linear-gradient(#2c2c2e 50%,#262628 50%);color:#f5f5f7;font-size:12vmin;font-weight:700;display:grid;place-items:center;position:relative;box-shadow:0 8px 20px #0006;font-variant-numeric:tabular-nums}.cl::after{content:'';position:absolute;left:0;right:0;top:50%;height:2px;background:#1c1c1e}.cl.f{animation:f .45s}.sep{color:#636366;font-size:10vmin;align-self:center}@keyframes f{50%{transform:perspective(400px) rotateX(-90deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const k=document.getElementById('k');let prev='';function tick(){const n=new Date(),s=[n.getHours(),n.getMinutes(),n.getSeconds()].map(v=>String(v).padStart(2,'0')).join(':');k.innerHTML=[...s].map((ch,i)=>ch===':'?'<span class=sep>:</span>':`<div class="cl ${prev[i]!==ch?'f':''}">${ch}</div>`).join('');prev=s}tick();setInterval(tick,1000);
</script>
```
