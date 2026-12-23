# Scroll-Turned Ring (Scroll)

> A gold band set with a brilliant turns a full revolution as you scroll, lit with real-time shading and specular glints, while captions change beside it.

Source: https://promptium-jet.vercel.app/fx/scroll-turned-ring.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-turned-ring · Library: https://promptium-jet.vercel.app

Tags: scroll, canvas, 3d, jewellery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NU / NV`: band mesh resolution
- `R2*1.7`: band width
- `L`: light direction (specular uses the half vector)

## Code

```html
<header class="hd"><small>The Solitaire</small><h1>One full turn</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><canvas id="c"></canvas><div class="cal"><p class="on"><small>01</small>Eighteen-carat band</p><p><small>02</small>Brilliant cut, 58 facets</p><p><small>03</small>Set by hand in four claws</p></div></div></div><footer class="ft">Made to be turned in the light.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:340vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,#2a231a,#070605 70%)}canvas{position:absolute;inset:0;width:100%;height:100%}.cal{position:absolute;left:7vw;bottom:10vh;display:grid}.cal p{grid-area:1/1;margin:0;font:400 3.6vmin/1.2 Georgia,Times New Roman,serif;color:#efe2c4;opacity:0;transform:translateY(12px);transition:opacity .6s,transform .8s cubic-bezier(.2,.8,.2,1)}.cal p.on{opacity:1;transform:none}.cal small{display:block;font:500 10px system-ui;letter-spacing:.3em;color:#c9a96e;margin-bottom:8px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const c=document.getElementById('c'),x=c.getContext('2d'),w=document.getElementById('w'),P=[...document.querySelectorAll('.cal p')],dp=Math.min(devicePixelRatio,2);let W=1,H=1,k=0,ks=-1,cur=0;
function size(){W=c.clientWidth;H=c.clientHeight;c.width=W*dp;c.height=H*dp;x.setTransform(dp,0,0,dp,0,0);ks=-1}addEventListener('resize',size);size();
const NU=64,NV=12,R1=1,R2=.12,V=[],N=[],Q=[];
for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const u2=i/NU*6.2832,v=j/NV*6.2832,cu=Math.cos(u2),su=Math.sin(u2),cv=Math.cos(v),sv=Math.sin(v);V.push([(R1+R2*cv)*cu,(R1+R2*cv)*su,R2*1.7*sv]);N.push([cv*cu,cv*su,sv])}
for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const a=i*NV+j,b=((i+1)%NU)*NV+j,cc=((i+1)%NU)*NV+(j+1)%NV,dd=i*NV+(j+1)%NV;Q.push([a,b,cc,dd,0])}
const GV=[],GF=[],gy=-(R1+R2)-.02;for(let i=0;i<8;i++){const a=i/8*6.2832;GV.push([Math.cos(a)*.24,gy-.06,Math.sin(a)*.24])}for(let i=0;i<8;i++){const a=i/8*6.2832;GV.push([Math.cos(a)*.13,gy-.17,Math.sin(a)*.13])}GV.push([0,gy+.2,0]);
for(let i=0;i<8;i++){const j=(i+1)%8;GF.push([i,j,8+j,8+i]);GF.push([j,i,16])}GF.push([8,9,10,11,12,13,14,15]);
const L=[-.45,-.6,.66],Lm=Math.hypot(...L);L.forEach((v,i)=>L[i]=v/Lm);const Hh=[L[0],L[1],L[2]+1],Hm=Math.hypot(...Hh);Hh.forEach((v,i)=>Hh[i]=v/Hm);
function rot(p,ay,ax){const ca=Math.cos(ay),sa=Math.sin(ay),cb=Math.cos(ax),sb=Math.sin(ax);let X=p[0]*ca+p[2]*sa,Z=-p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb;Z=p[1]*sb+Z*cb;return [X,Y,Z]}
function draw(){const ay=ks*6.2832+.5,ax=.18+Math.sin(ks*Math.PI)*.22,Rr=Math.min(W,H)*.27,cx=W/2,cy=H*.54,f=4.5;x.clearRect(0,0,W,H);
 const sg=x.createRadialGradient(cx,cy+Rr*1.35,0,cx,cy+Rr*1.35,Rr*1.2);sg.addColorStop(0,'rgba(0,0,0,.55)');sg.addColorStop(1,'rgba(0,0,0,0)');x.save();x.translate(cx,cy+Rr*1.35);x.scale(1,.18);x.translate(-cx,-(cy+Rr*1.35));x.fillStyle=sg;x.fillRect(cx-Rr*1.3,cy,Rr*2.6,Rr*2.7);x.restore();
 const RV=V.map(p=>rot(p,ay,ax)),RN=N.map(p=>rot(p,ay,ax)),pr=q=>{const s=f/(f-q[2]);return [cx+q[0]*Rr*s,cy+q[1]*Rr*s]},polys=[];
 Q.forEach(q=>{let nx=0,ny=0,nz=0,z=0;for(let t=0;t<4;t++){const n=RN[q[t]];nx+=n[0];ny+=n[1];nz+=n[2];z+=RV[q[t]][2]}if(nz<-.2)return;const m=Math.hypot(nx,ny,nz);nx/=m;ny/=m;nz/=m;
  const df=Math.max(0,nx*L[0]+ny*L[1]+nz*L[2]),sp=Math.pow(Math.max(0,nx*Hh[0]+ny*Hh[1]+nz*Hh[2]),28),r=Math.min(255,201*(.22+.78*df)+255*sp),g=Math.min(255,158*(.22+.78*df)+240*sp),b=Math.min(255,88*(.22+.78*df)+200*sp);
  polys.push([z/4,[q[0],q[1],q[2],q[3]].map(i=>pr(RV[i])),`rgb(${r|0},${g|0},${b|0})`])});
 const RG=GV.map(p=>rot(p,ay,ax));GF.forEach((F2,fi)=>{const A=RG[F2[0]],B=RG[F2[1]],C2=RG[F2[2]];const u1=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],u2=[C2[0]-A[0],C2[1]-A[1],C2[2]-A[2]];let n=[u1[1]*u2[2]-u1[2]*u2[1],u1[2]*u2[0]-u1[0]*u2[2],u1[0]*u2[1]-u1[1]*u2[0]];
  let cxx=0,cyy=0,cz=0;F2.forEach(i=>{cxx+=RG[i][0];cyy+=RG[i][1];cz+=RG[i][2]});cxx/=F2.length;cyy/=F2.length;cz/=F2.length;const gc=rot([0,gy-.02,0],ay,ax);if(n[0]*(cxx-gc[0])+n[1]*(cyy-gc[1])+n[2]*(cz-gc[2])<0)n=n.map(v=>-v);const m=Math.hypot(...n)||1;n=n.map(v=>v/m);if(n[2]<0)return;
  const df=Math.max(0,n[0]*L[0]+n[1]*L[1]+n[2]*L[2]),sp=Math.pow(Math.max(0,n[0]*Hh[0]+n[1]*Hh[1]+n[2]*Hh[2]),40),fire=.5+.5*Math.sin(fi*2.1+ks*20),l=Math.min(98,20+df*35+fire*30+sp*60);
  polys.push([cz+.05,F2.map(i=>pr(RG[i])),`hsl(${205+fire*30|0},${30}%,${l|0}%)`])});
 polys.sort((a,b)=>a[0]-b[0]);x.lineJoin='round';polys.forEach(p=>{x.beginPath();p[1].forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.closePath();x.fillStyle=p[2];x.strokeStyle=p[2];x.lineWidth=.6;x.fill();x.stroke()})}
function u(){k=prog(w);const s=Math.min(2,Math.floor(k*3));if(s!==cur){cur=s;P.forEach((p,i)=>p.classList.toggle('on',i===s))}}
(function l(){if(Math.abs(k-ks)>.0004){ks+=(k-ks)*.12;draw()}requestAnimationFrame(l)})();addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
