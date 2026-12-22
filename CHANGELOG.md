# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- Stack now exempts its project owner from the pull request certification checkbox. The account, revision and rights checks still apply.
- The color stack's guide links point to its new page at https://aunysillyme.dev/stacks/color/.

## [0.2.0] - 2026-12-12

### Added

- `03-color-stack`: color tools and workflows, with the open Palettes data repo as its guide.
- The design stack's 291 resources, split into 13 category folders at the root of `01-design-stack/`, each with Markdown and JSON, linked from the inventory table.
- The video stack's 28 image-to-video entries, split into 9 access-route folders at the root of `02-video-stack/` (OpenArt 20, one each for the other 8), linked from a new Inventory table in its README.
- `stack.json` may set `category_label` (the video stack uses `access route`) to word the generated category files, which now say "1 entry" for single-entry folders.
- `scripts/sync_tiers.py` can split a stack's inventory into per-category folders, and `scripts/validate.py` checks them, when the stack's `stack.json` sets `"categories": true`; the folders sit at the stack root, beside `free/`, `freemium/` and `premium/`.
- Release, security, maintainer and credit guidance, plus Scorecard and dependency updates.
- Validation on pushes to main and a success check for proposals.

## [0.1.0] - 2026-11-18

### Added

- Creative stack collection, contributor checks and workflow author credits.
- Curated Design stack and 13-category resource inventory.

### Changed

- Added contributor rights certification and improved the collection guide.
- Moved Video and Design collections to the repository root.

[Unreleased]: https://github.com/aunysillyme-dev/stack/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/aunysillyme-dev/stack/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/aunysillyme-dev/stack/compare/6558cd5...v0.1.0
