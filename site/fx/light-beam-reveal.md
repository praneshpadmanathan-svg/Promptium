# Light Beam Reveal (Text)

> A dark stage where a single theatre beam sweeps side to side, lighting only the part of the serif title it touches and leaving a warm pool on the floor.

Source: https://promptium-jet.vercel.app/fx/light-beam-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#light-beam-reveal · Library: https://promptium-jet.vercel.app

Tags: text, light, spotlight, js, theatre

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `26vmin 70vmin`: size of the lit area on the text
- `.36`: how far the beam travels
- `t/1900`: sweep speed

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@600&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="st" id="st"><i class="bm"></i><i class="pool"></i><h1>Revealed</h1><p>by a single beam of light</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#070707;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.st{position:fixed;inset:0;display:grid;place-content:center;text-align:center;--x:50vw;overflow:hidden}
h1{position:relative;margin:0;padding:0 .06em;font:600 19vmin/1.1 'Bodoni Moda',serif;background:radial-gradient(26vmin 70vmin at var(--hx,50%) 45%,#fff6e2,#d9bd85 38%,#221e1a 78%);-webkit-background-clip:text;background-clip:text;color:transparent}
p{position:relative;margin:1vmin 0 0;font:400 1.9vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#5e554b}
.bm{position:absolute;left:var(--x);top:-8%;width:64vmin;height:120%;transform:translateX(-50%);background:linear-gradient(#fff3d966,#fff3d914 70%,transparent);clip-path:polygon(47% 0,53% 0,100% 100%,0 100%);filter:blur(12px);mix-blend-mode:screen;pointer-events:none}
.pool{position:absolute;left:var(--x);bottom:4%;width:70vmin;height:12vmin;transform:translateX(-50%);background:radial-gradient(closest-side,#fff1d32a,transparent);pointer-events:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const st=document.getElementById('st'),h=st.querySelector('h1');
function set(x){st.style.setProperty('--x',x+'px');const r=h.getBoundingClientRect();h.style.setProperty('--hx',(x-r.left).toFixed(1)+'px')}
set(innerWidth/2);addEventListener('resize',()=>set(innerWidth/2));
if(!RM)(function f(t){set(innerWidth*(.5+Math.sin(t/1900)*.36));requestAnimationFrame(f)})(0);
</script>
```
