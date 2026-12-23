# Tag Input (Buttons & Hover)

> A tag field where new tags pop in with a spring and removed ones shrink away, closing the gap smoothly.

Source: https://promptium-jet.vercel.app/fx/tag-input.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#tag-input · Library: https://promptium-jet.vercel.app

Tags: css, tags, input, form

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `pool`: demo tag words
- `@keyframes pop / out`: enter and exit motion
- `#0a84ff26 / #64d2ff`: chip fill and text

## Code

```html
<div class="tg"><input placeholder="Add tag" aria-label="Add tag"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tg{display:flex;flex-wrap:wrap;align-items:center;gap:8px;width:min(88vw,420px);min-height:56px;box-sizing:border-box;padding:10px 12px;border-radius:14px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff1a;transition:box-shadow .3s}
.tg:focus-within{box-shadow:inset 0 0 0 2px #0a84ff}
.chip{display:inline-flex;align-items:center;gap:4px;max-width:160px;padding:6px 6px 6px 12px;border-radius:999px;background:#0a84ff26;color:#64d2ff;font-size:14px;font-weight:500;white-space:nowrap;overflow:hidden;animation:pop .45s cubic-bezier(.2,1.4,.4,1)}
.chip button{all:unset;cursor:pointer;width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:15px;line-height:1;color:#64d2ffb3;transition:background .2s,color .2s}.chip button:hover{background:#64d2ff33;color:#fff}
.chip.out{animation:out .35s cubic-bezier(.6,0,.4,1) forwards}
@keyframes pop{from{transform:scale(.4);opacity:0}}@keyframes out{to{max-width:0;padding-left:0;padding-right:0;margin-right:-8px;opacity:0;transform:scale(.7)}}
.tg input{all:unset;flex:1;min-width:80px;font-size:15px;color:#f5f5f7;padding:4px}.tg input::placeholder{color:#636366}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const tg=document.querySelector('.tg'),inp=tg.querySelector('input'),pool=['design','motion','color','layout','type','grid','web','depth'];let n=0;
const live=()=>[...tg.querySelectorAll('.chip:not(.out)')];
function add(t){const s=document.createElement('span');s.className='chip';s.textContent=t;const b=document.createElement('button');b.innerHTML='&times;';b.setAttribute('aria-label','Remove '+t);b.addEventListener('click',()=>rm(s));s.appendChild(b);tg.insertBefore(s,inp)}
function rm(s){if(!s||s.classList.contains('out'))return;s.classList.add('out');setTimeout(()=>s.remove(),380)}
inp.addEventListener('keydown',e=>{if(e.key==='Enter'&&inp.value.trim()){add(inp.value.trim());inp.value=''}if(e.key==='Backspace'&&!inp.value)rm(live().pop())});
for(;n<3;n++)add(pool[n]);let ph=0;const it=setInterval(()=>{const l=live();if(ph++%2||l.length>4)rm(l[0]);else add(pool[n++%pool.length])},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
