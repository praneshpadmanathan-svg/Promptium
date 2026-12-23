# Multi-Step Form Wizard (Forms & Inputs)

> A three-step form with a progress rail whose connector fills between numbered steps; panels slide in from the side you are heading, finished steps flip to ticks and Back reverses everything.

Source: https://promptium-jet.vercel.app/fx/form-step-wizard.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-step-wizard · Library: https://promptium-jet.vercel.app

Tags: form, wizard, steps, progress, slide

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STEPS`: step titles and fields
- `slide (40px)`: panel travel distance
- `rail fill .5s`: connector timing

## Code

```html
<form class="fm" id="fm"><ol class="rl" id="rl" style="padding:0"><span class="fl" id="fl"></span><li class="on"><i>1</i>Account</li><li><i>2</i>Profile</li><li><i>3</i>Plan</li></ol><div class="vw" id="vw"><div class="pn"><label for="w1">Work email</label><input id="w1" type="email" autocomplete="email"><label for="w2">Team name</label><input id="w2" type="text"></div><div class="pn" hidden><label for="w3">Your role</label><select id="w3"><option>Designer</option><option>Engineer</option><option>Founder</option></select><label for="w4">Team size</label><select id="w4"><option>Just me</option><option>2 to 10</option><option>11 to 50</option></select></div><div class="pn" hidden><label for="w5">Plan</label><select id="w5"><option>Starter, free</option><option>Studio, $19 a month</option></select><label for="w6">Promo code (optional)</label><input id="w6" type="text"></div></div><div class="ft"><button type="button" class="bk" id="bk" disabled>Back</button><button type="button" class="nx" id="nx">Next</button></div><p class="sr" id="lv" aria-live="polite">Step 1 of 3</p></form>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.rl{position:relative;display:flex;justify-content:space-between;margin:4px 0 22px}.rl::before,.rl .fl{content:'';position:absolute;left:18px;right:18px;top:17px;height:2px;background:#2a2f40}.rl .fl{right:auto;width:0;background:#8ab4ff;transition:width .5s cubic-bezier(.3,1,.4,1)}.rl li{position:relative;z-index:1;list-style:none;display:grid;justify-items:center;gap:6px;font-size:11px;color:#6a7390;width:72px}.rl li i{width:36px;height:36px;border-radius:50%;background:#12141d;border:2px solid #2a2f40;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:13px;transition:background .3s,border-color .3s,color .3s}.rl li.on i{border-color:#8ab4ff;color:#8ab4ff}.rl li.on{color:#dfe5f5}.rl li.dn i{background:#8ab4ff;border-color:#8ab4ff;color:#0d0f16}.vw{position:relative;min-height:150px}.pn{display:grid;gap:10px}.pn[hidden]{display:none}.pn label{font-size:12px;color:#8d95ad}.pn input,.pn select{width:100%;height:44px;padding:0 12px;border-radius:12px;border:1px solid #2a2f40;background:#0d0f16;outline:0}.pn input:focus,.pn select:focus{border-color:#8ab4ff}.ft{display:flex;justify-content:space-between;margin-top:18px}.ft button{height:44px;padding:0 20px;border-radius:12px;border:0;font-weight:600}.ft .bk{background:#1c2030;color:#b9c1d6}.ft .nx{background:#6b8cff;color:#fff}.ft button:disabled{opacity:.35;cursor:default}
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
const Pn=$$('.pn'),L=$$('#rl li'),fl=$('#fl'),bk=$('#bk'),nx=$('#nx'),lv=$('#lv');let s=0;
function go(n){if(n<0||n>2)return;const d=n>s?1:-1,old=Pn[s];s=n;Pn.forEach((p,i)=>p.hidden=i!==s);if(!RM){Pn[s].animate([{opacity:0,transform:`translateX(${d*40}px)`},{opacity:1,transform:'none'}],{duration:420,easing:'cubic-bezier(.2,.8,.2,1)'})}
 L.forEach((l,i)=>{l.className=i<s?'dn':i===s?'on':'';$('i',l).textContent=i<s?'\u2713':i+1});fl.style.width=`calc(${s/2*100}% - ${s/2*36}px)`;bk.disabled=s===0;nx.textContent=s===2?'Finish':'Next';lv.textContent=`Step ${s+1} of 3`}
nx.addEventListener('click',()=>s<2?go(s+1):(nx.textContent='Done',L[2].className='dn',$('i',L[2]).textContent='\u2713'));bk.addEventListener('click',()=>go(s-1));
let dir=1;demo(()=>{if(s===2)dir=-1;if(s===0)dir=1;go(s+dir)},1800);
</script>
```
