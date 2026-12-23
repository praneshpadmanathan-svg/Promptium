# Password Strength Meter (Forms & Inputs)

> A password field with a four-segment meter that fills and changes colour as rules are met, a checklist whose items tick themselves off, and a show or hide toggle with an eye that blinks shut.

Source: https://promptium-jet.vercel.app/fx/form-password-strength.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-password-strength · Library: https://promptium-jet.vercel.app

Tags: form, password, strength, checklist, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RULES`: regex and label for each requirement
- `COLORS`: segment colour per strength level
- `demo phrases`: sample text typed in the preview

## Code

```html
<div class="fm"><h2>Choose a password</h2><p>Use a phrase you will remember.</p><label class="sr" for="pw">Password</label><div class="pw"><input id="pw" type="password" autocomplete="new-password" aria-describedby="lv rl"><button class="ey" id="ey" type="button" aria-label="Show password" aria-pressed="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><g class="lid"><path d="M2 12s3.6-6 10-6 10 6 10 6-3.6 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></g></svg></button></div><div class="mt" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="lv" id="lv" aria-live="polite"></div><ul class="rl" id="rl"></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.pw{position:relative}.pw input{width:100%;height:52px;padding:0 48px 0 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;font-size:15px;letter-spacing:.04em}.pw input:focus{border-color:#8ab4ff}.ey{position:absolute;right:8px;top:8px;width:36px;height:36px;border:0;border-radius:10px;background:none;color:#a3abc2;display:grid;place-items:center}.ey .lid{transition:transform .25s;transform-origin:12px 12px}.ey[aria-pressed=false] .lid{transform:scaleY(.12)}.mt{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:14px 0 6px}.mt i{height:6px;border-radius:3px;background:#232838;overflow:hidden}.mt i::after{content:'';display:block;height:100%;width:100%;background:var(--c,#232838);transform:scaleX(0);transform-origin:0 50%;transition:transform .45s cubic-bezier(.3,1,.4,1),background .3s}.mt i.on::after{transform:none}.lv{font-size:12px;color:#8d95ad;height:16px}.rl{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px;font-size:13px;color:#8d95ad}.rl li{display:flex;gap:10px;align-items:center;transition:color .3s}.rl li i{width:18px;height:18px;border-radius:50%;border:1.5px solid #3a4157;display:grid;place-items:center;transition:background .3s,border-color .3s}.rl li i::after{content:'';width:5px;height:9px;border:solid #0d0f16;border-width:0 2px 2px 0;transform:rotate(45deg) scale(0);transition:transform .3s cubic-bezier(.3,1.8,.4,1);margin-top:-2px}.rl li.ok{color:#dfe5f5}.rl li.ok i{background:#5ee0a0;border-color:#5ee0a0}.rl li.ok i::after{transform:rotate(45deg) scale(1)}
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
const RULES=[[/.{12,}/,'At least 12 characters'],[/[A-Z]/,'An uppercase letter'],[/\d/,'A number'],[/[^A-Za-z0-9]/,'A symbol']],COLORS=['#ff6b81','#ffb35c','#ffd84d','#5ee0a0'],NAMES=['Weak','Fair','Good','Strong'];
const pw=$('#pw'),ey=$('#ey'),rl=$('#rl'),lv=$('#lv'),seg=$$('.mt i');rl.innerHTML=RULES.map(r=>`<li><i></i>${r[1]}</li>`).join('');const li=$$('li',rl);
function upd(){const v=pw.value;let n=0;RULES.forEach((r,k)=>{const ok=r[0].test(v);n+=ok;li[k].classList.toggle('ok',ok)});const lvl=v?Math.max(1,n):0;seg.forEach((s,k)=>{s.classList.toggle('on',k<lvl);s.style.setProperty('--c',COLORS[lvl-1]||'#232838')});lv.textContent=v?'Strength: '+NAMES[lvl-1]:''}
pw.addEventListener('input',upd);ey.addEventListener('click',()=>{const on=ey.getAttribute('aria-pressed')!=='true';ey.setAttribute('aria-pressed',on);pw.type=on?'text':'password';ey.setAttribute('aria-label',on?'Hide password':'Show password')});
const PH=['lantern','lantern harbour','Lantern harbour 7','Lantern harbour 7!'];let k=0;
function run(){ey.setAttribute('aria-pressed','true');pw.type='text';typeInto(pw,PH[k++%PH.length],60)}run();demo(run,2600);
</script>
```
