# Cascading 3D Dropdown (Navigation & Menus)

> A workspace switcher whose options unfold downward one after another like hinged cards in 3D, with roving keyboard focus, a check on the chosen item and a reverse fold on close.

Source: https://promptium-jet.vercel.app/fx/nav-cascade-dropdown.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-cascade-dropdown · Library: https://promptium-jet.vercel.app

Tags: navigation, dropdown, 3d, keyboard, accessible

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotateX(-80deg)`: hinge angle of folded items
- `40ms`: stagger between items
- `DDI`: options and their swatch colors

## Code

```html
<div class="dw" id="dw"><button class="tr" id="tr" aria-haspopup="listbox" aria-expanded="false" aria-controls="ls"><i class="sw" id="sw" style="--c:#7aa2ff"></i><b id="nm">Personal</b><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button><ul class="ls" id="ls" role="listbox" aria-label="Workspace" tabindex="-1"><li role="option" id="o0" style="--i:0;--n:5" aria-selected="true" data-c="#7aa2ff"><i class="sw" style="--c:#7aa2ff"></i>Personal<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li><li role="option" id="o1" style="--i:1;--n:5" aria-selected="false" data-c="#ff8fb1"><i class="sw" style="--c:#ff8fb1"></i>Design team<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li><li role="option" id="o2" style="--i:2;--n:5" aria-selected="false" data-c="#ffc26b"><i class="sw" style="--c:#ffc26b"></i>Marketing<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li><li role="option" id="o3" style="--i:3;--n:5" aria-selected="false" data-c="#62e3b5"><i class="sw" style="--c:#62e3b5"></i>Engineering<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li><li role="option" id="o4" style="--i:4;--n:5" aria-selected="false" data-c="#a7adbd"><i class="sw" style="--c:#a7adbd"></i>Archive<svg class="ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg></li></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 30%,#1a1e2b,#090a0e 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.dw{position:relative;width:280px}.tr{width:100%;display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;border:1px solid #ffffff14;background:#171a22;text-align:left}.sw{flex:none;width:26px;height:26px;border-radius:8px;background:var(--c);box-shadow:inset 0 0 0 1px #ffffff30}.tr b{flex:1;font-weight:600;font-size:14.5px}.tr svg{transition:transform .4s}.open .tr svg{transform:rotate(180deg)}.ls{position:absolute;top:calc(100% + 8px);left:0;right:0;margin:0;padding:6px;list-style:none;border-radius:16px;perspective:600px;pointer-events:none}.open .ls{pointer-events:auto}.ls li{display:flex;align-items:center;gap:12px;padding:11px 12px;margin-bottom:4px;border-radius:12px;background:#1b1e28;box-shadow:0 10px 20px -10px #000,inset 0 0 0 1px #ffffff0e;font-size:14px;color:#c5c9d6;transform-origin:50% 0;transform:rotateX(-80deg);opacity:0;transition:transform .45s cubic-bezier(.3,1.2,.4,1),opacity .3s,background .2s;transition-delay:calc((var(--n) - var(--i))*30ms)}.open .ls li{transform:none;opacity:1;transition-delay:calc(var(--i)*40ms)}.ls li.ac{background:#252a38;color:#fff}.ls li .ck{margin-left:auto;opacity:0;color:#62e3b5}.ls li[aria-selected=true] .ck{opacity:1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const dw=$('#dw'),tr=$('#tr'),ls=$('#ls'),O=$$('li',ls);let open=false,ac=0,sel=0;
function setOpen(o){open=o;dw.classList.toggle('open',o);tr.setAttribute('aria-expanded',o);if(o){active(sel);ls.focus({preventScroll:true})}}
function active(i){ac=(i+O.length)%O.length;O.forEach((o,k)=>o.classList.toggle('ac',k===ac));ls.setAttribute('aria-activedescendant',O[ac].id)}
function choose(i){sel=i;O.forEach((o,k)=>o.setAttribute('aria-selected',k===i));$('#nm').textContent=O[i].textContent;$('#sw').style.setProperty('--c',O[i].dataset.c);setOpen(false);tr.focus({preventScroll:true})}
tr.addEventListener('click',()=>setOpen(!open));O.forEach((o,i)=>{o.addEventListener('pointerenter',()=>active(i));o.addEventListener('click',()=>choose(i))});
ls.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();active(ac+1)}else if(e.key==='ArrowUp'){e.preventDefault();active(ac-1)}else if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(ac)}else if(e.key==='Escape'){setOpen(false);tr.focus()}});
tr.addEventListener('keydown',e=>{if(e.key==='ArrowDown'&&!open){e.preventDefault();setOpen(true)}});addEventListener('pointerdown',e=>{if(open&&!dw.contains(e.target))setOpen(false)});
let st=0,tg=1;demo(()=>{st++;if(!open){setOpen(true);tg=(sel+1+Math.floor(Math.random()*3))%O.length;return}if(ac!==tg){active(ac+1);return}choose(tg)},520);
</script>
```
