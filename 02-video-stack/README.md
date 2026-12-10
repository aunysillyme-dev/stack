# Video stack

[Read Auny’s complete guide](https://aunysillyme.dev/stacks/video/) for the storyboards, prompts, finishing checklist and model comparison.

- **Tools and workflows:** [canonical.md](canonical.md) (plain text) · [canonical.json](canonical.json) includes image creation, character continuity, animation, editing and finishing.
- **Image-to-video inventory (28):** [inventory.md](inventory.md) (plain text) · [inventory.json](inventory.json) records the guide’s dated model and platform entries, including access routes, costs and evaluation status. “Evaluating” records a candidate. “Parked” records a choice set aside.
- **By access route:** one folder per route, listed under [Inventory](#inventory).
- **Resources by tier:** [free/](free/free.md) ([JSON](free/free.json)) · [freemium/](freemium/freemium.md) ([JSON](freemium/freemium.json)) · [premium/](premium/premium.md) (`28`, [JSON](premium/premium.json))
- [Community workflows](community/) are organized by contributor.
- Access information is recorded per route in the inventory. A paid hosted route and downloadable weights can have different terms. Check the provider before you use either.
- [Category metadata](stack.json) points software to those files.

### Source snapshot

Captured on November 18, 2026. The JSON files are committed snapshots. Reading and validating the collection works offline.

| Input | SHA-256 |
| --- | --- |
| [Video guide](https://aunysillyme.dev/stacks/video/) | `a9bdd4789f9557342c81a4f80e24f158cbc5dbb14e25ba852df69ec387672f6a` |
| [Image-to-video CSV](https://aunysillyme.dev/stacks/video/i2v-model-inventory.csv) | `89c53d5f6bd507657a318a752cd54578117c61530a9af12689692ae7d6c6f01b` |

## Inventory

The 28 entries in [inventory.json](inventory.json) are split by access route: the platform or API each model runs on. Each row links its folder, with a Markdown list for reading and a JSON file for scripts and agents. Check the provider's current terms before you use a route.

| Access route | Entries | Live in stack |
| --- | ---: | ---: |
| [01. Firefly](01-firefly/README.md) | 1 | 1 |
| [02. Grok](02-grok/README.md) | 1 | 1 |
| [03. LTX API](03-ltx-api/README.md) | 1 | 1 |
| [04. Fuser](04-fuser/README.md) | 1 | 1 |
| [05. Creatify](05-creatify/README.md) | 1 | 0 |
| [06. Vivix](06-vivix/README.md) | 1 | 0 |
| [07. NVIDIA](07-nvidia/README.md) | 1 | 0 |
| [08. Open weights](08-open-weights/README.md) | 1 | 0 |
| [09. OpenArt](09-openart/README.md) | 20 | 0 |
