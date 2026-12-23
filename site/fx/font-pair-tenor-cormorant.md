# Tenor Gallery (Fonts)

> Wide-spaced Tenor Sans capitals as the title, with an italic Garamond gallery note, and hairlines that draw in and out.

Source: https://promptium-jet.vercel.app/fx/font-pair-tenor-cormorant.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-pair-tenor-cormorant · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, pairing, specimen, rules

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
- `ambient`: hairlines drawing and retracting

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Tenor+Sans&family=Cormorant+Garamond:ital,wght@1,400&display=swap" rel="stylesheet">
<main class="sp B"><header><span>Tenor Sans</span><span>Specimen &middot; Cormorant Garamond</span></header><div class="mid"><small>Exhibition</small><h1>FORM AND SHADOW</h1><i class="rule"></i><p>A humanist sans in wide-spaced capitals for titles, with an italic serif for the gallery notes.</p></div><footer><span class="set">ABCDEFGHIJKLM abcdefghijklm 0123456789 &amp;</span><span>Display &middot; Tenor Sans<br>Text &middot; Cormorant Garamond</span></footer></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#e9e5de;--fg:#1c1c1c;--acc:#6f6a60;--mute:#77726a;--df:'Tenor Sans',sans-serif;--bf:'Cormorant Garamond',serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
.sp>*,.col>*{position:relative;z-index:1}
header,footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute);border-bottom:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding-bottom:1.6vmin}
footer{border:0;border-top:1px solid color-mix(in srgb,var(--acc) 35%,transparent);padding:1.6vmin 0 0;letter-spacing:.1em;text-transform:none}
footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.2vmin;letter-spacing:.04em;color:var(--fg);opacity:.7}
.g{font:400 30vmin/.9 var(--df);color:var(--acc)}
h1{margin:0;font:400 8vmin/1.04 var(--df);letter-spacing:-.005em}
h1 em{color:var(--acc)}
p{margin:2.4vmin 0 0;max-width:44ch;font:400 2.1vmin/1.65 var(--bf);opacity:.78}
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
.sp header,.sp footer{border-color:transparent;position:relative}
.sp header::after,.sp footer::before{content:'';position:absolute;left:0;right:0;height:1px;background:var(--acc);transform-origin:left;animation:am 7s cubic-bezier(.77,0,.18,1) infinite}
.sp header::after{bottom:0}.sp footer::before{top:0;transform-origin:right;animation-delay:.3s}
@keyframes am{0%{transform:scaleX(0)}30%,75%{transform:scaleX(1)}100%{transform:scaleX(0);transform-origin:right}}
.B h1{font-size:7.4vmin;letter-spacing:.2em;padding-left:.2em}p{font-style:italic;font-size:2.8vmin}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
