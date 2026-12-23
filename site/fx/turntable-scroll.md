# Scroll Turntable (Scroll)

> A pinned 3D box turns a full circle as you scroll, with a caption for each side fading in as it faces you.

Source: https://promptium-jet.vercel.app/fx/turntable-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#turntable-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, 3d, product, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--w / --h / --d`: box width, height and depth
- `face gradients`: colors of each side
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<div class="w" id="w"><div class="pin"><div class="stage"><div class="box" id="bx"><i class="front" style="width:var(--w);height:var(--h);transform:translate(-50%,-50%) translateZ(calc(var(--d)/2))"></i><i class="back" style="width:var(--w);height:var(--h);transform:translate(-50%,-50%) rotateY(180deg) translateZ(calc(var(--d)/2))"></i><i class="right" style="width:var(--d);height:var(--h);transform:translate(-50%,-50%) rotateY(90deg) translateZ(calc(var(--w)/2))"></i><i class="left" style="width:var(--d);height:var(--h);transform:translate(-50%,-50%) rotateY(-90deg) translateZ(calc(var(--w)/2))"></i><i class="top" style="width:var(--w);height:var(--d);transform:translate(-50%,-50%) rotateX(90deg) translateZ(calc(var(--h)/2))"></i><i class="bottom" style="width:var(--w);height:var(--d);transform:translate(-50%,-50%) rotateX(-90deg) translateZ(calc(var(--h)/2))"></i></div><i class="shadow"></i></div><div class="caps"><p>Front</p><p>Side</p><p>Back</p><p>Other side</p></div></div></div><section class="end"><p>Scroll drives the rotation.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.w{height:400vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;align-content:center;gap:8vh;background:radial-gradient(ellipse at 50% 40%,#ffffff,#e8e8ed);overflow:hidden}.stage{position:relative;perspective:1200px}.box{--w:26vmin;--h:36vmin;--d:12vmin;position:relative;width:var(--w);height:var(--h);transform-style:preserve-3d;transform:rotateX(-12deg)}.box i{position:absolute;left:50%;top:50%;border-radius:2vmin;background:linear-gradient(160deg,#fafafa,#c7c7cc);box-shadow:inset 0 0 0 1px #0000000f}.box .front{background:linear-gradient(160deg,#5e5ce6,#2a2a7a)}.box .back{background:linear-gradient(160deg,#ff9f0a,#c2410c)}.box .right,.box .left{background:linear-gradient(180deg,#d1d1d6,#9a9aa2)}.shadow{position:absolute;left:50%;bottom:-7vmin;width:34vmin;height:5vmin;margin-left:-17vmin;border-radius:50%;background:radial-gradient(#0000003a,transparent 70%)}.caps{display:grid;height:4vmin}.caps p{grid-area:1/1;margin:0;text-align:center;font-size:3vmin;font-weight:600;color:#1d1d1f;opacity:0;transform:translateY(8px);transition:opacity .5s,transform .6s cubic-bezier(.22,1,.36,1)}.caps p.on{opacity:1;transform:none}.end{min-height:60vh;display:grid;place-items:center;background:#e8e8ed;color:#86868b}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),bx=document.getElementById('bx'),P=[...document.querySelectorAll('.caps p')];function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight));bx.style.transform=`rotateX(-12deg) rotateY(${(k*360).toFixed(2)}deg)`;const s=Math.min(3,Math.floor(((k*360+45)%360)/90));P.forEach((p,i)=>p.classList.toggle('on',i===s))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
