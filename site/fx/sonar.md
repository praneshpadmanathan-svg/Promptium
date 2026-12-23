# Sonar (Backgrounds)

> Thin rings expanding from the center in a slow, steady pulse.

Source: https://promptium-jet.vercel.app/fx/sonar.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sonar · Library: https://promptium-jet.vercel.app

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
<i class="r"></i><i class="r"></i><i class="r"></i><i class="r"></i><i class="r"></i><i class="dot"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(circle,#0f1a22,#060a0d 70%)}.r{position:fixed;left:50%;top:50%;border-radius:50%;border:1px solid #6ee7d8;transform:translate(-50%,-50%);opacity:0;animation:s 6s cubic-bezier(.2,.6,.3,1) infinite}.r:nth-child(2){animation-delay:1.2s}.r:nth-child(3){animation-delay:2.4s}.r:nth-child(4){animation-delay:3.6s}.r:nth-child(5){animation-delay:4.8s}.dot{position:fixed;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#6ee7d8;box-shadow:0 0 20px #6ee7d8;animation:p 6s ease-in-out infinite}@keyframes s{0%{width:0;height:0;opacity:0}10%{opacity:.7}100%{width:150vmax;height:150vmax;opacity:0}}@keyframes p{0%,100%{transform:scale(1)}10%{transform:scale(1.5)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
