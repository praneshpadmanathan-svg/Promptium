# Duotone Hover Gallery (Image & Media)

> A row of pictures rendered in a two-ink duotone through SVG colour matrices; hovering or focusing one floods it back to full colour while its neighbours dim, and the ink pair can be switched.

Source: https://promptium-jet.vercel.app/fx/media-duotone-gallery.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#media-duotone-gallery · Library: https://promptium-jet.vercel.app

Tags: media, duotone, svg-filter, hover, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `INKS`: shadow and highlight colours per preset
- `feColorMatrix`: duotone mapping
- `fade .6s`: colour flood timing

## Code

```html
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="duo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 1 0"/><feComponentTransfer><feFuncR id="fr" type="table" tableValues="0.1 1"/><feFuncG id="fg" type="table" tableValues="0.1 0.8"/><feFuncB id="fb" type="table" tableValues="0.4 0.6"/></feComponentTransfer></filter></svg><div><div class="dg" id="dg"></div><div class="ik" id="ik" role="group" aria-label="Ink colours"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0a0b10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.dg{display:grid;grid-template-columns:repeat(4,minmax(0,160px));gap:10px}@media (max-width:620px){.dg{grid-template-columns:repeat(2,minmax(0,1fr))}}.it{position:relative;aspect-ratio:3/4;border-radius:14px;overflow:hidden;border:0;padding:0;background:#111;transition:transform .5s cubic-bezier(.3,1.3,.4,1),opacity .5s}.it img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.it .du{filter:url(#duo)}.it .co{opacity:0;transition:opacity .6s}.dg:hover .it:not(:hover),.dg.dm .it:not(.hot){opacity:.55}.it:hover,.it:focus-visible,.it.hot{transform:translateY(-6px)}.it:hover .co,.it:focus-visible .co,.it.hot .co{opacity:1}.ik{display:flex;gap:8px;justify-content:center;margin-top:18px}.ik button{width:56px;height:28px;border-radius:99px;border:2px solid transparent;background:linear-gradient(90deg,var(--a) 50%,var(--b) 50%)}.ik button[aria-pressed=true]{border-color:#fff}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const PALS=[['#1d2b64','#f8a5c2','#ffd29d','#fff4d6','#3c2a6b','#120d2a'],['#0f4c75','#7fd3e8','#f6f1d1','#ffffff','#1b6f6a','#062b2b'],['#2d1b4e','#e96479','#f5b971','#ffe7b3','#5a2a4f','#1a0f24'],['#123524','#9cd3a8','#f1f7d4','#fffbe6','#2f6b3e','#0b1f14'],['#3a1c71','#d76d77','#ffaf7b','#fff0dc','#47295e','#170d26'],['#0b132b','#5bc0be','#e0fbfc','#ffffff','#1c2541','#05080f']];
function hx(h){return [1,3,5].map(i=>parseInt(h.slice(i,i+2),16))}function mixc(a,b,k){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'}
function scene(w,h,seed,pi){const pal=PALS[pi%PALS.length],c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');let s=(seed*9301+49297)%233280||1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const sk=g.createLinearGradient(0,0,0,h);sk.addColorStop(0,pal[0]);sk.addColorStop(.55,pal[1]);sk.addColorStop(1,pal[2]);g.fillStyle=sk;g.fillRect(0,0,w,h);
 const sx=w*(.2+rnd()*.6),sy=h*(.18+rnd()*.22),sr=h*.075;const sg=g.createRadialGradient(sx,sy,0,sx,sy,sr*5);sg.addColorStop(0,pal[3]+'cc');sg.addColorStop(1,pal[3]+'00');g.fillStyle=sg;g.fillRect(0,0,w,h);g.fillStyle=pal[3];g.beginPath();g.arc(sx,sy,sr,0,7);g.fill();
 for(let i=0;i<40;i++){g.fillStyle='rgba(255,255,255,'+(rnd()*.5)+')';g.fillRect(rnd()*w,rnd()*h*.4,1.2,1.2)}
 for(let L=0;L<4;L++){const base=h*(.46+L*.13),amp=h*(.17-L*.03),p1=rnd()*9,p2=rnd()*9;g.fillStyle=mixc(pal[4],pal[5],L/3);g.beginPath();g.moveTo(0,h);for(let x=0;x<=w;x+=w/90){g.lineTo(x,base-Math.abs(Math.sin(x/w*(2+L)+p1))*amp*.7-Math.sin(x/w*11+p2)*amp*.2-rnd()*amp*.06)}g.lineTo(w,h);g.closePath();g.fill()}
 return c}
const sceneURL=(w,h,seed,pi)=>scene(w,h,seed,pi).toDataURL('image/jpeg',.86);
const dg=$('#dg'),ik=$('#ik');const INKS=[['#1b1446','#ff8a6b'],['#0b2b26','#ffe08a'],['#2a0f2e','#7fe0ff'],['#111111','#f2efe6']];const NAMES=['Rose dusk','Tide','Ember','Pine'];
NAMES.forEach((n,i)=>{const u=sceneURL(480,640,200+i*9,i+1);const b=document.createElement('button');b.className='it';b.setAttribute('aria-label',n);b.innerHTML=`<img class="du" src="${u}" alt=""><img class="co" src="${u}" alt="">`;dg.appendChild(b)});
const hex=h=>[1,3,5].map(i=>(parseInt(h.slice(i,i+2),16)/255).toFixed(3));
function ink(i){const [a,b]=INKS[i].map(hex);$('#fr').setAttribute('tableValues',a[0]+' '+b[0]);$('#fg').setAttribute('tableValues',a[1]+' '+b[1]);$('#fb').setAttribute('tableValues',a[2]+' '+b[2]);$$('button',ik).forEach((x,k)=>x.setAttribute('aria-pressed',k===i))}
INKS.forEach(([a,b],i)=>{const x=document.createElement('button');x.style.setProperty('--a',a);x.style.setProperty('--b',b);x.setAttribute('aria-label','Ink pair '+(i+1));x.onclick=()=>ink(i);ik.appendChild(x)});ink(0);
const I=$$('.it',dg);let k=0;demo(()=>{dg.classList.add('dm');I.forEach(x=>x.classList.remove('hot'));I[k%I.length].classList.add('hot');if(k%I.length===I.length-1)ink((k/I.length+1|0)%INKS.length);k++},1300);_stop.push(()=>{dg.classList.remove('dm');I.forEach(x=>x.classList.remove('hot'))});
</script>
```
