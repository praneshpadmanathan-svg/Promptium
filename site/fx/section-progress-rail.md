# Section Progress Rail (Scroll)

> A sticky side rail lists the page's sections with a filling progress line, a dot that glides to the active label and a ring counting overall progress.

Source: https://promptium-jet.vercel.app/fx/section-progress-rail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#section-progress-rail · Library: https://promptium-jet.vercel.app

Tags: scroll, navigation, progress, sticky, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SECS`: section names
- `top:12vh`: sticky rail position
- `innerHeight*.45`: line where a section becomes active

## Code

```html
<div class="lay"><nav class="rl"><svg class="rg" viewBox="0 0 40 40"><circle cx="20" cy="20" r="16"/><circle class="v" cx="20" cy="20" r="16" pathLength="100"/></svg><b class="pc">0%</b><ol><li><a href="#s0">Overview</a></li><li><a href="#s1">Install</a></li><li><a href="#s2">Configure</a></li><li><a href="#s3">Deploy</a></li><li><a href="#s4">Monitor</a></li></ol><i class="tk"><i class="fl"></i></i><i class="dt"></i></nav><main><section id="s0"><small>01</small><h2>Overview</h2><p></p><p></p><p></p><p></p></section><section id="s1"><small>02</small><h2>Install</h2><p></p><p></p><p></p><p></p></section><section id="s2"><small>03</small><h2>Configure</h2><p></p><p></p><p></p><p></p></section><section id="s3"><small>04</small><h2>Deploy</h2><p></p><p></p><p></p><p></p></section><section id="s4"><small>05</small><h2>Monitor</h2><p></p><p></p><p></p><p></p></section></main></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.lay{display:grid;grid-template-columns:220px 1fr;gap:5vw;padding:0 6vw}.rl{position:sticky;top:12vh;height:fit-content;padding-left:22px}.rg{width:40px;height:40px;transform:rotate(-90deg);fill:none;stroke-width:3}.rg circle{stroke:#ffffff14}.rg .v{stroke:#818cf8;stroke-dasharray:100;stroke-dashoffset:100;stroke-linecap:round}.pc{position:absolute;left:22px;top:0;width:40px;height:40px;display:grid;place-items:center;font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.rl ol{margin:22px 0 0;padding:0;list-style:none;display:grid;gap:20px}.rl a{font-size:14px;color:#6b6b80;text-decoration:none;transition:color .3s}.rl li.on a{color:#ededf2;font-weight:600}.tk{position:absolute;left:0;top:62px;bottom:0;width:2px;background:#ffffff12;border-radius:2px}.fl{position:absolute;left:0;top:0;width:100%;height:100%;background:linear-gradient(#818cf8,#22d3ee);transform-origin:top;transform:scaleY(var(--p,0));border-radius:2px}.dt{position:absolute;left:-4px;top:0;width:10px;height:10px;border-radius:50%;background:#fff;box-shadow:0 0 0 3px #818cf855,0 0 14px #818cf8;transition:transform .4s cubic-bezier(.3,1.3,.5,1)}main section{min-height:90vh;padding-top:12vh;box-sizing:border-box}main small{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#a5b4fc}main h2{margin:8px 0 24px;font-size:clamp(28px,6vmin,52px);letter-spacing:-.05em}main p{height:12px;margin:0 0 14px;border-radius:6px;background:#ffffff0d}main p:nth-of-type(2){width:85%}main p:nth-of-type(4){width:60%}@media (max-width:640px){.lay{grid-template-columns:90px 1fr}.rl a{font-size:11px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const S=[...document.querySelectorAll('main section')],L=[...document.querySelectorAll('.rl li')],fl=document.querySelector('.fl'),dt=document.querySelector('.dt'),v=document.querySelector('.rg .v'),pc=document.querySelector('.pc'),tk=document.querySelector('.tk');
function u(){const tot=cl(scrollY/(document.body.scrollHeight-innerHeight));let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<innerHeight*.45)k=i});L.forEach((l,i)=>l.classList.toggle('on',i===k));
 const a=L[k].offsetTop+L[k].offsetHeight/2-tk.offsetTop;fl.style.setProperty('--p',(a/tk.offsetHeight).toFixed(4));dt.style.transform=`translateY(${(L[k].offsetTop+L[k].offsetHeight/2-5).toFixed(1)}px)`;
 v.style.strokeDashoffset=(100-tot*100).toFixed(2);pc.textContent=Math.round(tot*100)+'%'}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
