# Harp Strings (Cursor & Trails)

> Fine gold strings span the screen; the pointer bends them as it nears and plucks them as it crosses, leaving each one ringing and settling.

Source: https://promptium-jet.vercel.app/fx/harp-strings.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#harp-strings · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, physics, strings

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.09 / .976`: string tension and ring-out damping
- `38 (px)`: spacing between strings
- `.6`: how hard a crossing plucks

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,#18213a,#070a12 75%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const S=[];let pmx=mx;
function onSize(){S.length=0;const n=Math.max(8,Math.round(W/38));for(let i=0;i<n;i++)S.push({x:(i+.5)*W/n,a:0,v:0,yc:H/2,sd:1})}
function frame(){x.clearRect(0,0,W,H);const top=H*.12,bot=H*.88,inb=my>top&&my<bot;
 x.fillStyle='#c9a96e55';x.fillRect(W*.04,top-8,W*.92,1);x.fillRect(W*.04,bot+7,W*.92,1);
 for(const s of S){const dx=mx-s.x,sd=dx<0?-1:1;
  if(sd!==s.sd&&inb){s.v+=Math.max(-14,Math.min(14,(mx-pmx)*.6));s.yc=my}s.sd=sd;
  s.v+=-s.a*.09;s.v*=RM?.88:.976;s.a+=s.v;
  const near=inb&&Math.abs(dx)<60;if(near)s.yc+=(my-s.yc)*.2;
  const dd=s.a+(near?dx*(1-Math.abs(dx)/60)*.5:0),yy=Math.max(top+20,Math.min(bot-20,s.yc)),e=Math.min(1,Math.abs(dd)/14);
  x.strokeStyle=`rgba(${201+e*45|0},${169+e*55|0},${110+e*80|0},${.4+e*.55})`;x.lineWidth=1+e*.4;x.beginPath();x.moveTo(s.x,top);x.quadraticCurveTo(s.x+dd*2,yy,s.x,bot);x.stroke();
  x.fillStyle='#c9a96e';x.fillRect(s.x-1.5,top-7,3,6);x.fillRect(s.x-1.5,bot+1,3,6)}
 pmx=mx;x.fillStyle='#f3eee4';x.beginPath();x.arc(mx,my,3,0,7);x.fill()}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
