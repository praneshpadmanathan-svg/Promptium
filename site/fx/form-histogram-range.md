# Histogram Price Range (Forms & Inputs)

> A two-handle price filter sitting on a histogram of results: bars inside the range light up, handles show their value, and the match count and number boxes update as you drag.

Source: https://promptium-jet.vercel.app/fx/form-histogram-range.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-histogram-range · Library: https://promptium-jet.vercel.app

Tags: form, range, dual-slider, histogram, filter

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `BINS (36)`: histogram columns
- `range ($0 to $1,000, step 10)`: min, max and step
- `MINGAP ($50)`: closest the handles may get
- `data`: sample distribution generated in code

## Code

```html
<div class="fm"><h2>Price per night</h2><p id="cnt" aria-live="polite"></p><div class="hg" id="hg" aria-hidden="true"></div><div class="tr" id="tr"><i class="fill" id="fill"></i><button class="th" id="t0" type="button" role="slider" aria-label="Minimum price"><span class="tip"></span></button><button class="th" id="t1" type="button" role="slider" aria-label="Maximum price"><span class="tip"></span></button></div><div class="io"><label class="fl"><span>Minimum ($)</span><input id="i0" inputmode="numeric"></label><span aria-hidden="true">&ndash;</span><label class="fl"><span>Maximum ($)</span><input id="i1" inputmode="numeric"></label></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%);color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}:root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}.fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}.fm h2{margin:0 0 4px;font:600 18px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}.fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}.fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}.fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}.btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s cubic-bezier(.16,1,.3,1),background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}.hg{display:flex;align-items:flex-end;gap:2px;height:72px;margin:6px 4px 0}.hg i{flex:1;border-radius:2px 2px 0 0;background:#2a2a31;transition:background .3s}.hg i.on{background:linear-gradient(#e7c693,#b58c55)}.tr{position:relative;height:28px;margin:0 4px;touch-action:none;cursor:pointer}.tr::before{content:'';position:absolute;left:0;right:0;top:13px;height:2px;border-radius:2px;background:#2a2a31}.fill{position:absolute;top:13px;height:2px;background:var(--ac)}.th{position:absolute;top:4px;width:20px;height:20px;margin-left:-10px;border-radius:50%;border:0;padding:0;background:#f4efe6;box-shadow:0 0 0 5px #d9b27c26,0 4px 12px #0008;transition:box-shadow .3s,transform .3s cubic-bezier(.16,1,.3,1);touch-action:none}.th:hover,.th.act{transform:scale(1.12);box-shadow:0 0 0 7px #d9b27c33,0 4px 12px #0008}.tip{position:absolute;bottom:30px;left:50%;transform:translate(-50%,6px);padding:4px 8px;border-radius:7px;background:#f4efe6;color:#17130d;font:600 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .25s,transform .35s cubic-bezier(.16,1,.3,1)}.th:hover .tip,.th:focus-visible .tip,.th.act .tip{opacity:1;transform:translate(-50%,0)}.io{display:flex;align-items:center;gap:12px;margin-top:18px}.io .fl{flex:1;margin:0}.io>span{color:#5d5a63}.io .fl input{font-variant-numeric:tabular-nums}#cnt b{color:#f4efe6;font-weight:600}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const BINS=36,MAX=1000,STEP=10,MINGAP=50,hg=$('#hg'),tr=$('#tr'),fill=$('#fill'),T=[$('#t0'),$('#t1')],IN=[$('#i0'),$('#i1')],cnt=$('#cnt');
const H=Array.from({length:BINS},(_,k)=>Math.round(44*Math.exp(-(((k-10)/6)**2))+20*Math.exp(-(((k-24)/4)**2))+4+3*Math.sin(k*1.7)+2));const HM=Math.max(...H);
hg.innerHTML=H.map(h=>`<i style="height:${Math.max(4,h/HM*100)}%"></i>`).join('');const BAR=$$('i',hg);
let v=[180,620],shown=[180,620],raf=0;
function draw(){const a=shown[0]/MAX*100,b=shown[1]/MAX*100;T[0].style.left=a+'%';T[1].style.left=b+'%';fill.style.left=a+'%';fill.style.width=(b-a)+'%';
 const r0=Math.round(shown[0]/STEP)*STEP,r1=Math.round(shown[1]/STEP)*STEP;$('.tip',T[0]).textContent='$'+r0;$('.tip',T[1]).textContent='$'+r1;
 let n=0;BAR.forEach((e,k)=>{const lo=k/BINS*MAX,hi=(k+1)/BINS*MAX,ov=clamp((Math.min(hi,r1)-Math.max(lo,r0))/(hi-lo),0,1);e.classList.toggle('on',ov>.5);n+=H[k]*ov});
 cnt.innerHTML=`<b>${Math.round(n*3)}</b> stays from $${r0} to $${r1}`;
 T.forEach((t,i)=>{t.setAttribute('aria-valuemin',i?r0+MINGAP:0);t.setAttribute('aria-valuemax',i?MAX:r1-MINGAP);t.setAttribute('aria-valuenow',i?r1:r0);t.setAttribute('aria-valuetext','$'+(i?r1:r0))});
 IN.forEach((x,i)=>{if(document.activeElement!==x)x.value=i?r1:r0})}
function tick(){raf=0;let more=false;for(let i=0;i<2;i++){shown[i]=RM?v[i]:lerp(shown[i],v[i],.2);if(Math.abs(shown[i]-v[i])<.5)shown[i]=v[i];else more=true}draw();if(more)raf=requestAnimationFrame(tick)}
const kick=()=>{if(!raf)raf=requestAnimationFrame(tick)};
function set(i,x,snap){x=Math.round(x/STEP)*STEP;x=i?clamp(x,v[0]+MINGAP,MAX):clamp(x,0,v[1]-MINGAP);v[i]=x;if(snap)shown[i]=x;kick()}
const at=e=>{const r=tr.getBoundingClientRect();return clamp((e.clientX-r.left)/r.width,0,1)*MAX};let dg=-1;
tr.addEventListener('pointerdown',e=>{const x=at(e);dg=Math.abs(x-v[0])<Math.abs(x-v[1])?0:1;if(e.target.closest('.th'))dg=T.indexOf(e.target.closest('.th'));T[dg].classList.add('act');T[dg].focus({preventScroll:true});set(dg,x,!!e.target.closest('.th'));try{tr.setPointerCapture(e.pointerId)}catch(_){}});
tr.addEventListener('pointermove',e=>{if(dg>=0)set(dg,at(e),true)});
const end=()=>{if(dg>=0)T[dg].classList.remove('act');dg=-1};tr.addEventListener('pointerup',end);tr.addEventListener('pointercancel',end);
T.forEach((t,i)=>t.addEventListener('keydown',e=>{const m={ArrowRight:STEP,ArrowUp:STEP,ArrowLeft:-STEP,ArrowDown:-STEP,PageUp:100,PageDown:-100}[e.key];if(m){e.preventDefault();set(i,v[i]+m)}else if(e.key==='Home'){e.preventDefault();set(i,0)}else if(e.key==='End'){e.preventDefault();set(i,MAX)}}));
IN.forEach((x,i)=>{const go=()=>{const n=parseInt(x.value.replace(/\D/g,''),10);if(!isNaN(n))set(i,n);else x.value=v[i]};x.addEventListener('change',go);x.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();go();x.blur()}})});
draw();
demo(()=>{const a=Math.round(Math.random()*45)*10,b=Math.min(MAX,a+150+Math.round(Math.random()*45)*10);T.forEach(t=>t.classList.add('act'));v[1]=Math.max(b,v[0]+MINGAP);set(0,a);set(1,b);later(()=>T.forEach(t=>t.classList.remove('act')),1200)},2600);
</script>
```
