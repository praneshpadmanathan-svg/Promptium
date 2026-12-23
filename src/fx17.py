# Batch 17: editorial luxury typography (Text, Fonts, Buttons & Hover).
# Fonts come only from Google Fonts and every family used here is under the SIL Open Font License.
from fx1 import fx
from fx5 import css
from fx6 import btn, JS
import json
import math

RM = "const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;\n"


def GF(*fams):
    q = "&".join("family=" + f.replace(" ", "+") for f in fams)
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?{q}&display=swap" rel="stylesheet">\n')


def T(slug, name, summary, fonts, html, style, bg="#0a0a0b", fg="#f2ede4", js="", params=None, tags=None):
    code = GF(*fonts) + css(html, style, bg, fg) + (f"<script>\n{RM}{js.strip()}\n</script>\n" if js else "")
    fx(slug, name, "Text", summary, tags, params, code)


def spans(word, cls="l", inner=None):
    out = []
    for i, ch in enumerate(word):
        c = "&nbsp;" if ch == " " else ch
        out.append(f'<span class="{cls}" style="--i:{i}">{c}</span>' if inner is None else f'<span class="{inner}"><span class="{cls}" style="--i:{i}">{c}</span></span>')
    return "".join(out)


GOLD = "linear-gradient(100deg,#6f5120 0%,#b8914e 18%,#f7e7bf 30%,#c9a35e 42%,#7d5c26 56%,#d9bb7b 70%,#fff1cf 80%,#a77f3f 100%)"

# ====================================================================== TEXT

T("serif-line-mask", "Serif Line Mask",
  "Three lines of light Garamond slide up out of hidden masks one after another, framed by a tracked eyebrow and a hairline rule.",
  ["Cormorant Garamond:ital,wght@0,300;1,300", "Jost:wght@400"],
  '<div class="w"><small>Collection N&deg;&nbsp;12</small><h1><span class="ln"><b>Time, kept</b></span><span class="ln"><b><i>beautifully</i></b></span><span class="ln"><b>by hand.</b></span></h1><hr></div>',
  r'''.w{text-align:center}
small{display:block;font:400 1.7vmin/1 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#c9a96e;margin-bottom:3.4vmin;animation:f 6.5s ease infinite backwards}
h1{margin:0;font:300 11vmin/1.02 'Cormorant Garamond',serif;letter-spacing:-.01em}
h1 i{font-style:italic;color:#e8d5b0}
.ln{display:block;overflow:hidden;padding:0 .1em .08em}
.ln b{display:block;font-weight:inherit;animation:u 6.5s cubic-bezier(.77,0,.18,1) infinite backwards}
.ln:nth-child(2) b{animation-delay:.12s}.ln:nth-child(3) b{animation-delay:.24s}
hr{width:16vmin;margin:4vmin auto 0;border:0;height:1px;background:#c9a96e;animation:r 6.5s cubic-bezier(.77,0,.18,1) infinite backwards .3s}
@keyframes u{0%{transform:translateY(112%)}18%,78%{transform:none}94%,100%{transform:translateY(-112%)}}
@keyframes r{0%{transform:scaleX(0)}22%,78%{transform:scaleX(1)}94%,100%{transform:scaleX(0)}}
@keyframes f{0%{opacity:0}20%,80%{opacity:1}96%,100%{opacity:0}}''',
  params=[("lines", "one <span class=\"ln\"> per line"), ("animation-delay", ".12s stagger between lines"), ("cubic-bezier(.77,0,.18,1)", "the slow-fast-slow editorial ease")],
  tags=["text", "serif", "mask", "css-only", "editorial"])

T("verse-unfold", "Unfolding Verse",
  "A four-line poem unfolds line by line like a folded card opening toward you, with indented couplets and tiny line numbers in the margin.",
  ["EB Garamond:ital@1", "Jost:wght@500"],
  '<div class="v"><small>I.</small>'
  '<p style="--i:0"><em>01</em>Light pools along the marble floor,</p>'
  '<p style="--i:1" class="in"><em>02</em>a clock keeps counsel with the dark,</p>'
  '<p style="--i:2"><em>03</em>and somewhere past the open door</p>'
  '<p style="--i:3" class="in"><em>04</em>the evening sets its quiet mark.</p></div>',
  r'''.v{perspective:800px;margin-left:10vmin;font:italic 400 5vmin/1.55 'EB Garamond',serif;color:#2a241c}
.v small{display:block;font:500 1.8vmin 'Jost',sans-serif;letter-spacing:.35em;color:#9c7a3c;margin-bottom:2vmin}
.v p{margin:0;position:relative;transform-origin:50% 0;animation:u 9s cubic-bezier(.2,.7,.2,1) infinite backwards;animation-delay:calc(var(--i)*.55s)}
.v p.in{padding-left:2.2em}
.v em{position:absolute;left:-3.4em;top:.62em;font:500 1.4vmin 'Jost',sans-serif;letter-spacing:.2em;color:#b49a6a}
.v p.in em{left:-3.4em}
@keyframes u{0%{opacity:0;transform:rotateX(-82deg) translateY(.2em);filter:blur(3px)}14%,76%{opacity:1;transform:none;filter:none}90%,100%{opacity:0;transform:translateY(-.25em);filter:blur(2px)}}''',
  "#f3eee4", "#2a241c",
  params=[("poem lines", "one <p> per line; add class=\"in\" to indent"), ("--i", "order of each line"), ("rotateX(-82deg)", "how folded a line starts")],
  tags=["text", "serif", "poem", "3d", "css-only"])

T("rack-focus-words", "Rack Focus Words",
  "Like a camera pulling focus, a sharp plane drifts back and forth through an italic sentence while a rangefinder scale tracks it.",
  ["Playfair Display:ital@1", "Jost:wght@400"],
  '<div class="r"><h1 id="h">Every detail rewards a second, slower look.</h1><div class="sc"><span>0.3</span><span>0.5</span><span>1</span><span>2</span><span>5</span><span>&infin;</span><i id="m"></i></div></div>',
  r'''.r{display:grid;justify-items:center;gap:6vmin}
h1{margin:0 6vw;max-width:15em;text-align:center;font:italic 400 7.2vmin/1.18 'Playfair Display',serif;color:#f2ede4}
h1 .w{display:inline-block;will-change:filter}
.sc{position:relative;display:flex;justify-content:space-between;width:min(56vmin,80vw);padding-top:1.4vmin;border-top:1px solid #ffffff26;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.12em;color:#8a8070}
.sc i{position:absolute;top:-.8vmin;left:50%;width:1px;height:1.6vmin;background:#c9a96e;box-shadow:0 0 8px #c9a96e}''',
  js=r'''const h=document.getElementById('h'),m=document.getElementById('m');
const W=h.textContent.trim().split(/\s+/);h.innerHTML=W.map(w=>`<span class="w">${w}</span>`).join(' ');
const S=[...h.querySelectorAll('.w')],N=S.length;
function f(t){const p=Math.sin(t/1700)*.5+.5,c=p*(N-1);
 S.forEach((s,i)=>{const d=Math.abs(i-c);s.style.filter=`blur(${Math.min(7,d*d*1.1).toFixed(2)}px)`;s.style.opacity=(1-Math.min(.62,d*.18)).toFixed(3)});
 m.style.left=(p*100).toFixed(2)+'%';requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);''',
  params=[("sentence", "text of the <h1>"), ("d*d*1.1", "how quickly words fall out of focus"), ("t/1700", "speed of the focus pull")],
  tags=["text", "blur", "serif", "js", "cinematic"])

T("spaced-caps-settle", "Spaced Capitals Settle",
  "Wide-tracked Roman capitals drift in blurred and far apart, then tighten into a perfectly centered title over a gold hairline.",
  ["Cinzel:wght@500", "Jost:wght@400"],
  '<div class="w"><h1>Atelier du Soir</h1><i class="rl"></i><p>Fine timepieces &middot; Since the first hour</p></div>',
  r'''@property --t{syntax:'<length>';inherits:false;initial-value:0px}
.w{text-align:center}
h1{margin:0;white-space:nowrap;font:500 7vmin/1 'Cinzel',serif;text-transform:uppercase;--t:.22em;letter-spacing:var(--t);padding-left:var(--t);animation:s 7s cubic-bezier(.16,1,.3,1) infinite backwards}
.rl{display:block;height:1px;width:42vmin;margin:4vmin auto;background:linear-gradient(90deg,transparent,#c9a96e,transparent);animation:r 7s cubic-bezier(.16,1,.3,1) infinite backwards .15s}
p{margin:0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#a89a80;animation:f 7s ease infinite backwards .4s}
@keyframes s{0%{--t:.9em;opacity:0;filter:blur(8px)}30%,80%{--t:.22em;opacity:1;filter:blur(0)}95%,100%{--t:.3em;opacity:0;filter:blur(4px)}}
@keyframes r{0%{transform:scaleX(0)}30%,80%{transform:scaleX(1)}95%,100%{transform:scaleX(0)}}
@keyframes f{0%,15%{opacity:0;transform:translateY(6px)}35%,80%{opacity:1;transform:none}95%,100%{opacity:0}}''',
  params=[("--t", "final letter-spacing (.22em)"), ("0% --t", "how wide the letters start (.9em)"), ("padding-left", "keeps tracked text optically centered")],
  tags=["text", "tracking", "serif", "css-only", "luxury"])

T("italic-swash-reveal", "Italic Swash Reveal",
  "A sweeping italic word is unveiled by a slanted wipe, then a gold swash draws itself beneath it and a tracked subtitle settles in.",
  ["Playfair Display:ital@1", "Jost:wght@400"],
  '<div class="w"><h1>Reverie</h1><svg class="sw" viewBox="0 0 600 80" aria-hidden="true"><path d="M20 52 C 140 18, 260 74, 380 40 S 540 22, 584 50" pathLength="1"/></svg><p>An evening fragrance</p></div>',
  r'''.w{text-align:center}
h1{margin:0;padding:0 .14em;font:italic 400 19vmin/1.05 'Playfair Display',serif;color:#efe4d0;-webkit-mask:linear-gradient(105deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;mask:linear-gradient(105deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;animation:w 6s cubic-bezier(.7,0,.2,1) infinite}
.sw{display:block;width:62vmin;margin:-3vmin auto 0;overflow:visible}
.sw path{fill:none;stroke:#c9a96e;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:0;animation:d 6s cubic-bezier(.65,0,.35,1) infinite}
p{margin:2.4vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9c8c70;animation:f 6s ease infinite}
@keyframes w{0%{-webkit-mask-position:100% 0;mask-position:100% 0;opacity:1}40%,86%{-webkit-mask-position:0 0;mask-position:0 0;opacity:1}100%{-webkit-mask-position:0 0;mask-position:0 0;opacity:0}}
@keyframes d{0%,25%{stroke-dashoffset:1;opacity:1}55%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes f{0%,45%{opacity:0;transform:translateY(6px)}60%,86%{opacity:1;transform:none}100%{opacity:0}}''',
  "#0d0b0a",
  params=[("105deg", "slant of the wipe"), ("path d", "shape of the swash"), ("animation duration", "6s cycle, keep all three equal")],
  tags=["text", "italic", "svg", "mask", "css-only"])

T("drawn-drop-cap", "Drawn Drop Cap",
  "An oxblood Bodoni drop cap is traced in outline inside a gold frame, fills with ink, then the justified paragraph around it fades in.",
  ["Bodoni Moda:wght@400", "EB Garamond:wght@400", "Jost:wght@500"],
  '<article><small>Chapter one &middot; The bench</small><p><svg class="dc" viewBox="0 0 100 100" aria-hidden="true"><rect x="2" y="2" width="96" height="96" pathLength="1"/><text x="50" y="86" text-anchor="middle">T</text></svg><span class="sr">T</span><span class="tx">he workshop wakes before the town. Brass is polished, springs are tested, and every movement is listened to like a heartbeat before it leaves the bench. Nothing here is hurried, because nothing here is meant to be replaced.</span></p></article>',
  r'''article{width:min(80vw,66vmin);color:#2b251d}
small{display:block;font:500 1.6vmin 'Jost',sans-serif;letter-spacing:.35em;text-transform:uppercase;color:#9c7a3c;margin-bottom:2.6vmin}
p{margin:0;font:400 2.9vmin/1.55 'EB Garamond',serif;text-align:justify;hyphens:auto}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.dc{float:left;width:4.6em;height:4.6em;margin:.3em .55em 0 0;overflow:visible}
.dc rect{fill:none;stroke:#c9a96e;stroke-width:.8;stroke-dasharray:1;stroke-dashoffset:0;animation:b 8s cubic-bezier(.65,0,.35,1) infinite}
.dc text{font:400 98px 'Bodoni Moda',serif;fill:#7a2e2e;stroke:#7a2e2e;stroke-width:.8;stroke-dasharray:700;stroke-dashoffset:0;animation:l 8s ease infinite}
.tx{animation:t 8s ease infinite}
@keyframes b{0%{stroke-dashoffset:1;opacity:1}25%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes l{0%,8%{stroke-dashoffset:700;fill-opacity:0;opacity:1}38%{stroke-dashoffset:0;fill-opacity:0}52%,86%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0}}
@keyframes t{0%,40%{opacity:0;filter:blur(3px)}60%,86%{opacity:1;filter:blur(0)}100%{opacity:0}}''',
  "#f5f0e6", "#2b251d",
  params=[("drop cap letter", "the <text> in the SVG and the hidden .sr copy"), ("4.6em", "drop cap size, about three lines"), ("#7a2e2e", "ink color")],
  tags=["text", "drop-cap", "svg", "editorial", "css-only"])

T("gold-foil-leaf", "Gold Foil Leaf",
  "A heavy Bodoni word in burnished gold leaf: the metal slowly shifts, a bright glint sweeps across and tiny four-point sparkles bloom on its edges.",
  ["Bodoni Moda:wght@700", "Jost:wght@400"],
  '<div class="g"><h1 data-t="Gilded">Gilded</h1><p>Leaf on vellum &middot; Laid by hand</p>'
  + ''.join(f'<i class="s" style="left:{x}%;top:{y}%;animation-delay:{d}s"></i>' for x, y, d in [(14, 22, 0), (47, 8, 1.2), (78, 30, 2.3), (90, 58, .7), (28, 64, 1.8)]) + '</div>',
  r'''.g{position:relative;text-align:center}
h1{position:relative;margin:0;padding:0 .05em;font:700 21vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.01em;background:''' + GOLD + r''' 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:m 9s ease-in-out infinite alternate;filter:drop-shadow(0 .015em 0 #3b2a10) drop-shadow(0 .06em .08em #0009)}
h1::after{content:attr(data-t);position:absolute;inset:0;padding:inherit;background:linear-gradient(115deg,transparent 40%,#fffbe9d9 50%,transparent 60%) -60% 0/50% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sh 4.5s cubic-bezier(.6,0,.3,1) infinite}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#a8946c}
.s{position:absolute;width:2.4vmin;aspect-ratio:1;background:#fff8e1;clip-path:polygon(50% 0,58% 42%,100% 50%,58% 58%,50% 100%,42% 58%,0 50%,42% 42%);transform:scale(0);filter:drop-shadow(0 0 4px #fff4);animation:gl 3.6s ease-in-out infinite}
@keyframes m{to{background-position:100% 0}}
@keyframes sh{0%{background-position:-60% 0}60%,100%{background-position:160% 0}}
@keyframes gl{0%,70%,100%{transform:scale(0) rotate(0)}80%{transform:scale(1) rotate(45deg)}90%{transform:scale(0) rotate(90deg)}}''',
  "#0c0a08",
  params=[("gold gradient stops", "the metal colors in h1 background"), ("sh duration", "4.5s between glints"), (".s positions", "left/top of each sparkle")],
  tags=["text", "gold", "gradient", "shine", "css-only"])

T("engraved-plate", "Engraved Plate",
  "Lettering cut into a brushed steel plate with corner screws; a slowly moving light shifts the highlight and shadow inside every groove.",
  ["Cinzel:wght@600", "Jost:wght@500"],
  '<div class="pl" id="pl"><i class="sc"></i><i class="sc"></i><i class="sc"></i><i class="sc"></i><small>Reference</small><h1>N&deg; 0427</h1><p>Calibre Lune &middot; Hand finished</p></div>',
  r'''.pl{position:relative;width:min(84vw,92vmin);padding:6vmin 4vmin;box-sizing:border-box;text-align:center;border-radius:1.2vmin;background:radial-gradient(circle at var(--lx,50%) var(--ly,10%),#ffffff4d,transparent 55%),repeating-linear-gradient(90deg,#ffffff0a 0 1px,#0000000c 1px 3px),linear-gradient(160deg,#cfd2d6,#9ea3a9 45%,#c3c7cc 70%,#8d9298);box-shadow:inset 0 1px 0 #fff9,inset 0 -2px 3px #0005,0 30px 60px #000b}
.sc{position:absolute;width:1.7vmin;height:1.7vmin;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f2f2f2,#777);box-shadow:inset 0 0 0 1px #0004,0 1px 0 #fff6}
.sc::after{content:'';position:absolute;left:15%;right:15%;top:45%;height:10%;background:#4449;transform:rotate(35deg)}
.sc:nth-child(1){left:2vmin;top:2vmin}.sc:nth-child(2){right:2vmin;top:2vmin}.sc:nth-child(3){left:2vmin;bottom:2vmin}.sc:nth-child(4){right:2vmin;bottom:2vmin}
h1{margin:1.5vmin 0;font:600 13vmin/1 'Cinzel',serif;letter-spacing:.04em;color:#8b9096}
small,p{display:block;margin:0;font:500 1.8vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;text-transform:uppercase;color:#6c7177}''',
  "#121416",
  js=r'''const pl=document.getElementById('pl'),E=[...pl.querySelectorAll('h1,small,p')];
function set(a){const c=Math.cos(a),s=Math.sin(a);pl.style.setProperty('--lx',(50+c*45).toFixed(1)+'%');pl.style.setProperty('--ly',(50+s*45).toFixed(1)+'%');
 E.forEach(e=>{const k=e.tagName==='H1'?2:1;e.style.textShadow=`${(c*k).toFixed(2)}px ${(s*k).toFixed(2)}px 0 #000a,${(-c*k).toFixed(2)}px ${(-s*k).toFixed(2)}px 0 #ffffffc0`})}
set(-1.9);if(!RM)(function f(t){set(-1.57+Math.sin(t/2200)*1.3);requestAnimationFrame(f)})(0);''',
  params=[("a (light angle)", "-1.57 is light from the top"), ("k", "groove depth in px"), ("plate gradient", "steel tones in .pl background")],
  tags=["text", "metal", "engraved", "js", "light"])

