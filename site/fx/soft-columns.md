# Soft Columns (Backgrounds)

> Rows of translucent gradient columns rising and falling like a calm equalizer.

Source: https://promptium-jet.vercel.app/fx/soft-columns.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#soft-columns · Library: https://promptium-jet.vercel.app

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
<i class="c" style="--h:220;animation-delay:-0.00s;animation-duration:6s"></i><i class="c" style="--h:225;animation-delay:-1.37s;animation-duration:9s"></i><i class="c" style="--h:230;animation-delay:-2.74s;animation-duration:7s"></i><i class="c" style="--h:235;animation-delay:-4.11s;animation-duration:10s"></i><i class="c" style="--h:240;animation-delay:-5.48s;animation-duration:8s"></i><i class="c" style="--h:245;animation-delay:-6.85s;animation-duration:6s"></i><i class="c" style="--h:250;animation-delay:-1.22s;animation-duration:9s"></i><i class="c" style="--h:255;animation-delay:-2.59s;animation-duration:7s"></i><i class="c" style="--h:260;animation-delay:-3.96s;animation-duration:10s"></i><i class="c" style="--h:265;animation-delay:-5.33s;animation-duration:8s"></i><i class="c" style="--h:270;animation-delay:-6.70s;animation-duration:6s"></i><i class="c" style="--h:275;animation-delay:-1.07s;animation-duration:9s"></i><i class="c" style="--h:280;animation-delay:-2.44s;animation-duration:7s"></i><i class="c" style="--h:285;animation-delay:-3.81s;animation-duration:10s"></i><i class="c" style="--h:290;animation-delay:-5.18s;animation-duration:8s"></i><i class="c" style="--h:295;animation-delay:-6.55s;animation-duration:6s"></i><i class="c" style="--h:300;animation-delay:-0.92s;animation-duration:9s"></i><i class="c" style="--h:305;animation-delay:-2.29s;animation-duration:7s"></i><i class="c" style="--h:310;animation-delay:-3.66s;animation-duration:10s"></i><i class="c" style="--h:315;animation-delay:-5.03s;animation-duration:8s"></i><i class="c" style="--h:320;animation-delay:-6.40s;animation-duration:6s"></i><i class="c" style="--h:325;animation-delay:-0.77s;animation-duration:9s"></i><i class="c" style="--h:330;animation-delay:-2.14s;animation-duration:7s"></i><i class="c" style="--h:335;animation-delay:-3.51s;animation-duration:10s"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{box-sizing:border-box;background:linear-gradient(#0d0c14,#1b1630);display:flex;align-items:flex-end;gap:.6vw;padding:0 2vw}.c{flex:1;height:40vh;border-radius:1vw 1vw 0 0;background:linear-gradient(hsl(var(--h) 80% 72% / .5),hsl(var(--h) 80% 60% / 0));transform-origin:bottom;animation:gr 7s ease-in-out infinite alternate}@keyframes gr{from{transform:scaleY(.35)}to{transform:scaleY(1.6)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
