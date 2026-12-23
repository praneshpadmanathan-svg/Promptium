# Chapter Index (Text)

> A large Bodoni Roman numeral rolls to the next chapter while the italic chapter title and its note blur across, with a hairline timing each chapter.

Source: https://promptium-jet.vercel.app/fx/chapter-index.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chapter-index · Library: https://promptium-jet.vercel.app

Tags: text, numerals, editorial, js, slider

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `C`: chapter titles and notes
- `numerals`: one <b> per chapter plus a copy of the first
- `D`: 3600 ms per chapter

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400&family=Cormorant+Garamond:ital,wght@1,400&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="ci"><div class="num"><div class="rl" id="rl"><b>I</b><b>II</b><b>III</b><b>IV</b><b>I</b></div></div><div class="tx"><small>Chapter</small><div id="tb"><h2>The Workshop</h2><p>Where each piece begins: a bench, a lamp and a patient pair of hands.</p></div><i class="bar"><i id="pg"></i></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0c0b0a;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ci{display:flex;align-items:center;gap:6vmin}
.num{height:1em;overflow:hidden;font:400 26vmin/1 'Bodoni Moda',serif;color:#e9dcc2}
.rl{transition:transform .9s cubic-bezier(.76,0,.24,1)}
.rl b{display:block;height:1em;min-width:1.7em;text-align:right;font-weight:400}
.tx{width:min(44vmin,40vw);display:grid;gap:1.6vmin}
small{font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.42em;text-transform:uppercase;color:#c9a96e}
#tb{transition:opacity .5s,filter .5s,transform .5s cubic-bezier(.2,.8,.2,1)}
#tb.out{opacity:0;filter:blur(6px);transform:translateY(8px)}
h2{margin:0;font:italic 400 6.4vmin/1.05 'Cormorant Garamond',serif;color:#f2ede4}
p{margin:1.4vmin 0 0;font:400 2vmin/1.6 'Jost',sans-serif;color:#9d9384}
.bar{display:block;height:1px;background:#ffffff1f;margin-top:1vmin}
#pg{display:block;height:100%;background:#c9a96e;transform-origin:left;transform:scaleX(0)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const C=[["The Workshop", "Where each piece begins: a bench, a lamp and a patient pair of hands."], ["The Material", "Gold, steel and enamel, chosen for how they age rather than how they shine."], ["The Hand", "Every edge is finished by eye, then checked again in the morning light."], ["The Hour", "At last the movement is wound and left to keep time on its own."]];
const rl=document.getElementById('rl'),tb=document.getElementById('tb'),pg=document.getElementById('pg'),D=3600;let k=0;
function bar(){pg.style.transition='none';pg.style.transform='scaleX(0)';void pg.offsetWidth;pg.style.transition=`transform ${D}ms linear`;pg.style.transform='scaleX(1)'}
function next(){k++;rl.style.transition='';rl.style.transform=`translateY(${-k}em)`;tb.classList.add('out');
 setTimeout(()=>{const c=C[k%C.length];tb.querySelector('h2').textContent=c[0];tb.querySelector('p').textContent=c[1];tb.classList.remove('out')},500);
 if(k===C.length)setTimeout(()=>{rl.style.transition='none';rl.style.transform='none';k=0;void rl.offsetWidth},950);bar()}
if(!RM){bar();setInterval(next,D)}
</script>
```
