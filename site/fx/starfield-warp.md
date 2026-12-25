# Starfield Warp (Backgrounds)

> Stars streak toward the viewer from a vanishing point. Speeds up while the pointer is held down.

Source: https://promptium-jet.vercel.app/fx/starfield-warp.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#starfield-warp · Library: https://promptium-jet.vercel.app

Tags: canvas, space, particles, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `COUNT`: number of stars (default 600)
- `SPEED`: base speed
- `hold pointer`: boost to warp speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d');let w,h,stars=[],speed=2,target=2;const COUNT=600;
function size(){w=c.width=innerWidth*Math.min(devicePixelRatio||1,2);h=c.height=innerHeight*Math.min(devicePixelRatio||1,2)}
addEventListener('resize',size);size();
for(let i=0;i<COUNT;i++)stars.push({x:(Math.random()-.5)*w,y:(Math.random()-.5)*h,z:Math.random()*w});
addEventListener('pointerdown',()=>target=24);addEventListener('pointerup',()=>target=2);
(function loop(){speed+=(target-speed)*.05;x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,0,w,h);
 for(const s of stars){const pz=s.z;s.z-=speed*devicePixelRatio;if(s.z<1){s.z=w;s.x=(Math.random()-.5)*w;s.y=(Math.random()-.5)*h;continue}
  const k=128/s.z,pk=128/pz,sx=s.x*k+w/2,sy=s.y*k+h/2,px=s.x*pk+w/2,py=s.y*pk+h/2;
  x.strokeStyle=`rgba(255,255,255,${Math.min(1,1.2-s.z/w)})`;x.lineWidth=Math.max(.5,2-s.z/w*2)*devicePixelRatio;
  x.beginPath();x.moveTo(px,py);x.lineTo(sx,sy);x.stroke()}
 requestAnimationFrame(loop)})();
</script>
```
