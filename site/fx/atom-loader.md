# Atom (Loaders)

> Three electrons trace tilted elliptical orbits around a softly glowing nucleus.

Source: https://promptium-jet.vercel.app/fx/atom-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#atom-loader · Library: https://promptium-jet.vercel.app

Tags: loader, science, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `--c`: glow color
- `t/650`: orbit speed

## Code

```html
<div class="a"><b></b><i class="o" style="--r:0deg"></i><i class="o" style="--r:60deg"></i><i class="o" style="--r:120deg"></i><i class="e"></i><i class="e"></i><i class="e"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.a{--s:110px;--c:#64d2ff;position:relative;width:var(--s);height:var(--s)}.a b{position:absolute;left:50%;top:50%;width:12px;height:12px;margin:-6px;border-radius:50%;background:var(--c);box-shadow:0 0 18px var(--c);animation:n 2s cubic-bezier(.45,0,.55,1) infinite}.o{position:absolute;left:0;top:50%;width:100%;height:36%;margin-top:-18%;box-sizing:border-box;border:1.5px solid #ffffff2e;border-radius:50%;transform:rotate(var(--r))}.e{position:absolute;left:50%;top:50%;width:7px;height:7px;margin:-3.5px;border-radius:50%;background:#fff;box-shadow:0 0 10px var(--c)}@keyframes n{50%{transform:scale(1.25)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const A=document.querySelector('.a'),E=[...A.querySelectorAll('.e')];
function f(t){const R=A.offsetWidth/2-1,r=A.offsetWidth*.18-1;E.forEach((e,i)=>{const a=t/650*(1+i*.12)+i*2.1,th=i*Math.PI/3,x=Math.cos(a)*R,y=Math.sin(a)*r;
 e.style.transform=`translate(${(x*Math.cos(th)-y*Math.sin(th)).toFixed(2)}px,${(x*Math.sin(th)+y*Math.cos(th)).toFixed(2)}px)`});if(!RM)requestAnimationFrame(f)}
requestAnimationFrame(f);
</script>
```
