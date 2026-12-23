from fx1 import fx
from fx3 import shader, P
from fx5 import css, LP
from fx7 import TP, H, letters

S = [
("metaballs-neon","Neon Metaballs","Glowing neon blobs that merge into one another as they drift.",["neon","metaballs"],
 "float f=0.;for(int i=0;i<5;i++){float fi=float(i);vec2 c=vec2(sin(t*.7+fi*1.3),cos(t*.5+fi*2.1))*.7;f+=.08/length(uv-c);}col=pal(f*.3+t*.1,vec3(.5),vec3(.5),vec3(1),vec3(.3,.2,.2))*smoothstep(.6,1.,f)+vec3(.02);"),
("sdf-shapes","Morphing Shapes","A soft shape that morphs between a circle, a box and a star.",["sdf","geometry"],
 "float a=atan(uv.y,uv.x),r0=length(uv);float k=.5+.5*sin(t);float star=.45+.12*cos(a*5.+t);float box=max(abs(uv.x),abs(uv.y));float d=mix(r0-star,box-.45,k);col=mix(vec3(1.,.4,.3),vec3(.3,.5,1.),k)*smoothstep(.01,-.01,d)+vec3(.9,.8,1.)*.02/abs(d);"),
("truchet","Truchet Maze","An endless tiled maze of quarter arcs that slowly flips and flows.",["pattern","maze"],
 "vec2 p=uv*5.+t*.2;vec2 i=floor(p),f=fract(p);if(h(i+floor(t*.3))>.5)f.x=1.-f.x;float d=min(abs(length(f)-.5),abs(length(f-1.)-.5));col=vec3(.95,.9,.8)*smoothstep(.06,.04,d)+vec3(.08,.07,.12);"),
("scan-grid-radar","Radar Sweep","A green radar screen with a rotating sweep and fading blips.",["sci-fi","radar"],
 "float a=atan(uv.y,uv.x),r0=length(uv);float sw=mod(a-t*1.5,6.2832);float beam=exp(-sw*3.)*step(r0,.9);float rings=smoothstep(.01,0.,abs(fract(r0*4.)-.5)-.48);vec2 b=floor(uv*6.);float blip=step(.96,h(b))*exp(-mod(atan(b.y,b.x)-t*1.5,6.2832)*2.)*step(r0,.9);col=vec3(.1,1.,.4)*(beam*.7+rings*.25+blip)+vec3(0,.04,.02);"),
("light-beams","God Rays","Soft beams of light falling through haze from above.",["light","atmosphere"],
 "float a=uv.x*.6+.0;float rays=0.;for(int i=0;i<6;i++){float fi=float(i);rays+=smoothstep(.06,.0,abs(fract(uv.x*.8+uv.y*.3+fi*.17+sin(t*.2+fi)*.05)-.5)-.4)*.25;}col=mix(vec3(.05,.08,.15),vec3(.9,.85,.6),rays*(uv.y*.5+.5))+fbm(uv*3.+t*.1)*.06;"),
("glitch-shader","Signal Glitch","A gradient screen that tears into horizontal glitch bands now and then.",["glitch","retro"],
 "vec2 p=uv;float band=floor(p.y*20.);float g=step(.92,h(vec2(band,floor(t*2.))))*step(.5,fract(t*.25))*smoothstep(0.,.3,fract(t*2.));p.x+=g*(h(vec2(band,floor(t*2.)))-.5)*.3;col=vec3(pal(p.x*.3+.5,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67)).r,pal(p.x*.3+.52,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67)).g,pal(p.x*.3+.48,vec3(.5),vec3(.5),vec3(1),vec3(0,.33,.67)).b)*(.9+.1*sin(gl_FragCoord.y*2.));"),
("raymarch-sphere","Glossy Sphere","A raymarched 3D sphere with soft lighting that orbits the pointer.",["3d","raymarching"],
 "vec3 ro=vec3(0,0,-3),rd=normalize(vec3(uv,1.5));float d=0.;vec3 p;for(int i=0;i<64;i++){p=ro+rd*d;float s=length(p)-1.+.05*sin(p.x*6.+t*2.)*sin(p.y*6.+t);if(s<.001||d>10.)break;d+=s;}if(d<10.){vec3 n=normalize(p);vec3 l=normalize(vec3((m.x-.5)*4.,(m.y-.5)*4.,-2.));float df=max(dot(n,l),0.),sp=pow(max(dot(reflect(-l,n),-rd),0.),40.);col=mix(vec3(.2,.1,.4),vec3(.4,.7,1.),df)+sp;}else col=vec3(.03,.03,.06)+.05*uv.y;"),
("ripple-grid","Grid Distortion","A clean grid bent by a moving lens of distortion.",["grid","distortion"],
 "vec2 c=vec2(sin(t*.7),cos(t*.5))*.6;float d=length(uv-c);vec2 p=uv+(uv-c)*.35*exp(-d*d*4.);vec2 f=abs(fract(p*6.)-.5);col=vec3(.9)*smoothstep(.03,.0,min(f.x,f.y))+vec3(.06);"),
("sunrise","Sunrise","A sun rising over a calm horizon, colors warming as it climbs.",["sky","warm"],
 "float k=.5+.5*sin(t*.3);vec2 s=vec2(0.,-.5+k*.8);vec3 sky=mix(vec3(.1,.1,.3),vec3(1.,.6,.4),k)*(1.-uv.y*.3);col=sky+vec3(1.,.8,.4)*.03/length(uv-s);if(uv.y<-.3)col=mix(vec3(.05,.08,.15),col*.5,.4+.3*sin(uv.y*80.+t*2.)*exp(-abs(uv.x-s.x)*3.));"),
("crystal","Crystal Facets","Shifting faceted shards that catch the light like cut glass.",["geometric","premium"],
 "vec2 p=uv*2.;float v=0.;for(int i=0;i<4;i++){float fi=float(i);vec2 dir=vec2(cos(fi*1.7+t*.1),sin(fi*1.7+t*.1));v+=step(0.,dot(p,dir)+sin(fi*3.+t*.2)*.5)*.25;}col=pal(v+t*.03,vec3(.6),vec3(.4),vec3(1),vec3(.6,.7,.8));"),
("smoke","Smoke","Wisps of soft gray smoke curling upward.",["atmosphere","noise"],
 "vec2 p=uv*1.5-vec2(0,t*.15);float v=fbm(p+fbm(p*1.5+t*.1)*1.5);col=vec3(.05)+vec3(.8)*pow(v,3.)*1.5*(1.-uv.y*.3);"),
("waves-lines","Line Waves","Dozens of thin horizontal lines rippling like a sound wave.",["minimal","lines"],
 "float y=uv.y*20.;float i=floor(y),f=fract(y);float off=sin(uv.x*3.+t*2.+i*.4)*.4*exp(-uv.x*uv.x);col=vec3(1.)*smoothstep(.06,.0,abs(f-.5-off*.5))*(.4+.6*h(vec2(i)));"),
]
for slug,name,summary,tags,body in S:
    fx(slug,name,"Shaders",summary+" WebGL, one fragment shader.",["webgl","shader"]+tags,P,shader(body))

