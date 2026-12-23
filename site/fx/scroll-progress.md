# Reading Progress (Scroll)

> A thin progress bar at the top of the page that fills as you read.

Source: https://promptium-jet.vercel.app/fx/scroll-progress.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-progress · Library: https://promptium-jet.vercel.app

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
<i id="bar"></i><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p><p>Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. Paragraph of reading text. </p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;background:#fff;color:#424245;font:17px/1.6 -apple-system,system-ui,sans-serif;padding:20px 8vw}#bar{position:fixed;top:0;left:0;height:4px;width:100%;background:linear-gradient(90deg,#0a84ff,#bf5af2);transform-origin:left;transform:scaleX(0)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const b=document.getElementById('bar');addEventListener('scroll',()=>b.style.transform=`scaleX(${scrollY/(document.body.scrollHeight-innerHeight)})`);let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
