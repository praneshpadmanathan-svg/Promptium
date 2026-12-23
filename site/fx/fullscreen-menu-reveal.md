# Fullscreen Menu Reveal (Buttons & Hover)

> A Menu toggle wipes a navy panel down over the page, serif links rising out of masks one after another while the toggle morphs into a close cross.

Source: https://promptium-jet.vercel.app/fx/fullscreen-menu-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#fullscreen-menu-reveal · Library: https://promptium-jet.vercel.app

Tags: menu, navigation, clip-path, stagger

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `clip-path .9s`: panel wipe timing
- `.07s`: stagger between links
- `2900 (ms)`: auto-demo toggle interval

## Code

```html
<header class="hb"><span class="lg">Maison</span><button class="tg" id="tg" aria-expanded="false"><i></i><i></i><span>Menu</span></button></header><main class="hero"><small>Autumn 2026</small><h1>Quiet<br><em>splendour</em></h1></main><nav class="mn"><ul><li style="--i:0"><a href="#"><small>01</small><span>Collections</span></a></li><li style="--i:1"><a href="#"><small>02</small><span>High Jewellery</span></a></li><li style="--i:2"><a href="#"><small>03</small><span>Watchmaking</span></a></li><li style="--i:3"><a href="#"><small>04</small><span>The Maison</span></a></li><li style="--i:4"><a href="#"><small>05</small><span>Boutiques</span></a></li></ul><aside><p>By appointment</p><p>Monday to Saturday</p></aside></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.hb{position:fixed;left:0;right:0;top:0;display:flex;justify-content:space-between;align-items:center;padding:22px 5vw;z-index:6;mix-blend-mode:difference;color:#f3eee4}.lg{font:400 18px Georgia,serif;letter-spacing:.2em;text-transform:uppercase}.tg{display:flex;align-items:center;gap:12px;background:none;border:0;color:inherit;cursor:pointer;font:500 11px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:8px 0;position:relative}.tg i{position:absolute;left:-30px;width:20px;height:1px;background:currentColor;transition:transform .6s cubic-bezier(.77,0,.18,1)}.tg i:nth-child(1){transform:translateY(-4px)}.tg i:nth-child(2){transform:translateY(4px)}.open .tg i:nth-child(1){transform:rotate(45deg)}.open .tg i:nth-child(2){transform:rotate(-45deg)}.hero{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;background:radial-gradient(circle at 50% 40%,#fbf3e2,#e3cfa6);color:#2a2016}.hero small{font-size:11px;letter-spacing:.4em;text-transform:uppercase}.hero h1{margin:0;font:400 12vmin/1 Georgia,serif}.mn{position:fixed;inset:0;z-index:5;background:#0c1424;color:#f3eee4;clip-path:inset(0 0 100% 0);transition:clip-path .9s cubic-bezier(.77,0,.18,1) .25s;display:grid;align-content:center;padding:0 10vw}.open .mn{clip-path:inset(0);transition-delay:0s}.mn ul{list-style:none;margin:0;padding:0}.mn li{overflow:hidden}.mn a{display:flex;align-items:baseline;gap:16px;color:inherit;text-decoration:none;padding:.6vh 0;transform:translateY(110%);transition:transform .6s cubic-bezier(.7,0,.84,0),color .4s;transition-delay:calc(var(--i)*.03s)}.open .mn a{transform:none;transition:transform .9s cubic-bezier(.2,.8,.2,1),color .4s;transition-delay:calc(.35s + var(--i)*.07s)}.mn a span{font:400 clamp(30px,8vmin,72px)/1.05 Georgia,serif}.mn a small{font:500 10px system-ui;letter-spacing:.2em;color:#c9a96e}.mn a:hover{color:#e2c58f}.mn aside{position:absolute;right:6vw;bottom:6vh;text-align:right;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#8d867a;opacity:0;transition:opacity .4s}.open .mn aside{opacity:1;transition-delay:.9s}.mn aside p{margin:4px 0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const tg=document.getElementById('tg');function tgl(){const o=document.body.classList.toggle('open');tg.setAttribute('aria-expanded',o)}const au=setInterval(tgl,2900);
tg.addEventListener('click',()=>{clearInterval(au);tgl()});addEventListener('pointermove',()=>clearInterval(au),{once:true});
</script>
```
