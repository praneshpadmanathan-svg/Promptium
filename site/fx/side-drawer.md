# Side Drawer (Buttons & Hover)

> A navigation drawer that glides in from the left with its links cascading after it, dimming the app behind.

Source: https://promptium-jet.vercel.app/fx/side-drawer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#side-drawer · Library: https://promptium-jet.vercel.app

Tags: css, drawer, navigation, menu

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `width:min(62%,240px)`: drawer width
- `transition-delay per link`: cascade timing
- `cubic-bezier(.32,.72,0,1)`: slide curve

## Code

```html
<div class="app"><header><button class="hb" aria-label="Menu"><i></i><i></i><i></i></button><b></b></header><div class="ct"><i></i><i></i><i class="s"></i></div><div class="bd"></div><nav class="dr"><h5>Menu</h5><a href="#">Home</a><a href="#">Library</a><a href="#">Favorites</a><a href="#">Settings</a></nav></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e8e8ed;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.app{position:relative;width:min(92vw,520px);height:min(82vh,320px);border-radius:20px;background:#fff;overflow:hidden;box-shadow:0 20px 50px #0000001f}
header{display:flex;align-items:center;gap:14px;padding:14px 16px;border-bottom:1px solid #f0f0f2}
.hb{all:unset;cursor:pointer;display:grid;gap:4px;padding:8px;border-radius:8px;transition:background .2s}.hb:hover{background:#f2f2f7}.hb i{display:block;width:18px;height:2px;border-radius:1px;background:#1d1d1f}
header b{width:90px;height:10px;border-radius:5px;background:#e3e3e8}
.ct{display:grid;gap:10px;padding:18px 16px}.ct i{height:60px;border-radius:12px;background:#f2f2f7}.ct i.s{height:12px;width:50%}
.bd{position:absolute;inset:0;background:#0000;transition:background .4s;pointer-events:none}.open .bd{background:#0000002e;pointer-events:auto}
.dr{position:absolute;top:0;bottom:0;left:0;width:min(62%,240px);padding:20px 12px;box-sizing:border-box;background:#fff;box-shadow:10px 0 40px #00000026;transform:translateX(-105%);transition:transform .5s cubic-bezier(.32,.72,0,1)}
.open .dr{transform:none}.dr h5{margin:0 10px 10px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#86868b}
.dr a{display:block;padding:10px;border-radius:10px;color:#1d1d1f;text-decoration:none;font-size:16px;font-weight:500;opacity:0;transform:translateX(-14px);transition:opacity .3s,transform .45s cubic-bezier(.2,.8,.2,1),background .2s}
.open .dr a{opacity:1;transform:none}.open .dr a:nth-of-type(2){transition-delay:.05s,.05s,0s}.open .dr a:nth-of-type(3){transition-delay:.1s,.1s,0s}.open .dr a:nth-of-type(4){transition-delay:.15s,.15s,0s}
.dr a:hover{background:#f2f2f7}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const app=document.querySelector('.app'),set=v=>app.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},1800);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
document.querySelector('.hb').addEventListener('click',()=>set(true));document.querySelector('.bd').addEventListener('click',()=>set(false));document.querySelectorAll('.dr a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();set(false)}));
</script>
```
