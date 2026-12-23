# Living Weather Card (Cards)

> A weather card whose sky is alive: sunbeams turn, rain slants, snow drifts or clouds roll behind the reading, and the temperature counts to each new city as it cycles.

Source: https://promptium-jet.vercel.app/fx/card-living-weather.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-living-weather · Library: https://promptium-jet.vercel.app

Tags: card, weather, canvas, ambient, widget

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WX`: city, condition, temperature, caption
- `DROPS (90)`: rain and snow particle count
- `CYCLE (3400ms)`: demo interval

## Code

```html
<article class="wc" id="wc"><canvas id="cv" aria-hidden="true"></canvas><div class="in"><div><small id="cn">Now</small><h3 id="ct"></h3></div><div><div class="tp" aria-live="polite"><span id="tv">0</span><sup>&deg;</sup></div><p id="cp" style="margin:0;opacity:.85"></p></div><div class="nx" role="group" aria-label="City"><button aria-pressed="false" data-i="0">Larkhaven</button><button aria-pressed="false" data-i="1">Mistral</button><button aria-pressed="false" data-i="2">Frostmere</button><button aria-pressed="false" data-i="3">Oakridge</button></div></div></article>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0e1220;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.wc{position:relative;width:min(86vw,320px);height:400px;border-radius:30px;overflow:hidden;color:#fff;box-shadow:0 40px 70px -34px #000c;transition:background 1s;background:var(--sky)}.wc canvas{position:absolute;inset:0;width:100%;height:100%}.in{position:absolute;inset:0;padding:26px;display:flex;flex-direction:column;justify-content:space-between}.in small{font-size:12px;letter-spacing:.2em;text-transform:uppercase;opacity:.8}.in h3{margin:4px 0 0;font-size:24px;font-weight:600}.tp{font:200 96px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.06em;font-variant-numeric:tabular-nums}.tp sup{font-size:34px;vertical-align:top;margin-left:4px}.nx{display:flex;gap:6px}.nx button{flex:1;border:0;border-radius:12px;padding:8px 0;background:#ffffff22;color:#fff;font-size:12px;backdrop-filter:blur(6px)}.nx button[aria-pressed=true]{background:#ffffff55}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const WX=[["Larkhaven", "sun", 24, "Clear and bright"], ["Mistral Bay", "rain", 13, "Light rain"], ["Frostmere", "snow", -3, "Snow showers"], ["Oakridge", "cloud", 17, "Drifting cloud"]],SKY={sun:'linear-gradient(170deg,#3b8cff,#7cc4ff 60%,#ffd59a)',rain:'linear-gradient(170deg,#2b3550,#53627f)',snow:'linear-gradient(170deg,#7d93b8,#c7d4ea)',cloud:'linear-gradient(170deg,#5d7aa6,#a5b8d6)'};
const wc=$('#wc'),cv=$('#cv'),x=cv.getContext('2d'),tv=$('#tv');let W,H,dpr,mode='sun',cur=-1,temp=0,P=[],t=0;const DROPS=90;
function size(){dpr=Math.min(devicePixelRatio||1,2);const r=wc.getBoundingClientRect();W=cv.width=Math.max(1,r.width*dpr);H=cv.height=Math.max(1,r.height*dpr)}size();addEventListener('resize',size);
for(let i=0;i<DROPS;i++)P.push({x:Math.random(),y:Math.random(),s:.4+Math.random()*.6,p:Math.random()*6});
function set(i){if(i===cur)return;cur=i;const [c,m,tg,cap]=WX[i];mode=m;wc.style.setProperty('--sky',SKY[m]);$('#ct').textContent=c;$('#cp').textContent=cap;$$('.nx button').forEach((b,k)=>b.setAttribute('aria-pressed',k===i));
 const a=temp,t0=performance.now();(function st(now){const k=RM?1:Math.min(1,(now-t0)/900),e=1-Math.pow(1-k,3);temp=Math.round(lerp(a,tg,e));tv.textContent=temp;if(k<1)requestAnimationFrame(st)})(t0)}
function draw(){t+=RM?0:.016;x.clearRect(0,0,W,H);
 if(mode==='sun'){const cx=W*.78,cy=H*.18;x.save();x.translate(cx,cy);x.rotate(t*.15);for(let i=0;i<12;i++){x.rotate(Math.PI/6);const g=x.createLinearGradient(0,0,0,H*.7);g.addColorStop(0,'rgba(255,240,200,.35)');g.addColorStop(1,'rgba(255,240,200,0)');x.fillStyle=g;x.beginPath();x.moveTo(-8*dpr,0);x.lineTo(8*dpr,0);x.lineTo(40*dpr,H*.7);x.lineTo(-40*dpr,H*.7);x.fill()}x.restore();const g=x.createRadialGradient(cx,cy,0,cx,cy,60*dpr);g.addColorStop(0,'rgba(255,250,225,1)');g.addColorStop(.35,'rgba(255,230,160,.9)');g.addColorStop(1,'rgba(255,220,150,0)');x.fillStyle=g;x.beginPath();x.arc(cx,cy,60*dpr,0,7);x.fill()}
 if(mode==='cloud'||mode==='rain'||mode==='snow'){for(let i=0;i<5;i++){const cx=((i*.27+t*.012*(1+i*.2))%1.4-.2)*W,cy=H*(.1+i*.07);x.fillStyle=mode==='rain'?'rgba(40,50,75,.55)':'rgba(255,255,255,.35)';for(let k=0;k<4;k++){x.beginPath();x.arc(cx+k*26*dpr,cy+Math.sin(k*2)*6*dpr,(28+k%2*12)*dpr,0,7);x.fill()}}}
 if(mode==='rain'){x.strokeStyle='rgba(200,220,255,.5)';x.lineWidth=1.2*dpr;x.beginPath();for(const p of P){p.y+=.02*p.s*(RM?0:1);if(p.y>1){p.y=-.05;p.x=Math.random()}const px=p.x*W,py=p.y*H;x.moveTo(px,py);x.lineTo(px-4*dpr,py+16*dpr*p.s)}x.stroke()}
 if(mode==='snow'){x.fillStyle='rgba(255,255,255,.9)';for(const p of P){p.y+=.003*p.s*(RM?0:1);if(p.y>1){p.y=-.02;p.x=Math.random()}const px=(p.x+Math.sin(t+p.p)*.02)*W;x.beginPath();x.arc(px,p.y*H,(1+p.s*2)*dpr,0,7);x.fill()}}
 requestAnimationFrame(draw)}
$$('.nx button').forEach(b=>b.addEventListener('click',()=>set(+b.dataset.i)));set(0);draw();demo(()=>set((cur+1)%WX.length),3400);
</script>
```
