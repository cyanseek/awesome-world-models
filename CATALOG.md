# Curated catalog

This file is generated from `data/catalog.json`. Do not edit it directly; see [CONTRIBUTING.md](CONTRIBUTING.md).

> Artifact labels describe what can be located publicly; they do not mean this project reproduced, endorsed, or verified the associated claims.

**Catalog reviewed:** 2026-09-12

## Control and planning

World models used for policy learning, search, and latent-space planning.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **World Models**<br>[paper](https://arxiv.org/abs/1803.10122) · [project](https://worldmodels.github.io/) · [code](https://github.com/hardmaru/WorldModelsExperiments) | 2018 | Model | Start | paper, project, code | A compact visual introduction to learning compressed dynamics and training a controller inside the learned model. |
| **PlaNet: Learning Latent Dynamics for Planning from Pixels**<br>[paper](https://arxiv.org/abs/1811.04551) · [project](https://planetrl.github.io/) · [code](https://github.com/google-research/planet) | 2018 | Model | Start | paper, project, code | Establishes latent dynamics planning from images and makes the model-predictive-control loop explicit. |
| **Dream to Control: Learning Behaviors by Latent Imagination**<br>[paper](https://arxiv.org/abs/1912.01603) · [project](https://danijar.com/project/dreamer/) · [code](https://github.com/danijar/dreamer) | 2019 | Model | Start | paper, project, code | Moves from online planning to actor-critic learning on imagined latent trajectories. |
| **DreamerV2: Mastering Atari with Discrete World Models**<br>[paper](https://arxiv.org/abs/2010.02193) · [project](https://danijar.com/project/dreamerv2/) · [code](https://github.com/danijar/dreamerv2) | 2020 | Model | Deepen | paper, project, code | Shows how discrete latent states and imagination-based learning scale to visually diverse Atari tasks. |
| **DreamerV3: Mastering Diverse Domains through World Models**<br>[paper](https://arxiv.org/abs/2301.04104) · [project](https://danijar.com/project/dreamerv3/) · [code](https://github.com/danijar/dreamerv3) | 2023 | Model | Build | paper, project, code | A strong general-purpose reference for robust world-model reinforcement learning across varied domains. |
| **MuZero: Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model**<br>[paper](https://arxiv.org/abs/1911.08265) · [project](https://deepmind.google/discover/blog/muzero-mastering-go-chess-shogi-and-atari-without-rules/) | 2019 | Model | Deepen | paper, project | Separates decision-relevant latent dynamics from full observation reconstruction and couples them to tree search. |
| **TD-MPC2: Scalable, Robust World Models for Continuous Control**<br>[paper](https://arxiv.org/abs/2310.16828) · [project](https://www.nicklashansen.com/td-mpc2/) · [code](https://github.com/nicklashansen/tdmpc2) | 2023 | Model | Build | paper, project, code | A practical latent world-model baseline for multi-task continuous control with public training code. |
| **Dreamer 4: Training Agents Inside of Scalable World Models**<br>[paper](https://arxiv.org/abs/2509.24527) · [project](https://danijar.com/project/dreamer4/) | 2025 | Model | Deepen | paper, project | Studies policy learning inside a video world model from offline experience; separates imagination training from further interaction with the real environment. |

## Predictive representations

Models that predict in representation space rather than reconstructing every pixel.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **I-JEPA: Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture**<br>[paper](https://arxiv.org/abs/2301.08243) · [code](https://github.com/facebookresearch/ijepa) | 2023 | Model | Start | paper, code | Introduces prediction in abstract representation space as an alternative to pixel-level reconstruction. |
| **V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video**<br>[paper](https://arxiv.org/abs/2404.08471) · [code](https://github.com/facebookresearch/jepa) | 2024 | Model | Deepen | paper, code | Extends joint-embedding prediction to video and tests whether latent prediction learns useful motion-aware features. |
| **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning**<br>[paper](https://arxiv.org/abs/2506.09985) · [project](https://ai.meta.com/vjepa/) · [code](https://github.com/facebookresearch/vjepa2) | 2025 | Model | Build | paper, project, code | Connects large-scale video pretraining to prediction and planning, including a robot-planning evaluation path. |
| **DINO-WM: World Models on Pre-Trained Visual Features Enable Zero-Shot Planning**<br>[paper](https://proceedings.mlr.press/v267/zhou25t.html) · [project](https://dino-wm.github.io/) · [code](https://github.com/gaoyuezhou/dino_wm) | 2025 | Model | Build | paper, project, code | A compact test of planning with pretrained visual features rather than a task-specific pixel decoder. |
| **A Definition and Roadmap for World Models**<br>[paper](https://arxiv.org/abs/2607.06401) | 2026 | Paper | Start | paper | A July 2026 perspective that organizes definitions, prediction targets, and development stages across world-model research. |

## Interactive video worlds

Generative environments conditioned on actions, prompts, or player input.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **VideoGPT: Video Generation using VQ-VAE and Transformers**<br>[paper](https://arxiv.org/abs/2104.10157) · [project](https://wilson1yan.github.io/videogpt/index.html) · [code](https://github.com/wilson1yan/VideoGPT) | 2021 | Model | Start | paper, project, code | A clear autoregressive baseline for learning discrete video tokens before action-conditioned interactive worlds. |
| **Genie: Generative Interactive Environments**<br>[paper](https://arxiv.org/abs/2402.15391) · [project](https://deepmind.google/research/publications/60474/) | 2024 | Model | Start | paper, project | Demonstrates action-controllable platformer environments learned from unlabeled internet video. |
| **Genie 2: A Large-Scale Foundation World Model**<br>[report](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | 2024 | Report | Deepen | report | A primary-source report on generating diverse playable 3D environments from a single prompt image. |
| **Video Generation Models as World Simulators**<br>[report](https://openai.com/index/video-generation-models-as-world-simulators/) | 2024 | Report | Deepen | report | An influential primary-source argument for interpreting scaled video generation through a world-simulation lens. |
| **GameNGen: Diffusion Models Are Real-Time Game Engines**<br>[paper](https://arxiv.org/abs/2408.14837) · [project](https://gamengen.github.io/) | 2024 | Model | Deepen | paper, project | A focused case study of real-time action-conditioned game simulation with a diffusion model. |
| **DIAMOND: Diffusion for World Modeling: Visual Details Matter in Atari**<br>[paper](https://arxiv.org/abs/2405.12399) · [project](https://diamond-wm.github.io/) · [code](https://github.com/eloialonso/diamond) | 2024 | Model | Build | paper, project, code | An open diffusion world model with agent-learning experiments and a tractable code path. |
| **Oasis: A Universe in a Transformer**<br>[report](https://oasis-model.github.io/) · [code](https://github.com/etched-ai/open-oasis) · [weights](https://huggingface.co/Etched/oasis-500m) | 2024 | Model | Build | report, code, weights | An open, real-time action-conditioned Minecraft world model useful for inspecting interactive generation end to end. |
| **Cosmos World Foundation Model Platform for Physical AI**<br>[paper](https://arxiv.org/abs/2501.03575) · [project](https://www.nvidia.com/en-us/ai/cosmos/) · [code](https://github.com/NVIDIA/Cosmos) | 2025 | Model | Build | paper, project, code | An open platform for physical-AI video generation, tokenization, and guardrails with released code and weights. |
| **Genie 3: A New Frontier for World Models**<br>[report](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) | 2025 | Report | Deepen | report | An official report on real-time controllable generated environments; useful for studying interaction and consistency limits without implying public training code or weights. |
| **LingBot-World: Advancing Open-source World Models**<br>[paper](https://arxiv.org/abs/2601.20540) · [code](https://github.com/Robbyant/lingbot-world) | 2026 | Model | Build | paper, code | An open world-model codebase for controllable video simulation; inspect temporal consistency and action control separately from visual quality. |
| **Cosmos-Predict2.5: World Simulation with Video Foundation Models for Physical AI**<br>[paper](https://arxiv.org/abs/2511.00062) · [code](https://github.com/NVIDIA-Cosmos/cosmos-predict2.5) | 2025 | Model | Build | paper, code | Unifies text-, image-, and video-conditioned world simulation; useful for comparing conditioning interfaces and prediction fidelity in physical-AI workflows. |

## Robotics

Predictive models used for robot data generation, planning, or policy learning.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **UniSim: Learning Interactive Real-World Simulators**<br>[paper](https://arxiv.org/abs/2310.06114) · [project](https://universal-simulator.github.io/) | 2023 | Model | Start | paper, project | Frames a generative video model as an interactive simulator for embodied agents and policy evaluation. |
| **RoboDreamer: Learning Compositional World Models for Robot Imagination**<br>[paper](https://proceedings.mlr.press/v235/zhou24f.html) · [project](https://robovideo.github.io/) · [code](https://github.com/rainbow979/robodreamer) | 2024 | Model | Build | paper, project, code | Uses language-guided video prediction for compositional robot planning and exposes an implementation for inspection. |
| **Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation**<br>[paper](https://arxiv.org/abs/2508.05635) · [project](https://genie-envisioner.github.io/) · [code](https://github.com/AgibotTech/Genie-Envisioner-V1) | 2025 | Model | Build | paper, project, code | Combines predictive video, policy learning, and robot data generation in an openly inspectable platform. |
| **LingBot-VA: Causal World Modeling for Robot Control**<br>[paper](https://arxiv.org/abs/2601.21998) · [code](https://github.com/Robbyant/lingbot-va) | 2026 | Model | Build | paper, code | Joint causal video-action modeling connects future prediction with robot control; compare action outcomes and visual predictions under the same evaluation setting. |
| **SyncWorld: Visual Calibration Enables World Models as Zero-Shot Simulators**<br>[paper](https://arxiv.org/abs/2609.09155) | 2026 | Model | Deepen | paper | A September 2026 preprint using visual calibration to specify action-to-image mappings across setups; useful for inspecting context requirements behind zero-shot simulation claims. |

## Autonomous driving

Learned simulators and future predictors for driving scenes.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **GAIA-1: A Generative World Model for Autonomous Driving**<br>[paper](https://arxiv.org/abs/2309.17080) | 2023 | Model | Start | paper | A primary reference for conditioning driving-scene generation on video, text, and vehicle actions. |
| **DriveDreamer: Towards Real-World-Driven World Models for Autonomous Driving**<br>[paper](https://arxiv.org/abs/2309.09777) · [project](https://drivedreamer.github.io/) · [code](https://github.com/JeffWang987/DriveDreamer) | 2023 | Model | Build | paper, project, code | An open driving world-model baseline conditioned on structured traffic information and actions. |
| **GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving**<br>[paper](https://arxiv.org/abs/2503.20523) | 2025 | Model | Deepen | paper | Extends driving world modeling to controllable multi-camera generation; inspect view consistency and conditioning rather than treating video realism as driving safety. |
| **The Waymo World Model: A New Frontier for Autonomous Driving Simulation**<br>[report](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/) | 2026 | Report | Deepen | report | An official account of adapting Genie 3 for driving simulation, including camera and lidar outputs; a system report rather than an open simulator release. |

## Evaluation environments

Controlled environments for measuring prediction, planning, and policy quality.

| Resource | Year | Type | Path | Public artifacts | Why it belongs |
|---|---:|---|---|---|---|
| **Arcade Learning Environment**<br>[paper](https://arxiv.org/abs/1207.4708) · [code](https://github.com/Farama-Foundation/Arcade-Learning-Environment) · [docs](https://ale.farama.org/) | 2012 | Benchmark | Start | paper, benchmark, code, docs | The controlled Atari interface behind many classic world-model and model-based reinforcement-learning comparisons. |
| **DeepMind Control Suite**<br>[paper](https://arxiv.org/abs/1801.00690) · [code](https://github.com/google-deepmind/dm_control) | 2018 | Benchmark | Build | paper, benchmark, code | A standard continuous-control suite for testing visual prediction, latent dynamics, and control under known physics. |
| **Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research**<br>[paper](https://arxiv.org/abs/2310.08710) · [code](https://github.com/waymo-research/waymax) · [docs](https://waymo-research.github.io/waymax/docs/getting_started.html) | 2023 | Benchmark | Build | paper, benchmark, code, docs | A data-driven driving simulator for controlled closed-loop evaluation of agents and learned scene dynamics. |
| **WorldScore: A Unified Evaluation Benchmark for World Generation**<br>[paper](https://arxiv.org/abs/2504.00983) · [project](https://haoyi-duan.github.io/WorldScore/) | 2025 | Benchmark | Deepen | paper, project | Evaluates camera-controlled world generation through controllability, quality, and dynamics; complements control-task benchmarks without establishing policy utility. |
