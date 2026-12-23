# Glass Pyramid (3D)

> A translucent glass pyramid slowly turns and bobs above a soft glow, its faces catching light as they pass.

Source: https://promptium-jet.vercel.app/fx/glass-pyramid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glass-pyramid · Library: https://promptium-jet.vercel.app

Tags: css, 3d, glass, shape

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `80px / 29.74deg`: half the base and face tilt (atan(80/140))
- `face gradient`: glass tint
- `14s`: rotation period

## Code

```html
<div class="sc"><div class="bob"><div class="py"><i style="transform:rotateY(0deg) translateZ(80px) rotateX(29.74deg)"></i><i style="transform:rotateY(90deg) translateZ(80px) rotateX(29.74deg)"></i><i style="transform:rotateY(180deg) translateZ(80px) rotateX(29.74deg)"></i><i style="transform:rotateY(270deg) translateZ(80px) rotateX(29.74deg)"></i><b></b></div></div><span class="gl"></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{position:relative;width:320px;height:340px;display:grid;place-items:center;perspective:900px;transform:scale(var(--k,1))}
.bob{transform-style:preserve-3d;animation:bo 4s ease-in-out infinite}@keyframes bo{50%{transform:translateY(-12px)}}
.py{position:relative;width:0;height:0;top:70px;transform-style:preserve-3d;animation:sp 14s linear infinite}
@keyframes sp{from{transform:rotateX(-16deg) rotateY(0)}to{transform:rotateX(-16deg) rotateY(360deg)}}
.py i{position:absolute;left:-80px;top:-161px;width:160px;height:161px;transform-origin:50% 100%;clip-path:polygon(50% 0,100% 100%,0 100%);background:#ffffffa6}
.py i::before{content:'';position:absolute;inset:0;clip-path:polygon(50% 3.5%,97% 98.8%,3% 98.8%);background:linear-gradient(to top,#64d2ff73,#bf5af240 55%,#ffffff59)}
.py b{position:absolute;left:-80px;top:-80px;width:160px;height:160px;transform:rotateX(90deg);background:#64d2ff26}
.gl{position:absolute;bottom:24px;width:220px;height:46px;border-radius:50%;background:radial-gradient(#64d2ff55,transparent 70%);filter:blur(6px);animation:gp 4s ease-in-out infinite}@keyframes gp{50%{transform:scale(.88);opacity:.7}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/320,innerHeight/340));addEventListener('resize',fit);fit();
</script>
```
