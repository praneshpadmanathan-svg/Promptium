# Diverging Survey Bars (Charts & Data)

> Survey answers as diverging stacked bars centred on neutral: disagreement grows left and agreement right, rows can be re-sorted by net score with a smooth slide, and switching survey waves morphs every segment into place.

Source: https://promptium-jet.vercel.app/fx/chart-diverging-likert.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-diverging-likert · Library: https://promptium-jet.vercel.app

Tags: chart, likert, diverging, survey, sort

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LIK / LIK2`: statements and the five answer shares for each wave
- `DOMAIN (±80%)`: how much of the track a side may fill
- `colours`: two coral shades, neutral grey, two teal shades
- `row height (14% of the chart)`: row spacing; rows slide with transform
- `sort`: statement order or net agreement

## Code

```html
<div class="cc"><header><h2>How customers feel</h2><div class="ctl"><div class="seg" id="wv" role="group" aria-label="Survey wave"><button aria-pressed="true">Spring</button><button aria-pressed="false">Autumn</button></div><div class="seg" id="so" role="group" aria-label="Sort rows"><button aria-pressed="true">As asked</button><button aria-pressed="false">By net</button></div></div></header><div class="lk" id="lk"></div><div class="lg" aria-hidden="true"><span><i style="background:#e8735f"></i>Strongly disagree</span><span><i style="background:#f2ab9c"></i>Disagree</span><span><i style="background:#5d6476"></i>Neutral</span><span><i style="background:#8fd6bd"></i>Agree</span><span><i style="background:#36b38a"></i>Strongly agree</span></div><p class="sr" id="sm" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 90% at 50% 0,#151a26,#0a0c12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.cc{width:min(95vw,720px);max-height:96vh;padding:clamp(12px,3vmin,26px);border-radius:22px;background:#10131b;box-shadow:inset 0 0 0 1px #ffffff0f,0 40px 80px -40px #000;overflow:hidden}.cc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:clamp(6px,2vmin,16px)}.cc h2{margin:0;font:400 clamp(15px,3vmin,20px)/1.2 Georgia,'Times New Roman',serif;letter-spacing:-.01em}.cc header span{font-size:clamp(10px,1.7vmin,12px);color:#8b93a8;white-space:nowrap}.cc svg{display:block;width:100%;height:auto;max-height:calc(96vh - 90px)}.seg{display:flex;gap:4px;padding:3px;border-radius:99px;background:#ffffff0a}.seg button{border:0;background:none;border-radius:99px;padding:5px 11px;font-size:12px;color:#aeb5c8;transition:background .3s,color .3s}.seg button[aria-pressed=true]{background:#e9ecf5;color:#10131b}.lk{position:relative;height:clamp(130px,50vh,300px)}.rw{position:absolute;left:0;right:0;height:calc(100%/6);display:flex;align-items:center;gap:12px;transition:transform .8s cubic-bezier(.16,1,.3,1)}.rw .q{flex:0 0 36%;font-size:clamp(10px,1.9vmin,13px);color:#cfd5e4;text-align:right;line-height:1.25;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}.rw .tr{position:relative;flex:1;height:58%;min-height:10px}.rw .tr i{position:absolute;top:0;bottom:0;left:50%;width:0;transition:left .9s cubic-bezier(.16,1,.3,1),width .9s cubic-bezier(.16,1,.3,1)}.rw .tr i:first-child{border-radius:5px 0 0 5px}.rw .tr i:last-child{border-radius:0 5px 5px 0}.rw .nt{flex:0 0 3.2em;font:600 clamp(10px,1.8vmin,12px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#9fe3c9;text-align:right}.rw .nt.ng{color:#ffb3a7}.rw .tr::after{content:'';position:absolute;left:50%;top:-22%;bottom:-22%;width:1px;background:#ffffff59}.lg{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:clamp(8px,2vmin,14px);font-size:11px;color:#9aa2b6}.lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}.ctl{display:flex;gap:8px;flex-wrap:wrap}@media (max-height:320px){.lg{display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const LIK=[["The onboarding was easy to follow", [4, 9, 14, 41, 32]], ["I can find what I need quickly", [9, 18, 21, 34, 18]], ["Pricing feels fair for the value", [14, 22, 24, 28, 12]], ["Support answers within a day", [3, 7, 16, 38, 36]], ["I would recommend it to a colleague", [6, 10, 18, 36, 30]], ["The mobile app is reliable", [18, 24, 20, 26, 12]]],LIK2=[[3, 6, 12, 42, 37], [6, 14, 20, 38, 22], [10, 20, 26, 30, 14], [5, 9, 18, 36, 32], [4, 8, 16, 38, 34], [12, 18, 22, 32, 16]],COL=['#e8735f','#f2ab9c','#5d6476','#8fd6bd','#36b38a'],DOM=80;const lk=$('#lk');let wave=0,byNet=false;
const rows=LIK.map(([q])=>{const r=document.createElement('div');r.className='rw';r.innerHTML=`<span class="q">${q}</span><span class="tr">${COL.map(c=>`<i style="background:${c}"></i>`).join('')}</span><span class="nt"></span>`;lk.appendChild(r);return r});
function vals(i){return wave?LIK2[i]:LIK[i][1]}const net=v=>v[3]+v[4]-v[0]-v[1];
function render(){const ord=rows.map((_,i)=>i);if(byNet)ord.sort((a,b)=>net(vals(b))-net(vals(a)));
 ord.forEach((ri,p)=>{rows[ri].style.transform=`translateY(${p*100}%)`});
 rows.forEach((r,i)=>{const v=vals(i),S=$$('.tr i',r),sc=x=>50+x/DOM*50;let left=-(v[0]+v[1]+v[2]/2);v.forEach((p,j)=>{S[j].style.left=sc(left)+'%';S[j].style.width=(p/DOM*50)+'%';S[j].title=p+'%';left+=p});
  const n=net(v),e=$('.nt',r);e.textContent=(n>0?'+':'')+n;e.classList.toggle('ng',n<0)});
 $('#sm').textContent=(wave?'Autumn':'Spring')+' wave. '+LIK.map(([q],i)=>q+': net '+net(vals(i))).join('; ')}
function seg(id,fn){$$('button',$(id)).forEach((b,i)=>b.onclick=()=>{$$('button',$(id)).forEach((x,j)=>x.setAttribute('aria-pressed',i===j));fn(i);render()})}
seg('#wv',i=>wave=i);seg('#so',i=>byNet=!!i);
rows.forEach(r=>$$('.tr i',r).forEach(s=>{s.style.left='50%';s.style.width='0'}));requestAnimationFrame(()=>requestAnimationFrame(render));
let k=0;demo(()=>{k++;const b=k%2?$$('#so button')[byNet?0:1]:$$('#wv button')[wave?0:1];b.click()},2800);
</script>
```
