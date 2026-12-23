# Sparkle Trail (Cursor & Trails)

> Tiny stars burst from the pointer and fall away with gravity, twinkling as they fade.

Source: https://promptium-jet.vercel.app/fx/sparkle-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sparkle-trail · Library: https://promptium-jet.vercel.app

Tags: cursor, particles, playful, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PER_FRAME`: sparkles spawned per frame
- `GRAVITY`: fall speed
- `COLORS`: palette

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0c0a1a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,p=[],m={x:0,y:0},auto=true;
const PER_FRAME=3,GRAVITY=.06,COLORS=['#fff','#ffd36e','#ff8fd8','#8fd3ff'];
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();
addEventListener('pointermove',e=>{auto=false;m.x=e.clientX*d;m.y=e.clientY*d});
function star(cx,cy,r){x.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,rr=i%2?r*.35:r;x.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr)}x.fill()}
(function loop(t){t/=1000;if(auto){m.x=w/2+Math.cos(t*1.2)*w*.3;m.y=h/2+Math.sin(t*2.4)*h*.22}
 for(let i=0;i<PER_FRAME;i++)p.push({x:m.x,y:m.y,vx:(Math.random()-.5)*3*d,vy:(Math.random()-1)*2*d,life:1,r:(2+Math.random()*4)*d,c:COLORS[Math.random()*COLORS.length|0]});
 x.clearRect(0,0,w,h);for(const s of p){s.vy+=GRAVITY*d;s.x+=s.vx;s.y+=s.vy;s.life-=.018;x.globalAlpha=Math.max(0,s.life)*(.6+.4*Math.sin(t*20+s.r));x.fillStyle=s.c;star(s.x,s.y,s.r*s.life)}
 p=p.filter(s=>s.life>0);x.globalAlpha=1;requestAnimationFrame(loop)})(0);
</script>
```
