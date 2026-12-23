# Split Hero Reveal (Scroll)

> The hero splits along a glowing hairline into top and bottom halves that slide apart as you scroll, revealing the chapter underneath.

Source: https://promptium-jet.vercel.app/fx/split-hero-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#split-hero-reveal · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, clip-path, transition

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.18`: scroll share for the hairline to draw
- `52vh`: how far each half travels
- `clip-path halves`: where the hero splits

## Code

```html
<div class="w" id="w"><div class="pin"><section class="un" id="un"><small class="kk">Beneath the surface</small><h3>Every stone is chosen by eye,<br>then set by hand.</h3></section><div class="hh t" id="ht"><div class="hc"><small>Haute joaillerie</small><h2>Lumière</h2></div></div><div class="hh b" id="hb"><div class="hc"><small>Haute joaillerie</small><h2>Lumière</h2></div></div><i class="sl" id="sl"></i></div></div><footer class="ft">Split, then still.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:260vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.un{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:3vmin;text-align:center;background:#0c1424;color:#e9dcc0}.un h3{margin:0;font:400 5.4vmin/1.25 Georgia,Times New Roman,serif}.hh{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#fff6e0,#e9d6b0 45%,#b89563);will-change:transform}.t{clip-path:inset(0 0 50% 0)}.b{clip-path:inset(50% 0 0 0)}.hc{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;color:#2a2016}.hc small{font-size:11px;letter-spacing:.45em;text-transform:uppercase}.hc h2{margin:0;font:400 18vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.03em}.sl{position:absolute;left:0;right:0;top:50%;height:1px;background:#fff8e6;box-shadow:0 0 18px 3px #ffe9b8;transform:scaleX(0)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),ht=document.getElementById('ht'),hb=document.getElementById('hb'),un=document.getElementById('un'),sl=document.getElementById('sl');
function u(){const k=prog(w),a=cl(k/.18),o=ez(cl((k-.15)/.7));sl.style.transform=`scaleX(${ez(a).toFixed(3)})`;sl.style.opacity=(1-o).toFixed(3);
 ht.style.transform=`translateY(${(-o*52).toFixed(2)}vh)`;hb.style.transform=`translateY(${(o*52).toFixed(2)}vh)`;un.style.transform=`scale(${(.9+o*.1).toFixed(3)})`;un.style.opacity=(.3+o*.7).toFixed(3)}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
