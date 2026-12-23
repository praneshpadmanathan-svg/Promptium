# Whispered Sentence (Text)

> A long sentence is spoken word by word: each word lifts in softly as its letter-spacing tightens, with a hairline pacing the reading underneath.

Source: https://promptium-jet.vercel.app/fx/whispered-sentence.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#whispered-sentence · Library: https://promptium-jet.vercel.app

Tags: text, words, serif, css-only, reading

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SENT`: the sentence; wrap a word in * for the italic accent
- `--i*.24s`: reading pace per word
- `11s`: full cycle

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,wght@0,300;1,300&display=swap" rel="stylesheet">

<div class="s"><p><span class="wd" style="--i:0">Some</span> <span class="wd" style="--i:1">things</span> <span class="wd" style="--i:2">are</span> <span class="wd" style="--i:3">made</span> <span class="wd" style="--i:4">to</span> <span class="wd" style="--i:5">be</span> <span class="wd" style="--i:6">noticed.</span> <span class="wd" style="--i:7">Others</span> <span class="wd" style="--i:8">are</span> <span class="wd" style="--i:9">made</span> <span class="wd" style="--i:10">to</span> <span class="wd" style="--i:11">be</span> <span class="wd" style="--i:12"><em>remembered,</em></span> <span class="wd" style="--i:13">quietly,</span> <span class="wd" style="--i:14">for</span> <span class="wd" style="--i:15">a</span> <span class="wd" style="--i:16">lifetime.</span></p><i class="pace"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f6f2ea;color:#211d18;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.s{display:grid;justify-items:center;gap:5vmin;margin:0 8vw}
p{margin:0;max-width:17em;text-align:center;font:300 6.4vmin/1.3 'Newsreader',serif;color:#211d18}
em{color:#7a2e2e}
.wd{display:inline-block;animation:w 11s cubic-bezier(.2,.8,.2,1) infinite backwards;animation-delay:calc(var(--i)*.24s)}
.pace{display:block;width:30vmin;height:1px;background:#9c7a3c;transform-origin:left;animation:p 11s linear infinite}
@keyframes w{0%{opacity:0;transform:translateY(.35em);letter-spacing:.14em;filter:blur(2px)}9%,74%{opacity:1;transform:none;letter-spacing:0;filter:blur(0)}86%,100%{opacity:0;filter:blur(3px)}}
@keyframes p{0%{transform:scaleX(0);opacity:1}40%,82%{transform:scaleX(1);opacity:1}95%,100%{transform:scaleX(1);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
