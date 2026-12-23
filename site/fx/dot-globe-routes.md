# Dot Globe Routes (3D)

> A rotating globe of dotted pseudo-continents with elevated arcs flying between points, glowing heads tracing each route and pings landing at the ends.

Source: https://promptium-jet.vercel.app/fx/dot-globe-routes.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dot-globe-routes · Library: https://promptium-jet.vercel.app

Tags: 3d, canvas, globe, network, data

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `land()`: noise that decides which dots form land
- `.05`: chance of launching a new route each frame
- `lift .35`: how high arcs rise above the surface

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#04040a}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],A=[];const land=(x,y,z)=>Math.sin(x*3.1+1)*Math.cos(y*2.7)+Math.sin(z*3.7+x*1.3)*.8+Math.cos(y*5.1+z*2.)*.35>.35;
onsize=()=>{P=[];for(let i=0;i<4200;i++){const y=1-i/4199*2,r=Math.sqrt(1-y*y),a=i*2.39996,p=[Math.cos(a)*r,y,Math.sin(a)*r];if(land(...p))P.push(p)};A=[]};
const slerp=(a,b,t)=>{const dt=Math.max(-1,Math.min(1,a[0]*b[0]+a[1]*b[1]+a[2]*b[2])),om=Math.acos(dt)||1e-4,s=Math.sin(om),k1=Math.sin((1-t)*om)/s,k2=Math.sin(t*om)/s;return[a[0]*k1+b[0]*k2,a[1]*k1+b[1]*k2,a[2]*k1+b[2]*k2]};
function frame(){x.fillStyle='#04040a';x.fillRect(0,0,w,h);const S=Math.min(w,h)*.36,cx=w/2,cy=h/2,ay=T*.18,ca=Math.cos(ay),sa=Math.sin(ay),tl=.32,cb=Math.cos(tl),sb=Math.sin(tl);
 const pr=p=>{const X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb,Z2=p[1]*sb+Z*cb;const k=3/(3.6-Z2);return[cx+X*S*k,cy+Y*S*k,Z2]};
 const g=x.createRadialGradient(cx,cy,S*.9,cx,cy,S*1.35);g.addColorStop(0,'rgba(99,102,241,.28)');g.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='#090914';x.beginPath();x.arc(cx,cy,S*3/3.6*1.0,0,7);x.fill();
 for(const p of P){const[a,b,z]=pr(p);if(z<-.05)continue;x.fillStyle=`rgba(165,180,252,${.12+z*.7})`;x.fillRect(a,b,(1+z)*d,(1+z)*d)}
 if(R()<.05&&A.length<14){const a=P[R()*P.length|0],b=P[R()*P.length|0];A.push({a,b,t0:T,du:1.6+R()*1.2,hue:R()<.5?190:300})}
 x.lineCap='round';for(let i=A.length-1;i>=0;i--){const q=A[i],k=(T-q.t0)/q.du;if(k>1.6){A.splice(i,1);continue}const head=Math.min(1,k),tail=Math.max(0,Math.min(1,k-.45)),N=40;
  const om=Math.acos(Math.max(-1,Math.min(1,q.a[0]*q.b[0]+q.a[1]*q.b[1]+q.a[2]*q.b[2]))),lift=.35*om/3;
  x.beginPath();let first=true;for(let j=0;j<=N;j++){const t=tail+(head-tail)*j/N,p=slerp(q.a,q.b,t),e=1+Math.sin(t*Math.PI)*lift,v=pr([p[0]*e,p[1]*e,p[2]*e]);first?x.moveTo(v[0],v[1]):x.lineTo(v[0],v[1]);first=false}
  x.strokeStyle=`hsla(${q.hue},95%,70%,.85)`;x.lineWidth=1.6*d;x.stroke();
  if(k<1){const p=slerp(q.a,q.b,head),e=1+Math.sin(head*Math.PI)*lift,v=pr([p[0]*e,p[1]*e,p[2]*e]);x.fillStyle='#fff';x.beginPath();x.arc(v[0],v[1],2.4*d,0,7);x.fill()}
  else{const v=pr(q.b),u=(k-1)/.6;if(v[2]>0){x.strokeStyle=`hsla(${q.hue},95%,75%,${1-u})`;x.lineWidth=1.2*d;x.beginPath();x.arc(v[0],v[1],(2+u*14)*d,0,7);x.stroke()}}}}
function still(){for(let i=0;i<90;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
