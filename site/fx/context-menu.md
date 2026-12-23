# Context Menu (Buttons & Hover)

> A frosted right-click menu that scales out from the pointer with its items cascading in.

Source: https://promptium-jet.vercel.app/fx/context-menu.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#context-menu · Library: https://promptium-jet.vercel.app

Tags: css, menu, context-menu, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--ox / --oy`: scale origin, flipped near screen edges
- `animation-delay per item`: cascade timing
- `#0a84ff`: highlight color

## Code

```html
<p class="hint">Right-click anywhere</p><div class="m" role="menu"><a href="#" role="menuitem">Open<kbd>Ctrl O</kbd></a><a href="#" role="menuitem">Duplicate<kbd>Ctrl D</kbd></a><a href="#" role="menuitem">Rename<kbd>F2</kbd></a><hr><a href="#" class="del" role="menuitem">Delete</a></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(circle at 30% 30%,#1c2a4a,transparent 55%),radial-gradient(circle at 80% 80%,#2a1c3a,transparent 50%),#0b0b0d!important}
.hint{margin:0;color:#ffffff59;font-size:15px;letter-spacing:.02em}
.m{position:fixed;left:0;top:0;width:200px;box-sizing:border-box;padding:6px;border-radius:12px;background:#2c2c2ed9;-webkit-backdrop-filter:blur(24px) saturate(180%);backdrop-filter:blur(24px) saturate(180%);box-shadow:inset 0 0 0 1px #ffffff1a,0 16px 40px #0007;transform-origin:var(--ox,0) var(--oy,0);transform:scale(.92);opacity:0;pointer-events:none;transition:transform .22s cubic-bezier(.2,.8,.2,1),opacity .16s}
.m.on{transform:none;opacity:1;pointer-events:auto}
.m a{display:flex;justify-content:space-between;padding:7px 10px;border-radius:7px;font-size:14px;color:#f5f5f7;text-decoration:none;transition:background .1s}
.m.on a{animation:ai .3s cubic-bezier(.2,.8,.2,1) both}.m.on a:nth-of-type(2){animation-delay:.03s}.m.on a:nth-of-type(3){animation-delay:.06s}.m.on a:nth-of-type(4){animation-delay:.09s}
@keyframes ai{from{opacity:0;transform:translateY(-4px)}}
.m a:hover,.m a.hi{background:#0a84ff}.m kbd{font:inherit;color:#ffffff73}.m a:hover kbd,.m a.hi kbd{color:#ffffffb3}
.m hr{border:0;height:1px;background:#ffffff1a;margin:5px 8px}.m a.del{color:#ff6961}.m a.del:hover,.m a.del.hi{color:#fff;background:#ff453a}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const m=document.querySelector('.m'),as=[...m.querySelectorAll('a')];
function open(px,py){const W=innerWidth,H=innerHeight,h=m.offsetHeight;let l=px,t=py,ox='0%',oy='0%';if(px+200>W){l=px-200;ox='100%'}if(py+h>H){t=py-h;oy='100%'}
 m.style.left=l+'px';m.style.top=t+'px';m.style.setProperty('--ox',ox);m.style.setProperty('--oy',oy);m.classList.remove('on');void m.offsetWidth;m.classList.add('on')}
function close(){m.classList.remove('on');as.forEach(a=>a.classList.remove('hi'))}
addEventListener('contextmenu',e=>{e.preventDefault();stop();open(e.clientX,e.clientY)});addEventListener('click',e=>{e.preventDefault();close()});addEventListener('keydown',e=>{if(e.key==='Escape')close()});
let ph=0;const it=setInterval(()=>{ph++;const s=ph%5;if(s===1)open(innerWidth*(.15+Math.random()*.4),innerHeight*(.1+Math.random()*.35));else if(s===0)close();else{as.forEach(a=>a.classList.remove('hi'));as[s-2].classList.add('hi')}},650);
function stop(){clearInterval(it);as.forEach(a=>a.classList.remove('hi'))}addEventListener('pointerdown',stop,{once:true});
</script>
```
