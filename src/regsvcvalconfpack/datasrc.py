"""Data source fetchers.

The scoring data is produced by two sibling projects which are *not* bundled
into this tool and may not be publicly visible:

- awsctrlcat (https://github.com/badenh/awsctrlcat) emits daily snapshots of
  AWS Control Catalog data. Files consumed: `manifest.json`,
  `region_index.json`, `region_metadata.json`, `controls.json`,
  `service_index.json`.
- awsconfpackrulelens-builder
  (https://github.com/badenh/awsconfpackrulelens-builder) emits
  `dist/rules.json`, a catalogue of Config managed rules with CFN scope info
  used as the service-inference fallback.

To decouple the public tool from the (currently private) data producers,
periodic snapshots are bundled into GitHub Releases on *this* repository
(`badenh/regsvcvalconfpack`) as `data-bundle-YYYY-MM-DD.tar.gz` assets. The
default runtime path is:

  1. If `--bundle` or `--ctrlcat-snapshot` points at a local path, use that.
  2. Else fetch the Release asset identified by `--snapshot-tag` (default
     `data-latest`) from this repository, extract to the user's cache, and
     load from there.

This way anyone can clone and run the tool without credentials or access to
the private pipeline.
"""

from __future__ import annotations

import hashlib
import json
import os
import tarfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

DEFAULT_RELEASE_REPO = "badenh/regsvcvalconfpack"
DEFAULT_SNAPSHOT_TAG = "data-latest"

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
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    p.write_bytes(r.content)
    return r.content


def read_input(path_or_url: str, cache_dir: Path = DEFAULT_CACHE) -> tuple[bytes, str]:
    """Load Conformance Pack content from local path or URL. Returns (bytes, source_label)."""
    if path_or_url.startswith(("http://", "https://")):
        return fetch(path_or_url, cache_dir), path_or_url
    p = Path(path_or_url)
    return p.read_bytes(), str(p.resolve())


# ---------------------------------------------------------------------------
# Bundle resolution
# ---------------------------------------------------------------------------

def _github_release_asset_url(repo: str, tag: str) -> tuple[str, str]:
    """Resolve the tarball asset URL + the tag's commit/tag label via the GitHub REST API.

    Returns (download_url, resolved_tag_name). No auth required for public repos.
    """
    api = f"https://api.github.com/repos/{repo}/releases/tags/{tag}"
    r = requests.get(api, timeout=30, headers={"Accept": "application/vnd.github+json"})
    r.raise_for_status()
    rel = r.json()
    # Pick the first .tar.gz asset.
    assets = rel.get("assets") or []
    for a in assets:
        name = a.get("name") or ""
        if name.endswith(".tar.gz"):
            return a["browser_download_url"], rel.get("tag_name") or tag
    raise RuntimeError(f"no .tar.gz asset in release {tag} of {repo}")


