# Quick-View Product Card (Cards)

> A product card for a hand-thrown vase: swatches recolour the generated vase with a soft ink sweep, size chips slide a pill, and the add button morphs into a tick as a dot flies to the bag.

Source: https://promptium-jet.vercel.app/fx/card-quick-view-product.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-quick-view-product · Library: https://promptium-jet.vercel.app

Tags: card, ecommerce, swatches, micro-interaction, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SW`: swatch names and colours
- `sizes`: chip labels
- `fly curve .7s`: dot flight to the bag

## Code

```html
<article class="pd" style="--c:#c9785a"><div class="im"><i class="sw" id="swp"></i><svg viewBox="0 0 120 180" aria-hidden="true"><defs><linearGradient id="vg" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".45" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient></defs><path id="vs" d="M44 6h32v10c0 8 22 22 22 62 0 46-14 92-38 96-24-4-38-50-38-96 0-40 22-54 22-62z" fill="#c9785a" style="transition:fill .6s"/><path d="M44 6h32v10c0 8 22 22 22 62 0 46-14 92-38 96-24-4-38-50-38-96 0-40 22-54 22-62z" fill="url(#vg)"/><ellipse cx="60" cy="8" rx="16" ry="3" fill="#0003"/></svg><span class="bag" id="bag" aria-label="Bag"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 4h2l2.4 11h10.2L20 7H6.2"/><circle cx="9" cy="19.5" r="1.5"/><circle cx="17" cy="19.5" r="1.5"/></svg><b id="bc" aria-live="polite">0</b></span></div><div class="bd"><h3>Hand-thrown vase</h3><div class="pr"><span>Stoneware, 28 cm</span><b>$64</b></div><fieldset class="sws"><legend class="sr">Colour</legend><input class="sr" type="radio" name="c" id="c0" value="Clay" data-c="#c9785a" checked><label for="c0" style="--c:#c9785a" title="Clay"><span class="sr">Clay</span></label><input class="sr" type="radio" name="c" id="c1" value="Sage" data-c="#8aa883"><label for="c1" style="--c:#8aa883" title="Sage"><span class="sr">Sage</span></label><input class="sr" type="radio" name="c" id="c2" value="Ink" data-c="#2f3a5a"><label for="c2" style="--c:#2f3a5a" title="Ink"><span class="sr">Ink</span></label><input class="sr" type="radio" name="c" id="c3" value="Sand" data-c="#d9b98a"><label for="c3" style="--c:#d9b98a" title="Sand"><span class="sr">Sand</span></label></fieldset><fieldset class="sz"><legend class="sr">Size</legend><i class="pl" id="pl"></i><input class="sr" type="radio" name="s" id="s0" value="Small"><label for="s0">Small</label><input class="sr" type="radio" name="s" id="s1" value="Medium" checked><label for="s1">Medium</label><input class="sr" type="radio" name="s" id="s2" value="Large"><label for="s2">Large</label></fieldset><button class="ad" id="ad"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg><span id="al">Add to bag</span></button></div></article>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#efe6da;color:#2b211a;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.pd{position:relative;width:min(88vw,320px);border-radius:26px;background:#fffdf9;box-shadow:0 30px 60px -30px #5a3a2a55,0 0 0 1px #eee3d6;overflow:hidden;color:#2b211a}.im{position:relative;height:220px;background:radial-gradient(circle at 50% 110%,#00000014,transparent 55%),linear-gradient(#f6ede2,#efe2d2);display:grid;place-items:center;overflow:hidden}.im svg{height:180px;filter:drop-shadow(0 18px 14px #5a3a2a33)}.im .sw{position:absolute;inset:0;background:var(--c);clip-path:circle(0 at 50% 50%);opacity:.18}.bag{position:absolute;top:14px;right:14px;width:40px;height:40px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 6px 16px -8px #5a3a2a66}.bag b{position:absolute;top:-4px;right:-4px;min-width:18px;height:18px;border-radius:9px;background:#2b211a;color:#fff;font-size:11px;display:grid;place-items:center;transform:scale(0);transition:transform .4s cubic-bezier(.3,1.8,.4,1)}.bag b.on{transform:scale(1)}.bd{padding:18px 20px 20px}.bd h3{margin:0;font:600 20px Georgia,'Times New Roman',serif}.bd .pr{display:flex;justify-content:space-between;align-items:baseline;margin-top:4px;color:#8a7563;font-size:13px}.bd .pr b{color:#2b211a;font-size:18px}fieldset{border:0;margin:14px 0 0;padding:0;display:flex;gap:10px;align-items:center}legend{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#8a7563;margin-bottom:8px;padding:0}.sws label{width:26px;height:26px;border-radius:50%;background:var(--c);box-shadow:0 0 0 2px #fffdf9,0 0 0 3px transparent;transition:box-shadow .3s;cursor:pointer}.sws input:checked+label{box-shadow:0 0 0 2px #fffdf9,0 0 0 4px var(--c)}.sws input:focus-visible+label{outline:2px solid #2b211a;outline-offset:4px}.sz{position:relative;background:#f3ebe1;border-radius:12px;padding:3px;gap:0}.sz label{position:relative;z-index:1;padding:7px 14px;font-size:13px;cursor:pointer;transition:color .3s}.sz input:checked+label{color:#fff}.sz input:focus-visible+label{outline:2px solid #2b211a;border-radius:9px}.sz .pl{position:absolute;top:3px;bottom:3px;left:3px;border-radius:9px;background:#2b211a;transition:transform .45s cubic-bezier(.3,1.3,.4,1),width .45s}.ad{margin-top:16px;width:100%;height:48px;border:0;border-radius:14px;background:#2b211a;color:#fff;font-weight:600;display:flex;align-items:center;justify-content:center;gap:8px;transition:background .4s,width .5s cubic-bezier(.3,1.2,.4,1)}.ad.ok{background:#4f8a5b}.ad svg{width:20px;height:20px}.ad path{stroke-dasharray:24;stroke-dashoffset:24;transition:stroke-dashoffset .5s .15s}.ad.ok path{stroke-dashoffset:0}.dot{position:fixed;width:14px;height:14px;border-radius:50%;pointer-events:none;z-index:9}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const vs=$('#vs'),swp=$('#swp'),pl=$('#pl'),ad=$('#ad'),al=$('#al'),bc=$('#bc'),bag=$('#bag');let n=0;
function colour(c){vs.setAttribute('fill',c);swp.style.setProperty('--c',c);if(!RM)swp.animate([{clipPath:'circle(0 at 50% 60%)',opacity:.35},{clipPath:'circle(75% at 50% 60%)',opacity:0}],{duration:800,easing:'ease-out'})}
$$('.sws input').forEach(r=>r.addEventListener('change',()=>colour(r.dataset.c)));
function pill(){const r=$('.sz input:checked+label'),p=r.parentNode.getBoundingClientRect(),b=r.getBoundingClientRect();pl.style.width=b.width+'px';pl.style.transform=`translateX(${b.left-p.left-3}px)`}
$$('.sz input').forEach(r=>r.addEventListener('change',pill));addEventListener('resize',pill);pill();
function add(){if(ad.classList.contains('ok'))return;ad.classList.add('ok');al.textContent='Added';const a=ad.getBoundingClientRect(),b=bag.getBoundingClientRect();
 const done=()=>{n++;bc.textContent=n;bc.classList.add('on')};
 if(RM)done();else{const d=document.createElement('i');d.className='dot';d.style.background=vs.getAttribute('fill');d.style.left=a.left+a.width/2+'px';d.style.top=a.top+'px';document.body.appendChild(d);const dx=b.left+b.width/2-(a.left+a.width/2),dy=b.top+b.height/2-a.top;
  const an=d.animate([{transform:'translate(0,0) scale(1)'},{transform:`translate(${dx*.5}px,${dy-80}px) scale(1.3)`},{transform:`translate(${dx}px,${dy}px) scale(.4)`}],{duration:700,easing:'cubic-bezier(.5,0,.6,1)'});an.onfinish=()=>{d.remove();done()};setTimeout(()=>{if(d.isConnected){d.remove();done()}},900)}
 setTimeout(()=>{ad.classList.remove('ok');al.textContent='Add to bag'},1800)}
ad.addEventListener('click',add);
let k=0;demo(()=>{const s=k++%4;if(s<3){const R=$$('.sws input'),r=R[(k)%R.length];r.checked=true;colour(r.dataset.c);const Z=$$('.sz input');Z[k%3].checked=true;pill()}else add()},1500);
</script>
```
