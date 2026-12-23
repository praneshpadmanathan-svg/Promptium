# Floating Blobs (Backgrounds)

> Large soft-edged color blobs floating behind content, perfect for landing pages.

Source: https://promptium-jet.vercel.app/fx/blobs-bg.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blobs-bg · Library: https://promptium-jet.vercel.app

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
<i class="b b1"></i><i class="b b2"></i><i class="b b3"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0d0b14}.b{position:fixed;border-radius:50%;filter:blur(40px);opacity:.7;animation:f 16s ease-in-out infinite alternate}.b1{width:40vmax;height:40vmax;background:#ff375f;left:-10%;top:-10%}.b2{width:35vmax;height:35vmax;background:#5e5ce6;right:-10%;bottom:-15%;animation-delay:-5s}.b3{width:25vmax;height:25vmax;background:#30d158;left:40%;top:40%;animation-delay:-10s}@keyframes f{50%{transform:translate(10vw,-8vh) scale(1.2)}100%{transform:translate(-6vw,10vh) scale(.9)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
