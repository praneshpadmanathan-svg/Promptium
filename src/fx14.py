from fx1 import fx
from fx5 import css, LP
from fx7 import TP, H, letters
from fx8 import page, AUTOSCROLL, SP
from fx10 import font_card, FP
import math

RMJ = "const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n"
SMILRM = "if(matchMedia('(prefers-reduced-motion: reduce)').matches)document.querySelectorAll('animate').forEach(a=>a.remove());"
RMA = "if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;"


def T(slug, name, summary, html, style, bg="#0b0b0d", fg="#f5f5f7", js="", params=None, tags=None):
    code = css(html, style, bg, fg) + (f"<script>\n{js}\n</script>\n" if js else "")
    fx(slug, name, "Text", summary, tags or ["text", "typography", "animation"], params or TP, code)


# ---------------------------------------------------------------- TEXT
PHRASE = "gentle currents carry every word along the line \u00b7 "
T("text-wave-path", "Text on a Wave",
  "A sentence glides endlessly along a curved SVG wave, filled with a soft color gradient.",
  r'''<svg viewBox="0 0 800 320" width="96%" role="img" aria-label="gentle currents carry every word along the line">
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#64d2ff"/><stop offset=".5" stop-color="#bf5af2"/><stop offset="1" stop-color="#ff9f0a"/></linearGradient>
<path id="wv" d="M-160 170 C -60 80 40 80 140 170 S 340 260 440 170 S 640 80 740 170 S 940 260 1040 170"/></defs>
<use href="#wv" fill="none" stroke="#ffffff14" stroke-width="1.5"/>
<text font-size="38" font-weight="600" letter-spacing="1" fill="url(#g)"><textPath id="tp" href="#wv">''' + PHRASE * 4 + r'''</textPath></text></svg>''',
  "svg{overflow:visible}",
  js=RMJ + r'''const tp=document.getElementById('tp'),L=(tp.parentNode.getComputedTextLength()/4)||1000;let o=0,last=0;
function f(t){const dt=Math.min(50,t-last);last=t;o=(o+dt*.05)%L;tp.setAttribute('startOffset',-o);requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(t=>{last=t;f(t)});''',
  params=[("PHRASE", "the sentence inside <textPath>, repeated four times"), ("path d", "shape of the wave"), ("dt*.05", "flow speed")],
  tags=["text", "svg", "path", "js"])

T("ink-bleed", "Ink Bleed",
  "Serif lines soak into paper from a blurry, wavering blot and settle into crisp ink, then fade and repeat.",
  r'''<svg width="0" height="0" style="position:absolute"><filter id="ink" x="-20%" y="-40%" width="140%" height="180%">
<feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/>
<feDisplacementMap in="SourceGraphic" scale="0" xChannelSelector="R" yChannelSelector="G"><animate attributeName="scale" dur="6s" repeatCount="indefinite" values="46;0;0;46" keyTimes="0;.42;.82;1" calcMode="spline" keySplines=".2 .8 .2 1;0 0 1 1;.7 0 .84 0"/></feDisplacementMap>
<feGaussianBlur stdDeviation="0"><animate attributeName="stdDeviation" dur="6s" repeatCount="indefinite" values="5;0;0;5" keyTimes="0;.42;.82;1" calcMode="spline" keySplines=".2 .8 .2 1;0 0 1 1;.7 0 .84 0"/></feGaussianBlur></filter></svg>
<div class="w"><h1>Slow ink,<br>quiet pages.</h1><p>Words settle into the paper.</p></div>''',
  H + "h1{font-size:10vmin;font-family:Georgia,'Times New Roman',serif;font-weight:700;line-height:1.02;letter-spacing:-.02em}p{text-align:center;margin:3vmin 0 0;font:italic 3vmin Georgia,serif;color:#6b645a}.w{filter:url(#ink);animation:o 6s infinite}@keyframes o{0%{opacity:0}30%,82%{opacity:1}100%{opacity:0}}",
  "#f4f1ea", "#1c1a17", js=SMILRM,
  params=[("scale values", "how far the ink wanders before it settles"), ("baseFrequency", "grain of the bleed"), ("dur", "cycle length, keep CSS and SVG equal")],
  tags=["text", "svg-filter", "serif", "entrance"])

T("soft-wipe", "Soft Wipe",
  "A feathered mask sweeps left to right, revealing a headline and its subline with a soft edge.",
  '<div><h1>Quietly, it appears.</h1><p>Nothing rushed. Nothing missing.</p></div>',
  H + "h1{font-size:9vmin}p{margin:2.5vmin 0 0;text-align:center;font-size:3.4vmin;color:#86868b}h1,p{-webkit-mask:linear-gradient(90deg,#000 40%,#0000 60%) 100% 0/250% 100% no-repeat;mask:linear-gradient(90deg,#000 40%,#0000 60%) 100% 0/250% 100% no-repeat;animation:w 5s cubic-bezier(.65,0,.35,1) infinite}p{animation-delay:.25s}@keyframes w{0%{-webkit-mask-position:100% 0;mask-position:100% 0;opacity:1}45%,82%{-webkit-mask-position:0 0;mask-position:0 0;opacity:1}100%{-webkit-mask-position:0 0;mask-position:0 0;opacity:0}}",
  "#fff", "#1d1d1f",
  params=[("gradient stops", "40%/60% sets edge softness"), ("animation duration", "cycle length"), ("animation-delay", "offset of the subline")],
  tags=["text", "mask", "css-only", "entrance"])

T("kinetic-stack", "Kinetic Stack",
  "Three stacked uppercase words slide up from hidden lines in a stagger, hold, then exit upward.",
  '<div class="k"><span class="ln"><b style="--i:0">Move</b></span><span class="ln o"><b style="--i:1">with</b></span><span class="ln"><b style="--i:2">purpose</b></span></div>',
  ".k{display:grid;justify-items:start;font-weight:800;font-size:13vmin;line-height:.92;letter-spacing:-.05em;text-transform:uppercase}.ln{display:block;overflow:hidden;padding:0 .04em}.ln:nth-child(2){margin-left:1.2em}.ln:nth-child(3){margin-left:.4em}.ln b{display:block;font-weight:inherit;animation:k 5.2s cubic-bezier(.76,0,.24,1) infinite backwards;animation-delay:calc(var(--i)*.1s)}.o b{color:transparent;-webkit-text-stroke:.025em currentColor}.ln:nth-child(3) b{color:#ff9f0a}@keyframes k{0%{transform:translateY(105%)}20%,72%{transform:none}92%,100%{transform:translateY(-105%)}}",
  params=[("words", "one per .ln line"), ("margin-left", "indent of each line"), ("--i", "stagger order")],
  tags=["text", "kinetic", "css-only", "hero"])

T("sliced-text", "Sliced Text",
  "A heavy word is cut along its middle; the halves slide apart sideways along a hairline and rejoin.",
  '<div class="s"><h1 class="t">Divide</h1><h1 class="b" aria-hidden="true">Divide</h1><i></i></div>',
  ".s{position:relative;display:grid}" + H + ".s h1{grid-area:1/1;font-size:20vmin;font-weight:800;line-height:1}.t{clip-path:inset(-10% -10% 50% -10%);animation:a 4.4s cubic-bezier(.77,0,.18,1) infinite}.b{clip-path:inset(50% -10% -10% -10%);animation:b 4.4s cubic-bezier(.77,0,.18,1) infinite}.s i{position:absolute;left:-6%;right:-6%;top:50%;height:1px;background:#ffffff55;transform:scaleX(0);animation:l 4.4s cubic-bezier(.77,0,.18,1) infinite}@keyframes a{0%,22%,86%,100%{transform:none}40%,70%{transform:translateX(-.18em)}}@keyframes b{0%,22%,86%,100%{transform:none;color:#f5f5f7}40%,70%{transform:translateX(.18em);color:#64d2ff}}@keyframes l{0%,18%,90%,100%{transform:scaleX(0)}38%,72%{transform:scaleX(1)}}",
  params=[("translateX", "how far the halves separate"), ("clip-path 50%", "height of the cut"), ("lower half color", "#64d2ff in keyframes b")],
  tags=["text", "clip-path", "css-only"])

layers = ''.join(f'<span style="--i:{i}" aria-hidden="true">Depth</span>' for i in range(1, 13))
T("depth-spin-text", "Depth Spin",
  "A word built from twelve stacked layers swings slowly in 3D, showing a solid colored side.",
  f'<div class="st"><div class="d"><span class="f">Depth</span>{layers}</div></div>',
  ".st{perspective:900px}.d{display:grid;transform-style:preserve-3d;animation:r 7s cubic-bezier(.45,0,.55,1) infinite}.d span{grid-area:1/1;font-size:20vmin;font-weight:800;letter-spacing:-.05em;line-height:1;transform:translateZ(calc(var(--i)*-.018em));color:hsl(calc(250 + var(--i)*4),70%,calc(62% - var(--i)*3.5%))}.d .f{transform:none;color:#fff}@keyframes r{0%,100%{transform:rotateY(-28deg) rotateX(12deg)}50%{transform:rotateY(28deg) rotateX(-8deg)}}",
  "#0b0b10",
  params=[("layer count", "number of back spans (depth)"), ("translateZ step", "spacing between layers"), ("rotateY range", "how far it swings")],
  tags=["text", "3d", "css-only"])

T("jelly-text", "Jelly Text",
  "Letters squash and stretch like jelly in a quick ripple, then rest before the next wobble.",
  f'<h1>{letters("Squishy")}</h1>',
  H + "h1{font-size:18vmin;font-weight:800;color:#ff5c8a}.l{display:inline-block;transform-origin:50% 100%;animation:j 3.2s infinite;animation-delay:calc(var(--i)*.07s)}@keyframes j{0%,40%,100%{transform:none}8%{transform:scale(1.18,.82)}16%{transform:scale(.88,1.14) translateY(-.08em)}24%{transform:scale(1.06,.95)}32%{transform:scale(.98,1.02)}}",
  "#fff1f6", "#ff5c8a",
  params=[("scale values", "strength of the squash"), ("delay step", ".07s between letters"), ("animation duration", "rest time between wobbles")],
  tags=["text", "playful", "css-only", "letters"])

T("typo-fix", "Typo Fix",
  "Types a sentence like a person would: makes a small typo, backspaces, corrects it and finishes.",
  '<h1><span id="w"></span><i class="c"></i></h1>',
  H + "h1{font-size:8vmin;font-weight:600;white-space:nowrap;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:-.02em}.c{display:inline-block;width:.08em;height:1em;margin-left:.06em;background:#ff9f0a;vertical-align:-.14em;border-radius:2px;animation:bl 1.06s steps(1) infinite}@keyframes bl{50%{opacity:0}}",
  js=RMJ + r'''const el=document.getElementById('w');
const S=[['t','Make it simpel'],['b',2],['t','le'],['p',300],['t',' and calm.'],['p',2200],['b',99]];
function run(){let i=0;(function nx(){if(i>=S.length){el.textContent='';return setTimeout(run,500)}const[k,v]=S[i++];
 if(k==='p')return setTimeout(nx,v);
 if(k==='t'){let j=0;(function ty(){el.textContent+=v[j++];if(j<v.length)setTimeout(ty,55+Math.random()*70);else setTimeout(nx,k==='t'&&v.endsWith('pel')?380:200)})();return}
 let n=Math.min(v,el.textContent.length);(function bs(){el.textContent=el.textContent.slice(0,-1);if(--n>0)setTimeout(bs,v>9?18:90);else setTimeout(nx,260)})()})()}
if(RM)el.textContent='Make it simple and calm.';else run();''',
  params=[("S", "script of type, backspace and pause steps"), ("typing delay", "55-125 ms per key"), ("caret color", "#ff9f0a")],
  tags=["text", "typewriter", "js", "loop"])

