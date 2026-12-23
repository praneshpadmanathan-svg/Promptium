# Horizon Glow Arc (Backgrounds)

> The rim of a dark planet curves across the bottom of the screen, its atmosphere glowing and a highlight gliding along it under faint stars.

Source: https://promptium-jet.vercel.app/fx/horizon-glow-arc.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#horizon-glow-arc · Library: https://promptium-jet.vercel.app

Tags: css, space, glow, hero, launch

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.pl box-shadow`: atmosphere glow layers
- `gl keyframes`: how far the rim highlight travels
- `#818cf8`: atmosphere colour

## Code

```html
<div class="pl"></div><div class="rim"></div><div class="hc"><small>Launch week &middot; Day 1</small><h1>Above the horizon</h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(ellipse 80% 60% at 50% 100%,#1e1b4b66,transparent),#000;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#fff}body::before,body::after{content:'';position:fixed;inset:0;background-image:radial-gradient(1px 1px at 12% 18%,#fffc,transparent),radial-gradient(1px 1px at 28% 8%,#fff8,transparent),radial-gradient(1px 1px at 44% 22%,#fffa,transparent),radial-gradient(1px 1px at 63% 12%,#ffff,transparent),radial-gradient(1px 1px at 78% 26%,#fff9,transparent),radial-gradient(1px 1px at 88% 9%,#fffc,transparent),radial-gradient(1px 1px at 7% 38%,#fff8,transparent),radial-gradient(1px 1px at 35% 40%,#fff9,transparent),radial-gradient(1px 1px at 55% 33%,#fffb,transparent),radial-gradient(1px 1px at 92% 41%,#fffa,transparent),radial-gradient(1px 1px at 70% 46%,#fff7,transparent),radial-gradient(1px 1px at 20% 52%,#fff8,transparent);animation:tw 4s ease-in-out infinite alternate}body::after{transform:translate(3vw,4vh) scale(-1,1);animation-delay:-2s}.pl{position:fixed;left:50%;top:64vh;width:240vw;aspect-ratio:1;margin-left:-120vw;border-radius:50%;background:radial-gradient(circle at 50% 0,#14123a,#000 22%);box-shadow:0 -1px 0 #e0e7ff,0 -8px 30px #818cf8aa,0 -40px 120px #6366f166,inset 0 2px 24px #a5b4fc88;animation:at 6s ease-in-out infinite alternate}.rim{position:fixed;left:50%;top:64vh;width:240vw;aspect-ratio:1;margin-left:-120vw;border-radius:50%;padding:2px;box-sizing:border-box;background:conic-gradient(from -8deg,transparent,#fff 4deg,#67e8f9 8deg,transparent 16deg);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);filter:drop-shadow(0 0 6px #67e8f9);animation:gl 9s ease-in-out infinite alternate}.hc{position:fixed;left:0;right:0;top:24vh;text-align:center}.hc small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.22em;color:#a5b4fc;text-transform:uppercase}.hc h1{margin:14px 0 0;font-size:clamp(28px,7.5vmin,70px);line-height:1;letter-spacing:-.05em;font-weight:650}@keyframes tw{to{opacity:.35}}@keyframes at{to{box-shadow:0 -1px 0 #e0e7ff,0 -12px 40px #818cf8cc,0 -60px 160px #6366f188,inset 0 2px 30px #a5b4fcaa}}@keyframes gl{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
