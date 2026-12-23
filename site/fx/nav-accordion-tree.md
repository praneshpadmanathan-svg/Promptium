# Accordion Menu Tree (Navigation & Menus)

> A sidebar menu whose groups open with true height animation, rotating chevrons and a threaded guide line, while the active page carries a soft pill that follows you between levels.

Source: https://promptium-jet.vercel.app/fx/nav-accordion-tree.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-accordion-tree · Library: https://promptium-jet.vercel.app

Tags: navigation, accordion, sidebar, tree, css-grid

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `grid-template-rows 0fr/1fr`: height animation technique
- `TREE`: groups, icons and children
- `single (true)`: close other groups when one opens

## Code

```html
<nav class="pn" aria-label="Main"><div class="gp"><button aria-expanded="false" ><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>Dashboard</button></div><div class="gp"><button aria-expanded="false" aria-controls="sb1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/></svg>Projects<svg class="ch" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button><div class="sub" id="sb1"><div><ul><li><a href="#" style="--i:0" tabindex="-1">Atlas</a></li><li><a href="#" style="--i:1" tabindex="-1">Beacon</a></li><li><a href="#" style="--i:2" tabindex="-1">Cinder</a></li></ul></div></div></div><div class="gp"><button aria-expanded="false" aria-controls="sb2"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>Reports<svg class="ch" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button><div class="sub" id="sb2"><div><ul><li><a href="#" style="--i:0" tabindex="-1">Weekly</a></li><li><a href="#" style="--i:1" tabindex="-1">Quarterly</a></li><li><a href="#" style="--i:2" tabindex="-1">Custom</a></li></ul></div></div></div><div class="gp"><button aria-expanded="false" aria-controls="sb3"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2"/></svg>Team<svg class="ch" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button><div class="sub" id="sb3"><div><ul><li><a href="#" style="--i:0" tabindex="-1">Members</a></li><li><a href="#" style="--i:1" tabindex="-1">Roles</a></li><li><a href="#" style="--i:2" tabindex="-1">Invites</a></li></ul></div></div></div><div class="gp"><button aria-expanded="false" aria-controls="sb4"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/></svg>Settings<svg class="ch" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg></button><div class="sub" id="sb4"><div><ul><li><a href="#" style="--i:0" tabindex="-1">Profile</a></li><li><a href="#" style="--i:1" tabindex="-1">Billing</a></li></ul></div></div></div></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#f4f2fb;color:#17151f;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pn{width:270px;padding:12px;border-radius:20px;background:#fff;box-shadow:0 30px 60px -30px #3b2a6a55,0 0 0 1px #ecebf3}.gp>button{width:100%;display:flex;align-items:center;gap:12px;padding:11px 12px;border:0;border-radius:12px;background:none;color:#3c3a4a;font-size:14.5px;font-weight:500;text-align:left;transition:background .2s}.gp>button:hover{background:#f5f4fa}.gp>button .ch{margin-left:auto;transition:transform .35s cubic-bezier(.3,1.3,.4,1);color:#a3a0b5}.gp>button[aria-expanded=true] .ch{transform:rotate(90deg)}.gp>button[aria-expanded=true]{color:#17151f}.sub{display:grid;grid-template-rows:0fr;transition:grid-template-rows .4s cubic-bezier(.3,1,.4,1)}.sub.on{grid-template-rows:1fr}.sub>div{overflow:hidden}.sub ul{list-style:none;margin:2px 0 6px 23px;padding:0 0 0 14px;border-left:1.5px solid #e6e4ef}.sub a{position:relative;display:block;padding:8px 10px;border-radius:9px;font-size:13.5px;color:#6b6880;text-decoration:none;opacity:0;transform:translateX(-6px);transition:opacity .3s,transform .4s,color .2s}.sub.on a{opacity:1;transform:none;transition-delay:calc(var(--i)*50ms + 80ms)}.sub a:hover{color:#17151f}.sub a[aria-current=page]{color:#5b3df5;background:#f1edff;font-weight:600}.sub a[aria-current=page]::before{content:'';position:absolute;left:-16px;top:8px;bottom:8px;width:2px;border-radius:2px;background:#5b3df5}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const G=$$('.gp').filter(g=>$('.sub',g));const single=true;
function tog(g,o){const b=$('button',g),s=$('.sub',g);b.setAttribute('aria-expanded',o);s.classList.toggle('on',o);$$('a',s).forEach(a=>a.tabIndex=o?0:-1)}
G.forEach(g=>$('button',g).addEventListener('click',()=>{const o=$('button',g).getAttribute('aria-expanded')!=='true';if(single)G.forEach(x=>x!==g&&tog(x,false));tog(g,o)}));
function cur(a){$$('.sub a').forEach(x=>x.removeAttribute('aria-current'));a.setAttribute('aria-current','page')}
$$('.sub a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();cur(a)}));if(RM)$$('.sub').forEach(s=>s.style.transition='none');
let gi=0,ai=0;tog(G[0],true);cur($('.sub a',G[0]));demo(()=>{const A=$$('.sub a',G[gi]);ai++;if(ai<A.length){cur(A[ai]);return}ai=0;tog(G[gi],false);gi=(gi+1)%G.length;tog(G[gi],true);cur($$('.sub a',G[gi])[0])},900);
</script>
```
