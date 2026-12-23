# Changelog Ticker (Text)

> A product changelog where each new release slides in at the top with its version, coloured type tag and a glowing New badge, pushing older notes down.

Source: https://promptium-jet.vercel.app/fx/changelog-ticker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#changelog-ticker · Library: https://promptium-jet.vercel.app

Tags: text, changelog, list, product, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `L`: changelog entries as [type, text]
- `2600 (ms)`: time between new entries
- `.tg classes`: colour of each entry type

## Code

```html
<div class="cl"><header><b>Changelog</b><span><i></i>Live</span></header><div class="ls"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cl{width:min(92vw,520px);border-radius:16px;background:#0d0d15;box-shadow:inset 0 0 0 1px #ffffff14,0 30px 70px #0009;padding:18px;box-sizing:border-box}.cl header{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;font-size:15px}.cl header span{display:flex;align-items:center;gap:6px;font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#86efac}.cl header i{width:7px;height:7px;border-radius:50%;background:#4ade80;box-shadow:0 0 10px #4ade80;animation:pu 1.6s infinite}.ls{height:min(48vh,262px);overflow:hidden;-webkit-mask:linear-gradient(#000 70%,transparent);mask:linear-gradient(#000 70%,transparent)}.it{display:grid;grid-template-rows:1fr;transition:grid-template-rows .6s cubic-bezier(.2,.8,.2,1),opacity .6s}.it.new{grid-template-rows:0fr;opacity:0}.it>div{overflow:hidden;min-height:0}.it article{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;padding:12px 4px;border-top:1px solid #ffffff0d}.it em{font:600 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#8a8aa0;font-style:normal;align-self:center}.it p{margin:0;font-size:14px;color:#dcdce6;grid-column:2}.it .tg{grid-column:2;display:flex;gap:6px;align-items:center}.tg b{font-size:10px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;padding:3px 7px;border-radius:5px}.tg .Feature{background:#6366f126;color:#a5b4fc}.tg .Fix{background:#f8717122;color:#fca5a5}.tg .Improved{background:#22d3ee1f;color:#67e8f9}.tg u{text-decoration:none;font-size:10px;font-weight:700;padding:3px 7px;border-radius:5px;background:#4ade80;color:#052e12;box-shadow:0 0 14px #4ade8099;transition:opacity 1s 2s}.it:not(:first-child) .tg u{opacity:0}@keyframes pu{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const L=[["Feature", "Branch previews now deploy in under 10 seconds"], ["Fix", "Webhook retries respect custom timeouts"], ["Improved", "Search across logs is 3\u00d7 faster"], ["Feature", "Role-based access for billing settings"], ["Fix", "Dark mode contrast in the query editor"], ["Improved", "Smaller bundles with automatic code splitting"], ["Feature", "Scheduled jobs with cron syntax"], ["Improved", "Clearer errors for failed builds"]],ls=document.querySelector('.ls');let k=0,v=[2,4,0];
function item(){const [t,txt]=L[k++%L.length];v[2]++;if(v[2]>9){v[2]=0;v[1]++}const e=document.createElement('div');e.className='it new';
 e.innerHTML=`<div><article><em>v${v.join('.')}</em><span class="tg"><b class="${t}">${t}</b><u>New</u></span><p>${txt}</p></article></div>`;ls.prepend(e);requestAnimationFrame(()=>requestAnimationFrame(()=>e.classList.remove('new')));
 while(ls.children.length>6)ls.lastChild.remove()}
for(let i=0;i<4;i++){item();ls.firstChild.classList.remove('new')}if(!RM)setInterval(item,2600);
</script>
```
