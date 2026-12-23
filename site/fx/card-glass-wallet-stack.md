# Frosted Wallet Stack (Cards)

> Three frosted-glass pass cards rest in a neat stack over drifting colour; open the stack to fan them out, pick one and it glides to the front as the rest tuck back in.

Source: https://promptium-jet.vercel.app/fx/card-glass-wallet-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-glass-wallet-stack · Library: https://promptium-jet.vercel.app

Tags: card, glassmorphism, stack, wallet, spring

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `GLW`: card titles, lines and gradient colours
- `FAN (118px)`: spacing when the stack is open
- `backdrop-filter blur(18px)`: frost strength

## Code

```html
<div class="bl" aria-hidden="true"><i></i><i></i><i></i></div><div class="wl" id="wl"><button class="pc" style="--a:#8fd3ff;--b:#6b7dff" aria-label="Library pass"><div class="r"><b>Library pass</b><i class="ch"></i></div><span>No. 0042 7781</span></button><button class="pc" style="--a:#ffb4d0;--b:#b36bff" aria-label="Studio access"><div class="r"><b>Studio access</b><i class="ch"></i></div><span>Member since 2021</span></button><button class="pc" style="--a:#9ff2c8;--b:#2fb3a0" aria-label="Transit card"><div class="r"><b>Transit card</b><i class="ch"></i></div><span>Zones 1 to 4</span></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0d0b18;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.bl{position:fixed;inset:0;filter:blur(50px);opacity:.75}.bl i{position:absolute;width:46vmin;height:46vmin;border-radius:50%;animation:dr 14s ease-in-out infinite alternate}.bl i:nth-child(1){background:#6b7dff;left:8%;top:10%}.bl i:nth-child(2){background:#ff7ab6;right:6%;top:30%;animation-delay:-5s}.bl i:nth-child(3){background:#2fd3a0;left:30%;bottom:0;animation-delay:-9s}@keyframes dr{to{transform:translate(8vmin,-6vmin) scale(1.2)}}.wl{position:relative;width:min(84vw,330px);height:210px}.pc{position:absolute;left:0;top:0;width:100%;height:200px;border-radius:22px;border:0;padding:20px 22px;text-align:left;display:flex;flex-direction:column;justify-content:space-between;color:#fff;background:linear-gradient(135deg,color-mix(in srgb,var(--a) 45%,transparent),color-mix(in srgb,var(--b) 30%,transparent));backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%);box-shadow:inset 0 0 0 1px #ffffff40,inset 0 1px 0 #ffffff70,0 24px 40px -20px #0009;transition:transform .7s cubic-bezier(.3,1.3,.4,1),filter .5s}.pc b{font-size:19px;letter-spacing:-.01em}.pc span{font:500 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:.85}.pc .ch{width:42px;height:30px;border-radius:7px;background:linear-gradient(135deg,#fff8,#fff2);box-shadow:inset 0 0 0 1px #fff6}.pc .r{display:flex;justify-content:space-between;align-items:center}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const wl=$('#wl'),C=$$('.pc',wl);const FAN=118;let order=C.map((_,i)=>i),open=false;
function lay(){const n=order.length;order.forEach((ci,pos)=>{const c=C[ci];c.style.zIndex=n-pos;if(open){c.style.transform=`translateY(${(pos-1)*FAN*.62}px) rotate(${(pos-1)*-3}deg) scale(.92)`;c.style.filter='none'}else{c.style.transform=`translateY(${pos*-14}px) scale(${1-pos*.06})`;c.style.filter=pos?'brightness(.8)':'none'}c.setAttribute('aria-expanded',open)})}
C.forEach((c,ci)=>c.addEventListener('click',()=>{if(!open){open=true}else{order=[ci,...order.filter(k=>k!==ci)];open=false}lay()}));
if(RM)C.forEach(c=>c.style.transition='none');lay();
let k=0;demo(()=>{if(!open){open=true;lay()}else{const ci=order[(k++%2)+1];order=[ci,...order.filter(v=>v!==ci)];open=false;lay()}},1700);
</script>
```
