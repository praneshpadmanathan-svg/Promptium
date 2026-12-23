# Revolving Door (3D)

> A brass-framed glass revolving door turns slowly under its canopy in a warm lobby, the four wings catching light as they pass the curved glass drum.

Source: https://promptium-jet.vercel.app/fx/revolving-door.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#revolving-door · Library: https://promptium-jet.vercel.app

Tags: css, 3d, architecture, glass

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `14s`: one revolution
- `118px wings`: door radius; drum segments sit at 120px
- `rotateX(-12deg)`: camera height

## Code

```html
<div class="sc"><i class="gl"></i><div class="st"><i class="fl"></i><div class="dr"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><b class="ax"></b></div><b class="gs" style="transform:rotateY(55.0deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(72.5deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(90.0deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(107.5deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(125.0deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(235.0deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(252.5deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(270.0deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(287.5deg) translateZ(120px)"></b><b class="gs" style="transform:rotateY(305.0deg) translateZ(120px)"></b><i class="cn"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(ellipse at 50% 55%,#3a2c1c,#0d0a07 70%)!important}.sc{position:relative;width:300px;height:340px;perspective:1100px;transform:scale(var(--k,1))}.gl{position:absolute;left:50%;top:50%;width:420px;height:420px;margin:-210px;border-radius:50%;background:radial-gradient(#f3cf8a33,#0000 60%)}
.st{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(-12deg)}.dr{position:absolute;left:150px;top:40px;width:0;height:260px;transform-style:preserve-3d;animation:rv 14s linear infinite}
.dr i{position:absolute;left:0;top:0;width:118px;height:260px;transform-origin:0 50%;transform:rotateY(calc(var(--i)*90deg));box-sizing:border-box;border:3px solid #c9a96e;border-left-width:1px;background:linear-gradient(100deg,#ffffff10,#cfe0f01c 38%,#ffffff4a 46%,#ffffff0c 54%,#ffffff06)}.dr i::after{content:'';position:absolute;left:30%;right:18%;top:54%;height:3px;background:#e2c58f}
.ax{position:absolute;left:-3px;top:0;width:6px;height:260px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32)}.gs{position:absolute;left:131px;top:40px;width:38px;height:260px;box-sizing:border-box;background:#ffffff0a;border-left:1px solid #c9a96e55}
.cn,.fl{position:absolute;left:30px;width:240px;height:240px;border-radius:50%}.cn{top:-80px;transform:rotateX(90deg);background:radial-gradient(#2a2620,#14110d);box-shadow:0 0 0 4px #c9a96e}.fl{top:180px;transform:rotateX(90deg);background:radial-gradient(#f3cf8a44,#2a2016 70%);box-shadow:0 0 0 3px #8a6a32}
@keyframes rv{to{transform:rotateY(360deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/320,innerHeight/360));addEventListener('resize',fit);fit();
</script>
```
