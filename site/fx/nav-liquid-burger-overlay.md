# Liquid Burger Overlay (Navigation & Menus)

> The burger icon folds into a cross while a full-screen menu pours down with a bulging liquid edge, its links rising in a stagger once the surface settles.

Source: https://promptium-jet.vercel.app/fx/nav-liquid-burger-overlay.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#nav-liquid-burger-overlay · Library: https://promptium-jet.vercel.app

Tags: navigation, fullscreen-menu, svg, hamburger, stagger

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `bulge (.28)`: how far the liquid edge dips while moving
- `900 (ms)`: pour duration
- `link delays`: --i stagger in .ov a
- `fill colors`: linearGradient #lq

## Code

```html
<p class="bgt">Studio</p><svg class="lq" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="lq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4d9a6"/><stop offset=".5" stop-color="#f2b8a0"/><stop offset="1" stop-color="#d9a8d8"/></linearGradient></defs><path id="lp" fill="url(#lq)" d="M0 0H100V0Q50 0 0 0Z"/></svg><header class="top" id="top"><span class="brand">Fieldnote</span><button class="bt" id="bt" aria-label="Open menu" aria-expanded="false" aria-controls="ov"><i></i><i></i><i></i></button></header><nav class="ov" id="ov" aria-label="Site"><a href="#" style="--i:0" tabindex="-1"><small>01</small>Work</a><a href="#" style="--i:1" tabindex="-1"><small>02</small>Studio</a><a href="#" style="--i:2" tabindex="-1"><small>03</small>Journal</a><a href="#" style="--i:3" tabindex="-1"><small>04</small>Contact</a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#10131a;color:#f4f1ea;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}.top{position:fixed;top:0;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:24px 28px;z-index:3}.brand{font:600 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;transition:color .4s}.bt{width:52px;height:52px;border-radius:50%;border:1px solid #ffffff33;background:#ffffff0a;position:relative}.bt i{position:absolute;left:15px;right:15px;height:2px;border-radius:2px;background:currentColor;transition:transform .5s cubic-bezier(.7,0,.2,1),opacity .3s}.bt i:nth-child(1){top:19px}.bt i:nth-child(2){top:25px}.bt i:nth-child(3){top:31px}.open .bt i:nth-child(1){transform:translateY(6px) rotate(45deg)}.open .bt i:nth-child(2){transform:scaleX(0);opacity:0}.open .bt i:nth-child(3){transform:translateY(-6px) rotate(-45deg)}.open .brand,.open .bt{color:#10131a}.open .bt{border-color:#10131a33}.bt{color:#f4f1ea;transition:color .4s,border-color .4s}svg.lq{position:fixed;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}.ov{position:fixed;inset:0;z-index:2;display:flex;flex-direction:column;justify-content:center;padding:0 10vw;gap:1vh;pointer-events:none}.open .ov{pointer-events:auto}.ov a{font:400 9vmin/1.05 Georgia,'Times New Roman',serif;color:#10131a;text-decoration:none;letter-spacing:-.02em;display:flex;align-items:baseline;gap:2vw;opacity:0;transform:translateY(40px);transition:opacity .5s,transform .7s cubic-bezier(.2,.8,.2,1)}.ov a small{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:.5}.ov.in a{opacity:1;transform:none;transition-delay:calc(var(--i)*70ms)}.ov a:hover,.ov a:focus-visible{font-style:italic}.bgt{position:fixed;inset:0;display:grid;place-items:center;font:400 14vmin/1 Georgia,'Times New Roman',serif;font-style:italic;color:#ffffff10}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const lp=$('#lp'),ov=$('#ov'),bt=$('#bt'),hdr=$('#top'),L=$$('#ov a');let p=0,goal=0,raf=0,from=0,t0=0;
const ease=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
function draw(){const y=p*100,b=Math.sin(p*Math.PI)*28*(goal?1:-1);lp.setAttribute('d',`M0 0H100V${y.toFixed(2)}Q50 ${(y+b).toFixed(2)} 0 ${y.toFixed(2)}Z`)}
function tick(ms){const k=Math.min(1,(ms-t0)/(RM?1:900));p=lerp(from,goal,ease(k));draw();if(k<1)raf=requestAnimationFrame(tick);else if(goal)ov.classList.add('in')}
function set(o){goal=o?1:0;from=p;t0=performance.now();cancelAnimationFrame(raf);raf=requestAnimationFrame(tick);hdr.classList.toggle('open',o);ov.classList.toggle('open',o);document.body.classList.toggle('open',o);
 if(!o)ov.classList.remove('in');bt.setAttribute('aria-expanded',o);bt.setAttribute('aria-label',o?'Close menu':'Open menu');L.forEach(a=>a.tabIndex=o?0:-1)}
bt.addEventListener('click',()=>set(!goal));addEventListener('keydown',e=>{if(e.key==='Escape'&&goal)set(false)});
demo(()=>set(!goal),2600);later(()=>set(true),500);
</script>
```