T("blind-emboss", "Blind Emboss",
  "Ivory lettering raised out of cotton paper in the same color, only visible through the soft highlights and shadows of a light circling above it.",
  ["Italiana", "Jost:wght@400"],
  '<svg class="tex" aria-hidden="true"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .34 0 0 0 .09 0"/></filter><rect width="100%" height="100%" filter="url(#pp)"/></svg>'
  '<div class="cd" id="cd"><h1>Maison</h1><p>Cotton paper &middot; Pressed by hand</p></div>',
  r'''.tex{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:2}
body{background:radial-gradient(circle at var(--lx,30%) var(--ly,30%),#fbf8f2,#ece5d8 70%)}
.cd{text-align:center}
h1{margin:0;font:400 22vmin/1 'Italiana',serif;letter-spacing:.06em;padding-left:.06em;color:#eee7da}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#e9e1d3}''',
  "#efe8dc", "#eee7da",
  js=r'''const E=[...document.querySelectorAll('h1,p')],B=document.body.style;
function set(a){const c=Math.cos(a),s=Math.sin(a);B.setProperty('--lx',(50+c*40).toFixed(1)+'%');B.setProperty('--ly',(50+s*40).toFixed(1)+'%');
 E.forEach(e=>{const k=e.tagName==='H1'?2.2:.9;e.style.textShadow=`${(c*k).toFixed(2)}px ${(s*k).toFixed(2)}px ${k*.6}px #ffffff,${(-c*k*1.6).toFixed(2)}px ${(-s*k*1.6).toFixed(2)}px ${k*1.6}px #6b5a3f40`})}
set(-2.2);if(!RM)(function f(t){set(-2.2+t/2600);requestAnimationFrame(f)})(0);''',
  params=[("text color", "keep it within a shade of the paper"), ("k", "height of the emboss"), ("t/2600", "speed of the circling light")],
  tags=["text", "emboss", "paper", "js", "light"])

T("light-beam-reveal", "Light Beam Reveal",
  "A dark stage where a single theatre beam sweeps side to side, lighting only the part of the serif title it touches and leaving a warm pool on the floor.",
  ["Bodoni Moda:wght@600", "Jost:wght@400"],
  '<div class="st" id="st"><i class="bm"></i><i class="pool"></i><h1>Revealed</h1><p>by a single beam of light</p></div>',
  r'''.st{position:fixed;inset:0;display:grid;place-content:center;text-align:center;--x:50vw;overflow:hidden}
h1{position:relative;margin:0;padding:0 .06em;font:600 19vmin/1.1 'Bodoni Moda',serif;background:radial-gradient(26vmin 70vmin at var(--hx,50%) 45%,#fff6e2,#d9bd85 38%,#221e1a 78%);-webkit-background-clip:text;background-clip:text;color:transparent}
p{position:relative;margin:1vmin 0 0;font:400 1.9vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#5e554b}
.bm{position:absolute;left:var(--x);top:-8%;width:64vmin;height:120%;transform:translateX(-50%);background:linear-gradient(#fff3d966,#fff3d914 70%,transparent);clip-path:polygon(47% 0,53% 0,100% 100%,0 100%);filter:blur(12px);mix-blend-mode:screen;pointer-events:none}
.pool{position:absolute;left:var(--x);bottom:4%;width:70vmin;height:12vmin;transform:translateX(-50%);background:radial-gradient(closest-side,#fff1d32a,transparent);pointer-events:none}''',
  "#070707",
  js=r'''const st=document.getElementById('st'),h=st.querySelector('h1');
function set(x){st.style.setProperty('--x',x+'px');const r=h.getBoundingClientRect();h.style.setProperty('--hx',(x-r.left).toFixed(1)+'px')}
set(innerWidth/2);addEventListener('resize',()=>set(innerWidth/2));
if(!RM)(function f(t){set(innerWidth*(.5+Math.sin(t/1900)*.36));requestAnimationFrame(f)})(0);''',
  params=[("26vmin 70vmin", "size of the lit area on the text"), (".36", "how far the beam travels"), ("t/1900", "sweep speed")],
  tags=["text", "light", "spotlight", "js", "theatre"])

WORDS = ["Autumn", "Riviera", "Nocturne", "Solstice"]
slot = ''.join(f'<span class="wd" style="--w:{k}">' + spans(w) + '</span>' for k, w in enumerate(WORDS))
T("collection-carousel", "Collection Carousel",
  "The season word in a headline rolls through a list of collection names, each letter sliding up through a mask in a quick, elegant stagger.",
  ["DM Serif Display:ital@0;1", "Jost:wght@400"],
  f'<div class="c"><small>Now presenting</small><h1>The <span class="slot" aria-label="{WORDS[0]}">{slot}</span><br>Collection</h1></div>',
  r'''.c{text-align:center}
small{display:block;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#a8946c;margin-bottom:2.6vmin}
h1{margin:0;font:400 11vmin/1.08 'DM Serif Display',serif}
.slot{display:inline-grid;vertical-align:-.14em;font-style:italic;color:#d6b98c;text-align:left}
.wd{grid-area:1/1;overflow:hidden;padding:0 .1em .14em;white-space:nowrap}
.wd .l{display:inline-block;transform:translateY(115%);animation:c 12s cubic-bezier(.76,0,.24,1) infinite backwards;animation-delay:calc(var(--w)*3s + var(--i)*.035s)}
.wd:first-child .l{transform:none}
@keyframes c{0%{transform:translateY(115%)}5%,24%{transform:none}29%,100%{transform:translateY(-115%)}}''',
  "#0e0c0b",
  params=[("WORDS", "one .wd span per collection; 3s each"), ("12s", "cycle = 3s x number of words"), ("--i*.035s", "letter stagger")],
  tags=["text", "carousel", "serif", "letters", "css-only"])

ROWS = [[("07:40", "GENEVA", "04"), ("08:15", "FLORENCE", "11"), ("09:05", "LISBON", "07")],
        [("10:20", "VIENNA", "02"), ("11:45", "KYOTO", "09"), ("12:30", "MONACO", "05")],
        [("14:10", "PARIS", "03"), ("15:55", "SEVILLE", "08"), ("17:25", "SALZBURG", "12")]]
SETS = [[f"{a} {b:<8} {c:>2}" for a, b, c in s] for s in ROWS]
assert all(len(r) == 17 for s in SETS for r in s)
T("grand-departures-board", "Grand Departures Board",
  "A black-and-ivory split-flap board where every character clatters through the alphabet to its new letter, row by row, like a grand old station.",
  ["Jost:wght@500", "Cormorant Garamond:ital,wght@1,500"],
  '<div class="bd"><header><h2>Departures</h2><span>Time &middot; Destination &middot; Gate</span></header><div id="rows" class="rows"></div></div>',
  r'''.bd{padding:3.4vmin 3.6vmin 3.8vmin;border-radius:1vmin;background:#0d0c0b;box-shadow:0 0 0 1px #c9a96e40,0 30px 60px #000c}
header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2.4vmin;padding-bottom:1.4vmin;border-bottom:1px solid #c9a96e33}
h2{margin:0;font:italic 500 5vmin/1 'Cormorant Garamond',serif;color:#d6b98c}
header span{font:500 1.4vmin 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#7d7466}
.rows{display:grid;gap:1.1vmin}
.row{display:flex}
.ch{position:relative;display:inline-grid;place-items:center;width:3.5vmin;height:5.2vmin;margin:0 .22vmin;border-radius:.5vmin;background:linear-gradient(#1d1c1a 50%,#151412 50%);box-shadow:inset 0 1px 0 #ffffff0d,0 2px 3px #0009;font:500 3.3vmin/1 'Jost',sans-serif;color:#f2e8d2;perspective:200px;overflow:hidden}
.ch::after{content:'';position:absolute;left:0;right:0;top:50%;height:1px;background:#000b}
.ch span{display:block}
.ch:nth-child(n+16){color:#d6b98c}
.ch.f span{animation:fl .12s ease-out}
@keyframes fl{from{transform:rotateX(-85deg);opacity:.35}}''',
  "#1a1816",
  js="const SETS=" + json.dumps(SETS) + r''';
const A=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:',rows=document.getElementById('rows'),cells=[];
SETS[0].forEach(()=>{const r=document.createElement('div');r.className='row';for(let i=0;i<17;i++){const b=document.createElement('b');b.className='ch';b.innerHTML='<span> </span>';r.appendChild(b);cells.push(b)}rows.appendChild(r)});
function show(set,instant){const s=set.join('');cells.forEach((c,i)=>{const sp=c.firstChild,tg=s[i];if(instant){sp.textContent=tg;return}
 let k=A.indexOf(sp.textContent);const g=A.indexOf(tg);if(k===g)return;
 setTimeout(function st(){k=(k+1)%A.length;sp.textContent=A[k];c.classList.remove('f');void c.offsetWidth;c.classList.add('f');if(k!==g)setTimeout(st,40)},i*16)})}
let n=0;show(SETS[0],RM);if(!RM)setInterval(()=>{n=(n+1)%SETS.length;show(SETS[n])},5600);''',
  params=[("SETS", "rows of 17 characters: time, destination, gate"), ("40 ms", "flap speed per letter"), ("5600 ms", "time between board updates")],
  tags=["text", "split-flap", "board", "js", "travel"])

digits = ''.join(f'<b style="--a:{i * 360 / 31:.4f}deg">{i + 1}</b>' for i in range(31))
ixs = ''.join(f'<i class="ix" style="--r:{k * 30}deg"></i>' for k in range(12) if k != 3)
T("date-wheel-window", "Date Wheel Window",
  "A sunray watch dial whose date wheel clicks forward one numeral at a time behind a framed window at three o'clock, while gold hands sweep.",
  ["Libre Bodoni:wght@500", "Cinzel:wght@500"],
  f'<div class="dial"><i class="sun"></i>{ixs}<div class="clip"><div class="wh" id="wh">{digits}</div></div><i class="win"></i><small class="nm">Automatique</small><i class="hd hh"></i><i class="hd mh"></i><i class="hd sh"></i><i class="pin"></i></div>',
  r'''.dial{--D:min(76vmin,76vw);position:relative;width:var(--D);height:var(--D);border-radius:50%;background:radial-gradient(circle at 50% 38%,#24396a,#0d1a33 72%);box-shadow:0 0 0 1.2vmin #161616,0 0 0 1.6vmin #c9a96e,0 0 0 2vmin #3a2f1e,0 4vmin 8vmin #000c;overflow:hidden}
.sun{position:absolute;inset:0;border-radius:50%;background:repeating-conic-gradient(#ffffff07 0 1deg,#0000 1deg 2deg)}
.ix{position:absolute;left:50%;top:47%;width:1.1%;height:6%;margin-left:-.55%;border-radius:2px;background:linear-gradient(90deg,#a8843f,#f4e2b8,#a8843f);transform:rotate(var(--r)) translateY(-610%)}
.clip{position:absolute;inset:0;background:#f4efe4;clip-path:inset(45.5% 6% 45.5% 80%)}
.wh{position:absolute;inset:0;transition:transform .7s cubic-bezier(.34,1.56,.64,1)}
.wh b{position:absolute;left:45%;top:46%;width:10%;height:8%;display:grid;place-items:center;font:500 calc(var(--D)*.058)/1 'Libre Bodoni',serif;color:#141414;transform:rotate(var(--a)) translateX(calc(var(--D)*.37))}
.win{position:absolute;left:80%;right:6%;top:45.5%;bottom:45.5%;border-radius:.3vmin;box-shadow:inset 0 0 0 .35vmin #c9a96e,inset 0 .6vmin 1vmin #0006;background:linear-gradient(160deg,#ffffff40,transparent 45%)}
.nm{position:absolute;left:0;right:0;top:29%;text-align:center;font:500 calc(var(--D)*.026) 'Cinzel',serif;letter-spacing:.34em;padding-left:.34em;color:#c9a96e}
.hd{position:absolute;left:50%;bottom:50%;transform-origin:50% 100%;border-radius:1vmin;background:linear-gradient(90deg,#a8843f,#f4e2b8,#a8843f);animation:rot linear infinite}
.hh{width:2.2%;margin-left:-1.1%;height:24%;--s:300deg;animation-duration:720s}
.mh{width:1.6%;margin-left:-.8%;height:36%;--s:60deg;animation-duration:60s}
.sh{width:.5%;margin-left:-.25%;height:40%;--s:200deg;animation-duration:20s;background:#e9d3a1}
.pin{position:absolute;left:50%;top:50%;width:4%;height:4%;margin:-2%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff1cf,#a8843f)}
.hd{transform:rotate(var(--s))}
@keyframes rot{from{transform:rotate(var(--s))}to{transform:rotate(calc(var(--s) + 1turn))}}''',
  "#06080d",
  js=r'''const wh=document.getElementById('wh'),S=360/31;let d=0;
if(!RM)setInterval(()=>{d++;wh.style.transform=`rotate(${(-d*S).toFixed(3)}deg)`},1800);''',
  params=[("--D", "dial diameter"), ("1800 ms", "time between date changes"), ("clip-path inset", "position of the date window")],
  tags=["text", "numerals", "watch", "js", "dial"])

R1 = ["Lumi&egrave;re", "Velours", "Ambre", "Silence", "Rivi&egrave;re", "Opaline"]
R2 = ["Made by hand", "Since the first light", "By appointment only", "Paris &middot; Kyoto &middot; Geneva"]
r1 = ''.join((f'<em>{w}</em>' if k % 2 else f'<span>{w}</span>') + '<i>&#10022;</i>' for k, w in enumerate(R1)) * 2
r2 = ''.join(f'<span>{w}</span><i>&mdash;</i>' for w in R2) * 3
T("serif-procession", "Serif Procession",
  "Two slow bands of type glide past in opposite directions: large Garamond words alternating roman and italic, and a fine tracked caption line.",
  ["Cormorant Garamond:ital,wght@0,300;1,300", "Jost:wght@300"],
  f'<div class="wrap"><div class="row r1"><div class="tr">{r1}</div></div><div class="row r2"><div class="tr">{r2}</div></div></div>',
  r'''.wrap{width:100%;display:grid;-webkit-mask:linear-gradient(90deg,#0000,#000 16%,#000 84%,#0000);mask:linear-gradient(90deg,#0000,#000 16%,#000 84%,#0000)}
.row{overflow:hidden;border-top:1px solid #c9a96e33;padding:2.4vmin 0}
.row:last-child{border-bottom:1px solid #c9a96e33}
.tr{display:flex;width:max-content;align-items:center;gap:5vmin;animation:m 70s linear infinite}
.r1 .tr{font:300 12vmin/1.05 'Cormorant Garamond',serif;color:#efe6d6}
.r1 em{font-style:italic;color:#d6b98c}
.r1 i{font-style:normal;font-size:.3em;color:#c9a96e}
.r2 .tr{gap:3vmin;font:300 2.2vmin 'Jost',sans-serif;letter-spacing:.5em;text-transform:uppercase;color:#a89a80;animation-direction:reverse;animation-duration:50s}
.r2 i{font-style:normal;color:#c9a96e66}
@keyframes m{to{transform:translateX(-50%)}}''',
  "#0c0b0a",
  params=[("R1 / R2", "word lists; each row repeats its list so it loops seamlessly"), ("70s / 50s", "row speeds"), ("mask", "edge fade width")],
  tags=["text", "marquee", "serif", "css-only", "editorial"])

T("gilded-fill", "Gilded Fill",
  "A hairline gold outline of a Bodoni word fills with molten gold from the bottom up, a bright meniscus riding the surface, then drains away.",
  ["Bodoni Moda:wght@800", "Jost:wght@400"],
  '<div class="w"><h1>Aurum</h1><p><span>N&deg; 01 / 50</span><span>Gilt edition</span></p></div>',
  r'''@property --h{syntax:'<percentage>';inherits:false;initial-value:100%}
.w{text-align:center}
h1{margin:0;padding:0 .04em;font:800 23vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.01em;-webkit-text-stroke:1.2px #c9a96e;color:transparent;--h:100%;background:linear-gradient(to top,#7d5c26,#c9a35e calc(var(--h)*.5),#f6e5bb var(--h),#fffaf0 var(--h),#fffaf0 calc(var(--h) + .8%),transparent calc(var(--h) + .8%));-webkit-background-clip:text;background-clip:text;animation:f 6.5s cubic-bezier(.65,0,.35,1) infinite}
p{display:flex;justify-content:space-between;width:60vmin;margin:2.6vmin auto 0;padding-top:1.6vmin;border-top:1px solid #c9a96e40;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.38em;text-transform:uppercase;color:#a8946c}
@keyframes f{0%{--h:0%}45%,80%{--h:102%}100%{--h:0%}}''',
  "#0b0a09",
  params=[("--h keyframes", "fill level over time"), ("-webkit-text-stroke", "outline width and color"), ("gradient stops", "gold tones of the fill")],
  tags=["text", "gold", "outline", "fill", "css-only"])

