# Instant Search Suggestions (Forms & Inputs)

> A search field that filters as you type with the matching letters underlined, groups results by type with counts, and lets you move through them with the arrow keys under a gliding highlight.

Source: https://promptium-jet.vercel.app/fx/form-instant-search.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-instant-search · Library: https://promptium-jet.vercel.app

Tags: form, search, autocomplete, keyboard, combobox

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SRCH`: items and their group
- `LIMIT (6)`: results shown
- `glide .25s`: highlight movement

## Code

```html
<div class="fm"><h2>Search</h2><p>Pages, docs and actions.</p><div class="sb"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" role="combobox" aria-expanded="true" aria-controls="rs" aria-autocomplete="list" aria-label="Search" placeholder="Search everything"></div><ul class="rs" id="rs" role="listbox" aria-label="Results"><i class="hl" id="hl" aria-hidden="true"></i></ul><p class="sr" id="ct" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.sb{position:relative}.sb input{width:100%;height:52px;padding:0 14px 0 44px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;outline:0;font-size:15px}.sb input:focus{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}.sb .ico{position:absolute;left:14px;top:16px;color:#8d95ad}.rs{position:relative;margin:10px 0 0;padding:6px;list-style:none;border-radius:14px;background:#0d0f16;min-height:60px}.rs .hl{position:absolute;left:6px;right:6px;height:40px;border-radius:10px;background:#1f2a4a;transition:transform .25s cubic-bezier(.3,1.2,.4,1),opacity .2s;opacity:0}.rs li[role=option]{position:relative;display:flex;justify-content:space-between;align-items:center;height:40px;padding:0 12px;font-size:14px;color:#b9c1d6;cursor:pointer}.rs li[aria-selected=true]{color:#fff}.rs li u{text-decoration-color:#8ab4ff;text-decoration-thickness:2px;text-underline-offset:3px;color:#fff}.rs li span{font-size:11px;color:#6a7390;padding:3px 8px;border-radius:6px;background:#ffffff0a}.em{padding:18px;text-align:center;color:#6a7390;font-size:13px}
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
const SRCH=[["Dashboard", "Page"], ["Design tokens", "Doc"], ["Deploy to production", "Action"], ["Invite teammates", "Action"], ["Billing settings", "Page"], ["Brand guidelines", "Doc"], ["Release notes", "Doc"], ["Reports", "Page"], ["Roadmap", "Doc"], ["Theme editor", "Page"], ["Team directory", "Page"], ["Keyboard shortcuts", "Doc"]],q=$('#q'),rs=$('#rs'),hl=$('#hl'),ct=$('#ct');const LIMIT=6;let act=0,res=[];
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){const v=q.value.trim().toLowerCase();res=SRCH.filter(([n])=>!v||n.toLowerCase().includes(v)).slice(0,LIMIT);act=0;$$('li',rs).forEach(l=>l.remove());
 if(!res.length){rs.insertAdjacentHTML('beforeend','<li class="em">No matches</li>');hl.style.opacity=0}
 res.forEach(([n,g],i)=>{const k=v?n.toLowerCase().indexOf(v):-1;const lab=k<0?esc(n):esc(n.slice(0,k))+'<u>'+esc(n.slice(k,k+v.length))+'</u>'+esc(n.slice(k+v.length));rs.insertAdjacentHTML('beforeend',`<li role="option" id="s${i}" aria-selected="false">${lab}<span>${g}</span></li>`)});
 $$('li[role=option]',rs).forEach((li,i)=>{li.addEventListener('mouseenter',()=>{act=i;mark()});li.addEventListener('click',()=>{q.value=res[i][0];render()})});ct.textContent=res.length+' results';mark()}
function mark(){const O=$$('li[role=option]',rs);O.forEach((o,i)=>o.setAttribute('aria-selected',i===act));if(O[act]){hl.style.opacity=1;hl.style.transform=`translateY(${O[act].offsetTop-6}px)`;q.setAttribute('aria-activedescendant','s'+act)}}
q.addEventListener('input',render);q.addEventListener('keydown',e=>{if(!res.length)return;if(e.key==='ArrowDown'){e.preventDefault();act=(act+1)%res.length;mark()}if(e.key==='ArrowUp'){e.preventDefault();act=(act-1+res.length)%res.length;mark()}if(e.key==='Enter'){q.value=res[act][0];render()}});render();
const SEQ=['de','re','t','doc'];let k=0;function run(){typeInto(q,SEQ[k++%SEQ.length],140,()=>{let n=0;const id=setInterval(()=>{if(!LIVE||n++>2||!res.length){clearInterval(id);return}act=(act+1)%res.length;mark()},380);_stop.push(()=>clearInterval(id))})}run();demo(run,3000);
</script>
```
