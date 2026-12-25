# Hollowpine · Game studio site (Promptium theme)

> An indie game studio site that opens on a swirling WebGL particle portal: the title boots up with RGB glitches, scrolling dives into the portal and through three parallax worlds that recolor it as you pass.

Source: https://promptium-jet.vercel.app/themes/gaming-studio.md · Live site: https://promptium-jet.vercel.app/themes/gaming-studio.html

Built-in animations: WebGL portal with a swirling ring, tunnel and streaming particles; Scroll zooms the camera into the portal; Portal colors shift to match each world; Glitch title with RGB split slices on a timer and hover; Layered parallax mountains and floating islands per world; Scrambled text on button hover; Game cards with tilt, glare and scanlines; Live HUD showing the current world; Counting studio stats.

Sections: Hero portal, Three worlds, Released games, Studio stats, Playtest call to action.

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
<title>Hollowpine · Independent game studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@400;500;600;700&family=Exo+2:wght@300..700&display=swap" rel="stylesheet">
<style>
:root{--bg:#05040a;--fg:#f1efff;--mute:#9b97b8;--a:#8b5cff;--b:#28f0c8;--c:#ff6a3d;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--fg);font-family:"Exo 2",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--b);outline-offset:3px}
#pt{position:fixed;inset:0;width:100%;height:100%;display:block;z-index:0}
nav{position:fixed;top:0;left:0;right:0;z-index:30;display:flex;justify-content:space-between;align-items:center;padding:18px 4vw;background:linear-gradient(#05040acc,transparent)}
nav b{font-family:"Chakra Petch",sans-serif;font-weight:700;letter-spacing:.2em;font-size:15px}
nav .l{display:flex;gap:28px;font-family:"Chakra Petch",sans-serif;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
nav .l a{color:var(--mute);transition:color .3s}nav .l a:hover{color:var(--b)}
@media(max-width:720px){nav .l{display:none}}
.cut{clip-path:polygon(12px 0,100% 0,100% calc(100% - 12px),calc(100% - 12px) 100%,0 100%,0 12px)}
.btn{display:inline-flex;align-items:center;gap:10px;padding:16px 28px;font-family:"Chakra Petch",sans-serif;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:14px;transition:transform .4s var(--ease),filter .4s}
.btn.p{background:var(--b);color:#05040a}.btn.p:hover{filter:drop-shadow(0 0 18px #28f0c8aa);transform:translateY(-2px)}
.btn.g{background:#ffffff12;box-shadow:inset 0 0 0 1px #ffffff33}.btn.g:hover{background:#ffffff22}
main{position:relative;z-index:2}
/* hero */
.hero{min-height:100vh;display:grid;place-items:center;text-align:center;padding:14vh 4vw}
.tag{font-family:"Chakra Petch",sans-serif;font-size:12px;letter-spacing:.4em;text-transform:uppercase;color:var(--b);opacity:0;animation:fade 1s .3s var(--ease) forwards}
.gl{position:relative;display:inline-block;margin:18px 0 0;font-family:"Chakra Petch",sans-serif;font-weight:700;font-size:clamp(56px,12vw,200px);line-height:.85;letter-spacing:-.02em;text-transform:uppercase}
.gl .t{display:inline-block;animation:boot 1.2s .4s steps(1) both}
.gl::before,.gl::after{content:attr(data-t);position:absolute;inset:0;pointer-events:none;opacity:0}
.gl::before{color:var(--c);transform:translateX(-3px)}.gl::after{color:var(--b);transform:translateX(3px)}
.gl.on::before{opacity:.85;animation:sl1 .45s steps(2) 1}.gl.on::after{opacity:.85;animation:sl2 .45s steps(2) 1}
.gl.on .t{animation:jit .45s steps(3) 1}
@keyframes boot{0%{opacity:0}10%{opacity:1}14%{opacity:0}22%{opacity:1}26%{opacity:.3}32%,100%{opacity:1}}
@keyframes sl1{0%{clip-path:inset(10% 0 70% 0);transform:translate(-8px,0)}33%{clip-path:inset(55% 0 20% 0);transform:translate(6px,0)}66%{clip-path:inset(80% 0 4% 0);transform:translate(-4px,0)}100%{clip-path:inset(0 0 100% 0)}}
@keyframes sl2{0%{clip-path:inset(60% 0 10% 0);transform:translate(8px,0)}33%{clip-path:inset(20% 0 60% 0);transform:translate(-6px,0)}66%{clip-path:inset(4% 0 84% 0);transform:translate(5px,0)}100%{clip-path:inset(0 0 100% 0)}}
@keyframes jit{0%{transform:translate(2px,-1px) skewX(4deg)}50%{transform:translate(-2px,1px) skewX(-3deg)}100%{transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.hero p{max-width:520px;margin:28px auto 0;font-size:18px;line-height:1.6;color:#f1efffcc;opacity:0;animation:fade 1s 1.2s var(--ease) forwards}
.hero .act{display:flex;gap:12px;justify-content:center;margin-top:34px;flex-wrap:wrap;opacity:0;animation:fade 1s 1.4s var(--ease) forwards}
.hud{position:absolute;bottom:4vh;left:4vw;right:4vw;display:flex;justify-content:space-between;font-family:"Chakra Petch",sans-serif;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
.hud b{color:var(--b);font-weight:500}
/* worlds */
.world{position:relative;min-height:120vh;overflow:hidden;display:flex;align-items:center;padding:0 6vw}
.world .sky{position:absolute;inset:0;background:var(--sky)}
.ly{position:absolute;left:-10%;right:-10%;bottom:-10%;height:70%;will-change:transform}
.ly.l1{height:78%;background:var(--m1);clip-path:polygon(0 60%,8% 40%,16% 52%,26% 22%,36% 46%,46% 30%,58% 54%,68% 18%,80% 44%,90% 32%,100% 50%,100% 100%,0 100%);opacity:.55}
.ly.l2{height:60%;background:var(--m2);clip-path:polygon(0 50%,12% 30%,22% 58%,34% 36%,44% 62%,56% 28%,66% 50%,78% 34%,88% 56%,100% 40%,100% 100%,0 100%)}
.ly.l3{height:34%;background:var(--m3);clip-path:polygon(0 40%,10% 60%,20% 30%,30% 56%,42% 40%,52% 66%,64% 34%,74% 58%,86% 38%,100% 60%,100% 100%,0 100%)}
.isle{position:absolute;width:14vw;max-width:200px;aspect-ratio:2/1.3;background:var(--m2);clip-path:polygon(0 20%,100% 20%,80% 60%,60% 100%,40% 70%,20% 55%);filter:drop-shadow(0 0 30px var(--glow));will-change:transform}
.isle::before{content:"";position:absolute;left:30%;top:0;width:12%;height:24%;background:var(--glow);box-shadow:0 0 30px var(--glow)}
.world .copy{position:relative;z-index:2;max-width:520px;padding:40px;background:#05040a99;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:inset 0 0 0 1px #ffffff1f}
.world:nth-of-type(odd) .copy{margin-left:auto}
.wn{font-family:"Chakra Petch",sans-serif;font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:var(--glow)}
.world h2{margin:12px 0 14px;font-family:"Chakra Petch",sans-serif;font-weight:700;font-size:clamp(36px,5vw,72px);line-height:.92;text-transform:uppercase}
.world p{margin:0 0 22px;color:#f1efffcc;line-height:1.65;font-size:16px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips span{padding:6px 12px;font-family:"Chakra Petch",sans-serif;font-size:12px;letter-spacing:.1em;text-transform:uppercase;background:#ffffff10;box-shadow:inset 0 0 0 1px #ffffff26}
.w1{--sky:linear-gradient(#1a0606,#4a120a 60%,#ff6a3d55);--m1:#6b1c10;--m2:#3a0d08;--m3:#170403;--glow:#ff6a3d}
.w2{--sky:linear-gradient(#03121a,#08364a 60%,#28f0c844);--m1:#0f4d5e;--m2:#082c38;--m3:#031118;--glow:#28f0c8}
.w3{--sky:linear-gradient(#0c0420,#2a0d5a 60%,#8b5cff55);--m1:#3d1a7a;--m2:#21104a;--m3:#0b0520;--glow:#c09bff}
/* games */
.games{padding:18vh 4vw}
.head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap}
.head h2{margin:0;font-family:"Chakra Petch",sans-serif;font-weight:700;font-size:clamp(36px,5vw,72px);text-transform:uppercase;line-height:.92}
.head p{margin:0;color:var(--mute);max-width:360px;line-height:1.6}
.gg{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:6vh;perspective:900px}
.gm{position:relative;display:block;padding:0;background:#0d0b18;box-shadow:inset 0 0 0 1px #ffffff1a;transition:transform .5s var(--ease);transform-style:preserve-3d}
.gm .art{position:relative;aspect-ratio:16/10;overflow:hidden;background:var(--art)}
.gm .art::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,#0000 0 2px,#0004 2px 3px);opacity:0;transition:opacity .3s}
.gm:hover .art::after,.gm:focus-visible .art::after{opacity:1}
.gm .art i{position:absolute;inset:0;background:radial-gradient(circle at var(--mx,50%) var(--my,50%),#ffffff40,transparent 40%);opacity:0;transition:opacity .3s}
.gm:hover .art i{opacity:1}
.gm .bd{padding:22px 22px 24px}
.gm h3{margin:0;font-family:"Chakra Petch",sans-serif;font-size:24px;text-transform:uppercase;letter-spacing:.02em}
.gm .st{display:flex;justify-content:space-between;margin-top:10px;font-size:13px;color:var(--mute)}
.gm .st b{color:var(--b);font-weight:500}
.g1{--art:radial-gradient(circle at 70% 40%,#ff6a3d,#5a1408 40%,#120303 70%)}
.g2{--art:conic-gradient(from 200deg at 30% 60%,#28f0c8,#0a3a4a,#05040a,#28f0c8)}
.g3{--art:linear-gradient(160deg,#8b5cff,#1b0b3a 60%),radial-gradient(circle,#fff,transparent)}
@media(max-width:900px){.gg{grid-template-columns:1fr}}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin:0 4vw;background:#ffffff1a}
.stats div{background:var(--bg);padding:40px 24px}
.stats b{display:block;font-family:"Chakra Petch",sans-serif;font-size:clamp(40px,5vw,72px);font-weight:700}
.stats span{color:var(--mute);font-size:14px}
@media(max-width:800px){.stats{grid-template-columns:1fr 1fr}}
.cta{text-align:center;padding:20vh 4vw}
.cta h2{margin:0 auto 30px;font-family:"Chakra Petch",sans-serif;font-weight:700;font-size:clamp(44px,8vw,130px);line-height:.88;text-transform:uppercase;max-width:12ch}
.cta h2 span{color:var(--b)}
footer{position:relative;z-index:2;padding:30px 4vw 40px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:13px;color:var(--mute);border-top:1px solid #ffffff14;background:var(--bg)}
.reveal{opacity:0;transform:translateY(40px);transition:opacity 1s var(--ease),transform 1s var(--ease)}.reveal.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;animation-delay:0s!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<canvas id="pt" aria-hidden="true"></canvas>
<nav aria-label="Main"><b>HOLLOWPINE</b><div class="l"><a href="#worlds">Worlds</a><a href="#games">Games</a><a href="#playtest">Playtest</a></div><a class="btn p cut" href="#playtest" style="padding:11px 18px;font-size:12px" data-scr>Join</a></nav>
<main>
<section class="hero" aria-label="Introduction">
 <div>
  <div class="tag">Independent game studio · Est. 2019</div>
  <h1 class="gl" id="gl" data-t="Step through"><span class="t">Step through</span></h1>
  <p>Hollowpine is a team of twenty-four makers building handcrafted worlds you can get lost in. Three games out, one more on the other side of the portal.</p>
  <div class="act"><a class="btn p cut" href="#games" data-scr>Our games</a><a class="btn g cut" href="#worlds">Explore the worlds</a></div>
 </div>
 <div class="hud" aria-hidden="true"><span>Portal <b id="pw">stable</b></span><span>World <b id="wd">01 / 03</b></span><span>Scroll to enter</span></div>
</section>
<div id="worlds">
<section class="world w1" aria-labelledby="w1h"><div class="sky"></div><div class="ly l1" data-s=".15"></div><div class="isle" style="left:12%;top:22%" data-s=".5"></div><div class="ly l2" data-s=".3"></div><div class="ly l3" data-s=".5"></div>
 <div class="copy reveal cut"><div class="wn">World 01</div><h2 id="w1h">Ember Wastes</h2><p>A desert of glass and old fire where the sand remembers every footstep. Survive the heat storms and rebuild the lantern towers.</p><div class="chips"><span>Survival</span><span>Open world</span><span>Co-op</span></div></div></section>
<section class="world w2" aria-labelledby="w2h"><div class="sky"></div><div class="ly l1" data-s=".15"></div><div class="isle" style="right:16%;top:18%" data-s=".6"></div><div class="isle" style="left:8%;top:40%;width:9vw" data-s=".35"></div><div class="ly l2" data-s=".3"></div><div class="ly l3" data-s=".5"></div>
 <div class="copy reveal cut"><div class="wn">World 02</div><h2 id="w2h">Tidal Spire</h2><p>A tower that rises out of a living sea. Each floor floods and drains with the tide, so every climb is a puzzle against time.</p><div class="chips"><span>Puzzle</span><span>Platformer</span><span>Solo</span></div></div></section>
<section class="world w3" aria-labelledby="w3h"><div class="sky"></div><div class="ly l1" data-s=".15"></div><div class="isle" style="left:60%;top:16%" data-s=".55"></div><div class="ly l2" data-s=".3"></div><div class="ly l3" data-s=".5"></div>
 <div class="copy reveal cut"><div class="wn">World 03 · In development</div><h2 id="w3h">Neon Hollow</h2><p>An underground city lit by mushrooms and stolen signs. Run with a crew of couriers and outpace the lamplighters.</p><div class="chips"><span>Action</span><span>Story</span><span>2027</span></div></div></section>
</div>
<section class="games" id="games" aria-labelledby="gh">
 <div class="head"><h2 id="gh" class="reveal">Released games</h2><p class="reveal">Handmade, fully released, no loot boxes. Played by more than four million people.</p></div>
 <div class="gg">
  <a class="gm g1 cut reveal" href="#playtest"><div class="art"><i></i></div><div class="bd"><h3>Ashlight</h3><div class="st"><span>Survival · 2021</span><b>96% positive</b></div></div></a>
  <a class="gm g2 cut reveal" href="#playtest"><div class="art"><i></i></div><div class="bd"><h3>Low Tide</h3><div class="st"><span>Puzzle · 2023</span><b>94% positive</b></div></div></a>
  <a class="gm g3 cut reveal" href="#playtest"><div class="art"><i></i></div><div class="bd"><h3>Small Hours</h3><div class="st"><span>Narrative · 2024</span><b>97% positive</b></div></div></a>
 </div>
</section>
<section class="stats reveal" aria-label="Studio numbers">
 <div><b data-n="24">0</b><span>Makers on the team</span></div><div><b data-n="4">0</b><span>Million players</span></div><div><b data-n="3">0</b><span>Games released</span></div><div><b data-n="11">0</b><span>Awards won</span></div>
</section>
<section class="cta" id="playtest" aria-labelledby="ph">
 <h2 id="ph" class="reveal">Play <span>Neon Hollow</span> first</h2>
 <a class="btn p cut reveal" href="#playtest" data-scr>Join the playtest</a>
</section>
</main>
<footer><span>Hollowpine Games</span><span>Made by hand in a converted mill</span><span>© Hollowpine</span><span><a href="https://promptium-jet.vercel.app/themes.html" style="color:inherit">A Promptium theme</a></span></footer>
<script type="x-shader/x-fragment" id="fs">
precision highp float;
uniform vec2 r,m;uniform float t,s;uniform vec3 c1,c2;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
void main(){
 vec2 uv=(gl_FragCoord.xy-.5*r)/r.y;uv-=m*.05;
 float zoom=1.+s*3.;uv/=zoom;
 float R=length(uv),a=atan(uv.y,uv.x);
 float rr=.28;
 float tun=n(vec2(a*3./6.2832*6.,.35/max(R,.02)+t*.8))*n(vec2(a*6./6.2832*6.+t*.3,.6/max(R,.02)+t*.5));
 vec3 col=mix(c1,c2,tun)*tun*1.6*smoothstep(rr*1.05,rr*.2,R);
 float sw=n(vec2(a*4.+t*1.4-R*12.,R*20.-t*2.));
 float ring=exp(-pow((R-rr)/(.018+sw*.03),2.));
 col+=mix(c2,vec3(1.),.35)*ring*(1.2+sw);
 col+=c1*exp(-pow((R-rr)/.12,2.))*.35;
 for(int k=0;k<3;k++){
  float fk=float(k);
  float sc=18.+fk*14.;
  vec2 q=vec2(a/6.2832*sc,log(max(R,.001))*sc*.35+t*(1.2+fk*.4));
  vec2 id=floor(q),f=fract(q)-.5;float hv=h(id+fk*13.);
  float p=step(.86,hv)*smoothstep(.12,.0,length(f-(vec2(h(id+3.),h(id+7.))-.5)*.6));
  col+=mix(c2,vec3(1.),hv)*p*smoothstep(rr*.6,rr*1.1,R)*smoothstep(1.4,.3,R)*.9;
 }
 col+=c1*.05/max(R,.08);
 col*=smoothstep(1.6,.2,R)*.9+.1;
 col=1.-exp(-col*1.3);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
// ---- WebGL particle portal; colors shift per world ----
const cv=document.getElementById('pt'),gl=cv.getContext('webgl',{antialias:false});
const PAL=[[[.55,.36,1.],[.16,.94,.78]],[[1.,.42,.24],[1.,.8,.4]],[[.16,.94,.78],[.3,.6,1.]],[[.55,.36,1.],[.95,.6,1.]]];
let run=false,raf=0,SP=0,MX=0,MY=0,TX=0,TY=0,C1=PAL[0][0].slice(),C2=PAL[0][1].slice(),wi=0,t0=performance.now(),draw=null;
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),us=U('s'),um=U('m'),u1=U('c1'),u2=U('c2');
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5);cv.width=innerWidth*d;cv.height=innerHeight*d;gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',()=>{size();if(!run)draw(12)});
 draw=sec=>{const tgt=Math.min(1,scrollY/(innerHeight||1));SP+=(tgt-SP)*.08;MX+=(TX-MX)*.05;MY+=(TY-MY)*.05;
  const [a,b]=PAL[wi];for(let i=0;i<3;i++){C1[i]+=(a[i]-C1[i])*.04;C2[i]+=(b[i]-C2[i])*.04}
  gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,sec);gl.uniform1f(us,SP);gl.uniform2f(um,MX,MY);gl.uniform3fv(u1,C1);gl.uniform3fv(u2,C2);gl.drawArrays(gl.TRIANGLES,0,3)};
 draw(12);
}else cv.style.background='radial-gradient(circle,#05040a 18%,#28f0c8 20%,#8b5cff 24%,#05040a 50%)';
addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5;TY=.5-e.clientY/innerHeight},{passive:true});
// ---- glitch title on a timer and on hover ----
const g=document.getElementById('gl');
function glitch(){if(RM)return;g.classList.remove('on');void g.offsetWidth;g.classList.add('on')}
setTimeout(glitch,1700);setInterval(()=>{if(!document.hidden&&Math.random()<.6)glitch()},3600);
g.addEventListener('pointerenter',glitch);
// ---- scramble text on buttons ----
const CH='!<>-_\\/[]{}=+*^?#ABCDEF0123456789';
document.querySelectorAll('[data-scr]').forEach(b=>{const txt=b.textContent;b.setAttribute('aria-label',txt);b.addEventListener('pointerenter',()=>{if(RM)return;let f=0;const id=setInterval(()=>{b.textContent=[...txt].map((c,i)=>i<f/2||c===' '?c:CH[Math.floor(Math.random()*CH.length)]).join('');if(++f>txt.length*2){clearInterval(id);b.textContent=txt}},28)})});
// ---- parallax worlds and HUD ----
const worlds=[...document.querySelectorAll('.world')],lys=[...document.querySelectorAll('[data-s]')],wd=document.getElementById('wd'),pw=document.getElementById('pw');
function para(){let cur=0;worlds.forEach((w,i)=>{const r=w.getBoundingClientRect();if(r.top<innerHeight*.5&&r.bottom>innerHeight*.5)cur=i+1});
 wi=cur;wd.textContent=String(Math.max(1,cur)).padStart(2,'0')+' / 03';pw.textContent=cur?'open':'stable';
 if(RM)return;lys.forEach(el=>{const w=el.closest('.world'),r=w.getBoundingClientRect(),c=r.top+r.height/2-innerHeight/2;el.style.transform=`translate3d(0,${(c*(+el.dataset.s)).toFixed(1)}px,0)`})}
addEventListener('scroll',()=>{para();if(!run&&draw)draw(12)},{passive:true});para();
// ---- game card glare and tilt ----
document.querySelectorAll('.gm').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');if(!RM)c.style.transform=`rotateY(${(x-.5)*12}deg) rotateX(${(.5-y)*10}deg)`});c.addEventListener('pointerleave',()=>c.style.transform='')});
// ---- loop ----
function loop(now){if(!run)return;if(draw)draw((now-t0)/1000);raf=requestAnimationFrame(loop)}
const start=()=>{if(RM||run||document.hidden)return;run=true;raf=requestAnimationFrame(loop)},stop=()=>{run=false;cancelAnimationFrame(raf)};
document.addEventListener('visibilitychange',()=>document.hidden?stop():start());start();
// ---- reveals and counters ----
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');io.unobserve(el);
 el.querySelectorAll('[data-n]').forEach(b=>{const to=+b.dataset.n,t1=performance.now();(function s(t){const k=RM?1:Math.min(1,(t-t1)/1500),v=Math.round(to*(1-Math.pow(1-k,3)));b.textContent=v+(b.dataset.n==='4'?'M':'');if(k<1)requestAnimationFrame(s)})(t1)})}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*100+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
