# Unfolding Verse (Text)

> A four-line poem unfolds line by line like a folded card opening toward you, with indented couplets and tiny line numbers in the margin.

Source: https://promptium-jet.vercel.app/fx/verse-unfold.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#verse-unfold · Library: https://promptium-jet.vercel.app

Tags: text, serif, poem, 3d, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `poem lines`: one <p> per line; add class="in" to indent
- `--i`: order of each line
- `rotateX(-82deg)`: how folded a line starts

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital@1&family=Jost:wght@500&display=swap" rel="stylesheet">

<div class="v"><small>I.</small><p style="--i:0"><em>01</em>Light pools along the marble floor,</p><p style="--i:1" class="in"><em>02</em>a clock keeps counsel with the dark,</p><p style="--i:2"><em>03</em>and somewhere past the open door</p><p style="--i:3" class="in"><em>04</em>the evening sets its quiet mark.</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3eee4;color:#2a241c;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.v{perspective:800px;margin-left:10vmin;font:italic 400 5vmin/1.55 'EB Garamond',serif;color:#2a241c}
.v small{display:block;font:500 1.8vmin 'Jost',sans-serif;letter-spacing:.35em;color:#9c7a3c;margin-bottom:2vmin}
.v p{margin:0;position:relative;transform-origin:50% 0;animation:u 9s cubic-bezier(.2,.7,.2,1) infinite backwards;animation-delay:calc(var(--i)*.55s)}
.v p.in{padding-left:2.2em}
.v em{position:absolute;left:-3.4em;top:.62em;font:500 1.4vmin 'Jost',sans-serif;letter-spacing:.2em;color:#b49a6a}
.v p.in em{left:-3.4em}
@keyframes u{0%{opacity:0;transform:rotateX(-82deg) translateY(.2em);filter:blur(3px)}14%,76%{opacity:1;transform:none;filter:none}90%,100%{opacity:0;transform:translateY(-.25em);filter:blur(2px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
