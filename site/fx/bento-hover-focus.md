# Bento Hover Focus (Buttons & Hover)

> A bento grid of feature tiles where the hovered tile lifts, catches a pointer-tracked glow on its border and animates its little illustration while the rest dim.

Source: https://promptium-jet.vercel.app/fx/bento-hover-focus.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bento-hover-focus · Library: https://promptium-jet.vercel.app

Tags: css, hover, bento, cards, spotlight

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `BENTO`: tile titles and spans (c2 = two columns, r2 = two rows)
- `radial-gradient 180px`: border glow radius
- `.art`: each tile's mini illustration

## Code

```html
<div class="bn"><div class="tl c2 r2" data-k="g"><div class="art g"><i></i><i></i><i></i></div><b>Global edge</b><span>Served from 40 regions</span></div><div class="tl c2" data-k="b"><div class="art b"><i style="--h:30%"></i><i style="--h:55%"></i><i style="--h:42%"></i><i style="--h:75%"></i><i style="--h:60%"></i><i style="--h:90%"></i></div><b>Analytics</b><span>Live, privacy-first</span></div><div class="tl " data-k="u"><div class="art u"><i></i></div><b>Uptime</b><span>99.99% over 90 days</span></div><div class="tl " data-k="l"><div class="art l"><i></i><i></i><i></i></div><b>Logs</b><span>Search in milliseconds</span></div><div class="tl c2" data-k="t"><div class="art t"><i></i><i></i><i></i><i></i></div><b>Teams</b><span>Roles and SSO</span></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bn{width:min(94vw,640px);display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:min(19vh,120px);gap:10px}.tl{position:relative;padding:14px;border-radius:16px;background:radial-gradient(240px circle at var(--x,-200px) var(--y,-200px),#ffffff12,transparent 60%),#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:flex;flex-direction:column;justify-content:flex-end;gap:3px;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),opacity .4s,filter .4s}.tl::before{content:'';position:absolute;inset:0;border-radius:inherit;padding:1px;background:radial-gradient(180px circle at var(--x,-200px) var(--y,-200px),#a5b4fc,transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}.c2{grid-column:span 2}.r2{grid-row:span 2}.tl b{font-size:14px;font-weight:600;position:relative}.tl span{font-size:12px;color:#8a8aa0;position:relative}.bn:hover .tl:not(:hover),.bn.demo .tl:not(.on){opacity:.45;filter:saturate(.4)}.tl:hover,.tl.on{transform:translateY(-3px)}.art{position:absolute;inset:12px 12px 52px}.art.g i{position:absolute;left:50%;top:50%;border-radius:50%;border:1px solid #818cf855;transform:translate(-50%,-50%)}.art.g i:nth-child(1){width:40%;aspect-ratio:1}.art.g i:nth-child(2){width:70%;aspect-ratio:1;border-style:dashed}.art.g i:nth-child(3){width:100%;aspect-ratio:1;border-color:#22d3ee33}.tl:hover .art.g i,.tl.on .art.g i{animation:rt 6s linear infinite}.art.b{display:flex;align-items:flex-end;gap:5px}.art.b i{flex:1;height:var(--h);border-radius:3px;background:#6366f155;transform-origin:bottom;transition:transform .5s cubic-bezier(.3,1.4,.5,1)}.tl:hover .art.b i,.tl.on .art.b i{background:#818cf8;transform:scaleY(1.12)}.art.u i{position:absolute;inset:20% 30%;border-radius:50%;background:conic-gradient(#4ade80 0 99%,#ffffff14 0);-webkit-mask:radial-gradient(closest-side,transparent 70%,#000 72%);mask:radial-gradient(closest-side,transparent 70%,#000 72%)}.tl:hover .art.u i,.tl.on .art.u i{animation:rt 2s cubic-bezier(.6,0,.4,1)}.art.l{display:grid;align-content:center;gap:6px}.art.l i{height:6px;border-radius:3px;background:#ffffff14;transform-origin:left}.art.l i:nth-child(2){width:70%}.art.l i:nth-child(3){width:45%}.tl:hover .art.l i,.tl.on .art.l i{background:#67e8f966;animation:ty 1.2s steps(6) infinite}.art.t{display:flex;align-items:center;justify-content:center}.art.t i{width:30px;height:30px;margin-left:-8px;border-radius:50%;border:2px solid #0e0e17;background:linear-gradient(135deg,#f472b6,#818cf8);transition:transform .4s}.art.t i:nth-child(2){background:linear-gradient(135deg,#22d3ee,#4ade80)}.art.t i:nth-child(3){background:linear-gradient(135deg,#facc15,#fb923c)}.art.t i:nth-child(4){background:#33334a}.tl:hover .art.t i,.tl.on .art.t i{transform:translateX(calc(var(--n,0)*1px))}.tl:hover .art.t i:nth-child(1),.tl.on .art.t i:nth-child(1){--n:-10}.tl:hover .art.t i:nth-child(4),.tl.on .art.t i:nth-child(4){--n:10}@keyframes rt{to{transform:translate(-50%,-50%) rotate(1turn)}}.art.u i{animation-name:none}.tl:hover .art.u i,.tl.on .art.u i{animation-name:sp}@keyframes sp{to{transform:rotate(1turn)}}@keyframes ty{from{transform:scaleX(.2)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const bn=document.querySelector('.bn'),T=[...document.querySelectorAll('.tl')];let k=0,it=null;
function at(px,py){T.forEach(t=>{const r=t.getBoundingClientRect();t.style.setProperty('--x',px-r.left+'px');t.style.setProperty('--y',py-r.top+'px')})}
addEventListener('pointermove',e=>{if(it){clearInterval(it);it=null;bn.classList.remove('demo');T.forEach(t=>t.classList.remove('on'))}at(e.clientX,e.clientY)});
function demo(){T.forEach((t,i)=>t.classList.toggle('on',i===k));const r=T[k].getBoundingClientRect();at(r.left+r.width*.7,r.top+r.height*.3);k=(k+1)%T.length}
if(!RM){bn.classList.add('demo');demo();it=setInterval(demo,1500)}
</script>
```
