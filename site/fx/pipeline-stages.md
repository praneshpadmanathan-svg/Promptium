# Pipeline Stages (Loaders)

> A four-stage CI pipeline where each node spins while running, connectors fill with a moving glow, and checks pop in until the whole run turns green.

Source: https://promptium-jet.vercel.app/fx/pipeline-stages.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pipeline-stages · Library: https://promptium-jet.vercel.app

Tags: loader, progress, steps, ci, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `STG`: stage names
- `700 + rand*900 (ms)`: how long each stage runs
- `.sg.ok`: completed stage style

## Code

```html
<div class="pp"><div class="sg"><b><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b><span>Install</span><em>0.0s</em></div><i class="cn"></i><div class="sg"><b><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b><span>Build</span><em>0.0s</em></div><i class="cn"></i><div class="sg"><b><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b><span>Test</span><em>0.0s</em></div><i class="cn"></i><div class="sg"><b><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4 8-9"/></svg></b><span>Deploy</span><em>0.0s</em></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pp{display:flex;align-items:flex-start;width:min(92vw,560px)}.sg{flex:none;display:grid;justify-items:center;gap:8px;width:76px}.sg b{position:relative;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#14141f;box-shadow:inset 0 0 0 1.5px #ffffff22;transition:background .3s,box-shadow .3s}.sg b::before{content:'';position:absolute;inset:-3px;border-radius:50%;border:2px solid transparent;border-top-color:#818cf8;opacity:0}.sg.run b::before{opacity:1;animation:r .8s linear infinite}.sg.run b{box-shadow:inset 0 0 0 1.5px #818cf8}.sg svg{width:18px;height:18px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:20;stroke-dashoffset:20}.sg.ok b{background:#16a34a;box-shadow:0 0 18px #16a34a88}.sg.ok svg{stroke-dashoffset:0;transition:stroke-dashoffset .4s .05s}.sg span{font:600 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#8a8aa0}.sg.run span,.sg.ok span{color:#ededf2}.sg em{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-style:normal;color:#5b5b70}.cn{flex:1;height:2px;margin-top:16px;border-radius:2px;background:#ffffff14;position:relative;overflow:hidden}.cn::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#16a34a,#4ade80);transform:scaleX(var(--p,0));transform-origin:left}.cn.go::before{content:'';position:absolute;top:0;bottom:0;width:30%;background:linear-gradient(90deg,transparent,#a5b4fc,transparent);animation:fl .9s linear infinite}@keyframes r{to{transform:rotate(1turn)}}@keyframes fl{from{left:-30%}to{left:100%}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const S=[...document.querySelectorAll('.sg')],L=[...document.querySelectorAll('.cn')],sl=ms=>new Promise(r=>setTimeout(r,ms));
async function run(){for(;;){S.forEach(s=>{s.className='sg';s.querySelector('em').textContent='0.0s'});L.forEach(l=>{l.className='cn';l.style.setProperty('--p',0)});await sl(600);
 for(let i=0;i<S.length;i++){const s=S[i],dur=700+Math.random()*900,t0=performance.now();s.classList.add('run');while(performance.now()-t0<dur){s.querySelector('em').textContent=((performance.now()-t0)/1000).toFixed(1)+'s';await sl(60)}
  s.classList.remove('run');s.classList.add('ok');if(L[i]){L[i].classList.add('go');for(let p=0;p<=1;p+=.08){L[i].style.setProperty('--p',p);await sl(25)}L[i].style.setProperty('--p',1);L[i].classList.remove('go')}}await sl(2200)}}
if(RM){S.forEach(s=>s.classList.add('ok'));L.forEach(l=>l.style.setProperty('--p',1))}else run();
</script>
```
