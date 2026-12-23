# Click Ripples (Cursor & Trails)

> Every click sends out colored rings that expand and fade from the click point.

Source: https://promptium-jet.vercel.app/fx/click-ripples.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#click-ripples · Library: https://promptium-jet.vercel.app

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
<canvas id="c"></canvas>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fafafa}canvas{display:block;width:100vw;height:100vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,R=[];function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d}addEventListener('resize',size);size();function add(px,py){const hue=Math.random()*360;for(let k=0;k<3;k++)R.push({x:px,y:py,r:0,a:1,delay:k*8,hue})}addEventListener('pointerdown',e=>add(e.clientX*d,e.clientY*d));const it=setInterval(()=>add(Math.random()*w,Math.random()*h),900);addEventListener('pointerdown',()=>clearInterval(it),{once:true});(function l(){x.clearRect(0,0,w,h);for(const r of R){if(r.delay-->0)continue;r.r+=3*d;r.a-=.012;x.strokeStyle=`hsla(${r.hue},80%,55%,${Math.max(0,r.a)})`;x.lineWidth=2*d;x.beginPath();x.arc(r.x,r.y,r.r,0,7);x.stroke()}R=R.filter(r=>r.a>0);requestAnimationFrame(l)})();
</script>
```
