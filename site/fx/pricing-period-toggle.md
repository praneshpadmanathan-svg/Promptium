# Pricing Period Toggle (Buttons & Hover)

> A monthly or yearly switch with a sliding pill and a savings badge, where each plan's price rolls digit by digit to its new value.

Source: https://promptium-jet.vercel.app/fx/pricing-period-toggle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pricing-period-toggle · Library: https://promptium-jet.vercel.app

Tags: pricing, toggle, digits, ui, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PLANS`: plan names with monthly and yearly prices
- `44px`: digit height (keep .pr, .dg b and the JS equal)
- `cubic-bezier(.3,1.3,.5,1)`: the pill's spring

## Code

```html
<div class="pp"><div class="sw"><i></i><button class="on">Monthly</button><button>Yearly <em>&minus;20%</em></button></div><div class="pl"><div class="cd" data-m="12" data-y="10"><small>Starter</small><p><sup>$</sup><span class="pr"></span><sub>/mo</sub></p><u>Billed monthly</u></div><div class="cd ft" data-m="29" data-y="24"><small>Team</small><p><sup>$</sup><span class="pr"></span><sub>/mo</sub></p><u>Billed monthly</u></div><div class="cd" data-m="79" data-y="63"><small>Scale</small><p><sup>$</sup><span class="pr"></span><sub>/mo</sub></p><u>Billed monthly</u></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pp{display:grid;justify-items:center;gap:26px}.sw{position:relative;display:flex;padding:4px;border-radius:99px;background:#14141f;box-shadow:inset 0 0 0 1px #ffffff14}.sw button{position:relative;z-index:1;border:0;background:none;color:#8a8aa0;font:600 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;padding:10px 18px;cursor:pointer;transition:color .3s;display:flex;gap:8px;align-items:center}.sw button.on{color:#0b0b12}.sw em{font-style:normal;font-size:11px;padding:2px 7px;border-radius:99px;background:#4ade8026;color:#4ade80;transition:.3s}.sw button.on em{background:#16a34a;color:#fff}.sw i{position:absolute;top:4px;bottom:4px;left:4px;border-radius:99px;background:#ededf2;transition:transform .45s cubic-bezier(.3,1.3,.5,1),width .45s cubic-bezier(.3,1.3,.5,1)}.pl{display:flex;gap:12px}.cd{width:min(27vw,150px);padding:18px;border-radius:16px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;gap:6px}.cd.ft{background:linear-gradient(160deg,#1e1b4b,#0e0e17);box-shadow:inset 0 0 0 1px #818cf866}.cd small{font-size:13px;color:#a5b4fc;font-weight:600}.cd p{margin:0;display:flex;align-items:flex-start;font-weight:700;letter-spacing:-.04em}.cd sup{font-size:18px;margin-top:6px}.cd sub{align-self:flex-end;font-size:12px;color:#8a8aa0;font-weight:500;letter-spacing:0;margin-bottom:8px}.pr{display:flex;height:44px;overflow:hidden;font-size:42px;line-height:44px}.dg{display:flex;flex-direction:column;transition:transform .7s cubic-bezier(.2,.9,.2,1)}.dg b{height:44px;font-weight:700}.cd u{text-decoration:none;font-size:11px;color:#6b6b80}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sw=document.querySelector('.sw'),pill=sw.querySelector('i'),B=[...sw.querySelectorAll('button')],C=[...document.querySelectorAll('.cd')];let yr=false;
C.forEach(c=>{const pr=c.querySelector('.pr');pr.innerHTML=[0,1].map(()=>'<span class="dg">'+Array.from({length:10},(_,i)=>`<b>${i}</b>`).join('')+'</span>').join('')});
function show(){B.forEach((b,i)=>b.classList.toggle('on',i===(yr?1:0)));const b=B[yr?1:0];pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-4}px)`;
 C.forEach((c,ci)=>{const v=String(yr?c.dataset.y:c.dataset.m).padStart(2,'0');[...c.querySelectorAll('.dg')].forEach((g,i)=>{g.style.transitionDelay=(ci*.06+i*.05)+'s';g.style.transform=`translateY(${-v[i]*44}px)`});c.querySelector('u').textContent=yr?'Billed yearly':'Billed monthly'})}
B.forEach((b,i)=>b.addEventListener('click',()=>{clearInterval(it);yr=i===1;show()}));show();const it=RM?0:setInterval(()=>{yr=!yr;show()},2400);addEventListener('resize',show);
</script>
```
