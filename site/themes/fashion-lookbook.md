# Sevrine · Fashion lookbook (Promptium theme)

> An ivory, editorial fashion house lookbook over a live WebGL silk background, with giant serif letters that lift into place, looks that warp and turn to a second colorway under the cursor, and a draggable infinite gallery.

Source: https://promptium-jet.vercel.app/themes/fashion-lookbook.md · Live site: https://promptium-jet.vercel.app/themes/fashion-lookbook.html

Built-in animations: WebGL silk folds that drift with time, scroll and cursor; Giant serif letters lift in one by one; Hover distortion with an SVG displacement wobble; Circle reveal of a second colorway from the cursor; Draggable infinite gallery with momentum and skew; Gallery drifts on its own and responds to arrow keys; Manifesto words light up with scroll; Asymmetric editorial grid that rises in.

Sections: Hero, Featured looks, Infinite gallery, Atelier manifesto, Newsletter call to action.

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI building this site

1. This is a complete, working one-page website with its animations built in. Rebuild it in the user's stack (plain HTML, React, Next.js, Vue, Svelte, Astro). Keep every animation listed above.
2. Replace the placeholder brand, copy and section content with the user's own. Keep the structure, spacing, typography scale and motion unless the user asks otherwise.
3. Split it into components (navigation, hero, each section, footer). Run canvas and WebGL code in an effect with cleanup (cancel requestAnimationFrame, remove listeners, lose the WebGL context on unmount).
4. Keep the prefers-reduced-motion handling, the devicePixelRatio cap and the fallbacks.
5. Check contrast and keyboard focus after changing colours or copy.

