# Arch Portal Zoom (Scroll)

> An arched window floats in the dark; scrolling pushes the camera through it as the arch grows to fill the screen and the landscape inside settles into place.

Source: https://promptium-jet.vercel.app/fx/arch-portal-zoom.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#arch-portal-zoom · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, zoom, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `26vmin x 40vmin`: arch size at rest
- `1.35 - .35*e`: zoom of the scene inside the arch
- `pow(e,2.2)`: how the push-through accelerates

## Code

```html
<div class="w" id="w"><div class="pin"><div class="ar" id="ar"><div class="sc" id="sc"><div class="sky"></div><i class="sun"></i><i class="hl h1"></i><i class="hl h2"></i><i class="hl h3"></i></div></div><h2 id="tt">Step through</h2></div></div><section class="af"><p>On the other side, the light is softer.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;background:#0b0a09}.ar{position:absolute;left:50%;top:50%;width:26vmin;height:40vmin;margin:-20vmin 0 0 -13vmin;border-radius:13vmin 13vmin 0 0;overflow:hidden;box-shadow:0 0 0 1px #c9a96e88;will-change:transform}.sc{position:absolute;left:50%;top:50%;width:100vw;height:100vh;margin:-50vh 0 0 -50vw;will-change:transform}.sky{position:absolute;inset:0;background:linear-gradient(#a7b9d6,#f0c9a3 58%,#f6dfc0)}.sun{position:absolute;left:58%;top:34%;width:12vmin;height:12vmin;border-radius:50%;background:#fff4dc;box-shadow:0 0 80px 20px #ffe7bd88}.hl{position:absolute;left:-10%;right:-10%;border-radius:50% 50% 0 0}.h1{top:56%;bottom:0;background:#9b8fb0}.h2{top:64%;bottom:0;left:-30%;right:20%;background:#6f6688}.h3{top:72%;bottom:0;left:10%;right:-30%;background:#3e3a52}#tt{position:absolute;left:0;right:0;top:calc(50% + 24vmin);margin:0;text-align:center;font:italic 400 4vmin Georgia,Times New Roman,serif;color:#d9c9a8}.af{min-height:80vh;display:grid;place-items:center;background:#3e3a52;color:#f3eee4;font:400 5vmin Georgia,Times New Roman,serif;text-align:center;padding:0 8vw}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),ar=document.getElementById('ar'),sc=document.getElementById('sc'),tt=document.getElementById('tt');
function u(){const k=prog(w),vm=Math.min(innerWidth,innerHeight)/100,mx=Math.max(innerWidth/(26*vm),innerHeight/(20*vm))*1.15,e=k*k*(3-2*k),s=1+(mx-1)*Math.pow(e,2.2);
 ar.style.transform=`scale(${s.toFixed(4)})`;sc.style.transform=`scale(${((1.35-.35*e)/s).toFixed(5)})`;tt.style.opacity=cl(1-k*4).toFixed(3);tt.style.transform=`translateY(${(-k*60).toFixed(1)}px)`}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
