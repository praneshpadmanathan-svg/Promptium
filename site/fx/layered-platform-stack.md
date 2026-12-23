# Layered Platform Stack (3D)

> Three isometric platform slabs labelled Edge, Application and Data float apart and settle back together, glowing edges and connector beams lighting up between them.

Source: https://promptium-jet.vercel.app/fx/layered-platform-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#layered-platform-stack · Library: https://promptium-jet.vercel.app

Tags: 3d, isometric, layers, architecture, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LAYERS`: slab names and colours
- `--g`: gap between slabs when exploded
- `rotateX(58deg) rotateZ(-42deg)`: isometric viewing angle

## Code

```html
<div class="sc"><div class="st"><div class="sl" style="--i:0;--c:#22d3ee"><span>Edge network</span><em></em><em></em><em></em><em></em></div><div class="sl" style="--i:1;--c:#818cf8"><span>Application</span><em></em><em></em><em></em><em></em></div><div class="sl" style="--i:2;--c:#f472b6"><span>Data</span><em></em><em></em><em></em><em></em></div><i class="bm b1"></i><i class="bm b2"></i><i class="bm b3"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#06060b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1400px}.st{position:relative;width:min(44vmin,260px);aspect-ratio:1;transform-style:preserve-3d;transform:rotateX(58deg) rotateZ(-42deg);animation:gp 6s cubic-bezier(.65,0,.35,1) infinite}.sl{position:absolute;inset:0;border-radius:18px;background:linear-gradient(135deg,color-mix(in srgb,var(--c) 22%,#0c0c16),#0c0c16 70%);box-shadow:inset 0 0 0 1.5px color-mix(in srgb,var(--c) 70%,transparent),0 0 40px color-mix(in srgb,var(--c) 35%,transparent);transform:translateZ(calc((1 - var(--i))*var(--g,14px)));transform-style:preserve-3d;background-image:linear-gradient(color-mix(in srgb,var(--c) 18%,transparent) 1px,transparent 1px),linear-gradient(90deg,color-mix(in srgb,var(--c) 18%,transparent) 1px,transparent 1px);background-size:20% 20%}.sl span{position:absolute;left:10%;bottom:10%;font:600 clamp(11px,2.2vmin,15px) -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#fff;letter-spacing:-.01em}.sl em{position:absolute;width:12%;aspect-ratio:1;border-radius:4px;background:var(--c);opacity:.75;box-shadow:0 0 14px var(--c)}.sl em:nth-of-type(1){left:14%;top:14%}.sl em:nth-of-type(2){left:38%;top:14%}.sl em:nth-of-type(3){left:62%;top:38%;opacity:.4}.sl em:nth-of-type(4){left:74%;top:68%;opacity:.55}.bm{position:absolute;width:2px;height:calc(var(--g)*2);transform-origin:top;background:linear-gradient(#fff,#a5b4fc44);transform:translateZ(var(--g)) rotateX(-90deg);box-shadow:0 0 8px #a5b4fc;opacity:0;animation:bo 6s cubic-bezier(.65,0,.35,1) infinite}.b1{left:20%;top:20%}.b2{left:44%;top:20%}.b3{left:68%;top:44%}@property --g{syntax:'<length>';inherits:true;initial-value:14px}@keyframes gp{0%,15%,90%,100%{--g:14px}40%,70%{--g:min(13vmin,80px)}}@keyframes bo{0%,25%,85%,100%{opacity:0}45%,70%{opacity:.9}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
