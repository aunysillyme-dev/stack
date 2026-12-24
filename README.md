# Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/wordmark-dark.svg">
  <img src="docs/readme/wordmark-light.svg" alt="Stack wordmark" width="211">
</picture>

[![Stack review](https://img.shields.io/github/actions/workflow/status/aunysillyme-dev/stack/checks.yml?label=Stack%20review&style=flat-square&logo=github&logoColor=3DF07A&labelColor=0E1712&color=0E1712)](https://github.com/aunysillyme-dev/stack/actions/workflows/checks.yml)
[![License: CC BY 4.0 data, MIT code](https://img.shields.io/badge/license-CC%20BY%204.0%20data%20%2F%20MIT%20code-0E1712?style=flat-square&labelColor=0E1712&logo=creativecommons&logoColor=3DF07A)](LICENSE.md)

**Stack is a growing directory of AI stacks for anything people build with AI: curated tools, models and workflows as open JSON. Video, design and color are the live stacks, compute and more are coming, and anyone can propose a new stack.**

Start with the video or design stack, share a workflow, or propose a new stack.

[Browse the guides](https://aunysillyme.dev/stacks/) · [Submit a workflow](CONTRIBUTING.md) · [Open an issue](https://github.com/aunysillyme-dev/stack/issues) · [Join a discussion](https://github.com/aunysillyme-dev/stack/discussions)

![stack trailer](docs/stack-trailer.gif)

**Without:** scattered blog posts, dead links and lists nobody updates.

**With:** curated stacks of tools, models and workflows for any kind of AI work, kept current by contributors.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="choose-a-stack"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-01-light.svg"><img src="docs/readme/section-01.svg" alt="01 / Choose a stack" width="550" height="40"></picture>

| Stack | Start here | What’s available |
| --- | --- | --- |
| [01 Design](01-design-stack/) | [Read the design guide](https://aunysillyme.dev/stacks/design/) | 26 core tools and 4 workflows<br>([plain text](01-design-stack/canonical.md) · [JSON](01-design-stack/canonical.json)),<br>plus 291 resources<br>([inventory.md](01-design-stack/inventory.md) · [free/](01-design-stack/free/free.md) · [freemium/](01-design-stack/freemium/freemium.md) · [premium/](01-design-stack/premium/premium.md) · [by category](01-design-stack/README.md#inventory)) and [community/](01-design-stack/community/). |
| [02 Video](02-video-stack/) | [Read the video guide](https://aunysillyme.dev/stacks/video/) | Storyboarding, consistent characters, animation and editing<br>([plain text](02-video-stack/canonical.md) · [JSON](02-video-stack/canonical.json)),<br>plus 28 I2V model entries<br>([inventory.md](02-video-stack/inventory.md) · [free/](02-video-stack/free/free.md) · [freemium/](02-video-stack/freemium/freemium.md) · [premium/](02-video-stack/premium/premium.md) · [by access route](02-video-stack/README.md#inventory)) and [community/](02-video-stack/community/). |
| [03 Color](03-color-stack/) | [Read the color guide](https://aunysillyme.dev/stacks/color/) | 14 core tools and 4 workflows for OKLCH ramps, tokens, contrast and gradients<br>([plain text](03-color-stack/canonical.md) · [JSON](03-color-stack/canonical.json)),<br>plus 21 resources<br>([inventory.md](03-color-stack/inventory.md) · [free/](03-color-stack/free/free.md) · [freemium/](03-color-stack/freemium/freemium.md) · [premium/](03-color-stack/premium/premium.md)) and [community/](03-color-stack/community/). |

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="make-a-music-video-from-stills"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-02-light.svg"><img src="docs/readme/section-02.svg" alt="02 / Make a music video from stills" width="550" height="40"></picture>

1. Start with a finished track. Mark the changes in the song.
2. Plan a shot for each section.
3. Create stills that keep the character and palette consistent.
4. Animate the selected stills.
5. Check motion and facial continuity.
6. Cut the clips to the mastered audio.

[Follow the music-video walkthrough](https://aunysillyme.dev/stacks/video/#music) or [read the steps in plain text](02-video-stack/canonical.md) ([JSON](02-video-stack/canonical.json)).

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="use-the-collection-as-data"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-03-light.svg"><img src="docs/readme/section-03.svg" alt="03 / Use the collection as data" width="550" height="40"></picture>

Start with [the catalog](catalog.json).

Each numbered stack folder (`01-design-stack/`, `02-video-stack/`, and future stacks like `03-image-stack/`) contains:

- a `stack.json`.
- human-readable Markdown (`canonical.md`, `inventory.md`).
- machine-readable JSON (`canonical.json`, `inventory.json`).
- `free/`, `freemium/`, and `premium/` subfolders with both `.md` and `.json`.

These committed files can be read offline. Check current pricing and terms with the provider when choosing a model.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="share-and-reuse-a-workflow"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-04-light.svg"><img src="docs/readme/section-04.svg" alt="04 / Share and reuse a workflow" width="550" height="40"></picture>

Start with [the template](templates/workflow.json). Record:

- the inputs.
- tools.
- access.
- steps.
- output.
- how you verified it.

Workflows can use free tools, paid tools or both. An accepted entry stays under its author’s GitHub handle. The [generated credits](#credits) describe each contributor’s work. [Contribution and credit instructions](CONTRIBUTING.md)

A maintainer can select a merged workflow for the separately published website guide and preserve its attribution there. See the [licenses for data and code](LICENSE.md) and the [contributor certification](CONTRIBUTOR-CERTIFICATION.md). Use [private vulnerability reporting](https://github.com/aunysillyme-dev/stack/security/advisories/new) for security reports.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="common-questions"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-05-light.svg"><img src="docs/readme/section-05.svg" alt="05 / Common questions" width="550" height="40"></picture>

### What are the best AI tools for video generation?

- [02-video-stack/inventory.json](02-video-stack/inventory.json) records dated model and platform entries with access routes, costs and evaluation status.
- [02-video-stack/canonical.json](02-video-stack/canonical.json) shows which of them Auny uses and in what order.

### Which AI tools help with animation?

- Animation sits inside the video stack.
- Start with the animation steps in [02-video-stack/canonical.json](02-video-stack/canonical.json), then check the image-to-video entries in [02-video-stack/inventory.json](02-video-stack/inventory.json).
- Design motion tools are listed under "Animation, video & film" in [01-design-stack/inventory.json](01-design-stack/inventory.json).

### Which AI tools do designers use?

- [01-design-stack/canonical.json](01-design-stack/canonical.json) lists 26 core free and freemium tools with 4 workflows.
- [01-design-stack/inventory.json](01-design-stack/inventory.json) adds 291 entries across 13 categories, including AI image and design generation.

### Which AI tools help with UI design?

- UI sits inside the design stack.
- The web interface workflow in [01-design-stack/README.md](01-design-stack/README.md) covers layout, tokens, accessible controls and checks.
- The inventory has "UI libraries & systems" and "Galleries & UI inspiration" categories.

### How do I submit a workflow?

1. Copy [templates/workflow.json](templates/workflow.json).
2. Fill in the inputs, tools, steps and how you verified the result.
3. Open a pull request following [CONTRIBUTING.md](CONTRIBUTING.md).

### Can I add a new kind of stack?

Yes.

1. Follow [Propose a new stack](CONTRIBUTING.md#propose-a-new-stack).
2. Open a [New stack issue](https://github.com/aunysillyme-dev/stack/issues/new?template=new-stack.yml).

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="read-next"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-06-light.svg"><img src="docs/readme/section-06.svg" alt="06 / Read next" width="550" height="40"></picture>

- [Site guides](https://aunysillyme.dev/stacks/): illustrated video and design guides.
- [Repository media and reference assets](docs/README.md).
- [CONTRIBUTING.md](CONTRIBUTING.md): workflow format, credit and certification.
- [CHANGELOG.md](CHANGELOG.md): what changed and when.

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<a id="license"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-07-light.svg"><img src="docs/readme/section-07.svg" alt="07 / License" width="550" height="40"></picture>

Data is CC BY 4.0 and code is MIT. See [LICENSE.md](LICENSE.md).

For agents: start with [AGENTS.md](AGENTS.md) and [llms.txt](llms.txt).

<img src="docs/readme/divider.svg" alt="Green section divider" width="960">

<!-- credits:start -->

<a id="credits"></a>

## <picture><source media="(prefers-color-scheme: light)" srcset="docs/readme/section-08-light.svg"><img src="docs/readme/section-08.svg" alt="08 / Credits" width="550" height="40"></picture>

- [@aunysillyme](https://github.com/aunysillyme): Curated the [Video tools and workflows](02-video-stack/canonical.json), including the production pipeline and creative techniques.
- [@aunysillyme](https://github.com/aunysillyme): Curated the [Design tools and workflows](01-design-stack/canonical.json) and the [design resource inventory](01-design-stack/inventory.json).
- [@05time](https://github.com/05time): Wrote a keyboard\-only focus check for shared public design previews, following the open Design Stack proposal for a keyboard pass after light and dark screenshots\. ([workflow](01-design-stack/community/05time/keyboard-focus-check-public-previews.json)).
<!-- credits:end -->
