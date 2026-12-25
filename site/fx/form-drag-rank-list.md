# Drag-to-Rank List (Forms & Inputs)

> A ranking question where rows lift with a soft shadow as you drag them, the others glide out of the way and the rank numbers roll to their new values; it also works fully from the keyboard.

Source: https://promptium-jet.vercel.app/fx/form-drag-rank-list.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-drag-rank-list · Library: https://promptium-jet.vercel.app

Tags: form, drag-and-drop, sortable, ranking, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RANK`: label, hint and hue of each row
- `ROW (48px + 8px gap)`: row height and spacing
- `glide (.5s cubic-bezier(.16,1,.3,1))`: reorder timing
- `keys`: Space to grab or drop, arrows to move, Escape to drop

## Code

```html
<div class="fm"><h2>What matters most to you?</h2><p>Drag to rank. With a keyboard, focus a row, press Space, then use the arrow keys.</p><ol class="ls" id="ls" aria-label="Priorities, most important first"><li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>1</i></span><i class="ic" style="--h:30" aria-hidden="true"></i><div><b>Speed</b><small>Pages load in under a second</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li><li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>2</i></span><i class="ic" style="--h:150" aria-hidden="true"></i><div><b>Price</b><small>Fair, simple and predictable</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li><li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>3</i></span><i class="ic" style="--h:280" aria-hidden="true"></i><div><b>Design</b><small>Calm, considered interfaces</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li><li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>4</i></span><i class="ic" style="--h:200" aria-hidden="true"></i><div><b>Support</b><small>Real people, quick replies</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li><li tabindex="0" aria-roledescription="sortable item"><span class="no"><i>5</i></span><i class="ic" style="--h:340" aria-hidden="true"></i><div><b>Privacy</b><small>Your data stays yours</small></div><span class="hd" aria-hidden="true"><svg viewBox="0 0 16 16"><circle cx="5" cy="4" r="1.4"/><circle cx="11" cy="4" r="1.4"/><circle cx="5" cy="8" r="1.4"/><circle cx="11" cy="8" r="1.4"/><circle cx="5" cy="12" r="1.4"/><circle cx="11" cy="12" r="1.4"/></svg></span></li></ol><p class="sr" id="live" aria-live="assertive"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%);color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}:root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}.fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}.fm h2{margin:0 0 4px;font:600 18px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}.fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}.fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}.fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}.btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s cubic-bezier(.16,1,.3,1),background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}.ls{position:relative;list-style:none;margin:0;padding:0}.ls li{position:absolute;left:0;right:0;top:0;height:48px;display:grid;grid-template-columns:26px 28px 1fr auto;align-items:center;gap:10px;padding:0 12px;border-radius:12px;background:#1b1b20;box-shadow:inset 0 0 0 1px #ffffff0d;transition:transform .5s cubic-bezier(.16,1,.3,1),box-shadow .3s,background .3s;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none;outline-offset:2px}.ls li.drag,.ls li.lift,.ls li.grab{z-index:3;background:#24242a;box-shadow:inset 0 0 0 1px var(--ac),0 22px 40px -14px #000d}.ls li.drag{transition:box-shadow .3s,background .3s;cursor:grabbing}.no{display:inline-grid;overflow:hidden;width:22px;height:22px;border-radius:7px;background:#2a2a31;font:600 12px/22px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;text-align:center}.no i{grid-area:1/1;font-style:normal}.r1 .no{background:var(--ac);color:#17130d}.no i.in{animation:ni .45s cubic-bezier(.16,1,.3,1)}.no i.out{animation:no .35s forwards}@keyframes ni{from{transform:translateY(100%)}}@keyframes no{to{transform:translateY(-100%)}}.ic{width:28px;height:28px;border-radius:9px;background:linear-gradient(140deg,hsl(var(--h) 50% 64%),hsl(var(--h) 42% 36%))}.ls b{font-size:14px;font-weight:600;display:block}.ls small{display:block;font-size:12px;color:#8d8a93;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ls li>div{min-width:0}.hd{width:16px;height:16px;color:#5d5a63}.hd svg{width:100%;height:100%;fill:currentColor}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const ls=$('#ls'),L=$$('li',ls),live=$('#live');let ord=L.map((_,i)=>i),grab=-1;const GAP=8;
const ROW=()=>L[0].offsetHeight+GAP,name=el=>$('b',el).textContent;
function setNo(el,n){const b=$('.no',el),o=b.lastElementChild;if(o&&o.textContent==String(n)&&!o.classList.contains('out'))return;const i=document.createElement('i');i.textContent=n;b.appendChild(i);if(o){if(RM)o.remove();else{o.classList.add('out');setTimeout(()=>o.remove(),360)}}if(!RM)i.classList.add('in');el.classList.toggle('r1',n===1)}
function lay(skip){const r=ROW();ls.style.height=(L.length*r-GAP)+'px';ord.forEach((id,pos)=>{const el=L[id];if(el!==skip)el.style.transform=`translateY(${pos*r}px)`;setNo(el,pos+1);el.setAttribute('aria-label',`${name(el)}, rank ${pos+1} of ${L.length}`)})}
function move(id,to){const from=ord.indexOf(id);to=clamp(to,0,L.length-1);if(from===to)return false;ord.splice(from,1);ord.splice(to,0,id);return true}
L.forEach((el,id)=>{let sy=0,base=0,on=false;
 el.addEventListener('pointerdown',e=>{if(e.button)return;on=true;sy=e.clientY;base=ord.indexOf(id)*ROW();el.classList.add('drag');el.style.transform=`translateY(${base}px) scale(1.02)`;try{el.setPointerCapture(e.pointerId)}catch(_){}});
 el.addEventListener('pointermove',e=>{if(!on)return;const r=ROW(),y=clamp(base+e.clientY-sy,-8,(L.length-1)*r+8);el.style.transform=`translateY(${y}px) scale(1.02)`;if(move(id,Math.round(y/r)))lay(el)});
 const up=()=>{if(!on)return;on=false;el.classList.remove('drag');lay();live.textContent=`${name(el)} moved to rank ${ord.indexOf(id)+1}`};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);
 el.addEventListener('keydown',e=>{const pos=ord.indexOf(id);
  if(e.key===' '||e.key==='Enter'){e.preventDefault();if(grab===id){grab=-1;el.classList.remove('grab');live.textContent=`${name(el)} dropped at rank ${pos+1}`}else{if(grab>=0)L[grab].classList.remove('grab');grab=id;el.classList.add('grab');live.textContent=`${name(el)} grabbed, rank ${pos+1}. Use the arrow keys to move it.`}return}
  if(e.key==='Escape'&&grab===id){grab=-1;el.classList.remove('grab');return}
  const d=e.key==='ArrowUp'?-1:e.key==='ArrowDown'?1:0;if(!d)return;e.preventDefault();
  if(grab===id){if(move(id,pos+d)){lay();live.textContent=`${name(el)}, rank ${ord.indexOf(id)+1}`}}else{const n=ord[clamp(pos+d,0,L.length-1)];L[n].focus()}})});
addEventListener('resize',()=>lay());
if(RM)L.forEach(el=>el.style.transition='none');
lay();
demo(()=>{const id=Math.floor(Math.random()*L.length),pos=ord.indexOf(id);let to=Math.floor(Math.random()*L.length);if(to===pos)to=(pos+2)%L.length;const el=L[id];el.classList.add('lift');later(()=>{move(id,to);lay();later(()=>el.classList.remove('lift'),650)},260)},2100);
</script>
```
