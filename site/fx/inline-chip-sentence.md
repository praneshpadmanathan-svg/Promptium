# Inline Chip Sentence (Text)

> A large sentence assembles word by word with inline chips for people, channels, pull requests and dates springing into place between the words.

Source: https://promptium-jet.vercel.app/fx/inline-chip-sentence.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#inline-chip-sentence · Library: https://promptium-jet.vercel.app

Tags: text, chips, mentions, sentence, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SENT`: sentences built from words and chips (user, hash, cal, flag, pr)
- `cubic-bezier(.3,1.6,.5,1)`: chip spring
- `110 / 220 (ms)`: stagger for words and chips

## Code

```html
<div class="st"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.st{width:min(92vw,760px);font-size:clamp(22px,5.4vmin,46px);line-height:1.5;letter-spacing:-.03em;font-weight:600;color:#ededf2;text-align:center}.st>*{display:inline-block;opacity:0;transform:translateY(.3em);filter:blur(6px);transition:opacity .5s,transform .6s cubic-bezier(.2,.8,.2,1),filter .5s;margin:0 .14em}.st>.on{opacity:1;transform:none;filter:none}.st>.ch{transform:scale(.4);transition:opacity .3s,transform .55s cubic-bezier(.3,1.6,.5,1),filter .3s}.st>.ch.on{transform:none}.ch{padding:.06em .4em .06em .16em;border-radius:.4em;background:#1a1a29;box-shadow:inset 0 0 0 1px #ffffff1f;font-size:.72em;vertical-align:.12em;color:#e0e7ff;white-space:nowrap}.ch .av,.ch .ic{display:inline-grid;place-items:center;width:1.3em;height:1.3em;margin-right:.3em;border-radius:50%;vertical-align:-.25em;font-style:normal;font-size:.85em}.ch .av{background:var(--c);color:#111}.ch .ic{border-radius:.35em;background:#6366f133;color:#a5b4fc}.ch svg{width:.8em;height:.8em;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}.st.out>*{opacity:0;filter:blur(6px);transition-delay:0s!important}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const S=[["Assign", "<span class=\"ch\"><i class=\"av\" style=\"--c:#f472b6\">M</i>Maya Chen</span>", "to", "<span class=\"ch\"><i class=\"ic\">#</i>billing</span>", "and ship it by", "<span class=\"ch\"><i class=\"ic\"><svg viewBox=\"0 0 16 16\"><rect x=\"2\" y=\"3\" width=\"12\" height=\"11\" rx=\"2\"/><path d=\"M2 7h12M5 1.5v3M11 1.5v3\"/></svg></i>Friday</span>"], ["Ask", "<span class=\"ch\"><i class=\"av\" style=\"--c:#22d3ee\">O</i>Omar</span>", "to review", "<span class=\"ch\"><i class=\"ic\"><svg viewBox=\"0 0 16 16\"><circle cx=\"4\" cy=\"3.5\" r=\"1.8\"/><circle cx=\"4\" cy=\"12.5\" r=\"1.8\"/><circle cx=\"12\" cy=\"12.5\" r=\"1.8\"/><path d=\"M4 5.3v5.4M12 10.7V7a3 3 0 00-3-3H7\"/></svg></i>Checkout refactor</span>", "before", "<span class=\"ch\"><i class=\"ic\"><svg viewBox=\"0 0 16 16\"><path d=\"M3 15V2h9l-2 3.5 2 3.5H3\"/></svg></i>v3 launch</span>"], ["Move", "<span class=\"ch\"><i class=\"ic\">#</i>design-system</span>", "tasks to", "<span class=\"ch\"><i class=\"av\" style=\"--c:#a78bfa\">P</i>Priya</span>", "starting", "<span class=\"ch\"><i class=\"ic\"><svg viewBox=\"0 0 16 16\"><rect x=\"2\" y=\"3\" width=\"12\" height=\"11\" rx=\"2\"/><path d=\"M2 7h12M5 1.5v3M11 1.5v3\"/></svg></i>next sprint</span>"]],st=document.querySelector('.st'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
async function run(){for(;;){const s=S[k++%S.length];st.className='st';st.innerHTML=s.map(p=>p.startsWith('<')?p:p.split(' ').map(w=>`<span>${w}</span>`).join('')).join('');
 const P=[...st.children];if(RM){P.forEach(p=>p.classList.add('on'));return}await sl(60);for(const p of P){p.classList.add('on');await sl(p.classList.contains('ch')?220:110)}await sl(2800);st.classList.add('out');await sl(600)}}
run();
</script>
```