def _extract_bundle(archive_path: Path, dest_dir: Path) -> Path:
    """Extract a data-bundle tarball to dest_dir/data-bundle-*/, return that dir."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    with tarfile.open(archive_path, "r:gz") as tf:
        # Validate: every member must stay under dest_dir.
        for m in tf.getmembers():
            p = (dest_dir / m.name).resolve()
            if not str(p).startswith(str(dest_dir.resolve())):
                raise RuntimeError(f"tar bundle contains unsafe path: {m.name}")
        tf.extractall(dest_dir)
    # Find the single top-level data-bundle-* dir.
    for child in dest_dir.iterdir():
        if child.is_dir() and child.name.startswith("data-bundle-"):
            return child
    raise RuntimeError(f"bundle did not contain a data-bundle-* directory: {archive_path}")


def resolve_bundle(
    *,
    bundle: str | None = None,
    repo: str = DEFAULT_RELEASE_REPO,
    tag: str = DEFAULT_SNAPSHOT_TAG,
    cache_dir: Path = DEFAULT_CACHE,
) -> Path:
    """Return a path to an extracted data-bundle-* directory.

    If `bundle` is a local path to either an extracted directory or a .tar.gz,
    use it. Otherwise fetch the release asset identified by `tag` from `repo`,
    cache it, and extract once.
    """
    if bundle:
        p = Path(bundle)
        if p.is_dir() and p.name.startswith("data-bundle-"):
            return p
        if p.is_dir() and (p / "snapshot").is_dir() and (p / "builder").is_dir():
            return p
        if p.is_file() and p.suffixes[-2:] == [".tar", ".gz"]:
            return _extract_bundle(p, cache_dir / "bundles")
        raise RuntimeError(f"--bundle must be a data-bundle-* dir or a .tar.gz: {bundle}")

    url, resolved_tag = _github_release_asset_url(repo, tag)
    archive = _cache_path(url, cache_dir / "bundles")
    archive.parent.mkdir(parents=True, exist_ok=True)
    if not archive.exists():
        r = requests.get(url, timeout=300)
        r.raise_for_status()
        archive.write_bytes(r.content)
    extract_root = cache_dir / "bundles" / resolved_tag
    # Idempotent extract: if we see the inner dir, reuse.
    existing = next((p for p in extract_root.glob("data-bundle-*") if p.is_dir()), None)
    if existing:
        return existing
    return _extract_bundle(archive, extract_root)


# ---------------------------------------------------------------------------
# Snapshot container
# ---------------------------------------------------------------------------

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
                out[alias] = arn
        return out

    def regions(self) -> list[str]:
        return sorted(self.region_index.keys())


def _load_snapshot_from_dir(snapshot_dir: Path, source_label: str) -> CtrlCatSnapshot:
    def L(name: str) -> Any:
        return json.loads((snapshot_dir / name).read_text())

    manifest = L("manifest.json")
    svc_idx = None
    if (snapshot_dir / "service_index.json").exists():
        svc_idx = L("service_index.json")
    return CtrlCatSnapshot(
        snapshot_date=manifest.get("snapshot_date", snapshot_dir.name),
        sealed_at=manifest.get("sealed_at", ""),
        region_index=L("region_index.json"),
        region_metadata=L("region_metadata.json"),
        controls=L("controls.json"),
        manifest=manifest,
        source=source_label,
        service_index=svc_idx,
    )


def load_ctrlcat(snapshot_dir: str | None = None, cache_dir: Path = DEFAULT_CACHE) -> CtrlCatSnapshot:
    """Load an awsctrlcat snapshot from a local directory.

    Accepts:
      - a snapshot dir containing `manifest.json`, `region_index.json`, ...
      - an awsctrlcat `data/` dir (with `latest.json` + `snapshots/<date>/`)
      - a data-bundle-* dir (with `snapshot/` subdir)
    """
    if not snapshot_dir:
        raise ValueError("load_ctrlcat requires a local snapshot path; use resolve_bundle() for the remote path.")
    root = Path(snapshot_dir)
    if (root / "latest.json").exists():
        latest = json.loads((root / "latest.json").read_text())
        root = root / "snapshots" / latest["snapshot"]
    if (root / "snapshot").is_dir() and (root / "snapshot" / "manifest.json").exists():
        root = root / "snapshot"
    return _load_snapshot_from_dir(root, str(root))


def load_builder_rules(local_path: str | None = None, cache_dir: Path = DEFAULT_CACHE) -> dict[str, Any]:
    """Load rule catalogue from a local awsconfpackrulelens-builder path or bundle.

    Accepts:
      - `.../dist/rules.json`
      - `.../builder/rules.json` (bundle layout)
      - an awsconfpackrulelens-builder repo root (contains `dist/rules.json`)
      - a data-bundle-* dir (contains `builder/rules.json`)
    """
    if not local_path:
        raise ValueError("load_builder_rules requires a local path; use resolve_bundle() for the remote path.")
    p = Path(local_path)
    if p.is_file():
        return json.loads(p.read_text())
    if p.is_dir():
        for candidate in (p / "dist" / "rules.json", p / "builder" / "rules.json", p / "rules.json"):
            if candidate.exists():
                return json.loads(candidate.read_text())
    raise FileNotFoundError(f"could not find rules.json under {local_path}")
