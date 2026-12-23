# Stacking Notification Cards (Cards)

> Incoming notifications slide in on top of a compact stack; tap the stack and every card springs out into a list with a stagger, then folds back into a neat pile.

Source: https://promptium-jet.vercel.app/fx/card-notification-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-notification-stack · Library: https://promptium-jet.vercel.app

Tags: card, notifications, stack, spring, list

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NOTE`: titles, lines, icons and accent colours
- `GAP (78px)`: spacing in the expanded list
- `MAX (6)`: cards kept before the oldest drops

## Code

```html
<div class="ns"><div class="hd"><span id="cnt" aria-live="polite">Notifications</span><button id="tg" aria-expanded="false">Show all</button></div><div class="st" id="st" role="list"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 30% 0,#24304f,#090b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.ns{position:relative;width:min(90vw,340px);height:330px}.hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;color:#c9cfe0;font-size:13px}.hd button{border:0;background:#ffffff14;border-radius:99px;padding:6px 12px;color:#e8ecf7;font-size:12px}.st{position:relative;width:100%;border:0;padding:0;background:none;display:block;text-align:left;height:280px}.nt{position:absolute;left:0;right:0;top:0;display:flex;gap:12px;align-items:center;padding:14px;border-radius:18px;background:#1b1f2bee;backdrop-filter:blur(14px);box-shadow:inset 0 0 0 1px #ffffff12,0 18px 30px -18px #000;color:#eef1f8;transition:transform .6s cubic-bezier(.3,1.3,.4,1),opacity .4s;transform-origin:50% 0}.nt .ib{flex:none;width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 22%,transparent);color:var(--c)}.nt b{display:block;font-size:14px}.nt span{font-size:12.5px;color:#a3abc2}.nt time{margin-left:auto;align-self:flex-start;font-size:11px;color:#7d859c}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const NOTE=[["Build finished", "Release 4.2 is ready to ship", "bolt", "#7c9cff"], ["New comment", "Ana replied in Design review", "chat", "#ff8fb1"], ["Calendar", "Standup moves to 10:30", "cal", "#ffc26b"], ["Invite accepted", "Theo joined the workspace", "users", "#62e3b5"], ["Weekly report", "Traffic up 14% this week", "chart", "#b38cff"]],ICO={"bolt": "<svg class=\"ico \" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M13 2 4 14h7l-1 8 9-12h-7z\"/></svg>", "chat": "<svg class=\"ico \" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 5h16v11H9l-5 4z\"/></svg>", "cal": "<svg class=\"ico \" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"2\"/><path d=\"M3 10h18M8 3v4M16 3v4\"/></svg>", "users": "<svg class=\"ico \" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"9\" cy=\"8\" r=\"3.5\"/><path d=\"M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2\"/></svg>", "chart": "<svg class=\"ico \" width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 20V10M10 20V4M16 20v-7M22 20H2\"/></svg>"},st=$('#st'),tg=$('#tg'),cnt=$('#cnt');const GAP=78,MAX=6;let open=false,q=0,items=[];
function lay(){items.forEach((e,i)=>{const z=items.length-i;e.style.zIndex=z;if(open){e.style.transform=`translateY(${i*GAP}px)`;e.style.opacity=1;e.style.transitionDelay=(i*.045)+'s'}else{e.style.transform=`translateY(${Math.min(i,2)*12}px) scale(${1-Math.min(i,2)*.05})`;e.style.opacity=i>2?0:1;e.style.transitionDelay='0s'}});tg.textContent=open?'Collapse':'Show all';tg.setAttribute('aria-expanded',open);cnt.textContent=items.length+' notifications'}
function push(){const [t,l,i,c]=NOTE[q++%NOTE.length],e=document.createElement('div');e.className='nt';e.setAttribute('role','listitem');e.style.setProperty('--c',c);e.innerHTML=`<span class="ib">${ICO[i]}</span><div><b>${t}</b><span>${l}</span></div><time>now</time>`;e.style.transform='translateY(-40px) scale(.96)';e.style.opacity=0;if(RM)e.style.transition='none';st.prepend(e);items.unshift(e);if(items.length>MAX){items.pop().remove()}e.getBoundingClientRect();lay()}
tg.addEventListener('click',()=>{open=!open;lay()});st.addEventListener('click',()=>{open=!open;lay()});
push();push();push();let k=0;demo(()=>{if(k++%3===2){open=!open;lay()}else push()},1700);
</script>
```
