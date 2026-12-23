# Depth Layers Card (3D)

> On hover a flat card tilts and its layers (shapes, title and tag) lift apart in depth like a pop-up diorama.

Source: https://promptium-jet.vercel.app/fx/depth-layers-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#depth-layers-card · Library: https://promptium-jet.vercel.app

Tags: css, 3d, card, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateZ per layer`: how far each layer lifts
- `rotateX / rotateY`: hover tilt
- `.9s`: lift timing

## Code

```html
<div class="sc"><div class="cd" tabindex="0"><i class="l0"></i><i class="l1"></i><i class="l2"></i><b class="l3">Depth</b><span class="l4">New</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1000px}.cd{position:relative;width:min(64vw,260px,52vh);aspect-ratio:4/5;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.2,.8,.2,1);cursor:pointer;outline:none}
.cd>*{position:absolute;transition:transform .9s cubic-bezier(.2,.8,.2,1)}
.l0{inset:0;border-radius:24px;background:linear-gradient(160deg,#1e2a78,#0b0f2e);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 60px #0008}
.l1{left:12%;top:12%;width:76%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 30%,#64d2ff,#0a84ff 45%,#0a3f8f)}
.l2{left:26%;top:28%;width:48%;aspect-ratio:1;border-radius:30%;background:linear-gradient(135deg,#ffd60a,#ff9f0a)}
.l3{left:0;right:0;bottom:11%;text-align:center;font-size:clamp(22px,5vw,30px);font-weight:700;color:#fff;letter-spacing:-.02em}
.l4{top:16px;right:16px;padding:5px 10px;border-radius:99px;background:#ffffff26;font-size:12px;font-weight:600;color:#fff}
.cd:hover,.cd:focus-visible,.cd.demo{transform:rotateX(14deg) rotateY(-22deg)}
.cd:hover .l1,.cd:focus-visible .l1,.cd.demo .l1{transform:translateZ(40px)}.cd:hover .l2,.cd:focus-visible .l2,.cd.demo .l2{transform:translateZ(80px) rotate(12deg)}
.cd:hover .l3,.cd:focus-visible .l3,.cd.demo .l3{transform:translateZ(110px)}.cd:hover .l4,.cd:focus-visible .l4,.cd.demo .l4{transform:translateZ(60px)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
(()=>{const els=document.querySelectorAll('.cd');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1600);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
