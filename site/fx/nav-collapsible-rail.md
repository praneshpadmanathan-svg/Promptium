# Collapsible Nav Rail (Navigation & Menus)

> A sidebar that folds from labelled navigation into a slim icon rail: labels fade and slide away, section titles shrink to dividers, tooltips appear on the icons and the active marker glides between items.

Source: https://promptium-jet.vercel.app/fx/nav-collapsible-rail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-collapsible-rail · Library: https://promptium-jet.vercel.app

Tags: navigation, sidebar, rail, tooltip, layout

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--wide / --slim (248px / 76px)`: the two sidebar widths
- `RAIL`: icons and labels
- `transition .5s`: collapse timing

## Code

```html
<div class="app"><nav class="sb" id="sb" aria-label="Sidebar"><div class="hd"><i class="lg"></i><b class="lbl">Northwind</b></div><i class="mk" id="mk"></i><div class="st">Workspace</div><button class="it" data-i="0"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg><span class="lbl">Home</span><span class="tip" role="tooltip">Home</span></button><button class="it" data-i="1"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg><span class="lbl">Analytics</span><span class="tip" role="tooltip">Analytics</span></button><button class="it" data-i="2"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/></svg><span class="lbl">Projects</span><span class="tip" role="tooltip">Projects</span></button><button class="it" data-i="3"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span class="lbl">Calendar</span><span class="tip" role="tooltip">Calendar</span></button><div class="st">Social</div><button class="it" data-i="4"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg><span class="lbl">Messages</span><span class="tip" role="tooltip">Messages</span></button><button class="it" data-i="5"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2"/></svg><span class="lbl">Team</span><span class="tip" role="tooltip">Team</span></button><button class="tg" id="tg" aria-expanded="true" aria-controls="sb"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="m15 6-6 6 6 6"/></svg><span class="lbl">Collapse</span></button></nav><main class="main"><i></i><i></i><i></i><i></i><i></i><i></i></main></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#090a0f;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.app{position:fixed;inset:14px;display:flex;gap:14px}.sb{--wide:248px;--slim:76px;width:var(--wide);flex:none;border-radius:22px;background:#12141b;border:1px solid #ffffff0e;padding:16px 14px;display:flex;flex-direction:column;gap:6px;transition:width .5s cubic-bezier(.6,0,.2,1);position:relative;overflow:visible}.sb.mini{width:var(--slim)}.hd{display:flex;align-items:center;gap:12px;padding:6px 8px 16px}.lg{flex:none;width:30px;height:30px;border-radius:10px;background:linear-gradient(135deg,#55e0c4,#4c7dff)}.lbl{white-space:nowrap;transition:opacity .3s,transform .4s;font-size:14px}.mini .lbl{opacity:0;transform:translateX(-8px);pointer-events:none}.st{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6c7184;padding:12px 12px 4px;white-space:nowrap;height:30px;transition:.4s}.mini .st{color:transparent;padding:12px 4px 4px}.mini .st::after{content:'';display:block;height:1px;background:#ffffff14;margin-top:-4px}.it{position:relative;display:flex;align-items:center;gap:14px;height:44px;padding:0 13px;border-radius:12px;border:0;background:none;color:#a2a7b6;text-align:left;width:100%;transition:color .2s,background .2s}.it:hover{background:#ffffff08;color:#fff}.it[aria-current=page]{color:#fff}.it .ico{flex:none}.mk{position:absolute;left:14px;right:14px;height:44px;border-radius:12px;background:linear-gradient(90deg,#4c7dff33,#55e0c41a);box-shadow:inset 0 0 0 1px #4c7dff55;transition:transform .45s cubic-bezier(.3,1.2,.4,1),left .5s,right .5s;pointer-events:none}.tip{position:absolute;left:calc(100% + 14px);top:50%;transform:translate(-6px,-50%);padding:6px 10px;border-radius:8px;background:#eef0f6;color:#0b0c10;font-size:12.5px;font-weight:600;white-space:nowrap;opacity:0;pointer-events:none;transition:.2s}.mini .it:hover .tip,.mini .it:focus-visible .tip,.mini .it.tp .tip{opacity:1;transform:translate(0,-50%)}.tg{margin-top:auto;display:flex;align-items:center;gap:14px;height:44px;padding:0 13px;border:0;border-radius:12px;background:#ffffff08;color:#a2a7b6}.tg svg{transition:transform .5s}.mini .tg svg{transform:rotate(180deg)}.main{flex:1;border-radius:22px;background:#0f1117;border:1px solid #ffffff0a;padding:24px;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:110px;gap:12px}.main i{border-radius:16px;background:#161922}.main i:first-child{grid-column:span 2;background:linear-gradient(135deg,#1b2340,#161922)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const sb=$('#sb'),mk=$('#mk'),I=$$('.it'),tg=$('#tg');let cur=0;
function mark(i){cur=i;I.forEach((b,k)=>k===i?b.setAttribute('aria-current','page'):b.removeAttribute('aria-current'));mk.style.top='0';mk.style.transform=`translateY(${I[i].offsetTop}px)`}
function mini(o){sb.classList.toggle('mini',o);tg.setAttribute('aria-expanded',!o);tg.setAttribute('aria-label',o?'Expand sidebar':'Collapse sidebar');mk.style.left=o?'14px':'14px'}
I.forEach((b,i)=>b.addEventListener('click',()=>mark(i)));tg.addEventListener('click',()=>mini(!sb.classList.contains('mini')));
if(RM)$$('.sb,.mk,.lbl').forEach(e=>e.style.transition='none');mark(0);
let k=0;demo(()=>{k++;if(k%4===0){mini(!sb.classList.contains('mini'))}else{const n=(cur+1)%I.length;mark(n);I.forEach(b=>b.classList.remove('tp'));if(sb.classList.contains('mini'))I[n].classList.add('tp')}},1300);
</script>
```
