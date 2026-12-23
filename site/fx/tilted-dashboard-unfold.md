# Tilted Dashboard Unfold (Scroll)

> A product screenshot starts tipped back in steep 3D perspective beneath the hero and flattens, grows and brightens into place as you scroll down.

Source: https://promptium-jet.vercel.app/fx/tilted-dashboard-unfold.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tilted-dashboard-unfold · Library: https://promptium-jet.vercel.app

Tags: scroll, 3d, hero, dashboard, perspective

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `48deg`: starting tilt
- `.82`: starting scale
- `260vh`: scroll length of the unfold

## Code

```html
<div class="w" id="w"><div class="pin"><div class="ht"><small>New</small><h1>Your data, finally clear.</h1><p>Dashboards that build themselves from your events.</p></div><div class="st"><div class="db" id="db"><aside><i></i><i></i><i></i><i></i><i></i><i></i></aside><main><div class="k"><i></i><i></i><i></i></div><div class="g"><svg viewBox="0 0 300 100" preserveAspectRatio="none"><path d="M0 85 C40 80 60 40 100 50 S160 90 200 55 S260 15 300 20"/><path class="b" d="M0 92 C50 88 80 70 120 74 S190 86 230 68 S280 50 300 48"/></svg></div></main></div><i class="gw"></i></div></div></div><footer class="ft">Unfolded.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.w{height:260vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;grid-template-rows:auto 1fr;justify-items:center;padding-top:9vh;box-sizing:border-box}.ht{text-align:center;display:grid;gap:10px;justify-items:center;will-change:transform,opacity}.ht small{font:600 11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;padding:4px 10px;border-radius:99px;background:#6366f126;color:#a5b4fc}.ht h1{margin:0;font-size:clamp(28px,7vmin,64px);letter-spacing:-.05em;line-height:1}.ht p{margin:0;color:#9a9ab0}.st{perspective:1100px;width:100%;display:grid;justify-items:center;position:relative}.db{width:min(88vw,900px);aspect-ratio:16/9;margin-top:5vh;border-radius:16px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff1a,0 50px 100px #000c;display:grid;grid-template-columns:18% 1fr;gap:2%;padding:2%;box-sizing:border-box;transform-origin:50% 0;will-change:transform}.db aside{border-radius:10px;background:#13131e;display:grid;align-content:start;gap:12%;padding:12% 10%}.db aside i{height:6px;border-radius:3px;background:#ffffff16}.db aside i:first-child{background:#818cf888}.db main{display:grid;grid-template-rows:28% 1fr;gap:4%}.k{display:grid;grid-template-columns:repeat(3,1fr);gap:4%}.k i{border-radius:10px;background:#13131e;box-shadow:inset 0 0 0 1px #ffffff0f}.g{border-radius:10px;background:#13131e;padding:3%}.g svg{width:100%;height:100%}.g path{fill:none;stroke:#818cf8;stroke-width:2.5;vector-effect:non-scaling-stroke}.g .b{stroke:#22d3ee88}.gw{position:absolute;left:50%;top:30%;width:80vw;height:40vh;margin-left:-40vw;background:radial-gradient(closest-side,#6366f155,transparent);filter:blur(30px);z-index:-1}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const w=document.getElementById('w'),db=document.getElementById('db'),ht=document.querySelector('.ht');
function u(){const k=cl(scrollY/(w.offsetHeight-innerHeight)),e=1-Math.pow(1-cl(k*1.4),3);db.style.transform=`rotateX(${(48*(1-e)).toFixed(2)}deg) scale(${(.82+.18*e).toFixed(4)}) translateY(${(-e*12).toFixed(1)}vh)`;db.style.filter=`brightness(${(.55+.45*e).toFixed(3)})`;
 ht.style.opacity=(1-cl(k*2.2)).toFixed(3);ht.style.transform=`translateY(${(-k*60).toFixed(1)}px)`}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
