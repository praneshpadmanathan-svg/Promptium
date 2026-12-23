# Pressable Card (Buttons & Hover)

> A content card that lifts on hover and physically sinks with a tighter shadow when pressed.

Source: https://promptium-jet.vercel.app/fx/pressable-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pressable-card · Library: https://promptium-jet.vercel.app

Tags: css, card, press, hover

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `translateY(-4px)`: hover lift
- `scale(.97)`: press depth
- `shadows`: resting, lifted and pressed elevations

## Code

```html
<a class="cd" href="#"><div class="im"></div><div class="bd"><h4>Weekend sketchbook</h4><p>12 min read</p></div></a>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cd{display:block;width:min(78vw,280px);border-radius:20px;background:#fff;color:#1d1d1f;text-decoration:none;overflow:hidden;box-shadow:0 1px 2px #0000000f,0 6px 20px #00000012;transition:transform .45s cubic-bezier(.2,.8,.2,1),box-shadow .45s cubic-bezier(.2,.8,.2,1)}
.cd .im{height:min(150px,34vh);background:linear-gradient(135deg,#64d2ff,#5e5ce6);transition:transform .7s cubic-bezier(.2,.8,.2,1)}
.cd .bd{position:relative;background:#fff;padding:16px 18px 18px}.cd h4{margin:0;font-size:17px}.cd p{margin:4px 0 0;color:#86868b;font-size:14px}
.cd:hover,.cd.hv{transform:translateY(-4px);box-shadow:0 2px 4px #0000000f,0 18px 40px #0000001f}.cd:hover .im,.cd.hv .im{transform:scale(1.05)}
.cd:active,.cd.pr{transform:scale(.97);box-shadow:0 1px 2px #0000000f,0 4px 12px #00000012;transition-duration:.15s}
.cd:focus-visible{outline:2px solid #0071e3;outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const c=document.querySelector('.cd');let auto=true;addEventListener('pointermove',()=>{auto=false;c.classList.remove('hv','pr')},{once:true});c.addEventListener('click',e=>e.preventDefault());
const seq=[['hv',900],['hv pr',220],['hv',700],['',900]];let k=0;(function step(){if(!auto)return;const [s,ms]=seq[k++%seq.length];c.className='cd '+s;setTimeout(step,ms)})();
</script>
```
