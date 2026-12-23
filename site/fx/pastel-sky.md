# Pastel Sky (Backgrounds)

> Soft white clouds drifting across a pink and blue evening sky.

Source: https://promptium-jet.vercel.app/fx/pastel-sky.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pastel-sky · Library: https://promptium-jet.vercel.app

Tags: css, background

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
<i class="cl" style="top:8vh;animation-duration:70s;animation-delay:-10s;transform:scale(1)"></i><i class="cl" style="top:28vh;animation-duration:95s;animation-delay:-60s;transform:scale(0.7)"></i><i class="cl" style="top:48vh;animation-duration:80s;animation-delay:-30s;transform:scale(1.2)"></i><i class="cl" style="top:66vh;animation-duration:110s;animation-delay:-85s;transform:scale(0.8)"></i><i class="cl" style="top:18vh;animation-duration:120s;animation-delay:-5s;transform:scale(0.6)"></i><i class="cl" style="top:58vh;animation-duration:90s;animation-delay:-50s;transform:scale(1)"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#a8c8ec,#f3d9e4 75%,#fbe8d8)}.cl{position:fixed;width:40vmax;height:12vmax;border-radius:50%;background:#fff;filter:blur(28px);opacity:.75;animation:dr linear infinite}.cl::before{content:'';position:absolute;width:55%;height:140%;left:15%;top:-55%;border-radius:50%;background:inherit}@keyframes dr{from{transform:translateX(-50vmax)}to{transform:translateX(calc(100vw + 10vmax))}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
