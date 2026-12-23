# Task Strike (Buttons & Hover)

> A to-do list where checking an item springs its circle green, draws the tick and strikes a line through the text.

Source: https://promptium-jet.vercel.app/fx/task-strike.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#task-strike · Library: https://promptium-jet.vercel.app

Tags: css, checkbox, list, todo

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#34c759`: done color
- `span::after`: strike line weight and position
- `stroke-dasharray`: tick draw length

## Code

```html
<ul class="tl"><li><button class="cb" aria-label="Mark done"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4L18 8"/></svg></button><span>Review the draft</span></li><li><button class="cb" aria-label="Mark done"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4L18 8"/></svg></button><span>Reply to comments</span></li><li><button class="cb" aria-label="Mark done"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4L18 8"/></svg></button><span>Book a meeting room</span></li><li><button class="cb" aria-label="Mark done"><svg viewBox="0 0 24 24"><path d="M6 12.5l4 4L18 8"/></svg></button><span>Water the plants</span></li></ul>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tl{list-style:none;margin:0;padding:6px 18px;width:min(86vw,360px);border-radius:18px;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.tl li{display:flex;align-items:center;gap:14px;padding:12px 0;font-size:16px}.tl li+li{border-top:1px solid #f0f0f2}
.cb{all:unset;cursor:pointer;flex:none;width:24px;height:24px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #c7c7cc;display:grid;place-items:center;transition:background .3s,box-shadow .3s}.cb:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.cb svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:20;stroke-dashoffset:20;transition:stroke-dashoffset .35s .1s cubic-bezier(.2,.8,.2,1)}
.tl span{position:relative;transition:color .4s}.tl span::after{content:'';position:absolute;left:-2px;right:-2px;top:54%;height:1.5px;background:currentColor;transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.7,0,.2,1)}
.done .cb{background:#34c759;box-shadow:none;animation:pp .45s cubic-bezier(.2,1.6,.4,1)}@keyframes pp{50%{transform:scale(1.18)}}
.done .cb svg{stroke-dashoffset:0}.done span{color:#aeaeb2}.done span::after{transform:scaleX(1)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const li=[...document.querySelectorAll('.tl li')];li.forEach(l=>l.querySelector('.cb').addEventListener('click',()=>l.classList.toggle('done')));
let k=0;const it=setInterval(()=>{if(k<li.length)li[k].classList.add('done');else if(k===li.length+1)li.forEach(l=>l.classList.remove('done'));k=(k+1)%(li.length+3)},700);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
