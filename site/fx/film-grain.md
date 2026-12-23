# Film Grain (Backgrounds)

> A subtle animated noise overlay that makes flat colors and gradients feel photographic.

Source: https://promptium-jet.vercel.app/fx/film-grain.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#film-grain · Library: https://promptium-jet.vercel.app

Tags: overlay, texture, canvas, subtle

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `OPACITY`: grain strength (default .08)
- `FPS`: grain refresh rate

## Code

```html
<div class="scene"><h1>Grain</h1></div><canvas id="grain"></canvas>
<style>
html,body{margin:0;height:100%;overflow:hidden}
.scene{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(circle at 30% 20%,#ff8a5c,#6a2cff 60%,#120a2a);color:#fff;font:600 12vmin/1 -apple-system,system-ui,sans-serif;letter-spacing:-.04em}
#grain{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;opacity:.08;mix-blend-mode:overlay}
</style>
<script>
const c=document.getElementById('grain'),x=c.getContext('2d');c.width=256;c.height=256;const FPS=24;let last=0;
const img=x.createImageData(256,256);
(function loop(t){if(t-last>1000/FPS){last=t;const a=img.data;for(let i=0;i<a.length;i+=4){const v=Math.random()*255;a[i]=a[i+1]=a[i+2]=v;a[i+3]=255}x.putImageData(img,0,0)}requestAnimationFrame(loop)})(0);
</script>
```
