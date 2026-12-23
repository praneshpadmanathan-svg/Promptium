# Timeline Draw (Scroll)

> A vertical timeline line draws itself as you scroll, lighting each milestone dot and card as the line reaches it.

Source: https://promptium-jet.vercel.app/fx/timeline-draw.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#timeline-draw · Library: https://promptium-jet.vercel.app

Tags: scroll, timeline, js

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
<header><h1>How it came together</h1></header><div class="tl" id="tl"><i class="line"><i class="fill" id="fill"></i></i><div class="it"><b></b><time>Week 1</time><h3>Sketches</h3><p>Rough ideas on paper, nothing precious.</p></div><div class="it r"><b></b><time>Week 3</time><h3>Prototype</h3><p>A clickable draft to test the flow.</p></div><div class="it"><b></b><time>Week 6</time><h3>Feedback</h3><p>Small sessions, honest notes.</p></div><div class="it r"><b></b><time>Week 9</time><h3>Polish</h3><p>Spacing, motion and the last details.</p></div><div class="it"><b></b><time>Week 12</time><h3>Launch</h3><p>Out into the world, quietly.</p></div></div><footer></footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#fff;color:#1d1d1f}header{min-height:60vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:8vmin;letter-spacing:-.045em}.tl{position:relative;width:min(86vw,760px);margin:0 auto;padding:6vh 0}.line{position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:#e5e5ea}.fill{position:absolute;inset:0;background:linear-gradient(#0a84ff,#bf5af2);transform-origin:top;transform:scaleY(0)}.it{position:relative;box-sizing:border-box;width:calc(50% - 40px);margin:0 0 14vh;padding:18px 20px;border-radius:16px;background:#f5f5f7;opacity:.3;transform:translateY(20px);transition:opacity .6s,transform .7s cubic-bezier(.22,1,.36,1)}.it.r{margin-left:auto}.it b{position:absolute;top:22px;right:-48px;width:14px;height:14px;border-radius:50%;background:#fff;border:2px solid #d1d1d6;box-sizing:border-box;transition:all .4s}.it.r b{right:auto;left:-48px}.it.on{opacity:1;transform:none}.it.on b{background:#0a84ff;border-color:#0a84ff;box-shadow:0 0 0 6px #0a84ff22}time{font-size:13px;font-weight:600;color:#0a84ff}h3{margin:4px 0;font-size:20px;letter-spacing:-.02em}.it p{margin:0;color:#6e6e73;font-size:15px}footer{height:50vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const tl=document.getElementById('tl'),fill=document.getElementById('fill'),I=[...tl.querySelectorAll('.it')];function u(){const r=tl.getBoundingClientRect(),m=innerHeight*.6;fill.style.transform=`scaleY(${cl((m-r.top)/r.height).toFixed(4)})`;I.forEach(it=>it.classList.toggle('on',it.getBoundingClientRect().top+22<m))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
