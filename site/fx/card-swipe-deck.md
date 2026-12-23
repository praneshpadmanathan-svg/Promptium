# Swipe Deck (Cards)

> A stack of cards you can drag and fling left or right: the top card rotates with your drag, a Keep or Skip stamp fades in by direction, and the next card rises from the pile with a spring.

Source: https://promptium-jet.vercel.app/fx/card-swipe-deck.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-swipe-deck · Library: https://promptium-jet.vercel.app

Tags: card, swipe, drag, gesture, stack

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FLING (110px)`: drag distance that commits a swipe
- `rotation (drag/14 deg)`: tilt while dragging
- `SWP`: cards: title, line and gradient
- `arrow keys`: swipe from the keyboard

## Code

```html
<div><div class="dk" id="dk" aria-live="polite"></div><div class="ac"><button id="no" aria-label="Skip">&#10005;</button><button id="ok" aria-label="Keep">&#10003;</button></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:linear-gradient(160deg,#fff1ea,#f1e9ff);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.dk{position:relative;width:min(76vw,290px);aspect-ratio:3/4;touch-action:none}.cd{position:absolute;inset:0;border-radius:26px;overflow:hidden;background:linear-gradient(165deg,var(--a),var(--b));box-shadow:0 26px 50px -24px #2a1440aa;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:22px;user-select:none;cursor:grab;will-change:transform}.cd::before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 75% 22%,#ffffffb0 0 9%,transparent 10%),radial-gradient(ellipse at 50% 120%,#00000055,transparent 60%)}.cd::after{content:'';position:absolute;left:-10%;right:-10%;bottom:28%;height:38%;background:linear-gradient(#ffffff2a,#ffffff10);clip-path:polygon(0 100%,18% 40%,32% 70%,52% 10%,70% 60%,84% 35%,100% 100%)}.cd h3,.cd p{position:relative;z-index:1;margin:0}.cd h3{font:800 30px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.04em}.cd p{opacity:.85;margin-top:6px;font-size:14px}.sp{position:absolute;top:22px;z-index:2;padding:6px 12px;border:3px solid;border-radius:10px;font:800 20px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.08em;opacity:0}.sp.k{left:20px;color:#d6ffe9;transform:rotate(-14deg)}.sp.s{right:20px;color:#ffe0e6;transform:rotate(14deg)}.ac{display:flex;justify-content:center;gap:18px;margin-top:22px}.ac button{width:58px;height:58px;border-radius:50%;border:0;background:#fff;box-shadow:0 12px 24px -12px #2a144088;font-size:22px;font-weight:700;color:#ff5a7a}.ac button+button{color:#22b57a}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const SWP=[["Kyoto", "Temples at dawn", "#ffb199", "#ff6a88"], ["Reykjavik", "Northern lights", "#9be7ff", "#4f6dff"], ["Marrakesh", "Spice markets", "#ffd36e", "#ff8a3d"], ["Queenstown", "Lakes and peaks", "#a8f0c6", "#2fb38a"], ["Lisbon", "Tiled hills", "#d9c2ff", "#8b5cf6"]],dk=$('#dk');const FLING=110;let q=0,drag=null;
function mk(i){const [t,l,a,b]=SWP[i%SWP.length],e=document.createElement('article');e.className='cd';e.style.setProperty('--a',a);e.style.setProperty('--b',b);e.setAttribute('aria-label',t+', '+l);e.innerHTML=`<span class="sp k">KEEP</span><span class="sp s">SKIP</span><h3>${t}</h3><p>${l}</p>`;return e}
function layout(){$$('.cd',dk).forEach((c,i,a)=>{const d=a.length-1-i;c.style.zIndex=10-d;if(c!==drag?.el){c.style.transition=RM?'none':'transform .5s cubic-bezier(.3,1.4,.4,1)';c.style.transform=`translateY(${d*14}px) scale(${1-d*.05})`;c.style.opacity=d>2?0:1}})}
function fill(){while($$('.cd',dk).length<4){dk.prepend(mk(q++))}layout()}
function topCard(){const a=$$('.cd',dk);return a[a.length-1]}
function fling(dir){const c=topCard();if(!c)return;c.style.transition=RM?'none':'transform .45s cubic-bezier(.3,.6,.4,1),opacity .45s';c.style.transform=`translate(${dir*innerWidth}px,-40px) rotate(${dir*28}deg)`;c.style.opacity=0;$(dir>0?'.sp.k':'.sp.s',c).style.opacity=1;setTimeout(()=>{c.remove();fill()},RM?0:430)}
function move(c,dx,dy){c.style.transform=`translate(${dx}px,${dy}px) rotate(${dx/14}deg)`;$('.sp.k',c).style.opacity=clamp(dx/FLING,0,1);$('.sp.s',c).style.opacity=clamp(-dx/FLING,0,1)}
dk.addEventListener('pointerdown',e=>{const c=topCard();if(!c)return;drag={el:c,x:e.clientX,y:e.clientY};c.style.transition='none';dk.setPointerCapture(e.pointerId)});
dk.addEventListener('pointermove',e=>{if(drag)move(drag.el,e.clientX-drag.x,(e.clientY-drag.y)*.4)});
dk.addEventListener('pointerup',e=>{if(!drag)return;const dx=e.clientX-drag.x,c=drag.el;drag=null;if(Math.abs(dx)>FLING)fling(Math.sign(dx));else{move(c,0,0);layout()}});
$('#no').onclick=()=>fling(-1);$('#ok').onclick=()=>fling(1);addEventListener('keydown',e=>{if(e.key==='ArrowLeft')fling(-1);if(e.key==='ArrowRight')fling(1)});fill();
let ph=0;demo(()=>{const c=topCard();if(!c)return;const dir=ph++%3===1?-1:1;c.style.transition='transform .6s cubic-bezier(.3,1,.4,1)';move(c,dir*60,-6);later(()=>fling(dir),650)},1900);
</script>
```
