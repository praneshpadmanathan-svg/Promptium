# Quillon · AI startup landing page (Promptium theme)

> A dark AI product site floating over an endless glowing grid floor with light pulses racing toward you, a live streaming chat demo, odometer stats and a bento feature grid.

Source: https://promptium-jet.vercel.app/themes/neural-grid.md · Live site: https://promptium-jet.vercel.app/themes/neural-grid.html

Built-in animations: WebGL perspective grid floor with racing light pulses; Horizon glow that rises as you scroll; Headline words un-blur in; Streaming chat demo with typing dots and caret; Odometer number tickers; Bento cards with cursor-follow glow; Shield and timeline lines that draw in; Pulsing tile grid and live bar chart.

Sections: Hero with chat demo, Stats, Bento features, How it works, Waitlist call to action.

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
<title>Quillon · The teammate that reads everything</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300..700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{--bg:#06060b;--fg:#eeeefe;--mute:#8d8fb0;--line:#ffffff14;--v:#8b7bff;--c:#5ee7ff;--ease:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;color:var(--fg);font-family:Sora,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a,button{color:inherit;text-decoration:none;font:inherit}
a:focus-visible,button:focus-visible{outline:2px solid var(--c);outline-offset:3px}
.mono{font-family:"JetBrains Mono",monospace}
#grid{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:block;background:linear-gradient(#06060b 50%,#140f2e)}
.fade{position:fixed;inset:0;z-index:1;pointer-events:none;background:linear-gradient(180deg,#06060b00 30%,#06060b55 100%)}
nav{position:fixed;top:14px;left:50%;translate:-50% 0;z-index:20;display:flex;align-items:center;gap:30px;width:min(1180px,calc(100% - 28px));padding:10px 10px 10px 20px;border-radius:16px;background:#0b0b14b3;box-shadow:inset 0 0 0 1px var(--line);backdrop-filter:blur(18px) saturate(150%);-webkit-backdrop-filter:blur(18px) saturate(150%);font-size:14px}
nav .brand{display:flex;align-items:center;gap:10px;font-weight:600;letter-spacing:-.02em;font-size:17px}
nav .brand i{width:22px;height:22px;border-radius:7px;background:conic-gradient(from 200deg,var(--v),var(--c),var(--v));box-shadow:0 0 20px #8b7bff88;animation:spin 8s linear infinite}
nav .l{display:flex;gap:26px;color:#eeeefeaa;margin-left:auto}nav .l a:hover{color:var(--fg)}
nav .c{padding:10px 16px;border-radius:10px;background:var(--fg);color:var(--bg);font-weight:500}
@media(max-width:760px){nav .l{display:none}nav .c{margin-left:auto}}
@keyframes spin{to{transform:rotate(1turn)}}
main{position:relative;z-index:2}
section{position:relative;padding:16vh 6vw}
.wrap{width:min(1180px,100%);margin:0 auto}
.hero{min-height:100vh;padding-top:20vh;text-align:center}
.pill{display:inline-flex;align-items:center;gap:10px;padding:7px 14px 7px 8px;border-radius:999px;background:#ffffff0a;box-shadow:inset 0 0 0 1px var(--line);font-size:13px;color:#eeeefecc;animation:fade 1s var(--ease) both}
.pill b{padding:3px 8px;border-radius:999px;background:linear-gradient(90deg,var(--v),var(--c));color:#06060b;font-size:11px;font-weight:600}
h1{font-size:clamp(48px,8.4vw,128px);line-height:.95;letter-spacing:-.055em;font-weight:600;margin:28px auto 0;max-width:1100px}
h1 .w{display:inline-block;opacity:0;filter:blur(12px);transform:translateY(30px);animation:wIn 1.2s var(--ease) forwards}
h1 .g{background:linear-gradient(90deg,var(--v),var(--c) 60%,#c6f6ff);-webkit-background-clip:text;background-clip:text;color:transparent}
@keyframes wIn{to{opacity:1;filter:none;transform:none}}
@keyframes fade{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.lead{max-width:560px;margin:26px auto 0;color:#eeeefeb3;font-size:clamp(16px,1.5vw,18px);line-height:1.65;animation:fade 1.2s .4s var(--ease) both}
.cta{display:flex;gap:12px;justify-content:center;margin-top:34px;animation:fade 1.2s .5s var(--ease) both}
.btn{position:relative;display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 22px;border-radius:12px;font-weight:500;font-size:15px;transition:transform .5s var(--ease),box-shadow .5s}
.btn.p{background:linear-gradient(180deg,#fff,#dcdcff);color:#06060b;box-shadow:0 0 0 1px #fff3,0 10px 40px -10px #8b7bffaa}
.btn.p:hover{transform:translateY(-2px);box-shadow:0 0 0 1px #fff6,0 16px 60px -10px #5ee7ffaa}
.btn.g{box-shadow:inset 0 0 0 1px #ffffff26;background:#ffffff08}
.btn.g:hover{background:#ffffff12}
kbd{font-family:"JetBrains Mono",monospace;font-size:11px;padding:2px 6px;border-radius:5px;background:#0003;box-shadow:inset 0 0 0 1px #0002}
/* chat demo */
.demo{position:relative;margin:70px auto 0;width:min(860px,100%);border-radius:22px;padding:1px;background:linear-gradient(140deg,#8b7bff88,#ffffff14 30%,#ffffff08 70%,#5ee7ff77);animation:fade 1.4s .6s var(--ease) both;text-align:left}
.demo::before{content:"";position:absolute;inset:-60px -40px auto;height:200px;background:radial-gradient(closest-side,#8b7bff44,transparent);filter:blur(30px);z-index:-1}
.win{border-radius:21px;background:#0a0a14e6;backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);overflow:hidden}
.bar{display:flex;align-items:center;gap:8px;padding:14px 18px;border-bottom:1px solid var(--line);font-size:12px;color:var(--mute)}
.bar i{width:10px;height:10px;border-radius:50%;background:#ffffff1c}
.bar span{margin-left:10px}
.msgs{height:300px;padding:24px 26px;display:flex;flex-direction:column;gap:16px;overflow:hidden;font-size:15px;line-height:1.6}
.m{max-width:82%;padding:12px 16px;border-radius:14px}
.m.u{align-self:flex-end;background:#ffffff10;box-shadow:inset 0 0 0 1px var(--line)}
.m.a{align-self:flex-start;display:flex;gap:12px;padding-left:0}
.m.a::before{content:"";flex:none;width:26px;height:26px;border-radius:8px;background:conic-gradient(from 200deg,var(--v),var(--c),var(--v));margin-top:2px}
.m.a .tx{color:#eeeefedd}
.m.a .tx code{font-family:"JetBrains Mono",monospace;font-size:13px;padding:1px 6px;border-radius:5px;background:#8b7bff22;color:#d7d1ff}
.caret{display:inline-block;width:8px;height:17px;margin-left:2px;vertical-align:-3px;background:var(--c);animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.dots{display:inline-flex;gap:5px}.dots i{width:6px;height:6px;border-radius:50%;background:var(--mute);animation:dot 1s ease-in-out infinite}.dots i:nth-child(2){animation-delay:.15s}.dots i:nth-child(3){animation-delay:.3s}
@keyframes dot{50%{transform:translateY(-4px);background:var(--c)}}
.inp{display:flex;align-items:center;gap:10px;margin:0 18px 18px;padding:12px 14px;border-radius:12px;background:#ffffff08;box-shadow:inset 0 0 0 1px var(--line);font-size:14px;color:var(--mute)}
.inp b{margin-left:auto;width:30px;height:30px;border-radius:8px;display:grid;place-items:center;background:var(--fg);color:var(--bg);font-weight:600}
/* stats tickers */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border-radius:20px;overflow:hidden;box-shadow:inset 0 0 0 1px var(--line)}
.stat{padding:34px 28px;background:#08080fe6}
.tick{display:flex;font-size:clamp(40px,4.6vw,64px);font-weight:600;letter-spacing:-.04em;line-height:1;height:1em;overflow:hidden}
.tick .col{display:flex;flex-direction:column;transition:transform 2s var(--ease)}
.tick .col span{height:1em}
.tick .sfx{background:linear-gradient(var(--v),var(--c));-webkit-background-clip:text;background-clip:text;color:transparent}
.stat p{margin:14px 0 0;color:var(--mute);font-size:14px}
/* bento */
.lbl{font-family:"JetBrains Mono",monospace;font-size:12px;letter-spacing:.12em;color:var(--c);margin-bottom:18px;text-transform:uppercase}
h2{font-size:clamp(38px,5.6vw,80px);line-height:1;letter-spacing:-.05em;font-weight:600;margin:0}
h2 span{color:var(--mute)}
.bento{display:grid;grid-template-columns:repeat(6,1fr);grid-auto-rows:260px;gap:16px;margin-top:60px}
.cell{position:relative;border-radius:22px;padding:28px;background:#0b0b15d9;box-shadow:inset 0 0 0 1px var(--line);overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;isolation:isolate}
.cell::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(300px circle at var(--mx,50%) var(--my,-40%),#8b7bff22,transparent 60%);transition:opacity .4s}
.cell h3{margin:0 0 6px;font-size:20px;letter-spacing:-.03em;font-weight:600}
.cell p{margin:0;color:var(--mute);font-size:14px;line-height:1.55;max-width:360px}
.c1{grid-column:span 4;grid-row:span 2}.c2{grid-column:span 2}.c3{grid-column:span 2}.c4{grid-column:span 3}.c5{grid-column:span 3}
.viz{position:absolute;inset:0 0 40% 0;display:grid;place-items:center;z-index:-1}
.stack{position:relative;width:62%;height:70%}
.stack i{position:absolute;inset:0;border-radius:14px;background:#12122099;box-shadow:inset 0 0 0 1px #ffffff1a;animation:card 6s var(--ease) infinite}
.stack i::before{content:"";position:absolute;left:18px;right:40%;top:20px;height:8px;border-radius:4px;background:#ffffff22;box-shadow:0 18px 0 #ffffff12,60px 36px 0 #ffffff10}
.stack i:nth-child(1){transform:translate(-36px,30px) scale(.9);opacity:.4;animation-delay:-4s}.stack i:nth-child(2){transform:translate(-18px,15px) scale(.95);opacity:.7;animation-delay:-2s}.stack i:nth-child(3){box-shadow:inset 0 0 0 1px #8b7bff66,0 20px 60px -20px #8b7bff88}
@keyframes card{0%,100%{translate:0 0}50%{translate:0 -8px}}
.orbit{position:relative;width:130px;height:130px;border-radius:50%;border:1px dashed #ffffff22}
.orbit::before{content:"";position:absolute;inset:38%;border-radius:12px;background:conic-gradient(from 200deg,var(--v),var(--c),var(--v));box-shadow:0 0 30px #8b7bff88}
.orbit i{position:absolute;inset:0;animation:spin 7s linear infinite}.orbit i::after{content:"";position:absolute;top:-5px;left:50%;width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 12px var(--c)}
.orbit i:nth-child(2){animation-duration:11s;animation-direction:reverse}.orbit i:nth-child(2)::after{background:var(--v);box-shadow:0 0 12px var(--v)}
.sq{display:grid;grid-template-columns:repeat(8,18px);gap:8px}
.sq i{width:18px;height:18px;border-radius:5px;background:#ffffff0d;animation:lit 3.2s ease-in-out infinite}
@keyframes lit{0%,70%,100%{background:#ffffff0d}35%{background:#5ee7ff;box-shadow:0 0 12px #5ee7ff}}
.shield path{stroke-dasharray:300;stroke-dashoffset:300;transition:stroke-dashoffset 2.2s var(--ease)}
.in .shield path,.cell.in .shield path{stroke-dashoffset:0}
.lat{font-family:"JetBrains Mono",monospace;font-size:56px;font-weight:500;letter-spacing:-.04em}
.lat small{font-size:18px;color:var(--mute)}
.bars{display:flex;gap:6px;align-items:flex-end;height:60px;margin-top:10px}
.bars i{width:10px;border-radius:3px;background:linear-gradient(var(--c),var(--v));animation:bar 1.8s ease-in-out infinite;transform-origin:bottom}
@keyframes bar{50%{transform:scaleY(.35)}}
@media(max-width:900px){.stats{grid-template-columns:1fr 1fr}.bento{grid-template-columns:1fr;grid-auto-rows:240px}.bento .cell{grid-column:auto;grid-row:auto}.c1{grid-row:span 2}}
/* steps */
.steps{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:70px}
.steps svg{position:absolute;left:0;right:0;top:22px;width:100%;height:4px;overflow:visible}
.steps svg line{stroke:url(#lg);stroke-width:2;stroke-dasharray:1200;stroke-dashoffset:1200;transition:stroke-dashoffset 2.4s var(--ease)}
.steps.in svg line{stroke-dashoffset:0}
.step .k{position:relative;width:46px;height:46px;border-radius:14px;display:grid;place-items:center;background:#0b0b15;box-shadow:inset 0 0 0 1px #8b7bff66;font-family:"JetBrains Mono",monospace;font-size:14px;color:var(--c)}
.step h3{font-size:22px;letter-spacing:-.03em;margin:26px 0 10px;font-weight:600}
.step p{color:var(--mute);line-height:1.6;margin:0;font-size:15px}
@media(max-width:800px){.steps{grid-template-columns:1fr}.steps svg{display:none}}
.end{text-align:center;padding:22vh 6vw}
.end h2{font-size:clamp(48px,8vw,120px)}
.end p{color:var(--mute);margin:22px auto 36px;max-width:460px;line-height:1.6}
footer{position:relative;z-index:2;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding:26px 6vw 40px;border-top:1px solid var(--line);font-size:12px;color:var(--mute);background:#06060bcc}
.reveal{opacity:0;transform:translateY(36px);transition:opacity 1.1s var(--ease),transform 1.2s var(--ease)}
.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.reveal,h1 .w{opacity:1;transform:none;filter:none}.shield path,.steps svg line{stroke-dashoffset:0}}
</style>
</head>
<body>
<canvas id="grid" aria-hidden="true"></canvas><div class="fade" aria-hidden="true"></div>
<nav aria-label="Main"><a class="brand" href="#top"><i></i>Quillon</a><div class="l"><a href="#product">Product</a><a href="#how">How it works</a><a href="#start">Pricing</a></div><a class="c" href="#start">Get early access</a></nav>
<main id="top">
<section class="hero"><div class="wrap">
  <span class="pill"><b>NEW</b> Agents that work while you sleep</span>
  <h1 id="h1">The teammate that has <span class="g">read everything.</span></h1>
  <p class="lead">Quillon connects to your docs, tickets and threads, then answers questions, drafts replies and finishes the busywork before standup.</p>
  <div class="cta"><a class="btn p" href="#start">Start free <kbd>↵</kbd></a><a class="btn g" href="#product">Watch it think</a></div>
  <div class="demo" id="demo"><div class="win">
    <div class="bar" aria-hidden="true"><i></i><i></i><i></i><span class="mono">quillon / workspace</span></div>
    <div class="msgs" id="msgs" aria-live="polite"></div>
    <div class="inp" aria-hidden="true"><span>Ask about any doc, ticket or thread…</span><b>↑</b></div>
  </div></div>
</div></section>

<section><div class="wrap">
  <div class="stats reveal">
    <div class="stat"><div class="tick" data-v="4.2" data-s="M"></div><p>questions answered last month</p></div>
    <div class="stat"><div class="tick" data-v="11" data-s="h"></div><p>saved per person, per week</p></div>
    <div class="stat"><div class="tick" data-v="380" data-s="+"></div><p>tools it can read from</p></div>
    <div class="stat"><div class="tick" data-v="99.9" data-s="%"></div><p>uptime across all regions</p></div>
  </div>
</div></section>

<section id="product"><div class="wrap">
  <div class="lbl reveal">// product</div>
  <h2 class="reveal">One assistant.<br><span>Every corner of your work.</span></h2>
  <div class="bento">
    <div class="cell c1 reveal"><div class="viz"><div class="stack"><i></i><i></i><i></i></div></div><h3>Long memory</h3><p>Remembers decisions, owners and context across months, so nobody has to explain the project twice.</p></div>
    <div class="cell c2 reveal"><div class="viz"><div class="orbit"><i></i><i></i></div></div><h3>Background agents</h3><p>Hand off a task and get a finished draft back.</p></div>
    <div class="cell c3 reveal"><div class="viz"><div class="sq" id="sq"></div></div><h3>Reads your stack</h3><p>Docs, tickets, sheets and chat, all searchable.</p></div>
    <div class="cell c4 reveal"><div class="viz"><svg class="shield" width="90" height="104" viewBox="0 0 90 104" fill="none" aria-hidden="true"><path d="M45 4 84 18v30c0 26-17 44-39 52C23 92 6 74 6 48V18L45 4Z" stroke="#8b7bff" stroke-width="2"/><path d="m28 52 12 12 24-26" stroke="#5ee7ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div><h3>Private by default</h3><p>Your data stays in your workspace and is never used to train shared models.</p></div>
    <div class="cell c5 reveal"><div class="viz"><div style="text-align:center"><div class="lat">0.8<small>s</small></div><div class="bars" id="bars"></div></div></div><h3>Fast where it counts</h3><p>Median answer time across ten thousand daily questions.</p></div>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <div class="lbl reveal">// how it works</div>
  <h2 class="reveal">Live in an afternoon.</h2>
  <div class="steps reveal"><svg aria-hidden="true"><defs><linearGradient id="lg"><stop offset="0" stop-color="#8b7bff"/><stop offset="1" stop-color="#5ee7ff"/></linearGradient></defs><line x1="0" y1="2" x2="100%" y2="2"/></svg>
    <div class="step"><div class="k">01</div><h3>Connect your tools</h3><p>Sign in once and choose what Quillon may read. Nothing else is touched.</p></div>
    <div class="step"><div class="k">02</div><h3>Let it learn</h3><p>It maps people, projects and history in minutes, not weeks.</p></div>
    <div class="step"><div class="k">03</div><h3>Ask anything</h3><p>From the sidebar, a shortcut or a chat thread, wherever your team already works.</p></div>
  </div>
</div></section>

<section class="end" id="start"><div class="wrap">
  <div class="lbl reveal">// early access</div>
  <h2 class="reveal">Stop searching.<br><span class="g" style="background:linear-gradient(90deg,var(--v),var(--c));-webkit-background-clip:text;background-clip:text;color:transparent">Start asking.</span></h2>
  <p class="reveal">Free for teams of up to ten while we are in beta. No card needed.</p>
  <div class="reveal"><a class="btn p" href="#">Join the waitlist <kbd>↵</kbd></a></div>
</div></section>
</main>
<footer><span>Quillon Labs</span><span>A Promptium theme</span></footer>

<script type="x-shader/x-fragment" id="fs">
precision mediump float;
uniform vec2 r,m;uniform float t,s;
float h(float x){return fract(sin(x*91.7)*43758.5453);}
float ln(float v,float w){float d=abs(fract(v+.5)-.5);return 1.-smoothstep(0.,w,d);}
void main(){
 vec2 uv=(gl_FragCoord.xy-.5*r)/r.y;
 float hz=-.02+s*.22-m.y*.03;
 vec3 sky=mix(vec3(.025,.02,.06),vec3(.008,.008,.02),smoothstep(hz,hz+.6,uv.y));
 float glow=exp(-max(uv.y-hz,0.)*9.);
 sky+=vec3(.35,.25,.9)*glow*.35+vec3(.2,.7,.9)*exp(-abs(uv.y-hz)*60.)*.5;
 float ring=exp(-pow((length(vec2(uv.x,(uv.y-hz)*1.))-.42)/.006,2.))*step(hz,uv.y);
 sky+=vec3(.55,.45,1.)*ring*.5;
 vec3 col=sky;
 float dy=hz-uv.y;
 if(dy>0.){
  float z=.35/dy;float x=(uv.x+m.x*.05)*z;
  float zz=z+t*1.2;
  float w=.02+z*.018;
  float gx=ln(x,w),gz=ln(zz*.5,w*.5);
  float fog=exp(-z*.09);
  float id=floor(x+.5);float hp=h(id);
  float pz=mod(t*(4.+hp*6.)+hp*40.,40.);
  float pulse=step(.8,hp)*gx*exp(-abs(z-(40.-pz)*.6)*1.4);
  vec3 lc=mix(vec3(.55,.45,1.),vec3(.35,.9,1.),smoothstep(-2.,2.,x*.15));
  col=vec3(.01,.008,.025)+lc*(gx+gz)*.55*fog+vec3(.6,.95,1.)*pulse*1.6*fog;
  col+=vec3(.3,.2,.8)*exp(-dy*14.)*.35;
 }
 col*=1.-.25*dot(uv,uv);
 gl_FragColor=vec4(col,1.);
}
</script>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
// headline words
const h1=document.getElementById('h1');(function split(el,d){let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){f.append(w);return}const s=document.createElement('span');s.className='w';s.textContent=w;s.style.animationDelay=(d+i++*.07)+'s';f.append(s)});c.replaceWith(f)}else walk(c)})};walk(el)})(h1,.08);
// WebGL grid floor
const cv=document.getElementById('grid');let gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'})}catch(e){}
if(gl){
 const sh=(ty,src)=>{const o=gl.createShader(ty);gl.shaderSource(o,src);gl.compileShader(o);return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,document.getElementById('fs').textContent));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 const U=k=>gl.getUniformLocation(pr,k),ur=U('r'),ut=U('t'),us=U('s'),um=U('m');
 let SP=0,MX=0,MY=0,TX=0,TY=0,running=false,raf=0;const t0=performance.now()-8000;
 const draw=now=>{const tg=Math.min(1,scrollY/(innerHeight*1.4));SP+=(tg-SP)*.08;MX+=(TX-MX)*.05;MY+=(TY-MY)*.05;gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,RM?8:(now-t0)/1000);gl.uniform1f(us,SP);gl.uniform2f(um,MX,MY);gl.drawArrays(gl.TRIANGLES,0,3)};
 const size=()=>{const d=Math.min(devicePixelRatio||1,1.5);cv.width=Math.round(innerWidth*d);cv.height=Math.round(innerHeight*d);gl.viewport(0,0,cv.width,cv.height);draw(performance.now())};
 const loop=now=>{if(!running)return;draw(now);raf=requestAnimationFrame(loop)};
 const start=()=>{if(RM||running||document.hidden)return;running=true;raf=requestAnimationFrame(loop)},stop=()=>{running=false;cancelAnimationFrame(raf)};
 document.addEventListener('visibilitychange',()=>document.hidden?stop():start());addEventListener('resize',size);size();start();
 if(RM)addEventListener('scroll',()=>{SP=Math.min(1,scrollY/(innerHeight*1.4));draw(0)},{passive:true});
 addEventListener('pointermove',e=>{TX=e.clientX/innerWidth-.5;TY=.5-e.clientY/innerHeight},{passive:true});
}
// streaming chat demo
const convo=[
 ['What did we decide about the launch date?','In Tuesday\'s planning thread the team moved launch to <code>March 14</code> so QA has two more weeks. Priya owns the checklist and the blog post is drafted in the launch doc.'],
 ['Summarize open bugs for the mobile app','There are <code>7</code> open: 2 crash reports on older phones, 3 layout issues in settings and 2 sync delays. The crashes are tagged urgent and assigned to Leo.'],
 ['Draft a reply to the vendor about the invoice','Here is a draft: "Thanks for sending this over. We are reviewing line 4 against the original quote and will confirm by Friday." Want me to soften the tone?']];
const box=document.getElementById('msgs');let ci=0,alive=true,vis=true,timer=0;
const wait=ms=>new Promise(r=>{const go=()=>{if(vis&&!document.hidden)timer=setTimeout(r,ms);else setTimeout(go,300)};go()});
const add=(cls,html)=>{const d=document.createElement('div');d.className='m '+cls;d.innerHTML=html;box.append(d);while(box.children.length>4)box.firstChild.remove();return d};
async function play(){if(RM){add('u',convo[0][0]);add('a','<div class="tx">'+convo[0][1]+'</div>');return}
 while(alive){const [q,a]=convo[ci%convo.length];ci++;
  if(box.children.length>2){[...box.children].forEach(c=>c.remove())}
  add('u',q);await wait(500);const m=add('a','<div class="tx"><span class="dots"><i></i><i></i><i></i></span></div>');const tx=m.querySelector('.tx');await wait(900);
  const toks=a.split(/(<code>.*?<\/code>|\s+)/).filter(Boolean);let out='';
  for(const tk of toks){out+=tk;tx.innerHTML=out+'<span class="caret"></span>';if(!/^\s+$/.test(tk))await wait(38+Math.random()*40)}
  tx.innerHTML=out;await wait(3600)}}
play();
new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(document.getElementById('demo'));
// tickers
document.querySelectorAll('.tick').forEach(t=>{const v=t.dataset.v;[...v].forEach(ch=>{if(/\d/.test(ch)){const c=document.createElement('span');c.className='col';c.dataset.d=ch;c.innerHTML=[...Array(10).keys()].map(n=>`<span>${n}</span>`).join('');t.append(c)}else{const s=document.createElement('span');s.textContent=ch;t.append(s)}});const s=document.createElement('span');s.className='sfx';s.textContent=t.dataset.s;t.append(s);t.setAttribute('aria-label',v+t.dataset.s)});
const rollTicks=root=>root.querySelectorAll('.col').forEach((c,i)=>{c.style.transitionDelay=i*120+'ms';c.style.transform=`translateY(-${c.dataset.d*10}%)`});
// bento extras
const sq=document.getElementById('sq');for(let i=0;i<24;i++){const e=document.createElement('i');e.style.animationDelay=(-Math.random()*3.2).toFixed(2)+'s';sq.append(e)}
const bars=document.getElementById('bars');[40,70,55,90,35,60,80,45].forEach((h,i)=>{const e=document.createElement('i');e.style.height=h+'%';e.style.animationDelay=-i*.2+'s';bars.append(e)});
document.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('.cell');if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')},{passive:true});
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add('in');rollTicks(e.target);io.unobserve(e.target)}),{threshold:.2});
document.querySelectorAll('.reveal').forEach((el,i)=>{el.style.transitionDelay=(i%3)*90+'ms';io.observe(el)});
document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();t.scrollIntoView({behavior:RM?'auto':'smooth'})}));
</script>
</body>
</html>
```
