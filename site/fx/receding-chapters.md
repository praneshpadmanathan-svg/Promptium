# Receding Chapters (Scroll)

> Full-screen chapters pin and stack; as each new one rises, the previous tips back into depth, dims and rounds its corners like a page being set aside.

Source: https://promptium-jet.vercel.app/fx/receding-chapters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#receding-chapters · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, 3d, chapters

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.12 / 9deg`: how far a chapter shrinks and tips back
- `.55`: how much it dims
- `CH`: chapter numerals, titles and colors

## Code

```html
<header class="hd"><small>A short history</small><h1>Four chapters</h1><span>Scroll</span></header><div class="chs"><section class="ch"><div class="in" style="--c:#f3eee4;--f:#1b1814"><b class="nu">I</b><small class="kk">Chapter I</small><h2>Origins</h2><p>A valley, a river, a single bench by the window.</p></div></section><section class="ch"><div class="in" style="--c:#e3d5bb;--f:#241c12"><b class="nu">II</b><small class="kk">Chapter II</small><h2>Materials</h2><p>Gold refined twice, stones chosen by eye.</p></div></section><section class="ch"><div class="in" style="--c:#24344f;--f:#efe2c4"><b class="nu">III</b><small class="kk">Chapter III</small><h2>Hands</h2><p>Forty artisans, one piece at a time.</p></div></section><section class="ch"><div class="in" style="--c:#0c1424;--f:#e2c58f"><b class="nu">IV</b><small class="kk">Chapter IV</small><h2>Light</h2><p>Finished only when it catches the morning.</p></div></section></div><footer class="ft">Set aside, never lost.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.ch{position:sticky;top:0;height:100vh;perspective:1200px;overflow:hidden}.in{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;background:var(--c);color:var(--f);transform-origin:50% 0;will-change:transform,filter;overflow:hidden}.in h2{margin:0;font:400 12vmin/1 Georgia,Times New Roman,serif}.in p{margin:0;max-width:30ch;font-size:2.6vmin;opacity:.75}.nu{position:absolute;right:5vw;bottom:-6vh;font:400 40vh/1 Georgia,Times New Roman,serif;opacity:.08}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const I=[...document.querySelectorAll('.ch .in')],h0=document.querySelector('.hd');
function u(){const H=innerHeight;I.forEach((e,i)=>{if(i===I.length-1)return;const k=cl((scrollY-(h0.offsetHeight+i*H))/H);e.style.transform=`translateY(${(-k*3).toFixed(2)}vh) scale(${(1-k*.12).toFixed(4)}) rotateX(${(k*9).toFixed(2)}deg)`;e.style.filter=`brightness(${(1-k*.55).toFixed(3)})`;e.style.borderRadius=(k*28).toFixed(1)+'px'})}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
