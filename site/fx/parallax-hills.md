# Parallax Hills (Scroll)

> A hero of layered hills, sun and title that drift at different speeds as the page scrolls, creating depth.

Source: https://promptium-jet.vercel.app/fx/parallax-hills.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#parallax-hills · Library: https://promptium-jet.vercel.app

Tags: scroll, parallax, hero, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-k`: speed factor per layer (0 = scrolls normally)
- `layers`: SVG hills, sun and title
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<header class="hero"><i class="sun" data-k=".5"></i><h1 data-k=".4" id="ht">Above the valley</h1><svg class="ly" data-k=".32" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path fill="#8f8fd8" d="M0 250 C 200 150 360 210 520 165 S 860 110 1200 200 V400 H0Z"/></svg><svg class="ly" data-k=".18" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path fill="#5b5fb0" d="M0 300 C 180 230 380 300 600 240 S 980 220 1200 290 V400 H0Z"/></svg><svg class="ly" data-k=".05" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path fill="#262b5c" d="M0 345 C 220 300 420 360 640 320 S 1000 300 1200 350 V400 H0Z"/></svg></header><section><h2>Depth from motion alone.</h2><p>Each layer drifts at its own pace, so a flat page feels deep.</p></section><section><h2>Keep it subtle.</h2><p>Small speed differences read as distance.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.hero{position:relative;height:100vh;overflow:hidden;background:linear-gradient(#f9c6a8,#d8a9d6 45%,#9aa3e6)}.sun{position:absolute;left:62%;top:20%;width:16vmin;height:16vmin;border-radius:50%;background:#fff3d6;box-shadow:0 0 80px #fff1c9}.hero h1{position:absolute;left:0;right:0;top:28%;margin:0;text-align:center;color:#fff;font-size:9vmin;letter-spacing:-.045em;text-shadow:0 4px 30px #0002}.ly{position:absolute;left:0;bottom:-2px;width:100%;height:58vh}.hero *{will-change:transform}section{min-height:70vh;display:grid;place-content:center;text-align:center;padding:0 8vw;background:#262b5c;color:#eef0ff}h2{margin:0;font-size:6vmin;letter-spacing:-.03em}section p{color:#a9aee0;font-size:2.6vmin}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const P=[...document.querySelectorAll('[data-k]')],ht=document.getElementById('ht');function u(){const y=scrollY;P.forEach(e=>e.style.transform=`translate3d(0,${(y*e.dataset.k).toFixed(1)}px,0)`);ht.style.opacity=cl(1-y/(innerHeight*.6))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
