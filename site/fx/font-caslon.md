# Old Style Classic (Fonts)

> A traditional old-style serif in its display and text cuts, made for literary and heritage pages.

Source: https://promptium-jet.vercel.app/fx/font-caslon.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-caslon · Library: https://promptium-jet.vercel.app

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
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display:wght@400&family=Libre+Caslon+Text:wght@400&display=swap" rel="stylesheet">
<main><small>Libre Caslon Display + Libre Caslon Text</small><h1>A Letter from the Coast</h1><p>A traditional old-style serif in its display and text cuts, made for literary and heritage pages.</p></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#f5efe3;color:#231a12}
main{position:fixed;inset:0;display:grid;align-content:center;gap:2.4vmin;padding:0 9vw}
small{font:500 2.6vmin/1 'Libre Caslon Text',system-ui,sans-serif;color:#7a4b2a;opacity:.9}
h1{margin:0;font-family:'Libre Caslon Display',serif;font-weight:400;font-size:12vmin;line-height:1;letter-spacing:-.01em;font-size:11vmin}
p{margin:0;max-width:34em;font:400 3.3vmin/1.5 'Libre Caslon Text',system-ui,sans-serif;opacity:.75}
main>*{opacity:0;transform:translateY(14px);animation:in 1s cubic-bezier(.2,.8,.2,1) forwards}
h1{animation-delay:.12s}p{animation-delay:.24s}
@keyframes in{to{opacity:1;transform:none}}

</style>
```