T("number-morph", "Number Morph",
  "A large stat changes value with only the changed digits blurring out and new ones fading in, in a stagger.",
  '<div class="n"><div id="v" class="v"><b><span>1,024</span></b></div><small>requests per second</small></div>',
  ".n{text-align:center}.v{display:flex;justify-content:center;font-size:20vmin;font-weight:700;letter-spacing:-.04em;font-variant-numeric:tabular-nums;line-height:1}.v b{display:grid;font-weight:inherit}.v span{grid-area:1/1;transition:opacity .7s cubic-bezier(.22,1,.36,1),filter .7s cubic-bezier(.22,1,.36,1),transform .7s cubic-bezier(.22,1,.36,1)}.v span.out{opacity:0;filter:blur(10px);transform:translateY(-.14em) scale(.94)}.v span.pre{opacity:0;filter:blur(10px);transform:translateY(.14em) scale(1.06)}small{display:block;margin-top:2vmin;font-size:3vmin;color:#86868b;letter-spacing:.02em}",
  js=RMJ + r'''const V=['1,024','1,280','2,048','3,512','4,096'],box=document.getElementById('v');let k=0;
box.innerHTML=V[0].split('').map(c=>`<b><span>${c}</span></b>`).join('');
function next(){k=(k+1)%V.length;const s=V[k];[...box.children].forEach((cell,i)=>{const cur=cell.lastElementChild;if(cur.textContent===s[i])return;
 cur.style.transitionDelay=i*45+'ms';cur.classList.add('out');const n=document.createElement('span');n.textContent=s[i];n.className='pre';n.style.transitionDelay=i*45+'ms';cell.appendChild(n);
 requestAnimationFrame(()=>requestAnimationFrame(()=>n.className=''));setTimeout(()=>cur.remove(),1000)})}
if(!RM)setInterval(next,2400);''',
  params=[("V", "values to cycle; keep the same length"), ("interval", "2400 ms between values"), ("blur / translate", "the morph in .out and .pre")],
  tags=["text", "numbers", "stats", "js"])

T("domino-letters", "Domino Letters",
  "Letters swing down into place one after another like falling tiles, then tip away backward.",
  f'<div class="p"><h1>{letters("Sequence")}</h1></div>',
  ".p{perspective:700px}" + H + "h1{font-size:16vmin;font-weight:800}.l{display:inline-block;transform-origin:50% 0;color:hsl(calc(200 + var(--i)*12),90%,66%);animation:d 5s infinite backwards;animation-delay:calc(var(--i)*.06s);backface-visibility:hidden}@keyframes d{0%{transform:rotateX(-95deg);opacity:0;animation-timing-function:cubic-bezier(.34,1.4,.64,1)}18%,74%{transform:none;opacity:1;animation-timing-function:cubic-bezier(.55,0,.75,0)}90%,100%{transform:rotateX(95deg);opacity:0}}",
  params=[("perspective", "depth of the swing"), ("delay step", ".06s between letters"), ("hue step", "color shift per letter")],
  tags=["text", "3d", "letters", "css-only"])

WFONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@100..900&display=swap" rel="stylesheet">'
T("weight-wave", "Weight Wave",
  "A wave of boldness travels through a word, each letter swelling from light to black weight and back.",
  WFONT + f'<h1>{letters("Weightless")}</h1>',
  H + "h1{font-family:'Inter Tight',system-ui,sans-serif;font-size:16vmin;font-weight:200;letter-spacing:-.03em}.l{display:inline-block;animation:wt 2.8s cubic-bezier(.45,0,.55,1) infinite;animation-delay:calc(var(--i)*.11s)}@keyframes wt{0%,100%{font-weight:200}50%{font-weight:900}}",
  params=[("<link> tag", "loads a variable font (SIL Open Font License); any variable family works"), ("font-weight range", "200 to 900 in the keyframes"), ("delay step", "seconds between letters")],
  tags=["text", "variable-font", "letters", "google-fonts"])

T("underline-swash", "Underline Swash",
  "A hand-drawn brush stroke draws itself beneath one key word, holds, then fades and redraws.",
  '<h1>Make it <span class="u">yours<svg viewBox="0 0 200 24" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M4 16 C 40 6, 90 4, 130 10 S 185 20, 196 8"/></svg></span>.</h1>',
  H + "h1{font-size:12vmin;font-weight:700}.u{position:relative;display:inline-block;color:#ff6a3d}.u svg{position:absolute;left:-2%;width:104%;bottom:-.22em;height:.3em;overflow:visible}.u path{fill:none;stroke:#ff6a3d;stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:s 4.6s cubic-bezier(.65,0,.35,1) infinite}@keyframes s{0%{stroke-dashoffset:1;opacity:1}30%,82%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}",
  "#fffaf5", "#1d1d1f",
  params=[("path d", "shape of the swash"), ("stroke", "color and width"), ("animation duration", "draw and hold time")],
  tags=["text", "svg", "underline", "css-only"])

T("circle-annotate", "Circle Annotation",
  "A loose hand-drawn loop draws itself around one word in a sentence, like a note in the margin.",
  '<p>The <span class="c">one<svg viewBox="0 0 120 60" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M96 8 C 70 0, 18 4, 8 26 C 0 46, 40 58, 72 54 C 104 50, 120 36, 112 20 C 106 10, 88 6, 70 7"/></svg></span> thing that matters.</p>',
  "p{margin:0 8vw;font-size:9vmin;font-weight:700;letter-spacing:-.03em;text-align:center}.c{position:relative;display:inline-block}.c svg{position:absolute;left:-30%;top:-28%;width:160%;height:156%;overflow:visible;pointer-events:none}.c path{fill:none;stroke:#ff453a;stroke-width:2.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:a 5s cubic-bezier(.6,0,.3,1) infinite}@keyframes a{0%,8%{stroke-dashoffset:1;opacity:1}38%,84%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}",
  "#fff", "#1d1d1f",
  params=[("span.c", "the word to circle"), ("path d", "shape of the loop"), ("stroke", "pen color")],
  tags=["text", "svg", "annotation", "css-only"])

T("color-fill-sweep", "Color Fill",
  "A gray headline fills with a vivid gradient from left to right, holds, then fades back to gray.",
  '<div class="f"><h1>Make it vivid</h1><h1 class="top" aria-hidden="true">Make it vivid</h1></div>',
  ".f{display:grid}" + H + ".f h1{grid-area:1/1;font-size:11vmin;font-weight:800;color:#2c2c2e}.f .top{background:linear-gradient(90deg,#ff375f,#ff9f0a 35%,#30d158 65%,#0a84ff);-webkit-background-clip:text;background-clip:text;color:transparent;clip-path:inset(-20% 100% -20% -2%);animation:f 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes f{0%{clip-path:inset(-20% 100% -20% -2%);opacity:1}48%,82%{clip-path:inset(-20% -2% -20% -2%);opacity:1}100%{clip-path:inset(-20% -2% -20% -2%);opacity:0}}",
  "#000",
  params=[("gradient", "fill colors on .top"), ("base color", "#2c2c2e resting gray"), ("animation duration", "fill and hold time")],
  tags=["text", "gradient", "clip-path", "css-only"])

T("tracking-focus", "Tracking Focus",
  "A wide, blurred word pulls its letters together into a sharp, tight headline, followed by a quiet subline.",
  '<div><h1>Clarity</h1><p>Less noise. More signal.</p></div>',
  H + "h1{font-size:15vmin;font-weight:600;animation:t 5.5s cubic-bezier(.22,1,.36,1) infinite}p{margin:2vmin 0 0;text-align:center;font-size:3.2vmin;color:#86868b;animation:p 5.5s cubic-bezier(.22,1,.36,1) infinite}@keyframes t{0%{letter-spacing:.6em;filter:blur(14px);opacity:0}38%,80%{letter-spacing:-.045em;filter:blur(0);opacity:1}100%{letter-spacing:-.045em;filter:blur(0);opacity:0}}@keyframes p{0%,25%{opacity:0;transform:translateY(8px)}48%,80%{opacity:1;transform:none}100%{opacity:0;transform:none}}",
  params=[("letter-spacing start", ".6em wide tracking"), ("blur", "14px starting blur"), ("animation duration", "cycle length")],
  tags=["text", "entrance", "css-only", "hero"])

faces = ''.join(f'<b style="--i:{i}">{w}</b>' for i, w in enumerate(["fast", "calm", "clear", "yours"]))
T("prism-words", "Prism Words",
  "The last word of a sentence sits on a four-sided 3D prism that turns to show the next word every two seconds.",
  f'<h1>Built to be <span class="pz"><span class="r">{faces}</span></span></h1>',
  H + "h1{font-size:9vmin;font-weight:700;display:flex;justify-content:center;align-items:center;gap:.28em;white-space:nowrap}.pz{display:inline-block;perspective:600px;height:1.2em;width:2.8em}.r{position:relative;display:block;height:100%;transform-style:preserve-3d;animation:p 8s cubic-bezier(.7,0,.2,1) infinite}.r b{position:absolute;inset:0;display:flex;align-items:center;color:#5e5ce6;backface-visibility:hidden;transform:rotateX(calc(var(--i)*-90deg)) translateZ(.6em)}@keyframes p{0%,20%{transform:translateZ(-.6em) rotateX(0)}25%,45%{transform:translateZ(-.6em) rotateX(90deg)}50%,70%{transform:translateZ(-.6em) rotateX(180deg)}75%,95%{transform:translateZ(-.6em) rotateX(270deg)}100%{transform:translateZ(-.6em) rotateX(360deg)}}",
  "#fff", "#1d1d1f",
  params=[("faces", "four words, one per side"), ("width", "room for the longest word"), ("animation duration", "8s for a full turn")],
  tags=["text", "3d", "rotating", "css-only"])

T("mirror-text", "Mirror Reflection",
  "A softly floating headline with a blurred reflection that fades into a glossy floor line.",
  '<div class="m"><h1>Reflect</h1><h1 class="ref" aria-hidden="true">Reflect</h1></div>',
  ".m{display:grid;justify-items:center}" + H + ".m h1{grid-column:1;font-size:17vmin;font-weight:700;line-height:1;background:linear-gradient(180deg,#fff 30%,#9aa0ad);-webkit-background-clip:text;background-clip:text;color:transparent;animation:fl 6s cubic-bezier(.45,0,.55,1) infinite}.m .ref{opacity:.28;-webkit-mask:linear-gradient(to top,#000,transparent 70%);mask:linear-gradient(to top,#000,transparent 70%);filter:blur(1.5px);margin-top:.04em;animation-name:fr}.m::after{content:'';grid-row:2;grid-column:1;align-self:start;width:70vmin;height:1px;background:linear-gradient(90deg,transparent,#ffffff40,transparent)}@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-.06em)}}@keyframes fr{0%,100%{transform:scaleY(-1) translateY(0)}50%{transform:scaleY(-1) translateY(-.06em)}}",
  "radial-gradient(ellipse at 50% 40%,#23252e,#08090c 70%)",
  params=[("opacity", "reflection strength"), ("mask stop", "how fast it fades"), ("float distance", "-.06em in keyframes")],
  tags=["text", "reflection", "css-only"])

