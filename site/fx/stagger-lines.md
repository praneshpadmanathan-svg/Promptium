# Line by Line (Text)

> A paragraph whose lines slide in one after another with a mask.

Source: https://promptium-jet.vercel.app/fx/stagger-lines.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stagger-lines · Library: https://promptium-jet.vercel.app

Tags: text, typography

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text`: edit the words in the HTML
- `font-size`: headline size
- `colors`: hex values in the CSS

## Code

```html
<div class="ln"><p><span>Designed to be loved.</span></p><p><span>Engineered to last.</span></p><p><span>Built for everyone.</span></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ln p{margin:0;overflow:hidden;font-size:8vmin;font-weight:700;letter-spacing:-.04em;line-height:1.15}.ln span{display:block;transform:translateY(105%);animation:u 4s cubic-bezier(.2,.8,.2,1) infinite}.ln p:nth-child(2) span{animation-delay:.12s}.ln p:nth-child(3) span{animation-delay:.24s}@keyframes u{15%,85%{transform:none}100%{transform:translateY(-105%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
