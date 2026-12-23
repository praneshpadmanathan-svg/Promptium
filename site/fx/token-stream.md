# Token Stream (Particles)

> Word tokens emerge one by one from a glowing slit as small labelled chips, drifting right in a gentle wave and fading, like a model writing.

Source: https://promptium-jet.vercel.app/fx/token-stream.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#token-stream · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, ai, text, tokens

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `W`: the sentence split into tokens
- `acc*5.5`: tokens per second
- `hue by length`: chip colour rule

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#06060b}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const W='The model reads every token , weighs the context around it , and writes the next word one small piece at a time .'.split(' ');
let P=[],k=0,acc=0,lt=0,n=0;
function frame(){const dt=Math.min(.05,Math.max(0,T-lt));lt=T;x.fillStyle='#06060b';x.fillRect(0,0,w,h);const sx=w*.1,cy=h/2;
 const g=x.createRadialGradient(sx,cy,0,sx,cy,h*.45);g.addColorStop(0,'rgba(124,108,255,.35)');g.addColorStop(1,'rgba(124,108,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 const lg=x.createLinearGradient(0,cy-h*.25,0,cy+h*.25);lg.addColorStop(0,'rgba(200,195,255,0)');lg.addColorStop(.5,'#fff');lg.addColorStop(1,'rgba(200,195,255,0)');x.fillStyle=lg;x.fillRect(sx-d,cy-h*.25,2*d,h*.5);
 acc+=dt*5.5;while(acc>1){acc--;const t=W[k++%W.length];n++;P.push({t,x:sx,y:cy+(R()-.5)*h*.06,vx:(1.1+R()*.5)*d,vy:(R()-.5)*.35*d,ph:R()*6,hue:t.length<3?190:(t.length>5?285:250),a:0})}
 x.font=`500 ${Math.round(13*d)}px ui-monospace,Menlo,monospace`;x.textBaseline='middle';
 for(let j=P.length-1;j>=0;j--){const p=P[j];p.x+=p.vx;p.y+=p.vy+Math.sin(T*1.6+p.ph)*.35*d;const u=(p.x-sx)/(w*.9);p.a=Math.min(1,u*8)*Math.min(1,(1-u)*3);if(u>1){P.splice(j,1);continue}
  const tw=x.measureText(p.t).width,bw=tw+14*d,bh=22*d;x.globalAlpha=Math.max(0,p.a);x.fillStyle=`hsla(${p.hue},60%,16%,.9)`;x.beginPath();x.roundRect(p.x,p.y-bh/2,bw,bh,6*d);x.fill();
  x.strokeStyle=`hsla(${p.hue},90%,72%,.6)`;x.lineWidth=d;x.stroke();x.fillStyle='#ecebff';x.fillText(p.t,p.x+7*d,p.y+d*.5)}
 x.globalAlpha=1;x.fillStyle='rgba(170,170,200,.7)';x.font=`500 ${Math.round(11*d)}px ui-monospace,Menlo,monospace`;x.textAlign='right';x.fillText(`${n} tokens \u00b7 5.5/s`,w-20*d,24*d);x.textAlign='left'}
function still(){for(let i=0;i<200;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
