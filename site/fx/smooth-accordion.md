# Smooth Accordion (Buttons & Hover)

> An accordion whose panels open with a fluid height animation, a rotating chevron and softly rising text.

Source: https://promptium-jet.vercel.app/fx/smooth-accordion.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#smooth-accordion · Library: https://promptium-jet.vercel.app

Tags: css, accordion, ui, faq

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `grid-template-rows 0fr/1fr`: animates to the content's natural height
- `transition`: open timing
- `open() logic`: remove the reset line to allow several open panels

## Code

```html
<div class="ac"><div class="it"><button>What is included?<i></i></button><div class="pn"><div><p>Everything you need to get started, with room to grow when your project does.</p></div></div></div><div class="it"><button>Can I change plans later?<i></i></button><div class="pn"><div><p>Yes. Switch at any time and the difference is worked out for you.</p></div></div></div><div class="it"><button>Is there a free trial?<i></i></button><div class="pn"><div><p>Try every feature for two weeks. No card needed to begin.</p></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ac{width:min(86vw,420px);background:#fff;border-radius:18px;box-shadow:0 1px 2px #0000000d,0 8px 30px #0000000f;overflow:hidden}
.it+.it{border-top:1px solid #e8e8ed}
.it button{all:unset;box-sizing:border-box;width:100%;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 20px;font-size:16px;font-weight:600;color:#1d1d1f;cursor:pointer}
.it button:focus-visible{box-shadow:inset 0 0 0 2px #0071e3}
.it i{flex:none;width:9px;height:9px;border-right:2px solid #86868b;border-bottom:2px solid #86868b;transform:translateY(-3px) rotate(45deg);transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.it.open i{transform:translateY(2px) rotate(225deg)}
.pn{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.8,.2,1)}.pn>div{overflow:hidden}.it.open .pn{grid-template-rows:1fr}
.pn p{margin:0;padding:0 20px 18px;color:#6e6e73;font-size:15px;line-height:1.5;opacity:0;transform:translateY(-6px);transition:opacity .35s,transform .5s cubic-bezier(.2,.8,.2,1)}
.it.open .pn p{opacity:1;transform:none;transition-delay:.08s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const its=[...document.querySelectorAll('.it')];let k=0;
function open(i){const was=its[i].classList.contains('open');its.forEach(e=>e.classList.remove('open'));if(!was)its[i].classList.add('open')}
its.forEach((e,i)=>e.querySelector('button').addEventListener('click',()=>{clearInterval(it);open(i)}));open(0);
const it=setInterval(()=>{k=(k+1)%its.length;open(k)},1900);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
