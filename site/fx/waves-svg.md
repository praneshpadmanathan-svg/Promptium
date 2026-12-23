# Layered Waves (Backgrounds)

> Three translucent SVG waves rolling at different speeds along the bottom.

Source: https://promptium-jet.vercel.app/fx/waves-svg.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#waves-svg · Library: https://promptium-jet.vercel.app

Tags: css, pattern, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<svg class="w1" viewBox="0 0 2400 200" preserveAspectRatio="none"><path fill="#fff" d="M0 115 Q300 60 600 115 T1200 115 T1800 115 T2400 115 V200 H0Z"/></svg><svg class="w2" viewBox="0 0 2400 200" preserveAspectRatio="none"><path fill="#fff" d="M0 130 Q300 80 600 130 T1200 130 T1800 130 T2400 130 V200 H0Z"/></svg><svg class="w3" viewBox="0 0 2400 200" preserveAspectRatio="none"><path fill="#fff" d="M0 145 Q300 100 600 145 T1200 145 T1800 145 T2400 145 V200 H0Z"/></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#89f7fe,#66a6ff)}svg{position:fixed;left:0;bottom:0;width:200%;height:45%}.w1{animation:wv 12s linear infinite}.w2{animation:wv 8s linear infinite;opacity:.6}.w3{animation:wv 5s linear infinite;opacity:.4}@keyframes wv{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
