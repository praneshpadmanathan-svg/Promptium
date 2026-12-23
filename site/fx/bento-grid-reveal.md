# Bento Grid Reveal (Scroll)

> Bento feature tiles fly in out of depth as they enter the viewport, each tipping forward from a 3D tilt with a staggered delay and a glowing top edge.

Source: https://promptium-jet.vercel.app/fx/bento-grid-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bento-grid-reveal · Library: https://promptium-jet.vercel.app

Tags: scroll, bento, reveal, 3d, grid

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `BG8`: tile titles, spans and colours
- `translateZ(-240px) rotateX(24deg)`: where tiles fly in from
- `mod(var(--i),4)*.08s`: stagger across each row

## Code

```html
<header class="hd"><small>Everything included</small><h1>Built for scale</h1><span>Scroll &darr;</span></header><div class="bg"><div class="tl c2 r2 rv" style="--i:0;--c:#818cf8"><i></i><b>Global edge</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:1;--c:#22d3ee"><i></i><b>Realtime sync</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:2;--c:#f472b6"><i></i><b>Audit log</b><span>Ready on day one.</span></div><div class="tl c2 rv" style="--i:3;--c:#4ade80"><i></i><b>Branching</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:4;--c:#fb923c"><i></i><b>Webhooks</b><span>Ready on day one.</span></div><div class="tl c2 rv" style="--i:5;--c:#a78bfa"><i></i><b>Usage-based billing</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:6;--c:#38bdf8"><i></i><b>SSO</b><span>Ready on day one.</span></div><div class="tl c2 r2 rv" style="--i:7;--c:#818cf8"><i></i><b>Global edge</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:8;--c:#22d3ee"><i></i><b>Realtime sync</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:9;--c:#f472b6"><i></i><b>Audit log</b><span>Ready on day one.</span></div><div class="tl c2 rv" style="--i:10;--c:#4ade80"><i></i><b>Branching</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:11;--c:#fb923c"><i></i><b>Webhooks</b><span>Ready on day one.</span></div><div class="tl c2 rv" style="--i:12;--c:#a78bfa"><i></i><b>Usage-based billing</b><span>Ready on day one.</span></div><div class="tl  rv" style="--i:13;--c:#38bdf8"><i></i><b>SSO</b><span>Ready on day one.</span></div></div><footer class="ft">And it keeps going.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.bg{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:min(26vh,180px);gap:12px;padding:0 6vw;perspective:1000px}.c2{grid-column:span 2}.r2{grid-row:span 2}.tl{position:relative;padding:18px;border-radius:18px;background:linear-gradient(170deg,color-mix(in srgb,var(--c) 15%,#10101a),#0c0c14);box-shadow:inset 0 0 0 1px #ffffff12;display:flex;flex-direction:column;justify-content:flex-end;gap:4px;overflow:hidden;opacity:0;transform:translateZ(-240px) rotateX(24deg) translateY(40px);transition:opacity .7s,transform 1s cubic-bezier(.2,.8,.2,1);transition-delay:calc(mod(var(--i),4)*.08s)}.tl.in{opacity:1;transform:none}.tl::before{content:'';position:absolute;left:15%;right:15%;top:0;height:1px;background:linear-gradient(90deg,transparent,var(--c),transparent);box-shadow:0 0 14px var(--c)}.tl i{position:absolute;right:16px;top:16px;width:34px;height:34px;border-radius:10px;background:color-mix(in srgb,var(--c) 30%,transparent);box-shadow:inset 0 0 0 1px var(--c)}.tl b{font-size:16px;letter-spacing:-.02em}.tl span{font-size:12px;color:#8a8aa0}@media (max-width:600px){.bg{grid-template-columns:repeat(2,1fr)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('in',e.isIntersecting)),{threshold:.2});document.querySelectorAll('.rv').forEach(el=>{if(RM)el.classList.add('in');else io.observe(el)});let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
