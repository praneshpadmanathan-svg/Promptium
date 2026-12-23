# Breadcrumb Trail (Buttons & Hover)

> Breadcrumbs that grow and shrink as you move through levels, each crumb sliding in behind a hairline chevron.

Source: https://promptium-jet.vercel.app/fx/breadcrumb-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#breadcrumb-trail · Library: https://promptium-jet.vercel.app

Tags: css, breadcrumb, navigation, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `P list`: the path labels
- `::before`: chevron size and color
- `@keyframes in`: entry slide distance

## Code

```html
<nav class="bc" aria-label="Breadcrumb"></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bc{display:flex;align-items:center;flex-wrap:wrap;justify-content:center;font-size:clamp(15px,2.6vw,19px);min-height:30px}
.bc a{display:flex;align-items:center;color:#86868b;text-decoration:none;animation:in .5s cubic-bezier(.2,.8,.2,1);transition:color .25s,opacity .3s,transform .3s}
.bc a+a::before{content:'';width:7px;height:7px;border-top:1.5px solid #c7c7cc;border-right:1.5px solid #c7c7cc;transform:rotate(45deg);margin:0 14px 0 10px}
.bc a:hover{color:#1d1d1f}.bc a.cur{color:#1d1d1f;font-weight:600}.bc a.out{opacity:0;transform:translateX(-8px)}
@keyframes in{from{opacity:0;transform:translateX(-12px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const P=['Home','Library','Effects','Buttons','Hover'],nav=document.querySelector('.bc');let dir=1;
const live=()=>nav.querySelectorAll('a:not(.out)');
function mark(){const a=[...live()];a.forEach((e,i)=>{e.classList.toggle('cur',i===a.length-1);e.toggleAttribute('aria-current',i===a.length-1)})}
function add(){const a=document.createElement('a');a.href='#';a.textContent=P[live().length];nav.appendChild(a);mark()}
function drop(){const a=[...live()].pop();a.classList.add('out');setTimeout(()=>a.remove(),320);mark()}
nav.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;e.preventDefault();clearInterval(it);let l=[...live()];while(l[l.length-1]!==a){drop();l=[...live()]}});
add();const it=setInterval(()=>{const k=live().length;if(k>=P.length)dir=-1;if(k<=1)dir=1;dir>0?add():drop()},1100);
</script>
```
