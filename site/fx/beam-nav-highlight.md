# Beam Nav Highlight (Buttons & Hover)

> A pill navigation bar where a soft glowing capsule glides under the hovered link, topped by a thin light beam that slides with it.

Source: https://promptium-jet.vercel.app/fx/beam-nav-highlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#beam-nav-highlight · Library: https://promptium-jet.vercel.app

Tags: nav, hover, glow, pill, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `NAV`: link labels
- `cubic-bezier(.3,1.2,.4,1)`: glide easing with a little overshoot
- `.hl::before`: the light beam on top

## Code

```html
<nav class="nv"><i class="hl"></i><a href="#">Product</a><a href="#">Solutions</a><a href="#">Pricing</a><a href="#">Docs</a><a href="#">Changelog</a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.nv{position:relative;display:flex;padding:6px;border-radius:99px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 20px 50px #0007}.nv a{position:relative;z-index:1;padding:10px 16px;font:500 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#9a9ab0;text-decoration:none;transition:color .3s}.nv a.on{color:#fff}.hl{position:absolute;top:6px;bottom:6px;left:0;width:0;border-radius:99px;background:linear-gradient(#ffffff14,#ffffff08);box-shadow:inset 0 0 0 1px #ffffff1a;transition:transform .45s cubic-bezier(.3,1.2,.4,1),width .45s cubic-bezier(.3,1.2,.4,1),opacity .3s;opacity:0}.hl::before{content:'';position:absolute;left:20%;right:20%;top:-7px;height:1px;background:linear-gradient(90deg,transparent,#c7d2fe,transparent);box-shadow:0 0 12px 1px #818cf8}.hl::after{content:'';position:absolute;left:10%;right:10%;top:-6px;height:22px;background:radial-gradient(ellipse at 50% 0,#818cf855,transparent 70%);filter:blur(4px)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const nv=document.querySelector('.nv'),hl=nv.querySelector('.hl'),A=[...nv.querySelectorAll('a')];let it;
function go(a){A.forEach(b=>b.classList.toggle('on',b===a));if(!a){hl.style.opacity=0;return}hl.style.opacity=1;hl.style.width=a.offsetWidth+'px';hl.style.transform=`translateX(${a.offsetLeft}px)`}
A.forEach(a=>a.addEventListener('pointerenter',()=>{clearInterval(it);go(a)}));nv.addEventListener('pointerleave',()=>go(null));let k=0;go(A[0]);if(!RM)it=setInterval(()=>{k=(k+1)%A.length;go(A[k])},1200);
</script>
```
