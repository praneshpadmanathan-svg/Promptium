# Rolling Digit Code Entry (Forms & Inputs)

> A six-box verification code field where each digit rolls up into its slot, focus glides between boxes, paste fills them all, and a correct code ripples a green wave across the row.

Source: https://promptium-jet.vercel.app/fx/form-rolling-code.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-rolling-code · Library: https://promptium-jet.vercel.app

Tags: form, otp, verification, digits, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LEN (6)`: number of digits
- `CODE`: demo code that counts as correct
- `wave delay (60ms)`: stagger of the success ripple

## Code

```html
<div class="fm" style="text-align:center"><h2>Check your inbox</h2><p>Enter the 6-digit code we sent you.</p><div class="rw" id="rw" role="group" aria-label="Verification code"></div><p class="msg" id="msg" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.rw{display:flex;gap:10px;justify-content:center;margin:8px 0 18px}.bx{position:relative;width:48px;height:60px}.bx input{width:100%;height:100%;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;text-align:center;font:600 26px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;caret-color:transparent;outline:0;color:transparent;transition:border-color .25s,box-shadow .25s,transform .3s}.bx input:focus{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}.bx b{position:absolute;inset:0;display:grid;place-items:center;font:600 26px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;pointer-events:none}.bx b.in{animation:ru .35s cubic-bezier(.3,1.5,.4,1)}@keyframes ru{from{transform:translateY(60%);opacity:0}}.bx.ok input{border-color:#5ee0a0;background:#0f2a20;animation:wv .5s var(--d) both}@keyframes wv{50%{transform:translateY(-6px)}}.bx.no input{border-color:#ff6b81}.msg{text-align:center;font-size:13px;color:#8d95ad;height:18px}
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
const LEN=6,CODE='482913',rw=$('#rw'),msg=$('#msg');
for(let i=0;i<LEN;i++){rw.insertAdjacentHTML('beforeend',`<div class="bx" style="--d:${i*60}ms"><input inputmode="numeric" maxlength="1" autocomplete="${i?'off':'one-time-code'}" aria-label="Digit ${i+1} of ${LEN}"><b aria-hidden="true"></b></div>`)}
const B=$$('.bx',rw),I=B.map(b=>$('input',b));
function put(i,ch){I[i].value=ch;const g=$('b',B[i]);g.textContent=ch;g.classList.remove('in');if(ch&&!RM){void g.offsetWidth;g.classList.add('in')}}
function check(){const v=I.map(i=>i.value).join('');B.forEach(b=>b.classList.remove('ok','no'));if(v.length<LEN){msg.textContent='';return}const ok=v===CODE;B.forEach(b=>b.classList.add(ok?'ok':'no'));msg.textContent=ok?'Verified, welcome back':'That code did not match'}
I.forEach((inp,i)=>{inp.addEventListener('input',()=>{const d=inp.value.replace(/\D/g,'').slice(-1);put(i,d);if(d&&i<LEN-1)I[i+1].focus();check()});
 inp.addEventListener('keydown',e=>{if(e.key==='Backspace'&&!inp.value&&i){put(i-1,'');I[i-1].focus();check()}if(e.key==='ArrowLeft'&&i)I[i-1].focus();if(e.key==='ArrowRight'&&i<LEN-1)I[i+1].focus()});
 inp.addEventListener('paste',e=>{const t=(e.clipboardData||{getData:()=>''}).getData('text').replace(/\D/g,'').slice(0,LEN);if(!t)return;e.preventDefault();[...t].forEach((c,k)=>put(k,c));I[Math.min(t.length,LEN-1)].focus();check()})});
function run(){I.forEach((_,k)=>put(k,''));check();let k=0;const wrong=Math.random()<.35;const code=wrong?'482193':CODE;const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}put(k,code[k]);k++;if(k>=LEN){clearInterval(id);check()}},220);_stop.push(()=>clearInterval(id))}
run();demo(run,3600);
</script>
```
