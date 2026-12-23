# Horizontal Chapter Story (Scroll)

> Vertical scroll drives a sideways story of five chapters; giant numerals and plates drift at their own depths while a hairline tracks progress.

Source: https://promptium-jet.vercel.app/fx/horizontal-chapter-story.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#horizontal-chapter-story · Library: https://promptium-jet.vercel.app

Tags: scroll, horizontal, sticky, story

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `520vh`: scroll length (more height = slower story)
- `28vw / 9vw`: parallax of numerals and plates
- `HC`: chapter titles, colors and plates

## Code

```html
<header class="hd"><small>A story in five parts</small><h1>Read sideways</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><div class="tr" id="tr"><section class="pn" style="--bg:#f3eee4;--fg:#1b1814"><b class="nu">01</b><div class="tx"><small class="kk">Chapter 01</small><h2>Origins</h2><p>A valley town with one workshop and a long bench beneath north-facing windows.</p></div><div class="art" style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></div></section><section class="pn" style="--bg:#e7dcc6;--fg:#241c12"><b class="nu">02</b><div class="tx"><small class="kk">Chapter 02</small><h2>Materials</h2><p>Recycled gold, refined twice; stones selected by eye under daylight lamps.</p></div><div class="art" style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)"></div></section><section class="pn" style="--bg:#24344f;--fg:#efe2c4"><b class="nu">03</b><div class="tx"><small class="kk">Chapter 03</small><h2>Hands</h2><p>Forty artisans, each finishing one step before handing the piece on.</p></div><div class="art" style="background:repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)"></div></section><section class="pn" style="--bg:#0c1424;--fg:#e2c58f"><b class="nu">04</b><div class="tx"><small class="kk">Chapter 04</small><h2>Light</h2><p>Polished until it catches the morning, then left alone.</p></div><div class="art" style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)"></div></section><section class="pn" style="--bg:#2a1a14;--fg:#efd9b4"><b class="nu">05</b><div class="tx"><small class="kk">Chapter 05</small><h2>Legacy</h2><p>Pieces return for service decades later and leave looking new.</p></div><div class="art" style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)"></div></section></div><div class="bar"><i id="pg"></i></div></div></div><footer class="ft">Fin.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:520vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.tr{display:flex;height:100%;width:500vw;will-change:transform}.pn{position:relative;width:100vw;height:100%;flex:none;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:6vw;padding:0 10vw;box-sizing:border-box;background:var(--bg);color:var(--fg);overflow:hidden}.nu{position:absolute;left:3vw;bottom:-8vh;font:400 46vh/1 Georgia,Times New Roman,serif;opacity:.08;will-change:transform}.tx{position:relative}.tx h2{margin:1vh 0;font:400 9vmin/1 Georgia,Times New Roman,serif}.tx p{max-width:32ch;font-size:2.4vmin;line-height:1.6;opacity:.75}.art{aspect-ratio:4/5;max-height:62vh;box-shadow:0 30px 60px #0005;will-change:transform}.bar{position:absolute;left:10vw;right:10vw;bottom:6vh;height:1px;background:#ffffff40;mix-blend-mode:difference}.bar i{position:absolute;inset:0;background:#fff;transform-origin:left;transform:scaleX(0)}@media (max-width:600px){.pn{grid-template-columns:1fr;align-content:center}.art{max-height:34vh}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),tr=document.getElementById('tr'),pg=document.getElementById('pg'),Pn=[...tr.children];
function u(){const k=prog(w),n=Pn.length-1;tr.style.transform=`translate3d(${(-k*n*100).toFixed(3)}vw,0,0)`;pg.style.transform=`scaleX(${k.toFixed(4)})`;
 Pn.forEach((p,i)=>{const o=i-k*n;p.querySelector('.nu').style.transform=`translateX(${(-o*28).toFixed(2)}vw)`;p.querySelector('.art').style.transform=`translateX(${(o*9).toFixed(2)}vw) scale(${(1-Math.min(1,Math.abs(o))*.08).toFixed(3)})`})}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
