# Blind Emboss (Text)

> Ivory lettering raised out of cotton paper in the same color, only visible through the soft highlights and shadows of a light circling above it.

Source: https://promptium-jet.vercel.app/fx/blind-emboss.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blind-emboss · Library: https://promptium-jet.vercel.app

Tags: text, emboss, paper, js, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text color`: keep it within a shade of the paper
- `k`: height of the emboss
- `t/2600`: speed of the circling light

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Italiana&family=Jost:wght@400&display=swap" rel="stylesheet">

<svg class="tex" aria-hidden="true"><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .34 0 0 0 .09 0"/></filter><rect width="100%" height="100%" filter="url(#pp)"/></svg><div class="cd" id="cd"><h1>Maison</h1><p>Cotton paper &middot; Pressed by hand</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#efe8dc;color:#eee7da;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tex{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:2}
body{background:radial-gradient(circle at var(--lx,30%) var(--ly,30%),#fbf8f2,#ece5d8 70%)}
.cd{text-align:center}
h1{margin:0;font:400 22vmin/1 'Italiana',serif;letter-spacing:.06em;padding-left:.06em;color:#eee7da}
p{margin:2vmin 0 0;font:400 1.8vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#e9e1d3}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const E=[...document.querySelectorAll('h1,p')],B=document.body.style;
function set(a){const c=Math.cos(a),s=Math.sin(a);B.setProperty('--lx',(50+c*40).toFixed(1)+'%');B.setProperty('--ly',(50+s*40).toFixed(1)+'%');
 E.forEach(e=>{const k=e.tagName==='H1'?2.2:.9;e.style.textShadow=`${(c*k).toFixed(2)}px ${(s*k).toFixed(2)}px ${k*.6}px #ffffff,${(-c*k*1.6).toFixed(2)}px ${(-s*k*1.6).toFixed(2)}px ${k*1.6}px #6b5a3f40`})}
set(-2.2);if(!RM)(function f(t){set(-2.2+t/2600);requestAnimationFrame(f)})(0);
</script>
```
