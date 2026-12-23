# Brass Hourglass (Particles)

> Fine sand runs through the neck of a brass-framed hourglass, the lower mound slowly growing; when it empties the glass turns itself over.

Source: https://promptium-jet.vercel.app/fx/hourglass-sand.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#hourglass-sand · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, time, physics, luxury

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `C=40`: seconds per run
- `#d8b27a`: sand colour
- `prof()`: glass profile

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#0d0b09}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let G=[];
function prof(s){const nw=.06,b=Math.sin(Math.min(s/.78,1)*Math.PI/2);let v=nw+(1-nw)*Math.pow(b,.85);if(s>.86)v*=Math.sqrt(Math.max(0,1-((s-.86)/.14)**2));return v}
function glass(W,H){x.beginPath();for(let i=0;i<=40;i++){const s=1-i/40;x.lineTo(prof(s)*W,-s*H)}for(let i=1;i<=40;i++){const s=i/40;x.lineTo(prof(s)*W,s*H)}for(let i=1;i<=40;i++){const s=1-i/40;x.lineTo(-prof(s)*W,s*H)}for(let i=1;i<40;i++){const s=i/40;x.lineTo(-prof(s)*W,-s*H)}x.closePath()}
function frame(){const C=40,FL=C-3,u=T%C;let f,ang=0;if(u<FL)f=u/FL;else{f=1;G=[];const k=(u-FL)/3;ang=Math.PI*(k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2)}
 const H=Math.min(h*.36,w*.5),W=H*.55,cx=w/2,cy=h/2;
 const bg=x.createRadialGradient(cx,cy*.8,0,cx,cy,Math.max(w,h)*.7);bg.addColorStop(0,'#2a241c');bg.addColorStop(1,'#0b0a08');x.fillStyle=bg;x.fillRect(0,0,w,h);
 x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.ellipse(cx,cy+H*1.12,W*1.6,H*.07,0,0,7);x.fill();
 x.save();x.translate(cx,cy);x.rotate(ang);
 x.save();glass(W*.94,H*.97);x.clip();const sg=x.createLinearGradient(-W,0,W,0);sg.addColorStop(0,'#a9844f');sg.addColorStop(.45,'#e6c48e');sg.addColorStop(1,'#9a7646');x.fillStyle=sg;
 const lv=-H*.78*Math.pow(1-f,.7);if(f<1)x.fillRect(-W,lv,2*W,-lv+2*d);
 const ph=H*.62*Math.pow(f,.7);if(ph>0){x.beginPath();x.moveTo(-W,H);x.lineTo(-W,H-ph*.55);x.quadraticCurveTo(0,H-ph*1.45,W,H-ph*.55);x.lineTo(W,H);x.closePath();x.fill()}
 const flowing=u<FL&&f<.995,top=H-ph*1.0;if(flowing){x.fillRect(-.7*d,0,1.4*d,top);for(let i=0;i<3;i++)G.push({y:R()*top*.3,v:R()*2*d,xo:(R()-.5)*2.4*d})}
 x.fillStyle='#f0d6a4';for(let i=G.length-1;i>=0;i--){const g=G[i];g.v+=.15*d;g.y+=g.v;if(g.y>top){G.splice(i,1);continue}x.fillRect(g.xo,g.y,1.2*d,1.2*d)}
 x.restore();
 glass(W,H);x.fillStyle='rgba(255,255,255,.04)';x.fill();x.strokeStyle='rgba(255,245,230,.35)';x.lineWidth=1.4*d;x.stroke();
 x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=2*d;x.beginPath();for(let i=0;i<=12;i++){const s=.25+i/12*.5;x.lineTo(-prof(s)*W*.72,-s*H)}x.stroke();
 const cg=x.createLinearGradient(0,-H*1.1,0,-H);cg.addColorStop(0,'#5a3d22');cg.addColorStop(1,'#3a2614');x.fillStyle=cg;x.fillRect(-W*1.3,-H-H*.09,W*2.6,H*.09);x.fillRect(-W*1.3,H,W*2.6,H*.09);
 x.fillStyle='#c9a96e';x.fillRect(-W*1.3,-H-1.5*d,W*2.6,1.5*d);x.fillRect(-W*1.3,H,W*2.6,1.5*d);
 const pg=x.createLinearGradient(-3*d,0,3*d,0);pg.addColorStop(0,'#8a6a3a');pg.addColorStop(.5,'#e6cf9a');pg.addColorStop(1,'#7a5a2c');x.fillStyle=pg;for(const sx of [-1,1]){x.save();x.translate(sx*W*1.15,0);x.fillRect(-3*d,-H,6*d,2*H);x.restore()}
 x.restore()}
function still(){for(let i=0;i<1;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
