# 参与 Awesome World Models

感谢你帮助这份指南保持精炼、实用、双语且可审计。

[English guide](CONTRIBUTING.md)

## 建议资源之前

一项资源应同时满足：

1. 直接帮助读者理解或评测学习动力学、预测表征、动作条件未来、规划或控制；
2. 至少有一个公开的一手定位链接：作者论文页、官方主页、官方仓库、基准、权重或文档；
3. 说明预测对象、预测条件，以及支持的决策或评测；
4. 中英文摘要表达相同主张；
5. 产物标签只说明公开可定位的内容，不声称已经复现或验证正确性。

大幅修改分类之前，请先使用 Issue 表单提出资源建议或纠错。

## 修改目录

`data/catalog.json` 是唯一数据源。保持现有格式，并把条目放到最具体的方向中。

条目必填字段：

- `id`：稳定的小写 kebab-case 标识符；
- `title`、`year`、`kind`、`track` 和 `level`；
- `summary_en` 与 `summary_zh`；
- `artifacts`：公开产物可用性标签；
- `links`：HTTPS 一手或官方定位链接。

然后重新生成并测试：

```bash
python scripts/validate_catalog.py
python scripts/render_catalog.py
python -m unittest discover -s tests -v
```

不要手工修改 `CATALOG.md`、`CATALOG.zh-CN.md` 或 `site/catalog.json`。

## 写作风格

- 用一句精确的话说明资源为什么值得收录；
- 优先使用中性、可核查的语言，不用夸张最高级；
- 不要把视频合理、视觉逼真、规划价值和物理正确性视为同一件事；
- 除非一手项目或作者明确说明，否则不要推断某仓库是官方仓库；
- 不复制论文摘要或其他目录的描述；
- 保持中英文含义一致。

## Pull Request 检查清单

- 一手链接可访问且使用 HTTPS；
- 条目没有以其他名称重复收录；
- 中英文摘要齐全且含义一致；
- 生成文件已经更新；
- 测试通过；
- 不包含下载的论文、模型文件、凭据、日志或私有路径。

提交贡献即表示你同意以 [CC0 1.0](LICENSE) 发布该贡献。
