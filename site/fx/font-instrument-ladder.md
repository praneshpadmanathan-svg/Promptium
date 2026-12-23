# Launch Instrument Sans (Fonts)

> Instrument Sans in a seven-step weight ladder from 200 to 800, each line sliding in while a highlight walks down the scale, with IBM Plex Mono labels.

Source: https://promptium-jet.vercel.app/fx/font-instrument-ladder.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-instrument-ladder · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, specimen, product

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: Google Fonts import (both families are SIL Open Font License)
- `--df / --bf`: display and text font stacks
- `--bg / --fg / --acc`: palette
- `ws`: weights shown in the ladder
- `hl keyframes`: the highlight that walks down the ladder

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wdth,wght@75..100,400..700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<main class="sp"><header><b>Instrument Sans</b><em>Weight ladder</em><span>Text &middot; IBM Plex Mono</span></header><div class="mid"><ol><li style="--i:0;font-weight:200"><span>200</span>Launch day</li><li style="--i:1;font-weight:300"><span>300</span>Launch day</li><li style="--i:2;font-weight:400"><span>400</span>Launch day</li><li style="--i:3;font-weight:500"><span>500</span>Launch day</li><li style="--i:4;font-weight:600"><span>600</span>Launch day</li><li style="--i:5;font-weight:700"><span>700</span>Launch day</li><li style="--i:6;font-weight:800"><span>800</span>Launch day</li></ol></div><footer><p>A precise, slightly condensed grotesk that holds up from body text to bold headlines.</p><span>OFL &middot; Google Fonts</span></footer></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#f7f6f3;--fg:#111;--acc:#2f5bff;--mute:#77736b;--df:'Instrument Sans',sans-serif;--bf:'IBM Plex Mono',monospace}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);font-family:var(--bf)}
.sp header{display:flex;justify-content:space-between;align-items:center;gap:3vmin;font:500 1.6vmin/1 var(--bf);letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.sp header b{font:600 2.4vmin/1 var(--df);letter-spacing:-.02em;color:var(--fg);text-transform:none}.sp header em{font-style:normal;padding:.6vmin 1.2vmin;border-radius:99px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--acc) 50%,transparent);color:var(--acc)}
.sp footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;border-top:1px solid color-mix(in srgb,var(--fg) 12%,transparent);padding-top:2vmin}
.sp footer p{margin:0;max-width:46ch;font:400 2vmin/1.6 var(--bf);color:var(--mute)}.sp footer span{font:500 1.6vmin var(--bf);color:var(--acc);white-space:nowrap}
.mid{align-self:center;animation:in 1.1s cubic-bezier(.2,.8,.2,1) backwards .1s}@keyframes in{from{opacity:0;transform:translateY(14px)}}
ol{margin:0;padding:0;list-style:none;display:grid;gap:.6vmin}li{position:relative;display:flex;align-items:baseline;gap:3vmin;font:400 7vmin/1.05 var(--df);letter-spacing:-.035em;white-space:nowrap;animation:lu 7s cubic-bezier(.2,.8,.2,1) infinite backwards;animation-delay:calc(var(--i)*.09s)}
li span{width:5ch;flex:none;font:500 1.5vmin var(--bf);letter-spacing:.08em;color:var(--mute)}li::after{content:'';position:absolute;inset:0 -2vmin;border-radius:1vmin;background:color-mix(in srgb,var(--acc) 14%,transparent);opacity:0;animation:hl 7s ease infinite;animation-delay:calc(1.2s + var(--i)*.55s)}
@keyframes lu{0%{opacity:0;transform:translateX(-3vmin);filter:blur(4px)}12%,88%{opacity:1;transform:none;filter:none}100%{opacity:0}}@keyframes hl{0%,100%{opacity:0}4%,10%{opacity:1}16%{opacity:0}}
li:nth-child(odd){color:color-mix(in srgb,var(--fg) 78%,var(--bg))}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
