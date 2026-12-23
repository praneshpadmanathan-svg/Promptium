# Code Rain (Backgrounds)

> Columns of falling glyphs with bright leading characters and long fading tails.

Source: https://promptium-jet.vercel.app/fx/code-rain.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#code-rain · Library: https://promptium-jet.vercel.app

Tags: canvas, text, cyber, loop

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SIZE`: glyph size in px
- `GLYPHS`: characters used
- `COLOR`: rain color

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#000}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let w,h,cols,drops;
const SIZE=16,GLYPHS='アカサタナハマヤラワ0123456789ABCDEF',COLOR='0,255,170';
function size(){w=c.width=innerWidth*d;h=c.height=innerHeight*d;cols=Math.ceil(w/(SIZE*d));drops=Array.from({length:cols},()=>Math.random()*-50)}
addEventListener('resize',size);size();
let last=0;(function loop(t){if(t-last>45){last=t;x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,0,w,h);x.font=`${SIZE*d}px ui-monospace,monospace`;
 for(let i=0;i<cols;i++){const ch=GLYPHS[Math.random()*GLYPHS.length|0],y=drops[i]*SIZE*d;
  x.fillStyle='#e8fff6';x.fillText(ch,i*SIZE*d,y);x.fillStyle=`rgba(${COLOR},.9)`;x.fillText(GLYPHS[Math.random()*GLYPHS.length|0],i*SIZE*d,y-SIZE*d);
  if(y>h&&Math.random()>.975)drops[i]=0;drops[i]++}}
 requestAnimationFrame(loop)})(0);
</script>
```
