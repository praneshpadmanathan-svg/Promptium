# Vapor Letters (Text)

> Letters of an italic Bodoni word drift up and dissolve into mist one by one, then condense back out of the haze, over slowly moving fog.

Source: https://promptium-jet.vercel.app/fx/vapor-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#vapor-letters · Library: https://promptium-jet.vercel.app

Tags: text, blur, mist, letters, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--dx / --d`: drift and delay of each letter
- `blur(12px)`: how misty letters become
- `fog colors`: #5b4a70 haze

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@1,400&family=Jost:wght@400&display=swap" rel="stylesheet">

<i class="fog a"></i><i class="fog b"></i><div class="w"><h1 aria-label="Brume"><span class="l" style="--dx:0.02em;--d:0.73s">B</span><span class="l" style="--dx:0.32em;--d:0.26s">r</span><span class="l" style="--dx:0.19em;--d:0.63s">u</span><span class="l" style="--dx:0.11em;--d:0.10s">m</span><span class="l" style="--dx:-0.33em;--d:0.35s">e</span></h1><p>A mist of iris and cedar</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#120d18;color:#ece6f5;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fog{position:fixed;width:80vmax;height:50vmax;border-radius:50%;background:radial-gradient(closest-side,#5b4a7033,transparent);filter:blur(30px);animation:fg 22s ease-in-out infinite alternate}
.fog.a{left:-30vmax;top:10vh}.fog.b{right:-30vmax;bottom:-10vh;animation-duration:28s;animation-direction:alternate-reverse}
.w{position:relative;text-align:center}
h1{margin:0;font:italic 400 20vmin/1.1 'Bodoni Moda',serif;color:#ece6f5}
.l{display:inline-block;animation:v 7s ease-in-out infinite;animation-delay:var(--d)}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9a90ad}
@keyframes v{0%,38%{transform:none;filter:blur(0);opacity:1}58%{transform:translate(var(--dx),-.55em) scale(1.12);filter:blur(12px);opacity:0}60%{transform:translateY(.25em);filter:blur(10px);opacity:0}84%,100%{transform:none;filter:blur(0);opacity:1}}
@keyframes fg{to{transform:translate(30vmax,-6vh) scale(1.2)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
