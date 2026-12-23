# Keycaps (Buttons & Hover)

> Soft keyboard keys that press down in sequence to type a word, with real key presses supported.

Source: https://promptium-jet.vercel.app/fx/keycaps.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#keycaps · Library: https://promptium-jet.vercel.app

Tags: css, keyboard, press, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `keys`: letters in the HTML (data-k)
- `box-shadow 0 4px 0`: key depth
- `W`: demo word to type

## Code

```html
<div class="kb"><div class="out"><span class="tx"></span><i></i></div><div class="keys"><kbd data-k="m">M</kbd><kbd data-k="o">O</kbd><kbd data-k="t">T</kbd><kbd data-k="i">I</kbd><kbd data-k="n">N</kbd></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.kb{display:grid;gap:28px;justify-items:center}
.out{display:flex;align-items:center;height:1.2em;font-size:clamp(28px,6vw,44px);font-weight:700;letter-spacing:.08em;color:#1d1d1f}.out i{width:3px;height:.9em;margin-left:4px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.keys{display:flex;gap:clamp(6px,1.6vw,10px)}
kbd{width:clamp(44px,10vw,62px);aspect-ratio:1;display:grid;place-items:center;border-radius:12px;font:600 18px -apple-system,system-ui,sans-serif;color:#1d1d1f;background:linear-gradient(#fff,#f2f2f5);box-shadow:inset 0 1px 0 1px #fff,0 4px 0 #c9c9cf,0 6px 12px #0000001f;cursor:pointer;user-select:none;-webkit-user-select:none;transition:transform .08s,box-shadow .08s}
kbd.dn{transform:translateY(3px);box-shadow:inset 0 1px 0 1px #fff,0 1px 0 #c9c9cf,0 2px 4px #0000001f}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const tx=document.querySelector('.tx'),K={};document.querySelectorAll('kbd').forEach(k=>{K[k.dataset.k]=k;k.addEventListener('pointerdown',()=>press(k.dataset.k))});let auto=true;
function press(c){const k=K[c];if(!k)return;k.classList.add('dn');setTimeout(()=>k.classList.remove('dn'),130);if(tx.textContent.length>11)tx.textContent='';tx.textContent+=c.toUpperCase()}
addEventListener('pointerdown',()=>auto=false,{once:true});addEventListener('keydown',e=>{const c=e.key.toLowerCase();if(K[c]){auto=false;press(c)}else if(e.key==='Backspace')tx.textContent=tx.textContent.slice(0,-1)});
const W='motion';let i=0;(function tick(){if(!auto)return;if(i<W.length){press(W[i++]);setTimeout(tick,i===W.length?1400:260)}else if(tx.textContent){tx.textContent=tx.textContent.slice(0,-1);setTimeout(tick,80)}else{i=0;setTimeout(tick,500)}})();
</script>
```
