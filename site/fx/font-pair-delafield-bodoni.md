# Signature Bodoni (Fonts)

> Bodoni Moda capitals signed across with a loose Mrs Saint Delafield script that writes itself in gold, a classic luxury lock-up.

Source: https://promptium-jet.vercel.app/fx/font-pair-delafield-bodoni.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-pair-delafield-bodoni · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, pairing, specimen, float

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: the Google Fonts import (all families here are OFL)
- `--bg / --fg / --acc / --mute`: palette variables on .sp
- `font-family`: display face on h1 and .g, text face on p and labels
- `ambient`: headline and glyph floating gently
- `.sig`: the script signature and its rotation

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@0,500;1,400&family=Jost:wght@300&family=Mrs+Saint+Delafield&display=swap" rel="stylesheet">
<main class="sp B"><header><span>Bodoni Moda</span><span>Specimen &middot; Jost</span></header><div class="mid"><small>Limited edition</small><h1>NOCTURNE</h1><span class="sig">Signature</span><i class="rule"></i><p>Didone capitals signed with a loose, handwritten script, a lock-up for limited editions.</p></div><footer><span class="set">ABCDEFGHIJKLM abcdefghijklm 0123456789 &amp;</span><span>Display &middot; Bodoni Moda<br>Text &middot; Jost</span></footer></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#0b0b0b;--fg:#f3ede2;--acc:#c9a96e;--mute:#8f877a;--df:'Bodoni Moda',serif;--bf:'Jost',sans-serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
.sp>*,.col>*{position:relative;z-index:1}
header,footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute);border-bottom:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding-bottom:1.6vmin}
footer{border:0;border-top:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding:1.6vmin 0 0;letter-spacing:.1em;text-transform:none}
footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.2vmin;letter-spacing:.04em;color:var(--fg);opacity:.7}
.g{font:500 30vmin/.9 var(--df);color:var(--acc)}
h1{margin:0;font:500 8vmin/1.04 var(--df);letter-spacing:-.005em}
h1 em{color:var(--acc)}
p{margin:2.4vmin 0 0;max-width:44ch;font:300 2.1vmin/1.65 var(--bf);opacity:.78}
.mid,section{animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.A .mid{display:grid;grid-template-columns:auto 1fr;gap:6vmin;align-items:center}
.B .mid{display:grid;justify-items:center;align-content:center;text-align:center;gap:2.6vmin}
.B small{font:400 1.6vmin var(--bf);letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:var(--acc)}
.B h1{font-size:11vmin}
.B p{margin:0}
.B .rule{display:block;width:12vmin;height:1px;background:var(--acc)}
.C{grid-template-columns:40% 1fr;grid-template-rows:1fr;padding:0;gap:0}
.pan{display:grid;place-items:center;background:var(--acc);position:relative;overflow:hidden}
.pan .g{color:var(--bg);font-size:34vmin}
.pan .cap{position:absolute;left:3vmin;bottom:3vmin;font:400 1.4vmin var(--bf);letter-spacing:.3em;text-transform:uppercase;color:var(--bg);opacity:.8}
.col{display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;padding:6vmin;min-width:0}
.col section{align-self:center}
.C h1{font-size:7.4vmin}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
h1{animation:am 8s ease-in-out infinite}.g{animation:am2 12s ease-in-out infinite}
@keyframes am{50%{transform:translateY(-1.2vmin);letter-spacing:.02em}}
@keyframes am2{50%{transform:translateY(-1.6vmin) rotate(-2deg)}}
.B h1{font-size:12vmin;letter-spacing:.1em;padding-left:.1em}.B .mid{position:relative}
.sig{display:block;margin:-9vmin 0 -2vmin 18vmin;font:400 12vmin/1 'Mrs Saint Delafield',cursive;color:var(--acc);transform:rotate(-8deg);-webkit-mask:linear-gradient(90deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;mask:linear-gradient(90deg,#000 45%,#0000 55%) 0 0/260% 100% no-repeat;animation:sg 7s cubic-bezier(.6,0,.3,1) infinite}
@keyframes sg{0%,10%{-webkit-mask-position:100% 0;mask-position:100% 0}45%,85%{-webkit-mask-position:0 0;mask-position:0 0;opacity:1}100%{-webkit-mask-position:0 0;mask-position:0 0;opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
