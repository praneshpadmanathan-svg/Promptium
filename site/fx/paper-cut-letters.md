# Paper Cut Letters (Text)

> A chunky word built from five layers of cut coloured paper, each casting its own soft shadow, the stack shifting in parallax as the pointer moves like a handmade diorama.

Source: https://promptium-jet.vercel.app/fx/paper-cut-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#paper-cut-letters · Library: https://promptium-jet.vercel.app

Tags: text, paper, parallax, layered, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--c per layer`: paper colours, front to back
- `*9 (px)`: maximum offset between layers
- `drop-shadow`: shadow under each paper layer

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@700&family=Karla:wght@500&display=swap" rel="stylesheet">

<div class="w"><div class="st" id="st"><span style="--k:4;--c:#7b2f2a" aria-hidden="true">Folklore</span><span style="--k:3;--c:#c6573f" aria-hidden="true">Folklore</span><span style="--k:2;--c:#e98d6b" aria-hidden="true">Folklore</span><span style="--k:1;--c:#f2b8a0" aria-hidden="true">Folklore</span><span style="--k:0;--c:#f7efe3" aria-hidden="false">Folklore</span></div><p>A paper theatre for small stories</p></div><i class="grain" aria-hidden="true"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5e9d6;color:#7b2f2a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center}
.st{position:relative;display:grid;font:700 17vmin/1 'Fredoka',sans-serif;letter-spacing:-.01em}
.st span{grid-area:1/1;color:var(--c);transform:translate(calc(var(--k)*var(--ox,4px)),calc(var(--k)*var(--oy,5px)));filter:drop-shadow(0 2px 3px #4a1e1440);transition:transform .5s cubic-bezier(.2,.8,.2,1)}
p{margin:5vmin 0 0;font:500 1.9vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#7b2f2a}.grain{position:fixed;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27240%27%20height%3D%27240%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.8%27%20numOctaves%3D%273%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.32;mix-blend-mode:multiply}.grain::after{content:'';position:absolute;inset:0;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27400%27%20height%3D%27400%27%3E%3Cfilter%20id%3D%27f%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.012%20.09%27%20numOctaves%3D%273%27%20seed%3D%274%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20type%3D%27saturate%27%20values%3D%270%27/%3E%3C/filter%3E%3Crect%20width%3D%27100%25%27%20height%3D%27100%25%27%20filter%3D%27url%28%23f%29%27/%3E%3C/svg%3E");opacity:.35;mix-blend-mode:multiply}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const st=document.getElementById('st');let auto=true;function mv(a,b){st.style.setProperty('--ox',(a*9).toFixed(2)+'px');st.style.setProperty('--oy',(b*9).toFixed(2)+'px')}
addEventListener('pointermove',e=>{auto=false;mv((e.clientX/innerWidth-.5)*2,(e.clientY/innerHeight-.5)*2)});mv(.45,.55);
if(!RM)(function l(t){if(auto){mv(Math.sin(t/1700)*.7,.45+Math.cos(t/2300)*.4);requestAnimationFrame(l)}})(0);
</script>
```
