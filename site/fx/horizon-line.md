# Horizon Line (Backgrounds)

> A minimal night hero: one thin, luminous horizon line glowing gold between a dark sky and its faint reflection.

Source: https://promptium-jet.vercel.app/fx/horizon-line.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#horizon-line · Library: https://promptium-jet.vercel.app

Tags: css, background, minimal, light, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.l gradient`: line colour
- `b duration`: breathing speed
- `.g`: glow size

## Code

```html
<i class="g"></i><i class="r"></i><i class="l"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#030407,#080b13 49.8%,#0d1018 50%,#050608 51%,#020203)}.l{position:fixed;left:0;right:0;top:50%;height:1px;margin-top:-.5px;background:linear-gradient(90deg,#0000,#f3e4c8 30%,#fff 50%,#f3e4c8 70%,#0000);box-shadow:0 0 12px 1px #f3e4c899,0 0 60px 6px #c9a96e33;animation:b 7s ease-in-out infinite alternate}.g{position:fixed;left:-10%;right:-10%;top:50%;height:60vh;margin-top:-30vh;background:radial-gradient(50% 18% at 50% 50%,#c9a96e2e,#0000 70%);animation:b 7s ease-in-out infinite alternate}.r{position:fixed;left:20%;right:20%;top:50%;height:30vh;background:linear-gradient(#c9a96e18,#0000);filter:blur(8px)}@keyframes b{from{opacity:.6;transform:scaleX(.85)}to{opacity:1;transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
