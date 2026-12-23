# Midnight Silk (Backgrounds)

> Midnight-blue silk sheen: blurred bands of steel and navy turn slowly against each other like light moving over a draped fabric.

Source: https://promptium-jet.vercel.app/fx/midnight-silk.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#midnight-silk · Library: https://promptium-jet.vercel.app

Tags: css, background, fabric, dark, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `conic-gradient stops`: silk band colours
- `r duration`: turning speed (60s / 44s)
- `blur()`: softness

## Code

```html
<div class="l"></div><div class="l l2"></div><div class="v"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#060a16}.l{position:fixed;left:50%;top:50%;width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;background:conic-gradient(from 0deg,#0a1430,#1d2d5c,#0a1430 20%,#2b3f73 32%,#0b1532 45%,#16244d 60%,#33497f 72%,#0a1430 85%,#0a1430);filter:blur(40px);animation:r 60s linear infinite}.l2{background:conic-gradient(from 90deg at 40% 60%,#0000,#8fa6d826 10%,#0000 22%,#0000 50%,#c8d4f01f 58%,#0000 68%);mix-blend-mode:screen;animation-duration:44s;animation-direction:reverse;filter:blur(24px)}.v{position:fixed;inset:0;background:radial-gradient(ellipse at 50% 40%,#0000 30%,#03050cdd 100%)}@keyframes r{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
