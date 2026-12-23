# Ghost Autocomplete (Text)

> A search field types a query while a faint ghost completion runs ahead of the caret, a Tab keycap presses to accept it and the matching suggestion lights up.

Source: https://promptium-jet.vercel.app/fx/ghost-autocomplete.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ghost-autocomplete · Library: https://promptium-jet.vercel.app

Tags: text, search, autocomplete, input, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `Q`: [typed prefix, completion, suggestions]
- `110 + rand*90 (ms)`: typing speed
- `.gh`: ghost completion colour

## Code

```html
<div class="sx"><div class="in"><svg viewBox="0 0 20 20"><circle cx="9" cy="9" r="6"/><path d="M14 14l4 4"/></svg><span class="ty"></span><span class="gh"></span><kbd>Tab</kbd></div><ul></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sx{width:min(92vw,520px)}.in{display:flex;align-items:center;gap:10px;height:58px;padding:0 16px;border-radius:14px;background:#10101a;box-shadow:inset 0 0 0 1px #ffffff1c,0 0 0 4px #6366f11a,0 24px 60px #0008;font:500 clamp(15px,2.6vmin,19px) -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.in svg{width:18px;height:18px;flex:none;fill:none;stroke:#77778c;stroke-width:2;stroke-linecap:round}.ty{color:#f2f2fa;white-space:pre}.ty::after{content:'';display:inline-block;width:2px;height:1.15em;vertical-align:-.2em;margin-left:1px;background:#a5b4fc;animation:bl 1s steps(1) infinite}.gh{flex:1;color:#5b5b70;white-space:pre;margin-left:-3px;transition:color .2s}.gh.ok{color:#f2f2fa}kbd{font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;padding:5px 8px;border-radius:7px;background:#1d1d2b;color:#9a9ab0;box-shadow:inset 0 -2px 0 #0006,inset 0 0 0 1px #ffffff1a;opacity:0;transition:opacity .2s,transform .1s}kbd.show{opacity:1}kbd.dn{transform:translateY(2px);box-shadow:inset 0 0 0 1px #a5b4fc;color:#e0e7ff}ul{margin:10px 0 0;padding:6px;list-style:none;border-radius:14px;background:#0d0d16;box-shadow:inset 0 0 0 1px #ffffff12;font-size:14px;color:#9a9ab0}li{padding:9px 12px;border-radius:9px;display:flex;justify-content:space-between;transition:background .2s,color .2s}li mark{background:none;color:#ededf2;font-weight:600}li small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#5b5b70}li.hi{background:#6366f126;color:#e0e7ff}@keyframes bl{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const Q=[['dep','deploy to staging',['deploy to staging','deploy logs','dependencies']],['inv','invite teammate',['invite teammate','invoices','inventory sync']],['rol','roll back last release',['roll back last release','roles and permissions','rollout schedule']]];
const ty=document.querySelector('.ty'),gh=document.querySelector('.gh'),kb=document.querySelector('kbd'),ul=document.querySelector('ul'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
function list(items,typed){ul.innerHTML=items.map((s,i)=>`<li><span><mark>${s.slice(0,typed.length)}</mark>${s.slice(typed.length)}</span><small>${['Action','Page','Setting'][i]}</small></li>`).join('')}
async function run(){for(;;){const [pre,full,items]=Q[k++%Q.length];ty.textContent='';gh.textContent='';gh.classList.remove('ok');kb.className='';ul.innerHTML='';await sl(500);
 for(let i=1;i<=pre.length+3;i++){const t=full.slice(0,i);ty.textContent=t;gh.textContent=full.slice(i);list([...new Set(items.filter(s=>s.startsWith(t)).concat(items))].slice(0,3),t);await sl(110+Math.random()*90)}
 kb.classList.add('show');await sl(700);kb.classList.add('dn');ul.firstChild.classList.add('hi');gh.classList.add('ok');await sl(160);kb.classList.remove('dn');ty.textContent=full;gh.textContent='';list(items,full);ul.firstChild.classList.add('hi');await sl(2400)}}
if(RM){const [p,f,it]=Q[0];ty.textContent=p;gh.textContent=f.slice(p.length);kb.className='show';list(it,p)}else run();
</script>
```
