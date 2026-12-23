# Radial Ring Menu (Navigation & Menus)

> A centre button blooms into a full ring of actions with a springy stagger; a glowing wedge sweeps to the hovered action, the hub names it, and arrow keys rotate the selection.

Source: https://promptium-jet.vercel.app/fx/nav-radial-ring-menu.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-radial-ring-menu · Library: https://promptium-jet.vercel.app

Tags: navigation, radial, menu, keyboard, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RADIUS (118px)`: ring radius
- `RR`: icons and labels
- `stagger 35ms`: per-item opening delay
- `wedge 45deg`: highlight sweep width

## Code

```html
<div class="rg" id="rg" style="--a:0deg"><i class="wd"></i><i class="tr"></i><button class="ri" role="menuitem" style="--i:0;--r:0deg" data-i="0" aria-label="Home" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg></button><button class="ri" role="menuitem" style="--i:1;--r:45deg" data-i="1" aria-label="Search" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button><button class="ri" role="menuitem" style="--i:2;--r:90deg" data-i="2" aria-label="Mail" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></button><button class="ri" role="menuitem" style="--i:3;--r:135deg" data-i="3" aria-label="Calendar" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></button><button class="ri" role="menuitem" style="--i:4;--r:180deg" data-i="4" aria-label="Starred" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/></svg></button><button class="ri" role="menuitem" style="--i:5;--r:225deg" data-i="5" aria-label="Files" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/></svg></button><button class="ri" role="menuitem" style="--i:6;--r:270deg" data-i="6" aria-label="Settings" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/></svg></button><button class="ri" role="menuitem" style="--i:7;--r:315deg" data-i="7" aria-label="Account" tabindex="-1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/></svg></button><button class="hub" id="hub" aria-haspopup="menu" aria-expanded="false"><svg class="ico " width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg><span id="lb" aria-live="polite"></span></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 45%,#161a26,#08090d 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.rg{position:relative;width:320px;height:320px;display:grid;place-items:center}.wd{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from calc(var(--a) - 22.5deg),#7af0d7 0 45deg,transparent 45deg);-webkit-mask:radial-gradient(circle,transparent 70px,#000 71px,#000 158px,transparent 159px);mask:radial-gradient(circle,transparent 70px,#000 71px,#000 158px,transparent 159px);opacity:0;transition:opacity .3s,--a .35s cubic-bezier(.3,1,.4,1);filter:blur(.3px)}@property --a{syntax:'<angle>';inherits:true;initial-value:0deg}.rg.open .wd{opacity:.22}.tr{position:absolute;inset:0;border-radius:50%;border:1px solid #ffffff14;transform:scale(.3);opacity:0;transition:.5s cubic-bezier(.3,1.3,.4,1)}.rg.open .tr{transform:none;opacity:1}.ri{position:absolute;width:56px;height:56px;margin:-28px;left:50%;top:50%;border-radius:50%;border:0;background:#1a1d28;color:#c6cad6;display:grid;place-items:center;box-shadow:inset 0 0 0 1px #ffffff14;transform:rotate(var(--r)) translateY(0) rotate(calc(-1*var(--r))) scale(.2);opacity:0;transition:transform .55s cubic-bezier(.3,1.5,.4,1),opacity .3s,background .25s,color .25s;transition-delay:calc(var(--i)*35ms)}.rg.open .ri{transform:rotate(var(--r)) translateY(-118px) rotate(calc(-1*var(--r))) scale(1);opacity:1}.ri.on{background:#7af0d7;color:#06201b}.hub{position:relative;z-index:2;width:96px;height:96px;border-radius:50%;border:0;background:radial-gradient(circle at 35% 30%,#2f3446,#151821);box-shadow:0 20px 40px -10px #000,inset 0 0 0 1px #ffffff1a;display:grid;place-items:center;color:#fff;font-size:12px;font-weight:600;letter-spacing:.04em}.hub svg{transition:transform .5s cubic-bezier(.3,1.4,.4,1)}.rg.open .hub svg{transform:rotate(135deg)}.hub span{position:absolute;bottom:-34px;white-space:nowrap;color:#7af0d7;opacity:0;transition:.3s}.rg.open .hub span{opacity:1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rg=$('#rg'),hub=$('#hub'),lb=$('#lb'),I=$$('.ri');let open=false,cur=0;
function setOpen(o){open=o;rg.classList.toggle('open',o);hub.setAttribute('aria-expanded',o);I.forEach(b=>b.tabIndex=o?0:-1);if(o)pick(cur)}
function pick(i){cur=(i+I.length)%I.length;rg.style.setProperty('--a',cur*45+'deg');I.forEach((b,k)=>b.classList.toggle('on',k===cur));lb.textContent=I[cur].getAttribute('aria-label')}
hub.addEventListener('click',()=>setOpen(!open));I.forEach((b,i)=>{b.addEventListener('pointerenter',()=>pick(i));b.addEventListener('focus',()=>pick(i));b.addEventListener('click',()=>{pick(i);setOpen(false)})});
addEventListener('keydown',e=>{if(!open)return;if(e.key==='ArrowRight'||e.key==='ArrowDown'){pick(cur+1);I[cur].focus()}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){pick(cur-1);I[cur].focus()}else if(e.key==='Escape'){setOpen(false);hub.focus()}});
let k=0;demo(()=>{k++;if(!open){setOpen(true);return}if(k%10===0){setOpen(false);return}pick(cur+1)},700);
</script>
```
