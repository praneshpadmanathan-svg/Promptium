# Gallery Doorways (Scroll)

> Scrolling walks the camera through a sequence of arched doorways in a private gallery, each wall a different hue, until the last room glows gold.

Source: https://promptium-jet.vercel.app/fx/gallery-doorways.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gallery-doorways · Library: https://promptium-jet.vercel.app

Tags: scroll, 3d, perspective, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DZ`: distance between doorways in px
- `ROOMS`: room numerals and wall colors
- `460vh`: length of the walk

## Code

```html
<div class="w" id="w"><div class="pin"><div class="cam" id="cam"><div class="dr" style="--c:#1d2633"><span>Room I</span></div><div class="dr" style="--c:#2b1d1a"><span>Room II</span></div><div class="dr" style="--c:#1e2a24"><span>Room III</span></div><div class="dr" style="--c:#2a2433"><span>Room IV</span></div><div class="dr" style="--c:#2a2218"><span>Room V</span></div><div class="dr" style="--c:#1a2230"><span>Room VI</span></div><div class="dr last"><p>The Private Room</p></div></div><p class="hint">Walk through</p></div></div><footer class="ft">Thank you for visiting.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:460vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;perspective:800px;background:radial-gradient(#2a2016,#0b0907 70%)}.cam{position:absolute;left:50%;top:50%;transform-style:preserve-3d}.dr{position:absolute;left:-22vmin;top:-32vmin;width:44vmin;height:64vmin;border-radius:22vmin 22vmin 0 0;box-shadow:0 0 0 1.1vmin #c9a96e,0 0 0 1.3vmin #0006,0 0 0 220vmax var(--c);will-change:transform,opacity}.dr span{position:absolute;left:0;right:0;top:calc(100% + 4vmin);text-align:center;font-size:1.6vmin;letter-spacing:.4em;text-transform:uppercase;color:#c9a96e}.dr.last{box-shadow:none;border-radius:22vmin 22vmin 0 0;background:radial-gradient(circle at 50% 40%,#fff2cf,#d9b46e 45%,#7a5a2a);display:grid;place-items:center}.dr.last p{margin:0;font:italic 400 3.6vmin Georgia,Times New Roman,serif;color:#3a2a14;text-align:center}.hint{position:absolute;bottom:5vh;left:0;right:0;margin:0;text-align:center;font-size:10px;letter-spacing:.4em;text-transform:uppercase;color:#c9a96e99}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),Dr=[...document.querySelectorAll('.dr')],DZ=900;
function u(){const k=prog(w),n=Dr.length;Dr.forEach((e,i)=>{const z=-i*DZ+k*(n-1)*DZ;e.style.transform=`translateZ(${z.toFixed(1)}px)`;e.style.opacity=z>560?cl((770-z)/210).toFixed(3):1;e.style.visibility=z>770?'hidden':'visible';e.style.zIndex=n-i})}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
