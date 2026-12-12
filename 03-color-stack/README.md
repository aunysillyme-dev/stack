# Color stack

Tools and workflows for turning colors into working palettes: OKLCH ramps, role tokens, contrast-safe pairs, gradients people can read text on, and palette rules an agent can follow.

[Read Auny's Color Stack guide](https://aunysillyme.dev/stacks/color/) for the web directory and workflow overview.

- **Core tools and workflows:** [canonical.md](canonical.md) (plain text) · [canonical.json](canonical.json)
- **Full resource inventory (21):** [inventory.md](inventory.md) (plain text) · [inventory.json](inventory.json)
- **Resources by tier:** [free/](free/free.md) (`18`, [JSON](free/free.json)) · [freemium/](freemium/freemium.md) (`2`, [JSON](freemium/freemium.json)) · [premium/](premium/premium.md) (`1`, [JSON](premium/premium.json))
- **Community workflows:** [community/](community/) organized by GitHub login. [Submit a workflow](../CONTRIBUTING.md).
- **Category metadata:** [stack.json](stack.json)

## Saved palette to design tokens

1. Start from a palette in Palettes, which already records the creator, link, license and checked contrast pairs. For any other saved palette, write down where it came from: creator, link and license. If the license is unknown, use it as a reference only and build your own values.
2. Read the anchor colors into the OKLCH Color Picker and note each hue, chroma and lightness.
3. Build a 50 to 900 ramp per hue in Leonardo or Harmony, keeping lightness steps even and chroma inside the sRGB gamut.
4. Assign roles by step (background, surface, border, solid, text) following the Radix scale guidance.
5. Export the ramps and roles as tokens with Style Dictionary (CSS variables and Tailwind).
6. Check every text and background role pair against WCAG 2.2 contrast minimums and fix failures by moving lightness, not hue.

## Give your AI a palette instead of its default

1. Choose a base pair (paper and ink), one primary and up to six semantic accents for danger, warning, success, info, link and highlight.
2. Write them as tokens with a role and a one-line rule each, for example: accent only for the primary action.
3. Add explicit bans to the brief: no pure white background, no default purple-to-blue gradient, no more than one accent per screen.
4. Put the tokens and rules in the project's DESIGN.md or agent instructions so every generation reads them.
5. Generate a test screen, render it in light and dark with Playwright and compare it to the tokens before accepting the output.

## Readable text on gradients

1. Define the gradient as explicit stops (position and hex) rather than an image.
2. Place the text and find the lightest and darkest regions it covers at every breakpoint.
3. Measure contrast against the worst region, per W3C failure F83, not the gradient's average.
4. If it fails, add a scrim, shift the stops under the text or move the text, then re-measure.
5. Check the result at reduced motion and in a grayscale screenshot to confirm hierarchy without hue.

## Palette rules an agent can follow

1. Record the palette ratio: roughly how much of a screen is base, surface, ink and accent.
2. List core hexes with role names and the contrast each passes with its partner.
3. Write do and don't rules in plain sentences an agent can test, for example: primary buttons use solid-600 on paper only.
4. Save it as a DESIGN.md color section next to the tokens and link it from the agent instructions.
5. Ask an agent to build one screen from the file alone and check that every color on it maps to a listed token.

## Palettes and sources

This stack records tools and methods, not other people's palettes. A palette saved from a post or a gallery stays a reference: link to it only with the creator's permission, and build your own values with the workflows above. Openly licensed palettes such as Flexoki are listed with their license, and their terms apply when you reuse them.

## Inventory

Every entry in [inventory.json](inventory.json) records its route, access tier (`free`, `freemium` or `paid`), concise notes and official HTTPS source link. Check current license and pricing terms on each linked site before reusing assets or code.
