# Number Morph (Text)

> A large stat changes value with only the changed digits blurring out and new ones fading in, in a stagger.

Source: https://promptium-jet.vercel.app/fx/number-morph.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#number-morph · Library: https://promptium-jet.vercel.app

Tags: text, numbers, stats, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `V`: values to cycle; keep the same length
- `interval`: 2400 ms between values
- `blur / translate`: the morph in .out and .pre

## Code

```html
<div class="n"><div id="v" class="v"><b><span>1,024</span></b></div><small>requests per second</small></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.n{text-align:center}.v{display:flex;justify-content:center;font-size:20vmin;font-weight:700;letter-spacing:-.04em;font-variant-numeric:tabular-nums;line-height:1}.v b{display:grid;font-weight:inherit}.v span{grid-area:1/1;transition:opacity .7s cubic-bezier(.22,1,.36,1),filter .7s cubic-bezier(.22,1,.36,1),transform .7s cubic-bezier(.22,1,.36,1)}.v span.out{opacity:0;filter:blur(10px);transform:translateY(-.14em) scale(.94)}.v span.pre{opacity:0;filter:blur(10px);transform:translateY(.14em) scale(1.06)}small{display:block;margin-top:2vmin;font-size:3vmin;color:#86868b;letter-spacing:.02em}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const V=['1,024','1,280','2,048','3,512','4,096'],box=document.getElementById('v');let k=0;
box.innerHTML=V[0].split('').map(c=>`<b><span>${c}</span></b>`).join('');
function next(){k=(k+1)%V.length;const s=V[k];[...box.children].forEach((cell,i)=>{const cur=cell.lastElementChild;if(cur.textContent===s[i])return;
 cur.style.transitionDelay=i*45+'ms';cur.classList.add('out');const n=document.createElement('span');n.textContent=s[i];n.className='pre';n.style.transitionDelay=i*45+'ms';cell.appendChild(n);
 requestAnimationFrame(()=>requestAnimationFrame(()=>n.className=''));setTimeout(()=>cur.remove(),1000)})}
if(!RM)setInterval(next,2400);
</script>
```
