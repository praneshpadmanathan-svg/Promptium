# Strength Meter (Buttons & Hover)

> A secret field whose four-segment meter fills and shifts from red to green as the entry gets stronger.

Source: https://promptium-jet.vercel.app/fx/strength-meter.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#strength-meter · Library: https://promptium-jet.vercel.app

Tags: css, form, meter, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `C / T arrays`: segment colors and labels
- `level thresholds`: replace with your real strength check
- `transition`: segment fill timing

## Code

```html
<div class="pw"><label>Password</label><div class="fd"><span class="dots"></span><i class="caret"></i></div><div class="mt"><i></i><i></i><i></i><i></i></div><p class="lb">&nbsp;</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pw{width:min(84vw,340px)}.pw label{display:block;font-size:13px;font-weight:600;color:#6e6e73;margin-bottom:8px}
.fd{display:flex;align-items:center;gap:6px;height:52px;padding:0 16px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 2px #0071e3,0 0 0 4px #0071e31f;overflow:hidden}
.dots{display:flex;gap:6px}.dots b{flex:none;width:9px;height:9px;border-radius:50%;background:#1d1d1f;animation:dp .3s cubic-bezier(.2,1.6,.4,1)}@keyframes dp{from{transform:scale(0)}}
.caret{flex:none;width:2px;height:22px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.mt{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:12px}.mt i{position:relative;height:5px;border-radius:3px;background:#e3e3e8;overflow:hidden}
.mt i::after{content:'';position:absolute;inset:0;background:var(--c,#e3e3e8);transform:scaleX(0);transform-origin:left;transition:transform .45s cubic-bezier(.2,.8,.2,1),background .3s}
.mt i.on::after{transform:none}.lb{margin:8px 0 0;font-size:13px;font-weight:600;color:var(--c,#86868b);transition:color .3s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const pw=document.querySelector('.pw'),dots=pw.querySelector('.dots'),seg=[...pw.querySelectorAll('.mt i')],lb=pw.querySelector('.lb');
const C=['#ff3b30','#ff9f0a','#ffcc00','#34c759'],T=['Weak','Fair','Good','Strong'];let n=0,dir=1;
function draw(){while(dots.children.length<n)dots.appendChild(document.createElement('b'));while(dots.children.length>n)dots.lastChild.remove();
 const lv=n===0?0:n<4?1:n<7?2:n<10?3:4;pw.style.setProperty('--c',lv?C[lv-1]:'#86868b');seg.forEach((s,i)=>s.classList.toggle('on',i<lv));lb.innerHTML=lv?T[lv-1]:'&nbsp;'}
(function tick(){if(dir>0){n++;if(n>=12)dir=0}else if(dir<0){n--;if(n<=0)dir=2}draw();
 if(dir===0){dir=-1;return setTimeout(tick,1600)}if(dir===2){dir=1;return setTimeout(tick,800)}setTimeout(tick,dir>0?150:45)})();
</script>
```
