# Watching Eyes (Cursor & Trails)

> A pair of soft eyes whose pupils follow the pointer around the screen and blink every few seconds.

Source: https://promptium-jet.vercel.app/fx/watching-eyes.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#watching-eyes · Library: https://promptium-jet.vercel.app

Tags: css, cursor, playful, follow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.27`: how far pupils travel inside the eye
- `5s`: blink interval
- `.2`: pupil smoothing

## Code

```html
<div class="eyes" aria-hidden="true"><div class="eye"><i></i></div><div class="eye"><i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.eyes{display:flex;gap:clamp(16px,4vw,40px)}
.eye{position:relative;width:clamp(90px,18vw,150px);aspect-ratio:1;border-radius:50%;background:#fff;box-shadow:inset 0 -6px 16px #0000001a,0 18px 40px #0000001f;overflow:hidden;animation:bk 5s infinite}
.eye+.eye{animation-delay:.04s}@keyframes bk{0%,92%,100%{transform:none}95%{transform:scaleY(.08)}}
.eye i{position:absolute;left:50%;top:50%;width:42%;height:42%;margin:-21%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff 0 9%,transparent 10%),radial-gradient(circle,#1d1d1f 0 55%,#3a3a5c 56% 100%)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const eyes=[...document.querySelectorAll('.eye')],S=eyes.map(()=>({x:0,y:0}));
(function l(t){pt(t);eyes.forEach((e,i)=>{const r=e.getBoundingClientRect(),dx=mx-(r.left+r.width/2),dy=my-(r.top+r.height/2),dd=Math.hypot(dx,dy)||1,m=Math.min(dd*.12,r.width*.27),s=S[i];
 s.x+=(dx/dd*m-s.x)*.2;s.y+=(dy/dd*m-s.y)*.2;e.firstChild.style.transform=`translate(${s.x}px,${s.y}px)`});requestAnimationFrame(l)})(0);
</script>
```
