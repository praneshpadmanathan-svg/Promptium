# Toast Stack (Buttons & Hover)

> Frosted notifications that spring up from the corner, stack neatly and slide away on their own.

Source: https://promptium-jet.vercel.app/fx/toast-stack.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#toast-stack · Library: https://promptium-jet.vercel.app

Tags: css, toast, notification, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `4200 (ms)`: how long each toast stays
- `M list`: messages, captions and icon colors
- `right / bottom`: corner the stack sits in

## Code

```html
<button class="go">Show toast</button><div class="ts" aria-live="polite"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.go{all:unset;cursor:pointer;padding:13px 24px;border-radius:980px;background:#f5f5f7;color:#1d1d1f;font-size:15px;font-weight:600;transition:transform .15s,background .2s}.go:hover{background:#fff}.go:active{transform:scale(.96)}
.ts{position:fixed;right:20px;bottom:20px;display:flex;flex-direction:column;width:min(80vw,300px)}
.t{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,.8,.2,1)}.t.in{grid-template-rows:1fr}
.t>div{overflow:hidden;margin:0 -20px;padding:0 20px}
.t b{display:flex;gap:12px;align-items:center;margin-top:10px;padding:13px 15px;border-radius:14px;background:#2c2c2ee6;-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);box-shadow:inset 0 0 0 1px #ffffff14;font-weight:500;font-size:15px;transform:translateY(24px) scale(.95);opacity:0;transition:transform .55s cubic-bezier(.2,1.2,.4,1),opacity .35s}
.t.in b{transform:none;opacity:1}.t.out b{transform:translateX(40px);opacity:0;transition:transform .35s cubic-bezier(.6,0,.8,.4),opacity .3s}.t.out{grid-template-rows:0fr;transition-delay:.15s}
.t i{flex:none;width:22px;height:22px;border-radius:50%;background:var(--c);display:grid;place-items:center;font-size:12px;font-weight:800;font-style:normal;color:#000}
.t small{display:block;color:#8e8e93;font-weight:400;font-size:13px;margin-top:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const ts=document.querySelector('.ts'),M=[['Changes saved','Just now','#30d158','&#10003;'],['Upload complete','3 files','#0a84ff','&#8593;'],['New comment','On your draft','#ff9f0a','!'],['Invite sent','You will hear back soon','#bf5af2','&#10003;']];let n=0;
function toast(){const [a,b,col,ic]=M[n++%M.length],t=document.createElement('div');t.className='t';t.innerHTML=`<div><b style="--c:${col}"><i>${ic}</i><span>${a}<small>${b}</small></span></b></div>`;ts.appendChild(t);
 requestAnimationFrame(()=>requestAnimationFrame(()=>t.classList.add('in')));setTimeout(()=>{t.classList.add('out');setTimeout(()=>t.remove(),700)},4200)}
document.querySelector('.go').addEventListener('click',toast);toast();const it=setInterval(toast,1700);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
