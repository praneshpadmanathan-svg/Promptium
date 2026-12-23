# Outline Fill (Text)

> Outlined letters that fill with color from left to right, then drain away. Pure CSS.

Source: https://promptium-jet.vercel.app/fx/gradient-border-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gradient-border-text · Library: https://promptium-jet.vercel.app

Tags: text, css-only, outline, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `-webkit-text-stroke`: outline width and color
- `fill gradient`: the color that fills in

## Code

```html
<h1 data-t="Create">Create</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif}
body{background:#f5f5f7}h1{position:relative;font-size:18vmin;font-weight:800;letter-spacing:-.05em;margin:0;color:transparent;-webkit-text-stroke:2px #1d1d1f}
h1::after{content:attr(data-t);position:absolute;inset:0;-webkit-text-stroke:0;background:linear-gradient(90deg,#ff375f,#5e5ce6);-webkit-background-clip:text;background-clip:text;color:transparent;clip-path:inset(0 100% 0 0);animation:f 3.4s cubic-bezier(.7,0,.3,1) infinite}
@keyframes f{45%,55%{clip-path:inset(0 0 0 0)}100%{clip-path:inset(0 0 0 100%)}}
</style>
```
