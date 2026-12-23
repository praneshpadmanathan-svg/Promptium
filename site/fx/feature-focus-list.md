# Feature Focus List (Text)

> An auto-advancing feature list where the active item brightens, opens its description and fills a progress line while a matching preview swaps in beside it.

Source: https://promptium-jet.vercel.app/fx/feature-focus-list.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#feature-focus-list · Library: https://promptium-jet.vercel.app

Tags: text, features, tabs, list, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `FEAT`: feature titles and descriptions
- `3200 (ms)`: time per feature (match the pg animation)
- `.sc previews`: one mock screen per feature

## Code

```html
<div class="ff"><ol><li><b>Instant previews</b><div class="dx"><p>Every branch gets its own live URL with comments built in.</p></div><i class="pg"></i></li><li><b>Edge functions</b><div class="dx"><p>Run code close to users with no servers to manage.</p></div><i class="pg"></i></li><li><b>Access controls</b><div class="dx"><p>Fine-grained roles, audit trails and single sign-on.</p></div><i class="pg"></i></li><li><b>Usage analytics</b><div class="dx"><p>See real performance from real visitors, by page.</p></div><i class="pg"></i></li><li><b>Typed SDK</b><div class="dx"><p>Autocomplete for every endpoint, generated from your schema.</p></div><i class="pg"></i></li></ol><div class="pv"><div class="sc"><div class="s0"><i style="--h:40%"></i><i style="--h:65%"></i><i style="--h:52%"></i><i style="--h:80%"></i><i style="--h:58%"></i><i style="--h:92%"></i><i style="--h:74%"></i></div></div><div class="sc"><div class="s1"><i><b style="--c:#4ade80"></b></i><i><b style="--c:#4ade80"></b></i><i><b style="--c:#facc15"></b></i><i><b style="--c:#4ade80"></b></i></div></div><div class="sc"><div class="s2"><i class="on"><b></b></i><i class=""><b></b></i><i class="on"><b></b></i><i class="on"><b></b></i></div></div><div class="sc"><div class="s3"><i></i><span>98.4</span></div></div><div class="sc"><div class="s4"><i style="--w:60%;--c:#f472b6"></i><i style="--w:82%;--c:#a5b4fc"></i><i style="--w:45%;--c:#67e8f9"></i><i style="--w:70%;--c:#a5b4fc"></i><i style="--w:35%;--c:#86efac"></i></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ff{width:min(94vw,820px);display:grid;grid-template-columns:1fr 1fr;gap:5vmin;align-items:center}ol{margin:0;padding:0;list-style:none;display:grid;gap:4px}li{position:relative;padding:12px 0 14px;cursor:pointer;border-bottom:1px solid #ffffff10}li b{font-size:clamp(16px,3vmin,24px);font-weight:600;letter-spacing:-.025em;color:#55556a;transition:color .4s}li.on b{color:#fff}.dx{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.8,.2,1)}li.on .dx{grid-template-rows:1fr}.dx p{margin:0;overflow:hidden;min-height:0;font-size:13px;line-height:1.5;color:#9a9ab0;padding-top:4px}.pg{position:absolute;left:0;bottom:-1px;height:1px;width:100%;background:linear-gradient(90deg,#818cf8,#22d3ee);transform:scaleX(0);transform-origin:left}li.on .pg{animation:pg 3.2s linear forwards}.pv{position:relative;aspect-ratio:1;border-radius:22px;background:radial-gradient(circle at 30% 20%,#25204f,#0d0d15 70%);box-shadow:inset 0 0 0 1px #ffffff14}.sc{position:absolute;inset:14%;display:grid;place-items:center;opacity:0;transform:scale(.94) translateY(10px);filter:blur(6px);transition:.6s cubic-bezier(.2,.8,.2,1)}.sc.on{opacity:1;transform:none;filter:none}.s0{width:100%;height:70%;display:flex;align-items:flex-end;gap:6%}.s0 i{flex:1;height:var(--h);border-radius:6px;background:linear-gradient(#818cf8,#6366f144)}.s1,.s2,.s4{width:100%;display:grid;gap:10px}.s1 i,.s2 i{height:34px;border-radius:9px;background:#ffffff0d;display:flex;align-items:center;padding:0 12px}.s1 b{width:9px;height:9px;border-radius:50%;background:var(--c);box-shadow:0 0 10px var(--c)}.s2 i{justify-content:flex-end}.s2 b{width:34px;height:20px;border-radius:99px;background:#33334a;position:relative}.s2 b::after{content:'';position:absolute;top:3px;left:3px;width:14px;height:14px;border-radius:50%;background:#fff}.s2 .on b{background:#6366f1}.s2 .on b::after{left:17px}.s3{position:relative;width:75%;aspect-ratio:1}.s3 i{position:absolute;inset:0;border-radius:50%;background:conic-gradient(#22d3ee 0 82%,#ffffff12 0);-webkit-mask:radial-gradient(closest-side,transparent 74%,#000 75%);mask:radial-gradient(closest-side,transparent 74%,#000 75%)}.s3 span{position:absolute;inset:0;display:grid;place-items:center;font-size:clamp(20px,5vmin,40px);font-weight:700;letter-spacing:-.04em}.s4 i{height:12px;width:var(--w);border-radius:6px;background:var(--c);opacity:.85}@keyframes pg{to{transform:scaleX(1)}}@media (max-width:560px){.ff{grid-template-columns:1fr}.pv{display:none}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const L=[...document.querySelectorAll('li')],S=[...document.querySelectorAll('.sc')];let k=0,it;
function go(i){k=i;L.forEach((l,j)=>l.classList.toggle('on',j===i));S.forEach((s,j)=>s.classList.toggle('on',j===i))}
L.forEach((l,i)=>l.addEventListener('click',()=>{clearInterval(it);go(i)}));go(0);if(!RM)it=setInterval(()=>go((k+1)%L.length),3200);
</script>
```
