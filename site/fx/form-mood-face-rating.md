# Mood Face Rating (Forms & Inputs)

> A feedback rating where a friendly face reshapes its mouth and brows from frown to grin as you pick one to five, its colour warms, and the label underneath updates with a little pop.

Source: https://promptium-jet.vercel.app/fx/form-mood-face-rating.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-mood-face-rating · Library: https://promptium-jet.vercel.app

Tags: form, rating, svg, feedback, radio

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `MOODS`: label, colour and mouth curve per score
- `radio group`: native inputs, arrow keys work
- `morph .45s`: face transition time

## Code

```html
<div class="fm"><h2 style="text-align:center">How was your visit?</h2><p style="text-align:center">Your answer helps the team.</p><svg class="fc" viewBox="0 0 120 120" aria-hidden="true"><circle class="hd" id="hd" cx="60" cy="60" r="54" fill="#ffd84d"/><circle cx="42" cy="54" r="6" fill="#2a1f14"/><circle cx="78" cy="54" r="6" fill="#2a1f14"/><path id="b1" d="M32 38 L50 40" stroke="#2a1f14" stroke-width="4" stroke-linecap="round" fill="none"/><path id="b2" d="M70 40 L88 38" stroke="#2a1f14" stroke-width="4" stroke-linecap="round" fill="none"/><path id="mo" d="M38 80 Q60 92 82 80" stroke="#2a1f14" stroke-width="5" stroke-linecap="round" fill="none"/></svg><fieldset class="rt" id="rt"><legend>Rate from 1 to 5</legend></fieldset><p class="lb" id="lb" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.fc{display:block;width:120px;height:120px;margin:0 auto 14px}.fc .hd{transition:fill .45s}.fc path{transition:d .45s cubic-bezier(.3,1.4,.4,1)}.rt{display:flex;gap:8px;justify-content:center;border:0;padding:0;margin:0}.rt legend{width:100%;text-align:center;margin-bottom:10px;font-size:13px;color:#8d95ad}.rt label{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;background:#0d0f16;box-shadow:inset 0 0 0 1px #2a2f40;font-weight:700;cursor:pointer;transition:transform .3s cubic-bezier(.3,1.8,.4,1),background .3s}.rt input:checked+label{background:var(--c);color:#12141d;transform:translateY(-4px)}.rt input:focus-visible+label{outline:2px solid #8ab4ff;outline-offset:3px}.lb{text-align:center;margin-top:14px;font-weight:600;font-size:16px}.lb.pop{animation:lp .35s cubic-bezier(.3,1.8,.4,1)}@keyframes lp{from{transform:scale(.7)}}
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
const MOODS=[['Awful','#ff6b81',-14,8],['Not great','#ff9f6b',-7,4],['Okay','#ffd84d',0,0],['Good','#b6e86b',10,-2],['Loved it','#5ee0a0',18,-5]];const rt=$('#rt'),lb=$('#lb'),hd=$('#hd'),mo=$('#mo'),b1=$('#b1'),b2=$('#b2');
MOODS.forEach((m,i)=>rt.insertAdjacentHTML('beforeend',`<input class="sr" type="radio" name="r" id="r${i}" value="${i+1}"${i===2?' checked':''}><label for="r${i}" style="--c:${m[1]}">${i+1}<span class="sr"> ${m[0]}</span></label>`));
function set(i){const [n,c,curve,brow]=MOODS[i];hd.setAttribute('fill',c);mo.setAttribute('d',`M38 ${82-curve*.3} Q60 ${82+curve} 82 ${82-curve*.3}`);b1.setAttribute('d',`M32 ${38+brow} L50 ${40-brow*.5}`);b2.setAttribute('d',`M70 ${40-brow*.5} L88 ${38+brow}`);lb.textContent=n;lb.classList.remove('pop');if(!RM){void lb.offsetWidth;lb.classList.add('pop')}}
$$('input',rt).forEach((r,i)=>r.addEventListener('change',()=>set(i)));set(2);
const SEQ=[3,4,1,0,2];let k=0;demo(()=>{const i=SEQ[k++%SEQ.length];$('#r'+i).checked=true;set(i)},1400);
</script>
```
