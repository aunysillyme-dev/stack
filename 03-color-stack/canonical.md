# Color stack: core tools and workflows

Curated by @aunysillyme · Reviewed 2026-12-03

Source: https://github.com/aunysillyme-dev/stack/blob/main/03-color-stack/README.md

## Core tools (14)

- **[OKLCH Color Picker & Converter](https://oklch.com):** Pick and convert colors in OKLCH, see which values fall outside sRGB or P3, and copy CSS-ready oklch() values for ramps.
- **[Leonardo](https://leonardocolor.io/):** Apache-2.0 Adobe tool that generates color scales and full themes from target contrast ratios, with color-blind difference checks.
- **[Harmony](https://evilmartians.com/opensource/harmony):** Free Figma Community plugin from Evil Martians that builds consistent, contrast-controlled UI shades with P3 support.
- **[Realtime Colors](https://www.realtimecolors.com/):** Free live preview of a palette on a sample web page with contrast and font-scale checks.
- **[Coolors](https://coolors.co):** Palette generator with image extraction, a contrast checker and Tailwind and CSS export; free tier plus Pro.
- **[Radix color scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale):** Reference for what each step of a 12-step UI scale is for: backgrounds, borders, solids and text.
- **[oklch-skill](https://github.com/jakubkrehel/oklch-skill):** Agent skill for building palettes, ramps and contrast-safe pairs in OKLCH.
- **[Style Dictionary](https://styledictionary.com/):** Turns one token file into CSS variables, Tailwind, iOS and Android color outputs.
- **[Flexoki](https://stephango.com/flexoki):** MIT-licensed ink-on-paper palette by Steph Ango: paper and black bases plus eight accents with light and dark values.
- **[Palettes](https://github.com/aunysillyme-dev/palettes):** Open palette data with hex and OKLCH values, roles, measured contrast pairs and a license for every palette, exported as CSS variables, Tailwind colors and a DESIGN.md for agents.
- **[Paper Shaders](https://shaders.paper.design/):** Apache-2.0 React WebGL2 shaders for mesh gradients, grain and halftone backgrounds built from your palette.
- **[W3C contrast minimum guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html):** The 4.5:1 and 3:1 text contrast rules every palette role pair is checked against.
- **[W3C text-over-image failure F83](https://www.w3.org/WAI/WCAG22/Techniques/failures/F83):** Why text over a gradient is tested at its worst local region, not its average color.
- **[Playwright](https://github.com/microsoft/playwright):** Renders a palette applied to a real page in light and dark modes for screenshots and checks.

## Workflows (4)

### Saved palette to design tokens

Source: https://github.com/aunysillyme-dev/stack/blob/main/03-color-stack/README.md#saved-palette-to-design-tokens

1. Start from a palette in Palettes, which already records the creator, link, license and checked contrast pairs. For any other saved palette, write down where it came from: creator, link and license. If the license is unknown, use it as a reference only and build your own values.
2. Read the anchor colors into the OKLCH Color Picker and note each hue, chroma and lightness.
3. Build a 50 to 900 ramp per hue in Leonardo or Harmony, keeping lightness steps even and chroma inside the sRGB gamut.
4. Assign roles by step (background, surface, border, solid, text) following the Radix scale guidance.
5. Export the ramps and roles as tokens with Style Dictionary (CSS variables and Tailwind).
6. Check every text and background role pair against WCAG 2.2 contrast minimums and fix failures by moving lightness, not hue.

### Give your AI a palette instead of its default

Source: https://github.com/aunysillyme-dev/stack/blob/main/03-color-stack/README.md#give-your-ai-a-palette-instead-of-its-default

1. Choose a base pair (paper and ink), one primary and up to six semantic accents for danger, warning, success, info, link and highlight.
2. Write them as tokens with a role and a one-line rule each, for example: accent only for the primary action.
3. Add explicit bans to the brief: no pure white background, no default purple-to-blue gradient, no more than one accent per screen.
4. Put the tokens and rules in the project's DESIGN.md or agent instructions so every generation reads them.
5. Generate a test screen, render it in light and dark with Playwright and compare it to the tokens before accepting the output.

### Readable text on gradients

Source: https://github.com/aunysillyme-dev/stack/blob/main/03-color-stack/README.md#readable-text-on-gradients

1. Define the gradient as explicit stops (position and hex) rather than an image.
2. Place the text and find the lightest and darkest regions it covers at every breakpoint.
3. Measure contrast against the worst region, per W3C failure F83, not the gradient's average.
4. If it fails, add a scrim, shift the stops under the text or move the text, then re-measure.
5. Check the result at reduced motion and in a grayscale screenshot to confirm hierarchy without hue.

### Palette rules an agent can follow

Source: https://github.com/aunysillyme-dev/stack/blob/main/03-color-stack/README.md#palette-rules-an-agent-can-follow

1. Record the palette ratio: roughly how much of a screen is base, surface, ink and accent.
2. List core hexes with role names and the contrast each passes with its partner.
3. Write do and don't rules in plain sentences an agent can test, for example: primary buttons use solid-600 on paper only.
4. Save it as a DESIGN.md color section next to the tokens and link it from the agent instructions.
5. Ask an agent to build one screen from the file alone and check that every color on it maps to a listed token.
