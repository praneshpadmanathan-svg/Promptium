# Pull Quote Reveal (Text)

> An oversized gold quotation mark swings into place, then each line of an italic pull quote is underscored in turn by a soft champagne highlight.

Source: https://promptium-jet.vercel.app/fx/pull-quote-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pull-quote-reveal · Library: https://promptium-jet.vercel.app

Tags: text, quote, editorial, highlight, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `quote lines`: one .ln per line
- `highlight color`: #e2cfa6 in .ln background
- `--i*.45s`: delay between lines

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@1&family=Jost:wght@400&display=swap" rel="stylesheet">

<figure><b class="q">&ldquo;</b><blockquote><span class="ln" style="--i:0">We do not make objects for a season.</span><span class="ln" style="--i:1">We make them for the people</span><span class="ln" style="--i:2">who will one day inherit them.</span></blockquote><figcaption>From the atelier notebook</figcaption></figure>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3eee4;color:#1f1a14;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
figure{margin:0 6vw;text-align:center;position:relative}
.q{display:block;height:.42em;font:italic 400 30vmin/1 'Playfair Display',serif;color:#c9a96e;transform-origin:50% 70%;animation:q 8s cubic-bezier(.34,1.56,.64,1) infinite backwards}
blockquote{margin:0;font:italic 400 5.6vmin/1.45 'Playfair Display',serif;color:#1f1a14}
.ln{display:table;margin:0 auto;padding:0 .1em;background:linear-gradient(#e2cfa6,#e2cfa6) 0 88%/100% .32em no-repeat;animation:h 8s cubic-bezier(.65,0,.35,1) infinite backwards;animation-delay:calc(.7s + var(--i)*.45s)}
figcaption{margin-top:3.4vmin;font:400 1.6vmin 'Jost',sans-serif;letter-spacing:.42em;text-transform:uppercase;color:#8a7f6d;animation:f 8s ease infinite backwards 1.8s}
figcaption::before{content:'';display:inline-block;width:5vmin;height:1px;margin-right:1.6vmin;vertical-align:middle;background:#c9a96e}
@keyframes q{0%{opacity:0;transform:scale(.5) rotate(-14deg)}10%,84%{opacity:1;transform:none}96%,100%{opacity:0}}
@keyframes h{0%{background-size:0 .32em;opacity:.3}12%{background-size:100% .32em;opacity:1}84%{background-size:100% .32em;opacity:1}96%,100%{opacity:0}}
@keyframes f{0%{opacity:0}12%,80%{opacity:1}94%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
