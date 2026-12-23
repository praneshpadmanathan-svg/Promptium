# Braille Wave (Loaders)

> A line of braille characters forms a rolling sine wave of dots in a monospace status line, a text-only loader that fits anywhere a terminal does.

Source: https://promptium-jet.vercel.app/fx/braille-wave.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#braille-wave · Library: https://promptium-jet.vercel.app

Tags: loader, text, braille, terminal, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `W`: number of braille cells
- `.45 / .006`: wave length and speed
- `linear-gradient`: wave colours

## Code

```html
<div class="bw"><b></b><span>Indexing repository</span><em>0 files</em></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bw{display:flex;align-items:center;gap:14px;padding:14px 18px;border-radius:12px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff14;font:500 clamp(13px,2.2vmin,16px) ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.bw b{font-weight:400;font-size:1.25em;letter-spacing:-.05em;background:linear-gradient(90deg,#818cf8,#22d3ee,#f472b6);-webkit-background-clip:text;background-clip:text;color:transparent;white-space:pre}.bw span{color:#d4d4de}.bw em{font-style:normal;color:#6b6b80;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const b=document.querySelector('.bw b'),em=document.querySelector('.bw em'),W=14;
const bit=[[0x01,0x08],[0x02,0x10],[0x04,0x20],[0x40,0x80]];
function frame(t){let s='';for(let i=0;i<W;i++){let c=0;for(let k=0;k<2;k++){const col=i*2+k,y=Math.round(1.5+1.5*Math.sin(col*.45-t*.006));c|=bit[y][k];if(Math.sin(col*.45-t*.006)>.7)c|=bit[Math.max(0,y-1)][k]}s+=String.fromCharCode(0x2800+c)}
 b.textContent=s;em.textContent=Math.floor(t/7).toLocaleString()+' files'}
if(RM)frame(4000);else(function l(t){frame(t);requestAnimationFrame(l)})(0);
</script>
```
