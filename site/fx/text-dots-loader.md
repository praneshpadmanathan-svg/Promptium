# Thinking Dots (Loaders)

> A chat-style 'thinking' bubble with three softly pulsing dots.

Source: https://promptium-jet.vercel.app/fx/text-dots-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#text-dots-loader · Library: https://promptium-jet.vercel.app

Tags: css, loader, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `--c`: accent color
- `animation duration`: speed

## Code

```html
<div class="b"><i></i><i></i><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#000;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.b{display:flex;gap:6px;padding:16px 20px;border-radius:22px 22px 22px 6px;background:#e9e9eb}.b i{width:10px;height:10px;border-radius:50%;background:#8e8e93;animation:p 1.2s infinite}.b i:nth-child(2){animation-delay:.2s}.b i:nth-child(3){animation-delay:.4s}@keyframes p{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:scale(1.2)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
