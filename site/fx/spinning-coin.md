# Spinning Coin (3D)

> A gold coin with real edge thickness spins in 3D over a shadow that narrows as it turns edge-on.

Source: https://promptium-jet.vercel.app/fx/spinning-coin.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#spinning-coin · Library: https://promptium-jet.vercel.app

Tags: css, 3d, coin, spin

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `15 edge layers`: coin thickness and ridge stripes
- `4s`: one full spin
- `gold gradient`: face colors

## Code

```html
<div class="sc"><div class="coin"><i style="--z:-5.25px;background:#c08a2e"></i><i style="--z:-4.5px;background:#a8741c"></i><i style="--z:-3.75px;background:#c08a2e"></i><i style="--z:-3.0px;background:#a8741c"></i><i style="--z:-2.25px;background:#c08a2e"></i><i style="--z:-1.5px;background:#a8741c"></i><i style="--z:-0.75px;background:#c08a2e"></i><i style="--z:0.0px;background:#a8741c"></i><i style="--z:0.75px;background:#c08a2e"></i><i style="--z:1.5px;background:#a8741c"></i><i style="--z:2.25px;background:#c08a2e"></i><i style="--z:3.0px;background:#a8741c"></i><i style="--z:3.75px;background:#c08a2e"></i><i style="--z:4.5px;background:#a8741c"></i><i style="--z:5.25px;background:#c08a2e"></i><b class="f"><span class="st"></span></b><b class="f k"><span class="st"></span></b></div><span class="sh"></span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{position:relative;display:grid;place-items:center;perspective:800px}
.coin{position:relative;width:150px;height:150px;transform-style:preserve-3d;animation:sp 4s linear infinite}
.coin i,.coin b{position:absolute;inset:0;border-radius:50%}.coin i{transform:translateZ(var(--z))}
.coin b{transform:translateZ(5.6px);background:radial-gradient(circle at 35% 30%,#ffeeb0,#e8b74f 45%,#b07a1e 78%,#7a5212);box-shadow:inset 0 0 0 6px #c9942f,inset 0 0 0 8px #f5d27a;backface-visibility:hidden}
.coin b.k{transform:rotateY(180deg) translateZ(5.6px)}
.st{position:absolute;inset:30%;background:linear-gradient(135deg,#fff6d1,#d39a33);clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
.sh{position:absolute;top:calc(50% + 100px);width:130px;height:18px;border-radius:50%;background:#0000004d;filter:blur(8px);animation:sw 2s linear infinite}
@keyframes sp{from{transform:rotateX(8deg) rotateY(0)}to{transform:rotateX(8deg) rotateY(360deg)}}@keyframes sw{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.12)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
