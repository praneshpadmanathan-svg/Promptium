# Glow Border Pricing Tiers (Cards)

> Three pricing tiers whose borders light up where the pointer passes, a featured plan wrapped in a slowly turning conic halo, and prices that roll smoothly when switching between monthly and yearly billing.

Source: https://promptium-jet.vercel.app/fx/card-glow-pricing-tiers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-glow-pricing-tiers · Library: https://promptium-jet.vercel.app

Tags: card, pricing, glow, conic-gradient, toggle

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `TIERS`: names, monthly and yearly prices, features
- `--gx / --gy`: pointer light position
- `halo speed (6s)`: featured border rotation
- `roll (500ms)`: price count duration

## Code

```html
<div class="wr"><div class="bill" role="group" aria-label="Billing period"><i id="bi"></i><button aria-pressed="true" data-p="m">Monthly</button><button aria-pressed="false" data-p="y">Yearly<em>-20%</em></button></div><div class="row" id="row"><article class="tr"><h3>Starter</h3><p class="d">For side projects</p><p class="pr"><span class="cu">$</span><b data-m="0" data-y="0">0</b><span class="per">/mo</span></p><ul><li>3 projects</li><li>Basic analytics</li><li>Community support</li></ul><button>Start free</button></article><article class="tr hot"><span class="pop">Most popular</span><h3>Studio</h3><p class="d">For growing teams</p><p class="pr"><span class="cu">$</span><b data-m="24" data-y="19">24</b><span class="per">/mo</span></p><ul><li>Unlimited projects</li><li>Advanced analytics</li><li>Priority support</li><li>Custom domains</li></ul><button>Choose Studio</button></article><article class="tr"><h3>Scale</h3><p class="d">For organisations</p><p class="pr"><span class="cu">$</span><b data-m="64" data-y="51">64</b><span class="per">/mo</span></p><ul><li>Everything in Studio</li><li>SSO and audit logs</li><li>Dedicated manager</li></ul><button>Choose Scale</button></article></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#07080c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.wr{display:grid;justify-items:center;gap:22px}.bill{display:flex;padding:4px;border-radius:999px;background:#151821;border:1px solid #ffffff12;position:relative}.bill button{position:relative;z-index:1;border:0;background:none;padding:8px 16px;border-radius:999px;font-size:13px;font-weight:600;color:#9aa0b3}.bill button[aria-pressed=true]{color:#0a0b10}.bill i{position:absolute;top:4px;bottom:4px;left:4px;width:var(--w,80px);border-radius:999px;background:#e9ecf5;transition:transform .4s cubic-bezier(.3,1.3,.4,1),width .4s}.bill em{font-style:normal;color:#4fe0a8;font-size:11px;margin-left:4px}.row{display:flex;gap:14px;align-items:stretch}.tr{--gx:-200px;--gy:-200px;position:relative;width:min(29vw,210px);padding:22px 18px;border-radius:22px;background:radial-gradient(240px circle at var(--gx) var(--gy),#ffffff12,transparent 45%),#10121a;display:flex;flex-direction:column;gap:8px}.tr::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(200px circle at var(--gx) var(--gy),#9fb8ff,transparent 60%),#ffffff14;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none}.hot{transform:translateY(-10px);background:radial-gradient(240px circle at var(--gx) var(--gy),#ffffff14,transparent 45%),linear-gradient(170deg,#191c2c,#10121a)}.hot::after{content:'';position:absolute;inset:-1px;border-radius:23px;padding:1.5px;background:conic-gradient(from var(--ha),#7c9cff,#c06bff,#ff7ab6,#ffcf6b,#7c9cff);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);animation:ha 6s linear infinite;filter:drop-shadow(0 0 8px #c06bff88)}@property --ha{syntax:'<angle>';inherits:false;initial-value:0deg}@keyframes ha{to{--ha:360deg}}.pop{position:absolute;top:-11px;left:50%;transform:translateX(-50%);padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;background:linear-gradient(90deg,#7c9cff,#c06bff);white-space:nowrap}.tr h3{margin:0;font-size:16px}.tr .d{margin:0;font-size:12.5px;color:#8b91a5}.pr{margin:8px 0 4px;display:flex;align-items:baseline;gap:2px}.pr b{font:800 34px/1 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.04em;font-variant-numeric:tabular-nums}.cu{color:#9aa0b3}.per{color:#8b91a5;font-size:13px}.tr ul{list-style:none;margin:6px 0 10px;padding:0;display:grid;gap:7px;font-size:12.5px;color:#c4c8d6}.tr li::before{content:'';display:inline-block;width:12px;height:7px;border-left:2px solid #4fe0a8;border-bottom:2px solid #4fe0a8;transform:rotate(-45deg) translateY(-2px);margin-right:8px}.tr button{margin-top:auto;border:0;border-radius:12px;padding:11px;font-size:13.5px;font-weight:700;background:#1d2130;color:#e9ecf5}.hot button{background:linear-gradient(90deg,#7c9cff,#c06bff);color:#fff}@media (max-width:620px){.row{flex-direction:column}.tr{width:78vw}.hot{transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const T=$$('.tr'),P=$$('.bill button'),bi=$('#bi');let per='m',auto=true;
function light(x,y){T.forEach(t=>{const r=t.getBoundingClientRect();t.style.setProperty('--gx',x-r.left+'px');t.style.setProperty('--gy',y-r.top+'px')})}
addEventListener('pointermove',e=>{auto=false;light(e.clientX,e.clientY)});
function roll(el,to){const from=+el.textContent;if(RM||from===to){el.textContent=to;return}const t0=performance.now();(function s(n){const k=Math.min(1,(n-t0)/500),e=1-Math.pow(1-k,3);el.textContent=Math.round(from+(to-from)*e);if(k<1)requestAnimationFrame(s)})(t0)}
function setP(p){per=p;P.forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===p));const b=P.find(b=>b.dataset.p===p);bi.style.width=b.offsetWidth+'px';bi.style.transform=`translateX(${b.offsetLeft-4}px)`;$$('.pr b').forEach(e=>roll(e,+e.dataset[p]))}
P.forEach(b=>b.onclick=()=>setP(b.dataset.p));setP('m');addEventListener('resize',()=>setP(per));
(function loop(ms){if(!auto)return;const t=ms/1000;light(innerWidth/2+Math.sin(t*.8)*innerWidth*.38,innerHeight/2+Math.sin(t*1.3)*innerHeight*.22);if(!RM)requestAnimationFrame(loop)})(1200);
demo(()=>setP(per==='m'?'y':'m'),2600);
</script>
```
