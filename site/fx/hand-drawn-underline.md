# Hand-drawn Underline (Text)

> A calm serif sentence gets marked up by hand: a double scribble underlines one word, a loose loop circles another, and an arrow points to a pencilled note.

Source: https://promptium-jet.vercel.app/fx/hand-drawn-underline.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hand-drawn-underline · Library: https://promptium-jet.vercel.app

Tags: text, svg, hand-drawn, underline, sketch

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#e2553f`: marker colour
- `scale="3.5"`: how shaky the hand is
- `animation-delay`: order of underline, circle, arrow and note

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;1,9..144,400&family=Caveat:wght@600&display=swap" rel="stylesheet">

<svg width="0" height="0" style="position:absolute"><filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="3.5"/></filter></svg><div class="w"><h1>We plant <span class="k">gardens<svg class="ul" viewBox="0 0 300 40" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M6 18 C 70 8, 160 26, 294 12"/><path pathLength="1" d="M24 30 C 110 22, 200 34, 282 24"/></svg></span><br>for people who <span class="k">listen<svg class="ci" viewBox="0 0 300 130" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M160 10 C 50 4, 4 44, 16 78 C 30 120, 252 124, 288 74 C 308 36, 226 2, 112 18"/></svg></span>.</h1><svg class="ar" viewBox="0 0 160 110" aria-hidden="true"><path pathLength="1" d="M150 100 C 120 60, 80 30, 18 22"/><path pathLength="1" d="M34 8 L 16 22 L 36 36"/></svg><span class="note">to the soil, mostly</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f6f1e4;color:#24302a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;padding:6vmin}
h1{margin:0;font:400 8.6vmin/1.18 'Fraunces',serif;letter-spacing:-.02em;color:#24302a}
.k{position:relative;display:inline-block;font-style:italic}
.k svg{position:absolute;overflow:visible;pointer-events:none;filter:url(#rough)}
.ul{left:-2%;bottom:-.18em;width:104%;height:.4em}.ci{left:-12%;top:-.2em;width:124%;height:1.4em}
svg path{fill:none;stroke:#e2553f;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1 1;stroke-dashoffset:1;vector-effect:non-scaling-stroke}
.ul path:nth-child(1){animation:dr 8s ease-in-out infinite .4s}.ul path:nth-child(2){animation:dr 8s ease-in-out infinite .75s}
.ci path{animation:dr 8s ease-in-out infinite 1.3s}
.ar{position:absolute;right:-4vmin;bottom:-10vmin;width:16vmin;filter:url(#rough)}.ar path{stroke-width:3.5}.ar path:nth-child(1){animation:dr 8s ease-in-out infinite 2.2s}.ar path:nth-child(2){animation:dr 8s ease-in-out infinite 2.6s}
.note{position:absolute;right:-26vmin;bottom:-14vmin;font:600 5vmin 'Caveat',cursive;color:#e2553f;transform:rotate(-6deg);animation:nt 8s ease infinite 2.8s backwards}
@keyframes dr{0%{stroke-dashoffset:1;opacity:1}12%,72%{stroke-dashoffset:0;opacity:1}84%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes nt{0%{opacity:0;transform:rotate(-6deg) translateY(6px)}8%,62%{opacity:1;transform:rotate(-6deg)}74%,100%{opacity:0}}
@media (max-aspect-ratio:1/1){.note{right:0;bottom:-18vmin}.ar{right:20vmin}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
