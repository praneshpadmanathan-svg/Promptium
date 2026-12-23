# One-Time Code Input (Buttons & Hover)

> Six code boxes with a blinking caret; each digit pops in, and the row turns green once the code is complete.

Source: https://promptium-jet.vercel.app/fx/otp-input.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#otp-input · Library: https://promptium-jet.vercel.app

Tags: css, form, input, code

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `6 boxes`: add or remove .bx spans and update the length check
- `#0a84ff / #30d158`: active and success colors
- `keydown handler`: connect to your real verification step

## Code

```html
<div class="w"><div class="otp"><span class="bx"></span><span class="bx"></span><span class="bx"></span><span class="bx"></span><span class="bx"></span><span class="bx"></span></div><p class="msg">Enter the 6-digit code</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{display:grid;gap:18px;justify-items:center}.otp{display:flex;gap:clamp(6px,1.6vw,10px)}
.bx{width:clamp(38px,9vw,52px);height:clamp(48px,11vw,62px);border-radius:12px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff1f;display:grid;place-items:center;font-size:26px;font-weight:600;font-variant-numeric:tabular-nums;transition:box-shadow .25s,background .25s}
.bx.cur{box-shadow:inset 0 0 0 2px #0a84ff,0 0 0 4px #0a84ff26}.bx.cur::after{content:'';width:2px;height:26px;background:#0a84ff;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.bx.f{animation:pop .3s cubic-bezier(.2,1.6,.4,1)}@keyframes pop{50%{transform:scale(1.1)}}
.otp.ok .bx{box-shadow:inset 0 0 0 2px #30d158;background:#30d1581a;transition-delay:calc(var(--i)*45ms)}
.msg{margin:0;color:#8e8e93;font-size:14px;transition:color .3s}.ok+.msg{color:#30d158}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const bx=[...document.querySelectorAll('.bx')],otp=document.querySelector('.otp'),msg=document.querySelector('.msg');bx.forEach((b,i)=>b.style.setProperty('--i',i));let v='',auto=true;
function draw(){bx.forEach((b,i)=>{const ch=v[i]||'';if(b.textContent!==ch){b.textContent=ch;if(ch){b.classList.remove('f');void b.offsetWidth;b.classList.add('f')}}b.classList.toggle('cur',i===v.length)});const ok=v.length===6;otp.classList.toggle('ok',ok);msg.textContent=ok?'Verified':'Enter the 6-digit code'}
addEventListener('keydown',e=>{if(/^\d$/.test(e.key)&&v.length<6){auto=false;v+=e.key;draw()}else if(e.key==='Backspace'){auto=false;v=v.slice(0,-1);draw()}});
const code='482915';draw();(function tick(){if(!auto)return;if(v.length<6){v+=code[v.length];draw();setTimeout(tick,v.length===6?1800:320)}else{v='';draw();setTimeout(tick,700)}})();
</script>
```
