# Chip Combobox (Forms & Inputs)

> A skills field that suggests matches as you type with the matched letters highlighted; Enter or a click turns a suggestion into a chip that pops in, and Backspace nibbles the last chip away.

Source: https://promptium-jet.vercel.app/fx/form-chip-combobox.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-chip-combobox · Library: https://promptium-jet.vercel.app

Tags: form, combobox, chips, autocomplete, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SUG`: suggestion list
- `MAX (6)`: maximum chips
- `listbox`: ARIA combobox pattern with arrow keys

## Code

```html
<div class="fm"><h2>Your skills</h2><p>Add up to six.</p><div class="cb"><div class="bx" id="bx"><input id="in" role="combobox" aria-expanded="false" aria-controls="ls" aria-autocomplete="list" aria-label="Add a skill" placeholder="Type a skill"></div><ul class="ls" id="ls" role="listbox" hidden></ul></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.cb{position:relative}.bx{display:flex;flex-wrap:wrap;gap:6px;align-items:center;min-height:52px;padding:8px;border-radius:14px;border:1px solid #2a2f40;background:#0d0f16;cursor:text}.bx:focus-within{border-color:#8ab4ff;box-shadow:0 0 0 4px #8ab4ff22}.ch{display:inline-flex;align-items:center;gap:6px;padding:6px 6px 6px 12px;border-radius:99px;background:#1f2a4a;color:#cfe0ff;font-size:13px;animation:pp .35s cubic-bezier(.3,1.8,.4,1)}@keyframes pp{from{transform:scale(.4);opacity:0}}.ch.out{animation:po .2s forwards}@keyframes po{to{transform:scale(.3);opacity:0}}.ch button{width:20px;height:20px;border:0;border-radius:50%;background:#ffffff18;font-size:12px;line-height:1;padding:0}.bx input{flex:1;min-width:100px;border:0;background:none;outline:0;height:32px}.ls{position:absolute;left:0;right:0;top:calc(100% + 6px);margin:0;padding:6px;list-style:none;border-radius:14px;background:#161a26;box-shadow:0 20px 40px -16px #000,inset 0 0 0 1px #ffffff10;max-height:180px;overflow:auto;z-index:2;transform-origin:50% 0;animation:op .2s}@keyframes op{from{opacity:0;transform:scaleY(.9)}}.ls[hidden]{display:none}.ls li{padding:9px 12px;border-radius:9px;font-size:14px;cursor:pointer;color:#b9c1d6}.ls li mark{background:none;color:#fff;font-weight:700}.ls li[aria-selected=true]{background:#24304f;color:#fff}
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
const SUG=["Design", "Development", "Data science", "DevOps", "Documentation", "Marketing", "Motion", "Machine learning", "Product", "Photography", "Research", "Writing"],bx=$('#bx'),inp=$('#in'),ls=$('#ls');const MAX=6;let chips=[],act=0,opts=[];
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){const v=inp.value.trim().toLowerCase();opts=v?SUG.filter(s=>s.toLowerCase().includes(v)&&!chips.includes(s)).slice(0,6):[];act=0;ls.hidden=!opts.length;inp.setAttribute('aria-expanded',!!opts.length);
 ls.innerHTML=opts.map((s,i)=>{const k=s.toLowerCase().indexOf(v);return `<li role="option" id="o${i}" aria-selected="${i===act}">${esc(s.slice(0,k))}<mark>${esc(s.slice(k,k+v.length))}</mark>${esc(s.slice(k+v.length))}</li>`}).join('');
 $$('li',ls).forEach((li,i)=>li.addEventListener('mousedown',e=>{e.preventDefault();addChip(opts[i])}));if(opts.length)inp.setAttribute('aria-activedescendant','o0');else inp.removeAttribute('aria-activedescendant')}
function mark(){$$('li',ls).forEach((li,i)=>li.setAttribute('aria-selected',i===act));inp.setAttribute('aria-activedescendant','o'+act)}
function addChip(s){if(!s||chips.includes(s)||chips.length>=MAX)return;chips.push(s);const c=document.createElement('span');c.className='ch';c.innerHTML=`${esc(s)}<button type="button" aria-label="Remove ${esc(s)}">&times;</button>`;$('button',c).onclick=()=>drop(s);bx.insertBefore(c,inp);inp.value='';render()}
function drop(s){const i=chips.indexOf(s);if(i<0)return;chips.splice(i,1);const c=$$('.ch',bx)[i];c.classList.add('out');setTimeout(()=>c.remove(),RM?0:200)}
inp.addEventListener('input',render);inp.addEventListener('keydown',e=>{if(e.key==='ArrowDown'&&opts.length){e.preventDefault();act=(act+1)%opts.length;mark()}else if(e.key==='ArrowUp'&&opts.length){e.preventDefault();act=(act-1+opts.length)%opts.length;mark()}else if(e.key==='Enter'){e.preventDefault();addChip(opts[act]||SUG.find(s=>s.toLowerCase()===inp.value.trim().toLowerCase()))}else if(e.key==='Backspace'&&!inp.value&&chips.length)drop(chips[chips.length-1]);else if(e.key==='Escape'){ls.hidden=true}});
bx.addEventListener('click',()=>inp.focus());inp.addEventListener('blur',()=>setTimeout(()=>{ls.hidden=true},120));
const SEQ=['des','mot','res','dat'];let k=0;function run(){if(chips.length>=4){[...chips].forEach((s,i)=>later(()=>drop(s),i*150));return}typeInto(inp,SEQ[k++%SEQ.length],120,()=>later(()=>addChip(opts[0]),500))}run();demo(run,2300);
</script>
```
