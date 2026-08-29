# Contributing to Awesome World Models

Thank you for helping keep this guide small, useful, bilingual, and auditable.

[中文说明](CONTRIBUTING.zh-CN.md)

## Before proposing an item

An item should satisfy all of these conditions:

1. It directly helps readers understand or evaluate learned dynamics, predictive representations, action-conditioned futures, planning, or control.
2. At least one primary locator is public: an author paper page, official project, official repository, benchmark, weights, or documentation site.
3. The proposal identifies what is predicted, what conditions the prediction, and what decision or evaluation it supports.
4. The English and Chinese summaries communicate the same claim.
5. Artifact labels describe only what is publicly locatable. They do not claim reproduction or correctness.

Please use the issue forms for a proposal or correction before opening a large taxonomy change.

## Edit the catalog

`data/catalog.json` is the source of truth. Keep its existing formatting and add an item to the most specific track.

Required item fields:

- `id`: stable lowercase kebab-case identifier;
- `title`, `year`, `kind`, `track`, and `level`;
- `summary_en` and `summary_zh`;
- `artifacts`: availability labels;
- `links`: HTTPS primary or official locators.

Then regenerate and test:

```bash
python scripts/validate_catalog.py
python scripts/render_catalog.py
python -m unittest discover -s tests -v
```

Do not edit `CATALOG.md`, `CATALOG.zh-CN.md`, or `site/catalog.json` by hand.

## Writing style

- Write one precise sentence about why a resource belongs.
- Prefer neutral, verifiable language over superlatives.
- Do not equate plausible video, visual fidelity, planning value, and physical correctness.
- Do not infer that a repository is official unless the primary project or authors identify it as such.
- Do not copy abstracts or descriptions from another directory.
- Keep English and Chinese meaning aligned.

## Pull request checklist

- The primary links resolve and use HTTPS.
- The item is not already present under another name.
- Both summaries are present and aligned.
- Generated files are current.
- Tests pass.
- No downloaded papers, model files, credentials, logs, or private paths are included.

By contributing, you agree that your contribution is released under [CC0 1.0](LICENSE).
