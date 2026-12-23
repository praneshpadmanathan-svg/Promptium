# Circle Annotation (Text)

> A loose hand-drawn loop draws itself around one word in a sentence, like a note in the margin.

Source: https://promptium-jet.vercel.app/fx/circle-annotate.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circle-annotate · Library: https://promptium-jet.vercel.app

Tags: text, svg, annotation, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `span.c`: the word to circle
- `path d`: shape of the loop
- `stroke`: pen color

## Code

```html
<p>The <span class="c">one<svg viewBox="0 0 120 60" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M96 8 C 70 0, 18 4, 8 26 C 0 46, 40 58, 72 54 C 104 50, 120 36, 112 20 C 106 10, 88 6, 70 7"/></svg></span> thing that matters.</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
p{margin:0 8vw;font-size:9vmin;font-weight:700;letter-spacing:-.03em;text-align:center}.c{position:relative;display:inline-block}.c svg{position:absolute;left:-30%;top:-28%;width:160%;height:156%;overflow:visible;pointer-events:none}.c path{fill:none;stroke:#ff453a;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:a 5s cubic-bezier(.6,0,.3,1) infinite}@keyframes a{0%,8%{stroke-dashoffset:1;opacity:1}38%,84%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
