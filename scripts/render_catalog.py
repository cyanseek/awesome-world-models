#!/usr/bin/env python3
"""Render bilingual Markdown catalogs and the static-site data copy."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from render_discovery import sync_discovery

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "catalog.json"
TARGETS = {"en": ROOT / "CATALOG.md", "zh": ROOT / "CATALOG.zh-CN.md"}
SITE_COPY = ROOT / "site" / "catalog.json"

LEVELS = {
    "en": {"start": "Start", "deepen": "Deepen", "build": "Build"},
    "zh": {"start": "入门", "deepen": "深入", "build": "动手"},
}
KINDS = {
    "en": {
        "benchmark": "Benchmark",
        "dataset": "Dataset",
        "method": "Method",
        "model": "Model",
        "paper": "Paper",
        "report": "Report",
        "tool": "Tool",
    },
    "zh": {
        "benchmark": "基准",
        "dataset": "数据集",
        "method": "方法",
        "model": "模型",
        "paper": "论文",
        "report": "报告",
        "tool": "工具",
    },
}
ARTIFACTS = {
    "en": {
        "benchmark": "benchmark",
        "dataset": "data",
        "docs": "docs",
        "paper": "paper",
        "project": "project",
        "public-code": "code",
        "report": "report",
        "weights": "weights",
    },
    "zh": {
        "benchmark": "基准",
        "dataset": "数据",
        "docs": "文档",
        "paper": "论文",
        "project": "主页",
        "public-code": "代码",
        "report": "报告",
        "weights": "权重",
    },
}
LINKS = {
    "en": {
        "code": "code",
        "data": "data",
        "docs": "docs",
        "paper": "paper",
        "project": "project",
        "report": "report",
        "weights": "weights",
    },
    "zh": {
        "code": "代码",
        "data": "数据",
        "docs": "文档",
        "paper": "论文",
        "project": "主页",
        "report": "报告",
        "weights": "权重",
    },
}


def escape(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def render(data: dict[str, object], language: str) -> str:
    project = data["project"]
    tracks = data["tracks"]
    items = data["items"]
    zh = language == "zh"
    title = "精选目录" if zh else "Curated catalog"
    generated = (
        "本文件由 `data/catalog.json` 生成。请不要直接编辑；贡献说明见 [CONTRIBUTING.zh-CN.md](CONTRIBUTING.zh-CN.md)。"
        if zh
        else "This file is generated from `data/catalog.json`. Do not edit it directly; see [CONTRIBUTING.md](CONTRIBUTING.md)."
    )
    caveat = (
        "标签只描述公开产物是否可定位，不代表本项目已经复现、认可或验证相关结论。"
        if zh
        else "Artifact labels describe what can be located publicly; they do not mean this project reproduced, endorsed, or verified the associated claims."
    )
    updated_label = "目录核对日期" if zh else "Catalog reviewed"
    lines = [
        f"# {title}",
        "",
        generated,
        "",
        f"> {caveat}",
        "",
        f"**{updated_label}:** {project['updated']}",
        "",
    ]
    for track in tracks:
        track_id = track["id"]
        label = track["label_zh" if zh else "label_en"]
        description = track["description_zh" if zh else "description_en"]
        lines.extend([f"## {label}", "", str(description), ""])
        if zh:
            lines.extend(
                [
                    "| 资源 | 年份 | 类型 | 路径 | 公开产物 | 推荐理由 |",
                    "|---|---:|---|---|---|---|",
                ]
            )
        else:
            lines.extend(
                [
                    "| Resource | Year | Type | Path | Public artifacts | Why it belongs |",
                    "|---|---:|---|---|---|---|",
                ]
            )
        for item in (entry for entry in items if entry["track"] == track_id):
            links = " · ".join(
                f"[{LINKS[language][link['label']]}]({link['url']})"
                for link in item["links"]
            )
            resource = f"**{escape(item['title'])}**<br>{links}"
            artifacts = ", ".join(
                ARTIFACTS[language][value] for value in item["artifacts"]
            )
            summary = item["summary_zh" if zh else "summary_en"]
            lines.append(
                "| "
                + " | ".join(
                    [
                        resource,
                        str(item["year"]),
                        KINDS[language][item["kind"]],
                        LEVELS[language][item["level"]],
                        artifacts,
                        escape(summary),
                    ]
                )
                + " |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="fail if generated files are stale"
    )
    args = parser.parse_args()
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    expected = {language: render(data, language) for language in TARGETS}
    stale: list[Path] = []
    for language, target in TARGETS.items():
        if args.check:
            if (
                not target.exists()
                or target.read_text(encoding="utf-8") != expected[language]
            ):
                stale.append(target)
        else:
            target.write_text(expected[language], encoding="utf-8")
    if args.check:
        if not SITE_COPY.exists() or SITE_COPY.read_bytes() != SOURCE.read_bytes():
            stale.append(SITE_COPY)
    else:
        SITE_COPY.parent.mkdir(parents=True, exist_ok=True)
        SITE_COPY.write_bytes(SOURCE.read_bytes())
    stale.extend(sync_discovery(ROOT, data, args.check))
    if stale:
        for path in stale:
            print(f"STALE: {path.relative_to(ROOT)}", file=sys.stderr)
        return 1
    verb = "Checked" if args.check else "Rendered"
    print(f"{verb} catalogs, resource pages, update feed, and sitemap")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