T("scatter-gather", "Scatter & Gather",
  "Letters fly in from random positions and angles, snap into a word, then scatter outward again.",
  f'<h1 id="h">{letters("Assemble")}</h1>',
  H + "h1{font-size:15vmin;font-weight:800}.l{display:inline-block;animation:g 6s infinite backwards;animation-delay:calc(var(--i)*.04s)}@keyframes g{0%{transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(.6);opacity:0;filter:blur(6px);animation-timing-function:cubic-bezier(.22,1,.36,1)}35%,78%{transform:none;opacity:1;filter:blur(0);animation-timing-function:cubic-bezier(.64,0,.78,0)}100%{transform:translate(calc(var(--x)*-.6),calc(var(--y)*-.6)) rotate(calc(var(--r)*-1)) scale(.6);opacity:0;filter:blur(6px)}}",
  js=r'''document.querySelectorAll('.l').forEach(s=>{const r=()=>Math.random()*2-1;s.style.setProperty('--x',(r()*40).toFixed(1)+'vw');s.style.setProperty('--y',(r()*30).toFixed(1)+'vh');s.style.setProperty('--r',(r()*120).toFixed(0)+'deg')});''',
  params=[("--x / --y range", "how far letters start (40vw, 30vh)"), ("--r range", "starting rotation"), ("animation duration", "cycle length")],
  tags=["text", "letters", "js", "entrance"])

copies = ''.join(f'<span style="--i:{i}" aria-hidden="true">ECHO</span>' for i in range(5, 0, -1))
T("echo-outline", "Echo Outline",
  "Outlined copies of a solid word fan out diagonally behind it in a soft breathing rhythm.",
  f'<div class="e">{copies}<span class="f">ECHO</span></div>',
  ".e{display:grid;font-size:20vmin;font-weight:900;letter-spacing:-.02em;line-height:1}.e span{grid-area:1/1;color:transparent;-webkit-text-stroke:1.5px #ff9f0a;opacity:calc(1 - var(--i)*.17);animation:e 3.6s cubic-bezier(.45,0,.55,1) infinite;animation-delay:calc(var(--i)*.08s)}.e .f{color:#ff9f0a;-webkit-text-stroke:0;opacity:1;animation:none}@keyframes e{0%,100%{transform:none}50%{transform:translate(calc(var(--i)*.07em),calc(var(--i)*.07em))}}",
  "#120c07",
  params=[("copies", "number of outline spans"), ("offset", ".07em per copy"), ("color", "#ff9f0a stroke and fill")],
  tags=["text", "outline", "css-only", "poster"])

T("heat-shimmer-text", "Heat Shimmer Text",
  "A warm gradient headline shimmers gently as if seen through rising heat, using an animated SVG turbulence filter.",
  r'''<svg width="0" height="0" style="position:absolute"><filter id="hz" x="-10%" y="-20%" width="120%" height="140%"><feTurbulence type="turbulence" baseFrequency=".008 .06" numOctaves="2" seed="2"><animate attributeName="baseFrequency" dur="9s" values=".008 .06;.012 .09;.008 .06" repeatCount="indefinite"/></feTurbulence><feDisplacementMap in="SourceGraphic" scale="10"/></filter></svg>
<div class="h"><h1>Mirage</h1><p>Heat rising off a long road.</p></div>''',
  H + ".h{filter:url(#hz)}h1{font-size:18vmin;font-weight:800;background:linear-gradient(180deg,#ffd27a,#ff6a3d 60%,#c2185b);-webkit-background-clip:text;background-clip:text;color:transparent}p{margin:1vmin 0 0;text-align:center;font-size:3.2vmin;color:#c9a27e}",
  "#1a0d07", js=SMILRM,
  params=[("scale", "strength of the shimmer"), ("baseFrequency", "size of the ripples"), ("dur", "speed of the drift")],
  tags=["text", "svg-filter", "distortion"])

T("duotone-split", "Duotone Split",
  "A slanted divider glides across the screen, flipping the word and background between dark and light.",
  '<div class="a"><h1>Contrast</h1></div><div class="b" aria-hidden="true"><h1>Contrast</h1></div>',
  ".a,.b{position:fixed;inset:0;display:grid;place-items:center}.a{background:#0b0b0d;color:#f5f5f7}.b{background:#f5f5f7;color:#0b0b0d;clip-path:polygon(0 0,56% 0,46% 100%,0 100%);animation:s 7s cubic-bezier(.65,0,.35,1) infinite alternate}" + H + "h1{font-size:17vmin;font-weight:800}@keyframes s{from{clip-path:polygon(0 0,28% 0,18% 100%,0 100%)}to{clip-path:polygon(0 0,84% 0,74% 100%,0 100%)}}",
  params=[("polygon points", "angle and travel of the divider"), ("colors", ".a and .b backgrounds"), ("animation duration", "7s per pass")],
  tags=["text", "clip-path", "css-only", "hero"])

T("redacted-reveal", "Redacted Reveal",
  "Black bars slide off key words in a sentence one by one, then slide back to cover them again.",
  '<p>The plan is <span class="r" style="--i:0">simple</span>: make it <span class="r" style="--i:1">clear</span>, make it <span class="r" style="--i:2">kind</span>.</p>',
  "p{margin:0 8vw;font-size:7.5vmin;font-weight:700;letter-spacing:-.03em;line-height:1.35;text-align:center}.r{position:relative;display:inline-block;color:#0a84ff}.r::after{content:'';position:absolute;inset:.1em -.06em;background:#1d1d1f;border-radius:.08em;transform-origin:right;animation:r 6s cubic-bezier(.77,0,.18,1) infinite;animation-delay:calc(var(--i)*.35s)}@keyframes r{0%,15%{transform:scaleX(1);transform-origin:right}35%,75%{transform:scaleX(0);transform-origin:right}76%{transform:scaleX(0);transform-origin:left}95%,100%{transform:scaleX(1);transform-origin:left}}",
  "#fff", "#1d1d1f",
  params=[("span.r", "words hidden under bars"), ("--i", "reveal order"), ("bar color", "#1d1d1f")],
  tags=["text", "reveal", "css-only"])

T("caption-highlight", "Caption Highlight",
  "Words light up one at a time under a sliding pill, like live captions following speech.",
  '<p id="p">Small steps, taken every day, add up to something you can be proud of.</p>',
  "p{position:relative;margin:0 9vw;font-size:6.4vmin;font-weight:700;letter-spacing:-.02em;line-height:1.45;text-align:center;color:#636366}p .w{position:relative;z-index:1;transition:color .35s}p .w.done{color:#f5f5f7}p .w.on{color:#fff}p .pill{position:absolute;z-index:0;left:0;top:0;width:0;border-radius:.3em;background:#0a84ff;transition:transform .42s cubic-bezier(.22,1,.36,1),width .42s cubic-bezier(.22,1,.36,1),height .42s cubic-bezier(.22,1,.36,1),opacity .3s}",
  js=RMJ + r'''const p=document.getElementById('p');p.innerHTML=p.textContent.split(' ').map(w=>`<span class="w">${w}</span>`).join(' ')+'<i class="pill"></i>';
const W=[...p.querySelectorAll('.w')],pill=p.querySelector('.pill');let k=0;
function show(){W.forEach((w,i)=>{w.classList.toggle('on',i===k);w.classList.toggle('done',i<k)});const w=W[k],pad=.16*parseFloat(getComputedStyle(p).fontSize);
 pill.style.width=w.offsetWidth+pad*2+'px';pill.style.height=w.offsetHeight+'px';pill.style.transform=`translate(${w.offsetLeft-pad}px,${w.offsetTop}px)`}
function step(){show();if(k<W.length-1){k++;setTimeout(step,430)}else setTimeout(()=>{pill.style.opacity=0;W.forEach(w=>w.classList.remove('on','done'));setTimeout(()=>{k=0;pill.style.opacity=1;step()},700)},1400)}
if(RM)W.forEach(w=>w.classList.add('done'));else{step();addEventListener('resize',show)}''',
  params=[("text", "the paragraph in #p"), ("430 ms", "time per word"), ("pill color", "#0a84ff")],
  tags=["text", "captions", "js", "highlight"])

T("zoom-settle", "Zoom Settle",
  "A word rushes in from huge and blurred, settles crisply into place, and a subline fades up beneath it.",
  '<div><h1>Arrive</h1><p>Everything in its place.</p></div>',
  H + "h1{font-size:16vmin;font-weight:800;animation:z 6s infinite}p{margin:1.5vmin 0 0;text-align:center;font-size:3.4vmin;color:#86868b;animation:p 6s infinite}@keyframes z{0%{transform:scale(6);filter:blur(18px);opacity:0;animation-timing-function:cubic-bezier(.16,1,.3,1)}40%,82%{transform:none;filter:blur(0);opacity:1;animation-timing-function:cubic-bezier(.7,0,.84,0)}100%{transform:scale(.92);filter:blur(6px);opacity:0}}@keyframes p{0%,32%{opacity:0;transform:translateY(10px)}50%,82%{opacity:1;transform:none}100%{opacity:0;transform:none}}",
  params=[("scale(6)", "starting zoom"), ("blur", "starting softness"), ("animation duration", "cycle length")],
  tags=["text", "entrance", "css-only", "hero"])

T("stamp-in", "Stamp In",
  "A bordered label slams down at an angle like a rubber stamp, with a faint ring pulsing out on impact.",
  '<div class="s"><span>Approved</span></div>',
  ".s{position:relative}.s span{display:block;padding:.18em .5em;border:.09em solid #d93a2b;border-radius:.18em;color:#d93a2b;font-size:11vmin;font-weight:800;letter-spacing:.06em;text-transform:uppercase;transform:rotate(-8deg);animation:s 4.5s infinite}.s::after{content:'';position:absolute;inset:-8%;border-radius:2vmin;border:2px solid #d93a2b;opacity:0;animation:r 4.5s infinite}@keyframes s{0%{transform:rotate(-14deg) scale(2.4);opacity:0;animation-timing-function:cubic-bezier(.55,0,.9,.4)}14%{transform:rotate(-8deg) scale(.94);opacity:1;animation-timing-function:cubic-bezier(.2,.8,.3,1)}22%,82%{transform:rotate(-8deg) scale(1);opacity:1}100%{transform:rotate(-8deg) scale(1);opacity:0}}@keyframes r{0%,13%{opacity:0;transform:rotate(-8deg) scale(.9)}15%{opacity:.6}40%,100%{opacity:0;transform:rotate(-8deg) scale(1.35)}}",
  "#f6f1e7", "#222",
  params=[("label", "the stamped word"), ("color", "#d93a2b ink"), ("rotate", "-8deg resting angle")],
  tags=["text", "badge", "css-only", "playful"])


# ---------------------------------------------------------------- FONTS
SERIFS = {"Gloock", "Newsreader", "Libre Caslon Display", "Spectral", "Abril Fatface", "Yeseva One", "Cinzel", "Italiana", "Rozha One"}


