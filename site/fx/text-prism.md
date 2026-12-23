# Text Prism (3D)

> A word inside a headline sits on a three-sided prism that tumbles to show the next word, pausing on each face.

Source: https://promptium-jet.vercel.app/fx/text-prism.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#text-prism · Library: https://promptium-jet.vercel.app

Tags: css, 3d, text, rotator

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.3464em`: prism depth: face height / (2 x tan 60deg)
- `words`: the three <b> faces
- `7.5s`: full cycle; each face holds about a quarter

## Code

```html
<h1>Ideas that <span class="pr"><span class="rt"><b>move</b><b>scale</b><b>last</b></span></span></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;padding:0 5vw;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:.28em;font-size:clamp(30px,7vw,72px);font-weight:700;letter-spacing:-.035em}
.pr{display:inline-block;width:3.1em;height:1.2em;perspective:9em}
.rt{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;animation:sp 7.5s cubic-bezier(.7,0,.2,1) infinite}
.rt b{position:absolute;inset:0;display:grid;place-items:center;border-radius:.16em;background:linear-gradient(#1f1f25,#131317);box-shadow:inset 0 0 0 1px #ffffff14;backface-visibility:hidden}
.rt b:nth-child(1){color:#64d2ff;transform:rotateX(0deg) translateZ(.3464em)}.rt b:nth-child(2){color:#ff9f0a;transform:rotateX(-120deg) translateZ(.3464em)}.rt b:nth-child(3){color:#30d158;transform:rotateX(-240deg) translateZ(.3464em)}
@keyframes sp{0%,26%{transform:translateZ(-.3464em) rotateX(0)}33%,59%{transform:translateZ(-.3464em) rotateX(120deg)}66%,92%{transform:translateZ(-.3464em) rotateX(240deg)}100%{transform:translateZ(-.3464em) rotateX(360deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
