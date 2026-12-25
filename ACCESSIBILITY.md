# Accessibility

Promptium should not make websites harder to use.

## What we aim for

- Effects respect the "reduce motion" setting.
- Nothing flashes more than three times a second.
- Text stays readable, and controls work with a keyboard and show where the focus is.
- Decoration never hides content.

## Known limits

- 120 of the first 1,035 effects do not check for reduced motion in their own code. The gallery slows them down, but code you copy does not. These are listed in the [open issues](https://github.com/praneshpadmanathan-svg/promptium-claude-skill/issues?q=is%3Aissue+is%3Aopen+%22reduced+motion%22), and fixes are welcome.
- Effects are demos. After changing colors or text, check contrast and keyboard use in your own site.
- The project has not had an outside accessibility audit.

New effects that move must handle reduced motion; `src/check.py` checks this on every pull request.

## Report a barrier

Open an [issue](https://github.com/praneshpadmanathan-svg/promptium-claude-skill/issues/new/choose) with the effect's name, your browser and any assistive technology you use.