def F(slug, name, disp, dw, body, bw, head, sub, bg, fg, acc, style, extra=""):
    if body == disp and dw != bw:
        ws = ";".join(sorted({dw, bw}, key=int))
        code = font_card(disp, ws, body, bw, head, sub, bg, fg, acc, style, f"h1{{font-weight:{dw}}}" + extra)
    else:
        code = font_card(disp, dw, body, bw, head, sub, bg, fg, acc, style, extra)
    if disp in SERIFS:
        code = code.replace(f"'{disp}',sans-serif", f"'{disp}',serif")
    fx(slug, name, "Fonts", sub, ["typography", "google-fonts", "pairing"], FP, code)


FONTS = [
("font-young-serif","Soft Serif","Young Serif","400","Figtree","400","Good mornings start slowly.","A rounded, friendly old-style serif headline over a clean geometric sans for body text.","#fbf3e9","#2b1d14","#c2552f","letter-spacing:-.02em"),
("font-gloock","High Contrast","Gloock","400","Work Sans","400","Notes on form.","A dramatic high-contrast display serif balanced by a neutral, open grotesk.","#111","#f3eee6","#d6b98c","letter-spacing:-.02em;font-size:14vmin"),
("font-newsreader","Longform Reader","Newsreader","500","Public Sans","400","The long read, made easy.","A serif drawn for screen reading, paired with a plain sans for captions and interface text.","#fffdf8","#1e1e1e","#9b2c2c","letter-spacing:-.025em"),
("font-sora","Soft Tech","Sora","600","Sora","300","Clear systems, calm teams.","One geometric family at two weights for a soft, modern software look.","#eef3ff","#0e1a3d","#3d5afe","letter-spacing:-.04em;font-size:10vmin"),
("font-unbounded","Wide Display","Unbounded","700","Onest","400","WIDE OPEN","An extra-wide rounded display face with a compact sans for a confident, airy layout.","#0f0f12","#f2f2f2","#b7ff5a","letter-spacing:-.02em;font-size:11vmin"),
("font-bricolage","Expressive Grotesk","Bricolage Grotesque","800","Karla","400","Ideas with character.","A quirky, ink-trapped grotesk headline with a warm, low-key sans underneath.","#fff1e6","#2a1a12","#ff5a36","letter-spacing:-.045em"),
("font-caslon","Old Style Classic","Libre Caslon Display","400","Libre Caslon Text","400","A Letter from the Coast","A traditional old-style serif in its display and text cuts, made for literary and heritage pages.","#f5efe3","#231a12","#7a4b2a","letter-spacing:-.01em;font-size:11vmin"),
("font-spectral","Screen Serif","Spectral","500","Hanken Grotesk","400","Read it twice.","An elegant, slightly condensed serif paired with a crisp grotesk for essays and portfolios.","#f3f6f4","#17231d","#2f6f55","letter-spacing:-.02em;font-size:13vmin"),
("font-martian-mono","Wide Mono","Martian Mono","600","Schibsted Grotesk","400","run --quietly","A wide monospace headline with a sturdy grotesk for developer tools and changelogs.","#0b0f0c","#d7f5df","#5ee38a","letter-spacing:-.04em;font-size:9vmin"),
("font-anton","Poster Condensed","Anton","400","Mulish","400","Night Market Friday","A tall, tightly condensed poster face with a soft sans for dates and details.","#ff4f2b","#fff7ee","#2a0f08","text-transform:uppercase;letter-spacing:.01em;font-size:14vmin;line-height:.95"),
("font-abril","Fat Face","Abril Fatface","400","Raleway","400","Bold Moves Only","A heavy didone fat face for headlines, set against a thin, elegant sans.","#faf0e6","#4a1022","#d0345a","letter-spacing:-.01em"),
("font-yeseva","Boutique Serif","Yeseva One","400","Josefin Sans","300","Petal & Stone","A curvy, feminine display serif with a light geometric sans for boutiques and studios.","#f7ece9","#4b2a2f","#b56576","letter-spacing:-.01em;font-size:13vmin"),
("font-cinzel","Roman Capitals","Cinzel","600","Alegreya Sans","400","ATRIUM HALL","Classical inscription capitals with a humanist sans for venues, events and invitations.","#14110d","#eadfc8","#c9a45c","letter-spacing:.08em;font-size:10vmin"),
("font-rubik-mono","Block Mono","Rubik Mono One","400","Rubik","400","BIG SIGNAL","A chunky monospaced display in caps with its rounded sibling family for body copy.","#1d1bff","#fff","#ffe14d","font-size:9vmin;letter-spacing:-.02em"),
("font-shrikhand","Retro Script Bold","Shrikhand","400","Quicksand","500","Sweet Treats","A bold, slanted retro display with a rounded sans for cafes, food and playful brands.","#ffe9d6","#b3124f","#ff8a3d","font-size:15vmin;letter-spacing:.01em"),
("font-marker","Marker Note","Kalam","700","Lexend","400","Draft it, then refine it.","A felt-tip style handwritten headline paired with a highly readable sans for notes and workshops.","#fffef7","#1f2937","#2563eb","font-size:10vmin;line-height:1.1"),
("font-atkinson","Hyperlegible","Atkinson Hyperlegible","700","Atkinson Hyperlegible","400","Easy to read, for everyone.","A family designed for low-vision readers, with distinct letterforms that are hard to confuse.","#fff","#0b1b2b","#0057b8","letter-spacing:-.02em;font-size:10vmin"),
("font-jakarta","Modern Product","Plus Jakarta Sans","800","Plus Jakarta Sans","400","Launch with confidence.","A polished geometric sans at heavy and regular weights for modern product and startup pages.","#f6f7fb","#0f172a","#7c3aed","letter-spacing:-.045em;font-size:10vmin"),
("font-poiret","Art Deco","Poiret One","400","Jost","400","The Grand Salon","A thin, geometric Art Deco display with a clean geometric sans for bars, hotels and menus.","#0d1b1e","#e9d8a6","#d4a373","letter-spacing:.02em;font-size:13vmin"),
("font-italiana","Fine Fashion","Italiana","400","Nunito Sans","300","Atelier Nord","A slender high-fashion display paired with a light sans for lookbooks and boutiques.","#f4f1ee","#1a1a1a","#8c7b6b","letter-spacing:.05em;font-size:13vmin"),
("font-rozha","Devanagari Display","Rozha One","400","Mukta","400","\u0928\u092e\u0938\u094d\u0924\u0947, Welcome","A high-contrast display that covers Devanagari and Latin, paired with a multi-script sans.","#fff4e0","#3a1c0f","#e07a1f","font-size:11vmin;line-height:1.2"),
("font-bungee","Signage","Bungee","400","Overpass","400","OPEN ALL DAY","A vertical-signage inspired display face with a highway-style sans for bold urban branding.","#102a43","#ffd166","#ef476f","font-size:9vmin;letter-spacing:.01em"),
]
for row in FONTS:
    F(*row)


# ---------------------------------------------------------------- LOADERS
def L(slug, name, summary, html, style, bg="#0b0b0d", fg="#f5f5f7", js="", params=None, tags=None):
    code = css(html, style, bg, fg) + (f"<script>\n{js}\n</script>\n" if js else "")
    fx(slug, name, "Loaders", summary, tags or ["loader", "css", "spinner"], params or LP, code)


L("newton-cradle", "Newton's Cradle",
  "Five hanging balls where the outer two swing in turn, with natural pendulum easing.",
  '<div class="l">' + '<i></i>' * 5 + '</div>',
  ".l{--s:18px;--c:#f5f5f7;position:relative;display:flex}.l::before{content:'';position:absolute;top:0;left:-12px;right:-12px;height:2px;border-radius:2px;background:#ffffff30}.l i{position:relative;width:var(--s);height:calc(var(--s)*4);transform-origin:50% 0}.l i::before{content:'';position:absolute;left:50%;top:0;width:1px;height:calc(100% - var(--s));background:#ffffff40}.l i::after{content:'';position:absolute;left:0;bottom:0;width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,var(--c) 40%,#8e8e93)}.l i:first-child{animation:a 1.3s infinite}.l i:last-child{animation:b 1.3s infinite}@keyframes a{0%{transform:rotate(0);animation-timing-function:cubic-bezier(.2,.6,.35,1)}25%{transform:rotate(32deg);animation-timing-function:cubic-bezier(.65,0,.8,.4)}50%,100%{transform:rotate(0)}}@keyframes b{0%,50%{transform:rotate(0);animation-timing-function:cubic-bezier(.2,.6,.35,1)}75%{transform:rotate(-32deg);animation-timing-function:cubic-bezier(.65,0,.8,.4)}100%{transform:rotate(0)}}",
  tags=["loader", "css", "physics"])

dots = []
for i in range(1, 34):
    a = math.radians(i * 137.508)
    r = 0.072 * math.sqrt(i)
    dots.append(f'<i style="--x:{math.cos(a)*r:.3f};--y:{math.sin(a)*r:.3f};--d:{i}"></i>')
L("sunflower-spinner", "Sunflower",
  "Dots arranged in a golden-angle spiral slowly turn while a pulse ripples outward from the center.",
  '<div class="l">' + ''.join(dots) + '</div>',
  ".l{--s:72px;--c:#ffd60a;position:relative;width:var(--s);height:var(--s);animation:r 9s linear infinite}.l i{position:absolute;left:50%;top:50%;width:calc(var(--s)*.075);height:calc(var(--s)*.075);margin:calc(var(--s)*-.0375);border-radius:50%;background:var(--c);transform:translate(calc(var(--x)*var(--s)),calc(var(--y)*var(--s))) scale(.4);opacity:.35;animation:p 1.8s cubic-bezier(.45,0,.55,1) infinite;animation-delay:calc(var(--d)*.055s - 2s)}@keyframes p{50%{transform:translate(calc(var(--x)*var(--s)),calc(var(--y)*var(--s))) scale(1.15);opacity:1}}@keyframes r{to{transform:rotate(1turn)}}",
  tags=["loader", "css", "spiral"])

L("upload-bar", "Upload Progress",
  "A determinate progress bar with a label and live percentage that eases forward and turns green when complete.",
  '<div class="u"><div class="row"><span id="lb">Uploading 3 files</span><b id="pc">0%</b></div><div class="tr"><i id="f"></i></div></div>',
  ".u{--c:#0a84ff;width:min(70vw,320px);font-size:14px}.row{display:flex;justify-content:space-between;margin-bottom:10px;color:#a1a1a6}.row b{color:#f5f5f7;font-weight:600;font-variant-numeric:tabular-nums;transition:color .4s}.tr{height:6px;border-radius:6px;background:#ffffff14;overflow:hidden}.tr i{display:block;height:100%;width:0;border-radius:inherit;background:linear-gradient(90deg,var(--c),#64d2ff);transition:width .5s cubic-bezier(.22,1,.36,1),background .4s}.u.done .tr i{background:#30d158}.u.done .row b{color:#30d158}",
  js=RMJ + r'''const f=document.getElementById('f'),pc=document.getElementById('pc'),lb=document.getElementById('lb'),u=document.querySelector('.u');let p=0;
function step(){if(p>=100){u.classList.add('done');lb.textContent='Upload complete';pc.textContent='100%';return setTimeout(reset,1800)}
 p=Math.min(100,p+Math.random()*14+3);f.style.width=p+'%';pc.textContent=Math.round(p)+'%';setTimeout(step,260+Math.random()*320)}
function reset(){p=0;u.classList.remove('done');lb.textContent='Uploading 3 files';f.style.transition='none';f.style.width='0';pc.textContent='0%';void f.offsetWidth;f.style.transition='';setTimeout(step,500)}
if(RM){f.style.width='64%';pc.textContent='64%'}else step();''',
  params=[("--c", "bar color"), ("step()", "random demo increments; drive it from real progress"), ("width", "track width")],
  tags=["loader", "progress", "js", "determinate"])

