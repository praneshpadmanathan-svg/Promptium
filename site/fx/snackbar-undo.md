# Undo Snackbar (Buttons & Hover)

> Deleting a row folds it away and raises a snackbar with a draining timer; Undo brings the row back.

Source: https://promptium-jet.vercel.app/fx/snackbar-undo.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#snackbar-undo · Library: https://promptium-jet.vercel.app

Tags: css, snackbar, undo, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `4s`: undo window; keep the timer animation equal
- `.gone`: how the row folds away
- `#f5f5f7`: snackbar surface

## Code

```html
<ul class="ls"><li><i style="--c:#0a84ff"></i>Quarterly notes</li><li class="tg"><i style="--c:#ff9f0a"></i>Photo selects</li><li><i style="--c:#30d158"></i>Reading list</li></ul><div class="sb" role="status"><span>1 item deleted</span><button>Undo</button><b></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ls{list-style:none;margin:0;padding:0;width:min(86vw,340px)}
.ls li{display:flex;align-items:center;gap:12px;height:56px;padding:0 16px;margin-bottom:8px;border-radius:14px;background:#1c1c1e;font-size:15px;cursor:pointer;overflow:hidden;transition:opacity .35s,transform .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1) .1s,margin .45s cubic-bezier(.2,.8,.2,1) .1s,background .2s}
.ls li:hover{background:#2c2c2e}.ls li i{flex:none;width:28px;height:28px;border-radius:8px;background:var(--c)}
.ls li.gone{opacity:0;transform:translateX(-30px) scale(.96);height:0;margin-bottom:0}
.sb{position:fixed;left:50%;bottom:24px;display:flex;align-items:center;gap:24px;padding:12px 12px 12px 20px;border-radius:14px;background:#f5f5f7;color:#1d1d1f;font-size:15px;box-shadow:0 16px 40px #0008;overflow:hidden;transform:translate(-50%,160%);transition:transform .5s cubic-bezier(.2,1.1,.3,1)}
.sb.on{transform:translate(-50%,0)}
.sb button{all:unset;cursor:pointer;color:#0071e3;font-weight:600;padding:6px 10px;border-radius:8px;transition:background .2s,transform .15s}.sb button:hover,.sb button.hv{background:#0071e31a}.sb button:active{transform:scale(.95)}
.sb b{position:absolute;left:0;bottom:0;height:3px;width:100%;background:#0071e3;transform-origin:left;transform:scaleX(0)}.sb.on b{animation:tm 4s linear forwards}@keyframes tm{from{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const ls=[...document.querySelectorAll('.ls li')],tg=document.querySelector('.tg'),sb=document.querySelector('.sb'),ub=sb.querySelector('button');let cur=null,tm,auto=true;
function del(li){if(cur&&cur!==li)cur=null;cur=li;li.classList.add('gone');sb.classList.remove('on');void sb.offsetWidth;sb.classList.add('on');clearTimeout(tm);tm=setTimeout(()=>{sb.classList.remove('on');cur=null;if(ls.every(l=>l.classList.contains('gone')))setTimeout(()=>ls.forEach(l=>l.classList.remove('gone')),600)},4000)}
function undo(){if(cur)cur.classList.remove('gone');cur=null;sb.classList.remove('on');clearTimeout(tm)}
ls.forEach(li=>li.addEventListener('click',()=>del(li)));ub.addEventListener('click',undo);addEventListener('pointerdown',()=>auto=false,{once:true});
(function loop(){if(!auto)return;del(tg);setTimeout(()=>{if(!auto)return;ub.classList.add('hv');setTimeout(()=>{ub.classList.remove('hv');if(auto){undo();setTimeout(loop,1300)}},450)},1500)})();
</script>
```
