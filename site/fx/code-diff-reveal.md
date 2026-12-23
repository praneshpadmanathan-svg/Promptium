# Code Diff Reveal (Text)

> A code block shows its old version, then removed lines flash red and collapse while new lines slide open in green, as the change counter ticks.

Source: https://promptium-jet.vercel.app/fx/code-diff-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#code-diff-reveal · Library: https://promptium-jet.vercel.app

Tags: text, code, diff, review, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `DIFF`: lines as (marker, text): ' ' context, '-' removed, '+' added
- `grid-template-rows 0fr/1fr`: how lines collapse and open
- `260 / 300 (ms)`: stagger between removed and added lines

## Code

```html
<div class="df"><header><span>src/billing/total.ts</span><b><em class="pa">+0</em> <em class="mi">&minus;0</em></b></header><div class="cd"><div class="row ctx"><div><i>1</i><s> </s><code>export function total(items) {</code></div></div><div class="row del"><div><i>2</i><s>-</s><code>  let sum = 0;</code></div></div><div class="row del"><div><i>3</i><s>-</s><code>  for (const i of items) sum += i.price;</code></div></div><div class="row add hid"><div><i>4</i><s>+</s><code>  const sum = items.reduce((s, i) =></code></div></div><div class="row add hid"><div><i>5</i><s>+</s><code>    s + i.price * i.qty, 0);</code></div></div><div class="row ctx"><div><i>6</i><s> </s><code>  const tax = sum * TAX_RATE;</code></div></div><div class="row del"><div><i>7</i><s>-</s><code>  return sum + tax;</code></div></div><div class="row add hid"><div><i>8</i><s>+</s><code>  const discount = applyCoupons(sum);</code></div></div><div class="row add hid"><div><i>9</i><s>+</s><code>  return round(sum - discount + tax);</code></div></div><div class="row ctx"><div><i>10</i><s> </s><code>}</code></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.df{width:min(94vw,600px);border-radius:14px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff15,0 30px 70px #0009;overflow:hidden;font:500 clamp(11px,1.9vmin,14px)/1.8 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}.df header{display:flex;justify-content:space-between;padding:10px 14px;background:#13131c;color:#9a9ab0;border-bottom:1px solid #ffffff0f}.df header b{font-weight:600}.pa{color:#4ade80;font-style:normal}.mi{color:#f87171;font-style:normal}.cd{padding:8px 0}.row{display:grid;grid-template-rows:1fr;transition:grid-template-rows .5s cubic-bezier(.6,0,.2,1),background .35s,opacity .4s}.row>div{overflow:hidden;display:flex;white-space:pre;min-height:0}.row i{width:34px;flex:none;text-align:right;padding-right:10px;color:#4a4a5c;font-style:normal}.row s{width:18px;flex:none;text-decoration:none;color:transparent}.row code{font:inherit;color:#cfcfe0}.row.hid{grid-template-rows:0fr;opacity:0}.row.del.red{background:#f8717122}.row.del.red s{color:#f87171}.row.del.red code{color:#fca5a5;text-decoration:line-through;text-decoration-color:#f8717188}.row.add.grn{background:#4ade801c}.row.add.grn s{color:#4ade80}.row.add.grn code{color:#bbf7d0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const R=[...document.querySelectorAll('.row')],pa=document.querySelector('.pa'),mi=document.querySelector('.mi'),sl=ms=>new Promise(r=>setTimeout(r,ms));
const D=R.filter(r=>r.classList.contains('del')),A=R.filter(r=>r.classList.contains('add'));
function reset(){D.forEach(r=>r.classList.remove('red','hid'));A.forEach(r=>{r.classList.remove('grn');r.classList.add('hid')});pa.textContent='+0';mi.textContent='\u22120'}
async function run(){for(;;){reset();await sl(1600);for(const [i,r] of D.entries()){r.classList.add('red');mi.textContent='\u2212'+(i+1);await sl(260)}await sl(700);
 D.forEach(r=>r.classList.add('hid'));await sl(450);for(const [i,r] of A.entries()){r.classList.remove('hid');r.classList.add('grn');pa.textContent='+'+(i+1);await sl(300)}await sl(3600)}}
if(RM){D.forEach(r=>r.classList.add('red'));A.forEach(r=>{r.classList.remove('hid');r.classList.add('grn')});pa.textContent='+'+A.length;mi.textContent='\u2212'+D.length}else run();
</script>
```