T = [
("typing-code","Typing Code","A code editor that types out a snippet with syntax colors.",
 '<pre id="c"></pre>',"pre{font:2.6vmin/1.6 ui-monospace,Menlo,monospace;margin:0 6vw;color:#c9d1d9;white-space:pre}.k{color:#ff7b72}.s{color:#a5d6ff}.f{color:#d2a8ff}.cur{display:inline-block;width:.55em;height:1.1em;vertical-align:-.15em;background:#58a6ff;animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}","#0d1117"),
("gradient-stroke-text","Gradient Stroke","Outlined letters with a moving gradient running through the stroke.",
 '<svg viewBox="0 0 600 160" width="90%"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#ff375f"/><stop offset=".5" stop-color="#5e5ce6"/><stop offset="1" stop-color="#64d2ff"/><animateTransform attributeName="gradientTransform" type="translate" values="-1;1" dur="3s" repeatCount="indefinite"/></linearGradient></defs><text x="50%" y="62%" text-anchor="middle" font-size="130" font-weight="800" fill="none" stroke="url(#g)" stroke-width="3" font-family="-apple-system,system-ui,sans-serif" letter-spacing="-5">Vision</text></svg>',""),
("handwrite-svg","Handwriting Draw","A signature-style word that draws itself stroke by stroke.",
 '<svg viewBox="0 0 400 140" width="80%"><path d="M20 100 C40 20 60 20 60 100 M60 60 C80 40 100 40 100 70 C100 100 70 100 80 70 M120 60 C120 100 150 100 150 60 L150 100 M170 100 L170 55 C180 45 200 45 200 60 M220 60 C210 80 220 100 240 90 C260 80 250 50 230 60 M270 30 L270 100 M260 55 L290 55 M310 60 C300 80 310 100 330 95 C350 85 345 55 325 60 C345 60 360 70 380 50" fill="none" stroke="#1d1d1f" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" pathLength="1" class="p"/></svg>',
 ".p{stroke-dasharray:1;stroke-dashoffset:1;animation:dr 3.5s ease-in-out infinite}@keyframes dr{60%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}","#fdfcf8","#1d1d1f"),
("char-flip","Flip Board Text","Letters flip through characters like an airport departures board.",
 '<h1 id="t"></h1>',H+"h1{font:700 10vmin ui-monospace,Menlo,monospace;letter-spacing:.05em;display:flex;gap:.12em}h1 span{background:#1c1c1e;color:#ffd60a;padding:.05em .12em;border-radius:.08em;box-shadow:inset 0 -.5em 0 #ffffff08}","#000"),
("text-gradient-hover","Spotlight Text","A big dark headline where a spotlight of color follows the pointer through the letters.",
 '<h1 id="t">Illuminate</h1>',H+"h1{font-size:16vmin;color:transparent;background:radial-gradient(circle 22vmin at var(--x,50%) var(--y,50%),#ffd60a,#ff375f 40%,#2c2c2e 70%) fixed;-webkit-background-clip:text;background-clip:text}","#000"),
("stagger-lines","Line by Line","A paragraph whose lines slide in one after another with a mask.",
 '<div class="ln"><p><span>Designed to be loved.</span></p><p><span>Engineered to last.</span></p><p><span>Built for everyone.</span></p></div>',".ln p{margin:0;overflow:hidden;font-size:8vmin;font-weight:700;letter-spacing:-.04em;line-height:1.15}.ln span{display:block;transform:translateY(105%);animation:u 4s cubic-bezier(.2,.8,.2,1) infinite}.ln p:nth-child(2) span{animation-delay:.12s}.ln p:nth-child(3) span{animation-delay:.24s}@keyframes u{15%,85%{transform:none}100%{transform:translateY(-105%)}}","#fff","#1d1d1f"),
("number-ticker","Number Ticker","Digits roll vertically like a mechanical counter to show a changing price.",
 '<div class="tk" id="k"></div>',".tk{display:flex;font-size:16vmin;font-weight:700;letter-spacing:-.04em;height:1.1em;overflow:hidden;font-variant-numeric:tabular-nums}.tk .col{display:flex;flex-direction:column;transition:transform 1s cubic-bezier(.3,1.1,.4,1)}.tk .col span{height:1.1em;line-height:1.1em}","#fff","#1d1d1f"),
("glow-pulse-text","Glow Pulse","Text with a slow, breathing neon glow in soft blue.",
 '<h1>Calm</h1>',H+"h1{font-size:20vmin;color:#e8f4ff;animation:g 3s ease-in-out infinite}@keyframes g{0%,100%{text-shadow:0 0 10px #4fa8ff55}50%{text-shadow:0 0 20px #4fa8ff,0 0 60px #4fa8ff,0 0 120px #4fa8ff88}}","#040a14"),
("mask-video-text","Image Fill Text","Big letters filled with a slowly moving colorful image.",
 '<h1>OCEAN</h1>',H+"h1{font-size:24vmin;font-weight:900;color:transparent;background:radial-gradient(circle at 30% 30%,#a8f0ff,transparent 30%),linear-gradient(170deg,#0077be,#00b4d8 40%,#90e0ef 60%,#023e8a) 0 0/200% 200%;-webkit-background-clip:text;background-clip:text;animation:m 8s ease-in-out infinite alternate}@keyframes m{to{background-position:100% 100%}}","#f4fbff"),
("bounce-in-letters","Bounce In","Letters drop in from above and land with a playful bounce.",
 f'<h1>{letters("Bouncy!")}</h1>',H+"h1{font-size:16vmin;color:#ff375f}.l{display:inline-block;animation:bi 3s cubic-bezier(.3,1.6,.5,1) infinite;animation-delay:calc(var(--i)*.07s)}@keyframes bi{0%{transform:translateY(-120%);opacity:0}25%,85%{transform:none;opacity:1}100%{opacity:0}}","#fff4f6"),
]
for slug,name,summary,html,style,*rest in T:
    code = css(html,style,*rest)
    if slug=="typing-code":
        code += "<script>const C=[['k','const '],['','fx = '],['f','animate'],['','({\\n  '],['','duration: '],['s','600'],['',',\\n  '],['','easing: '],['s',\"'ease-out'\"],['','\\n});']],el=document.getElementById('c');async function run(){el.innerHTML='';for(const[c,s]of C){const sp=document.createElement('span');if(c)sp.className=c;el.appendChild(sp);for(const ch of s){sp.textContent+=ch;await new Promise(r=>setTimeout(r,45))}}el.insertAdjacentHTML('beforeend','<i class=cur></i>');await new Promise(r=>setTimeout(r,2000));run()}run()</script>\n"
    if slug=="char-flip":
        code += "<script>const W=['LONDON','TOKYO','PARIS','SYDNEY'],A='ABCDEFGHIJKLMNOPQRSTUVWXYZ ',el=document.getElementById('t');let cur='      ';el.innerHTML=[...cur].map(()=>'<span>&nbsp;</span>').join('');const S=el.children;let w=0;function to(word){word=word.padEnd(6);[...word].forEach((ch,i)=>{let k=0;const id=setInterval(()=>{if(k++>6+i*2){S[i].textContent=ch===' '?'\\u00a0':ch;clearInterval(id)}else S[i].textContent=A[Math.random()*26|0]},50)})}to(W[0]);setInterval(()=>to(W[++w%W.length]),2600)</script>\n"
    if slug=="text-gradient-hover":
        code += "<script>let auto=true;addEventListener('pointermove',e=>{auto=false;document.body.style.setProperty('--x',e.clientX+'px');document.body.style.setProperty('--y',e.clientY+'px')});(function l(t){if(auto){document.body.style.setProperty('--x',innerWidth/2+Math.sin(t/700)*innerWidth*.35+'px');document.body.style.setProperty('--y',innerHeight/2+'px');requestAnimationFrame(l)}})(0)</script>\n"
    if slug=="number-ticker":
        code += "<script>const k=document.getElementById('k');function show(v){const s='$'+v.toLocaleString();k.innerHTML=[...s].map(ch=>/\\d/.test(ch)?`<div class=col style=\"transform:translateY(-${ch*1.1}em)\">${[...'0123456789'].map(d=>`<span>${d}</span>`).join('')}</div>`:`<span>${ch}</span>`).join('')}let v=1299;show(v);setInterval(()=>{v=1000+Math.random()*8999|0;const cols=k.querySelectorAll('.col'),s=String(v).padStart(4,'0');if(cols.length===4)cols.forEach((c,i)=>c.style.transform=`translateY(-${s[i]*1.1}em)`);else show(v)},2000)</script>\n"
    fx(slug,name,"Text",summary,["text","typography"],TP,code)

