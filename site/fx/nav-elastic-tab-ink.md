# Elastic Tab Ink (Navigation & Menus)

> A tab indicator that stretches like elastic: its leading edge races to the new tab while the trailing edge follows, and the panels slide across in step, with full arrow-key support.

Source: https://promptium-jet.vercel.app/fx/nav-elastic-tab-ink.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-elastic-tab-ink · Library: https://promptium-jet.vercel.app

Tags: navigation, tabs, indicator, accessible, elastic

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `lead / trail (.28s / .5s)`: edge timings that create the stretch
- `TABS`: labels and tint per tab
- `1500 (ms)`: auto-demo interval

## Code

```html
<div class="tw"><div class="tl" role="tablist" aria-label="Account"><i class="ink" id="ink"></i><button role="tab" id="t0" aria-controls="p0" aria-selected="true" tabindex="0" data-c="#7c9cff">Overview</button><button role="tab" id="t1" aria-controls="p1" aria-selected="false" tabindex="-1" data-c="#46d7b0">Activity</button><button role="tab" id="t2" aria-controls="p2" aria-selected="false" tabindex="-1" data-c="#ffb35c">Billing</button><button role="tab" id="t3" aria-controls="p3" aria-selected="false" tabindex="-1" data-c="#ff7ab6">Team members</button><button role="tab" id="t4" aria-controls="p4" aria-selected="false" tabindex="-1" data-c="#b38cff">API</button></div><div class="pv"><div class="trk" id="trk"><section class="pn" role="tabpanel" id="p0" aria-labelledby="t0" style="--c:#7c9cff"><h3>Overview</h3><p>Everything about overview in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section><section class="pn" role="tabpanel" id="p1" aria-labelledby="t1" style="--c:#46d7b0"><h3>Activity</h3><p>Everything about activity in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section><section class="pn" role="tabpanel" id="p2" aria-labelledby="t2" style="--c:#ffb35c"><h3>Billing</h3><p>Everything about billing in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section><section class="pn" role="tabpanel" id="p3" aria-labelledby="t3" style="--c:#ff7ab6"><h3>Team members</h3><p>Everything about team members in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section><section class="pn" role="tabpanel" id="p4" aria-labelledby="t4" style="--c:#b38cff"><h3>API</h3><p>Everything about api in one calm view.</p><div class="rows"><i></i><i></i><i></i></div></section></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.tw{width:min(92vw,640px)}.tl{position:relative;display:flex;gap:4px;padding:6px;border-radius:16px;background:#171922;border:1px solid #ffffff10}.tl button{position:relative;z-index:1;flex:auto;border:0;background:none;padding:11px 10px;border-radius:11px;font-size:14px;font-weight:500;color:#9196a6;transition:color .3s}.tl button[aria-selected=true]{color:#0b0c10}.ink{position:absolute;top:6px;bottom:6px;left:var(--l);right:var(--r);border-radius:11px;background:var(--c);box-shadow:0 6px 24px -6px var(--c);transition:left var(--tl) cubic-bezier(.5,0,.2,1),right var(--tr) cubic-bezier(.5,0,.2,1),background .4s,box-shadow .4s}.pv{margin-top:14px;border-radius:18px;overflow:hidden;background:#13151c;border:1px solid #ffffff0d}.trk{display:flex;transition:transform .6s cubic-bezier(.6,0,.2,1)}.pn{flex:none;width:100%;padding:24px;min-height:190px;display:grid;gap:12px;align-content:start}.pn h3{margin:0;font-size:20px;letter-spacing:-.02em}.pn p{margin:0;color:#8f94a3;font-size:14px}.rows{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.rows i{height:64px;border-radius:12px;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 32%,#1a1d27),#1a1d27);box-shadow:inset 0 0 0 1px #ffffff0c}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const T=$$('[role=tab]'),ink=$('#ink'),trk=$('#trk'),tl=$('.tl');let cur=0;
function sel(i,focus){const a=T[i],r=tl.getBoundingClientRect(),b=a.getBoundingClientRect(),right=i>cur;
 ink.style.setProperty('--tl',RM?'0s':right?'.5s':'.28s');ink.style.setProperty('--tr',RM?'0s':right?'.28s':'.5s');
 ink.style.setProperty('--l',(b.left-r.left)+'px');ink.style.setProperty('--r',(r.right-b.right)+'px');ink.style.setProperty('--c',a.dataset.c);
 T.forEach((t,k)=>{t.setAttribute('aria-selected',k===i);t.tabIndex=k===i?0:-1});trk.style.transform=`translateX(${-i*100}%)`;if(RM)trk.style.transition='none';cur=i;if(focus)a.focus()}
T.forEach((t,i)=>t.addEventListener('click',()=>sel(i)));
tl.addEventListener('keydown',e=>{const n=T.length;if(e.key==='ArrowRight')sel((cur+1)%n,1);else if(e.key==='ArrowLeft')sel((cur+n-1)%n,1);else if(e.key==='Home')sel(0,1);else if(e.key==='End')sel(n-1,1)});
addEventListener('resize',()=>sel(cur));sel(0);let d=1;demo(()=>{let n=cur+d;if(n<0||n>=T.length){d=-d;n=cur+d}sel(n)},1500);
</script>
```
