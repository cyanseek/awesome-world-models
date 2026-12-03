# Awesome World Models

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Catalog checks](https://github.com/cyanseek/awesome-world-models/actions/workflows/ci.yml/badge.svg)](https://github.com/cyanseek/awesome-world-models/actions/workflows/ci.yml)
[![Link checks](https://github.com/cyanseek/awesome-world-models/actions/workflows/links.yml/badge.svg)](https://github.com/cyanseek/awesome-world-models/actions/workflows/links.yml)
[![CC0](https://img.shields.io/badge/license-CC0--1.0-blue.svg)](LICENSE)

**A decision-first, bilingual guide to learned dynamics, predictive representations, interactive simulators, and evaluation.** It helps you choose a conceptual lineage and a checkable experiment instead of treating every video generator as a world model.

[中文](README.zh-CN.md) · [Search the catalog](https://cyanseek.github.io/awesome-world-models/) · [Browse all 37 entries](CATALOG.md) · [Use the JSON data](data/catalog.json)

## Why this guide

World-model resources span reinforcement learning, representation learning, video generation, robotics, and driving. Awesome World Models makes those boundaries usable:

- **Where should I start?** Every item is marked `Start`, `Deepen`, or `Build`.
- **What role does it play?** Tracks separate control, predictive representations, interactive video, robotics, driving, and evaluation.
- **What can I inspect?** Paper, code, weights, benchmark, and docs labels describe public artifacts.
- **Why is it here?** Every item has a concise, bilingual reason for inclusion.
- **How do I find a path?** The dependency-free web catalog searches both languages and creates shareable filters.

Artifact labels are availability metadata—not reproduction claims or endorsements. See the [curation contract](docs/CURATION.md).

## Start in 10 minutes

| If you want to… | Start here | Then inspect |
|---|---|---|
| Understand the classic latent-dynamics loop | [World Models](https://arxiv.org/abs/1803.10122) | PlaNet → Dreamer → DreamerV3 |
| Plan without reconstructing every pixel | [MuZero](https://arxiv.org/abs/1911.08265) | TD-MPC2 → DINO-WM |
| Learn predictive visual representations | [I-JEPA](https://arxiv.org/abs/2301.08243) | V-JEPA → V-JEPA 2 |
| Study interactive generated environments | [Genie](https://arxiv.org/abs/2402.15391) | GameNGen → DIAMOND → Oasis |
| Connect prediction to robot behavior | [UniSim](https://arxiv.org/abs/2310.06114) | RoboDreamer → Genie Envisioner |
| Study driving-world simulation | [GAIA-1](https://arxiv.org/abs/2309.17080) | DriveDreamer → Waymax |

For each row, ask what is predicted, what conditions the prediction, how actions affect the future, and which downstream decision is evaluated.

## Continue with current research

| Question | Reading route |
|---|---|
| Which definition fits my experiment? | [A Definition and Roadmap for World Models](https://arxiv.org/abs/2607.06401) → a track with an explicit prediction target and evaluation. |
| Can a model support learning and control? | [Dreamer 4](https://arxiv.org/abs/2509.24527) → [LingBot-VA](https://arxiv.org/abs/2601.21998) → [SyncWorld](https://arxiv.org/abs/2609.09155). |
| How should I evaluate generated worlds? | [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) and [Cosmos-Predict2.5](https://arxiv.org/abs/2511.00062) → [WorldScore](https://arxiv.org/abs/2504.00983). |
| What changes in driving simulation? | [GAIA-2](https://arxiv.org/abs/2503.20523) → [Waymo World Model](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/); inspect conditioning and sensor outputs. |

SyncWorld is a September 2026 preprint. Genie 3 and Waymo World Model are official system reports; these entries do not imply an open simulator release. WorldScore evaluates generation, while control gains require downstream task evidence.

## Explore the catalog

- **[Shareable resource notes](https://cyanseek.github.io/awesome-world-models/resources/):** a permanent page for each entry, with both languages and primary links; readable without JavaScript.
- **[Catalog updates](https://cyanseek.github.io/awesome-world-models/updates.html) · [Atom feed](https://cyanseek.github.io/awesome-world-models/updates.xml):** follow dated additions and corrections. Curation dates are separate from paper publication dates.
- **[Searchable web catalog](https://cyanseek.github.io/awesome-world-models/):** instant bilingual search, shareable filters, mobile-friendly cards, no analytics.
- **[English catalog](CATALOG.md):** all entries grouped by research track.
- **[中文目录](CATALOG.zh-CN.md):** the same entries and artifact labels in Chinese.
- **[Machine-readable JSON](data/catalog.json):** stable `1.0.0` [schema](data/catalog.schema.json) for notebooks, agents, and downstream tools.

The catalog is deliberately compact. Broad paper timelines remain useful; see [related directories](#related-directories).

## Learning paths

### Reader: distinguish the major meanings

1. Read **World Models**, **PlaNet**, and **Dreamer** for latent dynamics used in control.
2. Read **MuZero** to see a model that predicts decision-relevant quantities rather than observations.
3. Read **I-JEPA → V-JEPA → V-JEPA 2** for predictive representation learning.
4. Compare **Genie**, **GameNGen**, and **DIAMOND** as action-conditioned visual simulators.
5. Treat “video generation as world simulation” as a research claim to test, not a definition to assume.

### Builder: reach a controlled baseline

1. Choose one environment such as **ALE** or **DeepMind Control Suite** and record its observation/action contract.
2. Reproduce a small predictive baseline before scaling data or model size.
3. Evaluate multi-step prediction and downstream control separately; good-looking frames do not establish useful dynamics.
4. Add negative controls that ignore actions or history to test whether the model uses the claimed conditioning.
5. Treat external repositories as untrusted: inspect and isolate them before running anything.

### Evaluator: check a world-model claim

1. Specify state, observation, action, transition target, horizon, and uncertainty.
2. Separate open-loop visual quality, interactive consistency, planning value, and policy performance.
3. Check whether evaluation includes interventions or only passive video prediction.
4. Match simulator, dataset, and protocol before comparing numbers.
5. Verify code, weights, data, and exact evaluation assets independently.

## Scope and labels

A resource belongs when it learns or evaluates environment dynamics, predictive state representations, action-conditioned futures, or decision-relevant transition models. A generic video generator is not included merely because it produces plausible motion; it needs a concrete connection to interaction, prediction, planning, control, or the field's definition debate.

| Label | Meaning |
|---|---|
| `Start` | A good first contact with a major concept; not necessarily easy to reproduce. |
| `Deepen` | Best after the foundations; sharpens a narrower design or boundary question. |
| `Build` | Has public artifacts that support hands-on inspection or implementation. |
| `code`, `weights`, `benchmark`, `docs` | A public locator exists for that artifact. Availability does not establish correctness, reproducibility, or license compatibility. |

The catalog was last reviewed on **2026-09-12**. A reachable link proves only that a resource can be located; it does not verify a paper's claims.

## Contributing

High-signal corrections and additions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then use the [resource proposal](https://github.com/cyanseek/awesome-world-models/issues/new?template=resource.yml) or [correction](https://github.com/cyanseek/awesome-world-models/issues/new?template=correction.yml) form.

For catalog edits:

```bash
python scripts/validate_catalog.py
python scripts/render_catalog.py
python -m unittest discover -s tests -v
```

Please add primary links, a specific reason for inclusion, and matching English/Chinese summaries. Do not label a system a world model solely because its authors or a secondary source use the term.

## Related directories

- [Awesome World Models](https://github.com/knightnemo/Awesome-World-Models) — a broad paper timeline spanning reinforcement learning, robotics, driving, and video.
- [Learning to Model the World](https://github.com/JiahuaDong/Awesome-World-Models) — resources organized around a world-model survey taxonomy.
- [Awesome VLA & WAM](https://github.com/DravenALG/awesome-vla-wam) — robotics-focused coverage connecting world-action models and VLA systems.
- [Awesome VLA](https://github.com/cyanseek/awesome-vla) — the companion decision guide for vision-language-action systems.
- [Awesome Embodied AI](https://github.com/fendouai/awesome-embodied-ai) — adjacent robotics references for world models, simulators, datasets, and benchmarks.

## License

[CC0 1.0 Universal](LICENSE). Individual papers, codebases, datasets, names, and trademarks remain under their respective owners and licenses.
