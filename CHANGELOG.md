# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- The design stack's 291 resources, split into 13 category folders under `01-design-stack/categories/`, each with Markdown and JSON, linked from the inventory table.
- `scripts/sync_tiers.py` can split a stack's inventory into per-category folders, and `scripts/validate.py` checks them, when the stack's `stack.json` lists `categories`.
- Release, security, maintainer and credit guidance, plus Scorecard and dependency updates.
- Validation on pushes to main and a success check for proposals.

## [0.1.0] - 2026-11-18

### Added

- Creative stack collection, contributor checks and workflow author credits.
- Curated Design stack and 13-category resource inventory.

### Changed

- Added contributor rights certification and improved the collection guide.
- Moved Video and Design collections to the repository root.

[Unreleased]: https://github.com/aunysillyme-dev/stack/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/aunysillyme-dev/stack/compare/6558cd5...v0.1.0
