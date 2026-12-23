# Autocomplete (Buttons & Hover)

> A search field whose suggestion list unfolds under it as you type, bolding the matched letters and moving the highlight.

Source: https://promptium-jet.vercel.app/fx/autocomplete.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#autocomplete · Library: https://promptium-jet.vercel.app

Tags: css, search, autocomplete, form

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `I list`: suggestion source
- `startsWith`: swap for includes() to match anywhere
- `S list`: demo typing script

## Code

```html
<div class="ac"><div class="fd"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span class="tx"></span><i class="caret"></i></div><ul></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ac{width:min(86vw,380px);height:300px}
.fd{display:flex;align-items:center;height:50px;padding:0 16px;border-radius:14px;background:#fff;box-shadow:0 1px 2px #0000000d,0 6px 20px #0000000f;font-size:17px}
.fd svg{flex:none;width:18px;height:18px;margin-right:10px;fill:none;stroke:#86868b;stroke-width:2;stroke-linecap:round}
.caret{width:2px;height:20px;margin-left:1px;background:#0071e3;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.tx:empty::before{content:'Search';color:#aeaeb2}
ul{list-style:none;margin:8px 0 0;padding:6px;border-radius:14px;background:#fff;box-shadow:0 10px 30px #0000001a;opacity:0;transform:translateY(-6px) scale(.98);transform-origin:top;transition:opacity .25s,transform .35s cubic-bezier(.2,.8,.2,1)}
.ac.open ul{opacity:1;transform:none}
li{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:9px;font-size:15px;color:#6e6e73;animation:li .35s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d);transition:background .15s}
@keyframes li{from{opacity:0;transform:translateY(-4px)}}li b{color:#1d1d1f}li.on,li:hover{background:#f2f2f7}
li::before{content:'';width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 1.5px #c7c7cc}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const I=['Animation','Anchor links','Angles and arcs','Annotations','Background blur','Border radius','Box shadow','Bounce easing'];
const ac=document.querySelector('.ac'),ul=ac.querySelector('ul'),tx=ac.querySelector('.tx');let q='',last=null,auto=true;
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function render(){tx.textContent=q;ac.classList.toggle('open',!!q);if(q===last){const ls=[...ul.children];if(ls.length>1){const i=ls.findIndex(l=>l.classList.contains('on'));ls[i].classList.remove('on');ls[(i+1)%ls.length].classList.add('on')}return}
 last=q;if(!q)return;const lq=q.toLowerCase(),r=I.filter(s=>s.toLowerCase().startsWith(lq)).slice(0,5);
 ul.innerHTML=r.map((s,k)=>`<li style="--d:${k*35}ms" class="${k?'':'on'}"><span><b>${esc(s.slice(0,q.length))}</b>${esc(s.slice(q.length))}</span></li>`).join('')||'<li>No matches</li>'}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')q=q.slice(0,-1);else if(e.key.length===1)q+=e.key;else return;render()});
const S=['','a','an','an','an','an','a','','','b','bo','bo','bo','bo','b','',''];let k=0;(function tick(){if(!auto)return;q=S[k++%S.length];render();setTimeout(tick,420)})();
</script>
```
