# Caption Highlight (Text)

> Words light up one at a time under a sliding pill, like live captions following speech.

Source: https://promptium-jet.vercel.app/fx/caption-highlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#caption-highlight · Library: https://promptium-jet.vercel.app

Tags: text, captions, js, highlight

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text`: the paragraph in #p
- `430 ms`: time per word
- `pill color`: #0a84ff

## Code

```html
<p id="p">Small steps, taken every day, add up to something you can be proud of.</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
p{position:relative;margin:0 9vw;font-size:6.4vmin;font-weight:700;letter-spacing:-.02em;line-height:1.45;text-align:center;color:#636366}p .w{position:relative;z-index:1;transition:color .35s}p .w.done{color:#f5f5f7}p .w.on{color:#fff}p .pill{position:absolute;z-index:0;left:0;top:0;width:0;border-radius:.3em;background:#0a84ff;transition:transform .42s cubic-bezier(.22,1,.36,1),width .42s cubic-bezier(.22,1,.36,1),height .42s cubic-bezier(.22,1,.36,1),opacity .3s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const p=document.getElementById('p');p.innerHTML=p.textContent.split(' ').map(w=>`<span class="w">${w}</span>`).join(' ')+'<i class="pill"></i>';
const W=[...p.querySelectorAll('.w')],pill=p.querySelector('.pill');let k=0;
function show(){W.forEach((w,i)=>{w.classList.toggle('on',i===k);w.classList.toggle('done',i<k)});const w=W[k],pad=.16*parseFloat(getComputedStyle(p).fontSize);
 pill.style.width=w.offsetWidth+pad*2+'px';pill.style.height=w.offsetHeight+'px';pill.style.transform=`translate(${w.offsetLeft-pad}px,${w.offsetTop}px)`}
function step(){show();if(k<W.length-1){k++;setTimeout(step,430)}else setTimeout(()=>{pill.style.opacity=0;W.forEach(w=>w.classList.remove('on','done'));setTimeout(()=>{k=0;pill.style.opacity=1;step()},700)},1400)}
if(RM)W.forEach(w=>w.classList.add('done'));else{step();addEventListener('resize',show)}
</script>
```
