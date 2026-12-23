# Wireframe Terrain (3D)

> Flying over rolling wireframe hills, rendered with simple 3D projection.

Source: https://promptium-jet.vercel.app/fx/terrain.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#terrain · Library: https://promptium-jet.vercel.app

Tags: 3d, css, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `perspective`: depth of the 3D camera
- `rotation speed`: animation duration
- `colors`: hex values

## Code

```html
<canvas id="c"></canvas>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#05020d}canvas{display:block;width:100vw;height:100vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h;function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();const N=40;(function l(t){t/=1000;x.clearRect(0,0,w,h);x.strokeStyle='#ff4fd8';x.lineWidth=d;for(let j=0;j<N;j++){x.beginPath();for(let i=0;i<=N;i++){const X=(i/N-.5)*4,Zw=j/N*4+.3,ZZ=Zw-(t*.6%(4/N));const Y=Math.sin(X*2+Zw*2+t*.6)*.15+Math.cos(X*3-Zw)*.1-.6;const k=1/Math.max(.2,ZZ);const sx=w/2+X*k*w*.25,sy=h*.35-Y*k*h*.35;i?x.lineTo(sx,sy):x.moveTo(sx,sy)}x.globalAlpha=1-j/N;x.stroke()}x.globalAlpha=1;requestAnimationFrame(l)})(0);
</script>
```
