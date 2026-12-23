# Glitch Text (Text)

> Split RGB channels and sliced jitter, firing in short bursts like a corrupted signal.

Source: https://promptium-jet.vercel.app/fx/glitch-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glitch-text · Library: https://promptium-jet.vercel.app

Tags: text, css-only, glitch, cyber

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--a / --b`: the two offset channel colors
- `animation timing`: burst frequency

## Code

```html
<h1 data-t="SIGNAL">SIGNAL</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif}
body{background:#050505}h1{position:relative;font-size:16vmin;font-weight:800;letter-spacing:-.04em;margin:0;color:#fff;--a:#00f0ff;--b:#ff2a6d}
h1::before,h1::after{content:attr(data-t);position:absolute;inset:0;mix-blend-mode:screen}
h1::before{color:var(--a);animation:g1 2.5s infinite steps(1)}h1::after{color:var(--b);animation:g2 2.5s infinite steps(1)}
@keyframes g1{0%,86%,100%{transform:none;clip-path:inset(0)}88%{transform:translate(-4px,2px);clip-path:inset(10% 0 55% 0)}91%{transform:translate(5px,-1px);clip-path:inset(60% 0 8% 0)}94%{transform:translate(-2px,0);clip-path:inset(30% 0 40% 0)}}
@keyframes g2{0%,86%,100%{transform:none;clip-path:inset(0)}89%{transform:translate(4px,-2px);clip-path:inset(50% 0 20% 0)}92%{transform:translate(-5px,1px);clip-path:inset(5% 0 70% 0)}95%{transform:translate(3px,0);clip-path:inset(70% 0 5% 0)}}
</style>
```
