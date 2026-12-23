# Scroll Reveal (Scroll)

> Sections fade and rise into place as they scroll into view.

Source: https://promptium-jet.vercel.app/fx/scroll-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-reveal · Library: https://promptium-jet.vercel.app

Tags: scroll, js, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `threshold`: how much of an element must be visible
- `transition`: reveal timing
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<section class="rv"><h2>Section 1</h2><p>Content glides in as you reach it.</p></section><section class="rv"><h2>Section 2</h2><p>Content glides in as you reach it.</p></section><section class="rv"><h2>Section 3</h2><p>Content glides in as you reach it.</p></section><section class="rv"><h2>Section 4</h2><p>Content glides in as you reach it.</p></section><section class="rv"><h2>Section 5</h2><p>Content glides in as you reach it.</p></section><section class="rv"><h2>Section 6</h2><p>Content glides in as you reach it.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;background:#fff;color:#1d1d1f;font-family:-apple-system,system-ui,sans-serif}section{min-height:70vh;display:grid;place-content:center;text-align:center}h2{font-size:9vmin;margin:0;letter-spacing:-.04em}p{color:#86868b}.rv{opacity:0;transform:translateY(60px);transition:opacity .9s,transform .9s cubic-bezier(.2,.8,.2,1)}.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('in',e.isIntersecting)),{threshold:.25});document.querySelectorAll('.rv').forEach(el=>io.observe(el));let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
