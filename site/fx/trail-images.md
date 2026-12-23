# Emoji Trail (Cursor & Trails)

> Playful emoji pop out behind the pointer and float away.

Source: https://promptium-jet.vercel.app/fx/trail-images.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#trail-images · Library: https://promptium-jet.vercel.app

Tags: cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values
- `size`: effect size in px
- `auto-demo`: moves on its own until the pointer moves; keep or remove

## Code

```html
<div id="s"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fff8ec;cursor:crosshair}#s span{position:fixed;font-size:28px;pointer-events:none;animation:f 1.2s ease-out forwards}@keyframes f{to{transform:translate(var(--dx),-80px) rotate(var(--r)) scale(.4);opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const s=document.getElementById('s'),E=['✨','🌸','⭐','💫','🎈','🍀'];let last=0,auto=true;function pop(px,py){const e=document.createElement('span');e.textContent=E[Math.random()*E.length|0];e.style.left=px-14+'px';e.style.top=py-14+'px';e.style.setProperty('--dx',(Math.random()-.5)*80+'px');e.style.setProperty('--r',(Math.random()-.5)*120+'deg');s.appendChild(e);setTimeout(()=>e.remove(),1200)}addEventListener('pointermove',e=>{auto=false;const n=performance.now();if(n-last>45){last=n;pop(e.clientX,e.clientY)}});(function l(t){if(auto){if(t-last>90){last=t;pop(innerWidth/2+Math.cos(t/800)*innerWidth*.3,innerHeight/2+Math.sin(t/600)*innerHeight*.25)}requestAnimationFrame(l)}})(0);
</script>
```
