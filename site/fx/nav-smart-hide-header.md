# Smart Hide Header (Navigation & Menus)

> A large page header that condenses into a compact bar as you leave the top, slips away while you read downward and glides back the moment you scroll up, with a reading-progress hairline along its edge.

Source: https://promptium-jet.vercel.app/fx/nav-smart-hide-header.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-smart-hide-header · Library: https://promptium-jet.vercel.app

Tags: navigation, header, scroll, sticky, progress

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CONDENSE (60px)`: scroll distance before the header condenses
- `HIDE_AFTER (220px)`: distance before hide-on-scroll starts
- `DELTA (6px)`: scroll jitter ignored before toggling

## Code

```html
<header id="hd"><span class="lg">The Ledger</span><nav aria-label="Sections"><a href="#">World</a><a href="#">Culture</a><a href="#">Science</a><a href="#">Ideas</a></nav><i class="pg" id="pg"></i></header><main><article class="ar"><i class="th" style="--h:210"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:330"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:30"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:160"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:260"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:10"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:190"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:290"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:50"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:140"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:210"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:330"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:30"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:160"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:260"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:10"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:190"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:290"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:50"></i><div><b></b><p></p><p class="s"></p></div></article><article class="ar"><i class="th" style="--h:140"></i><div><b></b><p></p><p class="s"></p></div></article></main>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#f3f1ec;color:#1d1d1b;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}html,body{overflow:auto!important;height:auto!important}header{position:fixed;top:0;left:0;right:0;z-index:5;padding:0 6vw;height:120px;display:flex;align-items:center;gap:20px;background:#fbfaf7e6;backdrop-filter:blur(14px);border-bottom:1px solid #00000010;transition:height .45s cubic-bezier(.3,1,.4,1),transform .45s cubic-bezier(.3,1,.4,1),box-shadow .3s}header.c{height:62px;box-shadow:0 8px 30px -18px #0004}header.h{transform:translateY(-100%)}.lg{font:700 34px/1 Georgia,'Times New Roman',serif;letter-spacing:-.03em;transition:font-size .45s}.c .lg{font-size:22px}nav{margin-left:auto;display:flex;gap:4px}nav a{padding:8px 12px;border-radius:999px;font-size:14px;color:#3a3a3a;text-decoration:none}nav a:hover{background:#0000000a}.pg{position:absolute;left:0;bottom:-1px;height:2px;width:100%;transform-origin:left;transform:scaleX(var(--p,0));background:linear-gradient(90deg,#e0763c,#c9417b)}main{max-width:760px;margin:0 auto;padding:150px 6vw 40px;display:grid;gap:16px}.ar{display:flex;gap:16px;padding:16px;border-radius:16px;background:#fff;box-shadow:0 1px 0 #0000000d}.th{flex:none;width:110px;height:84px;border-radius:12px;background:linear-gradient(135deg,hsl(var(--h) 60% 70%),hsl(calc(var(--h) + 40) 60% 55%))}.ar div{flex:1;display:grid;gap:8px;align-content:center}.ar b,.ar p{display:block;height:12px;border-radius:6px;background:#ecebe6;margin:0}.ar b{width:60%;height:16px;background:#dcdad2}.ar p.s{width:75%}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const hd=$('#hd'),pg=$('#pg');let last=0;const CONDENSE=60,HIDE_AFTER=220,DELTA=6;
function upd(){const y=scrollY,mx=document.documentElement.scrollHeight-innerHeight;hd.classList.toggle('c',y>CONDENSE);
 if(Math.abs(y-last)>DELTA){hd.classList.toggle('h',y>last&&y>HIDE_AFTER);last=y}pg.style.setProperty('--p',(mx>0?y/mx:0).toFixed(4))}
addEventListener('scroll',upd,{passive:true});hd.addEventListener('focusin',()=>hd.classList.remove('h'));upd();
(function(){let t=0,v=0;const plan=[[520,1],[180,-1],[700,1],[260,-1],[900,1],[2400,-1]];let pi=0,start=0;
 function st(){if(!LIVE||RM)return;const [len,dir]=plan[pi%plan.length];v=lerp(v,dir*3,.05);scrollBy(0,v);if(Math.abs(scrollY-start)>=len||scrollY<=0&&dir<0||scrollY>=document.documentElement.scrollHeight-innerHeight-1&&dir>0){pi++;start=scrollY;v*=.3}requestAnimationFrame(st)}requestAnimationFrame(st)})();
</script>
```
