# Collection Carousel (Text)

> The season word in a headline rolls through a list of collection names, each letter sliding up through a mask in a quick, elegant stagger.

Source: https://promptium-jet.vercel.app/fx/collection-carousel.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#collection-carousel · Library: https://promptium-jet.vercel.app

Tags: text, carousel, serif, letters, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WORDS`: one .wd span per collection; 3s each
- `12s`: cycle = 3s x number of words
- `--i*.035s`: letter stagger

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="c"><small>Now presenting</small><h1>The <span class="slot" aria-label="Autumn"><span class="wd" style="--w:0"><span class="l" style="--i:0">A</span><span class="l" style="--i:1">u</span><span class="l" style="--i:2">t</span><span class="l" style="--i:3">u</span><span class="l" style="--i:4">m</span><span class="l" style="--i:5">n</span></span><span class="wd" style="--w:1"><span class="l" style="--i:0">R</span><span class="l" style="--i:1">i</span><span class="l" style="--i:2">v</span><span class="l" style="--i:3">i</span><span class="l" style="--i:4">e</span><span class="l" style="--i:5">r</span><span class="l" style="--i:6">a</span></span><span class="wd" style="--w:2"><span class="l" style="--i:0">N</span><span class="l" style="--i:1">o</span><span class="l" style="--i:2">c</span><span class="l" style="--i:3">t</span><span class="l" style="--i:4">u</span><span class="l" style="--i:5">r</span><span class="l" style="--i:6">n</span><span class="l" style="--i:7">e</span></span><span class="wd" style="--w:3"><span class="l" style="--i:0">S</span><span class="l" style="--i:1">o</span><span class="l" style="--i:2">l</span><span class="l" style="--i:3">s</span><span class="l" style="--i:4">t</span><span class="l" style="--i:5">i</span><span class="l" style="--i:6">c</span><span class="l" style="--i:7">e</span></span></span><br>Collection</h1></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0e0c0b;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.c{text-align:center}
small{display:block;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#a8946c;margin-bottom:2.6vmin}
h1{margin:0;font:400 11vmin/1.08 'DM Serif Display',serif}
.slot{display:inline-grid;vertical-align:-.14em;font-style:italic;color:#d6b98c;text-align:left}
.wd{grid-area:1/1;overflow:hidden;padding:0 .1em .14em;white-space:nowrap}
.wd .l{display:inline-block;transform:translateY(115%);animation:c 12s cubic-bezier(.76,0,.24,1) infinite backwards;animation-delay:calc(var(--w)*3s + var(--i)*.035s)}
.wd:first-child .l{transform:none}
@keyframes c{0%{transform:translateY(115%)}5%,24%{transform:none}29%,100%{transform:translateY(-115%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
