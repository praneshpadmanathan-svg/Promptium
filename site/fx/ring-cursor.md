# Ring Cursor (Cursor & Trails)

> A custom cursor: a crisp dot plus a lagging ring that grows over links and buttons.

Source: https://promptium-jet.vercel.app/fx/ring-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ring-cursor · Library: https://promptium-jet.vercel.app

Tags: cursor, custom-cursor, hover, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ease (.15)`: how far the ring lags
- `hover selector`: which elements make it grow

## Code

```html
<nav><a href="#">Work</a><a href="#">About</a><button>Contact</button></nav>
<div class="dot"></div><div class="ring"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#f5f5f7;cursor:none;font-family:-apple-system,system-ui,sans-serif}
nav{position:fixed;inset:0;display:flex;gap:6vmin;align-items:center;justify-content:center;font-size:5vmin;font-weight:600}
a,button{color:#111;text-decoration:none;background:none;border:0;font:inherit;cursor:none}
.dot,.ring{position:fixed;left:0;top:0;pointer-events:none;border-radius:50%;translate:-50% -50%}
.dot{width:6px;height:6px;background:#111}
.ring{width:36px;height:36px;border:1.5px solid #111;transition:width .25s,height .25s,background .25s,border-color .25s}
.ring.big{width:72px;height:72px;background:#1112;border-color:transparent}
</style>
<script>
const dot=document.querySelector('.dot'),ring=document.querySelector('.ring');let mx=innerWidth/2,my=innerHeight/2,rx=mx,ry=my,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
document.querySelectorAll('a,button').forEach(el=>{el.onpointerenter=()=>ring.classList.add('big');el.onpointerleave=()=>ring.classList.remove('big')});
(function loop(t){if(auto){mx=innerWidth/2+Math.sin(t/800)*innerWidth*.3;my=innerHeight/2+Math.cos(t/1100)*innerHeight*.1;
  const over=document.elementFromPoint(mx,my);ring.classList.toggle('big',!!over&&over.matches('a,button'))}
 rx+=(mx-rx)*.15;ry+=(my-ry)*.15;dot.style.transform=`translate(${mx}px,${my}px)`;ring.style.transform=`translate(${rx}px,${ry}px)`;requestAnimationFrame(loop)})(0);
</script>
```
