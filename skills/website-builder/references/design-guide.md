# Design guide: choosing effects that make a site look premium

Use this every time you build a page with the library. The examples name real files in `effects/` and `themes/`; treat them as starting points and search the category catalogs for alternatives that fit better.

## 1. Decide the mood first

Pick one mood from the brief before you look at any effect. Everything else follows from it.

| Mood | Feels like | Motion | Type | Colour |
|---|---|---|---|---|
| Luxury | watchmakers, jewellers, hotels, perfume | slow, soft, long easing, nothing bouncy | large serif headings, tracked small caps | near-black or ivory, one metal accent (gold, champagne) |
| Tech / SaaS | AI tools, developer products, startups | crisp, precise, quick | clean sans, mono details | dark with one glow colour, or white with one brand colour |
| Creative / playful | studios, games, events, kids, food | springy, bold, a little surprising | expressive display fonts | saturated, two or three colours |
| Editorial / portfolio | photographers, architects, writers | restrained, reveal-led | serif plus sans, big type | mostly neutral, imagery carries colour |
| Calm / organic | wellness, nature, coffee, crafts | gentle drift, breathing | soft serif or rounded sans | earthy, warm, low contrast backgrounds |
| Utility | docs, dashboards, forms, blogs | almost none, only feedback | readable sans | neutral |

## 2. The effect budget

A premium page has **one star and a supporting cast**.

- **1 signature moment** at the top: an animated background, a WebGL shader, a 3D object or a theme's hero. It sets the mood.
- **1 headline treatment** (for example `effects/serif-line-mask.html`, `effects/character-ascent.html`, `effects/rack-focus-words.html`, `effects/scramble-text.html`). Use it on the main headline, and at most on section titles in the same style.
- **1 button and link style**, used on every button (for example `effects/magnetic-button.html`, `effects/gold-foil-sheen-button.html`, `effects/beam-border-button.html`, `effects/hairline-trace-button.html`, plus `effects/swoop-underline-links.html` or `effects/tracking-expand-link.html` for text links).
- **1 scroll-reveal style**, used for every section (a fade-and-rise, a mask reveal, or `effects/curtain-section-wipe.html` for bolder sites).
- **0 to 2 extra moments** lower down: a gallery (`effects/infinite-loop-gallery.html`, `effects/velocity-skew-gallery.html`), a number counter (`effects/odometer-percent.html`), a bento grid (`effects/bento-grid-reveal.html`), a chart (`effects/chart-donut-draw.html`).
- **Optional:** a loader only if the page really loads something heavy (`effects/curtain-intro-loader.html`, `effects/hairline-progress.html`), and at most one cursor effect, only on desktop, only for creative or luxury sites.

That is 4 to 6 effects for a landing page. Content pages get 1 to 3.

## 3. Recipes by site type

Start from the theme when it fits; otherwise combine effects in this spirit.

- **AI or SaaS product:** theme `themes/neural-grid.html`. Or: `effects/pulse-grid-floor.html` or `effects/grid-beams.html` hero, `effects/streaming-answer.html` or `effects/terminal-session.html` as the product demo, `effects/bento-grid-reveal.html` for features, `effects/beam-border-button.html` for calls to action.
- **Luxury brand:** theme `themes/watchmaker-atelier.html`. Or: slow lighting background, `effects/serif-line-mask.html` headlines, `effects/gold-foil-sheen-button.html`, `effects/seconds-track-loader.html` or `effects/gear-train-loader.html` if a loader is needed, wide spacing, no cursor toys.
- **Space, science, deep tech:** theme `themes/event-horizon.html`. Keep the black hole as the only heavy effect.
- **Wellness, retreat, nature:** themes `themes/aurora-retreat.html` or `themes/botanical-garden.html`. Or: `effects/aurora-shader.html` or `effects/mesh-gradient.html`, gentle fade reveals, soft rounded buttons.
- **Restaurant, cafe, food:** theme `themes/coffee-roastery.html`. Or: warm grain background, `effects/brush-stroke-reveal.html` headings, line drawings that draw on scroll.
- **Portfolio, architecture, photography:** themes `themes/architecture-studio.html` or `themes/fashion-lookbook.html`. Type-led layout, `effects/split-hero-reveal.html`, `effects/infinite-loop-gallery.html`, `effects/media-ken-burns.html` for images.
- **Events, music, gaming:** themes `themes/music-festival.html` or `themes/gaming-studio.html`. Bolder: one shader, glitch or scramble text, energetic hovers.
- **Fintech, banking, money apps:** theme `themes/fintech-app.html`. Glass cards, `effects/card-holo-profile.html` for a card moment, animated charts, calm colours that signal trust.
- **Ocean, travel, outdoors:** theme `themes/deep-ocean.html`.
- **Docs, dashboards, blogs, forms:** no theme. Use `effects/skeleton-to-content.html` for loading, `effects/form-floating-signup.html` style inputs, `effects/nav-elastic-tab-ink.html` for tabs, and simple hover states. No backgrounds, no cursor effects.

## 4. Pairing rules

- **One heavy effect in view at a time.** WebGL shaders, big canvases and particle fields are heavy. Never place two on screen together; pause the hero when it scrolls away.
- **One cursor effect at most,** and only on fine pointers (desktop). Hide it on touch devices.
- **Match the easing.** Use one easing curve and similar durations across the whole page (for example `cubic-bezier(.16,1,.3,1)` at 0.6 to 1.2 s for luxury, 0.2 to 0.4 s for utility).
- **Match the palette.** Recolour every effect to the site's palette; never ship an effect's demo colours if they clash.
- **Type and motion agree.** Serif headlines with slow masks; sans headlines with crisp rises or scrambles. Don't mix a glitch headline into a luxury page.
- **Backgrounds sit behind, not on top.** Keep text on a calm area or add a soft scrim so contrast stays at least 4.5:1.

## 5. When to hold back

Use fewer effects, or none, when:
- the page is for reading, comparing or filling in (docs, pricing tables, checkout, settings, long articles);
- the user asked for something minimal, fast or accessible-first;
- the audience is on slow phones or the page is already heavy;
- the effect would distract from the main action on the page.

In those cases, polish with small things: hover and focus states, a smooth scroll-reveal, good type, and spacing.

## 6. Final check before you hand it over

- Does the page have exactly one clear signature moment?
- Is every button, link and section reveal consistent?
- Is all text readable on first paint and with reduced motion on?
- Does it stay smooth on a phone (pause off-screen loops, cap pixel ratio)?
- Can you name in one sentence why each effect is there? If not, remove it.

Tell the user which effects and theme you used, in a sentence or two, and offer one or two alternatives from the catalog they might prefer.