ticks = []
for k in range(60):
    L = 11 if k % 5 == 0 else 6
    w = 2 if k % 5 == 0 else 1
    ticks.append(f'<line x1="200" y1="5" x2="200" y2="{5 + L}" stroke-width="{w}" transform="rotate({k * 6} 200 200)"/>')
nums = ''.join(f'<text x="200" y="35" transform="rotate({k * 6} 200 200)">{k if k else 60}</text>' for k in range(0, 60, 10))
T("watch-bezel-ring", "Watch Bezel Ring",
  "A navy dive-style bezel with gold minute ticks and numerals slowly turns around a Latin inscription ring that rotates the other way, framing a serif title.",
  ["Cinzel:wght@500", "Cormorant Garamond:ital,wght@1,400"],
  '<div class="bz"><svg viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="182" fill="none" stroke="#0f1a2e" stroke-width="36"/><circle cx="200" cy="200" r="200" fill="none" stroke="#c9a96e" stroke-width="2"/><circle cx="200" cy="200" r="160" fill="none" stroke="#c9a96e66" stroke-width="1"/>'
  '<g class="out"><g stroke="#d6b98c">' + ''.join(ticks) + '</g><g class="nu">' + nums + '</g></g>'
  '<defs><path id="ir" d="M200 200m-128 0a128 128 0 1 1 256 0a128 128 0 1 1-256 0"/></defs>'
  '<g class="in"><text class="ins"><textPath href="#ir" textLength="800" lengthAdjust="spacing">TEMPUS &middot; FIDELIS &middot; LUMEN &middot; HORA &middot; TEMPUS &middot; FIDELIS &middot; LUMEN &middot; HORA &middot; </textPath></text></g>'
  '<path d="M192 2 L208 2 L200 16 Z" fill="#f4e2b8"/></svg><div class="ct"><small>Est. at dusk</small><h1>Heure Bleue</h1></div></div>',
  r'''.bz{position:relative;width:min(84vmin,84vw);aspect-ratio:1}
.bz svg{width:100%;height:100%;overflow:visible}
.out{transform-box:view-box;transform-origin:200px 200px;animation:r 60s linear infinite}
.in{transform-box:view-box;transform-origin:200px 200px;animation:r 90s linear infinite reverse}
.nu text{font:500 12px 'Cinzel',serif;fill:#efe6d6;text-anchor:middle}
.ins{font:500 11px 'Cinzel',serif;fill:#c9a96e;letter-spacing:2px}
.ct{position:absolute;inset:0;display:grid;place-content:center;text-align:center}
.ct small{font:500 1.5vmin 'Cinzel',serif;letter-spacing:.4em;padding-left:.4em;color:#a8946c}
.ct h1{margin:.8vmin 0 0;font:italic 400 8.4vmin/1 'Cormorant Garamond',serif;color:#f2ede4}
@keyframes r{to{transform:rotate(1turn)}}''',
  "#070b14",
  params=[("textPath text", "the inscription; textLength keeps it closed"), ("60s / 90s", "bezel and inscription speeds"), ("stroke #0f1a2e", "bezel color")],
  tags=["text", "circular", "svg", "watch", "css-only"])

T("character-ascent", "Character Ascent",
  "Each letter of a Playfair word climbs out from under its own baseline with a slight tilt, warming from gold to ivory as it settles, then dissolves upward.",
  ["Playfair Display:wght@500", "Jost:wght@400"],
  '<div class="w"><h1 aria-label="Serenity">' + spans("Serenity", "l", "m") + '</h1><p>A study in stillness</p></div>',
  r'''.w{text-align:center}
h1{margin:0;font:500 17vmin/1.1 'Playfair Display',serif;letter-spacing:-.01em}
.m{display:inline-block;overflow:hidden;padding:0 .02em .12em;margin-bottom:-.12em;vertical-align:bottom}
.l{display:inline-block;transform-origin:0 100%;animation:a 6s cubic-bezier(.16,1,.3,1) infinite backwards;animation-delay:calc(var(--i)*.07s)}
p{margin:2.4vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9c8c70;animation:f 6s ease infinite backwards .6s}
@keyframes a{0%{transform:translateY(108%) rotate(12deg);color:#c9a96e;filter:blur(4px)}24%{transform:none;color:#f2ede4;filter:blur(0)}78%{transform:none;opacity:1;filter:blur(0)}92%,100%{transform:translateY(-35%);opacity:0;filter:blur(6px)}}
@keyframes f{0%{opacity:0}22%,72%{opacity:1}88%,100%{opacity:0}}''',
  "#0b0a0c",
  params=[("word", "letters inside .m wrappers"), ("rotate(12deg)", "tilt as letters rise"), ("--i*.07s", "letter stagger")],
  tags=["text", "letters", "stagger", "serif", "css-only"])

T("script-ink-writing", "Script Ink Writing",
  "A copperplate script word is written left to right by a glowing nib: the outline is inked first, then the strokes fill with champagne gold.",
  ["Pinyon Script", "Jost:wght@400"],
  '<div class="w"><svg viewBox="0 0 800 260" aria-label="Merci"><defs><clipPath id="cp"><rect class="cr" x="130" y="0" width="540" height="260"/></clipPath></defs>'
  '<text class="sig" x="400" y="180" text-anchor="middle" clip-path="url(#cp)">Merci</text><circle class="nib" cx="130" cy="150" r="4"/></svg><p>With gratitude</p></div>',
  r'''.w{text-align:center}
svg{width:min(92vw,110vmin);overflow:visible}
.cr{transform-box:fill-box;transform-origin:0 0;animation:c 7s cubic-bezier(.45,.05,.55,.95) infinite}
.sig{font:400 168px 'Pinyon Script',cursive;fill:#e9d3a1;stroke:#e9d3a1;stroke-width:1;stroke-dasharray:1400;stroke-dashoffset:0;animation:s 7s ease-in-out infinite}
.nib{fill:#fff4d6;filter:drop-shadow(0 0 6px #ffd98a);opacity:0;animation:n 7s cubic-bezier(.45,.05,.55,.95) infinite}
p{margin:0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#8e826e}
@keyframes c{0%{transform:scaleX(0)}60%,100%{transform:scaleX(1)}}
@keyframes s{0%{stroke-dashoffset:1400;fill-opacity:0;opacity:1}55%{stroke-dashoffset:0;fill-opacity:0}72%,88%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0;fill-opacity:1;stroke-dashoffset:0}}
@keyframes n{0%{opacity:1;transform:translate(0,0)}15%{transform:translate(80px,18px)}30%{transform:translate(200px,-30px)}45%{transform:translate(340px,20px)}60%{opacity:1;transform:translate(540px,-10px)}64%,100%{opacity:0;transform:translate(540px,-10px)}}''',
  "#0e0c0b",
  params=[("word", "text of .sig and the aria-label"), ("clip rect x/width", "span of the writing, match the word"), ("7s", "full cycle; keep the three animations equal")],
  tags=["text", "script", "svg", "handwriting", "css-only"])

T("ruled-title-card", "Ruled Title Card",
  "A centered title card where gold hairlines grow outward from small diamonds above and below a Garamond title with an italic accent.",
  ["Cormorant Garamond:ital,wght@0,300;1,300", "Jost:wght@400"],
  '<div class="c"><small class="n">N&deg; 07</small><div class="r"><i></i><b></b><i></i></div><h1>The <em>Quiet</em> Hour</h1><div class="r"><i></i><b></b><i></i></div><p>An evening edition &middot; Autumn</p></div>',
  r'''.c{display:grid;justify-items:center;gap:3vmin;text-align:center}
.n{font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;color:#9c7a3c;animation:fd 7s ease infinite backwards}
.r{display:flex;align-items:center;gap:1.6vmin;width:min(64vmin,80vw)}
.r i{flex:1;height:1px;background:#9c7a3c;transform-origin:right;animation:ln 7s cubic-bezier(.77,0,.18,1) infinite backwards}
.r i+b+i{transform-origin:left}
.r b{width:1.1vmin;height:1.1vmin;background:#9c7a3c;transform:rotate(45deg);animation:dm 7s cubic-bezier(.34,1.56,.64,1) infinite backwards}
h1{margin:0;font:300 10vmin/1 'Cormorant Garamond',serif;letter-spacing:.01em;animation:tt 7s cubic-bezier(.16,1,.3,1) infinite backwards .2s}
h1 em{color:#7a2e2e}
p{margin:0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#7d7466;animation:fd 7s ease infinite backwards .5s}
@keyframes ln{0%,6%{transform:scaleX(0)}30%,82%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
@keyframes dm{0%{transform:rotate(-45deg) scale(0)}10%,84%{transform:rotate(45deg) scale(1)}96%,100%{transform:rotate(135deg) scale(0)}}
@keyframes tt{0%,8%{opacity:0;letter-spacing:.14em;filter:blur(6px)}34%,82%{opacity:1;letter-spacing:.01em;filter:blur(0)}96%,100%{opacity:0}}
@keyframes fd{0%,12%{opacity:0}34%,82%{opacity:1}96%,100%{opacity:0}}''',
  "#f4efe6", "#1d1913",
  params=[("title", "text of the <h1>; <em> for the accent"), ("#9c7a3c", "rule and diamond color"), ("7s", "cycle length")],
  tags=["text", "title", "rules", "editorial", "css-only"])

CHAP = [["The Workshop", "Where each piece begins: a bench, a lamp and a patient pair of hands."],
        ["The Material", "Gold, steel and enamel, chosen for how they age rather than how they shine."],
        ["The Hand", "Every edge is finished by eye, then checked again in the morning light."],
        ["The Hour", "At last the movement is wound and left to keep time on its own."]]
T("chapter-index", "Chapter Index",
  "A large Bodoni Roman numeral rolls to the next chapter while the italic chapter title and its note blur across, with a hairline timing each chapter.",
  ["Bodoni Moda:wght@400", "Cormorant Garamond:ital,wght@1,400", "Jost:wght@400"],
  '<div class="ci"><div class="num"><div class="rl" id="rl"><b>I</b><b>II</b><b>III</b><b>IV</b><b>I</b></div></div>'
  f'<div class="tx"><small>Chapter</small><div id="tb"><h2>{CHAP[0][0]}</h2><p>{CHAP[0][1]}</p></div><i class="bar"><i id="pg"></i></i></div></div>',
  r'''.ci{display:flex;align-items:center;gap:6vmin}
.num{height:1em;overflow:hidden;font:400 26vmin/1 'Bodoni Moda',serif;color:#e9dcc2}
.rl{transition:transform .9s cubic-bezier(.76,0,.24,1)}
.rl b{display:block;height:1em;min-width:1.7em;text-align:right;font-weight:400}
.tx{width:min(44vmin,40vw);display:grid;gap:1.6vmin}
small{font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.42em;text-transform:uppercase;color:#c9a96e}
#tb{transition:opacity .5s,filter .5s,transform .5s cubic-bezier(.2,.8,.2,1)}
#tb.out{opacity:0;filter:blur(6px);transform:translateY(8px)}
h2{margin:0;font:italic 400 6.4vmin/1.05 'Cormorant Garamond',serif;color:#f2ede4}
p{margin:1.4vmin 0 0;font:400 2vmin/1.6 'Jost',sans-serif;color:#9d9384}
.bar{display:block;height:1px;background:#ffffff1f;margin-top:1vmin}
#pg{display:block;height:100%;background:#c9a96e;transform-origin:left;transform:scaleX(0)}''',
  "#0c0b0a",
  js="const C=" + json.dumps(CHAP) + r''';
const rl=document.getElementById('rl'),tb=document.getElementById('tb'),pg=document.getElementById('pg'),D=3600;let k=0;
function bar(){pg.style.transition='none';pg.style.transform='scaleX(0)';void pg.offsetWidth;pg.style.transition=`transform ${D}ms linear`;pg.style.transform='scaleX(1)'}
function next(){k++;rl.style.transition='';rl.style.transform=`translateY(${-k}em)`;tb.classList.add('out');
 setTimeout(()=>{const c=C[k%C.length];tb.querySelector('h2').textContent=c[0];tb.querySelector('p').textContent=c[1];tb.classList.remove('out')},500);
 if(k===C.length)setTimeout(()=>{rl.style.transition='none';rl.style.transform='none';k=0;void rl.offsetWidth},950);bar()}
if(!RM){bar();setInterval(next,D)}''',
  params=[("C", "chapter titles and notes"), ("numerals", "one <b> per chapter plus a copy of the first"), ("D", "3600 ms per chapter")],
  tags=["text", "numerals", "editorial", "js", "slider"])

SENT = "Some things are made to be noticed. Others are made to be *remembered,* quietly, for a lifetime."
ws = SENT.split()
sent = ' '.join((f'<span class="wd" style="--i:{i}"><em>{w.strip("*")}</em></span>' if w.startswith('*') else f'<span class="wd" style="--i:{i}">{w}</span>') for i, w in enumerate(ws))
T("whispered-sentence", "Whispered Sentence",
  "A long sentence is spoken word by word: each word lifts in softly as its letter-spacing tightens, with a hairline pacing the reading underneath.",
  ["Newsreader:ital,wght@0,300;1,300"],
  f'<div class="s"><p>{sent}</p><i class="pace"></i></div>',
  r'''.s{display:grid;justify-items:center;gap:5vmin;margin:0 8vw}
p{margin:0;max-width:17em;text-align:center;font:300 6.4vmin/1.3 'Newsreader',serif;color:#211d18}
em{color:#7a2e2e}
.wd{display:inline-block;animation:w 11s cubic-bezier(.2,.8,.2,1) infinite backwards;animation-delay:calc(var(--i)*.24s)}
.pace{display:block;width:30vmin;height:1px;background:#9c7a3c;transform-origin:left;animation:p 11s linear infinite}
@keyframes w{0%{opacity:0;transform:translateY(.35em);letter-spacing:.14em;filter:blur(2px)}9%,74%{opacity:1;transform:none;letter-spacing:0;filter:blur(0)}86%,100%{opacity:0;filter:blur(3px)}}
@keyframes p{0%{transform:scaleX(0);opacity:1}40%,82%{transform:scaleX(1);opacity:1}95%,100%{transform:scaleX(1);opacity:0}}''',
  "#f6f2ea", "#211d18",
  params=[("SENT", "the sentence; wrap a word in * for the italic accent"), ("--i*.24s", "reading pace per word"), ("11s", "full cycle")],
  tags=["text", "words", "serif", "css-only", "reading"])

T("soft-serif-morph", "Soft Serif Morph",
  "A variable Fraunces word slowly breathes through its weight, softness and wonk axes, with three fine gauges showing each axis as it moves.",
  ["Fraunces:opsz,wght,SOFT,WONK@9..144,300..800,0..100,0..1", "Jost:wght@400"],
  '<div class="w"><h1>Velvet</h1><ul><li><span>Weight</span><i class="g1"></i></li><li><span>Softness</span><i class="g2"></i></li><li><span>Wonk</span><i class="g3"></i></li></ul></div>',
  r'''.w{display:grid;justify-items:center;gap:5vmin}
h1{margin:0;font-family:'Fraunces',serif;font-size:22vmin;line-height:1;color:#f6e8dc;font-variation-settings:"opsz" 144,"wght" 550,"SOFT" 50,"WONK" 0;animation:v 7s ease-in-out infinite alternate}
ul{list-style:none;margin:0;padding:0;display:grid;gap:1.4vmin;width:min(50vmin,70vw)}
li{display:grid;grid-template-columns:12em 1fr;align-items:center;font:400 1.5vmin 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#b89a8c}
li i{position:relative;height:1px;background:#ffffff26}
li i::after{content:'';position:absolute;left:0;top:-1px;height:3px;width:100%;background:#e3b98a;transform-origin:left;transform:scaleX(.5);animation:g 7s ease-in-out infinite alternate}
.g1::after{--a:.25}.g3::after{animation-timing-function:steps(2,jump-none)}
@keyframes v{0%{font-variation-settings:"opsz" 144,"wght" 300,"SOFT" 0,"WONK" 0}100%{font-variation-settings:"opsz" 144,"wght" 800,"SOFT" 100,"WONK" 1}}
@keyframes g{0%{transform:scaleX(var(--a,0))}100%{transform:scaleX(1)}}''',
  "#2a0f16", "#f6e8dc",
  params=[("font-variation-settings", "start and end values of wght, SOFT and WONK"), ("7s alternate", "breathing speed"), ("#e3b98a", "gauge accent")],
  tags=["text", "variable-font", "serif", "css-only", "axes"])

