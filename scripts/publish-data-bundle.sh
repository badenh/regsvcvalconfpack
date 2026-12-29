#!/usr/bin/env bash
# publish-data-bundle.sh — build and publish a snapshot bundle as a GitHub Release.
#
# Pulls region/service/control JSONs from a local awsctrlcat clone, plus
# rules.json from a local awsconfpackrulelens-builder clone, bundles them,
# and uploads to the regsvcvalconfpack repo as a Release asset. The tool
# consumes these via its anonymous Release-asset fetch at runtime, so the
# source repos can stay private.
#
# Prereqs:
#   - local clone of https://github.com/badenh/awsctrlcat
#   - local clone of https://github.com/badenh/awsconfpackrulelens-builder
#   - gh CLI authenticated with write access to badenh/regsvcvalconfpack
#
# Usage:
#   scripts/publish-data-bundle.sh \
#       --ctrlcat /path/to/awsctrlcat \
#       --builder /path/to/awsconfpackrulelens-builder \
#       [--snapshot YYYY-MM-DD]       # default: resolves from data/latest.json
#       [--repo owner/name]           # default: badenh/regsvcvalconfpack
#       [--also-latest]               # also update moving tag data-latest
#       [--dry-run]

set -euo pipefail

CTRLCAT=""
BUILDER=""
SNAPSHOT=""
REPO="badenh/regsvcvalconfpack"
ALSO_LATEST=0
DRY_RUN=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --ctrlcat) CTRLCAT="$2"; shift 2 ;;
    --builder) BUILDER="$2"; shift 2 ;;
    --snapshot) SNAPSHOT="$2"; shift 2 ;;
    --repo) REPO="$2"; shift 2 ;;
    --also-latest) ALSO_LATEST=1; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) grep '^#' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown arg: $1" >&2; exit 2 ;;
  esac
done

[[ -z "$CTRLCAT" || -z "$BUILDER" ]] && { echo "usage: --ctrlcat <path> --builder <path>" >&2; exit 2; }
[[ -d "$CTRLCAT/data/snapshots" ]] || { echo "not an awsctrlcat clone: $CTRLCAT" >&2; exit 2; }
[[ -f "$BUILDER/dist/rules.json" ]] || { echo "not an awsconfpackrulelens-builder clone (missing dist/rules.json): $BUILDER" >&2; exit 2; }

if [[ -z "$SNAPSHOT" ]]; then
  SNAPSHOT=$(python3 -c "import json;print(json.load(open('$CTRLCAT/data/latest.json'))['snapshot'])")
fi
SRC="$CTRLCAT/data/snapshots/$SNAPSHOT"
[[ -d "$SRC" ]] || { echo "snapshot dir missing: $SRC" >&2; exit 2; }

TAG="data-$SNAPSHOT"
STAGE=$(mktemp -d)
BUNDLE_DIR="$STAGE/data-bundle-$SNAPSHOT"
mkdir -p "$BUNDLE_DIR/snapshot" "$BUNDLE_DIR/builder"

echo "staging snapshot $SNAPSHOT -> $BUNDLE_DIR"
for f in manifest.json region_index.json region_metadata.json controls.json service_index.json; do
  cp "$SRC/$f" "$BUNDLE_DIR/snapshot/$f"
done
cp "$BUILDER/dist/rules.json" "$BUNDLE_DIR/builder/rules.json"

CTRLCAT_SHA=$(git -C "$CTRLCAT" rev-parse HEAD 2>/dev/null || echo unknown)
BUILDER_SHA=$(git -C "$BUILDER" rev-parse HEAD 2>/dev/null || echo unknown)
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)

cat >"$BUNDLE_DIR/provenance.json" <<EOF
{
  "snapshot_date": "$SNAPSHOT",
  "built_at_utc": "$NOW",
  "ctrlcat_source": "https://github.com/badenh/awsctrlcat",
  "ctrlcat_commit": "$CTRLCAT_SHA",
  "builder_source": "https://github.com/badenh/awsconfpackrulelens-builder",
  "builder_commit": "$BUILDER_SHA",
  "files": {
    "snapshot/manifest.json": "awsctrlcat snapshot manifest",
    "snapshot/region_index.json": "region -> [control ARN]",
    "snapshot/region_metadata.json": "region status + opt-in flags",
    "snapshot/controls.json": "controls with aliases + Implementation.Identifier",
    "snapshot/service_index.json": "service -> [control ARN]",
    "builder/rules.json": "Config managed rule catalogue w/ scope_example"
  }
}
EOF

ARCHIVE="$STAGE/data-bundle-$SNAPSHOT.tar.gz"
tar -C "$STAGE" -czf "$ARCHIVE" "data-bundle-$SNAPSHOT"
SIZE=$(du -h "$ARCHIVE" | awk '{print $1}')
SHA=$(shasum -a 256 "$ARCHIVE" | awk '{print $1}')
echo "archive: $ARCHIVE ($SIZE, sha256 $SHA)"

NOTES=$(cat <<EOF
Snapshot bundle for ctrlcat snapshot $SNAPSHOT.

Contents:
- snapshot/{manifest,region_index,region_metadata,controls,service_index}.json
- builder/rules.json
- provenance.json

Sources:
- awsctrlcat @ $CTRLCAT_SHA
- awsconfpackrulelens-builder @ $BUILDER_SHA
- built $NOW

sha256($(basename "$ARCHIVE")) = $SHA
EOF
)

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "--dry-run: would gh release create $TAG --repo $REPO ..."
  echo "--- release notes ---"
  echo "$NOTES"
  exit 0
fi

if gh release view "$TAG" --repo "$REPO" >/dev/null 2>&1; then
  echo "release $TAG already exists on $REPO; uploading (overwriting) asset"
  gh release upload "$TAG" "$ARCHIVE" --repo "$REPO" --clobber
else
  echo "creating release $TAG on $REPO"
  gh release create "$TAG" "$ARCHIVE" --repo "$REPO" --title "Data bundle $SNAPSHOT" --notes "$NOTES"
fi

if [[ "$ALSO_LATEST" -eq 1 ]]; then
  if gh release view "data-latest" --repo "$REPO" >/dev/null 2>&1; then
    gh release delete "data-latest" --repo "$REPO" --yes --cleanup-tag || true
  fi
  gh release create "data-latest" "$ARCHIVE" --repo "$REPO" --title "Data bundle (latest = $SNAPSHOT)" --notes "Moving tag. Current contents built from snapshot $SNAPSHOT.

$NOTES"
fi

echo "done."
