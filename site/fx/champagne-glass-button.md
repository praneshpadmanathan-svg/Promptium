# Champagne Glass (Buttons & Hover)

> A frosted glass pill that fills with pale champagne on hover, a bright meniscus at the surface and fine bubbles streaming up through the label.

Source: https://promptium-jet.vercel.app/fx/champagne-glass-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#champagne-glass-button · Library: https://promptium-jet.vercel.app

Tags: css, hover, button, glass, bubbles

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `bubble count`: the <b> elements; size, speed and position per bubble
- `liquid gradient`: #f6e3b4 to #d9b877
- `height transition`: pour speed

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">
<div class="bg"></div><button class="fx"><i class="lq"></i><b style="--x:76%;--s:6.3px;--t:2.38s;--d:-0.78s"></b><b style="--x:6%;--s:5.7px;--t:2.35s;--d:-2.28s"></b><b style="--x:39%;--s:6.1px;--t:2.04s;--d:-2.41s"></b><b style="--x:70%;--s:4.7px;--t:2.46s;--d:-2.05s"></b><b style="--x:23%;--s:5.2px;--t:2.89s;--d:-0.80s"></b><b style="--x:77%;--s:5.7px;--t:2.95s;--d:-1.01s"></b><b style="--x:14%;--s:6.2px;--t:2.89s;--d:-1.34s"></b><b style="--x:14%;--s:3.8px;--t:2.62s;--d:-0.87s"></b><b style="--x:90%;--s:5.4px;--t:1.92s;--d:-1.97s"></b><b style="--x:38%;--s:6.7px;--t:3.06s;--d:-1.54s"></b><b style="--x:63%;--s:5.8px;--t:2.89s;--d:-2.93s"></b><b style="--x:9%;--s:4.4px;--t:2.56s;--d:-0.91s"></b><b style="--x:58%;--s:3.4px;--t:3.01s;--d:-1.58s"></b><b style="--x:16%;--s:5.7px;--t:2.10s;--d:-0.59s"></b><span>Raise a glass</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.fx{font:600 17px/1 -apple-system,BlinkMacSystemFont,system-ui,sans-serif;padding:16px 30px;border-radius:980px;border:0;cursor:pointer;position:relative}.bg{position:fixed;inset:0;background:radial-gradient(50% 60% at 50% 50%,#3a2a14,#120f0b 70%)}
.fx{font:italic 500 25px/1 'Cormorant Garamond',serif;letter-spacing:.02em;padding:20px 48px;color:#f7ecd2;background:linear-gradient(180deg,#ffffff1c,#ffffff06);box-shadow:inset 0 0 0 1px #f3dfae55,inset 0 12px 18px -12px #ffffff50,0 14px 30px #0007;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);overflow:hidden;transition:color .6s .2s,box-shadow .6s}
.fx .lq{position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(#f6e3b4cc,#d9b877e6);transition:height 1s cubic-bezier(.2,.8,.2,1)}
.fx .lq::before{content:'';position:absolute;left:0;right:0;top:0;height:2px;background:#fff6dccc}
.fx b{position:absolute;bottom:-8px;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;box-shadow:inset 0 0 0 1px #fff7e0dd;background:#fff7e044;opacity:0;transition:opacity .4s;animation:bu var(--t) linear infinite var(--d)}
.fx span{position:relative}
.fx:hover .lq,.fx.demo .lq{height:100%}
.fx:hover b,.fx.demo b{opacity:1}
.fx:hover,.fx.demo{color:#2a1d0a;box-shadow:inset 0 0 0 1px #f3dfae99,inset 0 12px 18px -12px #ffffff80,0 14px 40px #d9b87744}
@keyframes bu{to{transform:translate(5px,-84px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>(()=>{const els=document.querySelectorAll('.fx');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1400);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})()</script>
```