T("pull-quote-reveal", "Pull Quote Reveal",
  "An oversized gold quotation mark swings into place, then each line of an italic pull quote is underscored in turn by a soft champagne highlight.",
  ["Playfair Display:ital@1", "Jost:wght@400"],
  '<figure><b class="q">&ldquo;</b><blockquote><span class="ln" style="--i:0">We do not make objects for a season.</span><span class="ln" style="--i:1">We make them for the people</span><span class="ln" style="--i:2">who will one day inherit them.</span></blockquote><figcaption>From the atelier notebook</figcaption></figure>',
  r'''figure{margin:0 6vw;text-align:center;position:relative}
.q{display:block;height:.42em;font:italic 400 30vmin/1 'Playfair Display',serif;color:#c9a96e;transform-origin:50% 70%;animation:q 8s cubic-bezier(.34,1.56,.64,1) infinite backwards}
blockquote{margin:0;font:italic 400 5.6vmin/1.45 'Playfair Display',serif;color:#1f1a14}
.ln{display:table;margin:0 auto;padding:0 .1em;background:linear-gradient(#e2cfa6,#e2cfa6) 0 88%/100% .32em no-repeat;animation:h 8s cubic-bezier(.65,0,.35,1) infinite backwards;animation-delay:calc(.7s + var(--i)*.45s)}
figcaption{margin-top:3.4vmin;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.42em;text-transform:uppercase;color:#8a7f6d;animation:f 8s ease infinite backwards 1.8s}
figcaption::before{content:'';display:inline-block;width:5vmin;height:1px;margin-right:1.6vmin;vertical-align:middle;background:#c9a96e}
@keyframes q{0%{opacity:0;transform:scale(.5) rotate(-14deg)}10%,84%{opacity:1;transform:none}96%,100%{opacity:0}}
@keyframes h{0%{background-size:0 .32em;opacity:.3}12%{background-size:100% .32em;opacity:1}84%{background-size:100% .32em;opacity:1}96%,100%{opacity:0}}
@keyframes f{0%{opacity:0}12%,80%{opacity:1}94%,100%{opacity:0}}''',
  "#f3eee4", "#1f1a14",
  params=[("quote lines", "one .ln per line"), ("highlight color", "#e2cfa6 in .ln background"), ("--i*.45s", "delay between lines")],
  tags=["text", "quote", "editorial", "highlight", "css-only"])

T("silk-fill-text", "Silk Fill",
  "A deep italic Bodoni word filled with slowly rippling silk: rose, burgundy and champagne folds drift through the letters like fabric catching light.",
  ["Bodoni Moda:ital,wght@1,600", "Jost:wght@400"],
  '<div class="w"><h1>Soie</h1><p>Pure silk &middot; Woven slowly</p></div>',
  r'''body{background:radial-gradient(60% 80% at 30% 30%,#3a1420,transparent),radial-gradient(60% 80% at 80% 80%,#2a0c14,transparent),#170709}
.w{text-align:center}
h1{margin:0;padding:0 .12em;font:italic 600 30vmin/1.05 'Bodoni Moda',serif;letter-spacing:-.02em;background:radial-gradient(30% 50% at 30% 40%,#f6dccb,transparent 70%),radial-gradient(35% 60% at 70% 60%,#e9cfa0,transparent 70%),radial-gradient(40% 70% at 50% 20%,#b5485e,transparent 70%),linear-gradient(120deg,#4a0f1c,#8c2a3f 30%,#c9667a 50%,#6e1a2c 70%,#3a0a15);background-size:220% 220%,240% 240%,260% 260%,100% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 .04em .06em #0009);animation:s 14s ease-in-out infinite alternate}
p{margin:1vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#c99a8f}
@keyframes s{0%{background-position:0 0,100% 0,50% 100%,0 0}33%{background-position:80% 40%,20% 60%,0 30%,0 0}66%{background-position:30% 100%,90% 90%,100% 0,0 0}100%{background-position:100% 50%,0 100%,40% 60%,0 0}}''',
  "#170709",
  params=[("radial gradients", "the light folds; change colors and sizes"), ("14s alternate", "how slowly the silk moves"), ("background-size", "scale of the folds")],
  tags=["text", "gradient", "fabric", "css-only", "fashion"])

T("letterpress-impression", "Letterpress Impression",
  "An invitation card is struck by an unseen press: the card dips, navy ink bites into the paper with a crisp debossed edge, and the details settle.",
  ["Libre Caslon Display", "Jost:wght@400"],
  '<div class="card"><svg aria-hidden="true"><filter id="pf"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/><feColorMatrix values="0 0 0 0 .4 0 0 0 0 .36 0 0 0 0 .3 0 0 0 .08 0"/></filter><rect width="100%" height="100%" filter="url(#pf)"/></svg><small>With compliments</small><h1>Evening at Eight</h1><p>Cocktails &middot; The Orangery &middot; Black tie</p></div>',
  r'''.card{position:relative;width:min(80vw,86vmin);padding:8vmin 5vmin;box-sizing:border-box;text-align:center;background:#f6f1e7;border-radius:.6vmin;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30;animation:c 5s cubic-bezier(.2,.8,.2,1) infinite}
.card svg{position:absolute;inset:0;width:100%;height:100%;border-radius:inherit;pointer-events:none}
small,p{display:block;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;text-transform:uppercase;color:#6b7184}
h1{margin:2.6vmin 0;font:400 10vmin/1 'Libre Caslon Display',serif;color:#1d2a44;text-shadow:0 1px 0 #ffffffd0,0 -1px 0 #00000026;animation:i 5s cubic-bezier(.2,.8,.2,1) infinite}
p{margin:0;animation:d 5s ease infinite}
small{animation:d 5s ease infinite}
@keyframes c{0%,14%{transform:none;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30}18%{transform:translateY(.4vmin) scale(.996);box-shadow:0 1px 0 #fff inset,0 8px 16px #3b2f1f40,0 1px 2px #3b2f1f30}30%,100%{transform:none;box-shadow:0 1px 0 #fff inset,0 20px 40px #3b2f1f40,0 2px 6px #3b2f1f30}}
@keyframes i{0%,12%{opacity:0;transform:scale(1.07);filter:blur(3px);text-shadow:none}18%{opacity:1;transform:scale(.995);filter:blur(0)}26%,86%{opacity:1;transform:none;text-shadow:0 1px 0 #ffffffd0,0 -1px 0 #00000026}100%{opacity:0}}
@keyframes d{0%,18%{opacity:0;transform:translateY(4px)}34%,86%{opacity:1;transform:none}100%{opacity:0}}''',
  "#d9cfbf", "#1d2a44",
  params=[("ink color", "#1d2a44"), ("18% keyframe", "moment of impact"), ("text-shadow", "depth of the deboss")],
  tags=["text", "paper", "print", "css-only", "invitation"])

T("monogram-draw", "Monogram Draw",
  "Two interlaced serif initials are traced inside a gold circle and a slowly turning ring of dots, then flood with a brushed gold fill.",
  ["Cormorant Garamond:ital,wght@0,500;1,500", "Jost:wght@400"],
  '<div class="w"><svg viewBox="0 0 300 300" aria-label="Monogram A V"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e5bb"/><stop offset=".5" stop-color="#c9a35e"/><stop offset="1" stop-color="#8a6a30"/></linearGradient></defs>'
  '<circle class="o" cx="150" cy="150" r="138" pathLength="1"/><g class="dots"><circle cx="150" cy="150" r="124"/></g>'
  '<text class="m a" x="128" y="200">A</text><text class="m v" x="176" y="208">V</text></svg><p>Est. MMXXVI</p></div>',
  r'''.w{text-align:center}
svg{width:min(64vmin,70vw);overflow:visible}
.o{fill:none;stroke:#c9a96e;stroke-width:1.2;stroke-dasharray:1;stroke-dashoffset:0;animation:o 8s cubic-bezier(.65,0,.35,1) infinite}
.dots{transform-box:view-box;transform-origin:150px 150px;animation:r 40s linear infinite}
.dots circle{fill:none;stroke:#c9a96e99;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:0 9}
.m{font:500 172px 'Cormorant Garamond',serif;text-anchor:middle;fill:url(#gd);stroke:#e9d3a1;stroke-width:1;stroke-dasharray:900;stroke-dashoffset:0;animation:m 8s ease infinite}
.v{font-style:italic;animation-delay:.4s}
p{margin:3vmin 0 0;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#8e826e}
@keyframes o{0%{stroke-dashoffset:1;opacity:1}25%,86%{stroke-dashoffset:0;opacity:1}100%{opacity:0;stroke-dashoffset:0}}
@keyframes m{0%,10%{stroke-dashoffset:900;fill-opacity:0;opacity:1}45%{stroke-dashoffset:0;fill-opacity:0}60%,86%{stroke-dashoffset:0;fill-opacity:1;opacity:1}100%{opacity:0}}
@keyframes r{to{transform:rotate(1turn)}}''',
  "#0c0b0a",
  params=[("initials", "the two <text> letters and their x/y"), ("#gd", "gold gradient of the fill"), ("stroke-dasharray 0 9", "spacing of the dot ring")],
  tags=["text", "monogram", "svg", "gold", "css-only"])

T("candlelight-glow", "Candlelight Glow",
  "A small flame sways above a warm italic title whose glow and pool of light waver softly, like a single candle on a dinner table.",
  ["Cormorant Garamond:ital,wght@1,400", "Jost:wght@400"],
  '<div class="w"><i class="fl" id="fl"></i><h1 id="h">By candlelight</h1><p>A dinner for two &middot; Eight o\'clock</p></div>',
  r'''body{background:radial-gradient(calc(40vmin + var(--g,.5)*8vmin) calc(34vmin + var(--g,.5)*6vmin) at 50% 40%,#3a2314,#120b07 70%,#080504)}
.w{text-align:center;display:grid;justify-items:center}
.fl{width:3.2vmin;height:6vmin;margin-bottom:3vmin;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(60% 50% at 50% 75%,#fff7e0,#ffd27a 40%,#ff9a3c 70%,#ff6a2a00 100%);filter:blur(.4px) drop-shadow(0 0 14px #ffae5a);transform-origin:50% 100%}
h1{margin:0;font:italic 400 12vmin/1.05 'Cormorant Garamond',serif;color:#ffe9c7;text-shadow:0 0 14px #ffb45e99,0 0 50px #ff8a2a44}
p{margin:2.4vmin 0 0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#b38f6a}''',
  "#080504", "#ffe9c7",
  js=r'''const fl=document.getElementById('fl'),h=document.getElementById('h'),B=document.body.style;
function f(t){const v=.55+.22*Math.sin(t/430)+.14*Math.sin(t/1170+1.3)+.09*Math.sin(t/2310+2.1);
 h.style.textShadow=`0 0 ${(10+v*10).toFixed(1)}px rgba(255,180,94,${(.45+v*.35).toFixed(2)}),0 0 ${(36+v*30).toFixed(1)}px rgba(255,138,42,${(.2+v*.2).toFixed(2)})`;
 fl.style.transform=`rotate(${(Math.sin(t/610)*4+Math.sin(t/270)*1.2).toFixed(2)}deg) scale(${(.94+v*.1).toFixed(3)},${(.9+v*.16).toFixed(3)})`;
 B.setProperty('--g',v.toFixed(3));requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);''',
  params=[("sine terms", "gentle flicker; keep amplitudes small"), ("#ffb45e", "glow color"), ("flame gradient", "color of the flame")],
  tags=["text", "glow", "warm", "js", "ambient"])

slats = ''.join(f'<i style="--i:{i}"></i>' for i in range(8))
T("venetian-slats", "Venetian Slats",
  "Eight navy blind slats tilt open in a ripple to reveal a sunlit serif title behind them, hold, then close again from the top.",
  ["Playfair Display:wght@700", "Jost:wght@400"],
  f'<div class="v"><h1>Riviera</h1><p>Summer residence &middot; By the sea</p><div class="sl">{slats}</div></div>',
  r'''.v{position:relative;padding:6vmin 8vmin;text-align:center}
h1{margin:0;font:700 17vmin/1 'Playfair Display',serif;color:#0f1a2e;letter-spacing:-.01em}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#5d6577}
.sl{position:absolute;inset:0;display:grid;grid-template-rows:repeat(8,1fr);perspective:900px;pointer-events:none}
.sl i{background:linear-gradient(#22345a,#0f1a2e 60%,#0a1222);box-shadow:0 1px 0 #ffffff14 inset,0 2px 3px #0005;transform:rotateX(90deg);animation:o 7s cubic-bezier(.65,0,.35,1) infinite backwards;animation-delay:calc(var(--i)*.07s)}
@keyframes o{0%,10%{transform:rotateX(0)}36%,76%{transform:rotateX(88deg)}96%,100%{transform:rotateX(0)}}''',
  "#efe5d3", "#0f1a2e",
  params=[("slat count", "rows in .sl and its grid"), ("rotateX(88deg)", "how far the slats open"), ("--i*.07s", "ripple stagger")],
  tags=["text", "reveal", "3d", "blinds", "css-only"])

import random
random.seed(17)
vap = ''.join(f'<span class="l" style="--dx:{random.uniform(-.35, .35):.2f}em;--d:{random.uniform(0, .9):.2f}s">{ch}</span>' for ch in "Brume")
T("vapor-letters", "Vapor Letters",
  "Letters of an italic Bodoni word drift up and dissolve into mist one by one, then condense back out of the haze, over slowly moving fog.",
  ["Bodoni Moda:ital,wght@1,400", "Jost:wght@400"],
  f'<i class="fog a"></i><i class="fog b"></i><div class="w"><h1 aria-label="Brume">{vap}</h1><p>A mist of iris and cedar</p></div>',
  r'''.fog{position:fixed;width:80vmax;height:50vmax;border-radius:50%;background:radial-gradient(closest-side,#5b4a7033,transparent);filter:blur(30px);animation:fg 22s ease-in-out infinite alternate}
.fog.a{left:-30vmax;top:10vh}.fog.b{right:-30vmax;bottom:-10vh;animation-duration:28s;animation-direction:alternate-reverse}
.w{position:relative;text-align:center}
h1{margin:0;font:italic 400 20vmin/1.1 'Bodoni Moda',serif;color:#ece6f5}
.l{display:inline-block;animation:v 7s ease-in-out infinite;animation-delay:var(--d)}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#9a90ad}
@keyframes v{0%,38%{transform:none;filter:blur(0);opacity:1}58%{transform:translate(var(--dx),-.55em) scale(1.12);filter:blur(12px);opacity:0}60%{transform:translateY(.25em);filter:blur(10px);opacity:0}84%,100%{transform:none;filter:blur(0);opacity:1}}
@keyframes fg{to{transform:translate(30vmax,-6vh) scale(1.2)}}''',
  "#120d18", "#ece6f5",
  params=[("--dx / --d", "drift and delay of each letter"), ("blur(12px)", "how misty letters become"), ("fog colors", "#5b4a70 haze")],
  tags=["text", "blur", "mist", "letters", "css-only"])

T("deco-frame-title", "Deco Frame Title",
  "A stepped Art Deco frame and sunburst fan trace themselves in gold around a spaced Marcellus title, then the title fades up inside.",
  ["Marcellus", "Jost:wght@400"],
  '<div class="d"><svg viewBox="0 0 600 360" aria-hidden="true">'
  '<path pathLength="1" d="M40 10 H560 V30 H590 V330 H560 V350 H40 V330 H10 V30 H40 Z"/>'
  '<path pathLength="1" class="i" d="M52 22 H548 V42 H578 V318 H548 V338 H52 V318 H22 V42 H52 Z"/>'
  + ''.join(f'<path pathLength="1" class="fan" d="M300 92 L{300 + 46 * math.cos(math.radians(a)):.1f} {92 + 46 * math.sin(math.radians(a)):.1f}"/>' for a in range(200, 341, 20))
  + '<path pathLength="1" class="i" d="M286 300 L300 286 L314 300 L300 314 Z"/></svg>'
  '<div class="t"><h1>The Grand Foyer</h1><p>Opening season</p></div></div>',
  r'''.d{position:relative;width:min(92vw,120vmin)}
svg{display:block;width:100%;overflow:visible}
path{fill:none;stroke:#c9a96e;stroke-width:1.4;stroke-dasharray:1;stroke-dashoffset:0;animation:dr 8s cubic-bezier(.65,0,.35,1) infinite}
path.i{stroke-width:.8;stroke:#c9a96e99;animation-delay:.3s}
path.fan{stroke-width:1;animation-delay:.6s}
.t{position:absolute;inset:0;display:grid;place-content:center;text-align:center;padding-top:6%}
h1{margin:0;font:400 6.8vmin/1 'Marcellus',serif;letter-spacing:.2em;padding-left:.2em;text-transform:uppercase;color:#efe6d6;animation:tt 8s ease infinite backwards}
p{margin:2.4vmin 0 0;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#a8946c;animation:tt 8s ease infinite backwards .3s}
@keyframes dr{0%{stroke-dashoffset:1;opacity:1}32%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes tt{0%,30%{opacity:0;transform:translateY(8px)}46%,86%{opacity:1;transform:none}100%{opacity:0}}''',
  "#0d1312",
  params=[("frame path", "stepped-corner outline"), ("fan angles", "range(200,341,20) lines of the sunburst"), ("8s", "cycle length")],
  tags=["text", "art-deco", "svg", "frame", "css-only"])

T("diamond-glints", "Diamond Glints",
  "A silver Bodoni word with a cool light gliding across it, where tiny four-point glints bloom at random spots on the letters and fade, like a gemstone turning.",
  ["Bodoni Moda:wght@500", "Jost:wght@400"],
  '<div class="w" id="w"><h1 id="h">Brilliance</h1><p>Round cut &middot; Platinum setting</p></div>',
  r'''.w{position:relative;text-align:center}
h1{margin:0;padding:0 .06em;font:500 15vmin/1.1 'Bodoni Moda',serif;background:linear-gradient(110deg,#7d868f 0%,#dfe5ea 25%,#ffffff 32%,#aab3bc 45%,#e8edf1 60%,#ffffff 66%,#8a939c 85%) 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:s 8s ease-in-out infinite alternate}
p{margin:1.6vmin 0 0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#8d96a1}
.g{position:absolute;width:var(--s);aspect-ratio:1;margin:calc(var(--s)/-2);pointer-events:none;animation:gl 1.6s ease-in-out forwards}
.g::before{content:'';position:absolute;inset:0;background:#fff;clip-path:polygon(50% 0,56% 44%,100% 50%,56% 56%,50% 100%,44% 56%,0 50%,44% 44%)}
.g::after{content:'';position:absolute;inset:30%;border-radius:50%;background:#fff;filter:blur(4px)}
@keyframes s{to{background-position:100% 0}}
@keyframes gl{0%{transform:scale(0) rotate(0);opacity:0}45%{transform:scale(1) rotate(45deg);opacity:1}100%{transform:scale(0) rotate(90deg);opacity:0}}''',
  "#0b0d10",
  js=r'''const w=document.getElementById('w'),h=document.getElementById('h');
function glint(){const r=h.getBoundingClientRect(),o=w.getBoundingClientRect(),g=document.createElement('i');g.className='g';
 const x=r.left-o.left+r.width*(.08+Math.random()*.84),y=r.top-o.top+r.height*(.25+Math.random()*.5),s=10+Math.random()*16;
 g.style.cssText=`left:${x}px;top:${y}px;--s:${s}px`;w.appendChild(g);setTimeout(()=>g.remove(),1700)}
if(!RM)setInterval(glint,520);''',
  params=[("520 ms", "time between glints"), ("10-26 px", "glint size range"), ("silver gradient", "stops of the h1 background")],
  tags=["text", "sparkle", "silver", "js", "jewellery"])

