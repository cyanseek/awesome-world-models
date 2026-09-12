# 精选目录

本文件由 `data/catalog.json` 生成。请不要直接编辑；贡献说明见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。

> 标签只描述公开产物是否可定位，不代表本项目已经复现、认可或验证相关结论。

**目录核对日期:** 2026-09-12

## 控制与规划

用于策略学习、搜索与潜空间规划的世界模型。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **World Models**<br>[论文](https://arxiv.org/abs/1803.10122) · [主页](https://worldmodels.github.io/) · [代码](https://github.com/hardmaru/WorldModelsExperiments) | 2018 | 模型 | 入门 | 论文, 主页, 代码 | 以直观方式介绍压缩动力学学习，以及如何在学习到的模型内部训练控制器。 |
| **PlaNet: Learning Latent Dynamics for Planning from Pixels**<br>[论文](https://arxiv.org/abs/1811.04551) · [主页](https://planetrl.github.io/) · [代码](https://github.com/google-research/planet) | 2018 | 模型 | 入门 | 论文, 主页, 代码 | 奠定从图像学习潜在动力学进行规划的路线，并清楚呈现模型预测控制闭环。 |
| **Dream to Control: Learning Behaviors by Latent Imagination**<br>[论文](https://arxiv.org/abs/1912.01603) · [主页](https://danijar.com/project/dreamer/) · [代码](https://github.com/danijar/dreamer) | 2019 | 模型 | 入门 | 论文, 主页, 代码 | 把路线从在线规划推进到在潜在想象轨迹上进行 actor-critic 学习。 |
| **DreamerV2: Mastering Atari with Discrete World Models**<br>[论文](https://arxiv.org/abs/2010.02193) · [主页](https://danijar.com/project/dreamerv2/) · [代码](https://github.com/danijar/dreamerv2) | 2020 | 模型 | 深入 | 论文, 主页, 代码 | 展示离散潜在状态与想象学习如何扩展到视觉多样的 Atari 任务。 |
| **DreamerV3: Mastering Diverse Domains through World Models**<br>[论文](https://arxiv.org/abs/2301.04104) · [主页](https://danijar.com/project/dreamerv3/) · [代码](https://github.com/danijar/dreamerv3) | 2023 | 模型 | 动手 | 论文, 主页, 代码 | 跨多类任务实现稳健世界模型强化学习的重要通用参考。 |
| **MuZero: Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model**<br>[论文](https://arxiv.org/abs/1911.08265) · [主页](https://deepmind.google/discover/blog/muzero-mastering-go-chess-shogi-and-atari-without-rules/) | 2019 | 模型 | 深入 | 论文, 主页 | 把决策相关潜在动力学与完整观测重建分离，并将其接入树搜索。 |
| **TD-MPC2: Scalable, Robust World Models for Continuous Control**<br>[论文](https://arxiv.org/abs/2310.16828) · [主页](https://www.nicklashansen.com/td-mpc2/) · [代码](https://github.com/nicklashansen/tdmpc2) | 2023 | 模型 | 动手 | 论文, 主页, 代码 | 面向多任务连续控制的实用潜在世界模型基线，并提供公开训练代码。 |
| **Dreamer 4: Training Agents Inside of Scalable World Models**<br>[论文](https://arxiv.org/abs/2509.24527) · [主页](https://danijar.com/project/dreamer4/) | 2025 | 模型 | 深入 | 论文, 主页 | 研究从离线经验出发在视频世界模型内部学习策略，区分想象训练与额外真实环境交互。 |

## 预测表征

在表征空间进行预测、而非重建每个像素的模型。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **I-JEPA: Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture**<br>[论文](https://arxiv.org/abs/2301.08243) · [代码](https://github.com/facebookresearch/ijepa) | 2023 | 模型 | 入门 | 论文, 代码 | 引入抽象表征空间预测，作为像素级重建之外的另一条路线。 |
| **V-JEPA: Revisiting Feature Prediction for Learning Visual Representations from Video**<br>[论文](https://arxiv.org/abs/2404.08471) · [代码](https://github.com/facebookresearch/jepa) | 2024 | 模型 | 深入 | 论文, 代码 | 把联合嵌入预测扩展到视频，并检验潜在预测能否学习有用的运动表征。 |
| **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning**<br>[论文](https://arxiv.org/abs/2506.09985) · [主页](https://ai.meta.com/vjepa/) · [代码](https://github.com/facebookresearch/vjepa2) | 2025 | 模型 | 动手 | 论文, 主页, 代码 | 连接大规模视频预训练、预测与规划，并提供机器人规划评测路径。 |
| **DINO-WM: World Models on Pre-Trained Visual Features Enable Zero-Shot Planning**<br>[论文](https://proceedings.mlr.press/v267/zhou25t.html) · [主页](https://dino-wm.github.io/) · [代码](https://github.com/gaoyuezhou/dino_wm) | 2025 | 模型 | 动手 | 论文, 主页, 代码 | 检验使用预训练视觉特征、而非任务专用像素解码器进行规划的简洁方案。 |
| **A Definition and Roadmap for World Models**<br>[论文](https://arxiv.org/abs/2607.06401) | 2026 | 论文 | 入门 | 论文 | 2026 年 7 月观点文章，梳理世界模型研究的定义、预测目标和发展阶段。 |

## 交互式视频世界

由动作、提示或玩家输入驱动的生成式环境。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **VideoGPT: Video Generation using VQ-VAE and Transformers**<br>[论文](https://arxiv.org/abs/2104.10157) · [主页](https://wilson1yan.github.io/videogpt/index.html) · [代码](https://github.com/wilson1yan/VideoGPT) | 2021 | 模型 | 入门 | 论文, 主页, 代码 | 学习离散视频 token 的清晰自回归基线，是理解动作条件交互世界的前置参考。 |
| **Genie: Generative Interactive Environments**<br>[论文](https://arxiv.org/abs/2402.15391) · [主页](https://deepmind.google/research/publications/60474/) | 2024 | 模型 | 入门 | 论文, 主页 | 展示如何从无动作标注的互联网视频学习可由动作控制的平台游戏环境。 |
| **Genie 2: A Large-Scale Foundation World Model**<br>[报告](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | 2024 | 报告 | 深入 | 报告 | 关于从单张提示图像生成多样可交互 3D 环境的一手系统报告。 |
| **Video Generation Models as World Simulators**<br>[报告](https://openai.com/index/video-generation-models-as-world-simulators/) | 2024 | 报告 | 深入 | 报告 | 具有影响力的一手技术论述，提出从世界模拟视角理解大规模视频生成。 |
| **GameNGen: Diffusion Models Are Real-Time Game Engines**<br>[论文](https://arxiv.org/abs/2408.14837) · [主页](https://gamengen.github.io/) | 2024 | 模型 | 深入 | 论文, 主页 | 使用扩散模型进行实时动作条件游戏模拟的集中案例。 |
| **DIAMOND: Diffusion for World Modeling: Visual Details Matter in Atari**<br>[论文](https://arxiv.org/abs/2405.12399) · [主页](https://diamond-wm.github.io/) · [代码](https://github.com/eloialonso/diamond) | 2024 | 模型 | 动手 | 论文, 主页, 代码 | 开放的扩散世界模型，包含智能体学习实验与可检查的代码路径。 |
| **Oasis: A Universe in a Transformer**<br>[报告](https://oasis-model.github.io/) · [代码](https://github.com/etched-ai/open-oasis) · [权重](https://huggingface.co/Etched/oasis-500m) | 2024 | 模型 | 动手 | 报告, 代码, 权重 | 开放的实时动作条件 Minecraft 世界模型，适合端到端检查交互式生成。 |
| **Cosmos World Foundation Model Platform for Physical AI**<br>[论文](https://arxiv.org/abs/2501.03575) · [主页](https://www.nvidia.com/en-us/ai/cosmos/) · [代码](https://github.com/NVIDIA/Cosmos) | 2025 | 模型 | 动手 | 论文, 主页, 代码 | 面向物理 AI 视频生成、token 化与防护的开放平台，并发布代码和权重。 |
| **Genie 3: A New Frontier for World Models**<br>[报告](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) | 2025 | 报告 | 深入 | 报告 | 实时可控生成环境的官方报告，适合研究交互和一致性限制；不据此推断训练代码或权重已公开。 |
| **LingBot-World: Advancing Open-source World Models**<br>[论文](https://arxiv.org/abs/2601.20540) · [代码](https://github.com/Robbyant/lingbot-world) | 2026 | 模型 | 动手 | 论文, 代码 | 面向可控视频模拟的开放世界模型代码库；应分别考察时间一致性、动作控制和视觉质量。 |
| **Cosmos-Predict2.5: World Simulation with Video Foundation Models for Physical AI**<br>[论文](https://arxiv.org/abs/2511.00062) · [代码](https://github.com/NVIDIA-Cosmos/cosmos-predict2.5) | 2025 | 模型 | 动手 | 论文, 代码 | 统一文本、图像和视频条件的世界模拟，适合比较物理 AI 流程中的条件接口与预测保真度。 |

## 机器人

用于机器人数据生成、规划或策略学习的预测模型。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **UniSim: Learning Interactive Real-World Simulators**<br>[论文](https://arxiv.org/abs/2310.06114) · [主页](https://universal-simulator.github.io/) | 2023 | 模型 | 入门 | 论文, 主页 | 把生成式视频模型作为具身智能体与策略评测的交互模拟器。 |
| **RoboDreamer: Learning Compositional World Models for Robot Imagination**<br>[论文](https://proceedings.mlr.press/v235/zhou24f.html) · [主页](https://robovideo.github.io/) · [代码](https://github.com/rainbow979/robodreamer) | 2024 | 模型 | 动手 | 论文, 主页, 代码 | 使用语言引导的视频预测进行组合式机器人规划，并公开实现供检查。 |
| **Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation**<br>[论文](https://arxiv.org/abs/2508.05635) · [主页](https://genie-envisioner.github.io/) · [代码](https://github.com/AgibotTech/Genie-Envisioner-V1) | 2025 | 模型 | 动手 | 论文, 主页, 代码 | 在可公开检查的平台中结合预测视频、策略学习与机器人数据生成。 |
| **LingBot-VA: Causal World Modeling for Robot Control**<br>[论文](https://arxiv.org/abs/2601.21998) · [代码](https://github.com/Robbyant/lingbot-va) | 2026 | 模型 | 动手 | 论文, 代码 | 联合因果视频动作建模把未来预测与机器人控制连接起来，适合在同一评测设置下对照动作结果与视觉预测。 |
| **SyncWorld: Visual Calibration Enables World Models as Zero-Shot Simulators**<br>[论文](https://arxiv.org/abs/2609.09155) | 2026 | 模型 | 深入 | 论文 | 2026 年 9 月预印本，通过视觉校准指定不同配置的动作到图像映射，适合核对零样本模拟所依赖的上下文条件。 |

## 自动驾驶

面向驾驶场景的学习式模拟器与未来预测模型。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **GAIA-1: A Generative World Model for Autonomous Driving**<br>[论文](https://arxiv.org/abs/2309.17080) | 2023 | 模型 | 入门 | 论文 | 以视频、文本和车辆动作作为条件生成驾驶场景的主要参考。 |
| **DriveDreamer: Towards Real-World-Driven World Models for Autonomous Driving**<br>[论文](https://arxiv.org/abs/2309.09777) · [主页](https://drivedreamer.github.io/) · [代码](https://github.com/JeffWang987/DriveDreamer) | 2023 | 模型 | 动手 | 论文, 主页, 代码 | 以结构化交通信息和动作作为条件的开放驾驶世界模型基线。 |
| **GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving**<br>[论文](https://arxiv.org/abs/2503.20523) | 2025 | 模型 | 深入 | 论文 | 把驾驶世界建模扩展到可控多相机生成；应关注视角一致性和条件控制，不把视频逼真等同于驾驶安全。 |
| **The Waymo World Model: A New Frontier for Autonomous Driving Simulation**<br>[报告](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/) | 2026 | 报告 | 深入 | 报告 | 官方介绍将 Genie 3 适配为驾驶模拟器并生成相机和激光雷达输出；属于系统报告，不标注为开放模拟器。 |

## 评测环境

用于衡量预测、规划与策略质量的受控环境。

| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |
|---|---:|---|---|---|---|
| **Arcade Learning Environment**<br>[论文](https://arxiv.org/abs/1207.4708) · [代码](https://github.com/Farama-Foundation/Arcade-Learning-Environment) · [文档](https://ale.farama.org/) | 2012 | 基准 | 入门 | 论文, 基准, 代码, 文档 | 许多经典世界模型与基于模型强化学习比较所使用的受控 Atari 接口。 |
| **DeepMind Control Suite**<br>[论文](https://arxiv.org/abs/1801.00690) · [代码](https://github.com/google-deepmind/dm_control) | 2018 | 基准 | 动手 | 论文, 基准, 代码 | 标准连续控制套件，可在已知物理系统中测试视觉预测、潜在动力学与控制。 |
| **Waymax: An Accelerated, Data-Driven Simulator for Large-Scale Autonomous Driving Research**<br>[论文](https://arxiv.org/abs/2310.08710) · [代码](https://github.com/waymo-research/waymax) · [文档](https://waymo-research.github.io/waymax/docs/getting_started.html) | 2023 | 基准 | 动手 | 论文, 基准, 代码, 文档 | 数据驱动的驾驶模拟器，用于受控闭环评测智能体与学习式场景动力学。 |
| **WorldScore: A Unified Evaluation Benchmark for World Generation**<br>[论文](https://arxiv.org/abs/2504.00983) · [主页](https://haoyi-duan.github.io/WorldScore/) | 2025 | 基准 | 深入 | 论文, 主页 | 从可控性、质量和动态三个方面评估相机控制的世界生成，可补充控制任务基准，但不直接证明策略收益。 |