## Full source

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sevrine · Autumn Winter lookbook</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gloock&family=Syne:wght@400..800&display=swap" rel="stylesheet">
<style>
:root{--bone:#efe9e1;--ink:#121011;--mute:#6f6660;--rose:#c98f86;--ochre:#b98a3e;--ease:cubic-bezier(.76,0,.24,1);--soft:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bone)}
body{margin:0;color:var(--ink);font-family:Syne,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
:focus-visible{outline:1.5px solid var(--ink);outline-offset:5px}
.g{font-family:Gloock,Georgia,serif;font-weight:400}
#silk{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:0}
header{position:fixed;top:0;left:0;right:0;z-index:40;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:20px 4vw;font-size:12px;letter-spacing:.18em;text-transform:uppercase}
header .r{justify-self:end;display:flex;gap:26px}header b{font-family:Gloock,serif;font-size:22px;letter-spacing:.3em;font-weight:400}
header a{position:relative}header .r a::after,header .lft a::after{content:"";position:absolute;left:0;bottom:-3px;width:100%;height:1px;background:currentColor;transform:scaleX(0);transition:transform .5s var(--soft)}
header a:hover::after{transform:scaleX(1)}
@media(max-width:700px){header .lft{display:none}header{grid-template-columns:auto 1fr}}
main{position:relative;z-index:2}
/* hero */
.hero{min-height:100vh;display:flex;flex-direction:column;justify-content:flex-end;padding:0 4vw 6vh;position:relative}
.season{display:flex;justify-content:space-between;font-size:12px;letter-spacing:.2em;text-transform:uppercase;margin-bottom:2vh;opacity:0;animation:fade 1.2s 1s var(--soft) forwards}
.mega{margin:0;font-family:Gloock,serif;font-weight:400;font-size:clamp(80px,22.5vw,420px);line-height:.78;letter-spacing:-.05em;display:flex;justify-content:space-between}
.mega span{display:inline-block;transform:translateY(110%);clip-path:inset(0 0 100% 0);animation:lift 1.6s var(--ease) forwards}
@keyframes lift{to{transform:none;clip-path:inset(0 0 -10% 0)}}@keyframes fade{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.hero .note{position:absolute;top:22vh;right:4vw;max-width:280px;font-size:15px;line-height:1.6;opacity:0;animation:fade 1.2s 1.3s var(--soft) forwards}
.hero .note em{font-family:Gloock,serif;font-style:normal;font-size:20px}
/* looks grid */
.looks{padding:20vh 4vw 10vh;display:grid;grid-template-columns:repeat(12,1fr);gap:2vw;row-gap:12vh}
.looks h2{grid-column:1/-1;margin:0;font-family:Gloock,serif;font-weight:400;font-size:clamp(44px,7vw,120px);line-height:.9;letter-spacing:-.03em}
.looks h2 i{font-style:italic;color:var(--rose)}
.lk{position:relative;display:block}
.lk:nth-of-type(1){grid-column:1/6}.lk:nth-of-type(2){grid-column:7/11;margin-top:20vh}.lk:nth-of-type(3){grid-column:2/7}.lk:nth-of-type(4){grid-column:8/13;margin-top:-10vh}
@media(max-width:760px){.lk:nth-of-type(n){grid-column:1/-1;margin-top:0}}
.ph{position:relative;aspect-ratio:3/4;overflow:hidden;background:var(--b1)}
.ph .lay{position:absolute;inset:0;transition:transform 1.4s var(--soft)}
.lk:hover .lay,.lk:focus-visible .lay{transform:scale(1.05)}
.fig{background:radial-gradient(ellipse at 30% 15%,#fff6,transparent 50%),linear-gradient(170deg,var(--b1),var(--b2))}
.fig::before{content:"";position:absolute;left:50%;top:13%;width:15%;aspect-ratio:.8;translate:-50% 0;border-radius:50%;background:radial-gradient(circle at 40% 35%,var(--sk2),var(--sk) 70%);box-shadow:0 30px 30px -20px #0003}
.fig::after{content:"";position:absolute;left:18%;right:18%;top:26%;bottom:-2%;background:linear-gradient(100deg,var(--c1) 0 46%,var(--c2) 46% 54%,var(--c1) 54%);clip-path:polygon(38% 0,62% 0,80% 8%,96% 100%,4% 100%,20% 8%);filter:drop-shadow(-20px 30px 30px #0004)}
.alt{clip-path:circle(0% at var(--x,50%) var(--y,50%));transition:clip-path 1.1s var(--ease),transform 1.4s var(--soft)}
.lk:hover .alt,.lk:focus-visible .alt{clip-path:circle(150% at var(--x,50%) var(--y,50%))}
.lk:hover .base{filter:url(#warp)}
.cap{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px;font-size:12px;letter-spacing:.14em;text-transform:uppercase}
.cap b{font-family:Gloock,serif;font-weight:400;font-size:24px;letter-spacing:0;text-transform:none}
.cap span{color:var(--mute)}
.ph .hint{position:absolute;left:16px;bottom:14px;z-index:3;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:#fff;mix-blend-mode:difference}
/* colors for looks */
.l1 .base{--b1:#d9cfc4;--b2:#b9aa9b;--sk:#c99a7c;--sk2:#e2bca2;--c1:#1d1a1b;--c2:#3a3434}
.l1 .alt{--b1:#c98f86;--b2:#8d4f47;--sk:#c99a7c;--sk2:#e2bca2;--c1:#efe9e1;--c2:#d8cfc4}
.l2 .base{--b1:#b98a3e;--b2:#6e4f22;--sk:#8a5d43;--sk2:#b0826a;--c1:#efe2c9;--c2:#d6c3a3}
.l2 .alt{--b1:#1f2a2a;--b2:#0f1515;--sk:#8a5d43;--sk2:#b0826a;--c1:#b98a3e;--c2:#8c6526}
.l3 .base{--b1:#a6a99c;--b2:#6c7064;--sk:#e0b79c;--sk2:#f0d2bd;--c1:#7a2e2a;--c2:#5a201d}
.l3 .alt{--b1:#efe9e1;--b2:#d3c8bb;--sk:#e0b79c;--sk2:#f0d2bd;--c1:#121011;--c2:#2b2626}
.l4 .base{--b1:#2a2324;--b2:#121011;--sk:#b5846a;--sk2:#d4a68b;--c1:#c98f86;--c2:#a8716a}
.l4 .alt{--b1:#d9c27a;--b2:#a88a3a;--sk:#b5846a;--sk2:#d4a68b;--c1:#2a2324;--c2:#121011}
/* infinite gallery */
.gal{padding:12vh 0 14vh;overflow:hidden;cursor:grab;touch-action:pan-y;user-select:none;-webkit-user-select:none}
.gal.drag{cursor:grabbing}
.gal .top{display:flex;justify-content:space-between;align-items:end;padding:0 4vw 5vh}
.gal h2{margin:0;font-family:Gloock,serif;font-weight:400;font-size:clamp(36px,5vw,80px);letter-spacing:-.03em}
.gal .top span{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}
.strip{display:flex;gap:1.6vw;width:max-content;will-change:transform}
.strip a{flex:0 0 auto;width:clamp(200px,22vw,320px);transition:transform .6s var(--soft)}
.strip a:nth-child(3n+2){margin-top:6vh}
.strip .ph{aspect-ratio:3/4.2}
.strip .cap b{font-size:18px}
/* manifesto */
.man{padding:20vh 4vw;display:grid;place-items:center;text-align:center}
.man p{margin:0;max-width:18ch;font-family:Gloock,serif;font-size:clamp(36px,5.6vw,92px);line-height:1.02;letter-spacing:-.03em}
.man p .w{display:inline-block;opacity:.12;transition:opacity .6s}.man p .w.on{opacity:1}
.man small{display:block;margin-top:40px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
/* shop cta */
.shop{margin:0 4vw 8vh;padding:12vh 4vw;background:var(--ink);color:var(--bone);display:grid;grid-template-columns:1.4fr 1fr;gap:6vw;align-items:end}
.shop h2{margin:0;font-family:Gloock,serif;font-weight:400;font-size:clamp(44px,6vw,100px);line-height:.9;letter-spacing:-.03em}
.shop form{display:flex;border-bottom:1px solid #efe9e166}
.shop label{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.shop input{flex:1;background:none;border:0;color:var(--bone);font:inherit;font-size:17px;padding:16px 0}
.shop input::placeholder{color:#efe9e188}
.shop button{background:none;border:0;color:var(--bone);font:inherit;font-size:13px;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;padding:0 0 0 20px}
.shop p{color:#efe9e1a0;font-size:14px;line-height:1.6;margin:18px 0 0}
@media(max-width:800px){.shop{grid-template-columns:1fr}}
footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:14px;padding:4vh 4vw 6vh;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.reveal{opacity:0;transform:translateY(50px);transition:opacity 1.2s var(--soft),transform 1.2s var(--soft)}.reveal.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-delay:0s!important;transition-duration:.01ms!important}.lk:hover .base{filter:none}}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="warp" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence id="turb" type="fractalNoise" baseFrequency="0.008 0.02" numOctaves="2" seed="3"/><feDisplacementMap id="disp" in="SourceGraphic" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
<canvas id="silk" aria-hidden="true"></canvas>
<header><nav class="lft" aria-label="Collections" style="display:flex;gap:26px"><a href="#looks">Looks</a><a href="#gallery">Gallery</a></nav><b>SEVRINE</b><nav class="r" aria-label="Shop"><a href="#atelier">Atelier</a><a href="#shop">Shop</a></nav></header>
<main>
<section class="hero" aria-label="Introduction">
 <p class="note"><em>Autumn Winter 27.</em><br>Wool cut like water, silk that remembers the hand. Thirty-one looks made in our studio by the river.</p>
 <div class="season"><span>Collection 09</span><span>Thirty-one looks</span><span>Scroll</span></div>
 <h1 class="mega" aria-label="Sevrine"><span>S</span><span>E</span><span>V</span><span>R</span><span>I</span><span>N</span><span>E</span></h1>
</section>
<section class="looks" id="looks" aria-labelledby="lk-h">
 <h2 id="lk-h" class="reveal">Four looks, <i>two moods.</i></h2>
 <a class="lk l1 reveal" href="#shop"><div class="ph"><div class="lay base fig"></div><div class="lay alt fig"></div><span class="hint">Hover to turn</span></div><div class="cap"><b>Look 01 · Riverstone</b><span>Wool coat</span></div></a>
 <a class="lk l2 reveal" href="#shop"><div class="ph"><div class="lay base fig"></div><div class="lay alt fig"></div><span class="hint">Hover to turn</span></div><div class="cap"><b>Look 07 · Amber hour</b><span>Silk dress</span></div></a>
 <a class="lk l3 reveal" href="#shop"><div class="ph"><div class="lay base fig"></div><div class="lay alt fig"></div><span class="hint">Hover to turn</span></div><div class="cap"><b>Look 12 · Lichen</b><span>Cashmere set</span></div></a>
 <a class="lk l4 reveal" href="#shop"><div class="ph"><div class="lay base fig"></div><div class="lay alt fig"></div><span class="hint">Hover to turn</span></div><div class="cap"><b>Look 19 · Rose smoke</b><span>Tailored suit</span></div></a>
</section>
<section class="gal" id="gallery" aria-labelledby="gl-h" tabindex="0">
 <div class="top"><h2 id="gl-h">The full collection</h2><span>Drag or use arrow keys</span></div>
 <div class="strip" id="strip"></div>
</section>
<section class="man" id="atelier" aria-label="Atelier">
 <p id="man">We cut slowly, sew by hand, and make only what will still be loved in twenty years.</p>
 <small>The Sevrine atelier · Est. 2011</small>
</section>
<section class="shop" id="shop" aria-labelledby="sh-h">
 <h2 id="sh-h">Be first to the new collection.</h2>
 <div><form onsubmit="event.preventDefault();this.querySelector('button').textContent='Thank you'"><label for="em">Email address</label><input id="em" type="email" placeholder="Your email" required><button type="submit">Join</button></form><p>Early access to each drop, private fittings and studio sales. No more than one letter a month.</p></div>
</section>
</main>
<footer><span>Sevrine Atelier</span><span>Shipping worldwide</span><span>© Sevrine</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script type="x-shader/x-fragment" id="fs">
precision highp float;
uniform vec2 r;uniform float t,s;uniform vec2 m;
float fold(vec2 p){
 float a=sin(p.x*2.2+sin(p.y*1.4+t*.21)*1.6+t*.17);
 float b=sin(p.x*4.1-p.y*2.3+sin(p.x*1.1-t*.13)*2.+t*.11)*.5;
 float c=sin((p.x+p.y)*7.-t*.25)*.12;
 return a+b+c;}
void main(){
 vec2 uv=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y*1.6;
 p+=m*.15;p.y+=s*1.2;
 float e=.01;float f=fold(p);
 vec2 g=vec2(fold(p+vec2(e,0.))-f,fold(p+vec2(0.,e))-f)/e;
 vec3 n=normalize(vec3(-g*.35,1.));
 vec3 L=normalize(vec3(-.4,.6,.7));
 float dif=clamp(dot(n,L),0.,1.);
 float spec=pow(clamp(dot(reflect(-L,n),vec3(0,0,1)),0.,1.),24.);
 vec3 ivory=vec3(.937,.914,.882),blush=vec3(.86,.72,.68),shadow=vec3(.55,.49,.46);
 vec3 base=mix(ivory,blush,smoothstep(-.3,1.2,uv.x+uv.y*.4-s*.6)*.55);
 vec3 col=mix(shadow,base,.35+.65*dif)+spec*.22;
 col=mix(col,ivory,.25);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
document.querySelectorAll('.mega span').forEach((s,i)=>{s.style.animationDelay=(.1+i*.07)+'s';s.setAttribute('aria-hidden','true')});
// ---- WebGL silk background ----
const cv=document.getElementById('silk'),gl=cv.getContext('webgl',{antialias:false});
let run=false,raf=0,SP=0,MX=0,MY=0,TX=0,TY=0,t0=performance.now(),draw=null;
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),us=U('s'),um=U('m');
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5);cv.width=innerWidth*d;cv.height=innerHeight*d;gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',()=>{size();if(!run)draw(30)});
 draw=sec=>{const docH=document.documentElement.scrollHeight-innerHeight;SP+=((docH>0?scrollY/docH:0)-SP)*.06;MX+=(TX-MX)*.04;MY+=(TY-MY)*.04;gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,sec);gl.uniform1f(us,SP);gl.uniform2f(um,MX,MY);gl.drawArrays(gl.TRIANGLES,0,3)};
 draw(30);
}else cv.style.background='linear-gradient(135deg,#efe9e1,#e3cfc8 60%,#efe9e1)';
addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5;TY=.5-e.clientY/innerHeight},{passive:true});
if(RM&&draw)addEventListener('scroll',()=>draw(30),{passive:true});
// ---- hover distortion reveal on looks ----
const disp=document.getElementById('disp'),turb=document.getElementById('turb');let wobble=0,wob0=0;
document.querySelectorAll('.lk').forEach(a=>{
 a.addEventListener('pointerenter',e=>{const r=a.querySelector('.ph').getBoundingClientRect();a.style.setProperty('--x',e.clientX-r.left+'px');a.style.setProperty('--y',e.clientY-r.top+'px');wob0=performance.now();wobble=1});
 a.addEventListener('pointermove',e=>{const r=a.querySelector('.ph').getBoundingClientRect();a.style.setProperty('--x',e.clientX-r.left+'px');a.style.setProperty('--y',e.clientY-r.top+'px')},{passive:true});
});
// ---- infinite gallery ----
const LOOKS=[['02','Fog','#cfc6bb','#9b8f83','#2b2626'],['03','Ember','#b25c3f','#6b2c1c','#efe2c9'],['05','Moss','#7b8466','#4a5040','#efe9e1'],['08','Dune','#d9c08f','#a8884f','#3a2b1d'],['10','Ink','#25262d','#0d0d10','#c98f86'],['14','Pearl','#efe9e1','#cfc4b6','#6f6660'],['17','Clay','#c98f86','#8d4f47','#1d1a1b'],['21','Slate','#8b9198','#565c63','#efe9e1'],['24','Saffron','#d9a441','#9a6b1c','#121011'],['28','Night','#1c2233','#0b0f1a','#b98a3e']];
const strip=document.getElementById('strip');
const card=([n,nm,b1,b2,c1],hide)=>`<a href="#shop"${hide?' aria-hidden="true" tabindex="-1"':''} draggable="false"><div class="ph"><div class="lay fig" style="--b1:${b1};--b2:${b2};--sk:#c99a7c;--sk2:#e2bca2;--c1:${c1};--c2:${c1}cc"></div></div><div class="cap"><b>Look ${n} · ${nm}</b></div></a>`;
strip.innerHTML=LOOKS.map(l=>card(l)).join('')+LOOKS.map(l=>card(l,1)).join('');
const gal=document.getElementById('gallery');let X=0,V=0,drag=false,lx=0,galOn=false,moved=0;
gal.addEventListener('pointerdown',e=>{drag=true;moved=0;lx=e.clientX;gal.classList.add('drag');gal.setPointerCapture&&gal.setPointerCapture(e.pointerId)});
gal.addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-lx;lx=e.clientX;moved+=Math.abs(dx);X+=dx;V=dx;if(!run)paintStrip()});
const end=()=>{drag=false;gal.classList.remove('drag')};gal.addEventListener('pointerup',end);gal.addEventListener('pointercancel',end);
gal.addEventListener('click',e=>{if(moved>6){e.preventDefault();e.stopPropagation()}},true);
gal.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();V+=(e.key==='ArrowLeft'?1:-1)*30;X+=(e.key==='ArrowLeft'?1:-1)*120;if(!run)paintStrip()}});
function paintStrip(){const half=strip.scrollWidth/2||1;X=((X%half)-half)%half;const sk=Math.max(-8,Math.min(8,V*.25));strip.style.transform=`translate3d(${X}px,0,0) skewX(${RM?0:-sk}deg)`}
// ---- manifesto words ----
const man=document.getElementById('man');man.innerHTML=man.textContent.split(' ').map(w=>`<span class="w">${w}</span>`).join(' ');const mw=[...man.children];
function onScroll(){const r=man.getBoundingClientRect(),k=Math.min(1,Math.max(0,(innerHeight*.8-r.top)/(r.height+innerHeight*.3)));const n=Math.round(k*mw.length);mw.forEach((w,i)=>w.classList.toggle('on',i<n))}
addEventListener('scroll',onScroll,{passive:true});onScroll();
// ---- main loop (silk, gallery drift, hover wobble) ----
function loop(now){if(!run)return;const sec=(now-t0)/1000;if(draw)draw(sec);
 if(galOn){if(!drag){X-=.6;V*=.92;X+=V*.4}paintStrip()}
 if(wobble){const k=(now-wob0)/900;if(k>=1){wobble=0;disp.setAttribute('scale','0')}else{disp.setAttribute('scale',(Math.sin(k*Math.PI)*46).toFixed(1));turb.setAttribute('baseFrequency',`${(.008+k*.006).toFixed(4)} ${(.02+k*.01).toFixed(4)}`)}}
 raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden)return;run=true;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
new IntersectionObserver(e=>{galOn=e[0].isIntersecting}).observe(gal);
paintStrip();start();
// ---- reveals ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
