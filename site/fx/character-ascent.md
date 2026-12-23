# Character Ascent (Text)

> Each letter of a Playfair word climbs out from under its own baseline with a slight tilt, warming from gold to ivory as it settles, then dissolves upward.

Source: https://promptium-jet.vercel.app/fx/character-ascent.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#character-ascent · Library: https://promptium-jet.vercel.app

Tags: text, letters, stagger, serif, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `word`: letters inside .m wrappers
- `rotate(12deg)`: tilt as letters rise
- `--i*.07s`: letter stagger

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><h1 aria-label="Serenity"><span class="m"><span class="l" style="--i:0">S</span></span><span class="m"><span class="l" style="--i:1">e</span></span><span class="m"><span class="l" style="--i:2">r</span></span><span class="m"><span class="l" style="--i:3">e</span></span><span class="m"><span class="l" style="--i:4">n</span></span><span class="m"><span class="l" style="--i:5">i</span></span><span class="m"><span class="l" style="--i:6">t</span></span><span class="m"><span class="l" style="--i:7">y</span></span></h1><p>A study in stillness</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a0c;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
h1{margin:0;font:500 17vmin/1.1 'Playfair Display',serif;letter-spacing:-.01em}
.m{display:inline-block;overflow:hidden;padding:0 .02em .12em;margin-bottom:-.12em;vertical-align:bottom}
.l{display:inline-block;transform-origin:0 100%;animation:a 6s cubic-bezier(.16,1,.3,1) infinite backwards;animation-delay:calc(var(--i)*.07s)}
p{margin:2.4vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9c8c70;animation:f 6s ease infinite backwards .6s}
@keyframes a{0%{transform:translateY(108%) rotate(12deg);color:#c9a96e;filter:blur(4px)}24%{transform:none;color:#f2ede4;filter:blur(0)}78%{transform:none;opacity:1;filter:blur(0)}92%,100%{transform:translateY(-35%);opacity:0;filter:blur(6px)}}
@keyframes f{0%{opacity:0}22%,72%{opacity:1}88%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
