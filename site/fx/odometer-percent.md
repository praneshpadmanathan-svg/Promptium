# Odometer Percent (Loaders)

> Serif digits roll like a mechanical odometer from 0 to 100 percent, the tens wheel turning only as the units pass nine, above a hairline that fills.

Source: https://promptium-jet.vercel.app/fx/odometer-percent.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#odometer-percent · Library: https://promptium-jet.vercel.app

Tags: loader, counter, odometer, typography

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `RUN`: time to reach 100% in ms
- `max(0,u-9)`: the carry that turns the next wheel
- `76px`: digit size

## Code

```html
<div class="w"><div class="od"><span class="dg h" id="d2"><span class="s"><i>0</i><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>0</i></span></span><span class="dg" id="d1"><span class="s"><i>0</i><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>0</i></span></span><span class="dg" id="d0"><span class="s"><i>0</i><i>1</i><i>2</i><i>3</i><i>4</i><i>5</i><i>6</i><i>7</i><i>8</i><i>9</i><i>0</i></span></span><span class="pc">%</span></div><i class="hl"><b id="hb"></b></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.od{display:flex;align-items:flex-start;font:300 76px/1 Georgia,serif;color:#efe6d4}.dg{display:block;height:1em;overflow:hidden;-webkit-mask:linear-gradient(#0000,#000 22%,#000 78%,#0000);mask:linear-gradient(#0000,#000 22%,#000 78%,#0000)}.dg.h{transition:width .4s;width:0}.dg.h.on{width:.62em}.s{display:block;will-change:transform}.s i{display:block;height:1em;font-style:normal;text-align:center;width:.62em}.pc{font-size:.4em;margin:.2em 0 0 .1em;color:#c9a96e}.hl{display:block;position:relative;margin-top:22px;height:1px;background:#ffffff22}.hl b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const S=[0,1,2].map(i=>document.querySelector('#d'+i+' .s')),d2=document.getElementById('d2'),hb=document.getElementById('hb'),RUN=3600,T=RUN+1600,ez=v=>1-Math.pow(1-v,2.2);
(function l(t){const p=t%T,v=p<RUN?ez(p/RUN)*100:p<RUN+1000?100:100*(1-(p-RUN-1000)/600),u=v%10,te=Math.floor(v/10)%10+Math.max(0,u-9),hu=Math.floor(v/100)+Math.max(0,v%100-99);
 S[0].style.transform=`translateY(${-u}em)`;S[1].style.transform=`translateY(${-te}em)`;S[2].style.transform=`translateY(${-hu}em)`;d2.classList.toggle('on',v>99);hb.style.transform=`scaleX(${(v/100).toFixed(4)})`;requestAnimationFrame(l)})(0);
</script>
```
