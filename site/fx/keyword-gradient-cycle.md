# Keyword Gradient Cycle (Text)

> A product headline swaps its key word every few seconds, the new word rising out of a blur in a flowing gradient while its slot resizes smoothly.

Source: https://promptium-jet.vercel.app/fx/keyword-gradient-cycle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#keyword-gradient-cycle · Library: https://promptium-jet.vercel.app

Tags: text, headline, gradient, rotate, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `W`: the rotating key words
- `2600 (ms)`: time each word stays
- `linear-gradient`: keyword gradient colours

## Code

```html
<div class="w"><small>Developer platform</small><h1>Ship <span class="kw"><b class="in">faster</b></span><br>with every commit.</h1><i class="ul"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center;padding:0 5vw}.w small{display:inline-block;font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#a5b4fc;padding:6px 12px;border-radius:99px;box-shadow:inset 0 0 0 1px #a5b4fc44;margin-bottom:22px}h1{margin:0;font-size:clamp(32px,9vmin,92px);line-height:1.02;letter-spacing:-.055em;font-weight:700}.kw{display:inline-grid;vertical-align:baseline;justify-items:start;clip-path:inset(0 -.3em -.28em -.1em);transition:width .55s cubic-bezier(.6,0,.2,1);text-align:left}.kw b{grid-area:1/1;white-space:nowrap;padding-right:.06em;background:linear-gradient(90deg,#818cf8,#22d3ee,#f472b6,#818cf8) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:fl 6s linear infinite;transition:transform .6s cubic-bezier(.2,.8,.2,1),opacity .5s,filter .5s}.kw b.out{transform:translateY(-70%);opacity:0;filter:blur(8px)}.kw b.pre{transform:translateY(70%);opacity:0;filter:blur(8px);transition:none}.ul{display:block;width:min(40vw,240px);height:2px;margin:28px auto 0;border-radius:2px;background:linear-gradient(90deg,transparent,#818cf8,#22d3ee,transparent) 0 0/200% 100%;animation:fl 3s linear infinite}@keyframes fl{to{background-position:-300% 0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const W=['faster','safer','together','globally','with confidence'],kw=document.querySelector('.kw');let k=0;
function wid(t){const s=document.createElement('b');s.textContent=t;s.style.cssText='position:absolute;visibility:hidden';kw.appendChild(s);const v=s.offsetWidth;s.remove();return v}
kw.style.width=wid(W[0])+'px';
function next(){k=(k+1)%W.length;const old=kw.querySelector('b.in'),nb=document.createElement('b');nb.className='pre';nb.textContent=W[k];kw.appendChild(nb);kw.style.width=wid(W[k])+'px';
 old.classList.remove('in');old.classList.add('out');setTimeout(()=>old.remove(),650);requestAnimationFrame(()=>requestAnimationFrame(()=>{nb.className='in'}))}
if(!RM)setInterval(next,2600);addEventListener('resize',()=>kw.style.width=wid(W[k])+'px');
</script>
```
