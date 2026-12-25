# Shrinking Masthead (Navigation & Menus)

> A full-width wordmark that shrinks and glides into the corner of a compact sticky header as you scroll, while the links and a frosted backdrop fade in around it.

Source: https://promptium-jet.vercel.app/fx/nav-shrinking-masthead.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-shrinking-masthead · Library: https://promptium-jet.vercel.app

Tags: navigation, header, scroll, wordmark, sticky

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WORD`: the wordmark text
- `range (45% of viewport)`: scroll distance for the full shrink
- `compact size (20px)`: final wordmark height
- `easing`: ease-in-out cubic on scroll progress

## Code

```html
<h1 class="wm" id="wm"><a href="#">NORTHWALL</a></h1><nav class="bar" id="bar" aria-label="Main"><a href="#">Projects</a><a href="#">Practice</a><a href="#">Journal</a><a href="#" class="pill">Contact</a></nav><main><div class="hs" id="hs"><div class="tg"><span>Landscape &amp; architecture</span><span>Since 2009</span></div><i class="v4 big" style="--a:#cfdbe6;--b:#2d4a69;--c:#eef4f9"></i></div><p class="lede">We design gardens, courtyards and small public buildings that soften the edges of the city.</p><div class="gr"><figure><i class="v0 " style="--a:#ecd9bd;--b:#a6532f;--c:#f7efe2"></i><figcaption><b>Saltmarsh Pavilion</b><span>2026</span></figcaption></figure><figure><i class="v1 " style="--a:#d4dccf;--b:#36533f;--c:#eef2e9"></i><figcaption><b>Field Notes</b><span>2025</span></figcaption></figure><figure><i class="v2 " style="--a:#d8d2e8;--b:#4a4272;--c:#f3f0f8"></i><figcaption><b>Low Tide Hotel</b><span>2025</span></figcaption></figure><figure><i class="v3 " style="--a:#f0d3c3;--b:#86372a;--c:#fbf2ea"></i><figcaption><b>Kiln and Ash</b><span>2024</span></figcaption></figure><figure><i class="v2 " style="--a:#d8d2e8;--b:#4a4272;--c:#f3f0f8"></i><figcaption><b>Low Tide Hotel</b><span>2025</span></figcaption></figure><figure><i class="v0 " style="--a:#ecd9bd;--b:#a6532f;--c:#f7efe2"></i><figcaption><b>Saltmarsh Pavilion</b><span>2026</span></figcaption></figure></div></main>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#ecebe6;color:#111;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}html,body{overflow-y:auto!important;overflow-x:hidden!important;height:auto!important}.bar{position:fixed;top:0;left:0;right:0;height:58px;z-index:4;display:flex;justify-content:flex-end;align-items:center;gap:clamp(12px,3vw,28px);padding:0 4vw;background:#ecebe6;border-bottom:1px solid #11111100;font-size:13.5px}.bar a{color:inherit;text-decoration:none;opacity:0;transform:translateY(-6px)}.bar a:hover{text-decoration:underline}.bar .pill{padding:8px 14px;border-radius:999px;background:#111;color:#ecebe6}.wm{position:fixed;left:0;top:0;z-index:5;margin:0;font:600 100px/.8 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.065em;white-space:nowrap;transform-origin:0 0;will-change:transform;color:#111}.wm a{color:inherit;text-decoration:none}.hs{padding:var(--top,40vh) 4vw 0}.tg{display:flex;justify-content:space-between;gap:16px;font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#5e5d57;padding:14px 0;border-top:1px solid #1111112a}.big{display:block;height:62vh;min-height:180px;margin:3vh 0 10vh;border-radius:4px}.v0{background:radial-gradient(circle at 66% 30%,var(--c) 0 9%,transparent 9.5%),radial-gradient(130% 55% at 18% 100%,var(--b) 0 49.5%,transparent 50%),radial-gradient(110% 46% at 88% 100%,#0000002e 0 49.5%,transparent 50%),linear-gradient(180deg,var(--a),var(--c))}.v1{background:repeating-linear-gradient(180deg,transparent 0 17px,#0000000f 17px 18px),radial-gradient(46% 34% at 50% 58%,var(--b) 0 99%,transparent 100%),linear-gradient(var(--c),var(--a))}.v2{background:radial-gradient(22% 15% at 50% 42%,var(--c) 99%,transparent 100%),linear-gradient(var(--c),var(--c)) 50% 100%/44% 58% no-repeat,linear-gradient(160deg,var(--a),var(--b))}.v3{background:radial-gradient(circle at 50% 56%,var(--c) 0 11%,var(--b) 11.5% 21%,var(--a) 21.5% 29%,var(--b) 29.5% 33%,transparent 33.5%),linear-gradient(200deg,var(--a),var(--c))}.v4{background:linear-gradient(112deg,transparent 0 40%,#ffffff5c 40% 53%,transparent 53.5%),linear-gradient(var(--c),var(--c)) 0 62%/100% 2px no-repeat,linear-gradient(180deg,var(--b) 0 62%,var(--a) 62%)}.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:3vw;padding:0 4vw 30vh}.gr figure{margin:0}.gr i{display:block;aspect-ratio:4/5;border-radius:3px}.gr figcaption{display:flex;justify-content:space-between;font-size:13px;padding-top:10px}.gr figcaption span{color:#77766f}.lede{padding:0 4vw 10vh;font:400 clamp(24px,4vw,44px)/1.2 'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif;letter-spacing:-.02em;max-width:22em;margin:0}@media (max-width:560px){.gr{grid-template-columns:1fr 1fr}.bar a:not(.pill){display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const wm=$('#wm'),bar=$('#bar'),hs=$('#hs'),LK=$$('#bar a');let fs=100,W0=0,H0=0,tk=false;const PAD=()=>Math.max(16,innerWidth*.04),Y0=()=>Math.min(90,innerHeight*.12),HC=20;
function fit(){wm.style.fontSize='100px';const w=wm.scrollWidth;fs=100*(innerWidth-PAD()*2)/w;wm.style.fontSize=fs+'px';W0=wm.offsetWidth;H0=wm.offsetHeight;hs.style.setProperty('--top',(Y0()+H0+18)+'px');upd()}
const ez=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
function upd(){tk=false;const p=ez(clamp(scrollY/(innerHeight*.45),0,1)),s=lerp(1,HC/H0,p),x=PAD(),y=lerp(Y0(),(58-HC)/2,p);
 wm.style.transform=`translate(${x}px,${y}px) scale(${s})`;const q=clamp((p-.55)/.45,0,1);LK.forEach((a,k)=>{const r=clamp(q*1.4-k*.12,0,1);a.style.opacity=r;a.style.transform=`translateY(${(1-r)*-6}px)`});
 bar.style.background=`rgba(236,235,230,${.6+p*.3})`;bar.style.backdropFilter=bar.style.webkitBackdropFilter=`blur(${p*12}px)`;bar.style.borderBottomColor=`rgba(17,17,17,${p*.12})`;bar.style.pointerEvents=q>.5?'auto':'none'}
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',fit);
LK.forEach(a=>a.addEventListener('focus',()=>{if(scrollY<innerHeight*.45)scrollTo({top:innerHeight*.45,behavior:RM?'auto':'smooth'})}));
fit();(function(){let dir=1,v=0;function as(){if(!LIVE||RM)return;if(!document.hidden){v=lerp(v,dir*2.2,.04);scrollBy(0,v);const mx=document.documentElement.scrollHeight-innerHeight;if(scrollY>=mx-2&&dir>0)dir=-1;else if(scrollY<=0&&dir<0)dir=1}requestAnimationFrame(as)}requestAnimationFrame(as)})();
</script>
```
