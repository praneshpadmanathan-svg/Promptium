# Magnetic Indicator Bar (Navigation & Menus)

> A pill navigation whose items lean toward the cursor like magnets, with a soft hover highlight and a solid active indicator that stretch between items, leading edge first.

Source: https://promptium-jet.vercel.app/fx/nav-magnetic-indicator-bar.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-magnetic-indicator-bar · Library: https://promptium-jet.vercel.app

Tags: navigation, magnetic, indicator, pill, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `pull (0.18 / 0.12)`: magnet strength of item and label
- `lead / trail (0.26 / 0.13)`: edge speeds that make the indicator stretch
- `--ind`: active indicator colour
- `1800 (ms)`: auto-demo step

## Code

```html
<div class="wrap"><nav class="mb" id="mb" aria-label="Primary"><span class="hl" aria-hidden="true"></span><span class="ind" aria-hidden="true"></span><button type="button"><span class="lb">Index</span></button><button type="button"><span class="lb">Studio</span></button><button type="button"><span class="lb">Work</span></button><button type="button"><span class="lb">Journal</span></button><button type="button"><span class="lb">Contact</span></button></nav><p class="cap"><span>Now viewing</span><b id="cap" aria-live="polite"></b></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0c0c0e;color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.wrap{display:grid;justify-items:center;gap:26px;padding:20px}.mb{position:relative;display:flex;padding:6px;border-radius:999px;background:#17171b;box-shadow:inset 0 0 0 1px #ffffff12,0 24px 60px -30px #000}.mb button{position:relative;z-index:2;border:0;background:none;border-radius:999px;padding:11px clamp(10px,2.6vw,20px);font-size:clamp(12px,3.4vw,14px);font-weight:500;letter-spacing:.01em;color:#a3a1a8;transition:transform .5s cubic-bezier(.16,1,.3,1),color .35s}.mb button .lb{display:inline-block;transition:transform .5s cubic-bezier(.16,1,.3,1)}.mb button[aria-current=page]{color:#111013}.mb button:hover:not([aria-current=page]){color:#f2eee6}.mb button:focus-visible{outline-offset:-2px}.ind,.hl{position:absolute;left:0;top:6px;bottom:6px;border-radius:999px;pointer-events:none}.ind{z-index:1;background:var(--ind,#efe9dc);box-shadow:0 6px 18px -6px #efe9dc55}.hl{z-index:0;background:#ffffff0e;opacity:0;transition:opacity .35s}.hv .hl{opacity:1}.cap{margin:0;display:flex;gap:12px;align-items:baseline;font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.16em;text-transform:uppercase;color:#6f6d75}#cap{display:inline-grid;overflow:hidden;font:italic 400 clamp(26px,6vw,48px)/1.15 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;letter-spacing:-.01em;text-transform:none;color:#ece8e1}#cap i{grid-area:1/1;font-style:inherit}body{background:radial-gradient(70% 60% at 50% 40%,#1a1a20,#0c0c0e)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const nav=$('#mb'),B=$$('#mb button'),ind=$('.ind'),hl=$('.hl'),cap=$('#cap');let cur=0,L=0,R=0,tL=0,tR=0,hL=0,hR=0,thL=0,thR=0,raf=0;
const bnd=i=>[B[i].offsetLeft,B[i].offsetLeft+B[i].offsetWidth];
function kick(){if(!raf)raf=requestAnimationFrame(tick)}
function tick(){raf=0;const rt=tR>R+.5||tL>L+.5,a=RM?1:(rt?.26:.13),b=RM?1:(rt?.13:.26);R=lerp(R,tR,a);L=lerp(L,tL,b);
 const hr=thR>hR+.5||thL>hL+.5;hR=lerp(hR,thR,RM?1:(hr?.3:.17));hL=lerp(hL,thL,RM?1:(hr?.17:.3));
 ind.style.transform=`translateX(${L}px)`;ind.style.width=Math.max(0,R-L)+'px';hl.style.transform=`translateX(${hL}px)`;hl.style.width=Math.max(0,hR-hL)+'px';
 if(Math.abs(R-tR)+Math.abs(L-tL)+Math.abs(hR-thR)+Math.abs(hL-thL)>.3)kick()}
function capSet(t){const o=cap.firstElementChild;if(o&&o.textContent===t)return;const n=document.createElement('i');n.textContent=t;cap.appendChild(n);if(RM||!o){if(o)o.remove();return}
 const op={duration:650,easing:'cubic-bezier(.16,1,.3,1)'};n.animate([{transform:'translateY(100%)',opacity:0},{transform:'none',opacity:1}],op);o.animate([{transform:'none',opacity:1},{transform:'translateY(-100%)',opacity:0}],op).onfinish=()=>o.remove()}
function sel(i){cur=i;B.forEach((b,k)=>b.setAttribute('aria-current',k===i?'page':'false'));[tL,tR]=bnd(i);capSet(B[i].textContent);kick()}
B.forEach((b,i)=>{const lb=$('.lb',b);
 b.addEventListener('pointermove',e=>{if(RM)return;const r=b.getBoundingClientRect(),dx=e.clientX-r.left-r.width/2,dy=e.clientY-r.top-r.height/2;b.style.transform=`translate(${dx*.18}px,${dy*.3}px)`;lb.style.transform=`translate(${dx*.12}px,${dy*.2}px)`});
 b.addEventListener('pointerenter',()=>{[thL,thR]=bnd(i);if(!nav.classList.contains('hv')){hL=thL;hR=thR}nav.classList.add('hv');kick()});
 b.addEventListener('pointerleave',()=>{b.style.transform=lb.style.transform=''});
 b.addEventListener('click',()=>sel(i));
 b.addEventListener('keydown',e=>{const d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();B[(i+d+B.length)%B.length].focus()}})});
nav.addEventListener('pointerleave',()=>nav.classList.remove('hv'));
addEventListener('resize',()=>{[tL,tR]=bnd(cur);L=tL;R=tR;kick()});
sel(0);L=tL;R=tR;kick();
let dk=0;demo(()=>{dk=(dk+1+Math.floor(Math.random()*2))%B.length;[thL,thR]=bnd(dk);if(!nav.classList.contains('hv')){hL=thL;hR=thR}nav.classList.add('hv');kick();later(()=>{sel(dk);later(()=>nav.classList.remove('hv'),600)},500)},1900);
</script>
```
