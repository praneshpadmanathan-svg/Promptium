# Origami Blossom (3D)

> A square of patterned washi paper floats in 3D and folds its four corners into the centre one by one along crisp creases, holds the finished envelope, then unfolds again.

Source: https://promptium-jet.vercel.app/fx/origami-blossom.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#origami-blossom · Library: https://promptium-jet.vercel.app

Tags: css, 3d, origami, paper, loop

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FLAPS`: clip-path, hinge point and fold axis for each corner
- `8s`: fold and unfold cycle
- `rotateX(55deg)`: viewing tilt of the sheet

## Code

```html
<div class="sh"><div class="base"></div><div class="fl" style="--cp:0 0,50% 0,0 50%;--ax:1,-1,0;--sy:1,1,0;transform-origin:25% 25%"><i class="f"></i><i class="b" style="transform-origin:0 0"></i></div><div class="fl" style="--cp:100% 0,100% 50%,50% 0;--ax:1,1,0;--sy:1,-1,0;transform-origin:75% 25%"><i class="f"></i><i class="b" style="transform-origin:100% 0"></i></div><div class="fl" style="--cp:100% 100%,50% 100%,100% 50%;--ax:-1,1,0;--sy:1,1,0;transform-origin:75% 75%"><i class="f"></i><i class="b" style="transform-origin:100% 100%"></i></div><div class="fl" style="--cp:0 100%,0 50%,50% 100%;--ax:-1,-1,0;--sy:1,-1,0;transform-origin:25% 75%"><i class="f"></i><i class="b" style="transform-origin:0 100%"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(circle at 50% 40%,#f4ede2,#e3d6c2);display:grid;place-items:center;perspective:1100px}.sh{position:relative;width:min(56vmin,330px);aspect-ratio:1;transform-style:preserve-3d;transform:rotateX(55deg) rotateZ(-30deg);animation:tu 16s ease-in-out infinite alternate}.base,.fl{position:absolute;inset:0}.base{background:#f7efe2;box-shadow:0 30px 50px #3a2a1a40;background-image:linear-gradient(45deg,#0000 49.6%,#d9c8ae 49.8% 50.2%,#0000 50.4%),linear-gradient(-45deg,#0000 49.6%,#d9c8ae 49.8% 50.2%,#0000 50.4%)}.fl{transform-style:preserve-3d;animation:fo 8s cubic-bezier(.6,0,.25,1) infinite}.fl i{position:absolute;inset:0;backface-visibility:hidden;clip-path:polygon(var(--cp))}.fl .f{background:linear-gradient(135deg,#f7efe2,#efe3cf)}.fl .b{transform:rotate3d(var(--sy),180deg);background:radial-gradient(circle at 25% 25%,#d9603f 0 6%,#0000 6.5%) 0 0/14% 14%,radial-gradient(circle at 75% 75%,#e9b23f 0 4%,#0000 4.5%) 0 0/14% 14%,#2f5c6e}.fl:nth-child(3){animation-delay:.35s}.fl:nth-child(4){animation-delay:.7s}.fl:nth-child(5){animation-delay:1.05s}@keyframes fo{0%,6%{transform:rotate3d(var(--ax),0deg)}30%,62%{transform:rotate3d(var(--ax),-179.5deg)}86%,100%{transform:rotate3d(var(--ax),0deg)}}@keyframes tu{from{transform:rotateX(55deg) rotateZ(-30deg)}to{transform:rotateX(40deg) rotateZ(25deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
