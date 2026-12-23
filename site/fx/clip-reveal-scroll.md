# Clip Reveal (Scroll)

> Image panels unveil upward with a clip-path wipe while the picture inside settles from a gentle zoom.

Source: https://promptium-jet.vercel.app/fx/clip-reveal-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#clip-reveal-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, clip-path, gallery, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `threshold`: how much must be visible before it reveals
- `clip-path transition`: wipe timing
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<header><h1>Plates</h1><p>Scroll to reveal each one.</p></header><figure class="rv"><div class="img"><div class="art" style="--h:28;--h2:350"></div></div><figcaption>Plate 01 · Dune</figcaption></figure><figure class="rv"><div class="img"><div class="art" style="--h:190;--h2:230"></div></div><figcaption>Plate 02 · Lagoon</figcaption></figure><figure class="rv"><div class="img"><div class="art" style="--h:330;--h2:280"></div></div><figcaption>Plate 03 · Bloom</figcaption></figure><figure class="rv"><div class="img"><div class="art" style="--h:40;--h2:10"></div></div><figcaption>Plate 04 · Ember</figcaption></figure>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0b0b0d;color:#f5f5f7;padding-bottom:20vh}header{min-height:70vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:12vmin;letter-spacing:-.05em}header p{color:#86868b}figure{margin:0 auto 16vh;width:min(80vw,720px)}.img{aspect-ratio:16/10;border-radius:20px;overflow:hidden;clip-path:inset(100% 0 0 0 round 20px);transition:clip-path 1.2s cubic-bezier(.77,0,.18,1)}.art{position:relative;width:100%;height:100%;background:radial-gradient(circle at 70% 32%,#fff5d6 0 7%,transparent 7.5%),linear-gradient(180deg,hsl(var(--h),75%,72%),hsl(var(--h2),60%,46%));transform:scale(1.3);transition:transform 1.6s cubic-bezier(.22,1,.36,1)}.art::after{content:'';position:absolute;left:-10%;right:-10%;bottom:-20%;height:60%;background:hsl(var(--h2),40%,24%);border-radius:50% 50% 0 0}figcaption{margin-top:14px;font-size:14px;color:#86868b;opacity:0;transform:translateY(8px);transition:opacity .8s .4s,transform .8s .4s cubic-bezier(.22,1,.36,1)}.in .img{clip-path:inset(0 0 0 0 round 20px)}.in .art{transform:none}.in figcaption{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('in',e.isIntersecting)),{threshold:.3});document.querySelectorAll('.rv').forEach(el=>io.observe(el));let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
