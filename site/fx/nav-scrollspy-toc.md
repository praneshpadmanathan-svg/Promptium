# Scrollspy Contents (Navigation & Menus)

> A sticky table of contents whose highlight bar stretches to cover every section currently on screen, so the reader always sees exactly which part of the document is in view.

Source: https://promptium-jet.vercel.app/fx/nav-scrollspy-toc.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-scrollspy-toc · Library: https://promptium-jet.vercel.app

Tags: navigation, scrollspy, toc, scroll, docs

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TOC`: section titles and nesting level
- `marker`: top/height computed from visible sections
- `transition .35s`: bar easing

## Code

```html
<div class="lay"><nav class="toc" aria-label="On this page"><small>On this page</small><ul id="ul"><i class="mk" id="mk"></i><li class="l0"><a href="#s0">Introduction</a></li><li class="l0"><a href="#s1">Getting started</a></li><li class="l1"><a href="#s2">Installation</a></li><li class="l1"><a href="#s3">Configuration</a></li><li class="l0"><a href="#s4">Core concepts</a></li><li class="l1"><a href="#s5">State</a></li><li class="l1"><a href="#s6">Effects</a></li><li class="l0"><a href="#s7">Deployment</a></li><li class="l0"><a href="#s8">FAQ</a></li></ul></nav><article><section id="s0"><h2>Introduction</h2><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p></section><section id="s1"><h2>Getting started</h2><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p><div class="cb"></div><p></p><p></p><p></p></section><section id="s2"><h3>Installation</h3><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p></section><section id="s3"><h3>Configuration</h3><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p><div class="cb"></div><p></p><p></p><p></p></section><section id="s4"><h2>Core concepts</h2><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p></section><section id="s5"><h3>State</h3><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p><div class="cb"></div><p></p><p></p><p></p></section><section id="s6"><h3>Effects</h3><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p></section><section id="s7"><h2>Deployment</h2><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p><div class="cb"></div><p></p><p></p><p></p></section><section id="s8"><h2>FAQ</h2><p></p><p></p><p></p><p></p><p></p><p></p><p></p><p></p></section></article></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0d0f15;color:#dfe3ee;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}html,body{overflow:auto!important;height:auto!important}.lay{display:grid;grid-template-columns:200px 1fr;gap:4vw;max-width:900px;margin:0 auto;padding:40px 5vw}.toc{position:sticky;top:40px;align-self:start}.toc small{display:block;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#7d8597;margin-bottom:10px}.toc ul{position:relative;list-style:none;margin:0;padding:0 0 0 14px;border-left:1px solid #2a2f3d}.toc li a{display:block;padding:5px 0;font-size:13.5px;color:#8189a0;text-decoration:none;transition:color .25s}.toc li.l1 a{padding-left:14px;font-size:13px}.toc li a.on{color:#eef1ff}.mk{position:absolute;left:-2px;width:3px;border-radius:3px;background:linear-gradient(#8ab4ff,#c18cff);box-shadow:0 0 12px #8ab4ff88;transition:top .35s cubic-bezier(.3,1,.4,1),height .35s cubic-bezier(.3,1,.4,1)}article h2{margin:0 0 12px;font-size:24px;letter-spacing:-.02em}article h3{margin:0 0 10px;font-size:18px;color:#c9cfdf}section{padding:6px 0 34px}section p{margin:0 0 10px;height:12px;border-radius:6px;background:#1a1e29}section p:nth-child(3n){width:70%}section .cb{height:90px;border-radius:12px;background:#141823;border:1px solid #232838;margin:14px 0}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const S=$$('article section'),A=$$('.toc a'),mk=$('#mk'),ul=$('#ul');if(RM)mk.style.transition='none';
function upd(){let a=-1,b=-1;S.forEach((s,i)=>{const r=s.getBoundingClientRect();if(r.bottom>innerHeight*.08&&r.top<innerHeight*.92){if(a<0)a=i;b=i}});if(a<0)return;
 A.forEach((l,i)=>l.classList.toggle('on',i>=a&&i<=b));const t=A[a].parentNode.offsetTop,e=A[b].parentNode.offsetTop+A[b].parentNode.offsetHeight;mk.style.top=t+'px';mk.style.height=(e-t)+'px'}
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);A.forEach((l,i)=>l.addEventListener('click',e=>{e.preventDefault();S[i].scrollIntoView({behavior:RM?'auto':'smooth'})}));upd();
(function(){let dir=1,v=0;function as(){if(!LIVE||RM)return;v=lerp(v,dir*2.2,.04);scrollBy(0,v);const mx=document.documentElement.scrollHeight-innerHeight;if(scrollY>=mx-2&&dir>0)dir=-1;else if(scrollY<=0&&dir<0)dir=1;requestAnimationFrame(as)}requestAnimationFrame(as)})();
</script>
```
