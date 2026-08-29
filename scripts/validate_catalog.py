#!/usr/bin/env python3
"""Validate the public catalog using only the Python standard library."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.json"
SITE_CATALOG = ROOT / "site" / "catalog.json"

ROOT_KEYS = {"schema_version", "project", "tracks", "items"}
PROJECT_KEYS = {"slug", "title", "title_zh", "description", "description_zh", "updated"}
TRACK_KEYS = {"id", "label_en", "label_zh", "description_en", "description_zh"}
ITEM_KEYS = {
    "id",
    "title",
    "year",
    "kind",
    "track",
    "level",
    "summary_en",
    "summary_zh",
    "artifacts",
    "links",
}
LINK_KEYS = {"label", "url"}
KINDS = {"benchmark", "dataset", "method", "model", "paper", "report", "tool"}
LEVELS = {"start", "deepen", "build"}
ARTIFACTS = {
    "benchmark",
    "dataset",
    "docs",
    "paper",
    "project",
    "public-code",
    "report",
    "weights",
}
LINK_LABELS = {"code", "data", "docs", "paper", "project", "report", "weights"}
ARTIFACT_LINK = {
    "benchmark": "code",
    "dataset": "data",
    "docs": "docs",
    "paper": "paper",
    "project": "project",
    "public-code": "code",
    "report": "report",
    "weights": "weights",
}


def _exact_keys(value: dict[str, object], expected: set[str], where: str) -> list[str]:
    actual = set(value)
    errors = []
    if missing := sorted(expected - actual):
        errors.append(f"{where}: missing keys: {', '.join(missing)}")
    if extra := sorted(actual - expected):
        errors.append(f"{where}: unknown keys: {', '.join(extra)}")
    return errors


def validate(data: object) -> list[str]:
    errors: list[str] = []
    # A contributor east of UTC can legitimately be on the next calendar day.
    latest_valid_date = datetime.now(UTC).date() + timedelta(days=1)
    if not isinstance(data, dict):
        return ["catalog root must be an object"]
    errors.extend(_exact_keys(data, ROOT_KEYS, "catalog"))
    if errors:
        return errors
    if data["schema_version"] != "1.0.0":
        errors.append("schema_version must be 1.0.0")

    project = data["project"]
    if not isinstance(project, dict):
        errors.append("project must be an object")
        return errors
    errors.extend(_exact_keys(project, PROJECT_KEYS, "project"))
    try:
        updated = date.fromisoformat(str(project.get("updated", "")))
        if updated > latest_valid_date:
            errors.append("project.updated cannot be in the future")
    except ValueError:
        errors.append("project.updated must be an ISO date")

    tracks = data["tracks"]
    if not isinstance(tracks, list) or not tracks:
        errors.append("tracks must be a non-empty list")
        return errors
    track_ids: set[str] = set()
    for index, track in enumerate(tracks):
        where = f"tracks[{index}]"
        if not isinstance(track, dict):
            errors.append(f"{where}: must be an object")
            continue
        errors.extend(_exact_keys(track, TRACK_KEYS, where))
        track_id = track.get("id")
        if not isinstance(track_id, str) or not track_id:
            errors.append(f"{where}.id must be a non-empty string")
        elif track_id in track_ids:
            errors.append(f"{where}.id is duplicated: {track_id}")
        else:
            track_ids.add(track_id)
        for field in TRACK_KEYS - {"id"}:
            if not isinstance(track.get(field), str) or not track[field].strip():
                errors.append(f"{where}.{field} must be a non-empty string")

    items = data["items"]
    if not isinstance(items, list) or len(items) < 20:
        errors.append("items must contain at least 20 curated entries")
        return errors
    ids: set[str] = set()
    track_counts = dict.fromkeys(track_ids, 0)
    for index, item in enumerate(items):
        where = f"items[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{where}: must be an object")
            continue
        errors.extend(_exact_keys(item, ITEM_KEYS, where))
        item_id = item.get("id")
        if not isinstance(item_id, str) or not item_id:
            errors.append(f"{where}.id must be a non-empty string")
        elif item_id in ids:
            errors.append(f"{where}.id is duplicated: {item_id}")
        else:
            ids.add(item_id)
        if item.get("kind") not in KINDS:
            errors.append(f"{where}.kind is not supported: {item.get('kind')}")
        if item.get("level") not in LEVELS:
            errors.append(f"{where}.level is not supported: {item.get('level')}")
        track_id = item.get("track")
        if track_id not in track_ids:
            errors.append(f"{where}.track is unknown: {track_id}")
        else:
            track_counts[track_id] += 1
        year = item.get("year")
        if not isinstance(year, int) or not 1990 <= year <= latest_valid_date.year:
            errors.append(f"{where}.year is outside the supported range")
        for field in ("title", "summary_en", "summary_zh"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{where}.{field} must be a non-empty string")

        artifacts = item.get("artifacts")
        if not isinstance(artifacts, list) or not artifacts:
            errors.append(f"{where}.artifacts must be a non-empty list")
            artifacts = []
        elif len(artifacts) != len(set(artifacts)):
            errors.append(f"{where}.artifacts contains duplicates")
        for artifact in artifacts:
            if artifact not in ARTIFACTS:
                errors.append(
                    f"{where}.artifacts contains unsupported value: {artifact}"
                )

        links = item.get("links")
        if not isinstance(links, list) or not links:
            errors.append(f"{where}.links must be a non-empty list")
            links = []
        labels: set[str] = set()
        urls: set[str] = set()
        for link_index, link in enumerate(links):
            link_where = f"{where}.links[{link_index}]"
            if not isinstance(link, dict):
                errors.append(f"{link_where} must be an object")
                continue
            errors.extend(_exact_keys(link, LINK_KEYS, link_where))
            label = link.get("label")
            url = link.get("url")
            if label not in LINK_LABELS:
                errors.append(f"{link_where}.label is not supported: {label}")
            elif label in labels:
                errors.append(f"{where} repeats link label: {label}")
            else:
                labels.add(label)
            if not isinstance(url, str):
                errors.append(f"{link_where}.url must be a string")
            else:
                parsed = urlparse(url)
                if parsed.scheme != "https" or not parsed.netloc:
                    errors.append(f"{link_where}.url must be an absolute HTTPS URL")
                if url in urls:
                    errors.append(f"{where} repeats URL: {url}")
                urls.add(url)
        for artifact in artifacts:
            expected_label = ARTIFACT_LINK.get(artifact)
            if expected_label and expected_label not in labels:
                errors.append(
                    f"{where}: artifact {artifact!r} requires a {expected_label!r} link"
                )

    for track_id, count in track_counts.items():
        if count < 2:
            errors.append(f"track {track_id!r} must contain at least two entries")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-site-copy",
        action="store_true",
        help="also require site/catalog.json to be byte-identical",
    )
    args = parser.parse_args()
    try:
        data = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"catalog could not be read: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if args.check_site_copy:
        if not SITE_CATALOG.exists():
            errors.append("site/catalog.json is missing; run scripts/render_catalog.py")
        elif SITE_CATALOG.read_bytes() != CATALOG.read_bytes():
            errors.append("site/catalog.json is stale; run scripts/render_catalog.py")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        f"Catalog valid: {len(data['items'])} entries across {len(data['tracks'])} tracks"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
