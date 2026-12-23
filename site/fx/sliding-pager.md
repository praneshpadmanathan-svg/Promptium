# Sliding Pager (Buttons & Hover)

> Numbered pagination where a dark disc springs from page to page behind the numbers.

Source: https://promptium-jet.vercel.app/fx/sliding-pager.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sliding-pager · Library: https://promptium-jet.vercel.app

Tags: css, pagination, navigation, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `40px`: button size; also used in the translateX step
- `cubic-bezier(.3,1.3,.5,1)`: spring of the disc
- `#1d1d1f`: disc color

## Code

```html
<nav class="pgn" aria-label="Pages"><button class="ar" aria-label="Previous">&lsaquo;</button><div class="nums"><i></i><button>1</button><button>2</button><button>3</button><button>4</button><button>5</button></div><button class="ar" aria-label="Next">&rsaquo;</button></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pgn{display:flex;align-items:center;gap:4px;padding:6px;border-radius:999px;background:#fff;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f}
.pgn button{all:unset;cursor:pointer;position:relative;z-index:1;width:40px;height:40px;display:grid;place-items:center;border-radius:50%;font-size:15px;font-weight:500;color:#1d1d1f;transition:color .3s,background .2s,transform .15s}
.pgn button:active{transform:scale(.92)}.pgn .ar{font-size:24px;color:#86868b}.pgn .ar:hover{background:#f2f2f7;color:#1d1d1f}
.nums{position:relative;display:flex}.nums i{position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:#1d1d1f;transition:transform .5s cubic-bezier(.3,1.3,.5,1)}
.nums button.on{color:#fff}.nums button:not(.on):hover{background:#f2f2f7}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const bs=[...document.querySelectorAll('.nums button')],ind=document.querySelector('.nums i'),ar=document.querySelectorAll('.ar');let k=0;
function go(i){k=(i+bs.length)%bs.length;ind.style.transform=`translateX(${k*40}px)`;bs.forEach((b,j)=>{b.classList.toggle('on',j===k);b.setAttribute('aria-current',j===k?'page':'false')})}
bs.forEach((b,i)=>b.addEventListener('click',()=>go(i)));ar[0].addEventListener('click',()=>go(k-1));ar[1].addEventListener('click',()=>go(k+1));go(0);
const it=setInterval(()=>go(k+1),1200);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
