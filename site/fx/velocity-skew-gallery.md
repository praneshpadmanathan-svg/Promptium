# Velocity Skew Gallery (Scroll)

> A two-column lookbook whose plates lean and stretch with the speed of the scroll and ease back upright the moment it slows.

Source: https://promptium-jet.vercel.app/fx/velocity-skew-gallery.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#velocity-skew-gallery · Library: https://promptium-jet.vercel.app

Tags: scroll, velocity, skew, fashion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `v*.6 / 9`: lean per pixel of scroll speed and its cap
- `.1`: how quickly it eases back upright
- `.012`: vertical stretch with speed

## Code

```html
<header class="hd"><small>Lookbook</small><h1>Autumn / Winter</h1><span>Scroll</span></header><div class="lb" id="lb"><figure><div class="im"><div style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)"></div></div><figcaption>Look 01 — Wool crepe</figcaption></figure><figure><div class="im"><div style="background:repeating-linear-gradient(45deg,#ffffff0a 0 2px,#0000 2px 8px),radial-gradient(circle at 30% 20%,#3d7a5e,#0f2a20 70%)"></div></div><figcaption>Look 02 — Silk faille</figcaption></figure><figure><div class="im"><div style="background:repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)"></div></div><figcaption>Look 03 — Cashmere</figcaption></figure><figure><div class="im"><div style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)"></div></div><figcaption>Look 04 — Duchess satin</figcaption></figure><figure><div class="im"><div style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)"></div></div><figcaption>Look 05 — Organza</figcaption></figure><figure><div class="im"><div style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></div></div><figcaption>Look 06 — Velvet</figcaption></figure><figure><div class="im"><div style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)"></div></div><figcaption>Look 07 — Linen</figcaption></figure><figure><div class="im"><div style="background:radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)"></div></div><figcaption>Look 08 — Tweed</figcaption></figure></div><footer class="ft">Eight looks.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0e0d0c;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.lb{display:grid;grid-template-columns:1fr 1fr;gap:10vh 6vw;padding:0 12vw 10vh;will-change:transform}.lb figure{margin:0}.lb figure:nth-child(even){margin-top:16vh}.im{aspect-ratio:3/4;overflow:hidden}.im div{width:100%;height:100%;will-change:transform;transform-origin:50% 0}.lb figcaption{margin-top:12px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8d867a}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM2=matchMedia('(prefers-reduced-motion: reduce)').matches;
const lb=document.getElementById('lb'),IM=[...lb.querySelectorAll('.im div')];let last=scrollY,sk=0;
(function l(){const v=scrollY-last;last=scrollY;sk+=(Math.max(-9,Math.min(9,v*.6))-sk)*.1;const s=RM2?0:sk;lb.style.transform=`skewY(${(s*.5).toFixed(3)}deg)`;const st=1+Math.abs(s)*.012;IM.forEach(e=>e.style.transform=`scaleY(${st.toFixed(4)})`);requestAnimationFrame(l)})();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
