# Inscription Cinzel (Fonts)

> Cinzel inscription capitals with an italic Garamond note on midnight navy, while fine gold motes rise slowly through the card.

Source: https://promptium-jet.vercel.app/fx/font-pair-cinzel-cormorant.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-pair-cinzel-cormorant · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, pairing, specimen, dust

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
- `ambient`: gold motes rising (count and speed in .du)

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400&family=Cormorant+Garamond:ital,wght@1,400&display=swap" rel="stylesheet">
<main class="sp B"><header><span>Cinzel</span><span>Specimen &middot; Cormorant Garamond</span></header><div class="mid"><small>By invitation</small><h1>The Winter Gala</h1><i class="rule"></i><p>Roman inscriptional capitals over an italic Garamond, the language of engraved invitations and grand halls.</p></div><footer><span class="set">ABCDEFGHIJKLM abcdefghijklm 0123456789 &amp;</span><span>Display &middot; Cinzel<br>Text &middot; Cormorant Garamond</span></footer><div class="du"><i style="left:29.9%;--s:4.9px;--t:7.2s;--d:-0.1s;--x:-5.2vmin"></i><i style="left:84.3%;--s:4.9px;--t:11.4s;--d:-4.9s;--x:-1.7vmin"></i><i style="left:91.4%;--s:4.8px;--t:11.1s;--d:-11.0s;--x:-2.7vmin"></i><i style="left:97.5%;--s:4.4px;--t:7.0s;--d:-11.7s;--x:-1.2vmin"></i><i style="left:30.1%;--s:3.1px;--t:7.3s;--d:-0.2s;--x:-6.5vmin"></i><i style="left:61.8%;--s:3.0px;--t:12.2s;--d:-7.5s;--x:5.9vmin"></i><i style="left:85.5%;--s:2.2px;--t:8.9s;--d:-9.8s;--x:-5.9vmin"></i><i style="left:62.0%;--s:4.4px;--t:7.6s;--d:-10.4s;--x:-6.5vmin"></i><i style="left:56.9%;--s:4.4px;--t:7.1s;--d:-11.9s;--x:2.2vmin"></i><i style="left:70.2%;--s:2.6px;--t:10.4s;--d:-7.8s;--x:0.8vmin"></i><i style="left:4.8%;--s:3.9px;--t:7.3s;--d:-9.7s;--x:1.2vmin"></i><i style="left:30.1%;--s:4.6px;--t:8.3s;--d:-6.4s;--x:-4.5vmin"></i><i style="left:85.3%;--s:3.4px;--t:9.2s;--d:-11.2s;--x:5.0vmin"></i><i style="left:74.5%;--s:2.5px;--t:10.9s;--d:-11.9s;--x:-6.1vmin"></i><i style="left:25.8%;--s:3.1px;--t:9.4s;--d:-5.0s;--x:-6.1vmin"></i><i style="left:23.5%;--s:4.9px;--t:12.2s;--d:-11.9s;--x:6.2vmin"></i><i style="left:23.8%;--s:5.0px;--t:7.7s;--d:-1.3s;--x:-1.1vmin"></i><i style="left:13.8%;--s:2.1px;--t:10.3s;--d:-0.4s;--x:-5.2vmin"></i><i style="left:21.6%;--s:2.3px;--t:8.5s;--d:-0.9s;--x:-5.8vmin"></i><i style="left:52.0%;--s:4.1px;--t:7.1s;--d:-3.1s;--x:-0.2vmin"></i><i style="left:39.6%;--s:3.4px;--t:12.4s;--d:-4.0s;--x:5.4vmin"></i><i style="left:34.4%;--s:2.1px;--t:11.4s;--d:-4.5s;--x:2.1vmin"></i></div></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#0e1626;--fg:#ecdfc4;--acc:#c9a45c;--mute:#a59a86;--df:'Cinzel',serif;--bf:'Cormorant Garamond',serif}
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
.du{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.du i{position:absolute;bottom:-2vmin;width:var(--s);height:var(--s);border-radius:50%;background:var(--acc);box-shadow:0 0 6px var(--acc);opacity:0;animation:am var(--t) linear infinite var(--d)}
@keyframes am{0%{transform:translate(0,0);opacity:0}15%{opacity:.8}100%{transform:translate(var(--x),-100vh);opacity:0}}
p{font-style:italic;font-size:2.8vmin}.B h1{font-size:9vmin;letter-spacing:.08em}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
