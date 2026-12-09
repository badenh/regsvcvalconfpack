"""Data source fetchers.

Authoritative inputs are produced by sibling projects and are not duplicated here:

- awsctrlcat (https://github.com/badenh/awsctrlcat) provides region <-> control
  availability snapshots under `data/snapshots/<YYYY-MM-DD>/` with `latest.json`
  as the pointer. Files consumed: `region_index.json`, `controls.json`,
  `region_metadata.json`, `manifest.json`.
- awsconfpackrulelens-builder (https://github.com/badenh/awsconfpackrulelens-builder)
  provides `dist/managed_packs.json`, a catalogue of AWS-managed Conformance
  Packs with their rule SourceIdentifiers. Used for pack lookup by slug/id.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

CTRLCAT_RAW_BASE = "https://raw.githubusercontent.com/badenh/awsctrlcat/main"
BUILDER_RAW_BASE = "https://raw.githubusercontent.com/badenh/awsconfpackrulelens-builder/main"

DEFAULT_CACHE = Path(os.environ.get("REGSVCVALCONFPACK_CACHE", Path.home() / ".cache" / "regsvcvalconfpack"))


def _cache_path(url: str, cache_dir: Path) -> Path:
    h = hashlib.sha256(url.encode()).hexdigest()[:16]
    name = Path(urlparse(url).path).name or "blob"
    return cache_dir / f"{h}-{name}"


def fetch(url: str, cache_dir: Path = DEFAULT_CACHE, ttl: int = 24 * 3600) -> bytes:
    """Fetch URL with a simple on-disk cache. Returns raw bytes."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    p = _cache_path(url, cache_dir)
    if p.exists() and (time.time() - p.stat().st_mtime) < ttl:
        return p.read_bytes()
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    p.write_bytes(r.content)
    return r.content


def read_input(path_or_url: str, cache_dir: Path = DEFAULT_CACHE) -> tuple[bytes, str]:
    """Load Conformance Pack content from local path or URL. Returns (bytes, source_label)."""
    if path_or_url.startswith(("http://", "https://")):
        return fetch(path_or_url, cache_dir), path_or_url
    p = Path(path_or_url)
    return p.read_bytes(), str(p.resolve())


@dataclass
class CtrlCatSnapshot:
    snapshot_date: str
    sealed_at: str
    region_index: dict[str, list[str]]
    region_metadata: list[dict[str, Any]]
    controls: list[dict[str, Any]]
    manifest: dict[str, Any]
    source: str  # where it was loaded from
    service_index: dict[str, list[str]] | None = None

    def alias_to_arn(self) -> dict[str, str]:
        out: dict[str, str] = {}
        for c in self.controls:
            arn = c.get("Arn")
            if not arn:
                continue
            for alias in c.get("Aliases") or []:
                # Aliases are AWS Config managed-rule SourceIdentifiers (e.g. S3_BUCKET_PUBLIC_READ_PROHIBITED).
                out[alias] = arn
        return out

    def regions(self) -> list[str]:
        return sorted(self.region_index.keys())


def load_ctrlcat(snapshot_dir: str | None = None, cache_dir: Path = DEFAULT_CACHE) -> CtrlCatSnapshot:
    """Load an awsctrlcat snapshot.

    If `snapshot_dir` is a local path, read from disk. Otherwise, resolve
    `latest.json` from the GitHub raw endpoint and fetch files remotely.
    """
    if snapshot_dir and Path(snapshot_dir).exists():
        root = Path(snapshot_dir)
        latest_date = root.name
        # If pointed at the data/ dir, resolve latest snapshot.
        if (root / "latest.json").exists():
            latest = json.loads((root / "latest.json").read_text())
            latest_date = latest["snapshot"]
            root = root / "snapshots" / latest_date

        def L(name: str) -> Any:
            return json.loads((root / name).read_text())

        manifest = L("manifest.json")
        try:
            svc_idx = L("service_index.json")
        except FileNotFoundError:
            svc_idx = None
        return CtrlCatSnapshot(
            snapshot_date=manifest.get("snapshot_date", latest_date),
            sealed_at=manifest.get("sealed_at", ""),
            region_index=L("region_index.json"),
            region_metadata=L("region_metadata.json"),
            controls=L("controls.json"),
            manifest=manifest,
            source=str(root),
            service_index=svc_idx,
        )

    # Remote
    latest = json.loads(fetch(f"{CTRLCAT_RAW_BASE}/data/latest.json", cache_dir))
    date = latest["snapshot"]
    base = f"{CTRLCAT_RAW_BASE}/data/snapshots/{date}"

    def R(name: str) -> Any:
        return json.loads(fetch(f"{base}/{name}", cache_dir))

    manifest = R("manifest.json")
    try:
        svc_idx = R("service_index.json")
    except Exception:
        svc_idx = None
    return CtrlCatSnapshot(
        snapshot_date=manifest.get("snapshot_date", date),
        sealed_at=manifest.get("sealed_at", latest.get("sealed_at", "")),
        region_index=R("region_index.json"),
        region_metadata=R("region_metadata.json"),
        controls=R("controls.json"),
        manifest=manifest,
        source=base,
        service_index=svc_idx,
    )


def load_managed_packs(cache_dir: Path = DEFAULT_CACHE) -> dict[str, Any]:
    """Load managed-pack catalogue from awsconfpackrulelens-builder."""
    return json.loads(fetch(f"{BUILDER_RAW_BASE}/dist/managed_packs.json", cache_dir))


def load_builder_rules(
    local_path: str | None = None,
    cache_dir: Path = DEFAULT_CACHE,
) -> dict[str, Any]:
    """Load rule catalogue from awsconfpackrulelens-builder (`dist/rules.json`).

    Supplies rule->scope mapping used for the service-inference fallback.
    """
    if local_path:
        p = Path(local_path)
        if p.is_dir():
            p = p / "dist" / "rules.json"
        return json.loads(p.read_text())
    return json.loads(fetch(f"{BUILDER_RAW_BASE}/dist/rules.json", cache_dir))
