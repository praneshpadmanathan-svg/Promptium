# Shuffling Testimonial Deck (Cards)

> Testimonials on a deck of paper-toned cards: the top card slides off to the side, tucks behind the pile and the rest step forward, with a serif quote, a star rating and a dot index that keeps pace.

Source: https://promptium-jet.vercel.app/fx/card-testimonial-shuffle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-testimonial-shuffle · Library: https://promptium-jet.vercel.app

Tags: cards, testimonials, deck, carousel, shuffle

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `QUO`: quote, name, role and accent colour of each card
- `shuffle (.95s)`: duration of the slide-out and tuck
- `depth step (12px, 4%)`: offset and shrink of each card behind
- `auto-advance (3.6s)`: demo cadence before you interact
- `arrow keys`: previous and next

## Code

```html
<div class="col"><div class="dk" id="dk" role="region" aria-roledescription="carousel" aria-label="Client testimonials"><figure class="qc" style="--a:#c9a27e" aria-label="1 of 4"><span class="st" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>The new identity did something rare: it made a forty-year-old company feel like it had only just started.</blockquote><figcaption class="who"><i>HE</i><span><b>Hana Ellery</b><small>Head of Brand, a furniture maker</small></span></figcaption></figure><figure class="qc" style="--a:#8fb5a8" aria-label="2 of 4"><span class="st" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>They treated our launch like a film premiere. Every frame had a reason to be there.</blockquote><figcaption class="who"><i>JP</i><span><b>Jonas Petrov</b><small>Founder, an audio hardware studio</small></span></figcaption></figure><figure class="qc" style="--a:#a6a0d6" aria-label="3 of 4"><span class="st" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>Clear thinking, calm delivery and not a single missed date across nine months.</blockquote><figcaption class="who"><i>PR</i><span><b>Priya Raman</b><small>VP Product, a travel platform</small></span></figcaption></figure><figure class="qc" style="--a:#d69a9a" aria-label="4 of 4"><span class="st" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span><blockquote>Our sign-ups doubled in a month, and the site still feels quiet and confident.</blockquote><figcaption class="who"><i>MR</i><span><b>Mateo Ruiz</b><small>COO, a learning nonprofit</small></span></figcaption></figure></div><div class="ct"><button id="pv" aria-label="Previous testimonial">&#8592;</button><div class="dots" id="dots" aria-hidden="true"></div><button id="nx" aria-label="Next testimonial">&#8594;</button></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#0b0c10;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}.dk{position:relative;width:min(90vw,520px);height:min(70vh,300px)}.qc{position:absolute;inset:0;border-radius:22px;padding:clamp(14px,3.6vmin,30px);background:#f5f1ea;color:#1d1b18;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 1px 0 #fff inset,0 30px 60px -30px #000c;transition:transform .7s cubic-bezier(.16,1,.3,1),opacity .5s;transform-origin:50% 100%}.qc .st{color:var(--a);letter-spacing:3px;font-size:13px}.qc blockquote{margin:0;font:400 clamp(15px,3.4vmin,24px)/1.32 Georgia,'Times New Roman',serif;letter-spacing:-.01em;overflow:hidden}.qc blockquote::before{content:'\201C';display:block;font-size:2.2em;line-height:.6;color:var(--a);margin-bottom:6px}.who{display:flex;align-items:center;gap:12px}.who i{flex:none;width:clamp(28px,6vmin,40px);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 30% 30%,#fff8,transparent 55%),var(--a);display:grid;place-items:center;font:600 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;font-style:normal;color:#1d1b18}.who b{display:block;font-size:clamp(12px,2vmin,14px)}.who small{display:block;font-size:clamp(10px,1.7vmin,12px);color:#6b665d}.ct{display:flex;justify-content:space-between;align-items:center;width:min(90vw,520px);margin-top:clamp(14px,3vh,26px)}.ct button{width:40px;height:40px;border-radius:50%;border:1px solid #ffffff30;background:#ffffff08;color:#eee;transition:background .3s}.ct button:hover{background:#ffffff1a}.dots{display:flex;gap:6px}.dots i{width:6px;height:6px;border-radius:99px;background:#ffffff40;transition:width .5s cubic-bezier(.16,1,.3,1),background .5s}.dots i.on{width:22px;background:#f5f1ea}.col{display:flex;flex-direction:column;align-items:center}@media (max-height:300px){.qc .st{display:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
function loop(fn){let last=performance.now();(function f(n){const dt=Math.min(.05,(n-last)/1000);last=n;if(!document.hidden)fn(dt,n);requestAnimationFrame(f)})(last)}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const ease=k=>1-Math.pow(1-k,4);function tween(dur,f){return new Promise(r=>{if(RM||!dur){f(1);r();return}const t0=performance.now();let done=false;(function st(n){if(done)return;const k=Math.min(1,(n-t0)/dur);f(ease(k));if(k<1)requestAnimationFrame(st);else{done=true;r()}})(t0);setTimeout(()=>{if(!done){done=true;f(1);r()}},dur+200)})}
const Q=$$('.qc'),N=Q.length;let order=Q.map((_,i)=>i),busy=false;$('#dots').innerHTML=Q.map(()=>'<i></i>').join('');const DT=$$('#dots i');
const pos=p=>`translateY(${-p*12}px) scale(${1-p*.04})`;
function layout(){order.forEach((ci,p)=>{const q=Q[ci];q.style.zIndex=N-p;q.style.transform=pos(p);q.style.opacity=p>2?0:1;q.setAttribute('aria-hidden',p!==0)});DT.forEach((d,i)=>d.classList.toggle('on',i===order[0]))}
function next(){if(busy)return;busy=true;const top=Q[order[0]];order.push(order.shift());
 if(RM){layout();busy=false;return}
 top.animate([{transform:pos(0),zIndex:N},{transform:'translate(-78%,-6%) rotate(-8deg)',zIndex:N,offset:.45},{transform:'translate(-60%,-10%) rotate(-6deg)',zIndex:0,offset:.5},{transform:pos(N-1),zIndex:0}],{duration:950,easing:'cubic-bezier(.65,0,.35,1)'});
 setTimeout(layout,0);setTimeout(()=>busy=false,950)}
function prev(){if(busy)return;busy=true;const ci=order.pop();order.unshift(ci);const c=Q[ci];
 if(RM){layout();busy=false;return}
 c.animate([{transform:pos(N-1),zIndex:0},{transform:'translate(60%,-10%) rotate(6deg)',zIndex:0,offset:.5},{transform:'translate(70%,-6%) rotate(7deg)',zIndex:N+1,offset:.55},{transform:pos(0),zIndex:N+1}],{duration:950,easing:'cubic-bezier(.65,0,.35,1)'});
 setTimeout(layout,0);setTimeout(()=>busy=false,950)}
layout();$('#nx').onclick=next;$('#pv').onclick=prev;addEventListener('keydown',e=>{if(e.key==='ArrowRight')next();if(e.key==='ArrowLeft')prev()});
demo(next,3600);
</script>
```
