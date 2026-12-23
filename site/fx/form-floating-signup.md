# Floating Label Sign-up Form (Forms & Inputs)

> A sign-up form whose labels float into the border on focus, an accent underline grows from the caret side, and each field validates live with an animated tick or a gentle shake and message.

Source: https://promptium-jet.vercel.app/fx/form-floating-signup.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-floating-signup · Library: https://promptium-jet.vercel.app

Tags: form, floating-label, validation, inputs, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--ac`: accent colour
- `rules`: per-field validation in CHECK
- `shake (6px)`: error nudge distance

## Code

```html
<form class="fm" id="fm" novalidate><h2>Create your account</h2><p>It takes under a minute.</p><div class="fd" data-k="nm"><input id="nm" name="nm" type="text" placeholder=" " autocomplete="name" aria-describedby="nme"><label for="nm">Full name</label><svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span class="er" id="nme" aria-live="polite"></span></div><div class="fd" data-k="em"><input id="em" name="em" type="email" placeholder=" " autocomplete="email" aria-describedby="eme"><label for="em">Email address</label><svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span class="er" id="eme" aria-live="polite"></span></div><div class="fd" data-k="co"><input id="co" name="co" type="text" placeholder=" " autocomplete="organization" aria-describedby="coe"><label for="co">Company (optional)</label><svg class="ok" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span class="er" id="coe" aria-live="polite"></span></div><button class="sb" type="submit">Continue</button></form>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.fd{position:relative;margin-bottom:16px}.fd input{width:100%;height:54px;padding:20px 40px 6px 14px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;transition:border-color .3s,box-shadow .3s}.fd label{position:absolute;left:14px;top:17px;font-size:15px;color:#7d86a0;pointer-events:none;transform-origin:0 0;transition:transform .25s cubic-bezier(.3,1,.4,1),color .25s}.fd input:focus+label,.fd input:not(:placeholder-shown)+label{transform:translateY(-10px) scale(.74);color:var(--ac,#8ab4ff)}.fd input:focus{border-color:var(--ac,#8ab4ff);box-shadow:0 0 0 4px #8ab4ff22}.fd .ok{position:absolute;right:14px;top:17px;width:20px;height:20px;color:#5ee0a0}.fd .ok path{stroke-dasharray:20;stroke-dashoffset:20;transition:stroke-dashoffset .4s}.fd.good .ok path{stroke-dashoffset:0}.fd.bad input{border-color:#ff6b81}.fd .er{display:block;height:0;overflow:hidden;font-size:12px;color:#ff8a9b;transition:height .3s,margin .3s}.fd.bad .er{height:16px;margin-top:6px}.fd.shake{animation:sk .4s}@keyframes sk{25%{transform:translateX(-6px)}50%{transform:translateX(5px)}75%{transform:translateX(-3px)}}.sb{width:100%;height:50px;border:0;border-radius:14px;background:linear-gradient(90deg,#6b8cff,#a98bff);color:#fff;font-weight:600}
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
const CHECK={nm:v=>v.trim().length>1||'Please enter your name',em:v=>/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(v)||'That email looks incomplete',co:()=>true};
function val(fd,show){const k=fd.dataset.k,i=$('input',fd),r=CHECK[k](i.value),ok=r===true&&i.value!=='';fd.classList.toggle('good',ok);const bad=show&&r!==true;fd.classList.toggle('bad',bad);i.setAttribute('aria-invalid',bad);$('.er',fd).textContent=bad?r:'';if(bad&&!RM){fd.classList.remove('shake');void fd.offsetWidth;fd.classList.add('shake')}return r===true}
$$('.fd').forEach(fd=>{const i=$('input',fd);i.addEventListener('input',()=>val(fd,fd.classList.contains('bad')));i.addEventListener('blur',()=>{if(i.value)val(fd,true)})});
$('#fm').addEventListener('submit',e=>{e.preventDefault();$$('.fd').map(fd=>val(fd,true))});
const nm=$('#nm'),em=$('#em');function run(){typeInto(nm,'Robin Vale',70,()=>later(()=>typeInto(em,'robin@vale',70,()=>{val(em.parentNode,true);later(()=>typeInto(em,'robin@vale.studio',55,()=>later(()=>{nm.value=em.value='';$$('.fd').forEach(f=>{f.className='fd';$('.er',f).textContent=''})},1800)),900)}),300))}
run();demo(run,7400);
</script>
```
