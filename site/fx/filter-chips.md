# Filter Chips (Buttons & Hover)

> Filter chips that fill in when selected while a checkmark draws itself in beside the label.

Source: https://promptium-jet.vercel.app/fx/filter-chips.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#filter-chips · Library: https://promptium-jet.vercel.app

Tags: css, chips, filter, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `labels`: chip names in the HTML
- `svg stroke-dashoffset`: checkmark draw timing
- `.ch.on`: selected colors

## Code

```html
<div class="cs"><button class="ch" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>All</button><button class="ch on" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>Design</button><button class="ch" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>Code</button><button class="ch" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>Motion</button><button class="ch" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>Sound</button><button class="ch" aria-pressed="false"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg>Color</button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cs{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;max-width:min(90vw,460px)}
.ch{all:unset;cursor:pointer;display:inline-flex;align-items:center;padding:9px 16px;border-radius:999px;font-size:15px;font-weight:500;color:#1d1d1f;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;transition:background .3s,color .3s,box-shadow .3s,transform .15s}
.ch:hover{box-shadow:inset 0 0 0 1px #86868b}.ch:active{transform:scale(.95)}.ch:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.ch svg{width:0;height:14px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:12;stroke-dashoffset:12;transition:width .35s cubic-bezier(.2,.8,.2,1),margin .35s cubic-bezier(.2,.8,.2,1),stroke-dashoffset .3s .1s}
.ch.on{background:#1d1d1f;color:#fff;box-shadow:none}.ch.on svg{width:14px;margin-right:6px;stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const cs=[...document.querySelectorAll('.ch')];const sync=c=>c.setAttribute('aria-pressed',c.classList.contains('on'));cs.forEach(c=>{sync(c);c.addEventListener('click',()=>{c.classList.toggle('on');sync(c)})});
const seq=[3,0,4,1,2,3,5,0,4,2,5];let k=0;const it=setInterval(()=>{const c=cs[seq[k++%seq.length]];c.classList.toggle('on');sync(c)},900);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
