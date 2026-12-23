# Data Flow Lines (Backgrounds)

> Six curved wires feed glowing pulses into a central core chip, which flashes and sends them on along six wires to the other side.

Source: https://promptium-jet.vercel.app/fx/data-flow-lines.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#data-flow-lines · Library: https://promptium-jet.vercel.app

Tags: canvas, data, lines, tech, flow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `n = 6`: wires per side
- `p.v`: pulse speed
- `hue 250 / 190`: incoming and outgoing pulse colours

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05060c}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let A=[],B=[],Q=[],flash=0,cw=0,ch=0;
onsize=()=>{A=[];B=[];Q=[];const cx=w/2,cy=h/2,n=6;cw=Math.min(w*.18,170*d);ch=cw*.62;
 for(let i=0;i<n;i++){const y=h*(.14+.72*i/(n-1)),o=(i-(n-1)/2)*ch*.13;
  A.push([[w*.05,y],[w*.28,y],[cx-cw*1.3,cy+o],[cx-cw/2,cy+o]]);B.push([[cx+cw/2,cy+o],[cx+cw*1.3,cy+o],[w*.72,y],[w*.95,y]])}
 for(let k=0;k<5;k++)Q.push({c:A[k%6],t:R(),v:.25+R()*.2,hue:250,side:0})};
const bz=(P,t)=>{const u=1-t;return[u*u*u*P[0][0]+3*u*u*t*P[1][0]+3*u*t*t*P[2][0]+t*t*t*P[3][0],u*u*u*P[0][1]+3*u*u*t*P[1][1]+3*u*t*t*P[2][1]+t*t*t*P[3][1]]};
let lt=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#05060c';x.fillRect(0,0,w,h);const cx=w/2,cy=h/2;
 x.lineWidth=d;x.strokeStyle='rgba(255,255,255,.08)';for(const P of A.concat(B)){x.beginPath();x.moveTo(...P[0]);x.bezierCurveTo(...P[1],...P[2],...P[3]);x.stroke()}
 for(const P of A.concat(B)){const e=A.includes(P)?P[0]:P[3];x.strokeStyle='rgba(255,255,255,.25)';x.fillStyle='#05060c';x.beginPath();x.arc(e[0],e[1],4*d,0,7);x.fill();x.stroke()}
 if(R()<.04&&Q.length<16)Q.push({c:A[R()*6|0],t:0,v:.25+R()*.25,hue:250,side:0});
 x.globalCompositeOperation='lighter';x.lineCap='round';
 for(let j=Q.length-1;j>=0;j--){const q=Q[j];q.t+=q.v*dt;if(q.t>=1){Q.splice(j,1);if(!q.side){flash=1;Q.push({c:B[R()*6|0],t:0,v:.25+R()*.25,hue:190,side:1})}continue}
  for(let k=0;k<14;k++){const tt=q.t-k*.012;if(tt<0)break;const p=bz(q.c,tt),a=(1-k/14);x.fillStyle=`hsla(${q.hue},100%,${70+a*15}%,${a*.8})`;x.beginPath();x.arc(p[0],p[1],(1+a*2.4)*d,0,7);x.fill()}}
 x.globalCompositeOperation='source-over';flash*=.93;
 x.save();x.shadowColor=`rgba(124,108,255,${.35+flash*.6})`;x.shadowBlur=(30+flash*50)*d;x.fillStyle='#0c0e1c';x.beginPath();x.roundRect(cx-cw/2,cy-ch/2,cw,ch,14*d);x.fill();x.restore();
 const sg=x.createLinearGradient(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2);sg.addColorStop(0,'#8b7cff');sg.addColorStop(1,'#22d3ee');x.strokeStyle=sg;x.lineWidth=1.2*d;x.beginPath();x.roundRect(cx-cw/2,cy-ch/2,cw,ch,14*d);x.stroke();
 x.fillStyle=`rgba(230,232,255,${.75+flash*.25})`;x.font=`600 ${Math.round(ch*.2)}px ui-monospace,Menlo,monospace`;x.textAlign='center';x.textBaseline='middle';x.fillText('core',cx,cy);
 x.fillStyle='rgba(160,165,200,.6)';x.font=`500 ${Math.round(ch*.1)}px ui-monospace,Menlo,monospace`;x.fillText(`${(1200+Math.sin(T)*80|0)} req/s`,cx,cy+ch*.25)}
function still(){for(let i=0;i<90;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
