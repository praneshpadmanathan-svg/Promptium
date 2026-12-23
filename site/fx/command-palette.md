# Command Palette (Buttons & Hover)

> A search-anything palette that filters its results as you type, cascading matches in and highlighting the typed letters.

Source: https://promptium-jet.vercel.app/fx/command-palette.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#command-palette · Library: https://promptium-jet.vercel.app

Tags: css, search, command, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `I list`: commands: label, icon color, shortcut
- `S list`: the auto-typed demo queries
- `animation-delay (--d)`: result cascade step

## Code

```html
<div class="cp"><div class="q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span class="in"><span class="tx"></span><i class="caret"></i></span><kbd>esc</kbd></div><ul></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(circle at 30% 20%,#2a2a6a,transparent 50%),radial-gradient(circle at 80% 90%,#12474f,transparent 50%),#0b0b0d!important}
.cp{width:min(88vw,460px);border-radius:16px;background:#1c1c1ee6;-webkit-backdrop-filter:blur(30px);backdrop-filter:blur(30px);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 80px #0008;overflow:hidden;animation:in .6s cubic-bezier(.2,1.1,.3,1)}
@keyframes in{from{opacity:0;transform:translateY(-12px) scale(.97)}}
.q{display:flex;align-items:center;gap:10px;padding:15px 18px;border-bottom:1px solid #ffffff14;font-size:18px}
.q svg{flex:none;width:18px;height:18px;fill:none;stroke:#8e8e93;stroke-width:2;stroke-linecap:round}.in{flex:1;white-space:nowrap}
.caret{position:relative;display:inline-block;width:2px;height:20px;vertical-align:-4px;margin-left:1px;background:#0a84ff;animation:bl 1s steps(1) infinite}
@keyframes bl{50%{background:transparent}}
.tx:empty+.caret::after{content:'Type a command';position:absolute;left:8px;top:50%;transform:translateY(-50%);color:#636366}
kbd{font:500 12px -apple-system,system-ui,sans-serif;color:#8e8e93;padding:3px 6px;border-radius:5px;background:#ffffff12}
ul{list-style:none;margin:0;padding:6px;height:226px}
li{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:10px;font-size:15px;color:#c7c7cc;animation:li .35s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d);transition:background .15s}
@keyframes li{from{opacity:0;transform:translateY(-5px)}}
li i{flex:none;width:24px;height:24px;border-radius:7px}li b{color:#fff;font-weight:700}li kbd{margin-left:auto;background:none}
li.on,li:hover{background:#ffffff14;color:#fff}li.none{justify-content:center;color:#8e8e93;background:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const I=[['New file','#0a84ff','N'],['Open recent','#30d158','R'],['Search files','#ff9f0a','F'],['Settings','#8e8e93','.'],['Share link','#bf5af2','L'],['Set theme','#64d2ff','T'],['Sign out','#ff453a','Q']];
const ul=document.querySelector('ul'),tx=document.querySelector('.tx');let q='',last=null,auto=true;
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function render(){tx.textContent=q;if(q===last){const ls=[...ul.querySelectorAll('li:not(.none)')];if(ls.length>1){const i=ls.findIndex(l=>l.classList.contains('on'));ls[i].classList.remove('on');ls[(i+1)%ls.length].classList.add('on')}return}
 last=q;const lq=q.toLowerCase(),r=I.filter(i=>i[0].toLowerCase().includes(lq)).slice(0,5);
 ul.innerHTML=r.map((i,k)=>{const n=i[0],p=n.toLowerCase().indexOf(lq),h=lq?esc(n.slice(0,p))+'<b>'+esc(n.slice(p,p+lq.length))+'</b>'+esc(n.slice(p+lq.length)):esc(n);return `<li style="--d:${k*35}ms" class="${k?'':'on'}"><i style="background:${i[1]}"></i><span>${h}</span><kbd>Ctrl ${i[2]}</kbd></li>`}).join('')||'<li class="none">No results</li>'}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')q=q.slice(0,-1);else if(e.key==='Escape')q='';else if(e.key.length===1)q+=e.key;else return;render()});
const S=['','s','se','set','set','set','se','s','','','o','op','ope','ope','ope','op','o','',''];let k=0;
(function tick(){if(!auto)return;q=S[k++%S.length];render();setTimeout(tick,420)})();
</script>
```