T("velvet-curtain-title", "Velvet Curtain Title",
  "Two folds of burgundy velvet draw apart under a scalloped valance to reveal an italic Playfair title lit by warm footlights, then close again.",
  ["Playfair Display:ital,wght@0,400;1,400", "Jost:wght@400"],
  '<div class="tx"><small>Tonight</small><h1>Opening <em>Night</em></h1><p>Doors at seven &middot; Curtain at eight</p></div><i class="cu l"></i><i class="cu r"></i><i class="val"></i><i class="foot"></i>',
  r'''.tx{position:relative;text-align:center;animation:t 9s ease infinite backwards}
small{display:block;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.5em;padding-left:.5em;text-transform:uppercase;color:#c9a96e}
h1{margin:1.6vmin 0;font:400 12vmin/1 'Playfair Display',serif;color:#f6ead6}
h1 em{color:#e3c58e}
p{margin:0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#a9957a}
.cu{position:fixed;top:0;bottom:0;width:52%;z-index:2;background:linear-gradient(90deg,#0004,transparent 20%,transparent 80%,#0004),repeating-linear-gradient(90deg,#3a0a15 0,#6e1a2c 2.5vmin,#8c2a3f 3.5vmin,#4a0f1c 6vmin);box-shadow:0 0 40px #000a}
.cu.l{left:0;transform:translateX(-90%);animation:cl 9s cubic-bezier(.7,0,.2,1) infinite}
.cu.r{right:0;transform:translateX(90%);animation:cr 9s cubic-bezier(.7,0,.2,1) infinite}
.val{position:fixed;left:0;right:0;top:0;height:10vh;z-index:3;background:linear-gradient(#5a1424,#3a0a15);-webkit-mask:radial-gradient(5vh 3vh at 50% 100%,#0000 98%,#000) 0 0/10vh 100%;mask:radial-gradient(5vh 3vh at 50% 100%,#0000 98%,#000) 0 0/10vh 100%;box-shadow:0 4px 10px #0008}
.foot{position:fixed;left:10%;right:10%;bottom:-10vh;height:30vh;background:radial-gradient(closest-side,#ffb45e33,transparent);pointer-events:none}
@keyframes cl{0%,8%{transform:none}38%,80%{transform:translateX(-90%)}98%,100%{transform:none}}
@keyframes cr{0%,8%{transform:none}38%,80%{transform:translateX(90%)}98%,100%{transform:none}}
@keyframes t{0%,20%{opacity:0;transform:translateY(2vmin)}42%,82%{opacity:1;transform:none}96%,100%{opacity:0}}''',
  "#120608",
  params=[("90%", "how far the curtains draw back"), ("fold gradient", "velvet colors in .cu"), ("9s", "cycle length")],
  tags=["text", "reveal", "theatre", "css-only", "event"])


# ====================================================================== FONTS
# Specimen cards: three layouts (A sheet, B poster, C split panel) and ten ambient motions.
SPP = [("<link> tag", "the Google Fonts import (all families here are OFL)"), ("--bg / --fg / --acc / --mute", "palette variables on .sp"),
       ("font-family", "display face on h1 and .g, text face on p and labels")]

AMB = {
 "sheen": ("Sheen", r'''h1{background:linear-gradient(100deg,var(--fg) 40%,color-mix(in srgb,var(--acc) 55%,#fff) 50%,var(--fg) 60%) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:am 6.5s cubic-bezier(.6,0,.3,1) infinite}
@keyframes am{0%{background-position:100% 0}60%,100%{background-position:0 0}}''', ""),
 "light": ("Light", r'''.sp::after{content:'';position:absolute;left:-30%;top:-30%;width:90vmax;height:90vmax;border-radius:50%;background:radial-gradient(closest-side,#ffffff2e,transparent);mix-blend-mode:soft-light;pointer-events:none;animation:am 16s ease-in-out infinite alternate}
@keyframes am{50%{transform:translate(40vw,30vh)}100%{transform:translate(70vw,-5vh)}}''', ""),
 "drift": ("Drift", r'''.sp::before{content:'';position:absolute;inset:-30%;background:radial-gradient(28% 30% at 30% 40%,color-mix(in srgb,var(--acc) 30%,transparent),transparent 70%),radial-gradient(32% 34% at 72% 62%,color-mix(in srgb,var(--acc) 20%,transparent),transparent 70%);filter:blur(30px);animation:am 18s ease-in-out infinite alternate;pointer-events:none}
@keyframes am{to{transform:translate(8%,-6%) rotate(12deg) scale(1.1)}}''', ""),
 "float": ("Float", r'''h1{animation:am 8s ease-in-out infinite}.g{animation:am2 12s ease-in-out infinite}
@keyframes am{50%{transform:translateY(-1.2vmin);letter-spacing:.02em}}
@keyframes am2{50%{transform:translateY(-1.6vmin) rotate(-2deg)}}''', ""),
 "rule": ("Rules", r'''.sp header,.sp footer{border-color:transparent;position:relative}
.sp header::after,.sp footer::before{content:'';position:absolute;left:0;right:0;height:1px;background:var(--acc);transform-origin:left;animation:am 7s cubic-bezier(.77,0,.18,1) infinite}
.sp header::after{bottom:0}.sp footer::before{top:0;transform-origin:right;animation-delay:.3s}
@keyframes am{0%{transform:scaleX(0)}30%,75%{transform:scaleX(1)}100%{transform:scaleX(0);transform-origin:right}}''', ""),
 "dust": ("Dust", r'''.du{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.du i{position:absolute;bottom:-2vmin;width:var(--s);height:var(--s);border-radius:50%;background:var(--acc);box-shadow:0 0 6px var(--acc);opacity:0;animation:am var(--t) linear infinite var(--d)}
@keyframes am{0%{transform:translate(0,0);opacity:0}15%{opacity:.8}100%{transform:translate(var(--x),-100vh);opacity:0}}''', ""),
 "spin": ("Badge", r'''.bdg{position:absolute;right:5vmin;bottom:5vmin;width:17vmin;height:17vmin;animation:am 24s linear infinite;pointer-events:none}
.bdg text{font:500 10.5px/1 var(--bf);letter-spacing:3px;fill:var(--acc);text-transform:uppercase}
@keyframes am{to{transform:rotate(1turn)}}''', ""),
 "glyph": ("Glyphs", r'''.g{transition:opacity .6s,filter .6s,transform .8s cubic-bezier(.2,.8,.2,1)}.g.out{opacity:0;filter:blur(8px);transform:scale(.94)}''',
  "const G=JSON.parse(document.querySelector('.g').dataset.g),el=document.querySelector('.g');let k=0;if(!RM)setInterval(()=>{el.classList.add('out');setTimeout(()=>{k=(k+1)%G.length;el.textContent=G[k];el.classList.remove('out')},600)},2600);"),
 "type": ("Typeset", r'''h1 .cu{display:inline-block;width:.04em;height:.8em;margin-left:.06em;vertical-align:-.04em;background:var(--acc);animation:am 1.1s steps(1) infinite}@keyframes am{50%{opacity:0}}''',
  "const H=JSON.parse(document.querySelector('h1').dataset.h),tx=document.querySelector('h1 .tx');let k=0;function wr(s,cb){let i=tx.textContent.length;(function d(){if(i>0){tx.textContent=tx.textContent.slice(0,--i);setTimeout(d,28)}else{let j=0;(function a(){tx.textContent=s.slice(0,++j);if(j<s.length)setTimeout(a,70+Math.random()*50);else cb()})()}})()}function loop(){setTimeout(()=>{k=(k+1)%H.length;wr(H[k],loop)},2600)}if(!RM)loop();"),
 "breathe": ("Breathe", "", ""),
}


def SPEC(slug, name, summary, dname, dspec, dfam, dw, bname, bspec, bfam, bw, pal, layout, amb, head, para, glyph="Aa", label="", extra="", extra_html="", fonts_extra=(), params_extra=()):
    bg, fg, acc, mute = pal
    fonts = [f"{dname}:{dspec}" if dspec else dname] + ([f"{bname}:{bspec}" if bspec else bname] if bname != dname else []) + list(fonts_extra)
    amb_name, amb_css, amb_js = AMB[amb]
    gattr = ""
    if amb == "glyph":
        gattr = f" data-g='{json.dumps(glyph)}'"
        glyph = glyph[0]
    if amb == "type":
        h1 = f"<h1 data-h='{json.dumps(head)}'><span class=\"tx\">{head[0]}</span><i class=\"cu\"></i></h1>"
    else:
        h1 = f"<h1>{head}</h1>"
    hdr = f'<header><span>{dname}</span><span>Specimen &middot; {bname}</span></header>'
    ftr = f'<footer><span class="set">ABCDEFGHIJKLM abcdefghijklm 0123456789 &amp;</span><span>Display &middot; {dname}<br>Text &middot; {bname}</span></footer>'
    if layout == "A":
        body = f'{hdr}<div class="mid"><div class="g"{gattr}>{glyph}</div><section>{h1}<p>{para}</p></section></div>{ftr}'
    elif layout == "B":
        body = f'{hdr}<div class="mid"><small>{label}</small>{h1}{extra_html}<i class="rule"></i><p>{para}</p></div>{ftr}'
    else:
        body = f'<div class="pan"><div class="g"{gattr}>{glyph}</div><span class="cap">{dname}</span></div><div class="col">{hdr}<section>{h1}<p>{para}</p></section>{ftr}</div>'
    if amb == "dust":
        random.seed(slug)
        body += '<div class="du">' + ''.join(f'<i style="left:{random.uniform(2, 98):.1f}%;--s:{random.uniform(2, 5):.1f}px;--t:{random.uniform(7, 13):.1f}s;--d:{-random.uniform(0, 12):.1f}s;--x:{random.uniform(-8, 8):.1f}vmin"></i>' for _ in range(22)) + '</div>'
    if amb == "spin":
        ring = (f"{dname} &middot; specimen &middot; " * 2)
        body += f'<svg class="bdg" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="bp" d="M60 60m-48 0a48 48 0 1 1 96 0a48 48 0 1 1-96 0"/></defs><text><textPath href="#bp" textLength="300" lengthAdjust="spacing">{ring}</textPath></text><circle cx="60" cy="60" r="3" fill="var(--acc)"/></svg>'
    style = r'''html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:BG;--fg:FG;--acc:ACC;--mute:MUTE;--df:DF;--bf:BF}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
.sp>*,.col>*{position:relative;z-index:1}
header,footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute);border-bottom:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding-bottom:1.6vmin}
footer{border:0;border-top:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding:1.6vmin 0 0;letter-spacing:.1em;text-transform:none}
footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.2vmin;letter-spacing:.04em;color:var(--fg);opacity:.7}
.g{font:DW 30vmin/.9 var(--df);color:var(--acc)}
h1{margin:0;font:DW 8vmin/1.04 var(--df);letter-spacing:-.005em}
h1 em{color:var(--acc)}
p{margin:2.4vmin 0 0;max-width:44ch;font:BW 2.1vmin/1.65 var(--bf);opacity:.78}
.mid,section{animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.A .mid{display:grid;grid-template-columns:auto 1fr;gap:6vmin;align-items:center}
.B .mid{display:grid;justify-items:center;align-content:center;text-align:center;gap:2.6vmin}
.B small{font:400 1.6vmin var(--bf);letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:var(--acc)}
.B h1{font-size:11vmin}
.B p{margin:0}
.B .rule{display:block;width:12vmin;height:1px;background:var(--acc)}
.C{grid-template-columns:40% 1fr;grid-template-rows:1fr;padding:0;gap:0}
.pan{display:grid;place-items:center;background:var(--acc);position:relative;overflow:hidden}
.pan .g{color:var(--bg);font-size:34vmin}
.pan .cap{position:absolute;left:3vmin;bottom:3vmin;font:400 1.4vmin var(--bf);letter-spacing:.3em;text-transform:uppercase;color:var(--bg);opacity:.8}
.col{display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;padding:6vmin;min-width:0}
.col section{align-self:center}
.C h1{font-size:7.4vmin}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}'''
    for k, v in (("BG", bg), ("FG", fg), ("ACC", acc), ("MUTE", mute), ("DF", dfam), ("BF", bfam), ("DW", dw), ("BW", bw)):
        style = style.replace(k, v)
    # breathe/other ambient css goes before the reduced-motion block so it can be cancelled
    style = style.replace("@media (prefers-reduced-motion", amb_css + "\n" + extra + "\n@media (prefers-reduced-motion")
    code = GF(*fonts) + f'<main class="sp {layout}">{body}</main>\n<style>\n{style}\n</style>\n' + (f"<script>\n{RM}{amb_js}\n</script>\n" if amb_js else "")
    params = SPP + [("ambient", {"sheen": "light band sweeping the headline", "light": "soft light drifting across the card", "drift": "blurred accent glow drifting behind",
                                 "float": "headline and glyph floating gently", "rule": "hairlines drawing and retracting", "dust": "gold motes rising (count and speed in .du)",
                                 "spin": "rotating specimen badge (24s)", "glyph": "big glyph cycling through data-g", "type": "headline retyping the phrases in data-h",
                                 "breathe": "variable-font axes breathing"}[amb])] + list(params_extra)
    fx(slug, name, "Fonts", summary, ["typography", "google-fonts", "pairing", "specimen", amb_name.lower()], params, code)


S_SERIF, S_SANS = "serif", "sans-serif"
def fam(n, g): return f"'{n}',{g}"

SPEC("font-pair-cormorant-jost", "Atelier Garamond",
     "A light Cormorant Garamond headline with an italic accent and quiet Jost details, laid out as an ivory specimen sheet under a drifting glow.",
     "Cormorant Garamond", "ital,wght@0,300;1,300", fam("Cormorant Garamond", S_SERIF), "300", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#f4efe6", "#1b1813", "#9c7a3c", "#7d7466"), "A", "light", "Made slowly,<br><em>worn for decades.</em>",
     "A light, high-contrast Garamond for headlines with a geometric sans for details. Generous spacing and one italic accent keep the page calm.", glyph="Ag")
SPEC("font-pair-playfair-manrope", "Gallery Playfair",
     "Playfair Display italics over Manrope captions on deep black, with a champagne sheen gliding through the headline like gallery light.",
     "Playfair Display", "ital,wght@0,400;1,400", fam("Playfair Display", S_SERIF), "400", "Manrope", "wght@300", fam("Manrope", S_SANS), "300",
     ("#0b0b0c", "#f2ede4", "#c9a96e", "#8f877a"), "B", "sheen", "Light, <em>framed.</em>",
     "A classic transitional display serif with a modern grotesk for captions, set on deep black with champagne accents.", label="Private viewing")
SPEC("font-pair-bodoni-tenor", "Couture Bodoni",
     "A hairline Bodoni Moda specimen with a large glyph panel that cycles through characters, paired with narrow Tenor Sans credits.",
     "Bodoni Moda", "ital,wght@0,400;1,400", fam("Bodoni Moda", S_SERIF), "400", "Tenor Sans", "", fam("Tenor Sans", S_SANS), "400",
     ("#111111", "#f5efe6", "#d8c3a5", "#9a9081"), "C", "glyph", "The <em>cut</em> is everything.",
     "Extreme didone contrast for headlines, paired with a narrow humanist sans that reads like a fashion credit.", glyph=["Aa", "Rg", "&amp;", "Qu", "Ø"])
SPEC("font-pair-italiana-manrope", "Runway Italiana",
     "Slender Italiana capitals float gently over a stone-grey poster with Manrope details, a quiet lookbook cover.",
     "Italiana", "", fam("Italiana", S_SERIF), "400", "Manrope", "wght@300", fam("Manrope", S_SANS), "300",
     ("#ece6dd", "#151515", "#7d6b58", "#6f675e"), "B", "float", "SILHOUETTE",
     "A slender fashion display in spaced capitals with a clean, quiet sans for everything else.", label="Spring &middot; Summer",
     extra=".B h1{letter-spacing:.12em;padding-left:.12em}")
SPEC("font-pair-cinzel-cormorant", "Inscription Cinzel",
     "Cinzel inscription capitals with an italic Garamond note on midnight navy, while fine gold motes rise slowly through the card.",
     "Cinzel", "wght@400", fam("Cinzel", S_SERIF), "400", "Cormorant Garamond", "ital,wght@1,400", fam("Cormorant Garamond", S_SERIF), "400",
     ("#0e1626", "#ecdfc4", "#c9a45c", "#a59a86"), "B", "dust", "The Winter Gala",
     "Roman inscriptional capitals over an italic Garamond, the language of engraved invitations and grand halls.", label="By invitation",
     extra="p{font-style:italic;font-size:2.8vmin}.B h1{font-size:9vmin;letter-spacing:.08em}")
