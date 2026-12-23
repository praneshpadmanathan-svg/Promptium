# Isometric Bars (3D)

> An isometric 3D bar chart whose columns rise and fall to new values in a smooth staggered wave.

Source: https://promptium-jet.vercel.app/fx/isometric-bars.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#isometric-bars · Library: https://promptium-jet.vercel.app

Tags: css, 3d, chart, isometric

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--h`: bar height (set it from your data)
- `--c`: hue per bar
- `rotateX(60deg) rotateZ(-45deg)`: the isometric camera

## Code

```html
<div class="sc"><div class="pl"><div class="bar" style="--i:0;--c:212"><i class="t"></i><i class="a"></i><i class="b"></i></div><div class="bar" style="--i:1;--c:222"><i class="t"></i><i class="a"></i><i class="b"></i></div><div class="bar" style="--i:2;--c:232"><i class="t"></i><i class="a"></i><i class="b"></i></div><div class="bar" style="--i:3;--c:242"><i class="t"></i><i class="a"></i><i class="b"></i></div><div class="bar" style="--i:4;--c:252"><i class="t"></i><i class="a"></i><i class="b"></i></div><div class="bar" style="--i:5;--c:262"><i class="t"></i><i class="a"></i><i class="b"></i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --h{syntax:'<length>';inherits:true;initial-value:20px}
.sc{display:grid;place-items:center;width:420px;height:340px;transform:scale(var(--k,1))}
.pl{position:relative;width:300px;height:40px;margin-top:120px;transform:rotateX(60deg) rotateZ(-45deg);transform-style:preserve-3d}
.pl::before{content:'';position:absolute;inset:-22px;border-radius:12px;background:#ffffff08;box-shadow:inset 0 0 0 1px #ffffff14}
.bar{position:absolute;top:0;left:calc(var(--i)*52px);width:40px;height:40px;transform-style:preserve-3d;--h:20px;transition:--h 1.1s cubic-bezier(.2,.9,.2,1);transition-delay:calc(var(--i)*70ms)}
.bar>i{position:absolute;display:block}
.t{inset:0;transform:translateZ(var(--h));background:hsl(var(--c) 95% 72%)}
.a{left:0;top:100%;width:100%;height:var(--h);transform-origin:top;transform:rotateX(90deg);background:hsl(var(--c) 80% 54%)}
.b{left:0;top:0;width:var(--h);height:100%;transform-origin:left;transform:rotateY(-90deg);background:hsl(var(--c) 75% 40%)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/420,innerHeight/340));addEventListener('resize',fit);fit();const bs=[...document.querySelectorAll('.bar')];function roll(){bs.forEach(b=>b.style.setProperty('--h',(30+Math.random()*130|0)+'px'))}setTimeout(roll,100);setInterval(roll,2300);
</script>
```
