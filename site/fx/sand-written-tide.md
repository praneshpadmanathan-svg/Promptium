# Sand Written Tide (Text)

> Letters are drawn into wet sand one by one, a wave rolls in and washes them away, the sand darkens and dries, and the word is written again.

Source: https://promptium-jet.vercel.app/fx/sand-written-tide.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sand-written-tide · Library: https://promptium-jet.vercel.app

Tags: text, css, beach, water, handwriting

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `9s`: full write, wash and dry cycle
- `.13s`: time between letters being drawn
- `translateY(30%)`: how far up the wave reaches
- `text-shadow`: the carved-in-sand look

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Kalam:wght@400&display=swap" rel="stylesheet">

<div class="sand"><div class="wet"></div><h1 class="wr" id="wr"><span class="l" style="--i:0">l</span><span class="l" style="--i:1">o</span><span class="l" style="--i:2">w</span><span class="l" style="--i:3">&nbsp;</span><span class="l" style="--i:4">t</span><span class="l" style="--i:5">i</span><span class="l" style="--i:6">d</span><span class="l" style="--i:7">e</span></h1><div class="wave"><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#d9bd90;color:#b8955f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sand{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#e9d3ab,#d6b88a 70%),#d9bd90;overflow:hidden}
.sand::before{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.4;mix-blend-mode:multiply}
.wr{position:relative;margin:0;font:400 17vmin/1 'Kalam',cursive;color:#b8955f;text-shadow:-.012em -.016em 0 #8a6a3eb0,.01em .014em 0 #fff4dc;animation:wa 9s linear infinite}
.wr .l{display:inline-block;animation:wl 9s ease-out infinite;animation-delay:calc(var(--i)*.13s)}
.wave{position:absolute;left:-10%;right:-10%;bottom:0;height:120%;transform:translateY(100%);animation:wv 9s cubic-bezier(.45,0,.4,1) infinite}
.wave{background:linear-gradient(#ffffffd0,#e8f3ef80 4%,#7fc3c0c0 18%,#3f8f96e0 60%)}
.wave i{position:absolute;left:0;right:0;top:-3vmin;height:6vmin;background:radial-gradient(3vmin 2.4vmin at 25% 100%,#fff 60%,#0000 64%) 0 0/9vmin 6vmin repeat-x;opacity:.9}
.wet{position:absolute;inset:0;background:#8d6b44;opacity:0;animation:we 9s linear infinite}
@keyframes wl{0%{opacity:0;clip-path:inset(0 100% 0 0)}5%{opacity:1;clip-path:inset(0 0 0 0)}86%{opacity:1}87%,100%{opacity:0}}
@keyframes wa{0%,64%{opacity:1;filter:none}70%{opacity:0;filter:blur(6px)}100%{opacity:0}}
@keyframes wv{0%,58%{transform:translateY(100%)}68%{transform:translateY(30%)}80%,100%{transform:translateY(100%)}}
@keyframes we{0%,66%{opacity:0}76%{opacity:.35}100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
