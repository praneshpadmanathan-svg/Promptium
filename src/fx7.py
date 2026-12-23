from fx1 import fx
from fx5 import css

TP = [("text","edit the words in the HTML"),("font-size","headline size"),("colors","hex values in the CSS")]
H = "h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}"

def letters(word, cls="l"):
    return ''.join(f'<span class="{cls}" style="--i:{i}">{"&nbsp;" if ch==" " else ch}</span>' for i,ch in enumerate(word))

T = [
("wave-letters","Wave Letters","Each letter bobs up and down in turn, forming a gentle wave.",
 f'<h1>{letters("Wavelength")}</h1>',H+".l{display:inline-block;animation:w 2s ease-in-out infinite;animation-delay:calc(var(--i)*.08s)}@keyframes w{0%,100%{transform:none}50%{transform:translateY(-.15em)}}"),
("neon-flicker","Neon Sign","A neon sign that hums with glow and stutters now and then.",
 '<h1>Open late</h1>',H+"body{background:#08040c}h1{color:#ffe9fb;text-shadow:0 0 4px #fff,0 0 12px #ff4fd8,0 0 28px #ff4fd8,0 0 60px #ff1fb8;animation:f 4s infinite}@keyframes f{0%,18%,22%,25%,53%,57%,100%{opacity:1}20%,24%,55%{opacity:.35;text-shadow:none}}"),
("flow-gradient-text","Flowing Gradient","A headline filled with slowly flowing multicolor gradient.",
 '<h1>Imagination</h1>',H+"h1{background:linear-gradient(90deg,#ff375f,#ff9f0a,#30d158,#64d2ff,#bf5af2,#ff375f) 0 0/300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:g 6s linear infinite}@keyframes g{to{background-position:300% 0}}","#fff","#000"),
("blur-in","Blur In","Words come into focus one by one, from blurry to sharp.",
 '<h1 id="t">Focus on what matters</h1>',H+"h1{font-size:9vmin;color:#1d1d1f}.wd{display:inline-block;filter:blur(12px);opacity:0;animation:b 1s forwards;animation-delay:calc(var(--i)*.15s)}@keyframes b{to{filter:none;opacity:1}}","#fff","#1d1d1f"),
("highlighter","Highlighter","A marker sweeps behind key words to highlight them.",
 '<p>Ship <mark>faster</mark> with <mark>fewer</mark> bugs.</p>',"p{font-size:8vmin;font-weight:700;letter-spacing:-.03em;margin:0 6vw;color:#1d1d1f}mark{color:inherit;background:linear-gradient(#ffd60a,#ffd60a) 0 85%/0 40% no-repeat;animation:m 3s ease infinite}mark+mark{animation-delay:.4s}@keyframes m{20%,80%{background-size:100% 40%}100%{background-size:100% 40%;opacity:1}}","#fff","#1d1d1f"),
("counter-up","Count Up","A big number that counts up with an easing curve, for stats sections.",
 '<div class="s"><b id="n">0</b><span>happy customers</span></div>',".s{text-align:center}b{display:block;font-size:18vmin;letter-spacing:-.05em;font-variant-numeric:tabular-nums;background:linear-gradient(#fff,#8e8e93);-webkit-background-clip:text;background-clip:text;color:transparent}span{opacity:.6;font-size:3.5vmin}"),
("extrude-3d","3D Extrude","Chunky letters with a long stacked shadow, like a retro poster.",
 '<h1>BOLD</h1>',H+"h1{font-size:22vmin;font-weight:900;color:#ffd60a;text-shadow:"+",".join(f"{i}px {i}px 0 #{'ff375f' if i<12 else 'c81e45'}" for i in range(1,16))+";animation:t 4s ease-in-out infinite}@keyframes t{50%{transform:translate(-6px,-6px)}}","#2c0b1a"),
("circular-text","Circular Text","Text set around a circle that slowly turns, like a badge or stamp.",
 '<svg viewBox="0 0 200 200" width="70vmin"><defs><path id="c" d="M100 100m-75 0a75 75 0 1 1 150 0a75 75 0 1 1-150 0"/></defs><text font-size="15" font-weight="600" letter-spacing="5" fill="#f5f5f7"><textPath href="#c">HANDCRAFTED • MADE FOR YOU • SINCE TODAY • </textPath></text><circle cx="100" cy="100" r="18" fill="#ff375f"/></svg>',"svg{animation:r 14s linear infinite}@keyframes r{to{transform:rotate(1turn)}}"),
("marquee","Infinite Marquee","A seamless band of words scrolling sideways forever.",
 '<div class="m"><div class="tr">'+('<span>Fast</span><i>✦</i><span>Private</span><i>✦</i><span>Beautiful</span><i>✦</i>'*2)+'</div></div>',".m{width:100%;overflow:hidden;-webkit-mask:linear-gradient(90deg,transparent,#000 15%,#000 85%,transparent);mask:linear-gradient(90deg,transparent,#000 15%,#000 85%,transparent)}.tr{display:flex;width:max-content;gap:4vmin;align-items:center;font-size:10vmin;font-weight:800;letter-spacing:-.04em;animation:mq 10s linear infinite}i{font-style:normal;color:#ff9f0a;font-size:.5em}@keyframes mq{to{transform:translateX(-50%)}}"),
("split-reveal","Split Reveal","A headline that splits horizontally to reveal a second line inside.",
 '<div class="s"><h1 class="a">Look</h1><h1 class="b">closer.</h1></div>',".s{position:relative;display:grid;place-items:center}"+H+".a{position:relative;z-index:1;background:#000;padding:0 .1em;animation:o 4s cubic-bezier(.7,0,.3,1) infinite;clip-path:inset(0)}.b{position:absolute;color:#64d2ff;font-size:9vmin}@keyframes o{30%,70%{clip-path:inset(0 0 100% 0)}}"),
("letter-spacing-breathe","Breathing Type","Letters slowly spread apart and draw back in, as if the word is breathing.",
 '<h1>breathe</h1>',H+"h1{font-weight:300;letter-spacing:-.05em;animation:b 5s ease-in-out infinite}@keyframes b{50%{letter-spacing:.35em;opacity:.7}}"),
("rainbow-shadow","Chromatic Shadow","A headline with cyan and magenta shadows that drift apart and back.",
 '<h1>Vivid</h1>',H+"h1{font-size:20vmin;color:#fff;mix-blend-mode:normal;animation:c 3s ease-in-out infinite}@keyframes c{0%,100%{text-shadow:0 0 #0ff,0 0 #f0f}50%{text-shadow:-.04em 0 #0ff,.04em 0 #f0f}}"),
("word-rotate","Rotating Word","One word in the sentence flips through options with a 3D roll.",
 '<h1>Made for <span class="rot"><i>creators.</i><i>coders.</i><i>dreamers.</i></span></h1>',H+"h1{font-size:8vmin}.rot{display:inline-grid;perspective:400px;color:#5e5ce6}.rot i{grid-area:1/1;font-style:normal;opacity:0;transform:rotateX(-90deg);animation:r 6s infinite;transform-origin:50% 50% -.5em}.rot i:nth-child(2){animation-delay:2s}.rot i:nth-child(3){animation-delay:4s}@keyframes r{0%{opacity:0;transform:rotateX(-90deg)}6%,30%{opacity:1;transform:none}36%,100%{opacity:0;transform:rotateX(90deg)}}","#fff","#1d1d1f"),
("strike-reveal","Scratch Out","A word gets crossed out and a better one appears beside it.",
 '<h1>Good <s>enough</s> <em>great</em></h1>',H+"h1{font-size:10vmin}s{text-decoration:none;position:relative;opacity:.45}s::after{content:'';position:absolute;left:-4%;right:-4%;top:52%;height:.09em;background:#ff375f;transform:scaleX(0);transform-origin:left;animation:k 4s infinite}em{font-style:normal;color:#30d158;display:inline-block;opacity:0;animation:e 4s infinite}@keyframes k{15%,90%{transform:scaleX(1)}100%{transform:scaleX(0)}}@keyframes e{0%,20%{opacity:0;transform:translateY(.3em)}30%,90%{opacity:1;transform:none}100%{opacity:0}}"),
]
for slug,name,summary,html,style,*rest in T:
    code = css(html,style,*rest)
    if slug=="blur-in":
        code += "<script>const el=document.getElementById('t'),s=el.textContent;function p(){el.innerHTML=s.split(' ').map((w,i)=>`<span class=\"wd\" style=\"--i:${i}\">${w}</span>`).join(' ')}p();setInterval(p,3600)</script>\n"
    if slug=="counter-up":
        code += "<script>const n=document.getElementById('n'),TO=12480,D=1800;function run(){const t0=performance.now();(function s(t){const k=Math.min(1,(t-t0)/D),e=1-Math.pow(1-k,4);n.textContent=Math.round(TO*e).toLocaleString();if(k<1)requestAnimationFrame(s)})(t0)}run();setInterval(run,3500)</script>\n"
    fx(slug,name,"Text",summary,["text","typography","css"],TP,code)
