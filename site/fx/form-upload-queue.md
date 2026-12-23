# Upload Queue Dropzone (Forms & Inputs)

> A dashed drop zone that breathes when files hover over it, then lists each file with a type badge, a filling progress ring and a size readout that resolves into a tick when done.

Source: https://promptium-jet.vercel.app/fx/form-upload-queue.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#form-upload-queue · Library: https://promptium-jet.vercel.app

Tags: form, upload, drag-and-drop, progress, file-input

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `accept`: file input accept attribute
- `SPEED`: simulated upload rate
- `ring r=11`: progress ring radius

## Code

```html
<div class="fm"><h2>Upload assets</h2><p>Images, PDFs or zip archives up to 50 MB.</p><label class="dz" id="dz"><input class="sr" id="fi" type="file" multiple><i class="cl"><svg class="ico " width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 6a1 1 0 0 1 1-1h5l2 2h9a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/></svg></i><b>Drop files here or browse</b><span>Up to 10 files at once</span></label><ul class="q" id="q" aria-live="polite"></ul></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:radial-gradient(circle at 50% 0,#1d2340,#0a0b12 70%);color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.fm{width:min(92vw,380px);padding:26px;border-radius:24px;background:#12141d;box-shadow:inset 0 0 0 1px #ffffff12,0 40px 80px -40px #000}.fm h2{margin:0 0 4px;font-size:20px}.fm>p{margin:0 0 18px;font-size:13px;color:#8d95ad}.dz{position:relative;display:grid;place-items:center;gap:6px;padding:28px 16px;border-radius:18px;border:1.5px dashed #3a4157;background:#0d0f16;text-align:center;cursor:pointer;transition:border-color .3s,background .3s,transform .4s cubic-bezier(.3,1.4,.4,1)}.dz.ov{border-color:#8ab4ff;background:#131a2e;transform:scale(1.02)}.dz.ov .cl{animation:br 1s ease-in-out infinite}@keyframes br{50%{transform:translateY(-6px)}}.dz b{font-size:14px}.dz span{font-size:12px;color:#8d95ad}.dz:focus-within{border-color:#8ab4ff}.cl{width:46px;height:46px;border-radius:14px;background:#1c2236;display:grid;place-items:center;color:#8ab4ff}.q{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:8px}.q li{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:14px;background:#0d0f16;animation:qi .45s cubic-bezier(.3,1.3,.4,1)}@keyframes qi{from{opacity:0;transform:translateY(-8px)}}.q .tg{width:36px;height:36px;border-radius:10px;display:grid;place-items:center;font:700 10px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--c);color:#0d0f16}.q .nf{flex:1;min-width:0}.q .nf b{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.q .nf span{font-size:11px;color:#8d95ad}.q svg{width:28px;height:28px;transform:rotate(-90deg)}.q circle{fill:none;stroke-width:3}.q .bg{stroke:#232838}.q .fg{stroke:#8ab4ff;stroke-linecap:round;stroke-dasharray:69.1;transition:stroke-dashoffset .2s}.q li.done .fg{stroke:#5ee0a0}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
function typeInto(el,s,ms,done){let i=0;el.value='';el.dispatchEvent(new Event('input',{bubbles:true}));const id=setInterval(()=>{if(!LIVE){clearInterval(id);return}el.value=s.slice(0,++i);el.dispatchEvent(new Event('input',{bubbles:true}));if(i>=s.length){clearInterval(id);if(done)later(done,0)}},ms);_stop.push(()=>clearInterval(id))}
const dz=$('#dz'),fi=$('#fi'),q=$('#q');const TYPES={png:'#8ab4ff',jpg:'#ffb35c',pdf:'#ff8fb1',zip:'#b38cff',svg:'#62e3b5'},SPEED=1.6;
function human(b){return b>1e6?(b/1e6).toFixed(1)+' MB':Math.max(1,Math.round(b/1e3))+' KB'}
function add(name,size){const ext=(name.split('.').pop()||'').toLowerCase(),li=document.createElement('li');li.innerHTML=`<i class="tg" style="--c:${TYPES[ext]||'#a7adbd'}">${ext.slice(0,3).toUpperCase()}</i><div class="nf"><b>${name.replace(/</g,'&lt;')}</b><span>0 of ${human(size)}</span></div><svg viewBox="0 0 28 28" aria-hidden="true"><circle class="bg" cx="14" cy="14" r="11"/><circle class="fg" cx="14" cy="14" r="11" style="stroke-dashoffset:69.1"/></svg>`;q.prepend(li);while(q.children.length>4)q.lastChild.remove();
 let p=0;const fg=$('.fg',li),sp=$('span',li);const id=setInterval(()=>{p=Math.min(1,p+(.02+Math.random()*.05)*SPEED);fg.style.strokeDashoffset=69.1*(1-p);sp.textContent=p<1?human(size*p)+' of '+human(size):human(size)+' uploaded';if(p>=1){clearInterval(id);li.classList.add('done')}},90)}
['dragenter','dragover'].forEach(t=>dz.addEventListener(t,e=>{e.preventDefault();dz.classList.add('ov')}));['dragleave','drop'].forEach(t=>dz.addEventListener(t,e=>{e.preventDefault();dz.classList.remove('ov')}));
dz.addEventListener('drop',e=>{[...(e.dataTransfer&&e.dataTransfer.files||[])].forEach(f=>add(f.name,f.size))});fi.addEventListener('change',()=>{[...fi.files].forEach(f=>add(f.name,f.size));fi.value=''});
const DEMO=[['hero-banner.png',2.4e6],['brand-guide.pdf',8.1e6],['icons.zip',14.2e6],['texture.jpg',1.3e6],['logo-mark.svg',4.8e4]];let k=0;
function run(){dz.classList.add('ov');later(()=>{dz.classList.remove('ov');const [n,s]=DEMO[k++%DEMO.length];add(n,s)},700)}run();demo(run,2200);
</script>
```
