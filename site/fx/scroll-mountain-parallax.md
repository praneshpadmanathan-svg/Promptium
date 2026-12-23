# Mountain Parallax Scroll (Scroll)

> Six ranges of blue mountains slide apart at different speeds as you scroll, the title sinking behind the nearer peaks before the page opens onto the valley below.

Source: https://promptium-jet.vercel.app/fx/scroll-mountain-parallax.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scroll-mountain-parallax · Library: https://promptium-jet.vercel.app

Tags: scroll, parallax, mountains, hero, svg

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `section heights`: scroll distance for each stage
- `progress()`: 0..1 progress through the pinned section
- `auto-scroll`: demo only; it stops on wheel, touch or key and can be deleted
- `speed per layer`: (5 - k) * 0.12 of the scroll distance
- `layer colours`: far to near
- `title depth`: which layers pass in front of the headline

## Code

```html
<section class="hero" id="hero"><i class="sun"></i><svg class="ml" style="--k:0" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#c7cfe0" d="M-20 720 L0 273 C38 273 38 280 75 280 C112 280 112 300 150 300 C188 300 188 301 225 301 C262 301 262 263 300 263 C338 263 338 276 375 276 C412 276 412 308 450 308 C488 308 488 271 525 271 C562 271 562 238 600 238 C638 238 638 213 675 213 C712 213 712 165 750 165 C788 165 788 185 825 185 C862 185 862 232 900 232 C938 232 938 243 975 243 C1012 243 1012 239 1050 239 C1088 239 1088 260 1125 260 C1162 260 1162 246 1200 246 L1220 720 Z"/></svg><svg class="ml" style="--k:1" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#9aa8c4" d="M-20 720 L0 305 C38 305 38 340 75 340 C112 340 112 311 150 311 C188 311 188 305 225 305 C262 305 262 287 300 287 C338 287 338 242 375 242 C412 242 412 247 450 247 C488 247 488 299 525 299 C562 299 562 328 600 328 C638 328 638 351 675 351 C712 351 712 369 750 369 C788 369 788 325 825 325 C862 325 862 339 900 339 C938 339 938 386 975 386 C1012 386 1012 380 1050 380 C1088 380 1088 358 1125 358 C1162 358 1162 320 1200 320 L1220 720 Z"/></svg><svg class="ml" style="--k:2" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#6f7fa3" d="M-20 720 L0 322 C38 322 38 356 75 356 C112 356 112 383 150 383 C188 383 188 370 225 370 C262 370 262 355 300 355 C338 355 338 376 375 376 C412 376 412 381 450 381 C488 381 488 426 525 426 C562 426 562 459 600 459 C638 459 638 445 675 445 C712 445 712 415 750 415 C788 415 788 406 825 406 C862 406 862 377 900 377 C938 377 938 375 975 375 C1012 375 1012 406 1050 406 C1088 406 1088 350 1125 350 C1162 350 1162 339 1200 339 L1220 720 Z"/></svg><div class="tt" id="tt"><h1>Above the Clouds</h1><p>A walking guide to the high ranges</p></div><svg class="ml" style="--k:3" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#4a587c" d="M-20 720 L0 424 C38 424 38 423 75 423 C112 423 112 471 150 471 C188 471 188 507 225 507 C262 507 262 507 300 507 C338 507 338 490 375 490 C412 490 412 490 450 490 C488 490 488 469 525 469 C562 469 562 488 600 488 C638 488 638 486 675 486 C712 486 712 443 750 443 C788 443 788 433 825 433 C862 433 862 416 900 416 C938 416 938 400 975 400 C1012 400 1012 434 1050 434 C1088 434 1088 480 1125 480 C1162 480 1162 457 1200 457 L1220 720 Z"/></svg><svg class="ml" style="--k:4" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#2b3552" d="M-20 720 L0 510 C38 510 38 512 75 512 C112 512 112 491 150 491 C188 491 188 500 225 500 C262 500 262 528 300 528 C338 528 338 548 375 548 C412 548 412 562 450 562 C488 562 488 575 525 575 C562 575 562 550 600 550 C638 550 638 537 675 537 C712 537 712 556 750 556 C788 556 788 559 825 559 C862 559 862 540 900 540 C938 540 938 528 975 528 C1012 528 1012 494 1050 494 C1088 494 1088 486 1125 486 C1162 486 1162 507 1200 507 L1220 720 Z"/></svg><svg class="ml" style="--k:5" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMax slice"><path fill="#161d30" d="M-20 720 L0 629 C38 629 38 621 75 621 C112 621 112 613 150 613 C188 613 188 606 225 606 C262 606 262 611 300 611 C338 611 338 610 375 610 C412 610 412 597 450 597 C488 597 488 574 525 574 C562 574 562 575 600 575 C638 575 638 578 675 578 C712 578 712 590 750 590 C788 590 788 620 825 620 C862 620 862 616 900 616 C938 616 938 610 975 610 C1012 610 1012 620 1050 620 C1088 620 1088 623 1125 623 C1162 623 1162 631 1200 631 L1220 720 Z"/></svg></section><section class="ct"><h2>Into the valley</h2><p>The path drops through larch and juniper, crossing the stream twice before the first farmhouse. Walk early and you will have the meadows to yourself, the light still low across the grass.</p><p>The path drops through larch and juniper, crossing the stream twice before the first farmhouse. Walk early and you will have the meadows to yourself, the light still low across the grass.</p><p>The path drops through larch and juniper, crossing the stream twice before the first farmhouse. Walk early and you will have the meadows to yourself, the light still low across the grass.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto!important}body{margin:0}body{background:#161d30;color:#e9ecf5;font-family:Georgia,serif}.hero{position:relative;height:150vh;overflow:hidden;background:linear-gradient(#f3c9a6,#e9b6a6 30%,#c7cfe0 60%)}.ml{position:absolute;left:-5%;bottom:0;width:110%;height:100vh;will-change:transform}.ml[style*='--k:0']{z-index:1}.ml[style*='--k:1']{z-index:2}.ml[style*='--k:2']{z-index:3}.ml[style*='--k:3']{z-index:5}.ml[style*='--k:4']{z-index:6}.ml[style*='--k:5']{z-index:7}.tt{position:absolute;left:0;right:0;top:28vh;z-index:4;text-align:center;will-change:transform}.tt h1{margin:0;font:400 13vmin/1 Georgia,serif;letter-spacing:-.02em;color:#fff7ee;text-shadow:0 4px 30px #0003}.tt p{margin:2vmin 0 0;font:500 1.6vmin system-ui;letter-spacing:.4em;text-transform:uppercase;color:#fff7eecc}.sun{position:absolute;left:62%;top:22vh;width:16vmin;height:16vmin;border-radius:50%;background:#fff1d6;box-shadow:0 0 80px #ffe3b8;z-index:0}.ct{position:relative;z-index:8;padding:14vh 10vw 30vh;background:#161d30;columns:2 260px;column-gap:6vw;font-size:2.2vmin;line-height:1.7;color:#c9d0e2}.ct h2{column-span:all;font:400 6vmin Georgia,serif;color:#fff;margin:0 0 4vh}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a,b)=>v<a?a:v>b?b:v;function progress(el){const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,r.height-innerHeight),0,1)}
const L=[...document.querySelectorAll('.ml')],tt=document.getElementById('tt'),sun=document.querySelector('.sun');
function upd(){const y=scrollY;L.forEach(l=>{const k=+l.style.getPropertyValue('--k');l.style.transform=`translateY(${(y*(5-k)*.12).toFixed(1)}px)`});tt.style.transform=`translateY(${(y*.45).toFixed(1)}px)`;tt.style.opacity=cl(1-y/(innerHeight*.9),0,1);sun.style.transform=`translateY(${(y*.7).toFixed(1)}px)`}
addEventListener('scroll',upd);upd();
let au=!RM;['wheel','touchstart','keydown','pointerdown'].forEach(e=>addEventListener(e,()=>au=false,{once:true}));let dir=1;(function as(){if(!au)return;scrollBy(0,dir*2);if(innerHeight+scrollY>=document.documentElement.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();
</script>
```
