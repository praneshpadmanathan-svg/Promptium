# Circle Expand (Scroll)

> A small colored circle in a dark pinned scene grows with scrolling until it fills the screen and reveals a new scene.

Source: https://promptium-jet.vercel.app/fx/circle-expand-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#circle-expand-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, clip-path, transition, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `circle %`: start and end radius (4% to 76%)
- `colors`: dark scene and gradient scene
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="w" id="w"><div class="pin"><div class="a" id="a"><h1>Step through</h1><p>Keep scrolling.</p></div><div class="b" id="b"><h1>A new space</h1><p>A circular mask grows until it fills the screen.</p></div></div></div><section class="end"><p>And the page continues.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.a,.b{position:absolute;inset:0;display:grid;place-content:center;text-align:center}.a{background:#0b0b0d;color:#f5f5f7}.b{background:linear-gradient(135deg,#ff9f0a,#ff375f);color:#fff;clip-path:circle(4% at 50% 50%)}h1{margin:0;font-size:10vmin;letter-spacing:-.05em}.pin p{opacity:.7;font-size:2.8vmin}.b>*{transform:scale(var(--z,.85))}.end{min-height:60vh;display:grid;place-items:center;background:#ff375f;color:#fff}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),a=document.getElementById('a'),b=document.getElementById('b');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight)),e=k*k*(3-2*k);b.style.clipPath=`circle(${(4+e*72).toFixed(2)}% at 50% 50%)`;b.style.setProperty('--z',(.85+e*.15).toFixed(3));a.firstElementChild.style.transform=`scale(${(1-e*.2).toFixed(3)})`}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
