# Sunflower (Loaders)

> Dots arranged in a golden-angle spiral slowly turn while a pulse ripples outward from the center.

Source: https://promptium-jet.vercel.app/fx/sunflower-spinner.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sunflower-spinner · Library: https://promptium-jet.vercel.app

Tags: loader, css, spiral

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `--c`: accent color
- `animation duration`: speed

## Code

```html
<div class="l"><i style="--x:-0.053;--y:0.049;--d:1"></i><i style="--x:0.009;--y:-0.101;--d:2"></i><i style="--x:0.076;--y:0.099;--d:3"></i><i style="--x:-0.142;--y:-0.025;--d:4"></i><i style="--x:0.136;--y:-0.086;--d:5"></i><i style="--x:-0.046;--y:0.170;--d:6"></i><i style="--x:-0.088;--y:-0.169;--d:7"></i><i style="--x:0.191;--y:0.070;--d:8"></i><i style="--x:-0.200;--y:0.082;--d:9"></i><i style="--x:0.097;--y:-0.206;--d:10"></i><i style="--x:0.071;--y:0.228;--d:11"></i><i style="--x:-0.216;--y:-0.125;--d:12"></i><i style="--x:0.254;--y:-0.056;--d:13"></i><i style="--x:-0.155;--y:0.220;--d:14"></i><i style="--x:-0.036;--y:-0.277;--d:15"></i><i style="--x:0.220;--y:0.186;--d:16"></i><i style="--x:-0.297;--y:0.012;--d:17"></i><i style="--x:0.217;--y:-0.215;--d:18"></i><i style="--x:-0.015;--y:0.314;--d:19"></i><i style="--x:-0.206;--y:-0.247;--d:20"></i><i style="--x:0.327;--y:0.044;--d:21"></i><i style="--x:-0.277;--y:0.193;--d:22"></i><i style="--x:0.076;--y:-0.337;--d:23"></i><i style="--x:0.175;--y:0.306;--d:24"></i><i style="--x:-0.343;--y:-0.109;--d:25"></i><i style="--x:0.333;--y:-0.154;--d:26"></i><i style="--x:-0.144;--y:0.345;--d:27"></i><i style="--x:-0.129;--y:-0.359;--d:28"></i><i style="--x:0.343;--y:0.180;--d:29"></i><i style="--x:-0.381;--y:0.100;--d:30"></i><i style="--x:0.217;--y:-0.337;--d:31"></i><i style="--x:0.069;--y:0.401;--d:32"></i><i style="--x:-0.327;--y:-0.253;--d:33"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:72px;--c:#ffd60a;position:relative;width:var(--s);height:var(--s);animation:r 9s linear infinite}.l i{position:absolute;left:50%;top:50%;width:calc(var(--s)*.075);height:calc(var(--s)*.075);margin:calc(var(--s)*-.0375);border-radius:50%;background:var(--c);transform:translate(calc(var(--x)*var(--s)),calc(var(--y)*var(--s))) scale(.4);opacity:.35;animation:p 1.8s cubic-bezier(.45,0,.55,1) infinite;animation-delay:calc(var(--d)*.055s - 2s)}@keyframes p{50%{transform:translate(calc(var(--x)*var(--s)),calc(var(--y)*var(--s))) scale(1.15);opacity:1}}@keyframes r{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
