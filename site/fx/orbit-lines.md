# Orbit Lines (Backgrounds)

> Concentric dashed orbits turning at different speeds around a small glowing sun.

Source: https://promptium-jet.vercel.app/fx/orbit-lines.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#orbit-lines · Library: https://promptium-jet.vercel.app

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
<svg viewBox="-100 -100 200 200" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="sun"><stop offset="0" stop-color="#fff4d6"/><stop offset=".4" stop-color="#ffcf7a"/><stop offset="1" stop-color="#ff9f4a" stop-opacity="0"/></radialGradient></defs><circle r="14" fill="url(#sun)"/><g class="o" style="animation-duration:18s;animation-direction:normal"><circle r="12" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="1 2"/><circle cx="12" r="1.2" fill="#8ab4ff"/></g><g class="o" style="animation-duration:27s;animation-direction:reverse"><circle r="22" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="2 1.5"/></g><g class="o" style="animation-duration:36s;animation-direction:normal"><circle r="32" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="0.6 2.5"/><circle cx="32" r="2.2" fill="#ff9a8a"/></g><g class="o" style="animation-duration:45s;animation-direction:reverse"><circle r="42" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="3 1"/></g><g class="o" style="animation-duration:54s;animation-direction:normal"><circle r="52" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="1.5 3"/><circle cx="52" r="1.7" fill="#8ab4ff"/></g><g class="o" style="animation-duration:63s;animation-direction:reverse"><circle r="62" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="0.4 2"/><circle cx="62" r="2.2" fill="#ffd38a"/></g><g class="o" style="animation-duration:72s;animation-direction:normal"><circle r="72" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="2.5 1.2"/><circle cx="72" r="1.2" fill="#ff9a8a"/></g><g class="o" style="animation-duration:81s;animation-direction:reverse"><circle r="82" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".35" stroke-dasharray="1 2.2"/></g></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(circle,#101528,#05060c 75%)}svg{position:fixed;inset:0;width:100%;height:100%}.o{transform-origin:0 0;transform-box:view-box;animation:sp linear infinite}@keyframes sp{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
