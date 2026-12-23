# Gold Foil Leaf (Text)

> A heavy Bodoni word in burnished gold leaf: the metal slowly shifts, a bright glint sweeps across and tiny four-point sparkles bloom on its edges.

Source: https://promptium-jet.vercel.app/fx/gold-foil-leaf.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-foil-leaf · Library: https://promptium-jet.vercel.app

Tags: text, gold, gradient, shine, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `gold gradient stops`: the metal colors in h1 background
- `sh duration`: 4.5s between glints
- `.s positions`: left/top of each sparkle

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@700&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="g"><h1 data-t="Gilded">Gilded</h1><p>Leaf on vellum &middot; Laid by hand</p><i class="s" style="left:14%;top:22%;animation-delay:0s"></i><i class="s" style="left:47%;top:8%;animation-delay:1.2s"></i><i class="s" style="left:78%;top:30%;animation-delay:2.3s"></i><i class="s" style="left:90%;top:58%;animation-delay:0.7s"></i><i class="s" style="left:28%;top:64%;animation-delay:1.8s"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0a08;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.g{position:relative;text-align:center}
h1{position:relative;margin:0;padding:0 .05em;font:700 21vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.01em;background:linear-gradient(100deg,#6f5120 0%,#b8914e 18%,#f7e7bf 30%,#c9a35e 42%,#7d5c26 56%,#d9bb7b 70%,#fff1cf 80%,#a77f3f 100%) 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:m 9s ease-in-out infinite alternate;filter:drop-shadow(0 .015em 0 #3b2a10) drop-shadow(0 .06em .08em #0009)}
h1::after{content:attr(data-t);position:absolute;inset:0;padding:inherit;background:linear-gradient(115deg,transparent 40%,#fffbe9d9 50%,transparent 60%) -60% 0/50% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sh 4.5s cubic-bezier(.6,0,.3,1) infinite}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#a8946c}
.s{position:absolute;width:2.4vmin;aspect-ratio:1;background:#fff8e1;clip-path:polygon(50% 0,58% 42%,100% 50%,58% 58%,50% 100%,42% 58%,0 50%,42% 42%);transform:scale(0);filter:drop-shadow(0 0 4px #fff4);animation:gl 3.6s ease-in-out infinite}
@keyframes m{to{background-position:100% 0}}
@keyframes sh{0%{background-position:-60% 0}60%,100%{background-position:160% 0}}
@keyframes gl{0%,70%,100%{transform:scale(0) rotate(0)}80%{transform:scale(1) rotate(45deg)}90%{transform:scale(0) rotate(90deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
