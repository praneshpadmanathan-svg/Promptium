# Sliding Range Date Picker (Forms & Inputs)

> A month calendar for picking a stay: choose a start and end day and the range fills with a soft band, months slide left or right as you page, and the summary counts the nights.

Source: https://promptium-jet.vercel.app/fx/form-range-date-picker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-range-date-picker · Library: https://promptium-jet.vercel.app

Tags: form, date-picker, calendar, range, keyboard

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `start month`: first month shown
- `week start`: Monday-first grid
- `slide (30px)`: month change travel

## Code

```html
<div class="fm"><div class="hd"><button id="pv" aria-label="Previous month">&lsaquo;</button><b id="mt" aria-live="polite"></b><button id="nx" aria-label="Next month">&rsaquo;</button></div><div class="gw" aria-hidden="true"><span>Mo</span><span>Tu</span><span>We</span><span>Th</span><span>Fr</span><span>Sa</span><span>Su</span></div><div class="gd" id="gd" role="grid"></div><p class="sm" id="sm" aria-live="polite">Pick a check-in day</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}.hd b{font-size:15px}.hd button{width:34px;height:34px;border-radius:10px;border:0;background:#1c2030;color:#cfd6ea}.gw{display:grid;grid-template-columns:repeat(7,1fr);gap:2px 0;text-align:center;font-size:11px;color:#6a7390;margin-bottom:4px}.gd{display:grid;grid-template-columns:repeat(7,1fr);gap:2px 0}.gd button{position:relative;height:40px;border:0;background:none;font-size:13px;color:#cfd6ea;border-radius:0;padding:0}.gd button:disabled{color:#3a4157;cursor:default}.gd button span{position:relative;z-index:1;display:grid;place-items:center;width:36px;height:36px;margin:auto;border-radius:50%;transition:background .2s}.gd button:not(:disabled):hover span{background:#ffffff12}.gd button.in{background:#24304f}.gd button.st{background:linear-gradient(90deg,transparent 50%,#24304f 50%)}.gd button.en{background:linear-gradient(90deg,#24304f 50%,transparent 50%)}.gd button.st.en{background:none}.gd button.st span,.gd button.en span{background:#6b8cff;color:#fff}.sm{margin-top:14px;padding:12px 14px;border-radius:14px;background:#0d0f16;font-size:13px;color:#b9c1d6;min-height:44px}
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
const gd=$('#gd'),mt=$('#mt'),sm=$('#sm');const MN=['January','February','March','April','May','June','July','August','September','October','November','December'];let y=2027,m=4,a=null,b=null;
const key=d=>d.getFullYear()*1e4+d.getMonth()*100+d.getDate(),fmt=d=>d.getDate()+' '+MN[d.getMonth()].slice(0,3);
function render(dir){mt.textContent=MN[m]+' '+y;gd.innerHTML='';const f=new Date(y,m,1),off=(f.getDay()+6)%7,n=new Date(y,m+1,0).getDate();
 for(let i=0;i<off;i++)gd.insertAdjacentHTML('beforeend','<button disabled aria-hidden="true" tabindex="-1"></button>');
 for(let d=1;d<=n;d++){const dt=new Date(y,m,d),k=key(dt),bt=document.createElement('button');bt.innerHTML='<span>'+d+'</span>';bt.setAttribute('aria-label',fmt(dt)+' '+y);
  if(a&&k===key(a))bt.classList.add('st');if(b&&k===key(b))bt.classList.add('en');if(a&&b&&k>key(a)&&k<key(b))bt.classList.add('in');if(a&&!b&&k===key(a))bt.classList.add('en');
  bt.setAttribute('aria-pressed',bt.classList.contains('st')||bt.classList.contains('en'));bt.onclick=()=>pick(dt);gd.appendChild(bt)}
 if(dir&&!RM)gd.animate([{opacity:0,transform:`translateX(${dir*30}px)`},{opacity:1,transform:'none'}],{duration:350,easing:'cubic-bezier(.2,.8,.2,1)'});
 sm.textContent=!a?'Pick a check-in day':!b?'Check-in '+fmt(a)+', now pick check-out':fmt(a)+' to '+fmt(b)+', '+Math.round((b-a)/864e5)+' nights'}
function pick(d){if(!a||b){a=d;b=null}else if(d<=a){a=d}else b=d;render()}
function page(d){m+=d;if(m<0){m=11;y--}if(m>11){m=0;y++}render(d)}$('#pv').onclick=()=>page(-1);$('#nx').onclick=()=>page(1);render();
let k=0;demo(()=>{const s=k++%4;if(s===0){a=null;b=null;pick(new Date(y,m,9))}else if(s===1)pick(new Date(y,m,14));else if(s===2)page(1);else page(-1)},1500);
</script>
```