SPEC("font-pair-garamond-hanken", "Library Garamond",
     "A bookish EB Garamond specimen whose headline is quietly retyped with new phrases, set with Hanken Grotesk indexes and labels.",
     "EB Garamond", "ital,wght@0,500;1,500", fam("EB Garamond", S_SERIF), "500", "Hanken Grotesk", "wght@300", fam("Hanken Grotesk", S_SANS), "300",
     ("#f6f1e7", "#23201a", "#7a2e2e", "#7b7366"), "A", "type", ["Annotated by hand.", "Bound in linen.", "Read by lamplight."],
     "A bookish old-style serif with a crisp grotesk for indexes, notes and labels.", glyph="Rr")
SPEC("font-pair-fraunces-jost", "Soft Fraunces",
     "Variable Fraunces on burgundy, its softness and weight breathing slowly in both the headline and a giant glyph, beside light Jost text.",
     "Fraunces", "opsz,wght,SOFT@9..144,300..800,0..100", fam("Fraunces", S_SERIF), "400", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#2a0f16", "#f6e8dc", "#e3b98a", "#b89a8c"), "C", "breathe", "Soft at the <em>edges.</em>",
     "A variable serif whose softness and weight axes slowly breathe, set beside a light geometric sans.", glyph="Sg",
     extra='''h1,.g{font-variation-settings:"opsz" 144,"SOFT" 0;animation:br 7s ease-in-out infinite alternate}
@keyframes br{0%{font-variation-settings:"opsz" 144,"SOFT" 0;font-weight:300}100%{font-variation-settings:"opsz" 144,"SOFT" 100;font-weight:760}}''')
SPEC("font-pair-dmserif-manrope", "Salon DM Serif",
     "DM Serif Display headlines on warm linen with Manrope captions and a slowly rotating circular specimen badge in the corner.",
     "DM Serif Display", "ital@0;1", fam("DM Serif Display", S_SERIF), "400", "Manrope", "wght@400", fam("Manrope", S_SANS), "400",
     ("#f1ebe3", "#1e1b18", "#a2643c", "#7c7368"), "A", "spin", "Salon <em>no.</em> 9",
     "A warm display serif with sharp ball terminals, paired with an even, modern sans for menus and labels.", glyph="Ee")
SPEC("font-pair-marcellus-raleway", "Marble Marcellus",
     "Flared Marcellus capitals on a pale marble-veined card with light Raleway text, warmed by a soft light that wanders across it.",
     "Marcellus", "", fam("Marcellus", S_SERIF), "400", "Raleway", "wght@300", fam("Raleway", S_SANS), "300",
     ("#eeeae4", "#2a2724", "#8f7a5a", "#7a746c"), "B", "light", "Carved in light",
     "Flared, chiseled capitals inspired by stone inscriptions, softened by a light geometric sans.", label="Galleria",
     extra=".sp{background:linear-gradient(115deg,transparent 40%,#d4cdc244 41%,transparent 43%),linear-gradient(160deg,transparent 60%,#cbc3b655 61%,transparent 62.5%),linear-gradient(20deg,transparent 70%,#d9d2c766 71%,transparent 72%),var(--bg)}.sp::after{background:radial-gradient(closest-side,#ffffff80,transparent)}")
SPEC("font-pair-gilda-jost", "Gilda Hotel",
     "Gilda Display on deep emerald with a gold glyph panel and Jost text, its hairline rules drawing and retracting like a hotel letterhead.",
     "Gilda Display", "", fam("Gilda Display", S_SERIF), "400", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#0f2a26", "#efe6d2", "#cfae6e", "#a6a08f"), "C", "rule", "Rooms with a view of the <em>garden.</em>",
     "A refined, narrow display serif for hospitality, paired with a calm sans on deep emerald.", glyph="Hh")
SPEC("font-pair-bellefair-montserrat", "Bellefair Evening",
     "Delicate Bellefair over wide Montserrat on violet-black, with a lavender glow drifting slowly behind the poster.",
     "Bellefair", "", fam("Bellefair", S_SERIF), "400", "Montserrat", "wght@300", fam("Montserrat", S_SANS), "300",
     ("#0a0a12", "#e9e4f2", "#b9a7d6", "#8f8aa0"), "B", "drift", "After <em>midnight</em>",
     "A delicate, high-waisted serif with tall ascenders, balanced by a wide geometric sans.", label="Nocturne")
SPEC("font-pair-caslon-syne", "Caslon Modern",
     "Libre Caslon Text set large and tight against expressive Syne labels, a modern take on a heritage serif with a softly floating headline.",
     "Libre Caslon Text", "ital,wght@0,400;1,400", fam("Libre Caslon Text", S_SERIF), "400", "Syne", "wght@500", fam("Syne", S_SANS), "500",
     ("#fbf8f2", "#111111", "#8b5e34", "#6f685e"), "A", "float", "Tradition, <em>restated.</em>",
     "An old-style text serif set large and tight, contrasted with an expressive contemporary grotesk.", glyph="Kk",
     extra="h1{letter-spacing:-.03em}")
SPEC("font-pair-prata-josefin", "Prata Boutique",
     "A blush specimen with a rose panel of cycling Prata glyphs and vintage Josefin Sans text, made for florists and boutiques.",
     "Prata", "", fam("Prata", S_SERIF), "400", "Josefin Sans", "wght@300", fam("Josefin Sans", S_SANS), "300",
     ("#f3e7e4", "#3a1f24", "#a2555f", "#8a6c6f"), "C", "glyph", "Petals, pressed in <em>paper.</em>",
     "A sharp didone with teardrop terminals over a vintage geometric sans, for boutiques and florists.", glyph=["Pp", "Gg", "&amp;", "Ss", "Yy"])
SPEC("font-pair-tenor-cormorant", "Tenor Gallery",
     "Wide-spaced Tenor Sans capitals as the title, with an italic Garamond gallery note, and hairlines that draw in and out.",
     "Tenor Sans", "", fam("Tenor Sans", S_SANS), "400", "Cormorant Garamond", "ital,wght@1,400", fam("Cormorant Garamond", S_SERIF), "400",
     ("#e9e5de", "#1c1c1c", "#6f6a60", "#77726a"), "B", "rule", "FORM AND SHADOW",
     "A humanist sans in wide-spaced capitals for titles, with an italic serif for the gallery notes.", label="Exhibition",
     extra=".B h1{font-size:7.4vmin;letter-spacing:.2em;padding-left:.2em}p{font-style:italic;font-size:2.8vmin}")
SPEC("font-pair-syne-instrument", "Syne and Instrument",
     "Bold, wide Syne headlines that retype themselves over slender Instrument Serif body copy on black, a contemporary studio look.",
     "Syne", "wght@700", fam("Syne", S_SANS), "700", "Instrument Serif", "ital@0;1", fam("Instrument Serif", S_SERIF), "400",
     ("#0c0c0c", "#f1efe9", "#d9c5a0", "#8d8a83"), "A", "type", ["Objects of desire.", "A studio of light.", "Quiet machines."],
     "A wide, assertive grotesk headline paired with a slender serif for body copy.", glyph="Sy",
     extra="h1{letter-spacing:-.04em}p{font-size:2.8vmin;line-height:1.4}")
SPEC("font-pair-unbounded-newsreader", "Wide Newsreader",
     "One extra-wide light Unbounded word on a slate panel layout with Newsreader paragraphs and a faint champagne glow drifting behind.",
     "Unbounded", "wght@300", fam("Unbounded", S_SANS), "300", "Newsreader", "ital,wght@0,400;1,400", fam("Newsreader", S_SERIF), "400",
     ("#101820", "#f2f0ea", "#c8b38a", "#8f9399"), "C", "drift", "Horizon",
     "An extra-wide light display for single words, with a reading serif built for long, comfortable paragraphs.", glyph="Ww",
     extra=".pan .g{font-size:24vmin}p{font-size:2.5vmin}")
SPEC("font-pair-instrument-bricolage", "Instrument Studio",
     "Condensed Instrument Serif with an italic accent over ink-trapped Bricolage Grotesque text, finished with a rotating studio badge.",
     "Instrument Serif", "ital@0;1", fam("Instrument Serif", S_SERIF), "400", "Bricolage Grotesque", "wght@300", fam("Bricolage Grotesque", S_SANS), "300",
     ("#f2efe9", "#161513", "#b4532a", "#7a746b"), "B", "spin", "Considered <em>objects</em>",
     "A condensed contemporary serif with an ink-trapped grotesk for a warm, design-studio voice.", label="Studio journal",
     extra=".B h1{font-size:13vmin;letter-spacing:-.03em}")
SPEC("font-pair-newsreader-syne", "Journal Newsreader",
     "Light Newsreader headlines with a green italic accent and quirky Syne labels on cream newsprint, under a slowly wandering light.",
     "Newsreader", "ital,wght@0,300;1,300", fam("Newsreader", S_SERIF), "300", "Syne", "wght@500", fam("Syne", S_SANS), "500",
     ("#f7f3ea", "#1d1a14", "#335c4a", "#77705f"), "A", "light", "Notes from <em>the coast</em>",
     "A screen-tuned serif in its light weight for elegant editorial headlines, with a quirky grotesk for labels.", glyph="Nn",
     extra=".sp::after{background:radial-gradient(closest-side,#ffffff90,transparent)}")
SPEC("font-pair-youngserif-tenor", "Patisserie Serif",
     "A round Young Serif glyph and headline on a caramel panel with narrow Tenor Sans text, warm enough for a pastry counter.",
     "Young Serif", "", fam("Young Serif", S_SERIF), "400", "Tenor Sans", "", fam("Tenor Sans", S_SANS), "400",
     ("#f6e9da", "#3b2416", "#b0703c", "#8b725f"), "C", "float", "Butter, sugar, <em>patience.</em>",
     "A round, friendly old-style serif with a narrow humanist sans for menus and labels.", glyph="Cc")
SPEC("font-pair-forum-jost", "Forum Classic",
     "Classical Forum capitals on dark walnut with light Jost details, a champagne sheen gliding through the spaced title.",
     "Forum", "", fam("Forum", S_SERIF), "400", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#1a1410", "#eadcc2", "#c39a5f", "#9d8f78"), "B", "sheen", "THE OLD EXCHANGE",
     "Classical Roman capitals with a hint of the antique, paired with a clean sans on dark walnut.", label="By the river",
     extra=".B h1{font-size:9vmin;letter-spacing:.12em;padding-left:.12em}")
SPEC("font-pair-poiret-cormorant", "Deco Poiret",
     "Thin Poiret One capitals with Cormorant Garamond text on plum, framed by hairlines that draw and retract like an evening menu.",
     "Poiret One", "", fam("Poiret One", S_SANS), "400", "Cormorant Garamond", "ital,wght@0,400;1,400", fam("Cormorant Garamond", S_SERIF), "400",
     ("#1b1527", "#eadfcf", "#d4b483", "#9d93a3"), "C", "rule", "Cocktails on the <em>terrace</em>",
     "Thin geometric Art Deco capitals with a graceful serif, for evening menus and invitations.", glyph="Mm",
     extra="p{font-size:2.8vmin}h1 em{font-style:normal}")
SPEC("font-pair-pinyon-cormorant", "Pinyon Invitation",
     "A formal Pinyon Script name card with Cormorant Garamond details on soft ivory, as fine gold dust drifts upward.",
     "Pinyon Script", "", fam("Pinyon Script", "cursive"), "400", "Cormorant Garamond", "wght@400", fam("Cormorant Garamond", S_SERIF), "400",
     ("#fbf7f1", "#2a2420", "#a8874f", "#7f766c"), "B", "dust", "Elena &amp; Julien",
     "A formal copperplate script for names, paired with a classical serif for the details of the day.", label="Together with their families",
     extra=".B h1{font-size:13vmin;line-height:1.2}p{font-size:2.8vmin}.set{font-family:var(--bf)}")
SPEC("font-pair-delafield-bodoni", "Signature Bodoni",
     "Bodoni Moda capitals signed across with a loose Mrs Saint Delafield script that writes itself in gold, a classic luxury lock-up.",
     "Bodoni Moda", "ital,wght@0,500;1,400", fam("Bodoni Moda", S_SERIF), "500", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#0b0b0b", "#f3ede2", "#c9a96e", "#8f877a"), "B", "float", "NOCTURNE",
     "Didone capitals signed with a loose, handwritten script, a lock-up for limited editions.", label="Limited edition",
     extra_html='<span class="sig">Signature</span>', fonts_extra=["Mrs Saint Delafield"],
     extra='''.B h1{font-size:12vmin;letter-spacing:.1em;padding-left:.1em}.B .mid{position:relative}
.sig{display:block;margin:-9vmin 0 -2vmin 18vmin;font:400 12vmin/1 'Mrs Saint Delafield',cursive;color:var(--acc);transform:rotate(-8deg);-webkit-mask:linear-gradient(90deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;mask:linear-gradient(90deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;animation:sg 7s cubic-bezier(.6,0,.3,1) infinite}
@keyframes sg{0%,10%{-webkit-mask-position:100% 0;mask-position:100% 0}45%,85%{-webkit-mask-position:0 0;mask-position:0 0;opacity:1}100%{-webkit-mask-position:0 0;mask-position:0 0;opacity:0}}''',
     params_extra=[(".sig", "the script signature and its rotation")])
SPEC("font-pair-librebodoni-jost", "Libre Bodoni Edition",
     "Libre Bodoni on midnight navy with a gold glyph, light Jost text and a slow champagne sheen through the headline.",
     "Libre Bodoni", "ital,wght@0,400;1,400", fam("Libre Bodoni", S_SERIF), "400", "Jost", "wght@300", fam("Jost", S_SANS), "300",
     ("#13213b", "#f1eadf", "#c8a46a", "#9aa0ad"), "A", "sheen", "The <em>blue</em> hour",
     "A book-friendly Bodoni with moderate contrast, set on midnight navy with a light geometric sans.", glyph="Bb")
SPEC("font-pair-rufina-raleway", "Rufina Estate",
     "Rufina's crisp wedge serifs on a dark cellar palette with thin Raleway text, lit by a slowly wandering light, for wine labels.",
     "Rufina", "wght@400", fam("Rufina", S_SERIF), "400", "Raleway", "wght@300", fam("Raleway", S_SANS), "300",
     ("#2b2420", "#efe5d6", "#b99360", "#a1937f"), "C", "light", "Vintage of the <em>north slope</em>",
     "A sharp, calligraphic serif with crisp wedge serifs, paired with a thin sans for wine labels and estates.", glyph="Vv")
SPEC("font-pair-castoro-manrope", "Castoro Press",
     "A sturdy Castoro specimen with true italics, a large glyph that cycles through characters and Manrope text, for literary presses.",
     "Castoro", "ital@0;1", fam("Castoro", S_SERIF), "400", "Manrope", "wght@300", fam("Manrope", S_SANS), "300",
     ("#efe9df", "#1f1d1a", "#6b4e2e", "#7a7268"), "A", "glyph", "Printed on <em>cotton paper</em>",
     "A sturdy Dutch-style text serif with real italics, for publishers, presses and literary journals.", glyph=["Aa", "Gg", "Ww", "&amp;", "Ff"])
SPEC("font-pair-notoserif-figtree", "Hairline Display Serif",
     "Noto Serif Display breathing from hairline to semibold along its weight axis on black, paired with a friendly Figtree text face.",
     "Noto Serif Display", "wght@100..900", fam("Noto Serif Display", S_SERIF), "300", "Figtree", "wght@300", fam("Figtree", S_SANS), "300",
     ("#0a0a0a", "#f5f5f0", "#bfa77a", "#8c8a84"), "B", "breathe", "Precision",
     "A display serif with a full weight axis, breathing from hairline to semibold, beside a friendly modern sans.", label="Variable weight",
     extra="h1{animation:br 6s ease-in-out infinite alternate}.B h1{font-size:15vmin}@keyframes br{0%{font-weight:100;letter-spacing:.02em}100%{font-weight:600;letter-spacing:-.02em}}")
SPEC("font-pair-ibarra-tenor", "Ibarra Folio",
     "Ibarra Real Nova headlines that retype themselves beside an oxblood glyph panel, with Tenor Sans running heads, like a fine folio.",
     "Ibarra Real Nova", "ital,wght@0,400;1,400", fam("Ibarra Real Nova", S_SERIF), "400", "Tenor Sans", "", fam("Tenor Sans", S_SANS), "400",
     ("#f3eee4", "#2a1d14", "#7b2d26", "#7b6e60"), "C", "type", ["Folio the first.", "An index of hours.", "Margins and notes."],
     "A revival of a classic Spanish book face with an elegant humanist sans for running heads and captions.", glyph="Ff")


# ====================================================================== BUTTONS & HOVER
BPL = [("colors", "edit the hex values in the CSS"), (":hover,.demo", "the hover state; delete the demo script in production"), ("transition", "timing and easing curves")]


def B(slug, name, summary, fonts, html, style, bg="#0b0a09", fg="#efe6d6", js="", params=None, tags=None):
    code = btn(GF(*fonts) + html, style, bg, fg, js=js)
    fx(slug, name, "Buttons & Hover", summary, tags or ["css", "hover", "button", "luxury"], params or BPL, code)


def U(slug, name, summary, fonts, html, style, js, bg="#0b0a09", fg="#efe6d6", params=None, tags=None):
    code = GF(*fonts) + css(html, style, bg, fg) + f"<script>\n{RM}{js.strip()}\n</script>\n"
    fx(slug, name, "Buttons & Hover", summary, tags or ["hover", "js", "navigation", "luxury"], params or BPL, code)


