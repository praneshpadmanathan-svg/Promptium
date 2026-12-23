# Pearl Strand (Loaders)

> Fourteen lustrous pearls on a silk thread swell and catch the light one after another around a small gold clasp.

Source: https://promptium-jet.vercel.app/fx/pearl-strand-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pearl-strand-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, jewellery, sequence

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `14 pearls / 25.714deg`: count and spacing (360 / count)
- `2.1s / .15s`: cycle and stagger
- `pearl gradient`: lustre and tint

## Code

```html
<div class="ps"><i style="--i:0"><b></b></i><i style="--i:1"><b></b></i><i style="--i:2"><b></b></i><i style="--i:3"><b></b></i><i style="--i:4"><b></b></i><i style="--i:5"><b></b></i><i style="--i:6"><b></b></i><i style="--i:7"><b></b></i><i style="--i:8"><b></b></i><i style="--i:9"><b></b></i><i style="--i:10"><b></b></i><i style="--i:11"><b></b></i><i style="--i:12"><b></b></i><i style="--i:13"><b></b></i><em></em></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#141210;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ps{position:relative;width:120px;height:120px}.ps::before{content:'';position:absolute;inset:12px;border-radius:50%;border:1px solid #ffffff18}.ps i{position:absolute;left:50%;top:50%;width:15px;height:15px;margin:-7.5px;transform:rotate(calc(var(--i)*25.714deg)) translateY(-48px)}.ps b{display:block;width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff 0 10%,#f6f0e8 26%,#ddd2c6 60%,#a99f96);box-shadow:inset -2px -2px 4px #b8a79a66,0 2px 4px #0006;animation:pe 2.1s ease-in-out infinite;animation-delay:calc(var(--i)*.15s - 2.1s)}@keyframes pe{0%,100%{transform:scale(.82);filter:brightness(.82)}18%{transform:scale(1.12);filter:brightness(1.12);box-shadow:inset -2px -2px 4px #b8a79a66,0 0 10px #fff6}40%{transform:scale(.9);filter:brightness(.9)}}.ps em{position:absolute;left:50%;top:2px;width:10px;height:6px;margin-left:-5px;border-radius:2px;background:linear-gradient(90deg,#8a6a32,#f1dca6,#8a6a32)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
