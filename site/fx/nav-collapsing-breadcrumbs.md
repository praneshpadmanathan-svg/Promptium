# Collapsing Breadcrumbs (Navigation & Menus)

> A breadcrumb path that grows one level at a time with sliding crumbs, then folds its middle levels into an ellipsis button that opens a small popover listing the hidden steps.

Source: https://promptium-jet.vercel.app/fx/nav-collapsing-breadcrumbs.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-collapsing-breadcrumbs · Library: https://promptium-jet.vercel.app

Tags: navigation, breadcrumbs, popover, accessible, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `MAX (4)`: visible crumbs before the middle collapses
- `CR`: path labels
- `1100 (ms)`: auto-demo step

## Code

```html
<div class="card"><nav aria-label="Breadcrumb"><ol id="ol"></ol></nav><h2 class="ttl" id="ttl">Home</h2><div class="body"><i></i><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#eef1f7;color:#1b2233;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.card{width:min(92vw,680px);padding:22px 24px;border-radius:18px;background:#fff;box-shadow:0 20px 50px -20px #2a3a6633,0 0 0 1px #e8ebf2}ol{display:flex;flex-wrap:nowrap;align-items:center;gap:2px;margin:0;padding:0;list-style:none;font-size:14.5px;min-height:34px}li{display:flex;align-items:center;animation:in .45s cubic-bezier(.2,.8,.2,1) both;white-space:nowrap}li+li::before{content:'';width:7px;height:7px;border-top:1.5px solid #b5bccb;border-right:1.5px solid #b5bccb;transform:rotate(45deg);margin:0 10px 0 6px}@keyframes in{from{opacity:0;transform:translateX(-10px)}}li a,li button{border:0;background:none;padding:6px 8px;border-radius:8px;color:#5b6477;text-decoration:none;transition:background .2s,color .2s}li a:hover,li button:hover{background:#f1f3f8;color:#1b2233}li:last-child a{color:#1b2233;font-weight:600;pointer-events:none}.el{position:relative}.el button{letter-spacing:.1em;font-weight:700}.pop{position:absolute;top:calc(100% + 8px);left:0;min-width:170px;padding:6px;border-radius:12px;background:#fff;box-shadow:0 18px 40px -12px #1b223355,0 0 0 1px #e8ebf2;display:grid;opacity:0;transform:translateY(-6px) scale(.97);transform-origin:top left;transition:.2s;pointer-events:none;z-index:2}.pop.on{opacity:1;transform:none;pointer-events:auto}.pop a{padding:8px 10px;border-radius:8px;color:#3a4255;text-decoration:none;font-size:14px}.pop a:hover,.pop a:focus-visible{background:#f1f3f8}.body{margin-top:18px;display:grid;grid-template-columns:2fr 1fr;gap:12px}.body i{height:120px;border-radius:14px;background:linear-gradient(135deg,#eef2ff,#f6f0ff)}.body i+i{background:linear-gradient(135deg,#fff4ea,#ffeef3)}.ttl{margin:16px 0 0;font:600 26px/1.1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em;color:#1b2233}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const CR=["Home", "Workspace", "Projects", "Atlas", "Design", "Specs", "Revision 4"],MAX=4,ol=$('#ol'),ttl=$('#ttl');let depth=1,pop=null;
function render(){const path=CR.slice(0,depth);let vis=path.map((t,i)=>({t,i}));let hidden=[];
 if(path.length>MAX){hidden=vis.slice(1,path.length-2);vis=[vis[0],{el:1},...vis.slice(-2)]}
 const old=new Set($$('li',ol).map(l=>l.dataset.k));ol.innerHTML='';
 vis.forEach(v=>{const li=document.createElement('li');if(v.el){li.className='el';li.dataset.k='el';li.innerHTML=`<button aria-label="Show ${hidden.length} hidden levels" aria-expanded="false">&hellip;</button><div class="pop" role="menu">${hidden.map(h=>`<a href="#" role="menuitem" data-i="${h.i}">${h.t}</a>`).join('')}</div>`}
  else{li.dataset.k=v.i;li.innerHTML=`<a href="#" data-i="${v.i}" ${v.i===depth-1?'aria-current="page"':''}>${v.t}</a>`}
  if(old.has(li.dataset.k)||RM)li.style.animation='none';ol.appendChild(li)});
 ttl.textContent=CR[depth-1];const e=$('.el',ol);if(e){const b=$('button',e),p=$('.pop',e);pop=p;b.onclick=ev=>{ev.stopPropagation();const o=!p.classList.contains('on');p.classList.toggle('on',o);b.setAttribute('aria-expanded',o);if(o)$('a',p).focus()}}else pop=null}
ol.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();depth=+a.dataset.i+1;render()});
addEventListener('click',()=>pop&&pop.classList.remove('on'));addEventListener('keydown',e=>{if(e.key==='Escape'&&pop)pop.classList.remove('on')});
render();let dir=1;demo(()=>{if(depth===CR.length&&pop&&!pop.classList.contains('on')&&dir>0){pop.classList.add('on');dir=0;return}if(dir===0){pop&&pop.classList.remove('on');dir=-1}
 depth+=dir>0?1:-2;if(depth<=1){depth=1;dir=1}render()},1100);
</script>
```
