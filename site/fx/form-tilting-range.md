# Tilting Bubble Range (Forms & Inputs)

> A range slider whose value bubble rides above the thumb and tilts with how fast you drag, then swings back level like a hanging sign, over a gradient track with tick marks.

Source: https://promptium-jet.vercel.app/fx/form-tilting-range.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-tilting-range · Library: https://promptium-jet.vercel.app

Tags: form, range, slider, physics, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `min / max / step`: native range attributes
- `TILT (2.2)`: bubble tilt per pixel of speed
- `spring (0.12 / 0.82)`: stiffness and damping of the swing

## Code

```html
<div class="fm"><h2>Monthly budget</h2><p>Drag to set a spending limit.</p><div class="rg"><span class="bu" id="bu" aria-hidden="true">$0</span><label class="sr" for="rg">Monthly budget in dollars</label><input id="rg" type="range" min="0" max="2000" step="50" value="600"></div><div class="tk"><span>$0</span><span>$500</span><span>$1k</span><span>$1.5k</span><span>$2k</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.rg{position:relative;padding:56px 4px 10px}.rg input{-webkit-appearance:none;appearance:none;width:100%;height:8px;border-radius:4px;background:linear-gradient(90deg,#6b8cff var(--p),#2a2f40 var(--p));outline:0;margin:0}.rg input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #6b8cff33,0 4px 10px #0007;cursor:grab}.rg input::-moz-range-thumb{width:26px;height:26px;border:0;border-radius:50%;background:#fff;box-shadow:0 0 0 6px #6b8cff33}.rg input:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 6px #8ab4ff88}.bu{position:absolute;top:0;left:0;width:56px;height:40px;margin-left:-28px;transform-origin:50% 140%;border-radius:12px;background:#6b8cff;color:#fff;display:grid;place-items:center;font:700 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;pointer-events:none;box-shadow:0 10px 20px -10px #6b8cffaa}.bu::after{content:'';position:absolute;bottom:-6px;left:50%;margin-left:-7px;border:7px solid transparent;border-bottom:0;border-top-color:#6b8cff}.tk{display:flex;justify-content:space-between;margin-top:10px;font-size:11px;color:#6a7390}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const rg=$('#rg'),bu=$('#bu');const TILT=2.2;let lastX=null,ang=0,vel=0,x=0;
function pos(){const p=(rg.value-rg.min)/(rg.max-rg.min);rg.style.setProperty('--p',p*100+'%');const w=rg.getBoundingClientRect().width;x=13+p*(w-26)+4;bu.textContent='$'+(+rg.value).toLocaleString('en-US');rg.setAttribute('aria-valuetext','$'+rg.value)}
rg.addEventListener('input',pos);addEventListener('resize',pos);pos();
function loop(){if(lastX!==null){const dx=x-lastX;vel+=-dx*TILT*.12}lastX=x;vel+=-ang*.12;vel*=.82;ang+=vel;ang=clamp(ang,-35,35);bu.style.transform=`translateX(${x}px) rotate(${RM?0:ang.toFixed(2)}deg)`;requestAnimationFrame(loop)}loop();
let tgt=1600,t0=0;function run(){tgt=tgt===1600?250:1600;const a=+rg.value,s=performance.now();(function st(n){if(!LIVE)return;const k=Math.min(1,(n-s)/900),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;rg.value=Math.round(lerp(a,tgt,e)/50)*50;pos();if(k<1)requestAnimationFrame(st)})(s)}
later(run,400);demo(run,2400);
</script>
```
