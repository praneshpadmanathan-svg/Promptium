# Serif Line Mask (Text)

> Three lines of light Garamond slide up out of hidden masks one after another, framed by a tracked eyebrow and a hairline rule.

Source: https://promptium-jet.vercel.app/fx/serif-line-mask.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#serif-line-mask · Library: https://promptium-jet.vercel.app

Tags: text, serif, mask, css-only, editorial

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `lines`: one <span class="ln"> per line
- `animation-delay`: .12s stagger between lines
- `cubic-bezier(.77,0,.18,1)`: the slow-fast-slow editorial ease

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><small>Collection N&deg;&nbsp;12</small><h1><span class="ln"><b>Time, kept</b></span><span class="ln"><b><i>beautifully</i></b></span><span class="ln"><b>by hand.</b></span></h1><hr></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
small{display:block;font:400 1.7vmin/1 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#c9a96e;margin-bottom:3.4vmin;animation:f 6.5s ease infinite backwards}
h1{margin:0;font:300 11vmin/1.02 'Cormorant Garamond',serif;letter-spacing:-.01em}
h1 i{font-style:italic;color:#e8d5b0}
.ln{display:block;overflow:hidden;padding:0 .1em .08em}
.ln b{display:block;font-weight:inherit;animation:u 6.5s cubic-bezier(.77,0,.18,1) infinite backwards}
.ln:nth-child(2) b{animation-delay:.12s}.ln:nth-child(3) b{animation-delay:.24s}
hr{width:16vmin;margin:4vmin auto 0;border:0;height:1px;background:#c9a96e;animation:r 6.5s cubic-bezier(.77,0,.18,1) infinite backwards .3s}
@keyframes u{0%{transform:translateY(112%)}18%,78%{transform:none}94%,100%{transform:translateY(-112%)}}
@keyframes r{0%{transform:scaleX(0)}22%,78%{transform:scaleX(1)}94%,100%{transform:scaleX(0)}}
@keyframes f{0%{opacity:0}20%,80%{opacity:1}96%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
