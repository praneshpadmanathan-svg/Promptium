# Brilliant Gem Cursor (Cursor & Trails)

> The pointer becomes a small brilliant-cut gem seen from above, its facets catching light as it turns, scattering faint prismatic glints behind it.

Source: https://promptium-jet.vercel.app/fx/gem-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gem-cursor · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, gem, jewellery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22`: gem radius in px
- `.14 / .72`: follow spring and damping
- `hsl hues 195-245`: ice tone of the facets

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(circle at 50% 40%,#1a1f2e,#07080c 70%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const SP=[];let px=mx,py=my,vx=0,vy=0,rot=0,lx=mx,ly=my;
function poly(P,f){x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=f;x.fill();x.stroke()}
function pp(cx,cy,r,a){return [cx+Math.cos(a)*r,cy+Math.sin(a)*r]}
function sh(v,h){return `hsl(${h|0},26%,${(22+v*68)|0}%)`}
function gem(cx,cy,R,a){const T=[],M=[],G=[],O=[];for(let i=0;i<8;i++){const q=a+i*Math.PI/4;T.push(pp(cx,cy,R*.52,q));M.push(pp(cx,cy,R*.8,q+Math.PI/8));G.push(pp(cx,cy,R,q));O.push(pp(cx,cy,R,q+Math.PI/8))}
 x.strokeStyle='rgba(255,255,255,.28)';x.lineWidth=.5;
 for(let i=0;i<8;i++){const j=(i+1)%8,k=(i+7)%8,f=i*Math.PI/4;
  poly([T[i],M[k],G[i],M[i]],sh(.5+.5*Math.cos(f*2+rot*3),205+30*Math.sin(f+rot)));
  poly([M[i],G[i],O[i]],sh(.5+.5*Math.cos(f*5-rot),215));poly([M[i],O[i],G[j]],sh(.5+.5*Math.sin(f*5+rot*1.3),200));
  poly([T[i],T[j],M[i]],sh(.5+.5*Math.cos(f*3-rot*2),195+40*Math.cos(f*2-rot)))}
 poly(T,sh(.55+.35*Math.sin(rot*1.7),210))}
function star(r){x.beginPath();x.moveTo(0,-r*2);x.lineTo(r*.3,0);x.lineTo(0,r*2);x.lineTo(-r*.3,0);x.closePath();x.fill()}
function frame(){x.clearRect(0,0,W,H);vx=(vx+(mx-px)*.14)*.72;vy=(vy+(my-py)*.14)*.72;px+=vx;py+=vy;const sp=Math.hypot(vx,vy);rot+=RM?.004:.01+sp*.01;
 const mv=Math.hypot(mx-lx,my-ly);lx=mx;ly=my;if(mv>2&&SP.length<160)for(let k=0;k<Math.min(3,mv/8);k++)SP.push({x:px+(Math.random()-.5)*34,y:py+(Math.random()-.5)*34,h:Math.random()*360,l:1,s:1.5+Math.random()*4,a:Math.random()*.6});
 x.globalCompositeOperation='lighter';
 for(let i=SP.length-1;i>=0;i--){const s=SP[i];s.l-=RM?.03:.016;if(s.l<=0){SP.splice(i,1);continue}x.fillStyle=`hsla(${s.h|0},90%,78%,${s.l*.6})`;x.save();x.translate(s.x,s.y);x.rotate(s.a);star(s.s*s.l);x.rotate(Math.PI/2);star(s.s*s.l*.7);x.restore()}
 x.globalCompositeOperation='source-over';const g=x.createRadialGradient(px,py,0,px,py,60);g.addColorStop(0,'rgba(190,210,255,.18)');g.addColorStop(1,'rgba(190,210,255,0)');x.fillStyle=g;x.fillRect(px-60,py-60,120,120);
 gem(px,py,22,rot)}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
