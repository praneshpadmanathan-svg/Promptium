# Worm Pagination (Navigation & Menus)

> Numbered pagination whose highlight travels like an inchworm, stretching to reach the new page before pulling its tail in, with a windowed range of numbers that shifts when you near the edges.

Source: https://promptium-jet.vercel.app/fx/nav-worm-pagination.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-worm-pagination · Library: https://promptium-jet.vercel.app

Tags: navigation, pagination, indicator, accessible, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TOTAL (20)`: number of pages
- `WIN (5)`: numbers shown around the current page
- `stretch / contract (.22s / .26s)`: worm phases

## Code

```html
<div><nav class="pz" aria-label="Pagination"><button id="pv" aria-label="Previous page"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg></button><div class="nums" id="nums"><i class="wm" id="wm"></i></div><button id="nx" aria-label="Next page"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button></nav><p class="info" id="info" aria-live="polite"></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#eef3f8;color:#0d2440;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pz{display:flex;align-items:center;gap:6px;padding:8px;border-radius:18px;background:#fff;box-shadow:0 20px 40px -24px #1d3a5c66,0 0 0 1px #e6ebf2}.pz button{position:relative;z-index:1;min-width:42px;height:42px;padding:0 10px;border:0;border-radius:12px;background:none;font-size:14.5px;font-weight:600;color:#5a6a80;font-variant-numeric:tabular-nums;transition:color .25s}.pz button:hover{color:#0d2440}.pz button[aria-current=page]{color:#fff}.pz button:disabled{opacity:.3;cursor:default}.pz .gap{min-width:24px;text-align:center;color:#a8b3c2;letter-spacing:.1em}.nums{position:relative;display:flex;gap:6px}.wm{position:absolute;top:0;height:42px;border-radius:12px;background:linear-gradient(135deg,#2d6cdf,#18b4c7);box-shadow:0 8px 18px -8px #2d6cdf}.info{margin-top:18px;text-align:center;color:#64758c;font-size:13px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const TOTAL=20,WIN=5,nums=$('#nums'),wm=$('#wm'),info=$('#info');let cur=1,wx=0,ww=42,anim=0;
function range(){let a=Math.max(1,cur-2),b=Math.min(TOTAL,a+WIN-1);a=Math.max(1,b-WIN+1);const r=[];if(a>1){r.push(1);if(a>2)r.push('…')}for(let i=a;i<=b;i++)r.push(i);if(b<TOTAL){if(b<TOTAL-1)r.push('…');r.push(TOTAL)}return r}
function render(){$$('button,.gap',nums).forEach(e=>e.remove());range().forEach(p=>{if(p==='…'){const s=document.createElement('span');s.className='gap';s.textContent='…';s.setAttribute('aria-hidden','true');nums.appendChild(s);return}
 const b=document.createElement('button');b.textContent=p;b.setAttribute('aria-label','Page '+p);if(p===cur)b.setAttribute('aria-current','page');b.onclick=()=>go(p);nums.appendChild(b)});$('#pv').disabled=cur===1;$('#nx').disabled=cur===TOTAL;info.textContent=`Page ${cur} of ${TOTAL}`}
function place(t,anim){const b=$('[aria-current=page]',nums),nx=b.offsetLeft,nw=b.offsetWidth;if(!anim||RM){wx=nx;ww=nw;wm.style.transition='none';wm.style.left=wx+'px';wm.style.width=ww+'px';return}
 const L=Math.min(wx,nx),R=Math.max(wx+ww,nx+nw);wm.style.transition='left .22s cubic-bezier(.5,0,.5,1),width .22s cubic-bezier(.5,0,.5,1)';wm.style.left=L+'px';wm.style.width=(R-L)+'px';
 clearTimeout(anim);setTimeout(()=>{wm.style.transition='left .26s cubic-bezier(.3,1.3,.4,1),width .26s cubic-bezier(.3,1.3,.4,1)';wm.style.left=nx+'px';wm.style.width=nw+'px';wx=nx;ww=nw},220)}
function go(p){p=clamp(p,1,TOTAL);if(p===cur)return;const ob=$('[aria-current=page]',nums),ox=ob.offsetLeft;cur=p;render();
 const nb=$('[aria-current=page]',nums);wm.style.transition='none';wm.style.left=wx+'px';wm.offsetWidth;place(0,true)}
$('#pv').onclick=()=>go(cur-1);$('#nx').onclick=()=>go(cur+1);render();place(0,false);addEventListener('resize',()=>place(0,false));
let d=1;demo(()=>{const step=[1,1,2,1,3][Math.floor(Math.random()*5)];let n=cur+d*step;if(n>TOTAL||n<1){d=-d;n=cur+d*step}go(n)},1200);
</script>
```
