# Gold Leaf Reveal (Cursor & Trails)

> The pointer burnishes torn-edged patches of crinkled gold leaf through black lacquer; the leaf slowly tarnishes back to black.

Source: https://promptium-jet.vercel.app/fx/gold-leaf-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gold-leaf-reveal · Library: https://promptium-jet.vercel.app

Tags: canvas, cursor, reveal, gold

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `r 9..31`: size of each burnished patch
- `fc%6 / .05`: how fast the leaf tarnishes away
- `gradient stops`: gold tone of the leaf

## Code

```html
<canvas id="c"></canvas><h1 class="t">Gilded<br>by hand</h1>
<style>html,body{margin:0;height:100%;overflow:hidden;background:radial-gradient(ellipse at 50% 30%,#1b1814,#060505 70%)}canvas{display:block;width:100vw;height:100vh;touch-action:none}.t{position:fixed;inset:0;margin:0;display:grid;place-content:center;text-align:center;font:400 13vmin/.95 Georgia,Times New Roman,serif;color:#f3eee4;mix-blend-mode:difference;pointer-events:none}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W=innerWidth,H=innerHeight,mx=W/2,my=H/2,auto=true,down=false;
function size(){W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);if(typeof onSize==='function')onSize()}
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});addEventListener('pointerdown',e=>{down=true;mx=e.clientX;my=e.clientY});addEventListener('pointerup',()=>down=false);
function pt(t){if(!auto)return;const s=RM?.25:1;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
let G,gx,M,mc,T,tc,lx=mx,ly=my,fc=0;
function mk(){const o=document.createElement('canvas');o.width=W*d;o.height=H*d;const g=o.getContext('2d');g.setTransform(d,0,0,d,0,0);return [o,g]}
function onSize(){[G,gx]=mk();[M,mc]=mk();[T,tc]=mk();
 const lg=gx.createLinearGradient(0,0,W,H);lg.addColorStop(0,'#8a6a32');lg.addColorStop(.35,'#ecd394');lg.addColorStop(.6,'#b48a45');lg.addColorStop(1,'#f3dca2');gx.fillStyle=lg;gx.fillRect(0,0,W,H);
 for(let i=0;i<1500;i++){const px=Math.random()*W,py=Math.random()*H,r=6+Math.random()*26,a=Math.random()*6.28;gx.fillStyle=Math.random()<.5?'rgba(255,246,214,.1)':'rgba(90,60,20,.12)';gx.beginPath();for(let k=0;k<5;k++){const aa=a+k*1.26+Math.random()*.5,rr=r*(.5+Math.random()*.6);gx.lineTo(px+Math.cos(aa)*rr,py+Math.sin(aa)*rr)}gx.fill()}}
function frame(){const dx=mx-lx,dy=my-ly,n=Math.ceil(Math.hypot(dx,dy)/6);mc.globalCompositeOperation='source-over';mc.fillStyle='#fff';
 for(let i=0;i<=n;i++){const px=lx+dx*i/n||mx,py=ly+dy*i/n||my;for(let k=0;k<3;k++){const r=9+Math.random()*22,a=Math.random()*6.28,o=Math.random()*14;mc.beginPath();mc.arc(px+Math.cos(a)*o,py+Math.sin(a)*o,r,0,7);mc.fill()}}
 lx=mx;ly=my;if(++fc%6===0){mc.globalCompositeOperation='destination-out';mc.fillStyle=`rgba(0,0,0,${RM?.12:.05})`;mc.fillRect(0,0,W,H)}
 tc.globalCompositeOperation='copy';tc.drawImage(G,0,0,W,H);tc.globalCompositeOperation='destination-in';tc.drawImage(M,0,0,W,H);
 x.clearRect(0,0,W,H);x.drawImage(T,0,0,W,H)}
addEventListener('resize',size);size();(function L(t){pt(t);frame(t);requestAnimationFrame(L)})(0);
</script>
```
