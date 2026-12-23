# Lookbook Volume (3D)

> A cloth-bound lookbook with gilt title, striped page edges and marbled endpapers turns in 3D, pausing at the front to lift its cover and show the first page.

Source: https://promptium-jet.vercel.app/fx/lookbook-volume.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#lookbook-volume · Library: https://promptium-jet.vercel.app

Tags: css, 3d, book, fashion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `200 x 270 x 40`: cover size and thickness (keep face offsets in step)
- `tn / op keyframes`: turn and cover-lift timing
- `cover colors`: cloth, foil and endpaper

## Code

```html
<div class="sc"><div class="bk"><div class="cv"><i class="out"><small>Volume II</small><b>Lookbook</b><span>Autumn · Winter</span></i><i class="inn"></i></div><i class="pg"><small>Contents</small><span>I. Wool</span><span>II. Silk</span><span>III. Light</span></i><i class="back"></i><i class="spn"><b>LOOKBOOK · II</b></i><i class="edge"></i><i class="tp"></i><i class="bt"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#2a2622,#0b0a09 70%);color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1300px;transform:scale(var(--k,1))}.bk{position:relative;width:200px;height:270px;transform-style:preserve-3d;animation:tn 16s cubic-bezier(.45,0,.55,1) infinite}.bk>*{position:absolute;box-sizing:border-box}
.cv{inset:0;transform-style:preserve-3d;transform-origin:0 50%;transform:translateZ(20px);animation:op 16s cubic-bezier(.65,0,.35,1) infinite}.cv i{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.out{background:repeating-linear-gradient(45deg,#ffffff06 0 2px,#0000 2px 5px),#0c1a33;box-shadow:inset 0 0 0 10px #0c1a33,inset 0 0 0 11px #c9a96e;display:grid;place-content:center;justify-items:center;gap:8px;color:#e2c58f;text-align:center}.out small{font:500 8px system-ui;letter-spacing:.35em;text-transform:uppercase}.out b{font:italic 400 30px/1 Georgia,serif}.out span{font:400 9px Georgia,serif;letter-spacing:.2em}
.inn{transform:rotateY(180deg);background:radial-gradient(circle at 30% 30%,#c9b6d8,#0000 40%),radial-gradient(circle at 70% 70%,#d7c3a2,#0000 45%),linear-gradient(120deg,#8a7aa6,#e9dcc7 40%,#a89ac0 70%,#e2d1b2)}
.pg{left:4px;top:4px;width:194px;height:262px;transform:translateZ(19px);background:#f8f4ec;display:grid;align-content:center;gap:8px;padding:0 28px;color:#2a2016;font:400 11px Georgia,serif}.pg small{font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#8a6a32;margin-bottom:6px}
.back{inset:0;transform:rotateY(180deg) translateZ(20px);background:#0c1a33}.spn{left:-20px;top:0;width:40px;height:270px;transform:rotateY(-90deg);background:linear-gradient(90deg,#08132a,#16284a 50%,#08132a);display:grid;place-items:center}.spn b{transform:rotate(-90deg);white-space:nowrap;font:500 8px system-ui;letter-spacing:.35em;color:#e2c58f}
.edge{left:178px;top:4px;width:38px;height:262px;transform:rotateY(90deg);background:repeating-linear-gradient(90deg,#f3ede1 0 1px,#d9d0bf 1px 2px)}.tp,.bt{left:4px;width:194px;height:38px;background:repeating-linear-gradient(#f3ede1 0 1px,#d9d0bf 1px 2px)}.tp{top:-15px;transform:rotateX(90deg)}.bt{top:247px;transform:rotateX(-90deg)}
@keyframes tn{0%,28%{transform:rotateX(8deg) rotateY(-22deg)}100%{transform:rotateX(8deg) rotateY(338deg)}}@keyframes op{0%,3%{transform:translateZ(20px) rotateY(0)}11%,19%{transform:translateZ(20px) rotateY(-128deg)}26%,100%{transform:translateZ(20px) rotateY(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/360,innerHeight/380));addEventListener('resize',fit);fit();
</script>
```
