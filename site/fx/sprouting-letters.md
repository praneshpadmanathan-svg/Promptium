# Sprouting Letters (Text)

> Green stems push up out of the tops of each capital, unfurl a pair of leaves and open a small flower, holding for a moment before wilting back down to start again.

Source: https://promptium-jet.vercel.app/fx/sprouting-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#sprouting-letters · Library: https://promptium-jet.vercel.app

Tags: text, css, botanical, growth, playful

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SPR`: letter, flower colour and stem height for each capital
- `.14s`: stagger between letters
- `7s`: grow, hold and wilt cycle

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Karla:wght@500&display=swap" rel="stylesheet">

<div class="w"><h1><span class="l" style="--i:0;--h:1.3;--c:#e2553f">G<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span><span class="l" style="--i:1;--h:1.0;--c:#f7c948">A<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span><span class="l" style="--i:2;--h:1.5;--c:#f2a6b8">R<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span><span class="l" style="--i:3;--h:1.1;--c:#fbfaf5">D<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span><span class="l" style="--i:4;--h:1.4;--c:#c86bd6">E<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span><span class="l" style="--i:5;--h:1.0;--c:#f7c948">N<i class="st"></i><b class="lf"></b><b class="lf r"></b><em class="fl"></em></span></h1><p>Seasonal planting &middot; est. in the potting shed</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f1e4;color:#2a3b26;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{text-align:center;padding-top:12vmin}
h1{margin:0;font:400 16vmin/1 'Young Serif',serif;color:#2a3b26;letter-spacing:.02em}
.l{position:relative;display:inline-block}
.st{position:absolute;left:50%;bottom:78%;width:.05em;height:calc(var(--h)*.45em);margin-left:-.025em;border-radius:.05em;background:#4f7a3a;transform-origin:50% 100%;transform:scaleY(0);animation:gr 7s cubic-bezier(.3,.7,.3,1) infinite;animation-delay:calc(var(--i)*.14s)}
.lf{position:absolute;left:50%;bottom:calc(78% + var(--h)*.18em);width:.2em;height:.1em;border-radius:0 100% 0 100%;background:#6b9a4a;transform-origin:0 100%;transform:scale(0) rotate(-20deg);animation:lf 7s ease-out infinite;animation-delay:calc(var(--i)*.14s + .35s)}
.lf.r{transform-origin:0 100%;margin-left:0;border-radius:100% 0 100% 0;animation-name:lr}
.fl{position:absolute;left:50%;bottom:calc(78% + var(--h)*.45em - .06em);width:.12em;height:.12em;margin-left:-.06em;border-radius:50%;background:#f3c03a;box-shadow:0 -.09em 0 .02em var(--c),.085em -.03em 0 .02em var(--c),.055em .07em 0 .02em var(--c),-.055em .07em 0 .02em var(--c),-.085em -.03em 0 .02em var(--c);transform:scale(0);animation:fl 7s cubic-bezier(.3,1.6,.5,1) infinite;animation-delay:calc(var(--i)*.14s + .6s)}
p{margin:4vmin 0 0;font:500 1.8vmin 'Karla',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58}
@keyframes gr{0%{transform:scaleY(0)}18%,78%{transform:scaleY(1)}90%,100%{transform:scaleY(0)}}
@keyframes lf{0%{transform:scale(0) rotate(-20deg)}14%,72%{transform:scale(1) rotate(-20deg)}84%,100%{transform:scale(0) rotate(-20deg)}}
@keyframes lr{0%{transform:scaleX(-1) scale(0) rotate(-20deg)}14%,72%{transform:scaleX(-1) scale(1) rotate(-20deg)}84%,100%{transform:scaleX(-1) scale(0) rotate(-20deg)}}
@keyframes fl{0%,4%{transform:scale(0)}16%,70%{transform:scale(1) rotate(30deg)}80%,100%{transform:scale(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
