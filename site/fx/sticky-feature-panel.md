# Sticky Feature Panel (Scroll)

> Feature descriptions scroll past on the left while a sticky panel on the right crossfades to the matching product visual and fills a step indicator.

Source: https://promptium-jet.vercel.app/fx/sticky-feature-panel.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sticky-feature-panel · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, features, crossfade, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SF`: feature title, text and accent colour
- `top:15vh / 70vh`: sticky panel position and height
- `80vh`: scroll length of each feature

## Code

```html
<header class="hd"><small>Platform</small><h1>One tool, four jobs</h1><span>Scroll &darr;</span></header><div class="wr"><div class="tx"><section data-i="0"><em>01</em><h2>Collaborate live</h2><p>Comments, cursors and presence on every page.</p></section><section data-i="1"><em>02</em><h2>Automate releases</h2><p>Pipelines that test, tag and ship without babysitting.</p></section><section data-i="2"><em>03</em><h2>Watch performance</h2><p>Real-user metrics with alerts before customers notice.</p></section><section data-i="3"><em>04</em><h2>Control access</h2><p>Roles, audit logs and single sign-on out of the box.</p></section></div><div class="pn"><div class="bx"><div class="vs" style="--c:#818cf8"><i></i><i></i><i></i><b>Collaborate live</b></div><div class="vs" style="--c:#22d3ee"><i></i><i></i><i></i><b>Automate releases</b></div><div class="vs" style="--c:#f472b6"><i></i><i></i><i></i><b>Watch performance</b></div><div class="vs" style="--c:#4ade80"><i></i><i></i><i></i><b>Control access</b></div><nav><u></u><u></u><u></u><u></u></nav></div></div></div><footer class="ft">That&rsquo;s the tour.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.wr{display:grid;grid-template-columns:1fr 1fr;gap:6vw;padding:0 6vw}.tx section{min-height:80vh;display:grid;align-content:center;gap:10px;opacity:.3;transition:opacity .5s}.tx section.on{opacity:1}.tx em{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#a5b4fc;font-style:normal}.tx h2{margin:0;font-size:clamp(24px,5vmin,44px);letter-spacing:-.04em;line-height:1.05}.tx p{margin:0;color:#9a9ab0;max-width:32ch;line-height:1.5}.pn{position:sticky;top:15vh;height:70vh;display:grid;align-items:center}.bx{position:relative;aspect-ratio:1;max-height:70vh;border-radius:22px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14;overflow:hidden}.vs{position:absolute;inset:0;opacity:0;transform:scale(.96);transition:opacity .6s,transform .8s cubic-bezier(.2,.8,.2,1);background:radial-gradient(circle at 70% 25%,color-mix(in srgb,var(--c) 40%,transparent),transparent 60%)}.vs.on{opacity:1;transform:none}.vs i{position:absolute;border-radius:14px;background:color-mix(in srgb,var(--c) 18%,#14141f);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--c) 40%,transparent)}.vs i:nth-child(1){left:10%;top:14%;width:55%;height:26%}.vs i:nth-child(2){left:30%;top:46%;width:60%;height:22%}.vs i:nth-child(3){left:10%;top:74%;width:40%;height:12%}.vs b{position:absolute;left:10%;bottom:4%;font-size:13px;color:var(--c)}nav{position:absolute;right:16px;top:16px;display:flex;gap:6px}nav u{width:22px;height:3px;border-radius:2px;background:#ffffff1f;overflow:hidden;position:relative}nav u::after{content:'';position:absolute;inset:0;background:#ededf2;transform:scaleX(var(--p,0));transform-origin:left}@media (max-width:640px){.wr{grid-template-columns:1fr}.pn{display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const S=[...document.querySelectorAll('.tx section')],V=[...document.querySelectorAll('.vs')],U=[...document.querySelectorAll('nav u')];
function u(){const mid=innerHeight/2;let k=0;S.forEach((s,i)=>{const r=s.getBoundingClientRect();if(r.top<mid)k=i;U[i].style.setProperty('--p',cl((mid-r.top)/r.height).toFixed(3))});S.forEach((s,i)=>s.classList.toggle('on',i===k));V.forEach((v,i)=>v.classList.toggle('on',i===k))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
