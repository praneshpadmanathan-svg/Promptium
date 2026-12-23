# Torus Ribbon (3D)

> A glowing ribbon looping through itself in 3D, drawn on canvas.

Source: https://promptium-jet.vercel.app/fx/torus-knot.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#torus-knot · Library: https://promptium-jet.vercel.app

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
body{background:#05050a}canvas{display:block;width:100vw;height:100vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h;function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();(function l(t){t/=1000;x.clearRect(0,0,w,h);const S=Math.min(w,h)*.16,pts=[];for(let i=0;i<=600;i++){const u=i/600*Math.PI*2,p=2,q=3,r=Math.cos(q*u)+2;let X=r*Math.cos(p*u),Y=r*Math.sin(p*u),Z=-Math.sin(q*u);const a=t*.5,X2=X*Math.cos(a)-Z*Math.sin(a),Z2=X*Math.sin(a)+Z*Math.cos(a);pts.push([w/2+X2*S,h/2+Y*S,Z2,u])}for(let i=1;i<pts.length;i++){const[a,b,z,u]=pts[i],[pa,pb]=pts[i-1];x.strokeStyle=`hsla(${u*57+t*40},90%,${55+z*12}%,${.6+z*.15})`;x.lineWidth=(5+z*2.5)*d;x.lineCap='round';x.beginPath();x.moveTo(pa,pb);x.lineTo(a,b);x.stroke()}requestAnimationFrame(l)})(0);
</script>
```
