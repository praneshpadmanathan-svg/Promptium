# Shared Spotlight Team Grid (Cards)

> A grid of team cards lit by one shared spotlight: as the pointer moves, a soft glow and a bright rim travel across every card border at once, so neighbouring cards catch the edge of the same light.

Source: https://promptium-jet.vercel.app/fx/card-spotlight-team-grid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-spotlight-team-grid · Library: https://promptium-jet.vercel.app

Tags: cards, grid, spotlight, team, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TEAM`: names, roles and avatar colour pairs
- `rim (220px circle)`: size of the light on the borders
- `glow (360px circle, #ffffff10)`: size and strength of the inner wash
- `columns (3)`: grid columns; rows follow
- `demo path`: the orbit the light follows before you touch it

## Code

```html
<section class="tg" id="tg" aria-label="Team"><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag0" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2b880"/><stop offset="1" stop-color="#7a3e2b"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag0)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">IC</text></svg><div><b>Ines Calloway</b><small>Creative Director</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fd0c7"/><stop offset="1" stop-color="#1f4f4a"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag1)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">TM</text></svg><div><b>Theo Marchetti</b><small>Lead Engineer</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c3b5f5"/><stop offset="1" stop-color="#3a2f6b"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag2)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">AO</text></svg><div><b>Amara Osei</b><small>Product Designer</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f5a9b8"/><stop offset="1" stop-color="#6b2a3a"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag3)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">RT</text></svg><div><b>Ren Takahara</b><small>Motion Designer</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag4" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b9d98a"/><stop offset="1" stop-color="#334d1d"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag4)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">LB</text></svg><div><b>Lior Bensimon</b><small>Producer</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article><article class="tc"><svg class="av" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="ag5" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9cc4f5"/><stop offset="1" stop-color="#1f3a66"/></linearGradient></defs><rect width="64" height="64" rx="32" fill="url(#ag5)"/><circle cx="32" cy="26" r="11" fill="#ffffff30"/><path d="M12 58c3-11 11-17 20-17s17 6 20 17" fill="#ffffff26"/><text x="32" y="38" text-anchor="middle" font-family="Georgia,serif" font-size="20" fill="#fff">ML</text></svg><div><b>Maya Lindqvist</b><small>Brand Strategist</small></div><div class="ln"><a href="#">Profile</a><a href="#">Work</a></div></article></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.tg{width:min(94vw,820px);display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(6px,1.6vmin,14px)}.tc{--x:-999px;--y:-999px;position:relative;border-radius:clamp(12px,2vmin,18px);padding:clamp(10px,2.6vmin,22px);background:#12141b;overflow:hidden;display:flex;flex-direction:column;gap:clamp(4px,1.2vmin,10px);min-width:0}.tc::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(220px circle at var(--x) var(--y),#ffffffb8,#ffffff14 60%),#ffffff10;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}.tc::after{content:'';position:absolute;inset:0;background:radial-gradient(360px circle at var(--x) var(--y),#ffffff10,transparent 50%);pointer-events:none}.av{width:clamp(28px,8vmin,56px);height:auto;flex:none}.tc b{display:block;font:400 clamp(13px,2.4vmin,18px)/1.15 Georgia,'Times New Roman',serif;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.tc small{display:block;font-size:clamp(10px,1.6vmin,12.5px);color:#9ea4b5;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.tc .ln{margin-top:auto;display:flex;gap:6px}.tc .ln a{font-size:clamp(9px,1.5vmin,11px);letter-spacing:.08em;text-transform:uppercase;color:#c9cede;text-decoration:none;padding:4px 8px;border-radius:99px;background:#ffffff0a;transition:background .3s}.tc .ln a:hover,.tc .ln a:focus-visible{background:#ffffff1c}@media (max-width:520px){.tc .ln{display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const T=$$('.tc');function light(x,y){T.forEach(c=>{const r=c.getBoundingClientRect();c.style.setProperty('--x',(x-r.left).toFixed(1)+'px');c.style.setProperty('--y',(y-r.top).toFixed(1)+'px')})}
addEventListener('pointermove',e=>light(e.clientX,e.clientY));
const g=$('#tg');let t=0,ax=0,ay=0;if(!RM)loop(dt=>{if(!LIVE)return;t+=dt;const r=g.getBoundingClientRect(),tx=r.left+r.width*(.5+.48*Math.sin(t*.55)),ty=r.top+r.height*(.5+.55*Math.sin(t*.9+.6));
 ax=ax?lerp(ax,tx,.08):tx;ay=ay?lerp(ay,ty,.08):ty;light(ax,ay)});else{const r=g.getBoundingClientRect();light(r.left+r.width*.3,r.top+r.height*.3)}
</script>
```
