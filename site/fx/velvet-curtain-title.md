# Velvet Curtain Title (Text)

> Two folds of burgundy velvet draw apart under a scalloped valance to reveal an italic Playfair title lit by warm footlights, then close again.

Source: https://promptium-jet.vercel.app/fx/velvet-curtain-title.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#velvet-curtain-title · Library: https://promptium-jet.vercel.app

Tags: text, reveal, theatre, css-only, event

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `90%`: how far the curtains draw back
- `fold gradient`: velvet colors in .cu
- `9s`: cycle length

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="tx"><small>Tonight</small><h1>Opening <em>Night</em></h1><p>Doors at seven &middot; Curtain at eight</p></div><i class="cu l"></i><i class="cu r"></i><i class="val"></i><i class="foot"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#120608;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tx{position:relative;text-align:center;animation:t 9s ease infinite backwards}
small{display:block;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#c9a96e}
h1{margin:1.6vmin 0;font:400 12vmin/1 'Playfair Display',serif;color:#f6ead6}
h1 em{color:#e3c58e}
p{margin:0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#a9957a}
.cu{position:fixed;top:0;bottom:0;width:52%;z-index:2;background:linear-gradient(90deg,#0004,transparent 20%,transparent 80%,#0004),repeating-linear-gradient(90deg,#3a0a15 0,#6e1a2c 2.5vmin,#8c2a3f 3.5vmin,#4a0f1c 6vmin);box-shadow:0 0 40px #000a}
.cu.l{left:0;transform:translateX(-90%);animation:cl 9s cubic-bezier(.7,0,.2,1) infinite}
.cu.r{right:0;transform:translateX(90%);animation:cr 9s cubic-bezier(.7,0,.2,1) infinite}
.val{position:fixed;left:0;right:0;top:0;height:10vh;z-index:3;background:linear-gradient(#5a1424,#3a0a15);-webkit-mask:radial-gradient(5vh 3vh at 50% 100%,#0000 98%,#000) 0 0/10vh 100%;mask:radial-gradient(5vh 3vh at 50% 100%,#0000 98%,#000) 0 0/10vh 100%;box-shadow:0 4px 10px #0008}
.foot{position:fixed;left:10%;right:10%;bottom:-10vh;height:30vh;background:radial-gradient(closest-side,#ffb45e33,transparent);pointer-events:none}
@keyframes cl{0%,8%{transform:none}38%,80%{transform:translateX(-90%)}98%,100%{transform:none}}
@keyframes cr{0%,8%{transform:none}38%,80%{transform:translateX(90%)}98%,100%{transform:none}}
@keyframes t{0%,20%{opacity:0;transform:translateY(2vmin)}42%,82%{opacity:1;transform:none}96%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