L("sliding-segment", "Sliding Segment",
  "An indeterminate track where two colored segments race across, stretching and shrinking as they go.",
  '<div class="l"></div>',
  ".l{--c:#0a84ff;position:relative;width:min(60vw,260px);height:4px;border-radius:4px;background:#ffffff14;overflow:hidden}.l::before,.l::after{content:'';position:absolute;top:0;bottom:0;border-radius:inherit;background:var(--c)}.l::before{animation:a 2.1s cubic-bezier(.65,.8,.74,.4) infinite}.l::after{left:-180%;right:100%;animation:b 2.1s cubic-bezier(.17,.84,.44,1) 1.1s infinite}@keyframes a{0%{left:-40%;right:100%}62%,100%{left:105%;right:-80%}}@keyframes b{0%{left:-180%;right:100%}62%,100%{left:105%;right:-10%}}",
  params=[("--c", "segment color"), ("width/height", "track size"), ("animation duration", "speed of the sweep")],
  tags=["loader", "progress", "indeterminate", "css"])

L("shuffle-squares", "Shuffle Squares",
  "Three rounded squares glide around a two-by-two grid together, always leaving one slot empty.",
  '<div class="l">' + ''.join(f'<i style="--k:{k}"></i>' for k in range(3)) + '</div>',
  ".l{--s:26px;--g:6px;--c:#bf5af2;position:relative;width:calc(var(--s)*2 + var(--g));height:calc(var(--s)*2 + var(--g))}.l i{position:absolute;left:0;top:0;width:var(--s);height:var(--s);border-radius:28%;background:var(--c);animation:m 2.4s cubic-bezier(.7,0,.3,1) infinite;animation-delay:calc(var(--k)*-.6s)}.l i:nth-child(2){background:#5e5ce6}.l i:nth-child(3){background:#64d2ff}@keyframes m{0%,18%{transform:translate(0,0)}25%,43%{transform:translate(calc(var(--s) + var(--g)),0)}50%,68%{transform:translate(calc(var(--s) + var(--g)),calc(var(--s) + var(--g)))}75%,93%{transform:translate(0,calc(var(--s) + var(--g)))}100%{transform:translate(0,0)}}",
  params=[("--s", "square size"), ("--g", "gap"), ("colors", "one per square")])

L("breath-loader", "Breathing Guide",
  "A glowing circle slowly expands and contracts on an eight-second cycle with 'Breathe in' and 'Breathe out' labels.",
  '<div class="b"><i></i><span class="in">Breathe in</span><span class="out">Breathe out</span></div>',
  ".b{--s:130px;--c:#64d2ff;display:grid;place-items:center;width:var(--s);height:var(--s)}.b>*{grid-area:1/1}.b i{width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffff66,transparent 55%),var(--c);box-shadow:0 0 50px color-mix(in srgb,var(--c) 50%,transparent);animation:br 8s cubic-bezier(.45,0,.55,1) infinite}.b span{font-size:12px;font-weight:600;color:#06243a;letter-spacing:.02em;animation:t 8s infinite}.b .out{opacity:0;animation-delay:-4s}@keyframes br{0%,100%{transform:scale(.62);opacity:.75}50%{transform:scale(1);opacity:1}}@keyframes t{0%,45%{opacity:1}50%,95%{opacity:0}100%{opacity:1}}",
  params=[("--s", "circle size"), ("--c", "glow color"), ("8s", "one full breath")],
  tags=["loader", "calm", "css", "wellness"])

L("atom-loader", "Atom",
  "Three electrons trace tilted elliptical orbits around a softly glowing nucleus.",
  '<div class="a"><b></b>' + ''.join(f'<i class="o" style="--r:{r}deg"></i>' for r in (0, 60, 120)) + '<i class="e"></i>' * 3 + '</div>',
  ".a{--s:110px;--c:#64d2ff;position:relative;width:var(--s);height:var(--s)}.a b{position:absolute;left:50%;top:50%;width:12px;height:12px;margin:-6px;border-radius:50%;background:var(--c);box-shadow:0 0 18px var(--c);animation:n 2s cubic-bezier(.45,0,.55,1) infinite}.o{position:absolute;left:0;top:50%;width:100%;height:36%;margin-top:-18%;box-sizing:border-box;border:1.5px solid #ffffff2e;border-radius:50%;transform:rotate(var(--r))}.e{position:absolute;left:50%;top:50%;width:7px;height:7px;margin:-3.5px;border-radius:50%;background:#fff;box-shadow:0 0 10px var(--c)}@keyframes n{50%{transform:scale(1.25)}}",
  js=RMJ + r'''const A=document.querySelector('.a'),E=[...A.querySelectorAll('.e')];
function f(t){const R=A.offsetWidth/2-1,r=A.offsetWidth*.18-1;E.forEach((e,i)=>{const a=t/650*(1+i*.12)+i*2.1,th=i*Math.PI/3,x=Math.cos(a)*R,y=Math.sin(a)*r;
 e.style.transform=`translate(${(x*Math.cos(th)-y*Math.sin(th)).toFixed(2)}px,${(x*Math.sin(th)+y*Math.cos(th)).toFixed(2)}px)`});if(!RM)requestAnimationFrame(f)}
requestAnimationFrame(f);''',
  params=[("--s", "overall size"), ("--c", "glow color"), ("t/650", "orbit speed")],
  tags=["loader", "science", "js"])

WAVE = '<path d="M0 10 Q 30 0 60 10 T 120 10 T 180 10 T 240 10 V20 H0Z"/>'
L("water-fill", "Water Fill",
  "A round gauge slowly fills and drains with water whose two wave layers roll at different speeds.",
  f'<div class="w"><div class="lv"><svg class="b" viewBox="0 0 240 20" preserveAspectRatio="none">{WAVE}</svg><svg class="a" viewBox="0 0 240 20" preserveAspectRatio="none">{WAVE}</svg></div></div>',
  ".w{--s:110px;--c:#0a84ff;position:relative;width:var(--s);height:var(--s);border-radius:50%;box-shadow:inset 0 0 0 2px #ffffff26;overflow:hidden;isolation:isolate;background:#ffffff06}.w::after{content:'';position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 32% 26%,#ffffff40,transparent 32%)}.lv{position:absolute;left:0;right:0;bottom:0;height:18%;background:var(--c);animation:lv 6s cubic-bezier(.45,0,.55,1) infinite alternate}.lv svg{position:absolute;left:0;bottom:calc(100% - 1px);width:200%;height:12px;fill:var(--c)}.lv .a{animation:wv 1.8s linear infinite}.lv .b{opacity:.45;bottom:calc(100% + 2px);animation:wv 2.6s linear infinite reverse}@keyframes wv{to{transform:translateX(-50%)}}@keyframes lv{to{height:82%}}",
  params=[("--s", "gauge size"), ("--c", "water color"), ("height in keyframes lv", "fill range")],
  tags=["loader", "svg", "progress", "css"])

L("elastic-arc", "Elastic Arc",
  "A circular spinner whose arc stretches long and shrinks short while the whole ring rotates.",
  '<svg class="l" viewBox="0 0 50 50"><circle class="t" cx="25" cy="25" r="20"/><circle class="a" cx="25" cy="25" r="20"/></svg>',
  ".l{--s:56px;--c:#ff375f;width:var(--s);height:var(--s);animation:r 1.6s linear infinite}.l circle{fill:none;stroke-width:4;stroke-linecap:round}.t{stroke:#ffffff14}.a{stroke:var(--c);stroke-dasharray:1 150;stroke-dashoffset:0;animation:d 1.4s cubic-bezier(.45,0,.55,1) infinite}@keyframes r{to{transform:rotate(1turn)}}@keyframes d{0%{stroke-dasharray:1 150;stroke-dashoffset:0}50%{stroke-dasharray:90 150;stroke-dashoffset:-35}100%{stroke-dasharray:90 150;stroke-dashoffset:-124}}",
  tags=["loader", "svg", "spinner", "css"])

L("bouncing-ball", "Bouncing Ball",
  "A glossy ball bounces with squash and stretch while its soft shadow grows and shrinks on the floor.",
  '<div class="b"><i></i><s></s></div>',
  ".b{--s:28px;--c:#ff9f0a;position:relative;width:calc(var(--s)*3);height:calc(var(--s)*4);display:flex;justify-content:center}.b i{position:absolute;bottom:6px;width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff9,transparent 45%),var(--c);transform-origin:50% 100%;animation:j .9s infinite}.b s{position:absolute;bottom:0;width:var(--s);height:6px;border-radius:50%;background:#000;opacity:.25;filter:blur(2px);animation:sh .9s infinite}@keyframes j{0%{transform:translateY(0) scale(1.25,.78);animation-timing-function:cubic-bezier(.3,.7,.5,1)}10%{transform:translateY(-10%) scale(.92,1.1);animation-timing-function:cubic-bezier(.25,.6,.45,1)}50%{transform:translateY(calc(var(--s)*-2.6)) scale(1);animation-timing-function:cubic-bezier(.6,0,.8,.4)}90%{transform:translateY(-6%) scale(.94,1.08);animation-timing-function:linear}100%{transform:translateY(0) scale(1.25,.78)}}@keyframes sh{0%,100%{transform:scale(1.2);opacity:.3}50%{transform:scale(.5);opacity:.1}}",
  "#f5f5f7", "#1d1d1f", tags=["loader", "physics", "playful", "css"])

L("folding-cube", "Folding Cube",
  "Four quarters of a tilted square fold in one after another in 3D, then fold away.",
  '<div class="f">' + ''.join(f'<i style="--k:{k}"></i>' for k in range(4)) + '</div>',
  ".f{--s:44px;--c:#30d158;position:relative;width:var(--s);height:var(--s);transform:rotate(45deg)}.f i{position:absolute;left:0;top:0;width:50%;height:50%;transform-origin:100% 100%;transform:rotate(calc(var(--k)*90deg)) scale(1.04)}.f i::before{content:'';position:absolute;inset:0;background:var(--c);transform-origin:100% 100%;animation:fo 2.4s linear infinite both;animation-delay:calc(var(--k)*.3s)}.f i:nth-child(2)::before{filter:brightness(.9)}.f i:nth-child(3)::before{filter:brightness(.8)}.f i:nth-child(4)::before{filter:brightness(.7)}@keyframes fo{0%,10%{transform:perspective(140px) rotateX(-180deg);opacity:0}25%,75%{transform:perspective(140px) rotateX(0);opacity:1}90%,100%{transform:perspective(140px) rotateY(180deg);opacity:0}}",
  tags=["loader", "3d", "css"])

L("signal-bars", "Signal Strength",
  "Four bars of rising height light up one after another, like a connection searching for signal.",
  '<div class="s">' + ''.join(f'<i style="--k:{k}"></i>' for k in range(4)) + '</div>',
  ".s{--s:46px;--c:#30d158;display:flex;align-items:flex-end;gap:5px;height:var(--s)}.s i{width:9px;height:calc((var(--k) + 1)*25%);border-radius:3px;background:var(--c);opacity:.18;transform-origin:50% 100%;animation:b 2s cubic-bezier(.22,1,.36,1) infinite;animation-delay:calc(var(--k)*.18s)}@keyframes b{0%{opacity:.18;transform:scaleY(.85)}15%,62%{opacity:1;transform:none}80%,100%{opacity:.18;transform:none}}",
  tags=["loader", "status", "css"])

