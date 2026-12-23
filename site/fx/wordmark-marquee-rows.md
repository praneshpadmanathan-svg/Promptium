# Wordmark Marquee Rows (Scroll)

> Three rows of placeholder customer wordmarks drift in alternating directions with soft fade masks, speeding up and skewing slightly with scroll velocity.

Source: https://promptium-jet.vercel.app/fx/wordmark-marquee-rows.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#wordmark-marquee-rows · Library: https://promptium-jet.vercel.app

Tags: scroll, marquee, logos, velocity, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `WM`: the made-up wordmarks (replace with your customers)
- `.6 + |v|*.5`: base speed and scroll-velocity boost
- `mask gradient`: edge fade width

## Code

```html
<header class="hd"><small>Trusted by teams</small><h1>Loved by builders</h1><span>Scroll &darr;</span></header><section class="mq"><div class="rw" data-d="1"><div class="tr"><span class="w0">Halcyo</span><span class="w1">Brixa</span><span class="w2">Quorra</span><span class="w3">Lumen&Co</span><span class="w0">Ferrovia</span><span class="w1">Orbitly</span><span class="w2">Kestrel Labs</span><span class="w3">Nimbusly</span><span class="w0">Voxa</span><span class="w1">Parallel</span><span class="w2">Tessel</span><span class="w3">Arcwise</span><span class="w0">Halcyo</span><span class="w1">Brixa</span><span class="w2">Quorra</span><span class="w3">Lumen&Co</span><span class="w0">Ferrovia</span><span class="w1">Orbitly</span><span class="w2">Kestrel Labs</span><span class="w3">Nimbusly</span><span class="w0">Voxa</span><span class="w1">Parallel</span><span class="w2">Tessel</span><span class="w3">Arcwise</span></div></div><div class="rw" data-d="-1"><div class="tr"><span class="w1">Halcyo</span><span class="w2">Brixa</span><span class="w3">Quorra</span><span class="w0">Lumen&Co</span><span class="w1">Ferrovia</span><span class="w2">Orbitly</span><span class="w3">Kestrel Labs</span><span class="w0">Nimbusly</span><span class="w1">Voxa</span><span class="w2">Parallel</span><span class="w3">Tessel</span><span class="w0">Arcwise</span><span class="w1">Halcyo</span><span class="w2">Brixa</span><span class="w3">Quorra</span><span class="w0">Lumen&Co</span><span class="w1">Ferrovia</span><span class="w2">Orbitly</span><span class="w3">Kestrel Labs</span><span class="w0">Nimbusly</span><span class="w1">Voxa</span><span class="w2">Parallel</span><span class="w3">Tessel</span><span class="w0">Arcwise</span></div></div><div class="rw" data-d="1"><div class="tr"><span class="w2">Halcyo</span><span class="w3">Brixa</span><span class="w0">Quorra</span><span class="w1">Lumen&Co</span><span class="w2">Ferrovia</span><span class="w3">Orbitly</span><span class="w0">Kestrel Labs</span><span class="w1">Nimbusly</span><span class="w2">Voxa</span><span class="w3">Parallel</span><span class="w0">Tessel</span><span class="w1">Arcwise</span><span class="w2">Halcyo</span><span class="w3">Brixa</span><span class="w0">Quorra</span><span class="w1">Lumen&Co</span><span class="w2">Ferrovia</span><span class="w3">Orbitly</span><span class="w0">Kestrel Labs</span><span class="w1">Nimbusly</span><span class="w2">Voxa</span><span class="w3">Parallel</span><span class="w0">Tessel</span><span class="w1">Arcwise</span></div></div></section><footer class="ft">Join them.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.mq{padding:10vh 0;display:grid;gap:3vh;-webkit-mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent);mask:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)}.rw{overflow:hidden}.tr{display:flex;gap:6vw;width:max-content;will-change:transform}.tr span{font-size:clamp(22px,5vmin,40px);color:#5f5f75;white-space:nowrap;letter-spacing:-.03em;transition:color .3s}.tr span:hover{color:#ededf2}.w0{font-weight:800}.w1{font-weight:300;font-style:italic;font-family:Georgia,serif}.w2{font-weight:600;letter-spacing:.12em!important;text-transform:uppercase;font-size:clamp(16px,3.4vmin,28px)!important}.w3{font-weight:500;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const R=[...document.querySelectorAll('.rw')].map(r=>({t:r.firstElementChild,d:+r.dataset.d,o:0}));let ly=scrollY,v=0,lt=0;
(function l(t){const dt=Math.min(50,t-lt)/16.7;lt=t;const dy=scrollY-ly;ly=scrollY;v+=(dy-v)*.1;R.forEach(r=>{const half=r.t.scrollWidth/2;r.o-=r.d*(RM?0:(.6+Math.abs(v)*.5))*dt;if(r.o<-half)r.o+=half;if(r.o>0)r.o-=half;
 r.t.style.transform=`translateX(${r.o.toFixed(1)}px) skewX(${RM?0:(-v*r.d*.4).toFixed(2)}deg)`});requestAnimationFrame(l)})(0);let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
