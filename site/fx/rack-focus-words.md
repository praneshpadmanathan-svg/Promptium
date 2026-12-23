# Rack Focus Words (Text)

> Like a camera pulling focus, a sharp plane drifts back and forth through an italic sentence while a rangefinder scale tracks it.

Source: https://promptium-jet.vercel.app/fx/rack-focus-words.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rack-focus-words · Library: https://promptium-jet.vercel.app

Tags: text, blur, serif, js, cinematic

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `sentence`: text of the <h1>
- `d*d*1.1`: how quickly words fall out of focus
- `t/1700`: speed of the focus pull

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="r"><h1 id="h">Every detail rewards a second, slower look.</h1><div class="sc"><span>0.3</span><span>0.5</span><span>1</span><span>2</span><span>5</span><span>&infin;</span><i id="m"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0a0a0b;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.r{display:grid;justify-items:center;gap:6vmin}
h1{margin:0 6vw;max-width:15em;text-align:center;font:italic 400 7.2vmin/1.18 'Playfair Display',serif;color:#f2ede4}
h1 .w{display:inline-block;will-change:filter}
.sc{position:relative;display:flex;justify-content:space-between;width:min(56vmin,80vw);padding-top:1.4vmin;border-top:1px solid #ffffff26;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.12em;color:#8a8070}
.sc i{position:absolute;top:-.8vmin;left:50%;width:1px;height:1.6vmin;background:#c9a96e;box-shadow:0 0 8px #c9a96e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const h=document.getElementById('h'),m=document.getElementById('m');
const W=h.textContent.trim().split(/\s+/);h.innerHTML=W.map(w=>`<span class="w">${w}</span>`).join(' ');
const S=[...h.querySelectorAll('.w')],N=S.length;
function f(t){const p=Math.sin(t/1700)*.5+.5,c=p*(N-1);
 S.forEach((s,i)=>{const d=Math.abs(i-c);s.style.filter=`blur(${Math.min(7,d*d*1.1).toFixed(2)}px)`;s.style.opacity=(1-Math.min(.62,d*.18)).toFixed(3)});
 m.style.left=(p*100).toFixed(2)+'%';requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);
</script>
```
