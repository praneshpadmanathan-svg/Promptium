# Script Ink Writing (Text)

> A copperplate script word is written left to right by a glowing nib: the outline is inked first, then the strokes fill with champagne gold.

Source: https://promptium-jet.vercel.app/fx/script-ink-writing.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#script-ink-writing · Library: https://promptium-jet.vercel.app

Tags: text, script, svg, handwriting, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `word`: text of .sig and the aria-label
- `clip rect x/width`: span of the writing, match the word
- `7s`: full cycle; keep the three animations equal

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><svg viewBox="0 0 800 260" aria-label="Merci"><defs><clipPath id="cp"><rect class="cr" x="130" y="0" width="540" height="260"/></clipPath></defs><text class="sig" x="400" y="180" text-anchor="middle" clip-path="url(#cp)">Merci</text><circle class="nib" cx="130" cy="150" r="4"/></svg><p>With gratitude</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0e0c0b;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
svg{width:min(92vw,110vmin);overflow:visible}
.cr{transform-box:fill-box;transform-origin:0 0;animation:c 7s cubic-bezier(.45,.05,.55,.95) infinite}
.sig{font:400 168px 'Pinyon Script',cursive;fill:#e9d3a1;stroke:#e9d3a1;stroke-width:1;stroke-dasharray:1400;stroke-dashoffset:0;animation:s 7s ease-in-out infinite}
.nib{fill:#fff4d6;filter:drop-shadow(0 0 6px #ffd98a);opacity:0;animation:n 7s cubic-bezier(.45,.05,.55,.95) infinite}
p{margin:0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#8e826e}
@keyframes c{0%{transform:scaleX(0)}60%,100%{transform:scaleX(1)}}
@keyframes s{0%{stroke-dashoffset:1400;fill-opacity:0;opacity:1}55%{stroke-dashoffset:0;fill-opacity:0}72%,88%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0;fill-opacity:1;stroke-dashoffset:0}}
@keyframes n{0%{opacity:1;transform:translate(0,0)}15%{transform:translate(80px,18px)}30%{transform:translate(200px,-30px)}45%{transform:translate(340px,20px)}60%{opacity:1;transform:translate(540px,-10px)}64%,100%{opacity:0;transform:translate(540px,-10px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
