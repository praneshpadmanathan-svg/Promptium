# Variable Weight Wave (Fonts)

> A variable font that pulses smoothly from hairline to ultra-black, showing off its weight axis.

Source: https://promptium-jet.vercel.app/fx/font-variable-wave.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-variable-wave · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, pairing

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: the Google Fonts import; keep it in <head>
- `font-family`: heading and body fonts
- `colors`: background and text colors

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Roboto+Flex:wght@100..1000&family=Inter:wght@400&display=swap" rel="stylesheet">
<main><small>Roboto Flex + Inter</small><h1>Elastic</h1><p>A variable font that pulses smoothly from hairline to ultra-black, showing off its weight axis.</p></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#0b0b0f;color:#fff}
main{position:fixed;inset:0;display:grid;align-content:center;gap:2.4vmin;padding:0 9vw}
small{font:500 2.6vmin/1 'Inter',system-ui,sans-serif;color:#64d2ff;opacity:.9}
h1{margin:0;font-family:'Roboto Flex',sans-serif;font-weight:100..1000;font-size:12vmin;line-height:1;font-size:20vmin;font-weight:400;animation:vw 3s ease-in-out infinite}
p{margin:0;max-width:34em;font:400 3.3vmin/1.5 'Inter',system-ui,sans-serif;opacity:.75}
main>*{opacity:0;transform:translateY(14px);animation:in 1s cubic-bezier(.2,.8,.2,1) forwards}
h1{animation-delay:.12s}p{animation-delay:.24s}
@keyframes in{to{opacity:1;transform:none}}
@keyframes vw{0%,100%{font-weight:150}50%{font-weight:1000}}h1{opacity:1!important;transform:none!important}
</style>
```
