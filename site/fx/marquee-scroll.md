# Scroll Marquee (Scroll)

> Rows of oversized words slide sideways in alternating directions as the page scrolls, mixing solid and outlined type.

Source: https://promptium-jet.vercel.app/fx/marquee-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#marquee-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, marquee, typography, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-d`: direction of each row (1 or -1)
- `scrollY*.4`: speed relative to scrolling
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<section class="pad"><p>Scroll</p></section><div class="rows"><div class="row" data-d="-1">Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · </div><div class="row o" data-d="1">Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · </div><div class="row" data-d="-1">Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · </div><div class="row o" data-d="1">Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · Craft · Design · Motion · Detail · </div></div><section class="pad"><p>Rows move only when the page moves.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#f5f5f7;color:#1d1d1f}.pad{min-height:70vh;display:grid;place-items:center;color:#86868b}.rows{overflow:hidden;padding:6vh 0}.row{white-space:nowrap;font-size:12vmin;font-weight:800;letter-spacing:-.04em;line-height:1.08;will-change:transform}.row.o{color:transparent;-webkit-text-stroke:1.5px #1d1d1f}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const R=[...document.querySelectorAll('.row')];function u(){R.forEach(r=>{const x=-r.scrollWidth*.3+r.dataset.d*scrollY*.4;r.style.transform=`translate3d(${x.toFixed(1)}px,0,0)`})}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
