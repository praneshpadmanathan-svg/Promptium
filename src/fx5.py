from fx1 import fx

def css(html, style, bg="#0b0b0d", fg="#f5f5f7"):
    return f'''
{html.strip()}
<style>
html,body{{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:{bg};color:{fg};font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}}
{style.strip()}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style>
'''

LP = [("--s","overall size"),("--c","accent color"),("animation duration","speed")]

LOAD = [
("spinner-arc","Arc Spinner","The quiet system spinner: a thin arc that sweeps around a faint track.",
 '<div class="l"></div>',".l{--s:56px;--c:#0a84ff;width:var(--s);height:var(--s);border-radius:50%;border:4px solid #ffffff1a;border-top-color:var(--c);animation:r .8s linear infinite}@keyframes r{to{transform:rotate(1turn)}}"),
("spoke-spinner","Spoke Spinner","Twelve fading spokes, the classic activity indicator.",
 '<div class="l">'+''.join(f'<i style="--i:{i}"></i>' for i in range(12))+'</div>',
 ".l{--s:60px;position:relative;width:var(--s);height:var(--s)}.l i{position:absolute;left:46%;top:0;width:8%;height:28%;border-radius:9px;background:#f5f5f7;transform-origin:50% 178%;transform:rotate(calc(var(--i)*30deg));animation:f 1s linear infinite;animation-delay:calc(var(--i)*.0833s - 1s)}@keyframes f{from{opacity:1}to{opacity:.15}}"),
("bounce-dots","Bouncing Dots","Three dots hopping in sequence, like someone typing a reply.",
 '<div class="l"><i></i><i></i><i></i></div>',".l{display:flex;gap:10px}.l i{width:14px;height:14px;border-radius:50%;background:#f5f5f7;animation:b .9s ease-in-out infinite}.l i:nth-child(2){animation-delay:.15s}.l i:nth-child(3){animation-delay:.3s}@keyframes b{0%,60%,100%{transform:none;opacity:.4}30%{transform:translateY(-14px);opacity:1}}"),
("equalizer","Equalizer","Five bars rising and falling at different tempos, like a music visualizer.",
 '<div class="l">'+'<i></i>'*5+'</div>',".l{display:flex;gap:6px;align-items:flex-end;height:60px}.l i{width:9px;height:100%;border-radius:5px;background:linear-gradient(#ff375f,#ff9f0a);transform-origin:bottom;animation:e 1s ease-in-out infinite}.l i:nth-child(2){animation-delay:-.3s;animation-duration:.8s}.l i:nth-child(3){animation-delay:-.6s;animation-duration:1.2s}.l i:nth-child(4){animation-delay:-.2s;animation-duration:.9s}.l i:nth-child(5){animation-delay:-.5s}@keyframes e{0%,100%{transform:scaleY(.2)}50%{transform:scaleY(1)}}"),
("pulse-rings","Pulse Rings","Rings radiating outward from a center point, like a live signal.",
 '<div class="l"><i></i><i></i><i></i></div>',".l{position:relative;width:20px;height:20px;border-radius:50%;background:#30d158}.l i{position:absolute;inset:0;border-radius:50%;border:2px solid #30d158;animation:p 2.4s cubic-bezier(.2,.6,.3,1) infinite}.l i:nth-child(2){animation-delay:.8s}.l i:nth-child(3){animation-delay:1.6s}@keyframes p{from{transform:scale(1);opacity:1}to{transform:scale(7);opacity:0}}"),
("orbit-loader","Orbit","Two dots orbiting each other on a tilted path.",
 '<div class="l"><i></i><i></i></div>',".l{position:relative;width:70px;height:70px;animation:r 1.6s linear infinite}.l i{position:absolute;width:16px;height:16px;border-radius:50%;top:0;left:27px;background:#bf5af2}.l i+i{top:auto;bottom:0;background:#64d2ff}@keyframes r{to{transform:rotate(1turn)}}"),
("infinity","Infinity","A dot tracing a smooth figure-eight forever.",
 '<svg viewBox="0 0 100 50" width="160"><path id="p" d="M25 25c0-14 20-14 25 0s25 14 25 0-20-14-25 0-25 14-25 0z" fill="none" stroke="#ffffff22" stroke-width="3"/><path d="M25 25c0-14 20-14 25 0s25 14 25 0-20-14-25 0-25 14-25 0z" fill="none" stroke="#ff9f0a" stroke-width="3" stroke-linecap="round" pathLength="100" stroke-dasharray="20 80" class="run"/></svg>',
 ".run{animation:d 1.8s linear infinite}@keyframes d{to{stroke-dashoffset:-100}}"),
("square-flip","Flipping Tile","A square that flips over on alternating axes.",
 '<div class="l"></div>',".l{width:48px;height:48px;background:#ff453a;border-radius:8px;animation:f 1.4s cubic-bezier(.6,0,.4,1) infinite;perspective:200px}@keyframes f{0%{transform:perspective(200px) rotateX(0) rotateY(0)}50%{transform:perspective(200px) rotateX(-180deg) rotateY(0)}100%{transform:perspective(200px) rotateX(-180deg) rotateY(-180deg)}}"),
("grid-fade","Grid Fade","A 3x3 grid of squares lighting up in a diagonal wave.",
 '<div class="l">'+''.join(f'<i style="--d:{(i%3+i//3)*.12}s"></i>' for i in range(9))+'</div>',".l{display:grid;grid-template-columns:repeat(3,16px);gap:5px}.l i{height:16px;border-radius:4px;background:#0a84ff;animation:g 1.3s ease-in-out infinite;animation-delay:var(--d)}@keyframes g{0%,70%,100%{transform:scale(1);opacity:1}35%{transform:scale(.3);opacity:.3}}"),
("progress-sheen","Progress Sheen","An indeterminate progress bar with a glossy band sliding through it.",
 '<div class="l"><i></i></div>',".l{width:min(70vw,320px);height:8px;border-radius:9px;background:#ffffff14;overflow:hidden}.l i{display:block;height:100%;width:40%;border-radius:9px;background:linear-gradient(90deg,transparent,#0a84ff,#64d2ff,transparent);animation:s 1.3s cubic-bezier(.4,0,.2,1) infinite}@keyframes s{from{transform:translateX(-100%)}to{transform:translateX(250%)}}"),
("gooey","Gooey Blobs","Liquid blobs that merge and pull apart, using an SVG goo filter.",
 '<svg width="0" height="0"><filter id="goo"><feGaussianBlur stdDeviation="8"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 24 -10"/></filter></svg><div class="l"><i></i><i></i><i></i></div>',
 ".l{position:relative;width:140px;height:40px;filter:url(#goo)}.l i{position:absolute;top:5px;width:30px;height:30px;border-radius:50%;background:#5e5ce6;animation:m 2s ease-in-out infinite}.l i:nth-child(1){left:0}.l i:nth-child(2){left:55px;animation-delay:-.66s}.l i:nth-child(3){left:110px;animation-delay:-1.33s}@keyframes m{50%{transform:translateX(-55px) scale(1.2)}}"),
("hourglass","Hourglass","A small hourglass that flips once the sand runs out.",
 '<div class="l"></div>',".l{width:40px;height:56px;border:3px solid #f5f5f7;border-left:0;border-right:0;position:relative;animation:f 2s ease-in-out infinite}.l::before,.l::after{content:'';position:absolute;left:4px;right:4px;height:22px;background:#ffd60a}.l::before{top:3px;clip-path:polygon(0 0,100% 0,50% 100%);animation:t 2s linear infinite}.l::after{bottom:3px;clip-path:polygon(50% 0,100% 100%,0 100%);animation:b 2s linear infinite}@keyframes t{from{transform:scaleY(1);transform-origin:bottom}80%,to{transform:scaleY(0);transform-origin:bottom}}@keyframes b{from{transform:scaleY(0);transform-origin:bottom}80%,to{transform:scaleY(1);transform-origin:bottom}}@keyframes f{0%,80%{transform:rotate(0)}100%{transform:rotate(180deg)}}"),
("ring-dual","Dual Ring","Two rings spinning in opposite directions at different speeds.",
 '<div class="l"><i></i></div>',".l{width:64px;height:64px;border-radius:50%;border:3px solid transparent;border-top-color:#64d2ff;border-bottom-color:#64d2ff;animation:r 1.2s linear infinite;display:grid;place-items:center}.l i{width:40px;height:40px;border-radius:50%;border:3px solid transparent;border-left-color:#ff375f;border-right-color:#ff375f;animation:r .8s linear infinite reverse}@keyframes r{to{transform:rotate(1turn)}}"),
("morph-blob","Morphing Blob","A soft blob that keeps reshaping itself, shifting color as it breathes.",
 '<div class="l"></div>',".l{width:42vmin;height:42vmin;background:linear-gradient(135deg,#ff375f,#5e5ce6);animation:m 8s ease-in-out infinite,h 12s linear infinite;border-radius:42% 58% 63% 37%/41% 44% 56% 59%}@keyframes m{25%{border-radius:73% 27% 26% 74%/55% 35% 65% 45%}50%{border-radius:28% 72% 44% 56%/49% 40% 60% 51%}75%{border-radius:55% 45% 32% 68%/27% 61% 39% 73%}}@keyframes h{to{filter:hue-rotate(360deg)}}"),
("wave-dots","Wave Dots","A line of dots rippling up and down in a smooth sine wave.",
 '<div class="l">'+''.join(f'<i style="--i:{i}"></i>' for i in range(9))+'</div>',".l{display:flex;gap:8px}.l i{width:10px;height:10px;border-radius:50%;background:#64d2ff;animation:w 1.2s ease-in-out infinite;animation-delay:calc(var(--i)*-.1s)}@keyframes w{0%,100%{transform:translateY(-12px)}50%{transform:translateY(12px);opacity:.5}}"),
("clock-loader","Clock","A clock face whose hands race around the dial.",
 '<div class="l"><i></i><b></b></div>',".l{width:64px;height:64px;border-radius:50%;border:3px solid #f5f5f7;position:relative}.l i,.l b{position:absolute;left:50%;bottom:50%;width:3px;margin-left:-1.5px;background:#f5f5f7;border-radius:3px;transform-origin:bottom}.l i{height:24px;animation:r 1s linear infinite}.l b{height:16px;animation:r 12s linear infinite}@keyframes r{to{transform:rotate(1turn)}}"),
("triangle-trace","Triangle Trace","A line endlessly tracing the outline of a triangle.",
 '<svg viewBox="0 0 100 100" width="90"><polygon points="50,10 90,85 10,85" fill="none" stroke="#ffffff1f" stroke-width="4" stroke-linejoin="round"/><polygon points="50,10 90,85 10,85" fill="none" stroke="#30d158" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" pathLength="100" stroke-dasharray="25 75" class="run"/></svg>',
 ".run{animation:d 1.4s linear infinite}@keyframes d{to{stroke-dashoffset:-100}}"),
("cube-loader","Spinning Cube","A small 3D cube tumbling in place.",
 '<div class="sc"><div class="cube">'+'<i></i>'*6+'</div></div>',".sc{perspective:400px}.cube{width:50px;height:50px;position:relative;transform-style:preserve-3d;animation:r 3s linear infinite}.cube i{position:absolute;inset:0;border:2px solid #64d2ff;background:#64d2ff22}.cube i:nth-child(1){transform:translateZ(25px)}.cube i:nth-child(2){transform:rotateY(180deg) translateZ(25px)}.cube i:nth-child(3){transform:rotateY(90deg) translateZ(25px)}.cube i:nth-child(4){transform:rotateY(-90deg) translateZ(25px)}.cube i:nth-child(5){transform:rotateX(90deg) translateZ(25px)}.cube i:nth-child(6){transform:rotateX(-90deg) translateZ(25px)}@keyframes r{to{transform:rotateX(1turn) rotateY(1turn)}}"),
("skeleton","Skeleton Shimmer","Placeholder blocks for content that is still loading, with a moving shimmer.",
 '<div class="card"><div class="a"></div><div class="t"><i></i><i></i><i></i></div></div>',
 ".card{width:min(80vw,360px);display:flex;gap:14px;padding:18px;border-radius:18px;background:#fff}.a{width:56px;height:56px;border-radius:50%;flex:none}.t{flex:1;display:grid;gap:10px;align-content:center}.t i{height:12px;border-radius:6px}.t i:nth-child(2){width:80%}.t i:nth-child(3){width:55%}.a,.t i{background:linear-gradient(90deg,#ececf0 25%,#f7f7f9 50%,#ececf0 75%) 0 0/300% 100%;animation:s 1.4s ease infinite}@keyframes s{from{background-position:100% 0}to{background-position:-100% 0}}","#f2f2f5","#111"),
("battery","Charging Battery","A battery icon filling up cell by cell.",
 '<div class="b">'+'<i></i>'*4+'</div>',".b{width:90px;height:42px;border:3px solid #f5f5f7;border-radius:9px;padding:4px;display:flex;gap:4px;position:relative}.b::after{content:'';position:absolute;right:-9px;top:12px;width:5px;height:14px;border-radius:0 3px 3px 0;background:#f5f5f7}.b i{flex:1;border-radius:3px;background:#30d158;opacity:0;animation:c 2s steps(1) infinite}.b i:nth-child(2){animation-delay:.4s}.b i:nth-child(3){animation-delay:.8s}.b i:nth-child(4){animation-delay:1.2s}@keyframes c{0%{opacity:1}80%,100%{opacity:0}}"),
("heartbeat","Heartbeat","A heart that beats with a double pulse, and an ECG line beneath it.",
 '<div class="w"><div class="hrt">&#10084;</div><svg viewBox="0 0 200 40" width="200"><path d="M0 20h60l10-15 12 30 10-25 8 10h100" fill="none" stroke="#ff375f" stroke-width="2.5" pathLength="100" stroke-dasharray="100" class="run"/></svg></div>',
 ".w{display:grid;justify-items:center;gap:10px}.hrt{color:#ff375f;font-size:64px;animation:hb 1.2s ease-in-out infinite}@keyframes hb{0%,40%,100%{transform:scale(1)}15%{transform:scale(1.18)}25%{transform:scale(1.04)}30%{transform:scale(1.14)}}.run{animation:d 1.2s linear infinite}@keyframes d{from{stroke-dashoffset:100}to{stroke-dashoffset:-100}}"),
("dots-circle","Dot Circle","Eight dots around a circle, each shrinking in turn as the wave passes.",
 '<div class="l">'+''.join(f'<i style="--i:{i}"></i>' for i in range(8))+'</div>',".l{position:relative;width:64px;height:64px}.l i{position:absolute;left:26px;top:26px;width:12px;height:12px;border-radius:50%;background:#ffd60a;transform:rotate(calc(var(--i)*45deg)) translateY(-26px);animation:s 1s ease-in-out infinite;animation-delay:calc(var(--i)*.125s)}@keyframes s{50%{scale:.3;opacity:.4}}"),
("text-loading","Loading Wave","The word LOADING with each letter lifting in turn.",
 '<p>'+''.join(f'<span style="--i:{i}">{ch}</span>' for i,ch in enumerate("LOADING"))+'</p>',"p{font-weight:700;font-size:28px;letter-spacing:.3em}p span{display:inline-block;animation:w 1.4s ease-in-out infinite;animation-delay:calc(var(--i)*.1s)}@keyframes w{0%,60%,100%{transform:none;opacity:.35}30%{transform:translateY(-10px);opacity:1}}"),
("conic-spinner","Gradient Ring","A ring of fading conic gradient spinning smoothly, a modern take on the spinner.",
 '<div class="l"></div>',".l{width:64px;height:64px;border-radius:50%;background:conic-gradient(from 0deg,transparent,#0a84ff);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));mask:radial-gradient(farthest-side,transparent calc(100% - 6px),#000 calc(100% - 5px));animation:r 1s linear infinite}@keyframes r{to{transform:rotate(1turn)}}"),
]
for slug,name,summary,html,style,*rest in LOAD:
    fx(slug,name,"Loaders",summary,["css","loader","ui"],LP,css(html,style,*rest))
