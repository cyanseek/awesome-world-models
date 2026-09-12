# Curation contract

Awesome World Models is a curated decision guide, not an exhaustive bibliography, leaderboard, or claim-verification service.

## Inclusion test

Each entry must have:

1. a concrete connection to learned dynamics, predictive representations, action-conditioned futures, planning, control, or world-model evaluation;
2. a primary or official locator;
3. a specific reader benefit expressed in English and Chinese;
4. a stable track, level, type, and artifact-availability labels;
5. enough enduring value to justify maintenance cost.

A generic video generator is not included merely because it produces coherent motion. The entry must clarify interaction, prediction, planning, control, evaluation, or an influential boundary claim about world simulation.

## Evidence boundaries

The catalog records **locator facts** such as “a paper page exists” or “public code is linked.” It does not imply that maintainers:

- reproduced the reported result;
- audited the implementation or training data;
- verified physical correctness or causal consistency;
- established that a generated environment is useful for planning;
- endorse a model for physical deployment;
- confirmed license compatibility for a user's application.

Plausible frames, low reconstruction loss, useful representations, correct dynamics, and better downstream control are different claims and should be evaluated separately.

## Update policy

- The `project.updated` date means the catalog as a whole was reviewed or changed on that date.
- Link checking is automated, but a successful HTTP response is only reachability evidence.
- Corrections to titles, links, artifact labels, and scope take priority over adding more entries.
- New work is not automatically better. We favor durable landmarks, open evaluation paths, and resources that clarify decisions.

## Dates and versions

`year` follows the publication year of the linked primary document: the initial preprint year for an arXiv record, the proceedings year for a conference paper, or the release year for an official report. It is not the catalog review date. A newer preprint revision does not change the original year. Artifact labels describe the links actually included; a project page alone does not establish public code or weights.

## Following updates

`data/updates.json` records dated curation batches in both languages. Each batch identifies added and corrected catalog IDs. Its date is the catalog maintenance date, not a paper release date; append a new batch for a new review and preserve past entries. `python scripts/render_catalog.py` rebuilds the Markdown catalogs, readable resource pages, update archive, Atom feed, and sitemap. `--check` detects stale generated content.

## Language parity

English and Chinese files are equal public interfaces. A contribution is incomplete if it changes the scope, labels, instructions, or promises in only one language.
