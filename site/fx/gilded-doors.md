# Gilded Doors (3D)

> Tall panelled doors with gilt mouldings swing inward on their hinges, warm light flooding across the floor from the salon beyond, then close softly.

Source: https://promptium-jet.vercel.app/fx/gilded-doors.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gilded-doors · Library: https://promptium-jet.vercel.app

Tags: css, 3d, doors, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `104deg`: how far the doors swing
- `7s`: open-hold-close cycle
- `room gradient`: the light beyond

## Code

```html
<div class="sc"><div class="fr"><div class="rm"><p>Welcome<br><em>to the salon</em></p></div><i class="spill"></i><div class="dw l"><i class="hd"></i></div><div class="dw r"><i class="hd"></i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#1e1712,#080605 70%);color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1000px;transform:scale(var(--k,1))}.fr{position:relative;width:260px;height:360px;transform-style:preserve-3d;box-shadow:0 0 0 14px #2a2016,0 0 0 16px #c9a96e88,0 0 0 40px #17110c}
.rm{position:absolute;inset:0;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 45%,#fff2cf,#e2b86c 40%,#6b4a22 80%);text-align:center}.rm p{margin:0;font:400 26px/1.2 Georgia,serif;color:#3a2814;opacity:0;animation:tx 7s ease-in-out infinite}.rm em{font-size:15px}
.spill{position:absolute;left:-60px;right:-60px;top:100%;height:200px;background:linear-gradient(#f6d79a88,#0000);clip-path:polygon(38% 0,62% 0,100% 100%,0 100%);transform-origin:50% 0;animation:sl 7s ease-in-out infinite}
.dw{position:absolute;top:0;width:130px;height:360px;background:linear-gradient(#2e2318,#1b140d);box-shadow:inset 0 0 0 2px #c9a96e55}.dw.l{left:0;transform-origin:0 50%;animation:dl 7s cubic-bezier(.65,0,.35,1) infinite}.dw.r{right:0;transform-origin:100% 50%;animation:dr 7s cubic-bezier(.65,0,.35,1) infinite}
.dw::before,.dw::after{content:'';position:absolute;left:16px;right:16px;border:1px solid #c9a96e;box-shadow:inset 0 0 0 5px #24190f,inset 0 0 0 6px #c9a96e66}.dw::before{top:18px;height:150px}.dw::after{bottom:18px;height:150px}
.hd{position:absolute;top:174px;width:4px;height:24px;background:linear-gradient(#f1dca6,#8a6a32);border-radius:2px}.l .hd{right:10px}.r .hd{left:10px}
@keyframes dl{0%,14%{transform:rotateY(0)}40%,70%{transform:rotateY(104deg)}94%,100%{transform:rotateY(0)}}@keyframes dr{0%,14%{transform:rotateY(0)}40%,70%{transform:rotateY(-104deg)}94%,100%{transform:rotateY(0)}}
@keyframes tx{0%,30%{opacity:0;transform:translateY(8px)}46%,70%{opacity:1;transform:none}86%,100%{opacity:0}}@keyframes sl{0%,14%{transform:scaleY(.05);opacity:0}40%,70%{transform:none;opacity:1}94%,100%{transform:scaleY(.05);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/380,innerHeight/620));addEventListener('resize',fit);fit();
</script>
```
