# Globe Ping (Loaders)

> A small dotted globe turns slowly while location pings ripple on its visible face, under a Finding the nearest region status line.

Source: https://promptium-jet.vercel.app/fx/globe-ping.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#globe-ping · Library: https://promptium-jet.vercel.app

Tags: loader, globe, canvas, network, 3d

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `520`: dots on the globe
- `.04`: chance of a new ping each frame
- `t*.5`: rotation speed

## Code

```html
<canvas id="g" width="200" height="200"></canvas><p>Finding the nearest region<span>.</span><span>.</span><span>.</span></p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
canvas{width:120px;height:120px}p{margin:14px 0 0;font:500 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#9a9ab0;text-align:center}p span{animation:dt 1.2s infinite}p span:nth-child(2){animation-delay:.2s}p span:nth-child(3){animation-delay:.4s}@keyframes dt{0%,60%,100%{opacity:.2}30%{opacity:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const c=document.getElementById('g'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);c.width=c.height=120*d;const S=120*d,R0=S*.42,P=[],G=[];
for(let i=0;i<520;i++){const y=1-i/519*2,r=Math.sqrt(1-y*y),a=i*2.39996;P.push([Math.cos(a)*r,y,Math.sin(a)*r])}
function frame(t){t/=1000;x.clearRect(0,0,S,S);const ay=t*.5,ca=Math.cos(ay),sa=Math.sin(ay),tl=.35,cb=Math.cos(tl),sb=Math.sin(tl);
 const pr=p=>{const X=p[0]*ca-p[2]*sa,Z=p[0]*sa+p[2]*ca,Y=p[1]*cb-Z*sb,Z2=p[1]*sb+Z*cb;return[S/2+X*R0,S/2+Y*R0,Z2]};
 const g=x.createRadialGradient(S/2,S/2,R0*.6,S/2,S/2,R0*1.15);g.addColorStop(0,'rgba(99,102,241,0)');g.addColorStop(.85,'rgba(99,102,241,.25)');g.addColorStop(1,'rgba(99,102,241,0)');x.fillStyle=g;x.fillRect(0,0,S,S);
 for(const p of P){const[a,b,z]=pr(p);if(z<-.1)continue;x.fillStyle=`rgba(165,180,252,${.15+z*.6})`;x.beginPath();x.arc(a,b,(.6+z*.7)*d,0,7);x.fill()}
 if(Math.random()<.04)G.push({p:P[Math.random()*P.length|0],t});for(let i=G.length-1;i>=0;i--){const q=G[i],k=(t-q.t)/1.4;if(k>1){G.splice(i,1);continue}const[a,b,z]=pr(q.p);if(z<.1)continue;
  x.strokeStyle=`rgba(103,232,249,${(1-k)*z})`;x.lineWidth=1.2*d;x.beginPath();x.arc(a,b,(2+k*10)*d,0,7);x.stroke();x.fillStyle='#e0f2fe';x.beginPath();x.arc(a,b,1.6*d,0,7);x.fill()}}
if(RM)frame(3000);else(function l(t){frame(t);requestAnimationFrame(l)})(0);
</script>
```
