# Waitlist Signup Field (Buttons & Hover)

> An email field with a glowing gradient focus ring whose button morphs into a spinner, then a check, as the row turns into a you're-in confirmation.

Source: https://promptium-jet.vercel.app/fx/waitlist-signup-field.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#waitlist-signup-field · Library: https://promptium-jet.vercel.app

Tags: form, input, button, state, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `conic-gradient`: focus ring colours
- `1400 (ms)`: fake request time; replace with your fetch
- `.wl.done`: success state styles

## Code

```html
<form class="wl"><input type="email" placeholder="you@company.com" aria-label="Email"><button type="submit"><span>Join waitlist</span><i></i><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7"/></svg></button><p>You&rsquo;re on the list. We&rsquo;ll be in touch soon.</p></form>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.wl{position:relative;display:flex;gap:6px;padding:6px;width:min(90vw,440px);box-sizing:border-box;border-radius:14px;background:#0e0e17;isolation:isolate;transition:.5s cubic-bezier(.2,.8,.2,1)}.wl::before{content:'';position:absolute;inset:-1px;border-radius:15px;background:conic-gradient(from var(--a),#818cf8,#22d3ee,#f472b6,#818cf8);z-index:-1;opacity:.35;transition:opacity .3s;animation:sp 4s linear infinite}.wl::after{content:'';position:absolute;inset:0;border-radius:14px;background:#0e0e17;z-index:-1}.wl:focus-within::before,.wl.demo::before{opacity:1;filter:drop-shadow(0 0 10px #818cf8)}input{flex:1;min-width:0;border:0;outline:0;background:none;color:#fff;font:500 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;padding:0 12px}input::placeholder{color:#5f5f75}button{position:relative;display:grid;place-items:center;height:44px;min-width:44px;padding:0 18px;border:0;border-radius:10px;background:#ededf2;color:#000;font:600 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;cursor:pointer;transition:all .45s cubic-bezier(.6,0,.2,1)}button>*{grid-area:1/1;transition:opacity .25s,transform .35s}button i{width:18px;height:18px;border-radius:50%;border:2px solid #0003;border-top-color:#000;opacity:0;animation:r .7s linear infinite}button svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:24;stroke-dashoffset:24;opacity:0}.wl.busy button{padding:0;width:44px}.wl.busy span{opacity:0;transform:scale(.6)}.wl.busy i{opacity:1}.wl.done button{padding:0;width:44px;background:#16a34a}.wl.done span,.wl.done i{opacity:0}.wl.done svg{opacity:1;stroke-dashoffset:0;transition:stroke-dashoffset .5s .1s,opacity .2s}.wl p{position:absolute;left:18px;top:50%;margin:0;transform:translateY(-50%);font:500 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#bbf7d0;opacity:0;pointer-events:none;transition:opacity .4s .2s}.wl.done p{opacity:1}.wl.done input{opacity:0}@keyframes sp{to{--a:360deg}}@keyframes r{to{transform:rotate(1turn)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const f=document.querySelector('.wl'),inp=f.querySelector('input'),sl=ms=>new Promise(r=>setTimeout(r,ms));let auto=true;
async function submit(){f.classList.add('busy');await sl(1400);f.classList.remove('busy');f.classList.add('done')}
f.addEventListener('submit',e=>{e.preventDefault();auto=false;f.classList.remove('demo');submit()});inp.addEventListener('focus',()=>auto=false);
async function demo(){while(auto){f.className='wl';inp.value='';await sl(700);if(!auto)break;f.classList.add('demo');for(const ch of 'maria@studio.dev'){if(!auto)return;inp.value+=ch;await sl(70)}await sl(500);if(!auto)break;await submit();await sl(2600)}}
if(!RM)demo();
</script>
```
