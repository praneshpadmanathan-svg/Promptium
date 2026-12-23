# Brush Stroke Reveal (Text)

> A loaded terracotta brush sweeps a ragged, streaky stroke across cream paper and the headline is revealed on top of the wet paint, followed by a dry second swipe.

Source: https://promptium-jet.vercel.app/fx/brush-stroke-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#brush-stroke-reveal · Library: https://promptium-jet.vercel.app

Tags: text, svg, brush, reveal, art

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#d9734e / #3f6b5a`: paint colours of the two strokes
- `feTurbulence .006 .32`: bristle streak texture
- `scale="28"`: raggedness of the stroke edge
- `7s`: loop length

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Karla:wght@400&display=swap" rel="stylesheet">

<div class="w"><svg class="br" viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true"><defs><filter id="bf" x="-10%" y="-40%" width="120%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".006 .32" numOctaves="2" seed="4" result="s"/><feColorMatrix in="s" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.7 1.55" result="sa"/><feComposite in="SourceGraphic" in2="sa" operator="in" result="st"/><feTurbulence type="fractalNoise" baseFrequency=".025" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="st" in2="n" scale="28" xChannelSelector="R" yChannelSelector="G"/></filter></defs><path class="p1" pathLength="1" d="M40 165 C 260 120, 560 190, 960 130"/><path class="p2" pathLength="1" d="M120 250 C 380 228, 640 262, 880 236"/></svg><h1>Grown, not made.</h1><p>Studio for landscape &amp; slow design</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4ecdf;color:#1f1a14;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;display:grid;justify-items:center;gap:2vmin;padding:6vmin 4vmin}
.br{position:absolute;left:-8%;top:-14%;width:116%;height:128%;overflow:visible}
.br path{fill:none;stroke-linecap:round;filter:url(#bf);stroke-dasharray:1 1;stroke-dashoffset:1;animation:sw 7s cubic-bezier(.6,.05,.3,1) infinite}
.p1{stroke:#d9734e;stroke-width:150}.p2{stroke:#3f6b5a;stroke-width:34;opacity:.8;animation-delay:.55s!important}
h1{position:relative;margin:0;font:400 11vmin/1 'Young Serif',serif;letter-spacing:-.02em;color:#1f1a14;animation:tx 7s cubic-bezier(.6,.05,.3,1) infinite}
p{position:relative;margin:0;font:400 1.9vmin 'Karla',sans-serif;letter-spacing:.32em;text-transform:uppercase;color:#f4ecdf;animation:tx 7s cubic-bezier(.6,.05,.3,1) infinite .35s}
@keyframes sw{0%{stroke-dashoffset:1;opacity:1}22%,84%{stroke-dashoffset:0;opacity:1}96%,100%{stroke-dashoffset:0;opacity:0}}
@keyframes tx{0%,10%{clip-path:inset(0 100% 0 0);opacity:1}30%,84%{clip-path:inset(0 0 0 0);opacity:1}96%,100%{clip-path:inset(0 0 0 0);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