B("gold-foil-sheen-button", "Gold Foil Sheen",
  "A burnished gold-leaf button in tracked Cinzel capitals; on hover the metal shifts, it lifts slightly and a bright glint slides across.",
  ["Cinzel:wght@600"],
  '<button class="fx">Reserve a fitting</button>',
  r'''.fx{font:600 15px/1 'Cinzel',serif;letter-spacing:.22em;text-transform:uppercase;padding:21px 44px 21px 47px;border-radius:2px;color:#2a1d0a;background:linear-gradient(100deg,#8a6a30,#d9bb7b 25%,#f6e7c1 40%,#c9a35e 55%,#8a6a30 75%,#d9bb7b) 0 0/200% 100%;box-shadow:inset 0 1px 0 #fff7,inset 0 -1px 0 #0004,0 10px 30px #c9a96e2e;overflow:hidden;transition:background-position 1.2s cubic-bezier(.2,.8,.2,1),box-shadow .5s,transform .5s cubic-bezier(.2,.8,.2,1)}
.fx::after{content:'';position:absolute;top:-50%;bottom:-50%;width:30%;left:-45%;background:linear-gradient(90deg,transparent,#fffbe9d9,transparent);transform:skewX(-20deg);transition:left .9s cubic-bezier(.6,0,.2,1)}
.fx:hover,.fx.demo{background-position:100% 0;box-shadow:inset 0 1px 0 #fff9,inset 0 -1px 0 #0004,0 16px 44px #c9a96e5c;transform:translateY(-2px)}
.fx:hover::after,.fx.demo::after{left:125%}''',
  tags=["css", "hover", "button", "gold", "shine"])

B("hairline-trace-button", "Hairline Trace Outline",
  "A ghost pill button whose single gold hairline draws itself all the way around the rounded outline on hover while the label opens up.",
  ["Jost:wght@400"],
  '<button class="fx"><svg aria-hidden="true"><rect pathLength="100"/></svg><span>View the collection</span></button>',
  r'''.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.28em;text-transform:uppercase;padding:22px 44px 22px 48px;color:#efe6d6;background:transparent;border-radius:999px}
.fx::before{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px #ffffff1f}
.fx svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.fx rect{x:.5px;y:.5px;width:calc(100% - 1px);height:calc(100% - 1px);rx:29px;fill:none;stroke:#c9a96e;stroke-width:1;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset 1.1s cubic-bezier(.65,0,.35,1)}
.fx span{position:relative;display:inline-block;transition:letter-spacing .8s cubic-bezier(.2,.8,.2,1),color .6s}
.fx:hover rect,.fx.demo rect{stroke-dashoffset:0}
.fx:hover span,.fx.demo span{letter-spacing:.34em;color:#e6cf9e}''',
  params=[("rx", "corner radius of the traced outline, half the button height"), ("stroke-dashoffset transition", "1.1s draw time"), ("#c9a96e", "hairline color")],
  tags=["css", "hover", "button", "svg", "outline"])

B("ink-pool-button", "Ink Pool Fill",
  "A square ivory button where a pool of black ink spreads out from exactly where the pointer enters and drains back toward where it leaves.",
  ["Jost:wght@500"],
  '<button class="fx"><span>Book an appointment</span></button>',
  r'''.fx{font:500 14px/1 'Jost',sans-serif;letter-spacing:.2em;text-transform:uppercase;padding:22px 40px;color:#1b1813;background:transparent;box-shadow:inset 0 0 0 1px #1b1813;overflow:hidden;border-radius:0;--x:50%;--y:50%}
.fx::before{content:'';position:absolute;left:var(--x);top:var(--y);width:0;aspect-ratio:1;border-radius:50%;background:#1b1813;transform:translate(-50%,-50%);transition:width .75s cubic-bezier(.2,.8,.2,1)}
.fx span{position:relative;transition:color .45s}
.fx.on::before{width:260%}
.fx.on span{color:#f4efe6}''',
  "#f4efe6", "#1b1813",
  js=JS(r'''const b=document.querySelector('.fx');function at(e){const r=b.getBoundingClientRect();b.style.setProperty('--x',e.clientX-r.left+'px');b.style.setProperty('--y',e.clientY-r.top+'px')}
b.addEventListener('pointerenter',e=>{at(e);b.classList.add('on')});b.addEventListener('pointerleave',e=>{at(e);b.classList.remove('on')});
let on=false;const it=matchMedia('(prefers-reduced-motion: reduce)').matches?0:setInterval(()=>{const r=b.getBoundingClientRect();at({clientX:r.left+(Math.random()<.5?0:r.width),clientY:r.top+Math.random()*r.height});on=!on;b.classList.toggle('on',on)},1500);
addEventListener('pointermove',()=>{clearInterval(it);b.classList.toggle('on',b.matches(':hover'))},{once:true});''').s,
  params=[("#1b1813", "ink color"), ("width:260%", "how far the ink spreads"), ("auto-demo interval", "1500 ms; stops on the first pointer move")],
  tags=["css", "js", "hover", "button", "fill"])

B("roman-italic-swap-button", "Roman to Italic Swap",
  "A tracked uppercase label rolls up and out while the same word rises in as a large gold italic serif, a typographic flourish on hover.",
  ["Jost:wght@400", "Cormorant Garamond:ital,wght@1,500"],
  '<button class="fx"><span class="a">Discover</span><span class="b" aria-hidden="true">discover</span></button>',
  r'''.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;padding:0 44px 0 48px;height:58px;color:#f2ede4;background:transparent;box-shadow:inset 0 0 0 1px #f2ede455;overflow:hidden;border-radius:0;transition:box-shadow .5s}
.fx span{display:block;transition:transform .6s cubic-bezier(.76,0,.24,1),opacity .6s}
.fx .b{position:absolute;left:0;right:0;top:50%;margin-top:-14px;font:italic 500 28px/1 'Cormorant Garamond',serif;letter-spacing:.02em;text-transform:none;color:#d6b98c;transform:translateY(70%);opacity:0}
.fx:hover .a,.fx.demo .a{transform:translateY(-160%);opacity:0}
.fx:hover .b,.fx.demo .b{transform:none;opacity:1}
.fx:hover,.fx.demo{box-shadow:inset 0 0 0 1px #d6b98c}''',
  tags=["css", "hover", "button", "serif", "italic"])

B("circle-arrow-glide", "Circle Arrow Glide",
  "A gold circle with an arrow sits beside the label; on hover the circle stretches into a full pill behind the text and the arrow passes straight through.",
  ["Jost:wght@400"],
  '<a class="fx" href="#"><i class="c"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg></i><span>Enter the boutique</span></a>',
  r'''.fx{display:inline-flex;align-items:center;gap:18px;padding:0 32px 0 0;height:56px;border-radius:999px;color:#efe6d6;text-decoration:none;font:400 14px/1 'Jost',sans-serif;letter-spacing:.18em;text-transform:uppercase;isolation:isolate}
.fx::before{content:'';position:absolute;left:0;top:0;height:56px;width:56px;border-radius:999px;background:#c9a96e;z-index:-1;transition:width .75s cubic-bezier(.76,0,.24,1)}
.fx .c{width:56px;height:56px;display:grid;place-items:center;overflow:hidden;flex:none}
.fx svg{width:22px;height:22px;fill:none;stroke:#141210;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.fx span{transition:color .5s .1s}
.fx:hover::before,.fx.demo::before{width:100%}
.fx:hover span,.fx.demo span{color:#141210}
.fx:hover svg,.fx.demo svg{animation:ar .75s cubic-bezier(.76,0,.24,1)}
@keyframes ar{45%{transform:translateX(32px)}46%{transform:translateX(-32px)}100%{transform:none}}''',
  tags=["css", "hover", "button", "arrow", "pill"])

random.seed(6)
bub = ''.join(f'<b style="--x:{random.uniform(6, 94):.0f}%;--s:{random.uniform(3, 7):.1f}px;--t:{random.uniform(1.6, 3.2):.2f}s;--d:{-random.uniform(0, 3):.2f}s"></b>' for _ in range(14))
B("champagne-glass-button", "Champagne Glass",
  "A frosted glass pill that fills with pale champagne on hover, a bright meniscus at the surface and fine bubbles streaming up through the label.",
  ["Cormorant Garamond:ital,wght@1,500"],
  f'<div class="bg"></div><button class="fx"><i class="lq"></i>{bub}<span>Raise a glass</span></button>',
  r'''.bg{position:fixed;inset:0;background:radial-gradient(50% 60% at 50% 50%,#3a2a14,#120f0b 70%)}
.fx{font:italic 500 25px/1 'Cormorant Garamond',serif;letter-spacing:.02em;padding:20px 48px;color:#f7ecd2;background:linear-gradient(180deg,#ffffff1c,#ffffff06);box-shadow:inset 0 0 0 1px #f3dfae55,inset 0 12px 18px -12px #ffffff50,0 14px 30px #0007;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);overflow:hidden;transition:color .6s .2s,box-shadow .6s}
.fx .lq{position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(#f6e3b4cc,#d9b877e6);transition:height 1s cubic-bezier(.2,.8,.2,1)}
.fx .lq::before{content:'';position:absolute;left:0;right:0;top:0;height:2px;background:#fff6dccc}
.fx b{position:absolute;bottom:-8px;left:var(--x);width:var(--s);height:var(--s);border-radius:50%;box-shadow:inset 0 0 0 1px #fff7e0dd;background:#fff7e044;opacity:0;transition:opacity .4s;animation:bu var(--t) linear infinite var(--d)}
.fx span{position:relative}
.fx:hover .lq,.fx.demo .lq{height:100%}
.fx:hover b,.fx.demo b{opacity:1}
.fx:hover,.fx.demo{color:#2a1d0a;box-shadow:inset 0 0 0 1px #f3dfae99,inset 0 12px 18px -12px #ffffff80,0 14px 40px #d9b87744}
@keyframes bu{to{transform:translate(5px,-84px)}}''',
  params=[("bubble count", "the <b> elements; size, speed and position per bubble"), ("liquid gradient", "#f6e3b4 to #d9b877"), ("height transition", "pour speed")],
  tags=["css", "hover", "button", "glass", "bubbles"])

dl = ''.join(f'<b style="--i:{i}">{"&nbsp;" if c == " " else c}</b>' for i, c in enumerate("Discover the collection"))
B("dot-to-label-button", "Dot to Label",
  "A small pulsing gold dot that unfurls into a full pill on hover, its label typing in letter by letter from left to right.",
  ["Jost:wght@400"],
  f'<button class="fx" aria-label="Discover the collection"><i></i><span aria-hidden="true">{dl}</span></button>',
  r'''.fx{display:inline-flex;align-items:center;height:18px;max-width:18px;padding:0;border-radius:999px;background:#c9a96e;color:#141210;font:400 13px/1 'Jost',sans-serif;letter-spacing:.18em;text-transform:uppercase;overflow:hidden;animation:pu 2.6s infinite;transition:max-width .85s cubic-bezier(.76,0,.24,1),height .6s cubic-bezier(.76,0,.24,1),padding .6s cubic-bezier(.76,0,.24,1)}
.fx i{flex:none;width:6px;height:6px;margin:0 6px;border-radius:50%;background:#141210;transition:margin .6s}
.fx span{display:flex;white-space:nowrap}
.fx span b{font-weight:400;opacity:0;transform:translateY(8px);transition:opacity .3s,transform .5s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i)*12ms)}
.fx:hover,.fx.demo{max-width:360px;height:52px;padding:0 28px 0 14px;animation:none}
.fx:hover i,.fx.demo i{margin-right:16px}
.fx:hover b,.fx.demo b{opacity:1;transform:none;transition-delay:calc(.28s + var(--i)*18ms)}
@keyframes pu{0%{box-shadow:0 0 0 0 #c9a96e80}70%,100%{box-shadow:0 0 0 14px #c9a96e00}}''',
  tags=["css", "hover", "button", "expand", "letters"])

B("tracking-expand-link", "Tracking Expand",
  "A tracked uppercase link whose letters drift apart into a wide, airy spacing on hover while a gold hairline grows out from its center.",
  ["Jost:wght@300"],
  '<a class="fx" href="#">Haute Joaillerie</a>',
  r'''.fx{padding:14px 0 14px .12em;border-radius:0;color:#efe6d6;text-decoration:none;font:300 18px/1 'Jost',sans-serif;letter-spacing:.12em;text-transform:uppercase;transition:letter-spacing 1s cubic-bezier(.16,1,.3,1),padding 1s cubic-bezier(.16,1,.3,1),color .6s}
.fx::after{content:'';position:absolute;left:50%;bottom:0;width:24px;height:1px;background:#c9a96e;transform:translateX(-50%);transition:width 1s cubic-bezier(.16,1,.3,1)}
.fx:hover,.fx.demo{letter-spacing:.42em;padding-left:.42em;color:#e6cf9e}
.fx:hover::after,.fx.demo::after{width:100%}''',
  tags=["css", "hover", "link", "tracking", "minimal"])

SW = ["Maison", "Collections", "Rendez-vous"]
U("swoop-underline-links", "Swoop Underline Links",
  "Italic serif navigation links where a hand-drawn curved underline swoops in beneath the hovered link and the ink deepens to oxblood.",
  ["Cormorant Garamond:ital,wght@1,400"],
  '<nav>' + ''.join(f'<a class="sw" href="#">{w}<svg viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 2, 60 20, 118 6" pathLength="1"/></svg></a>' for w in SW) + '</nav>',
  r'''nav{display:flex;flex-wrap:wrap;justify-content:center;gap:44px}
.sw{position:relative;font:italic 400 32px/1 'Cormorant Garamond',serif;color:#2a241c;text-decoration:none;padding:4px 2px 14px;transition:color .5s}
.sw svg{position:absolute;left:-4%;bottom:0;width:108%;height:14px;overflow:visible}
.sw path{fill:none;stroke:#9c7a3c;stroke-width:1.5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .7s cubic-bezier(.65,0,.35,1)}
.sw:hover path,.sw.demo path{stroke-dashoffset:0}
.sw:hover,.sw.demo{color:#7a2e2e}''',
  r'''const L=[...document.querySelectorAll('.sw')];let k=0;
const it=setInterval(()=>{L.forEach((l,i)=>l.classList.toggle('demo',i===k));k=(k+1)%(L.length+1)},1100);
addEventListener('pointermove',()=>{clearInterval(it);L.forEach(l=>l.classList.remove('demo'))},{once:true});''',
  "#f4efe6", "#2a241c",
  params=[("path d", "curve of the swoop"), ("#9c7a3c", "underline color"), ("auto-demo", "walks through the links; stops on the first pointer move")],
  tags=["css", "hover", "link", "svg", "navigation"])

B("velvet-press-button", "Velvet Press",
  "A burgundy velvet button with a fine pile texture and gold Cinzel label that lifts and glows on hover and sinks softly when pressed.",
  ["Cinzel:wght@500"],
  '<button class="fx">Private salon</button>',
  r'''.fx{font:500 14px/1 'Cinzel',serif;letter-spacing:.3em;padding:22px 44px 22px 48px;border-radius:6px;color:#e9cf9a;background:radial-gradient(#ffffff0a 1px,transparent 1.2px) 0 0/3px 3px,radial-gradient(120% 140% at 50% 0%,#7a1f33,#4a0f1c 55%,#2a0710);box-shadow:inset 0 1px 0 #ffffff1f,inset 0 -6px 14px #0006,0 14px 30px #0009,0 0 0 1px #00000080;text-shadow:0 1px 0 #0009;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s,color .4s}
.fx::after{content:'';position:absolute;inset:0;background:linear-gradient(105deg,transparent 30%,#ffffff14 50%,transparent 70%) 150% 0/250% 100% no-repeat;transition:background-position 1s cubic-bezier(.2,.8,.2,1)}
.fx:hover,.fx.demo{transform:translateY(-2px);color:#f6e1b3;box-shadow:inset 0 1px 0 #ffffff26,inset 0 -6px 14px #0006,0 20px 44px #7a1f3366,0 0 0 1px #00000080}
.fx:hover::after,.fx.demo::after{background-position:-50% 0}
.fx:active{transform:translateY(1px);box-shadow:inset 0 3px 10px #000a,0 6px 14px #0008,0 0 0 1px #00000080}''',
  "#140a0d",
  tags=["css", "hover", "button", "texture", "press"])

ring = "RESERVE &middot; BY APPOINTMENT &middot; " * 2
B("wax-seal-button", "Wax Seal Ring",
  "A round burgundy wax-seal button with a pressed italic initial, circled by slowly turning inscription text that grows and turns gold on hover.",
  ["Cinzel:wght@500", "Cormorant Garamond:ital,wght@1,600"],
  f'<button class="fx seal" aria-label="Reserve"><svg class="ring" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="cr" d="M100 100m-80 0a80 80 0 1 1 160 0a80 80 0 1 1-160 0"/></defs><g class="rg"><text><textPath href="#cr" textLength="500" lengthAdjust="spacing">{ring}</textPath></text></g></svg><span class="w">R</span></button>',
  r'''.seal{width:190px;height:190px;padding:0;border-radius:50%;background:none}
.ring{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transition:transform .8s cubic-bezier(.2,.8,.2,1)}
.rg{transform-box:view-box;transform-origin:100px 100px;animation:sp 24s linear infinite}
.ring text{font:500 12.5px 'Cinzel',serif;fill:#5a1622;transition:fill .5s}
.w{position:absolute;left:50%;top:50%;width:100px;height:100px;margin:-50px;border-radius:47% 53% 50% 50%/52% 48% 52% 48%;display:grid;place-items:center;font:italic 600 48px/1 'Cormorant Garamond',serif;color:#f0c9b4;background:radial-gradient(circle at 35% 30%,#b0354a,#7a1f33 55%,#4a0f1c);box-shadow:inset 0 0 0 6px #6a1a2a,inset 0 0 0 8px #9a2a40,inset 3px 4px 8px #ffffff22,0 8px 18px #4a0f1c55;text-shadow:0 -1px 0 #00000080,0 1px 0 #ffffff26;transition:transform .7s cubic-bezier(.34,1.56,.64,1)}
.seal:hover .ring,.seal.demo .ring{transform:scale(1.08)}
.seal:hover text,.seal.demo text{fill:#a8843f}
.seal:hover .w,.seal.demo .w{transform:rotate(-12deg) scale(1.06)}
@keyframes sp{to{transform:rotate(1turn)}}''',
  "#f1ebe0", "#5a1622",
  params=[("textPath", "inscription; textLength keeps the ring closed"), ("seal gradient", "wax colors in .w"), ("24s", "ring rotation speed")],
  tags=["css", "hover", "button", "circular-text", "seal"])

