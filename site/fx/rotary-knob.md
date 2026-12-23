# Rotary Knob (Buttons & Hover)

> A tactile dial with a ring of ticks that light up as you drag it, like a hardware volume knob.

Source: https://promptium-jet.vercel.app/fx/rotary-knob.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rotary-knob · Library: https://promptium-jet.vercel.app

Tags: css, knob, dial, slider

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `31 ticks over 270deg`: tick count and sweep
- `/200`: drag sensitivity in pixels
- `#0a84ff`: lit tick color

## Code

```html
<div class="kn"><div class="ticks"><i style="transform:rotate(-135deg)"></i><i style="transform:rotate(-126deg)"></i><i style="transform:rotate(-117deg)"></i><i style="transform:rotate(-108deg)"></i><i style="transform:rotate(-99deg)"></i><i style="transform:rotate(-90deg)"></i><i style="transform:rotate(-81deg)"></i><i style="transform:rotate(-72deg)"></i><i style="transform:rotate(-63deg)"></i><i style="transform:rotate(-54deg)"></i><i style="transform:rotate(-45deg)"></i><i style="transform:rotate(-36deg)"></i><i style="transform:rotate(-27deg)"></i><i style="transform:rotate(-18deg)"></i><i style="transform:rotate(-9deg)"></i><i style="transform:rotate(0deg)"></i><i style="transform:rotate(9deg)"></i><i style="transform:rotate(18deg)"></i><i style="transform:rotate(27deg)"></i><i style="transform:rotate(36deg)"></i><i style="transform:rotate(45deg)"></i><i style="transform:rotate(54deg)"></i><i style="transform:rotate(63deg)"></i><i style="transform:rotate(72deg)"></i><i style="transform:rotate(81deg)"></i><i style="transform:rotate(90deg)"></i><i style="transform:rotate(99deg)"></i><i style="transform:rotate(108deg)"></i><i style="transform:rotate(117deg)"></i><i style="transform:rotate(126deg)"></i><i style="transform:rotate(135deg)"></i></div><div class="dial" role="slider" aria-label="Volume" aria-valuemin="0" aria-valuemax="100" tabindex="0"><i></i></div><div class="val"><b>0</b><small>Volume</small></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.kn{position:relative;width:220px;height:220px;margin-bottom:40px;display:grid;place-items:center;touch-action:none;user-select:none;-webkit-user-select:none;transform:scale(var(--k,1))}
.ticks i{position:absolute;left:50%;top:50%;width:3px;height:12px;margin:-104px 0 0 -1.5px;border-radius:2px;background:#ffffff1f;transform-origin:50% 104px;transition:background .2s,box-shadow .2s}
.ticks i.on{background:#0a84ff;box-shadow:0 0 8px #0a84ff99}
.dial{position:relative;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 50% 30%,#3a3a3c,#1c1c1e 70%);box-shadow:0 14px 30px #000a,inset 0 1px 0 #ffffff26,inset 0 -2px 6px #0006;cursor:grab;outline:none}
.dial:focus-visible{box-shadow:0 14px 30px #000a,0 0 0 3px #0a84ff88}.dial:active{cursor:grabbing}
.dial i{position:absolute;left:50%;top:12px;width:4px;height:16px;margin-left:-2px;border-radius:2px;background:#f5f5f7}
.val{position:absolute;bottom:-44px;text-align:center}.val b{display:block;font-size:22px;font-variant-numeric:tabular-nums}.val small{color:#8e8e93;font-size:12px;letter-spacing:.06em;text-transform:uppercase}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/240,innerHeight/300));addEventListener('resize',fit);fit();
const dial=document.querySelector('.dial'),ts=[...document.querySelectorAll('.ticks i')],out=document.querySelector('.val b');let v=.5,auto=true,drag=null;
function set(x){v=Math.max(0,Math.min(1,x));dial.style.transform=`rotate(${-135+270*v}deg)`;const n=Math.round(v*30);ts.forEach((t,i)=>t.classList.toggle('on',i<=n&&v>0));out.textContent=Math.round(v*100);dial.setAttribute('aria-valuenow',Math.round(v*100))}
dial.addEventListener('pointerdown',e=>{auto=false;drag={y:e.clientY,v};dial.setPointerCapture(e.pointerId)});dial.addEventListener('pointermove',e=>{if(drag)set(drag.v+(drag.y-e.clientY)/200)});
dial.addEventListener('pointerup',()=>drag=null);dial.addEventListener('keydown',e=>{if(e.key==='ArrowUp'||e.key==='ArrowRight'){auto=false;set(v+.05)}if(e.key==='ArrowDown'||e.key==='ArrowLeft'){auto=false;set(v-.05)}});
(function l(t){if(auto){set(.5+Math.sin(t/1400)*.45);requestAnimationFrame(l)}})(0);
</script>
```
