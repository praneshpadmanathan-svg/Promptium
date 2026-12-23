# Ocean Descent (Scroll)

> Scrolling dives from the sunlit surface into the deep: the water darkens from turquoise to black, light shafts fade, a depth gauge counts down and bioluminescent sparks appear in the dark.

Source: https://promptium-jet.vercel.app/fx/scroll-ocean-descent.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-ocean-descent · Library: https://promptium-jet.vercel.app

Tags: scroll, canvas, ocean, depth, storytelling

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `section heights`: scroll distance for each stage
- `progress()`: 0..1 progress through the pinned section
- `auto-scroll`: demo only; it stops on wheel, touch or key and can be deleted
- `ZONES`: depth labels and notes
- `COLS`: water colour from surface to abyss
- `glow count`: number of bioluminescent sparks

## Code

```html
<canvas id="c"></canvas><div class="gauge"><small>Depth</small><i><b></b></i><span id="dp">0 m</span></div><div class="w" id="w"><section class="z"><small>0 m</small><h2>Sunlight zone</h2><p>Light reaches everything here; kelp, shoals and warm colour.</p></section><section class="z"><small>200 m</small><h2>Twilight zone</h2><p>The blue thins to dusk. Eyes grow large; some animals glow.</p></section><section class="z"><small>1000 m</small><h2>Midnight zone</h2><p>No sunlight at all. The only light is made by living things.</p></section><section class="z"><small>4000 m</small><h2>The abyss</h2><p>Near freezing, crushing pressure, and soft, slow lights drifting by.</p></section></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}body{background:#06111d;color:#e8f3f5;font-family:Georgia,serif}#c{position:fixed;inset:0;width:100%;height:100%;display:block}.w{position:relative;z-index:1}.z{min-height:110vh;display:grid;align-content:center;padding:0 10vw;max-width:560px}.z small{font:500 1.4vmin system-ui;letter-spacing:.35em;text-transform:uppercase;opacity:.7}.z h2{margin:1vmin 0;font:400 7vmin/1 Georgia,serif}.z p{font-size:2.3vmin;line-height:1.6;opacity:.85}.gauge{position:fixed;right:5vmin;top:50%;transform:translateY(-50%);z-index:2;text-align:right;font:300 4.4vmin Georgia,serif}.gauge small{display:block;font:500 1.2vmin system-ui;letter-spacing:.3em;text-transform:uppercase;opacity:.6}.gauge i{display:block;width:2px;height:30vh;margin:2vmin 0 2vmin auto;background:linear-gradient(#ffffff55,#ffffff11);position:relative}.gauge i b{position:absolute;right:-4px;width:10px;height:10px;border-radius:50%;background:#7cf2e6;top:var(--g,0%);box-shadow:0 0 12px #7cf2e6}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const c=document.getElementById('c'),x=c.getContext('2d'),dp=document.getElementById('dp'),gb=document.querySelector('.gauge i');let d=1,w=0,h=0,G=[],B=[];
const COLS=[[64,190,200],[24,110,150],[8,40,80],[3,12,30],[1,3,10]];
function size(){d=Math.min(devicePixelRatio||1,2);w=c.width=innerWidth*d;h=c.height=innerHeight*d;G=Array.from({length:90},()=>({x:Math.random()*w,y:Math.random()*h,ph:Math.random()*9,s:.5+Math.random(),hue:Math.random()<.7?175:300}));B=Array.from({length:40},()=>({x:Math.random()*w,y:Math.random()*h,r:(1+Math.random()*3)*d,v:(.3+Math.random())*d}))}
function col(p){const f=p*(COLS.length-1),i=Math.min(COLS.length-2,Math.floor(f)),k=f-i;return COLS[i].map((v,j)=>Math.round(v+(COLS[i+1][j]-v)*k))}
function frame(t){t/=1000;const p=cl(scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight),0,1),[r,g,b]=col(p),[r2,g2,b2]=col(Math.min(1,p+.12));
 const gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,`rgb(${r},${g},${b})`);gr.addColorStop(1,`rgb(${r2},${g2},${b2})`);x.fillStyle=gr;x.fillRect(0,0,w,h);
 const sh=cl(1-p*3.5,0,1);if(sh>0){x.save();x.globalCompositeOperation='screen';for(let i=0;i<6;i++){const X=w*(.1+i*.17)+Math.sin(t*.3+i)*30*d;x.fillStyle=`rgba(200,250,255,${.06*sh})`;x.beginPath();x.moveTo(X,0);x.lineTo(X+60*d,0);x.lineTo(X+220*d,h);x.lineTo(X+80*d,h);x.fill()}x.restore()}
 const bb=cl(1-p*2.2,0,1);x.strokeStyle=`rgba(220,250,255,${.4*bb})`;x.lineWidth=d;for(const q of B){q.y-=q.v;if(q.y<-10)q.y=h+10;x.beginPath();x.arc(q.x+Math.sin(t+q.y*.01)*4*d,q.y,q.r,0,6.3);x.stroke()}
 const gl=cl((p-.45)/.4,0,1);if(gl>0){x.save();x.globalCompositeOperation='lighter';for(const q of G){q.x+=Math.sin(t*.2+q.ph)*.2*d;q.y+=Math.cos(t*.17+q.ph)*.15*d;const a=gl*(.4+.6*Math.max(0,Math.sin(t*.8+q.ph)));const rr=6*d*q.s,g2=x.createRadialGradient(q.x,q.y,0,q.x,q.y,rr);g2.addColorStop(0,`hsla(${q.hue},100%,75%,${a})`);g2.addColorStop(1,`hsla(${q.hue},100%,60%,0)`);x.fillStyle=g2;x.fillRect(q.x-rr,q.y-rr,rr*2,rr*2)}x.restore()}
 const m=Math.round(Math.pow(p,1.7)*4000);dp.textContent=m.toLocaleString('en-US')+' m';gb.style.setProperty('--g',(p*100).toFixed(1)+'%');if(!RM)requestAnimationFrame(frame)}
addEventListener('resize',size);size();frame(4000);if(RM)addEventListener('scroll',()=>requestAnimationFrame(frame));
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
