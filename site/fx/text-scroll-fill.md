# Scroll Text Fill (Scroll)

> A paragraph whose words light up one by one as you scroll past them.

Source: https://promptium-jet.vercel.app/fx/text-scroll-fill.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#text-scroll-fill · Library: https://promptium-jet.vercel.app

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
<div class="w"><p id="p">Every detail was considered. Every material was chosen with care. The result is something that feels effortless, because so much effort went into it.</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;background:#000;font-family:-apple-system,system-ui,sans-serif}.w{height:300vh}p{position:sticky;top:20vh;margin:0 8vw;font-size:6.5vmin;font-weight:700;letter-spacing:-.03em;line-height:1.2}p span{color:#333;transition:color .2s}p span.on{color:#f5f5f7}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const p=document.getElementById('p');p.innerHTML=p.textContent.split(' ').map(w=>`<span>${w}</span>`).join(' ');const S=[...p.children],wr=document.querySelector('.w');addEventListener('scroll',()=>{const k=scrollY/(wr.offsetHeight-innerHeight);S.forEach((s,i)=>s.classList.toggle('on',i/S.length<k*1.1))});let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
