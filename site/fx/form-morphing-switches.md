# Morphing Switch Set (Forms & Inputs)

> Three settings switches with distinct personalities: a liquid knob that stretches as it travels, a sun that eclipses into a moon, and a cross that redraws itself into a tick.

Source: https://promptium-jet.vercel.app/fx/form-morphing-switches.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-morphing-switches · Library: https://promptium-jet.vercel.app

Tags: form, toggle, switch, svg, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--on colours`: track colour per switch
- `stretch (1.35)`: knob squash during travel
- `role=switch`: native button with aria-checked

## Code

```html
<div class="fm"><h2>Preferences</h2><p>Changes save automatically.</p><ul class="ls"><li><div><b id="l1">Sync over cellular</b><span>Uses mobile data when away from Wi-Fi</span></div><button class="sw liq" role="switch" aria-checked="false" aria-labelledby="l1" style="--on:#6b8cff"><i class="k"></i></button></li><li><div><b id="l2">Dark appearance</b><span>Follows sunset in your time zone</span></div><button class="sw sun" role="switch" aria-checked="false" aria-labelledby="l2"><i class="k"></i></button></li><li><div><b id="l3">Weekly digest</b><span>A short summary every Monday</span></div><button class="sw xk" role="switch" aria-checked="false" aria-labelledby="l3" style="--on:#5ee0a0"><i class="k"><svg viewBox="0 0 14 14" aria-hidden="true"><path class="a" d="M3 3L11 11"/><path class="b" d="M11 3L3 11"/></svg></i></button></li></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.ls{list-style:none;margin:0;padding:0;display:grid;gap:14px}.ls li{display:flex;justify-content:space-between;align-items:center;padding:12px 14px;border-radius:16px;background:#0d0f16;box-shadow:inset 0 0 0 1px #ffffff0d}.ls b{display:block;font-size:14px}.ls span{font-size:12px;color:#8d95ad}.sw{position:relative;width:62px;height:34px;border:0;border-radius:99px;background:#2a2f40;padding:0;transition:background .4s}.sw[aria-checked=true]{background:var(--on)}.sw .k{position:absolute;top:4px;left:4px;width:26px;height:26px;border-radius:13px;background:#fff;box-shadow:0 2px 6px #0006;transition:left .45s cubic-bezier(.5,1.6,.4,1),width .25s}.sw[aria-checked=true] .k{left:32px}.sw.mv .k{width:34px}.sw.mv[aria-checked=true] .k{left:24px}.sun .k{background:#ffd84d;box-shadow:0 0 12px #ffd84d88}.sun .k::after{content:'';position:absolute;width:22px;height:22px;border-radius:50%;background:#2a2f40;top:-4px;left:22px;transition:left .5s cubic-bezier(.3,1,.4,1),background .4s}.sun[aria-checked=true]{background:#2b3160}.sun[aria-checked=true] .k{background:#e8ecff;box-shadow:0 0 12px #c9d2ff99}.sun[aria-checked=true] .k::after{left:9px;background:#2b3160}.sun .k{overflow:hidden}.xk .k{display:grid;place-items:center}.xk svg{width:14px;height:14px}.xk path{fill:none;stroke-width:3;stroke-linecap:round;transition:d .4s,stroke .4s;stroke:#ff6b81}.xk[aria-checked=true] path{stroke:#18a06a}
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
const S=$$('.sw');function flip(s){const on=s.getAttribute('aria-checked')!=='true';s.setAttribute('aria-checked',on);if(s.classList.contains('liq')&&!RM){s.classList.add('mv');setTimeout(()=>s.classList.remove('mv'),220)}
 if(s.classList.contains('xk')){const a=$('.a',s),b=$('.b',s);a.setAttribute('d',on?'M2.5 7.5L5.5 10.5':'M3 3L11 11');b.setAttribute('d',on?'M5.5 10.5L11.5 3.5':'M11 3L3 11')}}
S.forEach(s=>s.addEventListener('click',()=>flip(s)));if(RM)$$('.sw,.k').forEach(e=>e.style.transition='none');let k=0;demo(()=>flip(S[k++%S.length]),1100);
</script>
```
