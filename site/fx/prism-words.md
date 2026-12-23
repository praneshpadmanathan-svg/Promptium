# Prism Words (Text)

> The last word of a sentence sits on a four-sided 3D prism that turns to show the next word every two seconds.

Source: https://promptium-jet.vercel.app/fx/prism-words.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#prism-words · Library: https://promptium-jet.vercel.app

Tags: text, 3d, rotating, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `faces`: four words, one per side
- `width`: room for the longest word
- `animation duration`: 8s for a full turn

## Code

```html
<h1>Built to be <span class="pz"><span class="r"><b style="--i:0">fast</b><b style="--i:1">calm</b><b style="--i:2">clear</b><b style="--i:3">yours</b></span></span></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:9vmin;font-weight:700;display:flex;justify-content:center;align-items:center;gap:.28em;white-space:nowrap}.pz{display:inline-block;perspective:600px;height:1.2em;width:2.8em}.r{position:relative;display:block;height:100%;transform-style:preserve-3d;animation:p 8s cubic-bezier(.7,0,.2,1) infinite}.r b{position:absolute;inset:0;display:flex;align-items:center;color:#5e5ce6;backface-visibility:hidden;transform:rotateX(calc(var(--i)*-90deg)) translateZ(.6em)}@keyframes p{0%,20%{transform:translateZ(-.6em) rotateX(0)}25%,45%{transform:translateZ(-.6em) rotateX(90deg)}50%,70%{transform:translateZ(-.6em) rotateX(180deg)}75%,95%{transform:translateZ(-.6em) rotateX(270deg)}100%{transform:translateZ(-.6em) rotateX(360deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
