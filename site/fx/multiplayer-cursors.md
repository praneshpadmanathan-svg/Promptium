# Multiplayer Cursors (Cursor & Trails)

> Four named teammate cursors glide around a shared whiteboard, pausing on sticky notes and popping little typing bubbles, alongside your own.

Source: https://promptium-jet.vercel.app/fx/multiplayer-cursors.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#multiplayer-cursors · Library: https://promptium-jet.vercel.app

Tags: cursor, collaboration, multiplayer, js, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CUR`: teammate names (and colours in --c)
- `.045`: how quickly cursors glide to their next spot
- `.45`: chance of a typing bubble while paused

## Code

```html
<div class="bd"><div class="nt" style="left:14%;top:20%;--c:#fde68a">Ship onboarding v2</div><div class="nt" style="left:58%;top:16%;--c:#bbf7d0">Fix flaky tests</div><div class="nt" style="left:22%;top:60%;--c:#c7d2fe">Pricing copy?</div><div class="nt" style="left:62%;top:58%;--c:#fbcfe8">Launch checklist</div></div><div class="cu" style="--c:#f472b6"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>Ava</span><em>typing…</em></div><div class="cu" style="--c:#22d3ee"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>Kenji</span><em>typing…</em></div><div class="cu" style="--c:#a78bfa"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>Noor</span><em>typing…</em></div><div class="cu" style="--c:#fb923c"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>Leo</span><em>typing…</em></div><div class="cu" style="--c:#ededf2"><svg viewBox="0 0 20 20"><path d="M3 2l13 7-6 1.6L7.4 17z"/></svg><span>You</span><em>typing…</em></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.bd{position:fixed;inset:0;background:radial-gradient(#ffffff17 1px,transparent 1.3px) 0 0/24px 24px}.nt{position:absolute;width:min(26vw,170px);padding:14px;border-radius:6px;background:var(--c);color:#1a1a1a;font-size:13px;font-weight:600;box-shadow:0 10px 24px #0006;transform:rotate(-2deg)}.cu{position:fixed;left:0;top:0;pointer-events:none;will-change:transform}.cu svg{width:20px;height:20px;fill:var(--c);stroke:#0007;stroke-width:1;display:block}.cu span{position:absolute;left:16px;top:16px;font-size:11px;font-weight:600;padding:3px 8px;border-radius:6px 99px 99px 99px;background:var(--c);color:#111;white-space:nowrap}.cu em{position:absolute;left:16px;top:38px;font:italic 500 11px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;padding:3px 8px;border-radius:99px;background:#1c1c26;color:#ddd;opacity:0;transform:translateY(-4px);transition:.25s}.cu.ty em{opacity:1;transform:none}.cu:last-child{display:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const C=[...document.querySelectorAll('.cu')],me=C.pop(),N=[...document.querySelectorAll('.nt')];addEventListener('pointermove',e=>{me.style.display='block';me.style.transform=`translate(${e.clientX}px,${e.clientY}px)`});
const S=C.map((e,i)=>({e,x:innerWidth*Math.random(),y:innerHeight*Math.random(),tx:0,ty:0,wait:0,k:i}));
function aim(s){if(Math.random()<.6){const r=N[Math.floor(Math.random()*N.length)].getBoundingClientRect();s.tx=r.left+r.width*(.2+Math.random()*.6);s.ty=r.top+r.height*(.3+Math.random()*.5)}else{s.tx=innerWidth*(.1+Math.random()*.8);s.ty=innerHeight*(.1+Math.random()*.8)}}
S.forEach(aim);let lt=0;(function l(t){const dt=Math.min(50,t-lt);lt=t;S.forEach(s=>{if(s.wait>0){s.wait-=dt;if(s.wait<=0){s.e.classList.remove('ty');aim(s)}}else{const dx=s.tx-s.x,dy=s.ty-s.y;s.x+=dx*.045+Math.sin(t/300+s.k)*.4;s.y+=dy*.045+Math.cos(t/350+s.k)*.4;
 if(Math.hypot(dx,dy)<3){s.wait=900+Math.random()*1800;if(Math.random()<.45)s.e.classList.add('ty')}}s.e.style.transform=`translate(${s.x}px,${s.y}px)`});if(!RM)requestAnimationFrame(l)})(0);
</script>
```
