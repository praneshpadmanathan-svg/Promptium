# Dialog Zoom (Buttons & Hover)

> A dialog that springs open from slightly below while the page behind it dims and blurs.

Source: https://promptium-jet.vercel.app/fx/dialog-zoom.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#dialog-zoom · Library: https://promptium-jet.vercel.app

Tags: css, modal, dialog, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translate(-50%,-44%) scale(.9)`: where the dialog starts
- `blur(6px)`: backdrop blur
- `cubic-bezier(.2,1.15,.3,1)`: spring overshoot

## Code

```html
<main class="pg"><i></i><i></i><i class="s"></i><button class="op">Open dialog</button></main><div class="bd"></div><div class="md" role="dialog" aria-label="Notifications"><div class="ic"></div><h3>Stay in the loop?</h3><p>Get a quiet heads-up when something you follow changes.</p><div class="row"><button class="b2">Not now</button><button class="b1">Allow</button></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pg{display:grid;gap:14px;width:min(84vw,420px);justify-items:center}.pg i{display:block;width:100%;height:14px;border-radius:7px;background:#e3e3e8}.pg i.s{width:60%}
.op,.row button{all:unset;cursor:pointer;font-size:15px;font-weight:600;padding:11px 20px;border-radius:980px;transition:transform .15s,background .2s}
.op{margin-top:10px;background:#0071e3;color:#fff}.op:hover,.b1:hover{background:#0077ed}.op:active,.row button:active{transform:scale(.96)}
.bd{position:fixed;inset:0;background:#0000;-webkit-backdrop-filter:blur(0);backdrop-filter:blur(0);transition:background .4s,backdrop-filter .4s,-webkit-backdrop-filter .4s;pointer-events:none}
.open .bd{background:#0000004d;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);pointer-events:auto}
.md{position:fixed;left:50%;top:50%;width:min(84vw,330px);box-sizing:border-box;padding:28px 24px 20px;border-radius:24px;background:#fff;text-align:center;box-shadow:0 30px 80px #0004;transform:translate(-50%,-44%) scale(.9);opacity:0;transition:transform .5s cubic-bezier(.2,1.15,.3,1),opacity .25s;pointer-events:none}
.open .md{transform:translate(-50%,-50%);opacity:1;pointer-events:auto}
.ic{width:52px;height:52px;margin:0 auto 14px;border-radius:14px;background:linear-gradient(135deg,#5e5ce6,#0a84ff)}
.md h3{margin:0;font-size:19px}.md p{margin:8px 0 20px;color:#6e6e73;font-size:14px;line-height:1.45}
.row{display:flex;gap:10px}.row button{flex:1;text-align:center}.b2{background:#f2f2f7;color:#1d1d1f}.b2:hover{background:#e8e8ed}.b1{background:#0071e3;color:#fff}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const b=document.body,set=v=>b.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},1900);
function stop(){clearInterval(it)}addEventListener('pointerdown',stop,{once:true});
document.querySelector('.op').addEventListener('click',()=>set(true));document.querySelector('.bd').addEventListener('click',()=>set(false));
document.querySelectorAll('.row button').forEach(x=>x.addEventListener('click',()=>set(false)));addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
</script>
```
