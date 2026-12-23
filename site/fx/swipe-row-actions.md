# Swipe Row Actions (Buttons & Hover)

> List rows that slide aside to reveal Archive and Delete actions, which glide in with a slight parallax.

Source: https://promptium-jet.vercel.app/fx/swipe-row-actions.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#swipe-row-actions · Library: https://promptium-jet.vercel.app

Tags: css, list, swipe, mobile

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateX(-152px)`: total width of the action buttons
- `translateX(40px)`: parallax offset of the actions
- `cubic-bezier(.2,.9,.25,1)`: slide curve

## Code

```html
<div class="ls"><div class="rw"><div class="ac"><button class="a1">Archive</button><button class="a2">Delete</button></div><div class="fg"><i style="--c:#ff9f0a"></i><div><b>Weekly sync</b><small>Notes and next steps from today</small></div><time>10:24</time></div></div><div class="rw"><div class="ac"><button class="a1">Archive</button><button class="a2">Delete</button></div><div class="fg"><i style="--c:#30d158"></i><div><b>Trip ideas</b><small>Three options for the long weekend</small></div><time>9:02</time></div></div><div class="rw"><div class="ac"><button class="a1">Archive</button><button class="a2">Delete</button></div><div class="fg"><i style="--c:#5e5ce6"></i><div><b>Design review</b><small>Feedback on the new layout</small></div><time>Mon</time></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ls{width:min(90vw,400px);border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.rw{position:relative;height:68px;overflow:hidden}.rw+.rw .fg{box-shadow:inset 0 1px 0 #f0f0f2}
.ac{position:absolute;inset:0;display:flex;justify-content:flex-end}
.ac button{all:unset;cursor:pointer;width:76px;display:grid;place-items:center;color:#fff;font-size:13px;font-weight:600;transform:translateX(40px);transition:transform .55s cubic-bezier(.2,.9,.25,1)}
.a1{background:#0a84ff}.a2{background:#ff3b30}.rw.open .ac button{transform:none}
.fg{position:absolute;inset:0;display:flex;align-items:center;gap:12px;padding:0 16px;background:#fff;cursor:pointer;transition:transform .55s cubic-bezier(.2,.9,.25,1)}.rw.open .fg{transform:translateX(-152px)}
.fg i{flex:none;width:40px;height:40px;border-radius:50%;background:var(--c)}.fg div{flex:1;min-width:0}
.fg b{display:block;font-size:15px}.fg small{display:block;color:#86868b;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fg time{align-self:flex-start;margin-top:14px;color:#86868b;font-size:12px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const rs=[...document.querySelectorAll('.rw')];let k=0;const open=i=>rs.forEach((r,j)=>r.classList.toggle('open',j===i&&!r.classList.contains('open')));
rs.forEach((r,i)=>{r.querySelector('.fg').addEventListener('click',()=>open(i));r.querySelectorAll('.ac button').forEach(b=>b.addEventListener('click',()=>r.classList.remove('open')))});
const it=setInterval(()=>{const o=rs.findIndex(r=>r.classList.contains('open'));if(o>=0)open(o);else open(k++%rs.length)},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
