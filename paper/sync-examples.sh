#!/usr/bin/env bash
# Refresh paper/examples from the canonical repository tree.
set -euo pipefail

PAPER_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$PAPER_DIR/.." && pwd)"
DEST="$PAPER_DIR/examples"

rm -rf "$DEST"
mkdir -p "$DEST"

cp -R "$ROOT/.devcontainer" "$DEST/.devcontainer"
mkdir -p "$DEST/.github"
cp -R "$ROOT/.github/workflows" "$DEST/.github/workflows"
cp -R "$ROOT/scripts" "$DEST/scripts"

echo "Synced examples to $DEST"
