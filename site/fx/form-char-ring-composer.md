# Character Ring Composer (Forms & Inputs)

> A post composer with a growing text area and a ring that fills as you write, turning amber with a countdown near the limit, red when over, while the overflowing characters are highlighted in place.

Source: https://promptium-jet.vercel.app/fx/form-char-ring-composer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-char-ring-composer · Library: https://promptium-jet.vercel.app

Tags: form, textarea, counter, ring, composer

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LIMIT (140)`: maximum characters
- `WARN (20)`: characters left when the ring turns amber
- `ring (r 15)`: SVG progress ring size
- `feed`: posted items kept above the composer (2)

## Code

```html
<form class="fm" id="fm"><h2>New post</h2><p>Keep it short. Posts are limited to 140 characters.</p><div class="feed" id="feed" aria-live="polite"></div><div class="cp"><i class="av" aria-hidden="true"></i><div class="ta"><div class="mir" id="mir" aria-hidden="true"></div><textarea id="tx" rows="1" placeholder="What are you working on?" aria-label="Write a post" aria-describedby="left"></textarea></div></div><div class="tl"><div class="tools"><button type="button" aria-label="Add image"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/></svg></button><button type="button" aria-label="Add poll"><svg viewBox="0 0 24 24"><path d="M5 20V10M12 20V4M19 20v-7"/></svg></button><button type="button" aria-label="Add location"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></button></div><div class="ct" id="ct"><div class="rg" id="rg"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="bgc" cx="18" cy="18" r="15"/><circle class="fg" id="fg" cx="18" cy="18" r="15"/></svg><span id="left"></span></div><i class="sep"></i><button class="btn" id="post" type="submit" disabled>Post</button></div></div></form>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#d9b27c);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(120% 80% at 50% 0,#1c1b20,#0b0b0d 70%);color:#ece8e1;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}:root{--ac:#d9b27c;--ring:#d9b27c}html,body{overflow-y:auto!important;overflow-x:hidden!important}body{place-items:safe center;padding:14px 0}.fm{width:min(92vw,400px);padding:clamp(18px,4vw,28px);border-radius:22px;background:#141418;box-shadow:inset 0 0 0 1px #ffffff10,0 50px 100px -40px #000}.fm h2{margin:0 0 4px;font:600 18px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:-.01em}.fm>p{margin:0 0 18px;font-size:13px;line-height:1.5;color:#8d8a93}.fl{display:block;margin-bottom:14px}.fl>span{display:block;font-size:12px;color:#9d99a2;margin-bottom:6px}.fl input{width:100%;height:46px;padding:0 14px;border-radius:12px;border:1px solid #2a2a31;background:#0e0e11;outline:0;transition:border-color .3s,box-shadow .3s}.fl input:focus,.fl.is input{border-color:var(--ac);box-shadow:0 0 0 4px #d9b27c22}.fl input::placeholder{color:#55535b}.btn{width:100%;height:48px;border:0;border-radius:14px;background:var(--ac);color:#17130d;font-weight:650;transition:transform .4s cubic-bezier(.16,1,.3,1),background .3s}.btn:hover{transform:translateY(-1px)}.btn:disabled{background:#2a2a31;color:#77747d;cursor:default;transform:none}.feed{display:grid;gap:10px}.fi{display:flex;gap:12px;padding:12px;border-radius:14px;background:#1b1b20;font-size:14px;line-height:1.5;overflow:hidden}.fi small{display:block;font-size:11.5px;color:#77747d;margin-bottom:3px}.cp{display:flex;gap:12px;margin-top:12px;padding:12px;border-radius:16px;background:#0e0e11;box-shadow:inset 0 0 0 1px #24242b;transition:box-shadow .3s}.cp:focus-within{box-shadow:inset 0 0 0 1px var(--ac),0 0 0 4px #d9b27c1f}.av{flex:none;width:36px;height:36px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#f3d7b5,#a0623a)}.ta{position:relative;flex:1;min-width:0}.ta textarea,.mir{display:block;width:100%;margin:0;padding:7px 0;border:0;font:400 15.5px/1.5 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;white-space:pre-wrap;overflow-wrap:anywhere;word-break:normal}.ta textarea{position:relative;z-index:1;resize:none;background:none;outline:0;overflow:hidden;min-height:38px}.ta textarea::placeholder{color:#5d5a63}.mir{position:absolute;inset:0;color:transparent;pointer-events:none}.mir mark{background:#ff6b7a44;color:transparent;border-radius:3px}.tl{display:flex;justify-content:space-between;align-items:center;margin-top:12px}.tools{display:flex;gap:4px}.tools button{width:34px;height:34px;border:0;border-radius:10px;background:none;color:var(--ac);display:grid;place-items:center}.tools button:hover{background:#d9b27c18}.tools svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}.ct{display:flex;align-items:center;gap:12px}.rg{position:relative;width:30px;height:30px;transition:transform .45s cubic-bezier(.16,1,.3,1)}.rg svg{width:100%;height:100%;transform:rotate(-90deg)}.rg circle{fill:none;stroke-width:2.6}.rg .bgc{stroke:#2a2a31}.rg .fg{stroke:var(--ac);stroke-linecap:round;stroke-dasharray:94.25;stroke-dashoffset:94.25;transition:stroke-dashoffset .3s cubic-bezier(.16,1,.3,1),stroke .3s}.rg span{position:absolute;inset:0;display:grid;place-items:center;font:600 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;opacity:0;transition:opacity .3s}.warn .rg{transform:scale(1.22)}.warn .rg span{opacity:1}.warn .rg .fg{stroke:#f0b24a}.over .rg .fg{stroke:#ff6b7a}.over .rg span{color:#ff8a96}.bump{animation:bp .35s}@keyframes bp{40%{transform:scale(1.4)}}.sep{width:1px;height:22px;background:#2a2a31}.ct .btn{width:auto;height:36px;padding:0 18px;border-radius:999px;font-size:14px}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE&&!document.hidden)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const LIMIT=140,WARN=20,C=94.25,tx=$('#tx'),mir=$('#mir'),fg=$('#fg'),lf=$('#left'),ct=$('#ct'),rg=$('#rg'),post=$('#post'),feed=$('#feed');let wasOver=false;
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function upd(){const v=tx.value,n=[...v].length,left=LIMIT-n;tx.style.height='auto';tx.style.height=tx.scrollHeight+'px';
 mir.innerHTML=esc(v.slice(0,LIMIT))+(n>LIMIT?'<mark>'+esc(v.slice(LIMIT))+'</mark>':'')+'\u200b';
 fg.style.strokeDashoffset=C*(1-Math.min(n/LIMIT,1));ct.classList.toggle('warn',left<=WARN);ct.classList.toggle('over',left<0);lf.textContent=left<=WARN?left:'';
 lf.setAttribute('aria-label',left>=0?left+' characters left':(-left)+' characters over the limit');
 if(left<0&&!wasOver&&!RM){rg.classList.remove('bump');void rg.offsetWidth;rg.classList.add('bump')}wasOver=left<0;post.disabled=!v.trim()||left<0}
