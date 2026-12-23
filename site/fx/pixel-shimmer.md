# Pixel Shimmer (Backgrounds)

> A field of soft pixels fading in and out under a slow wave of color.

Source: https://promptium-jet.vercel.app/fx/pixel-shimmer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pixel-shimmer · Library: https://promptium-jet.vercel.app

Tags: canvas, background, pixel, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `frame()`: drawing code that runs every frame
- `colors`: rgba / hsl values in the script
- `d`: pixel ratio, capped at 2 for speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#08090d}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random;let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;onsize()}addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let G=[],cs=16,cols=0,rows=0;onsize=()=>{cs=16*d;cols=Math.ceil(w/cs);rows=Math.ceil(h/cs);G=Array.from({length:cols*rows},()=>({a:0,t:R()*.4}))};
function frame(){x.clearRect(0,0,w,h);for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const q=G[j*cols+i];if(R()<.004)q.t=R()<.7?R()*.15:.25+R()*.45;q.a+=(q.t-q.a)*.03;const wv=.5+.5*Math.sin(i*.12+j*.08-T*.8);x.fillStyle=`hsla(${220+wv*40},70%,${55+wv*15}%,${q.a})`;x.fillRect(i*cs+d,j*cs+d,cs-2*d,cs-2*d)}}
size();(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
