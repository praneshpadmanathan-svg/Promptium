# Wireframe Pavilion (3D)

> A classical domed pavilion drawn in fine gold linework, steps, colonnade, entablature and lantern, turns slowly in 3D with depth-faded lines.

Source: https://promptium-jet.vercel.app/fx/wireframe-pavilion.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wireframe-pavilion · Library: https://promptium-jet.vercel.app

Tags: canvas, 3d, wireframe, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ring() / SEG`: the generated line model
- `6 depth buckets`: line brightness by distance
- `.00018`: turn speed

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#121b30,#05070d 75%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function proj(q,R,f){const s=f/(f+q[2]);return [W/2+q[0]*s*R,H/2+q[1]*s*R,s]}
const SEG=[];function ring(r,y,n=64){for(let i=0;i<n;i++){const a=i/n*6.2832,b=(i+1)/n*6.2832;SEG.push([[Math.cos(a)*r,y,Math.sin(a)*r],[Math.cos(b)*r,y,Math.sin(b)*r]])}}
ring(1.32,1);ring(1.22,.92);ring(1.12,.84);ring(1.02,.76);for(let i=0;i<14;i++){const a=i/14*6.2832,c=Math.cos(a),s=Math.sin(a);SEG.push([[c*.93,.76,s*.93],[c*.93,-.1,s*.93]],[[c*.86,.76,s*.86],[c*.86,-.1,s*.86]],[[c*.82,-.1,s*.82],[c*.97,-.1,s*.97]],[[c*.82,.76,s*.82],[c*.97,.76,s*.97]])}
ring(1,-.12);ring(1,-.24);ring(.9,-.24);for(let k=1;k<7;k++){const f=k/7*Math.PI/2;ring(.88*Math.cos(f),-.24-.78*Math.sin(f),48)}
for(let i=0;i<16;i++){const a=i/16*6.2832;for(let k=0;k<12;k++){const f0=k/12*Math.PI/2,f1=(k+1)/12*Math.PI/2,P=f=>[Math.cos(a)*.88*Math.cos(f),-.24-.78*Math.sin(f),Math.sin(a)*.88*Math.cos(f)];SEG.push([P(f0),P(f1)])}}
ring(.13,-1.02,16);ring(.13,-1.16,16);for(let i=0;i<8;i++){const a=i/8*6.2832;SEG.push([[Math.cos(a)*.13,-1.02,Math.sin(a)*.13],[Math.cos(a)*.13,-1.16,Math.sin(a)*.13]])}SEG.push([[0,-1.16,0],[0,-1.34,0]]);
function frame(t){x.clearRect(0,0,W,H);const sp=RM?.25:1,ay=t*.00018*sp+(mx/W-.5)*1.2,ax=.3+(my/H-.5)*.5,R=Math.min(W,H)*.33,B=[[],[],[],[],[],[]];
 for(const s of SEG){const a=rot(s[0],ay,ax),b=rot(s[1],ay,ax),z=(a[2]+b[2])/2,k=Math.max(0,Math.min(5,Math.floor((1-(z+1.4)/2.8)*6))),pa=proj(a,R,3.4),pb=proj(b,R,3.4);B[k].push(pa[0],pa[1]+R*.1,pb[0],pb[1]+R*.1)}
 B.forEach((L2,k)=>{x.strokeStyle=`rgba(226,197,143,${(.12+k*.15).toFixed(2)})`;x.lineWidth=.6+k*.12;x.beginPath();for(let i=0;i<L2.length;i+=4){x.moveTo(L2[i],L2[i+1]);x.lineTo(L2[i+2],L2[i+3])}x.stroke()})}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
