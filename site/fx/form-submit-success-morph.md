# Submit Success Morph (Forms & Inputs)

> A submit button that squeezes into a circle, spins a progress arc while the request runs, then bursts into a drawn checkmark with a soft ring pulse before relaxing back into a button.

Source: https://promptium-jet.vercel.app/fx/form-submit-success-morph.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-submit-success-morph · Library: https://promptium-jet.vercel.app

Tags: form, button, loading, success, morph

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WAIT (1400ms)`: simulated request time
- `--ok colour`: success colour
- `ring pulse`: scale of the success halo

## Code

```html
<form class="fm" id="fm"><h2>Join the waitlist</h2><p>We will email you when a spot opens.</p><label class="sr" for="em">Email</label><input class="em" id="em" type="email" placeholder="you@example.com" autocomplete="email" required><div class="wrap"><button class="sb" id="sb" type="submit"><span>Request invite</span><svg viewBox="0 0 52 52" aria-hidden="true"><circle class="arc" cx="26" cy="26" r="15"/><path class="ck" d="M17 27l6 6 12-13"/></svg></button></div><p class="st" id="st" aria-live="polite"></p></form>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.em{width:100%;height:50px;padding:0 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;margin-bottom:14px}.em:focus{border-color:#8ab4ff}.wrap{display:grid;place-items:center;height:56px}.sb{position:relative;width:100%;height:52px;border:0;border-radius:26px;background:#6b8cff;color:#fff;font-weight:600;transition:width .5s cubic-bezier(.5,0,.2,1),background .4s,border-radius .5s}.sb span{transition:opacity .2s}.sb.ld,.sb.ok{width:52px}.sb.ld span,.sb.ok span{opacity:0}.sb.ok{background:#3ccf8e}.sb svg{position:absolute;inset:0;margin:auto;width:52px;height:52px;pointer-events:none}.sb .arc{fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-dasharray:30 200;opacity:0;transform-origin:26px 26px}.sb.ld .arc{opacity:1;animation:sp .9s linear infinite}@keyframes sp{to{transform:rotate(1turn)}}.sb .ck{fill:none;stroke:#fff;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:26;stroke-dashoffset:26;transition:stroke-dashoffset .45s .15s}.sb.ok .ck{stroke-dashoffset:0}.sb::after{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:0 0 0 0 #3ccf8e88}.sb.ok::after{animation:pu .9s ease-out}@keyframes pu{to{box-shadow:0 0 0 18px #3ccf8e00}}.st{text-align:center;font-size:13px;color:#8d95ad;height:18px;margin-top:10px}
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
const fm=$('#fm'),sb=$('#sb'),st=$('#st'),em=$('#em');const WAIT=1400;let busy=false;
function go(){if(busy)return;busy=true;sb.classList.add('ld');sb.setAttribute('aria-busy','true');st.textContent='Sending';setTimeout(()=>{sb.classList.remove('ld');sb.classList.add('ok');sb.removeAttribute('aria-busy');st.textContent='You are on the list';setTimeout(()=>{sb.classList.remove('ok');st.textContent='';busy=false},2000)},RM?200:WAIT)}
fm.addEventListener('submit',e=>{e.preventDefault();if(!em.value){em.focus();return}go()});
function run(){typeInto(em,'sam@example.com',45,()=>later(go,250))}run();demo(run,5200);
</script>
```
