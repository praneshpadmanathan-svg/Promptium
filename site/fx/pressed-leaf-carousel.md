# Pressed Leaf Carousel (3D)

> Eight herbarium cards with pressed leaf illustrations stand in a ring and turn slowly in 3D like a museum display; the pointer tilts the ring and changes its speed.

Source: https://promptium-jet.vercel.app/fx/pressed-leaf-carousel.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pressed-leaf-carousel · Library: https://promptium-jet.vercel.app

Tags: css, 3d, carousel, botanical, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateZ(var(--rad))`: ring radius
- `LEAFSVG`: the leaf drawings
- `speed`: base rotation speed in degrees per second

## Code

```html
<div class="fl"></div><div class="rg" id="rg"><figure style="--i:0"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 8 C 62 18, 70 22, 66 32 C 78 30, 82 42, 70 48 C 82 52, 80 66, 66 64 C 72 76, 62 84, 54 78 L 52 96 L 48 96 L 46 78 C 38 84, 28 76, 34 64 C 20 66, 18 52, 30 48 C 18 42, 22 30, 34 32 C 30 22, 38 18, 50 8Z" fill="#7a5a2e" fill-opacity="0.85" stroke="#7a5a2e" stroke-width="1" stroke-linecap="round"/></svg><figcaption><b>Quercus</b><small>Plate 01</small></figcaption></figure><figure style="--i:1"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 L 50 58 C 34 58, 14 42, 10 22 C 30 14, 42 26, 48 18 C 50 26, 52 26, 54 18 C 60 26, 72 14, 90 22 C 86 42, 66 58, 50 58" fill="#c9a23a" fill-opacity="0.85" stroke="#c9a23a" stroke-width="1" stroke-linecap="round"/></svg><figcaption><b>Ginkgo</b><small>Plate 02</small></figcaption></figure><figure style="--i:2"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 L50 8 M50 90 q -22 -6 -30.0 -16 M50 90 q 22 -6 30.0 -16 M50 81 q -20 -6 -27.5 -16 M50 81 q 20 -6 27.5 -16 M50 72 q -18 -6 -25.0 -16 M50 72 q 18 -6 25.0 -16 M50 63 q -16 -6 -22.5 -16 M50 63 q 16 -6 22.5 -16 M50 54 q -14 -6 -20.0 -16 M50 54 q 14 -6 20.0 -16 M50 45 q -12 -6 -17.5 -16 M50 45 q 12 -6 17.5 -16 M50 36 q -10 -6 -15.0 -16 M50 36 q 10 -6 15.0 -16 M50 27 q -8 -6 -12.5 -16 M50 27 q 8 -6 12.5 -16 M50 18 q -6 -6 -10.0 -16 M50 18 q 6 -6 10.0 -16" fill="#4f7a3a" fill-opacity="0" stroke="#4f7a3a" stroke-width="2.2" stroke-linecap="round"/></svg><figcaption><b>Filix</b><small>Plate 03</small></figcaption></figure><figure style="--i:3"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 L50 70 L28 78 L32 66 L12 54 L24 50 L18 32 L34 38 L38 20 L46 30 L50 6 L54 30 L62 20 L66 38 L82 32 L76 50 L88 54 L68 66 L72 78 L50 70" fill="#b8432a" fill-opacity="0.85" stroke="#b8432a" stroke-width="1" stroke-linecap="round"/></svg><figcaption><b>Acer</b><small>Plate 04</small></figcaption></figure><figure style="--i:4"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 C 48 70, 52 40, 50 8 M50 84 c 6 -2, 20 -4, 22 -12 c -4 6, -16 10, -22 12 M50 66 c -6 -2, -20 -4, -22 -12 c 4 6, 16 10, 22 12 M50 48 c 6 -2, 20 -4, 22 -12 c -4 6, -16 10, -22 12 M50 30 c -6 -2, -20 -4, -22 -12 c 4 6, 16 10, 22 12" fill="#6f8f86" fill-opacity="0" stroke="#6f8f86" stroke-width="2.2" stroke-linecap="round"/></svg><figcaption><b>Eucalyptus</b><small>Plate 05</small></figcaption></figure><figure style="--i:5"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 C 50 60, 50 30, 50 6 M50 30 C 30 40, 24 60, 26 80 M50 30 C 70 40, 76 60, 74 80 M50 50 C 40 56, 36 70, 38 86 M50 50 C 60 56, 64 70, 62 86" fill="#7c9a4a" fill-opacity="0" stroke="#7c9a4a" stroke-width="2.2" stroke-linecap="round"/></svg><figcaption><b>Salix</b><small>Plate 06</small></figcaption></figure><figure style="--i:6"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 92 C 20 70, 8 50, 18 30 C 26 14, 44 16, 50 30 C 56 16, 74 14, 82 30 C 92 50, 80 70, 50 92Z M50 92 L50 30" fill="#8aa04a" fill-opacity="0.85" stroke="#8aa04a" stroke-width="1" stroke-linecap="round"/></svg><figcaption><b>Tilia</b><small>Plate 07</small></figcaption></figure><figure style="--i:7"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 96 L50 80 C 30 82, 14 70, 18 54 C 8 46, 12 30, 26 30 C 26 16, 42 10, 50 18 C 58 10, 74 16, 74 30 C 88 30, 92 46, 82 54 C 86 70, 70 82, 50 80" fill="#3f6b5a" fill-opacity="0.85" stroke="#3f6b5a" stroke-width="1" stroke-linecap="round"/></svg><figcaption><b>Ficus</b><small>Plate 08</small></figcaption></figure></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(circle at 50% 30%,#3d4a3a,#1a2119);display:grid;place-items:center;perspective:1300px;font-family:Georgia,serif}.rg{--rad:min(42vmin,300px);position:relative;width:min(20vmin,150px);aspect-ratio:3/4;transform-style:preserve-3d;transform:rotateX(var(--rx,-8deg)) rotateY(var(--ry,0deg))}figure{position:absolute;inset:0;margin:0;display:grid;grid-template-rows:1fr auto;padding:9%;box-sizing:border-box;background:#f3ecdd;border-radius:3px;box-shadow:0 18px 30px #0006;transform:rotateY(calc(var(--i)*45deg)) translateZ(var(--rad));backface-visibility:hidden}figure::after{content:'';position:absolute;inset:5%;border:1px solid #c9b99a}svg{width:100%;height:100%}figcaption{display:flex;justify-content:space-between;align-items:baseline;font-size:min(1.8vmin,12px);color:#4a3f2e}figcaption b{font-style:italic;font-weight:400}small{font-size:.8em;letter-spacing:.12em;text-transform:uppercase;opacity:.6}.fl{position:fixed;left:0;right:0;bottom:12%;height:18%;background:radial-gradient(ellipse at 50% 0,#0007,transparent 70%);pointer-events:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const r=document.getElementById('rg');let a=0,v=12,tv=12,rx=-8,auto=true,last=performance.now();addEventListener('pointermove',e=>{auto=false;const u=e.clientX/innerWidth-.5;tv=12+u*60;rx=-8-(e.clientY/innerHeight-.5)*14});
function l(t){const dt=Math.min(.05,(t-last)/1000);last=t;if(auto){tv=12+Math.sin(t/3000)*20;rx=-8+Math.sin(t/2700)*5}v+=(tv-v)*.05;a+=v*dt;r.style.setProperty('--ry',a.toFixed(2)+'deg');r.style.setProperty('--rx',rx.toFixed(2)+'deg');requestAnimationFrame(l)}
r.style.setProperty('--ry','-20deg');if(!RM)requestAnimationFrame(l);
</script>
```