hexes = ['<i style="--x:0px;--y:0px;--k:0"></i>'] + [f'<i style="--x:{math.cos(math.radians(60*k))*25:.1f}px;--y:{math.sin(math.radians(60*k))*25:.1f}px;--k:{k+1}"></i>' for k in range(6)]
L("honeycomb", "Honeycomb",
  "Seven hexagons pop into a honeycomb cluster one by one with a springy scale, then shrink away.",
  '<div class="h">' + ''.join(hexes) + '</div>',
  ".h{--c:#ff9f0a;position:relative;width:90px;height:90px}.h i{position:absolute;left:50%;top:50%;width:22px;height:25.4px;margin:-12.7px -11px;background:var(--c);clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);transform:translate(var(--x),var(--y));animation:h 2.8s infinite backwards;animation-delay:calc(var(--k)*.12s)}.h i:first-child{background:#ffd60a}@keyframes h{0%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0;animation-timing-function:cubic-bezier(.34,1.56,.64,1)}20%,60%{transform:translate(var(--x),var(--y)) scale(1);opacity:1;animation-timing-function:cubic-bezier(.55,0,1,.45)}80%,100%{transform:translate(var(--x),var(--y)) scale(.2);opacity:0}}",
  params=[("--c", "hexagon color"), ("width/height", "hexagon size; move --x/--y with it"), ("delay step", ".12s between cells")],
  tags=["loader", "hexagon", "css"])

L("rolling-block", "Rolling Block",
  "A rounded square tips over its corner again and again, rolling along a line that fades at both ends.",
  '<div class="t"><div class="m"><i></i></div></div>',
  ".t{--s:24px;--c:#64d2ff;position:relative;width:calc(var(--s)*5);height:calc(var(--s)*1.8);border-bottom:2px solid #ffffff1f;-webkit-mask:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent);mask:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent)}.m{position:absolute;left:0;bottom:0;width:var(--s);height:var(--s);animation:mv 3s steps(5,end) infinite}.m i{display:block;width:100%;height:100%;border-radius:5px;background:var(--c);transform-origin:100% 100%;animation:rl .6s cubic-bezier(.65,0,.35,1) infinite}@keyframes mv{to{transform:translateX(calc(var(--s)*5))}}@keyframes rl{to{transform:rotate(90deg)}}",
  params=[("--s", "block size"), ("--c", "block color"), ("durations", "keep mv = 5 x rl")])

L("shape-shift", "Shape Shift",
  "A single shape morphs from square to triangle to diamond to a smaller square, turning and changing color.",
  '<div class="s"></div>',
  ".s{--s:56px;width:var(--s);height:var(--s);background:#ff375f;clip-path:polygon(0 0,100% 0,100% 100%,0 100%);animation:sh 4.8s cubic-bezier(.65,0,.35,1) infinite}@keyframes sh{0%,16%{clip-path:polygon(0 0,100% 0,100% 100%,0 100%);transform:rotate(0);background:#ff375f}25%,41%{clip-path:polygon(50% 0,50% 0,100% 100%,0 100%);transform:rotate(90deg);background:#ff9f0a}50%,66%{clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);transform:rotate(180deg);background:#30d158}75%,91%{clip-path:polygon(18% 18%,82% 18%,82% 82%,18% 82%);transform:rotate(270deg);background:#0a84ff}100%{clip-path:polygon(0 0,100% 0,100% 100%,0 100%);transform:rotate(360deg);background:#ff375f}}",
  params=[("--s", "shape size"), ("keyframe colors", "one color per shape"), ("polygons", "edit clip-path points; keep four per shape")],
  tags=["loader", "morph", "clip-path", "css"])

L("gyro-loader", "Gyro Loader",
  "Three open rings spin on different 3D axes around a bright core, like a tiny gyroscope.",
  '<div class="g"><i></i><i></i><i></i><b></b></div>',
  ".g{--s:90px;--c:#bf5af2;position:relative;width:var(--s);height:var(--s);perspective:400px;transform-style:preserve-3d}.g i{position:absolute;inset:0;border-radius:50%;border:2px solid var(--c);border-left-color:transparent}.g i:nth-child(1){animation:x 3s linear infinite}.g i:nth-child(2){inset:13%;border-color:#64d2ff;border-bottom-color:transparent;animation:y 2.4s linear infinite}.g i:nth-child(3){inset:26%;border-color:#ff9f0a;border-top-color:transparent;animation:z 4s linear infinite}.g b{position:absolute;left:50%;top:50%;width:10px;height:10px;margin:-5px;border-radius:50%;background:#fff;box-shadow:0 0 14px #fff}@keyframes x{from{transform:rotateX(60deg) rotateZ(0)}to{transform:rotateX(60deg) rotateZ(1turn)}}@keyframes y{from{transform:rotateY(0) rotateX(20deg)}to{transform:rotateY(1turn) rotateX(20deg)}}@keyframes z{from{transform:rotateX(1turn) rotateY(45deg)}to{transform:rotateX(0) rotateY(45deg)}}",
  tags=["loader", "3d", "css"])

L("pie-timer", "Pie Timer",
  "A pie wedge sweeps around a circle like a countdown timer, fades out, and starts again.",
  '<div class="p"></div>',
  "@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.p{--s:64px;--c:#ffd60a;width:var(--s);height:var(--s);border-radius:50%;background:conic-gradient(var(--c) var(--a),#ffffff12 0);box-shadow:0 0 0 3px #0b0b0d,0 0 0 4.5px #ffffff26;animation:t 2.6s cubic-bezier(.65,0,.35,1) infinite}@keyframes t{0%{--a:0deg;opacity:1}80%{--a:360deg;opacity:1}100%{--a:360deg;opacity:0}}",
  tags=["loader", "timer", "conic", "css"])

L("conveyor-dots", "Conveyor Dots",
  "A row of dots drifts steadily to the right, a new one growing in on the left as the last one shrinks away.",
  '<div class="c">' + '<i></i>' * 5 + '</div>',
  ".c{--s:12px;--g:10px;--c:#f5f5f7;display:flex;gap:var(--g)}.c i{width:var(--s);height:var(--s);border-radius:50%;background:var(--c);animation:mv .7s cubic-bezier(.45,0,.55,1) infinite}.c i:first-child{animation-name:gr}.c i:last-child{animation-name:sh}@keyframes mv{to{transform:translateX(calc(var(--s) + var(--g)))}}@keyframes gr{from{transform:scale(0)}to{transform:translateX(calc(var(--s) + var(--g))) scale(1)}}@keyframes sh{from{transform:none}to{transform:translateX(calc(var(--s) + var(--g))) scale(0)}}",
  params=[("--s", "dot size"), ("--g", "gap"), ("animation duration", "step speed")],
  tags=["loader", "dots", "css"])


# ---------------------------------------------------------------- SCROLL
SB = "html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}"
CL = "const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));"
ON = "addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();"


def S(slug, name, summary, html, style, js, params=None, tags=None):
    fx(slug, name, "Scroll", summary, tags or ["scroll", "js", "css"], params or SP, page(SB + style, html, js + AUTOSCROLL + RMA))