MENU = ["The House", "Collections", "Craft", "Appointments"]
U("serif-index-menu", "Serif Index Menu",
  "A large Garamond menu where hovering one item dims the others, slides it forward, reveals its index number and swaps it to a gold italic.",
  ["Cormorant Garamond:ital,wght@0,300;1,300", "Jost:wght@400"],
  '<ul class="mn" id="mn">' + ''.join(f'<li><a href="#"><small>0{i + 1}</small><span class="t"><span>{w}</span><em aria-hidden="true">{w}</em></span></a></li>' for i, w in enumerate(MENU)) + '</ul>',
  r'''.mn{list-style:none;margin:0;padding:0;display:grid;gap:.4vmin}
.mn a{display:flex;align-items:baseline;gap:18px;color:#efe6d6;text-decoration:none;font:300 min(10vmin,60px)/1.12 'Cormorant Garamond',serif;transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn small{width:26px;font:400 12px 'Jost',sans-serif;letter-spacing:.2em;color:#c9a96e;opacity:0;transform:translateX(-10px);transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn .t{display:grid}
.mn .t>*{grid-area:1/1;transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn em{font-style:italic;color:#d6b98c;opacity:0;transform:translateX(-8px)}
.mn:hover a,.mn.dim a{opacity:.25}
.mn a:hover,.mn a.demo{opacity:1;transform:translateX(16px)}
.mn a:hover small,.mn a.demo small{opacity:1;transform:none}
.mn a:hover .t span,.mn a.demo .t span{opacity:0;transform:translateX(8px)}
.mn a:hover em,.mn a.demo em{opacity:1;transform:none}''',
  r'''const mn=document.getElementById('mn'),A=[...mn.querySelectorAll('a')];let k=0;
const it=setInterval(()=>{const on=k<A.length;mn.classList.toggle('dim',on);A.forEach((a,i)=>a.classList.toggle('demo',i===k));k=(k+1)%(A.length+1)},1200);
addEventListener('pointermove',()=>{clearInterval(it);mn.classList.remove('dim');A.forEach(a=>a.classList.remove('demo'))},{once:true});''',
  params=[("MENU", "menu items"), ("opacity:.25", "how far other items dim"), ("translateX(16px)", "how far the hovered item slides")],
  tags=["css", "hover", "menu", "serif", "navigation"])

B("double-rule-frame-button", "Double Rule Frame",
  "Two short gold rules above and below a spaced Marcellus label stretch to full width on hover, then the sides draw down to close a fine frame.",
  ["Marcellus"],
  '<button class="fx"><i class="t"></i><i class="b"></i><i class="l"></i><i class="r"></i><span>Private Salon</span></button>',
  r'''.fx{font:400 16px/1 'Marcellus',serif;letter-spacing:.32em;text-transform:uppercase;padding:24px 46px 24px 51px;color:#efe6d6;background:none;border-radius:0}
.fx::before{content:'';position:absolute;inset:6px;background:#c9a96e12;opacity:0;transition:opacity .6s}
.fx i{position:absolute;background:#c9a96e;transition:transform .55s cubic-bezier(.76,0,.24,1)}
.fx .t,.fx .b{left:0;right:0;height:1px;transform:scaleX(.36);transition-delay:.3s}
.fx .t{top:0}.fx .b{bottom:0}
.fx .l,.fx .r{top:0;bottom:0;width:1px;transform:scaleY(0)}
.fx .l{left:0}.fx .r{right:0}
.fx span{position:relative;transition:color .5s}
.fx:hover .t,.fx.demo .t,.fx:hover .b,.fx.demo .b{transform:none;transition-delay:0s}
.fx:hover .l,.fx.demo .l,.fx:hover .r,.fx.demo .r{transform:none;transition-delay:.35s}
.fx:hover::before,.fx.demo::before{opacity:1}
.fx:hover span,.fx.demo span{color:#e6cf9e}''',
  tags=["css", "hover", "button", "frame", "lines"])

B("brushed-steel-button", "Brushed Steel Plate",
  "A brushed steel plate button with an engraved Cinzel label; on hover a cool band of light glides across the grain and the plate rises.",
  ["Cinzel:wght@600"],
  '<button class="fx">Configure</button>',
  r'''.fx{font:600 14px/1 'Cinzel',serif;letter-spacing:.34em;padding:22px 44px 22px 49px;border-radius:4px;color:#7d838a;background:repeating-linear-gradient(90deg,#ffffff08 0 1px,#0000000a 1px 3px),linear-gradient(180deg,#dde1e5,#a4aab1 50%,#c7ccd1);box-shadow:inset 0 1px 0 #fff,inset 0 -1px 0 #0004,0 1px 0 #000,0 14px 30px #000a;text-shadow:0 1px 0 #ffffffb8,0 -1px 0 #0006;overflow:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}
.fx::after{content:'';position:absolute;top:0;bottom:0;width:60%;left:-70%;background:linear-gradient(90deg,transparent,#ffffff8c,transparent);transition:left 1s cubic-bezier(.6,0,.2,1)}
.fx:hover,.fx.demo{transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,inset 0 -1px 0 #0004,0 1px 0 #000,0 20px 40px #000c}
.fx:hover::after,.fx.demo::after{left:110%}''',
  "#15171a",
  tags=["css", "hover", "button", "metal", "shine"])

B("shutter-fill-button", "Shutter Fill",
  "A navy outline button whose fill closes in from top and bottom like two shutters meeting in the middle, turning the label ivory.",
  ["Jost:wght@400"],
  '<button class="fx"><span>Request a quote</span></button>',
  r'''.fx{font:400 14px/1 'Jost',sans-serif;letter-spacing:.24em;text-transform:uppercase;padding:22px 44px;border-radius:0;color:#0f1a2e;background:none;box-shadow:inset 0 0 0 1px #0f1a2e;overflow:hidden}
.fx::before,.fx::after{content:'';position:absolute;left:0;right:0;height:51%;background:#0f1a2e;transform:scaleY(0);transition:transform .55s cubic-bezier(.76,0,.24,1)}
.fx::before{top:0;transform-origin:top}
.fx::after{bottom:0;transform-origin:bottom}
.fx span{position:relative;z-index:1;transition:color .4s .1s}
.fx:hover::before,.fx.demo::before{transform:none}
.fx:hover::after,.fx.demo::after{transform:none;transition-delay:.06s}
.fx:hover span,.fx.demo span{color:#f4efe6}''',
  "#f4efe6", "#0f1a2e",
  tags=["css", "hover", "button", "fill", "minimal"])

B("gilt-corner-brackets", "Gilt Corner Brackets",
  "Four grey corner brackets float outside a serif label and spring inward on hover, turning gold to frame the button like a jewel setting.",
  ["Cormorant Garamond:wght@500"],
  '<button class="fx"><i></i><i></i><i></i><i></i><span>Request a viewing</span></button>',
  r'''.fx{font:500 21px/1 'Cormorant Garamond',serif;letter-spacing:.06em;padding:20px 40px;color:#efe6d6;background:none;border-radius:0}
.fx i{position:absolute;width:14px;height:14px;border:0 solid #8d8576;transition:transform .6s cubic-bezier(.34,1.56,.64,1),border-color .4s}
.fx i:nth-child(1){left:0;top:0;border-width:1px 0 0 1px;transform:translate(-12px,-12px)}
.fx i:nth-child(2){right:0;top:0;border-width:1px 1px 0 0;transform:translate(12px,-12px)}
.fx i:nth-child(3){left:0;bottom:0;border-width:0 0 1px 1px;transform:translate(-12px,12px)}
.fx i:nth-child(4){right:0;bottom:0;border-width:0 1px 1px 0;transform:translate(12px,12px)}
.fx span{transition:color .5s}
.fx:hover i,.fx.demo i{transform:none;border-color:#c9a96e}
.fx:hover span,.fx.demo span{color:#e6cf9e}''',
  tags=["css", "hover", "button", "frame", "corners"])

B("inverse-wipe-button", "Inverse Wipe",
  "An ivory panel wipes across an outlined button using a difference blend, so the label inverts exactly at the moving edge.",
  ["Jost:wght@400"],
  '<button class="fx">The atelier</button>',
  r'''.fx{font:400 15px/1 'Jost',sans-serif;letter-spacing:.26em;text-transform:uppercase;padding:22px 46px;border-radius:0;color:#f4efe6;background:none;box-shadow:inset 0 0 0 1px #f4efe6;overflow:hidden}
.fx::after{content:'';position:absolute;inset:0;background:#f4efe6;mix-blend-mode:difference;transform:scaleX(0);transform-origin:right;transition:transform .85s cubic-bezier(.76,0,.24,1)}
.fx:hover::after,.fx.demo::after{transform:scaleX(1);transform-origin:left}''',
  "#0b0b0b",
  params=[("#f4efe6", "panel and text color; the blend inverts it"), ("transform-origin", "enters from the left, exits to the right"), ("transition", ".85s wipe")],
  tags=["css", "hover", "button", "blend-mode", "wipe"])

B("reserve-morph-button", "Reserve Morph",
  "A champagne Reserve button that, when clicked, folds into a circle with a fine spinning arc and then confirms with a drawn check on deep green.",
  ["Jost:wght@400"],
  '<button class="fx rv" id="rv"><span class="lb">Reserve</span><svg class="sp" viewBox="0 0 50 50" aria-hidden="true"><circle cx="25" cy="25" r="20"/></svg><svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" pathLength="1"/></svg></button>',
  r'''.rv{font:400 14px/1 'Jost',sans-serif;letter-spacing:.28em;text-transform:uppercase;width:220px;height:58px;padding:0;color:#141210;background:#d6b98c;border-radius:999px;overflow:hidden;transition:width .6s cubic-bezier(.76,0,.24,1),background .5s,box-shadow .5s;box-shadow:0 10px 30px #d6b98c26}
.rv .lb{display:inline-block;padding-left:.28em;transition:opacity .3s}
.rv svg{position:absolute;left:50%;top:50%;width:30px;height:30px;margin:-15px;fill:none;stroke-linecap:round;opacity:0;transition:opacity .3s}
.rv .sp circle{stroke:#141210;stroke-width:2;stroke-dasharray:30 100}
.rv.ld,.rv.ok{width:58px}
.rv.ld .lb,.rv.ok .lb{opacity:0}
.rv.ld .sp{opacity:1;animation:spin .9s linear infinite}
.rv.ok{background:#1f3b2d;box-shadow:0 10px 30px #1f3b2d55}
.rv.ok .ck{opacity:1}
.rv .ck path{stroke:#e9d8b0;stroke-width:2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .5s .25s}
.rv.ok .ck path{stroke-dashoffset:0}
@keyframes spin{to{transform:rotate(1turn)}}''',
  js=r'''const b=document.getElementById('rv');let busy=false;
function run(){if(busy)return;busy=true;b.className='fx rv ld';setTimeout(()=>b.className='fx rv ok',1600);setTimeout(()=>{b.className='fx rv';busy=false},3400)}
b.addEventListener('click',run);const rm=matchMedia('(prefers-reduced-motion: reduce)').matches,it=rm?0:setInterval(run,4400);if(!rm)setTimeout(run,700);addEventListener('pointermove',()=>clearInterval(it),{once:true});''',
  params=[("1600 / 3400 ms", "loading and confirmed durations; replace with your real request"), ("#1f3b2d", "confirmed color"), ("width", "220px button, 58px circle")],
  tags=["css", "js", "button", "loading", "state"])

COLS = [("Nocturne", "#1b2a4a,#6b7fa8", "12 pieces"), ("Solstice", "#7a4a1c,#e9c98a", "9 pieces"), ("Rosewater", "#6e2a3a,#e8b4b8", "14 pieces"), ("Verdant", "#16352c,#8fb39a", "7 pieces")]
U("collection-hover-preview", "Collection Hover Preview",
  "A list of collection names where hovering a row dims the rest and a tilted color swatch card follows the pointer with a soft, lagging glide.",
  ["Cormorant Garamond:ital,wght@0,300;1,300", "Jost:wght@400"],
  '<ul class="cl" id="cl">' + ''.join(f'<li data-c="{c}" data-n="{n}"><span>{n}</span><small>{p}</small></li>' for n, c, p in COLS) + '</ul><div class="pv" id="pv"><i class="sw"></i><b id="pn"></b></div>',
  r'''.cl{list-style:none;margin:0;padding:0;width:min(70vw,560px)}
.cl li{display:flex;justify-content:space-between;align-items:baseline;padding:1.6vmin 0;border-bottom:1px solid #ffffff1a;cursor:pointer;transition:opacity .5s,padding .6s cubic-bezier(.16,1,.3,1)}
.cl li:first-child{border-top:1px solid #ffffff1a}
.cl span{font:300 min(8vmin,48px)/1.1 'Cormorant Garamond',serif;color:#efe6d6}
.cl small{font:400 11px 'Jost',sans-serif;letter-spacing:.24em;text-transform:uppercase;color:#a89a80}
.cl.dim li{opacity:.3}
.cl li.on{opacity:1;padding-left:2vmin}
.cl li.on span{font-style:italic;color:#e6cf9e}
.pv{position:fixed;left:0;top:0;width:min(24vmin,170px);aspect-ratio:3/4;pointer-events:none;opacity:0;scale:.85;transition:opacity .4s,scale .5s cubic-bezier(.2,.8,.2,1);z-index:2}
.pv.show{opacity:1;scale:1}
.pv .sw{position:absolute;inset:0;border-radius:2px;box-shadow:0 24px 48px #000b,inset 0 0 0 1px #ffffff22;transition:background .4s}
.pv b{position:absolute;left:10px;bottom:10px;font:400 10px 'Jost',sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#fffd}''',
  r'''const cl=document.getElementById('cl'),pv=document.getElementById('pv'),sw=pv.querySelector('.sw'),pn=document.getElementById('pn'),I=[...cl.children];
let tx=innerWidth/2,ty=innerHeight/2,x=tx,y=ty,act=null,auto=true;const K=RM?1:.12;
function sel(li){if(li===act)return;act=li;I.forEach(i=>i.classList.toggle('on',i===li));cl.classList.toggle('dim',!!li);pv.classList.toggle('show',!!li);
 if(li){const[c1,c2]=li.dataset.c.split(',');sw.style.background=`linear-gradient(150deg,${c1},${c2})`;pn.textContent=li.dataset.n}}
cl.addEventListener('pointermove',e=>{auto=false;tx=e.clientX;ty=e.clientY;sel(e.target.closest('li'))});
cl.addEventListener('pointerleave',()=>sel(null));addEventListener('pointermove',()=>{auto=false},{once:true});
function f(t){if(auto){const li=I[Math.floor(t/1400)%(I.length+1)]||null;sel(li);if(li){const r=li.getBoundingClientRect();tx=r.left+r.width*(.55+.22*Math.sin(t/700));ty=r.top+r.height/2}}
 x+=(tx-x)*K;y+=(ty-y)*K;pv.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%) rotate(${Math.max(-8,Math.min(8,(tx-x)*.05)).toFixed(2)}deg)`;requestAnimationFrame(f)}
requestAnimationFrame(f);''',
  params=[("data-c", "two swatch colors per row (or swap in an image)"), ("K = .12", "how loosely the card follows"), ("rotate clamp", "max tilt while moving (8deg)")],
  tags=["hover", "js", "list", "preview", "navigation"])

B("gold-ring-icon-button", "Gold Ring Icon",
  "A round play button whose fine gold ring draws itself fully around on hover while the icon grows and the caption beside it opens up.",
  ["Jost:wght@400"],
  '<div class="w"><button class="fx ri" aria-label="Play the film"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6.5v11l9-5.5z"/></svg></button><span class="cap">Play the film</span></div>',
  r'''@property --p{syntax:'<percentage>';inherits:false;initial-value:0%}
.w{display:flex;align-items:center;gap:22px}
.ri{width:86px;height:86px;padding:0;border-radius:50%;display:grid;place-items:center;--p:0%;background:radial-gradient(closest-side,#15120e calc(100% - 1.5px),transparent calc(100% - .5px)),conic-gradient(#c9a96e var(--p),#ffffff26 0);transition:--p 1.1s cubic-bezier(.65,0,.35,1),transform .6s cubic-bezier(.2,.8,.2,1)}
.ri svg{width:24px;height:24px;margin-left:4px;fill:#efe6d6;transition:transform .6s cubic-bezier(.34,1.56,.64,1),fill .5s}
.cap{font:400 13px 'Jost',sans-serif;letter-spacing:.24em;text-transform:uppercase;color:#a89a80;transition:letter-spacing .9s cubic-bezier(.16,1,.3,1),color .5s}
.ri:hover,.ri.demo{--p:100%}
.ri:hover svg,.ri.demo svg{transform:scale(1.15);fill:#e6cf9e}
.ri:hover+.cap,.ri.demo+.cap{letter-spacing:.38em;color:#e6cf9e}''',
  "#15120e",
  params=[("--p", "ring progress, animated with @property"), ("#c9a96e", "ring color"), ("1.1s", "ring draw time")],
  tags=["css", "hover", "button", "icon", "ring"])
