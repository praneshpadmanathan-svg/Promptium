# Mother of Pearl (Backgrounds)

> Soft pearlescent pinks, mints and lavenders turning slowly under white highlights and the faint growth lines of nacre.

Source: https://promptium-jet.vercel.app/fx/mother-of-pearl.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#mother-of-pearl · Library: https://promptium-jet.vercel.app

Tags: css, background, iridescent, soft, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `conic-gradient stops`: pearl tints
- `r duration`: colour turn speed
- `repeating-radial-gradient`: nacre lines

## Code

```html
<i class="a"></i><i class="b"></i><i class="c"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#efe9e4}.a{position:fixed;inset:-25%;background:conic-gradient(from 30deg at 45% 55%,#f6d9e4,#dfe9f7,#e3f4ea,#f8efd9,#ead9f3,#f6d9e4);filter:blur(50px) saturate(115%);animation:r 40s linear infinite}.b{position:fixed;inset:-25%;background:radial-gradient(40% 30% at 30% 30%,#ffffffcc,#fff0 70%),radial-gradient(35% 25% at 70% 70%,#fffdfa99,#fff0 70%);mix-blend-mode:soft-light;animation:mv 18s ease-in-out infinite alternate}.c{position:fixed;inset:0;background:repeating-radial-gradient(circle at 40% 120%,#ffffff2a 0 2px,#0000 2px 14px);mix-blend-mode:overlay;opacity:.7}@keyframes r{to{transform:rotate(1turn)}}@keyframes mv{to{transform:translate(8%,6%)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
