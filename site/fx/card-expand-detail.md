# Expand to Detail Card (Cards)

> Tapping a card in a grid grows it smoothly into a full detail view with the FLIP technique: the artwork, title and badge stay attached while the extra content fades in, then it folds back into place.

Source: https://promptium-jet.vercel.app/fx/card-expand-detail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-expand-detail · Library: https://promptium-jet.vercel.app

Tags: card, flip, expand, shared-element, grid

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FLIP duration (620ms)`: expand and collapse timing
- `EXP`: card titles and gradient colors
- `Escape / close button`: collapse

## Code

```html
<div class="gr" id="gr"><button class="cd" data-i="0" style="--a:#7fc8f8;--b:#3b6fd1" aria-label="Open Alpine lake"><i class="art"></i><small>Trail 14</small><h3>Alpine lake</h3></button><button class="cd" data-i="1" style="--a:#ffc58a;--b:#e0703c" aria-label="Open Desert dunes"><i class="art"></i><small>Route 9</small><h3>Desert dunes</h3></button><button class="cd" data-i="2" style="--a:#9be3b4;--b:#2f8f63" aria-label="Open Pine valley"><i class="art"></i><small>Loop 3</small><h3>Pine valley</h3></button><button class="cd" data-i="3" style="--a:#d5b8ff;--b:#7a4ee0" aria-label="Open Coastal cliffs"><i class="art"></i><small>Path 21</small><h3>Coastal cliffs</h3></button></div><i class="ov" id="ov"></i><section class="dt" id="dt" role="dialog" aria-modal="true" aria-labelledby="dh"><i class="art"></i><small id="dg"></small><h3 id="dh"></h3><div class="bd"><p>A gentle day route with wide views, two shaded rest points and a short scramble near the top. Best early, before the light flattens.</p><div class="m"><b><u>Distance</u>11.4 km</b><b><u>Climb</u>620 m</b><b><u>Time</u>4 h 10</b></div></div><button class="x" id="x" aria-label="Close">&times;</button></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#e9edf5;color:#121725;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.gr{display:grid;grid-template-columns:repeat(2,min(40vw,200px));gap:14px}.cd{position:relative;height:min(30vh,170px);border-radius:22px;overflow:hidden;border:0;padding:0;text-align:left;background:#fff;box-shadow:0 18px 40px -22px #1c2a4a66;color:#121725}.cd .art{position:absolute;inset:0;background:radial-gradient(circle at 70% 20%,#ffffffaa,transparent 30%),linear-gradient(160deg,var(--a),var(--b))}.cd .art::after{content:'';position:absolute;left:0;right:0;bottom:0;height:45%;background:linear-gradient(transparent,#00000055)}.cd h3{position:absolute;left:16px;bottom:14px;margin:0;color:#fff;font:700 18px/1.1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.02em}.cd small{position:absolute;top:14px;left:16px;padding:5px 9px;border-radius:999px;background:#ffffff33;backdrop-filter:blur(6px);color:#fff;font-size:11px;font-weight:700}.ov{position:fixed;inset:0;background:#0b1020;opacity:0;pointer-events:none;transition:opacity .4s}.ov.on{opacity:.45;pointer-events:auto}.dt{position:fixed;z-index:5;border-radius:26px;overflow:hidden;background:#fff;box-shadow:0 40px 90px -30px #0b1020;display:none;color:#121725}.dt.on{display:block}.dt .art{position:absolute;left:0;right:0;top:0;height:46%;background:radial-gradient(circle at 70% 20%,#ffffffaa,transparent 30%),linear-gradient(160deg,var(--a),var(--b))}.dt h3{position:absolute;left:22px;top:calc(46% - 46px);margin:0;color:#fff;font:700 26px/1.1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.03em}.dt small{position:absolute;top:18px;left:22px;padding:5px 9px;border-radius:999px;background:#ffffff33;color:#fff;font-size:11px;font-weight:700}.dt .bd{position:absolute;left:22px;right:22px;top:calc(46% + 18px);opacity:0;transform:translateY(12px);transition:opacity .35s .25s,transform .45s .25s}.dt.full .bd{opacity:1;transform:none}.bd p{margin:0 0 14px;color:#5a6276;font-size:14px;line-height:1.5}.bd .m{display:flex;gap:10px}.bd .m b{flex:1;padding:12px;border-radius:14px;background:#f2f4f9;font-size:13px}.bd .m b u{display:block;text-decoration:none;color:#8a92a6;font-size:11px;font-weight:500;margin-bottom:2px}.x{position:absolute;top:14px;right:14px;width:38px;height:38px;border-radius:50%;border:0;background:#ffffff33;color:#fff;font-size:20px;line-height:1;opacity:0;transition:opacity .3s .2s}.dt.full .x{opacity:1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const C=$$('.cd'),dt=$('#dt'),ov=$('#ov');let open=-1,busy=false;const D=RM?1:620,EZ='cubic-bezier(.3,1,.3,1)';
function target(){const w=Math.min(innerWidth-32,440),h=Math.min(innerHeight-40,520);return{l:(innerWidth-w)/2,t:(innerHeight-h)/2,w,h}}
function rect(e){const r=e.getBoundingClientRect();return{l:r.left,t:r.top,w:r.width,h:r.height}}
function place(r){Object.assign(dt.style,{left:r.l+'px',top:r.t+'px',width:r.w+'px',height:r.h+'px'})}
function expand(i){if(busy||open>=0)return;busy=true;open=i;const c=C[i],a=rect(c),b=target();['--a','--b'].forEach(k=>dt.style.setProperty(k,c.style.getPropertyValue(k)));$('#dh').textContent=$('h3',c).textContent;$('#dg').textContent=$('small',c).textContent;
 place(b);dt.classList.add('on');c.style.visibility='hidden';ov.classList.add('on');
 const an=dt.animate([{transform:`translate(${a.l-b.l}px,${a.t-b.t}px) scale(${a.w/b.w},${a.h/b.h})`,borderRadius:'60px'},{transform:'none',borderRadius:'26px'}],{duration:D,easing:EZ});
 an.onfinish=()=>{dt.classList.add('full');$('#x').focus({preventScroll:true});busy=false}}
function collapse(){if(busy||open<0)return;busy=true;const c=C[open],a=rect(c),b=target();dt.classList.remove('full');ov.classList.remove('on');
 const an=dt.animate([{transform:'none'},{transform:`translate(${a.l-b.l}px,${a.t-b.t}px) scale(${a.w/b.w},${a.h/b.h})`}],{duration:D*.8,easing:EZ,fill:'forwards'});
 an.onfinish=()=>{dt.classList.remove('on');an.cancel();c.style.visibility='';c.focus({preventScroll:true});open=-1;busy=false}}
C.forEach((c,i)=>c.addEventListener('click',()=>expand(i)));$('#x').addEventListener('click',collapse);ov.addEventListener('click',collapse);addEventListener('keydown',e=>{if(e.key==='Escape')collapse()});
let k=0;demo(()=>{if(open>=0)collapse();else expand(k++%C.length)},2300);
</script>
```