HILL = '<svg class="ly" data-k="{k}" viewBox="0 0 1200 400" preserveAspectRatio="none" aria-hidden="true"><path fill="{c}" d="{d}"/></svg>'
S("parallax-hills", "Parallax Hills",
  "A hero of layered hills, sun and title that drift at different speeds as the page scrolls, creating depth.",
  '<header class="hero"><i class="sun" data-k=".5"></i><h1 data-k=".4" id="ht">Above the valley</h1>'
  + HILL.format(k=".32", c="#8f8fd8", d="M0 250 C 200 150 360 210 520 165 S 860 110 1200 200 V400 H0Z")
  + HILL.format(k=".18", c="#5b5fb0", d="M0 300 C 180 230 380 300 600 240 S 980 220 1200 290 V400 H0Z")
  + HILL.format(k=".05", c="#262b5c", d="M0 345 C 220 300 420 360 640 320 S 1000 300 1200 350 V400 H0Z")
  + '</header><section><h2>Depth from motion alone.</h2><p>Each layer drifts at its own pace, so a flat page feels deep.</p></section><section><h2>Keep it subtle.</h2><p>Small speed differences read as distance.</p></section>',
  ".hero{position:relative;height:100vh;overflow:hidden;background:linear-gradient(#f9c6a8,#d8a9d6 45%,#9aa3e6)}.sun{position:absolute;left:62%;top:20%;width:16vmin;height:16vmin;border-radius:50%;background:#fff3d6;box-shadow:0 0 80px #fff1c9}.hero h1{position:absolute;left:0;right:0;top:28%;margin:0;text-align:center;color:#fff;font-size:9vmin;letter-spacing:-.045em;text-shadow:0 4px 30px #0002}.ly{position:absolute;left:0;bottom:-2px;width:100%;height:58vh}.hero *{will-change:transform}section{min-height:70vh;display:grid;place-content:center;text-align:center;padding:0 8vw;background:#262b5c;color:#eef0ff}h2{margin:0;font-size:6vmin;letter-spacing:-.03em}section p{color:#a9aee0;font-size:2.6vmin}",
  CL + "const P=[...document.querySelectorAll('[data-k]')],ht=document.getElementById('ht');function u(){const y=scrollY;P.forEach(e=>e.style.transform=`translate3d(0,${(y*e.dataset.k).toFixed(1)}px,0)`);ht.style.opacity=cl(1-y/(innerHeight*.6))}" + ON,
  params=[("data-k", "speed factor per layer (0 = scrolls normally)"), ("layers", "SVG hills, sun and title"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "parallax", "hero", "js"])

S("pinned-showcase", "Pinned Showcase",
  "A stage pins in place while three feature steps scroll by, the visual card changing color and shape for each step.",
  '<div class="w" id="w"><div class="pin"><div class="vis"><div class="card s0" id="cd"><b id="num">01</b></div></div><div class="txt">'
  + ''.join(f'<article{" class=on" if i == 0 else ""}><small>0{i+1}</small><h2>{t}</h2><p>{p}</p></article>' for i, (t, p) in enumerate([("Capture", "Collect ideas the moment they arrive."), ("Shape", "Sort, trim and connect what matters."), ("Share", "Hand it off when it is ready.")]))
  + '</div></div></div><section class="end"><p>Three steps, one pinned stage.</p></section>',
  "body{background:#f5f5f7;color:#1d1d1f}.w{height:400vh}.pin{position:sticky;top:0;height:100vh;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:6vw;padding:0 8vw;box-sizing:border-box}.vis{display:grid;place-items:center}.card{width:min(34vw,52vh);aspect-ratio:1;display:grid;place-items:center;background-image:radial-gradient(circle at 30% 25%,#ffffff66,transparent 50%);box-shadow:0 30px 60px #0002;transform:rotate(calc(var(--k,0)*30deg - 15deg));transition:background-color .8s cubic-bezier(.22,1,.36,1),border-radius .8s cubic-bezier(.22,1,.36,1)}.card b{font-size:9vmin;color:#fff;letter-spacing:-.04em}.s0{background-color:#5e5ce6;border-radius:12%}.s1{background-color:#ff9f0a;border-radius:50%}.s2{background-color:#30d158;border-radius:50% 8%}.txt{display:grid}.txt article{grid-area:1/1;opacity:0;transform:translateY(24px);transition:opacity .6s,transform .8s cubic-bezier(.22,1,.36,1)}.txt article.on{opacity:1;transform:none}small{color:#86868b;font-weight:600}h2{margin:.4vmin 0;font-size:7vmin;letter-spacing:-.04em}article p{margin:0;color:#6e6e73;font-size:2.8vmin}.end{height:60vh;display:grid;place-items:center;color:#86868b}@media (max-width:600px){.pin{grid-template-columns:1fr;align-content:center}.card{width:46vw}}",
  CL + "const w=document.getElementById('w'),cd=document.getElementById('cd'),num=document.getElementById('num'),A=[...document.querySelectorAll('article')];let cur=0;function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight),0,.999),s=Math.floor(k*3);cd.style.setProperty('--k',k.toFixed(3));if(s!==cur){cur=s;cd.className='card s'+s;num.textContent='0'+(s+1);A.forEach((a,i)=>a.classList.toggle('on',i===s))}}" + ON,
  tags=["scroll", "sticky", "features", "js"])

ARTS = [(28, 350, "Dune"), (190, 230, "Lagoon"), (330, 280, "Bloom"), (40, 10, "Ember")]
S("clip-reveal-scroll", "Clip Reveal",
  "Image panels unveil upward with a clip-path wipe while the picture inside settles from a gentle zoom.",
  '<header><h1>Plates</h1><p>Scroll to reveal each one.</p></header>'
  + ''.join(f'<figure class="rv"><div class="img"><div class="art" style="--h:{a};--h2:{b}"></div></div><figcaption>Plate 0{i+1} \u00b7 {n}</figcaption></figure>' for i, (a, b, n) in enumerate(ARTS)),
  "body{background:#0b0b0d;color:#f5f5f7;padding-bottom:20vh}header{min-height:70vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:12vmin;letter-spacing:-.05em}header p{color:#86868b}figure{margin:0 auto 16vh;width:min(80vw,720px)}.img{aspect-ratio:16/10;border-radius:20px;overflow:hidden;clip-path:inset(100% 0 0 0 round 20px);transition:clip-path 1.2s cubic-bezier(.77,0,.18,1)}.art{position:relative;width:100%;height:100%;background:radial-gradient(circle at 70% 32%,#fff5d6 0 7%,transparent 7.5%),linear-gradient(180deg,hsl(var(--h),75%,72%),hsl(var(--h2),60%,46%));transform:scale(1.3);transition:transform 1.6s cubic-bezier(.22,1,.36,1)}.art::after{content:'';position:absolute;left:-10%;right:-10%;bottom:-20%;height:60%;background:hsl(var(--h2),40%,24%);border-radius:50% 50% 0 0}figcaption{margin-top:14px;font-size:14px;color:#86868b;opacity:0;transform:translateY(8px);transition:opacity .8s .4s,transform .8s .4s cubic-bezier(.22,1,.36,1)}.in .img{clip-path:inset(0 0 0 0 round 20px)}.in .art{transform:none}.in figcaption{opacity:1;transform:none}",
  "const io=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('in',e.isIntersecting)),{threshold:.3});document.querySelectorAll('.rv').forEach(el=>io.observe(el));",
  params=[("threshold", "how much must be visible before it reveals"), ("clip-path transition", "wipe timing"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "clip-path", "gallery", "js"])

STATS = [("98", "0", "%", "on-time deliveries"), ("12400", "0", "", "orders packed"), ("4.9", "1", "", "average rating")]
S("stat-counters", "Stat Counters",
  "A row of statistics fades up and counts from zero with an exponential ease each time it scrolls into view.",
  '<section class="pad"><h1>By the numbers</h1><p>Keep scrolling.</p></section><section class="stats" id="st">'
  + ''.join(f'<div class="s"><b data-to="{t}" data-dec="{d}" data-suf="{s}">0</b><span>{l}</span></div>' for t, d, s, l in STATS)
  + '</section><section class="pad"><p>Counts run again whenever the row returns.</p></section>',
  "body{background:#fff;color:#1d1d1f}.pad{min-height:80vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:9vmin;letter-spacing:-.045em}.pad p{color:#86868b}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:4vw;padding:10vh 8vw}.s{text-align:center;opacity:0;transform:translateY(24px);transition:opacity .8s,transform .9s cubic-bezier(.22,1,.36,1)}.s:nth-child(2){transition-delay:.1s}.s:nth-child(3){transition-delay:.2s}.in .s{opacity:1;transform:none}.s b{display:block;font-size:10vmin;letter-spacing:-.05em;font-variant-numeric:tabular-nums;background:linear-gradient(#1d1d1f,#6e6e73);-webkit-background-clip:text;background-clip:text;color:transparent}.s span{color:#86868b;font-size:2.6vmin}",
  RMJ + r'''const st=document.getElementById('st'),B=[...st.querySelectorAll('b')];
const fmt=(v,d)=>v.toLocaleString(undefined,{minimumFractionDigits:d,maximumFractionDigits:d});
function run(b,delay){const to=+b.dataset.to,d=+b.dataset.dec,suf=b.dataset.suf;cancelAnimationFrame(b._r);const t0=performance.now()+delay;
 (function s(t){const k=Math.max(0,Math.min(1,(t-t0)/1600)),e=k===1?1:1-Math.pow(2,-10*k);b.textContent=fmt(to*e,d)+suf;if(k<1)b._r=requestAnimationFrame(s)})(performance.now())}
new IntersectionObserver(([e])=>{st.classList.toggle('in',e.isIntersecting);B.forEach((b,i)=>{if(RM)b.textContent=fmt(+b.dataset.to,+b.dataset.dec)+b.dataset.suf;else if(e.isIntersecting)run(b,i*100);else{cancelAnimationFrame(b._r);b.textContent='0'}})},{threshold:.5}).observe(st);''',
  params=[("data-to / data-dec / data-suf", "target value, decimals and suffix"), ("1600", "count duration in ms"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "numbers", "stats", "js"])

MIL = [("Week 1", "Sketches", "Rough ideas on paper, nothing precious."), ("Week 3", "Prototype", "A clickable draft to test the flow."), ("Week 6", "Feedback", "Small sessions, honest notes."), ("Week 9", "Polish", "Spacing, motion and the last details."), ("Week 12", "Launch", "Out into the world, quietly.")]
S("timeline-draw", "Timeline Draw",
  "A vertical timeline line draws itself as you scroll, lighting each milestone dot and card as the line reaches it.",
  '<header><h1>How it came together</h1></header><div class="tl" id="tl"><i class="line"><i class="fill" id="fill"></i></i>'
  + ''.join(f'<div class="it{" r" if i % 2 else ""}"><b></b><time>{w}</time><h3>{t}</h3><p>{p}</p></div>' for i, (w, t, p) in enumerate(MIL))
  + '</div><footer></footer>',
  "body{background:#fff;color:#1d1d1f}header{min-height:60vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:8vmin;letter-spacing:-.045em}.tl{position:relative;width:min(86vw,760px);margin:0 auto;padding:6vh 0}.line{position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:#e5e5ea}.fill{position:absolute;inset:0;background:linear-gradient(#0a84ff,#bf5af2);transform-origin:top;transform:scaleY(0)}.it{position:relative;box-sizing:border-box;width:calc(50% - 40px);margin:0 0 14vh;padding:18px 20px;border-radius:16px;background:#f5f5f7;opacity:.3;transform:translateY(20px);transition:opacity .6s,transform .7s cubic-bezier(.22,1,.36,1)}.it.r{margin-left:auto}.it b{position:absolute;top:22px;right:-48px;width:14px;height:14px;border-radius:50%;background:#fff;border:2px solid #d1d1d6;box-sizing:border-box;transition:all .4s}.it.r b{right:auto;left:-48px}.it.on{opacity:1;transform:none}.it.on b{background:#0a84ff;border-color:#0a84ff;box-shadow:0 0 0 6px #0a84ff22}time{font-size:13px;font-weight:600;color:#0a84ff}h3{margin:4px 0;font-size:20px;letter-spacing:-.02em}.it p{margin:0;color:#6e6e73;font-size:15px}footer{height:50vh}",
  CL + "const tl=document.getElementById('tl'),fill=document.getElementById('fill'),I=[...tl.querySelectorAll('.it')];function u(){const r=tl.getBoundingClientRect(),m=innerHeight*.6;fill.style.transform=`scaleY(${cl((m-r.top)/r.height).toFixed(4)})`;I.forEach(it=>it.classList.toggle('on',it.getBoundingClientRect().top+22<m))}" + ON,
  tags=["scroll", "timeline", "js"])

NOTES = ["The path starts at the edge of the field and runs beside a low stone wall.", "Morning fog sits in the hollows and lifts slowly as the light comes up.",
         "A pair of herons stands still in the shallow water, waiting for something only they can see.", "Further on, the trees close in and the sounds of the road fade away.",
         "The bench at the top of the hill looks out over three villages and a winding river.", "Coming back takes half as long, as it always does on a familiar walk."]
S("progress-ring-scroll", "Progress Ring",
  "A frosted ring in the corner fills with the reading progress of the page and shows the percentage inside.",
  '<div class="ring" id="ring"><svg viewBox="0 0 48 48"><circle class="t" cx="24" cy="24" r="20"/><circle class="p" id="pr" cx="24" cy="24" r="20" pathLength="100"/></svg><span id="pt">0%</span></div><article><h1>Field notes</h1>'
  + ''.join(f'<p>{NOTES[i % 6]} {NOTES[(i + 2) % 6]}</p>' for i in range(10)) + '</article>',
  "body{background:#fbfbfd;color:#3a3a3c}article{max-width:640px;margin:0 auto;padding:10vh 8vw 20vh;font-size:18px;line-height:1.7}h1{font-size:44px;letter-spacing:-.04em;color:#1d1d1f}.ring{position:fixed;right:20px;bottom:20px;width:64px;height:64px;display:grid;place-items:center;border-radius:50%;background:#ffffffd9;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 6px 24px #0000001f}.ring svg{position:absolute;inset:6px;transform:rotate(-90deg)}.ring circle{fill:none;stroke-width:3.5}.t{stroke:#e5e5ea}.p{stroke:#0a84ff;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke .4s}.ring span{font:600 13px -apple-system,system-ui,sans-serif;color:#1d1d1f;font-variant-numeric:tabular-nums}.ring.done .p{stroke:#30d158}",
  CL + "const pr=document.getElementById('pr'),pt=document.getElementById('pt'),ring=document.getElementById('ring');function u(){const k=cl(scrollY/(document.documentElement.scrollHeight-innerHeight||1));pr.style.strokeDashoffset=(100-k*100).toFixed(2);pr.style.opacity=k<.005?0:1;pt.textContent=Math.round(k*100)+'%';ring.classList.toggle('done',k>.995)}" + ON,
  params=[("ring position", "right/bottom of .ring"), ("stroke colors", "#0a84ff in progress, #30d158 done"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "progress", "svg", "js"])

S("word-zoom-scroll", "Scale Through",
  "A single word scales up past the edges of the screen as you scroll, carrying you into the next scene.",
  '<div class="w" id="w"><div class="pin"><h1 id="t">Inside</h1><div class="next" id="nx"><h2>You made it in.</h2><p>One word, scaled past the edges, becomes the transition.</p></div></div></div><section class="after"><p>The rest of the page carries on as normal.</p></section>',
  ".w{height:350vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;place-items:center;background:#000}.pin h1{margin:0;font-size:22vmin;font-weight:800;letter-spacing:-.05em;color:#fff;transform-origin:3% 55%;will-change:transform}.next{position:absolute;inset:0;display:grid;place-content:center;text-align:center;background:#f5f5f7;color:#1d1d1f;opacity:0}.next h2{margin:0;font-size:8vmin;letter-spacing:-.045em}.next p{color:#6e6e73;font-size:2.8vmin}.after{min-height:60vh;display:grid;place-items:center;background:#f5f5f7;color:#86868b}",
  CL + "const w=document.getElementById('w'),t=document.getElementById('t'),nx=document.getElementById('nx');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight));t.style.transform=`scale(${Math.pow(60,cl(k/.75)).toFixed(3)})`;t.style.opacity=1-cl((k-.7)/.1);nx.style.opacity=cl((k-.55)/.25)}" + ON,
  params=[("transform-origin", "the point the word zooms into"), ("Math.pow(60, ...)", "maximum zoom"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "zoom", "sticky", "js"])

SEC = [("#f5f5f7", "#1d1d1f", "Morning", "Soft light, slow start."), ("#ffd9c2", "#3b1f12", "Midday", "Warm and bright."), ("#c9e4ff", "#0d2c4d", "Afternoon", "Clear skies, steady pace."), ("#2b1d45", "#f1e9ff", "Dusk", "Colors deepen."), ("#0b0b12", "#f5f5f7", "Night", "Quiet, at last.")]
S("bg-shift-scroll", "Color Shift",
  "The page background and text color glide smoothly to a new palette as each section takes over the screen.",
  ''.join(f'<section data-bg="{b}" data-fg="{f}"><h2>{h}</h2><p>{p}</p></section>' for b, f, h, p in SEC),
  "body{background:#f5f5f7;color:#1d1d1f;transition:background-color .9s cubic-bezier(.22,1,.36,1),color .9s cubic-bezier(.22,1,.36,1)}section{min-height:90vh;display:grid;place-content:center;text-align:center}h2{margin:0;font-size:12vmin;letter-spacing:-.05em}section p{opacity:.65;font-size:3vmin}",
  "const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){document.body.style.backgroundColor=e.target.dataset.bg;document.body.style.color=e.target.dataset.fg}}),{threshold:.55});document.querySelectorAll('section').forEach(s=>io.observe(s));",
  params=[("data-bg / data-fg", "colors for each section"), ("threshold", "how much of a section must show"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "color", "sections", "js"])

ROWW = ["Design", "Motion", "Detail", "Craft"]
rows = ''.join(f'<div class="row{" o" if i % 2 else ""}" data-d="{1 if i % 2 else -1}">' + (' \u00b7 '.join(ROWW[i:] + ROWW[:i]) + ' \u00b7 ') * 6 + '</div>' for i in range(4))
S("marquee-scroll", "Scroll Marquee",
  "Rows of oversized words slide sideways in alternating directions as the page scrolls, mixing solid and outlined type.",
  '<section class="pad"><p>Scroll</p></section><div class="rows">' + rows + '</div><section class="pad"><p>Rows move only when the page moves.</p></section>',
  "body{background:#f5f5f7;color:#1d1d1f}.pad{min-height:70vh;display:grid;place-items:center;color:#86868b}.rows{overflow:hidden;padding:6vh 0}.row{white-space:nowrap;font-size:12vmin;font-weight:800;letter-spacing:-.04em;line-height:1.08;will-change:transform}.row.o{color:transparent;-webkit-text-stroke:1.5px #1d1d1f}",
  "const R=[...document.querySelectorAll('.row')];function u(){R.forEach(r=>{const x=-r.scrollWidth*.3+r.dataset.d*scrollY*.4;r.style.transform=`translate3d(${x.toFixed(1)}px,0,0)`})}" + ON,
  params=[("data-d", "direction of each row (1 or -1)"), ("scrollY*.4", "speed relative to scrolling"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "marquee", "typography", "js"])

cards = ''.join(f'<div class="card" style="--i:{i-2};--h:{200+i*32}"><span>0{i+1}</span></div>' for i in range(5))
S("card-fan-scroll", "Scroll Card Fan",
  "A pinned stack of cards fans out into an arc as you scroll down and gathers back together as you scroll up.",
  '<div class="w" id="w"><div class="pin"><h2 id="cap">Spread the deck</h2><div class="deck" id="dk">' + cards + '</div></div></div><section class="end"><p>Five cards, one gesture.</p></section>',
  ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;align-content:center;gap:6vh;background:#101014;color:#f5f5f7;overflow:hidden}.pin h2{margin:0;font-size:6vmin;letter-spacing:-.04em}.deck{position:relative;width:min(22vw,34vh);aspect-ratio:3/4}.card{position:absolute;inset:0;border-radius:18px;background:linear-gradient(160deg,hsl(var(--h),80%,64%),hsl(calc(var(--h) + 40),70%,40%));box-shadow:0 20px 50px #0009,inset 0 0 0 1px #ffffff26;transform-origin:50% 130%;display:flex;align-items:flex-end;padding:14px;box-sizing:border-box;color:#fff;font-weight:700}.end{min-height:60vh;display:grid;place-items:center;background:#101014;color:#86868b}",
  CL + "const w=document.getElementById('w'),C=[...document.querySelectorAll('.card')],cap=document.getElementById('cap');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight)),e=1-Math.pow(1-k,3);C.forEach(c=>{const i=+c.style.getPropertyValue('--i');c.style.transform=`translateX(${(i*e*innerWidth*.05).toFixed(1)}px) rotate(${(i*e*14).toFixed(2)}deg)`});cap.style.opacity=1-cl(k*3)*.6}" + ON,
  params=[("14deg", "angle between cards when fully open"), ("transform-origin", "pivot point below the deck"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "cards", "sticky", "js"])

FACES = [("front", "translate(-50%,-50%) translateZ(calc(var(--d)/2))", "var(--w)", "var(--h)"), ("back", "translate(-50%,-50%) rotateY(180deg) translateZ(calc(var(--d)/2))", "var(--w)", "var(--h)"),
         ("right", "translate(-50%,-50%) rotateY(90deg) translateZ(calc(var(--w)/2))", "var(--d)", "var(--h)"), ("left", "translate(-50%,-50%) rotateY(-90deg) translateZ(calc(var(--w)/2))", "var(--d)", "var(--h)"),
         ("top", "translate(-50%,-50%) rotateX(90deg) translateZ(calc(var(--h)/2))", "var(--w)", "var(--d)"), ("bottom", "translate(-50%,-50%) rotateX(-90deg) translateZ(calc(var(--h)/2))", "var(--w)", "var(--d)")]
fhtml = ''.join(f'<i class="{n}" style="width:{w};height:{h};transform:{t}"></i>' for n, t, w, h in FACES)
S("turntable-scroll", "Scroll Turntable",
  "A pinned 3D box turns a full circle as you scroll, with a caption for each side fading in as it faces you.",
  '<div class="w" id="w"><div class="pin"><div class="stage"><div class="box" id="bx">' + fhtml + '</div><i class="shadow"></i></div><div class="caps">'
  + ''.join(f'<p>{c}</p>' for c in ["Front", "Side", "Back", "Other side"]) + '</div></div></div><section class="end"><p>Scroll drives the rotation.</p></section>',
  ".w{height:400vh}.pin{position:sticky;top:0;height:100vh;display:grid;place-items:center;align-content:center;gap:8vh;background:radial-gradient(ellipse at 50% 40%,#ffffff,#e8e8ed);overflow:hidden}.stage{position:relative;perspective:1200px}.box{--w:26vmin;--h:36vmin;--d:12vmin;position:relative;width:var(--w);height:var(--h);transform-style:preserve-3d;transform:rotateX(-12deg)}.box i{position:absolute;left:50%;top:50%;border-radius:2vmin;background:linear-gradient(160deg,#fafafa,#c7c7cc);box-shadow:inset 0 0 0 1px #0000000f}.box .front{background:linear-gradient(160deg,#5e5ce6,#2a2a7a)}.box .back{background:linear-gradient(160deg,#ff9f0a,#c2410c)}.box .right,.box .left{background:linear-gradient(180deg,#d1d1d6,#9a9aa2)}.shadow{position:absolute;left:50%;bottom:-7vmin;width:34vmin;height:5vmin;margin-left:-17vmin;border-radius:50%;background:radial-gradient(#0000003a,transparent 70%)}.caps{display:grid;height:4vmin}.caps p{grid-area:1/1;margin:0;text-align:center;font-size:3vmin;font-weight:600;color:#1d1d1f;opacity:0;transform:translateY(8px);transition:opacity .5s,transform .6s cubic-bezier(.22,1,.36,1)}.caps p.on{opacity:1;transform:none}.end{min-height:60vh;display:grid;place-items:center;background:#e8e8ed;color:#86868b}",
  CL + "const w=document.getElementById('w'),bx=document.getElementById('bx'),P=[...document.querySelectorAll('.caps p')];function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight));bx.style.transform=`rotateX(-12deg) rotateY(${(k*360).toFixed(2)}deg)`;const s=Math.min(3,Math.floor(((k*360+45)%360)/90));P.forEach((p,i)=>p.classList.toggle('on',i===s))}" + ON,
  params=[("--w / --h / --d", "box width, height and depth"), ("face gradients", "colors of each side"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "3d", "product", "js"])

S("circle-expand-scroll", "Circle Expand",
  "A small colored circle in a dark pinned scene grows with scrolling until it fills the screen and reveals a new scene.",
  '<div class="w" id="w"><div class="pin"><div class="a" id="a"><h1>Step through</h1><p>Keep scrolling.</p></div><div class="b" id="b"><h1>A new space</h1><p>A circular mask grows until it fills the screen.</p></div></div></div><section class="end"><p>And the page continues.</p></section>',
  ".w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.a,.b{position:absolute;inset:0;display:grid;place-content:center;text-align:center}.a{background:#0b0b0d;color:#f5f5f7}.b{background:linear-gradient(135deg,#ff9f0a,#ff375f);color:#fff;clip-path:circle(4% at 50% 50%)}h1{margin:0;font-size:10vmin;letter-spacing:-.05em}.pin p{opacity:.7;font-size:2.8vmin}.b>*{transform:scale(var(--z,.85))}.end{min-height:60vh;display:grid;place-items:center;background:#ff375f;color:#fff}",
  CL + "const w=document.getElementById('w'),a=document.getElementById('a'),b=document.getElementById('b');function u(){const k=cl((scrollY-w.offsetTop)/(w.offsetHeight-innerHeight)),e=k*k*(3-2*k);b.style.clipPath=`circle(${(4+e*72).toFixed(2)}% at 50% 50%)`;b.style.setProperty('--z',(.85+e*.15).toFixed(3));a.firstElementChild.style.transform=`scale(${(1-e*.2).toFixed(3)})`}" + ON,
  params=[("circle %", "start and end radius (4% to 76%)"), ("colors", "dark scene and gradient scene"), ("auto-scroll script", "demo only; delete it in production")],
  tags=["scroll", "clip-path", "transition", "js"])