tx.addEventListener('input',upd);
$('#fm').addEventListener('submit',e=>{e.preventDefault();if(post.disabled)return;const it=document.createElement('div');it.className='fi';it.innerHTML='<i class="av"></i><div><small>You &middot; just now</small></div>';$('div',it).appendChild(document.createTextNode(tx.value.trim()));
 feed.prepend(it);while(feed.children.length>2)feed.lastElementChild.remove();if(!RM){const h=it.offsetHeight;it.animate([{height:'0px',opacity:0,transform:'translateY(10px)',paddingTop:'0px',paddingBottom:'0px'},{height:h+'px',opacity:1,transform:'none'}],{duration:600,easing:'cubic-bezier(.16,1,.3,1)'})}
 tx.value='';upd()});
tx.addEventListener('keydown',e=>{if(e.key==='Enter'&&(e.metaKey||e.ctrlKey)){e.preventDefault();$('#fm').requestSubmit()}});
upd();const FULL="Spent the morning sketching the new reading room. North light, oak shelves, one long table, and nowhere to plug in a laptop. Calmest room we have drawn in years.",CUT="Spent the morning sketching the new reading room. North light, oak shelves, one long table, and nowhere to plug in a laptop.";
function back(done){const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}tx.value=tx.value.slice(0,-1);upd();if(tx.value.length<=CUT.length){clearInterval(id);later(done,500)}},28);_stop.push(()=>clearInterval(id))}
function run(){typeInto(tx,FULL,34,()=>later(()=>back(()=>$('#fm').requestSubmit()),1300))}
later(run,500);demo(run,12000);
</script>
```
