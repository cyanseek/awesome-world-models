# Awesome World Models：世界模型精选指南

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![目录检查](https://github.com/cyanseek/awesome-world-models/actions/workflows/ci.yml/badge.svg)](https://github.com/cyanseek/awesome-world-models/actions/workflows/ci.yml)
[![链接检查](https://github.com/cyanseek/awesome-world-models/actions/workflows/links.yml/badge.svg)](https://github.com/cyanseek/awesome-world-models/actions/workflows/links.yml)
[![CC0](https://img.shields.io/badge/license-CC0--1.0-blue.svg)](LICENSE)

**面向学习动力学、预测表征、交互式模拟器与评测的决策优先双语指南。** 它帮助你选择一条概念脉络和一个可检查实验，而不是把每个视频生成器都直接称为世界模型。

[English](README.md) · [搜索目录](https://cyanseek.github.io/awesome-world-models/) · [浏览全部 37 项](CATALOG.zh-CN.md) · [使用 JSON 数据](data/catalog.json)

## 为什么做这份指南

世界模型资源横跨强化学习、表征学习、视频生成、机器人和自动驾驶。Awesome World Models 把这些边界转化为可用路径：

- **应该从哪里开始？** 每项都标记为`入门`、`深入`或`动手`。
- **它承担什么角色？** 分类明确分开控制、预测表征、交互视频、机器人、驾驶与评测。
- **有哪些产物可检查？** 论文、代码、权重、基准和文档标签说明公开产物。
- **为什么值得收录？** 每项都有简短且中英文对应的收录理由。
- **怎样找到一条路径？** 无依赖网页同时检索中英文，并生成可分享的筛选链接。

产物标签只是可用性元数据，不代表本项目已经复现、认可或验证其主张。详见[收录契约](docs/CURATION.zh-CN.md)。

## 10 分钟开始

| 如果你想…… | 从这里开始 | 接着看 |
|---|---|---|
| 理解经典潜在动力学闭环 | [World Models](https://arxiv.org/abs/1803.10122) | PlaNet → Dreamer → DreamerV3 |
| 不重建每个像素也能规划 | [MuZero](https://arxiv.org/abs/1911.08265) | TD-MPC2 → DINO-WM |
| 学习预测式视觉表征 | [I-JEPA](https://arxiv.org/abs/2301.08243) | V-JEPA → V-JEPA 2 |
| 研究交互式生成环境 | [Genie](https://arxiv.org/abs/2402.15391) | GameNGen → DIAMOND → Oasis |
| 连接预测与机器人行为 | [UniSim](https://arxiv.org/abs/2310.06114) | RoboDreamer → Genie Envisioner |
| 研究驾驶世界模拟 | [GAIA-1](https://arxiv.org/abs/2309.17080) | DriveDreamer → Waymax |

阅读每一行时都应追问：模型预测什么、条件是什么、动作怎样改变未来、最终评测哪一种决策。

## 继续阅读近期研究

| 问题 | 阅读路线 |
|---|---|
| 哪种定义适合我的实验？ | [世界模型定义与路线图](https://arxiv.org/abs/2607.06401) → 选择预测目标和评测明确的研究方向。 |
| 模型能否支持学习与控制？ | [Dreamer 4](https://arxiv.org/abs/2509.24527) → [LingBot-VA](https://arxiv.org/abs/2601.21998) → [SyncWorld](https://arxiv.org/abs/2609.09155)。 |
| 怎样评估生成世界？ | [Genie 3](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) 和 [Cosmos-Predict2.5](https://arxiv.org/abs/2511.00062) → [WorldScore](https://arxiv.org/abs/2504.00983)。 |
| 驾驶模拟有哪些变化？ | [GAIA-2](https://arxiv.org/abs/2503.20523) → [Waymo World Model](https://waymo.com/blog/2026/02/the-waymo-world-model-a-new-frontier-for-autonomous-driving-simulation/)，核对条件输入与传感器输出。 |

SyncWorld 是 2026 年 9 月预印本。Genie 3 和 Waymo World Model 属于官方系统报告，不据此推断已有开放模拟器。WorldScore 评估生成质量，控制收益仍需要下游任务证据。

## 探索目录

- **[可分享的资源阅读卡](https://cyanseek.github.io/awesome-world-models/resources/)**：每项资源都有独立页面、中英推荐理由和一手链接，无需 JavaScript 即可阅读。
- **[目录更新](https://cyanseek.github.io/awesome-world-models/updates.html) · [Atom 订阅](https://cyanseek.github.io/awesome-world-models/updates.xml)**：持续查看有日期的新收录和纠错；目录维护日期与论文发表日期分开记录。
- **[可搜索网页目录](https://cyanseek.github.io/awesome-world-models/)：** 即时双语搜索、可分享筛选条件、移动端友好且不使用分析追踪。
- **[中文目录](CATALOG.zh-CN.md)：** 按研究方向分组的全部条目。
- **[English catalog](CATALOG.md)：** 对应的英文条目和产物标签。
- **[机器可读 JSON](data/catalog.json)：** 稳定的 `1.0.0` [Schema](data/catalog.schema.json)，可供 notebook、Agent 和下游工具使用。

目录有意保持紧凑。大范围论文时间线仍然有价值，请查看[相关目录](#相关目录)。

## 学习路径

### 阅读者：区分几种主要含义

1. 阅读 **World Models**、**PlaNet** 与 **Dreamer**，理解用于控制的潜在动力学。
2. 阅读 **MuZero**，理解只预测决策相关量、而不预测完整观测的模型。
3. 阅读 **I-JEPA → V-JEPA → V-JEPA 2**，理解预测表征学习。
4. 对比 **Genie**、**GameNGen** 与 **DIAMOND** 这些动作条件视觉模拟器。
5. 把“视频生成就是世界模拟”视为需要检验的研究主张，而不是默认定义。

### 开发者：建立受控基线

1. 选择 **ALE** 或 **DeepMind Control Suite** 等一个环境，并记录其观测/动作契约。
2. 扩大数据或模型之前，先复现一个小型预测基线。
3. 分别评测多步预测与下游控制；画面逼真不能证明动力学有用。
4. 增加忽略动作或历史的负面对照，检验模型是否真正使用了声称的条件。
5. 把外部仓库视为不可信输入：运行前先检查，并使用隔离环境。

### 评测者：核验一项世界模型主张

1. 明确状态、观测、动作、转移目标、时域和不确定性。
2. 分开看待开环视觉质量、交互一致性、规划价值与策略表现。
3. 检查评测是否包含干预，还是只有被动视频预测。
4. 比较数字之前，对齐模拟器、数据集和协议。
5. 独立核对代码、权重、数据与精确评测资产。

## 范围与标签

当一项资源学习或评测环境动力学、预测状态表征、动作条件未来或决策相关转移模型时，才属于本目录。通用视频生成器不会仅因为画面运动合理就被收录；它必须与交互、预测、规划、控制或领域定义争论有具体联系。

| 标签 | 含义 |
|---|---|
| `入门` | 适合第一次接触主要概念，但不一定容易复现。 |
| `深入` | 建议掌握基础后阅读，聚焦更窄的设计或边界问题。 |
| `动手` | 有支持实际检查或实现的公开产物。 |
| `代码`、`权重`、`基准`、`文档` | 存在对应公开定位链接；可获得不代表正确、可复现或许可证兼容。 |

本目录最近一次核对日期是 **2026-09-12**。链接可访问只说明资源能够定位，不能验证论文结论。

## 参与贡献

欢迎高信号的纠错与新增建议。请先阅读 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)，再使用[资源建议](https://github.com/cyanseek/awesome-world-models/issues/new?template=resource.yml)或[纠错](https://github.com/cyanseek/awesome-world-models/issues/new?template=correction.yml)表单。

修改目录时运行：

```bash
python scripts/validate_catalog.py
python scripts/render_catalog.py
python -m unittest discover -s tests -v
```

请提供一手链接、具体收录理由，以及相互对应的中英文摘要。不要只因为作者或二手来源使用了“世界模型”一词就给系统贴上该标签。

## 相关目录

- [Awesome World Models](https://github.com/knightnemo/Awesome-World-Models) — 横跨强化学习、机器人、驾驶与视频的大范围论文时间线。
- [Learning to Model the World](https://github.com/JiahuaDong/Awesome-World-Models) — 按世界模型综述分类组织的资源。
- [Awesome VLA & WAM](https://github.com/DravenALG/awesome-vla-wam) — 连接世界动作模型与 VLA 系统的机器人方向列表。
- [Awesome VLA](https://github.com/cyanseek/awesome-vla) — 面向视觉-语言-动作系统的配套决策指南。
- [Awesome Embodied AI](https://github.com/fendouai/awesome-embodied-ai) — 补充机器人方向的世界模型、仿真工具、数据集与评测基准。

## 许可证

[CC0 1.0 Universal](LICENSE)。各论文、代码库、数据集、名称和商标仍受其各自所有者与许可证约束。