LD = [
("dots-trail-loader","Comet Dots","Dots chasing each other around a circle, shrinking like a comet's tail.",
 '<div class="l">'+''.join(f'<i style="--i:{i}"></i>' for i in range(10))+'</div>',".l{position:relative;width:70px;height:70px;animation:r 1.2s linear infinite}.l i{position:absolute;left:30px;top:0;width:10px;height:10px;border-radius:50%;background:#64d2ff;transform-origin:5px 35px;transform:rotate(calc(var(--i)*-24deg)) scale(calc(1 - var(--i)*.08));opacity:calc(1 - var(--i)*.09)}@keyframes r{to{transform:rotate(1turn)}}"),
("bar-bounce","Stretch Bars","Three bars stretching and squashing in a quick, springy rhythm.",
 '<div class="l"><i></i><i></i><i></i></div>',".l{display:flex;gap:7px;height:50px;align-items:center}.l i{width:8px;height:50px;border-radius:4px;background:#ff9f0a;animation:s 1s cubic-bezier(.5,0,.5,1) infinite}.l i:nth-child(2){animation-delay:.15s}.l i:nth-child(3){animation-delay:.3s}@keyframes s{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}"),
("ripple-loader","Ripple Squares","Rounded squares expanding outward one inside another.",
 '<div class="l"><i></i><i></i></div>',".l{position:relative;width:70px;height:70px}.l i{position:absolute;inset:0;border:3px solid #bf5af2;border-radius:16px;animation:rp 1.6s cubic-bezier(0,.2,.8,1) infinite;opacity:0}.l i+i{animation-delay:-.8s}@keyframes rp{0%{transform:scale(.1);opacity:1}100%{transform:scale(1);opacity:0}}"),
("planet-loader","Planet Orbit","A tiny moon circling a glowing planet with a tilted ring.",
 '<div class="l"><i></i></div>',".l{position:relative;width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#ffd60a,#ff9f0a);box-shadow:0 0 30px #ff9f0a88}.l::before{content:'';position:absolute;inset:-26px;border-radius:50%;border:1.5px solid #ffffff33;transform:rotateX(70deg)}.l i{position:absolute;inset:-26px;animation:r 2s linear infinite}.l i::after{content:'';position:absolute;top:50%;left:-5px;width:10px;height:10px;border-radius:50%;background:#64d2ff}@keyframes r{to{transform:rotate(1turn)}}"),
("text-dots-loader","Thinking Dots","A chat-style 'thinking' bubble with three softly pulsing dots.",
 '<div class="b"><i></i><i></i><i></i></div>',".b{display:flex;gap:6px;padding:16px 20px;border-radius:22px 22px 22px 6px;background:#e9e9eb}.b i{width:10px;height:10px;border-radius:50%;background:#8e8e93;animation:p 1.2s infinite}.b i:nth-child(2){animation-delay:.2s}.b i:nth-child(3){animation-delay:.4s}@keyframes p{0%,60%,100%{opacity:.3;transform:none}30%{opacity:1;transform:scale(1.2)}}","#fff","#000"),
("progress-steps","Step Progress","A multi-step progress tracker filling from one step to the next.",
 '<div class="pg">'+''.join(f'<i style="--i:{i}">{i+1}</i>' for i in range(4))+'<b></b></div>',".pg{position:relative;display:flex;justify-content:space-between;width:min(80vw,320px)}.pg::before,.pg b{content:'';position:absolute;left:18px;right:18px;top:17px;height:3px;background:#3a3a3c}.pg b{background:#30d158;transform-origin:left;animation:f 4s steps(4) infinite}.pg i{position:relative;z-index:1;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-style:normal;background:#3a3a3c;animation:c 4s steps(1) infinite;animation-delay:calc(var(--i)*1s - 4s)}@keyframes f{from{transform:scaleX(0)}to{transform:scaleX(1.33)}}@keyframes c{0%{background:#30d158}100%{background:#30d158}}"),
("circle-progress","Circular Progress","A ring that fills up to 100 percent with a counting number in the middle.",
 '<div class="w"><svg viewBox="0 0 100 100" width="140"><circle cx="50" cy="50" r="42" fill="none" stroke="#2c2c2e" stroke-width="8"/><circle id="r" cx="50" cy="50" r="42" fill="none" stroke="#0a84ff" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" transform="rotate(-90 50 50)"/></svg><b id="n">0%</b></div>',".w{position:relative;display:grid;place-items:center}.w b{position:absolute;font-size:28px;font-variant-numeric:tabular-nums}"),
]
for slug,name,summary,html,style,*rest in LD:
    code = css(html,style,*rest)
    if slug=="circle-progress":
        code += "<script>const r=document.getElementById('r'),n=document.getElementById('n');let v=0;setInterval(()=>{v=v>=100?0:v+1;r.setAttribute('stroke-dashoffset',100-v);n.textContent=v+'%'},30)</script>\n"
    fx(slug,name,"Loaders",summary,["css","loader","ui"],LP,code)
