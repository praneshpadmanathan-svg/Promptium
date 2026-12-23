# Pinyon Invitation (Fonts)

> A formal Pinyon Script name card with Cormorant Garamond details on soft ivory, as fine gold dust drifts upward.

Source: https://promptium-jet.vercel.app/fx/font-pair-pinyon-cormorant.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-pair-pinyon-cormorant · Library: https://promptium-jet.vercel.app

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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Cormorant+Garamond:wght@400&display=swap" rel="stylesheet">
<main class="sp B"><header><span>Pinyon Script</span><span>Specimen &middot; Cormorant Garamond</span></header><div class="mid"><small>Together with their families</small><h1>Elena &amp; Julien</h1><i class="rule"></i><p>A formal copperplate script for names, paired with a classical serif for the details of the day.</p></div><footer><span class="set">ABCDEFGHIJKLM abcdefghijklm 0123456789 &amp;</span><span>Display &middot; Pinyon Script<br>Text &middot; Cormorant Garamond</span></footer><div class="du"><i style="left:70.7%;--s:3.3px;--t:7.5s;--d:-9.8s;--x:4.1vmin"></i><i style="left:6.6%;--s:3.4px;--t:7.6s;--d:-0.8s;--x:-2.8vmin"></i><i style="left:62.8%;--s:3.1px;--t:9.9s;--d:-5.5s;--x:-3.1vmin"></i><i style="left:69.2%;--s:3.9px;--t:10.7s;--d:-2.3s;--x:1.4vmin"></i><i style="left:84.9%;--s:4.1px;--t:9.5s;--d:-7.6s;--x:6.6vmin"></i><i style="left:22.6%;--s:3.4px;--t:7.9s;--d:-9.2s;--x:-4.2vmin"></i><i style="left:11.7%;--s:4.3px;--t:12.3s;--d:-8.1s;--x:3.1vmin"></i><i style="left:61.1%;--s:3.6px;--t:9.3s;--d:-10.3s;--x:2.9vmin"></i><i style="left:14.8%;--s:2.9px;--t:11.5s;--d:-11.1s;--x:-2.3vmin"></i><i style="left:83.8%;--s:2.3px;--t:7.5s;--d:-8.2s;--x:-0.8vmin"></i><i style="left:59.8%;--s:3.3px;--t:10.3s;--d:-8.5s;--x:4.6vmin"></i><i style="left:35.3%;--s:4.4px;--t:7.9s;--d:-3.7s;--x:4.4vmin"></i><i style="left:89.4%;--s:4.6px;--t:11.1s;--d:-3.1s;--x:-0.1vmin"></i><i style="left:97.5%;--s:4.3px;--t:9.8s;--d:-5.2s;--x:-2.4vmin"></i><i style="left:74.6%;--s:4.1px;--t:13.0s;--d:-3.6s;--x:7.2vmin"></i><i style="left:29.2%;--s:3.4px;--t:8.2s;--d:-8.1s;--x:-0.7vmin"></i><i style="left:85.5%;--s:4.0px;--t:7.8s;--d:-2.2s;--x:-5.6vmin"></i><i style="left:84.8%;--s:4.5px;--t:10.5s;--d:-4.4s;--x:6.7vmin"></i><i style="left:58.9%;--s:2.7px;--t:7.9s;--d:-4.1s;--x:4.2vmin"></i><i style="left:81.9%;--s:4.5px;--t:9.4s;--d:-11.0s;--x:3.0vmin"></i><i style="left:14.1%;--s:4.9px;--t:7.7s;--d:-5.1s;--x:5.7vmin"></i><i style="left:57.1%;--s:3.7px;--t:11.9s;--d:-9.5s;--x:-0.5vmin"></i></div></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#fbf7f1;--fg:#2a2420;--acc:#a8874f;--mute:#7f766c;--df:'Pinyon Script',cursive;--bf:'Cormorant Garamond',serif}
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
.B h1{font-size:13vmin;line-height:1.2}p{font-size:2.8vmin}.set{font-family:var(--bf)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
