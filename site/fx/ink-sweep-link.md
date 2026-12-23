# Ink Sweep Link (Buttons & Hover)

> Inline links whose text color sweeps left to right like wet ink as a matching underline draws beneath.

Source: https://promptium-jet.vercel.app/fx/ink-sweep-link.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-sweep-link · Library: https://promptium-jet.vercel.app

Tags: css, link, hover, text

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#0071e3`: sweep and underline color
- `200% background`: the two-tone gradient that slides
- `transition`: sweep timing

## Code

```html
<p>Read the <a class="lk" href="#">field notes</a>, browse the <a class="lk" href="#">full archive</a>, or just say <a class="lk" href="#">hello</a>.</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
p{margin:0;max-width:min(86vw,560px);font-size:clamp(20px,3.4vw,30px);font-weight:600;letter-spacing:-.02em;line-height:1.4;text-align:center;color:#1d1d1f}
.lk{position:relative;text-decoration:none;background:linear-gradient(90deg,#0071e3 0 50%,#1d1d1f 50% 100%) 100% 0/200% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;box-shadow:inset 0 -2px 0 #e3e3e8;transition:background-position .6s cubic-bezier(.7,0,.2,1)}
.lk::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2px;background:#0071e3;transform:scaleX(0);transform-origin:left;transition:transform .6s cubic-bezier(.7,0,.2,1)}
.lk:hover,.lk:focus-visible,.lk.demo{background-position:0 0}.lk:hover::after,.lk:focus-visible::after,.lk.demo::after{transform:scaleX(1)}.lk:focus-visible{outline:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const L=[...document.querySelectorAll('.lk')];let k=0;const it=setInterval(()=>{L.forEach((l,i)=>l.classList.toggle('demo',i===k%L.length));k++},1200);
addEventListener('pointermove',()=>{clearInterval(it);L.forEach(l=>l.classList.remove('demo'))},{once:true});
</script>
```
