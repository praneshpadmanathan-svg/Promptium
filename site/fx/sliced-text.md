# Sliced Text (Text)

> A heavy word is cut along its middle; the halves slide apart sideways along a hairline and rejoin.

Source: https://promptium-jet.vercel.app/fx/sliced-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sliced-text · Library: https://promptium-jet.vercel.app

Tags: text, clip-path, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateX`: how far the halves separate
- `clip-path 50%`: height of the cut
- `lower half color`: #64d2ff in keyframes b

## Code

```html
<div class="s"><h1 class="t">Divide</h1><h1 class="b" aria-hidden="true">Divide</h1><i></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.s{position:relative;display:grid}h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}.s h1{grid-area:1/1;font-size:20vmin;font-weight:800;line-height:1}.t{clip-path:inset(-10% -10% 50% -10%);animation:a 4.4s cubic-bezier(.77,0,.18,1) infinite}.b{clip-path:inset(50% -10% -10% -10%);animation:b 4.4s cubic-bezier(.77,0,.18,1) infinite}.s i{position:absolute;left:-6%;right:-6%;top:50%;height:1px;background:#ffffff55;transform:scaleX(0);animation:l 4.4s cubic-bezier(.77,0,.18,1) infinite}@keyframes a{0%,22%,86%,100%{transform:none}40%,70%{transform:translateX(-.18em)}}@keyframes b{0%,22%,86%,100%{transform:none;color:#f5f5f7}40%,70%{transform:translateX(.18em);color:#64d2ff}}@keyframes l{0%,18%,90%,100%{transform:scaleX(0)}38%,72%{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
