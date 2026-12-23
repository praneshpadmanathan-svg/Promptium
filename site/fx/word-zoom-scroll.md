# Scale Through (Scroll)

> A single word scales up past the edges of the screen as you scroll, carrying you into the next scene.

Source: https://promptium-jet.vercel.app/fx/word-zoom-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#word-zoom-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, zoom, sticky, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `transform-origin`: the point the word zooms into
- `Math.pow(60, ...)`: maximum zoom
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="w" id="w"><div class="pin"><h1 id="t">Inside</h1><div class="next" id="nx"><h2>You made it in.</h2><p>One word, scaled past the edges, becomes the transition.</p></div></div></div><section class="after"><p>The rest of the page carries on as normal.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.w{height:350vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;place-items:center;background:#000}.pin h1{margin:0;font-size:22vmin;font-weight:800;letter-spacing:-.05em;color:#fff;transform-origin:3% 55%;will-change:transform}.next{position:absolute;inset:0;display:grid;place-content:center;text-align:center;background:#f5f5f7;color:#1d1d1f;opacity:0}.next h2{margin:0;font-size:8vmin;letter-spacing:-.045em}.next p{color:#6e6e73;font-size:2.8vmin}.after{min-height:60vh;display:grid;place-items:center;background:#f5f5f7;color:#86868b}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),t=document.getElementById('t'),nx=document.getElementById('nx');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight));t.style.transform=`scale(${Math.pow(60,cl(k/.75)).toFixed(3)})`;t.style.opacity=1-cl((k-.7)/.1);nx.style.opacity=cl((k-.55)/.25)}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
