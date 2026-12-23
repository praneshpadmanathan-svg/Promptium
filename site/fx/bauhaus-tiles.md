# Bauhaus Tiles (Backgrounds)

> A grid of bold geometric tiles in muted colors, one turning at a time.

Source: https://promptium-jet.vercel.app/fx/bauhaus-tiles.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bauhaus-tiles · Library: https://promptium-jet.vercel.app

Tags: css, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<div id="g"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#f0ece2}#g{position:fixed;inset:0;display:grid}#g i{position:relative;overflow:hidden}#g i::after{content:'';position:absolute;inset:0;background:var(--b);transform:rotate(var(--r));transition:transform .9s cubic-bezier(.65,0,.35,1)}#g .q::after{border-radius:100% 0 0 0}#g .h::after{background:radial-gradient(circle at 50% 100%,var(--b) 49.5%,transparent 50%)}#g .t::after{clip-path:polygon(0 0,100% 0,0 100%)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const g=document.getElementById('g'),C=['#e4572e','#f3a712','#29335c','#a8c686','#f0ece2'];function build(){g.innerHTML='';const s=Math.max(60,Math.min(innerWidth,innerHeight)/5),cs=Math.ceil(innerWidth/s),rs=Math.ceil(innerHeight/s);g.style.gridTemplateColumns=`repeat(${cs},${s}px)`;g.style.gridAutoRows=s+'px';for(let i=0;i<cs*rs;i++){const t=document.createElement('i'),a=C[Math.random()*5|0];let b=C[Math.random()*5|0];if(b===a)b=C[(C.indexOf(a)+2)%5];t.style.background=a;t.style.setProperty('--b',b);t.dataset.r=(Math.random()*4|0)*90;t.style.setProperty('--r',t.dataset.r+'deg');t.className=['q','h','t'][Math.random()*3|0];g.appendChild(t)}}build();addEventListener('resize',build);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{const t=g.children[Math.random()*g.children.length|0];if(!t)return;t.dataset.r=+t.dataset.r+90;t.style.setProperty('--r',t.dataset.r+'deg')},650);
</script>
```
