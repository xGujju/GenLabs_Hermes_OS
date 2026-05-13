#!/bin/bash
# Sync brand-related vault files to NotebookLM GenLabs Brain notebook
# Run after any commit that touches brand/, strategy/, growth/, references/, or quick-reference/
#
# Usage: ./scripts/sync_notebooklm.sh [--dry-run]
#
# Notebook ID: 9945ea21-196a-4e91-881b-9503bd7620bb

set -euo pipefail

NOTEBOOK_ID="9945ea21-196a-4e91-881b-9503bd7620bb"
DRY_RUN="${1:-}"

# Directories to sync (brand-related content only)
SYNC_DIRS=(
  "brand"
  "strategy"
  "growth"
  "references"
  "quick-reference"
)

# Files to exclude (non-content files)
EXCLUDE_PATTERNS=(
  "vault-health.md"
  "_template.md"
  "*.base"
)

# Set notebook context
notebooklm use "$NOTEBOOK_ID" > /dev/null 2>&1

# Get list of existing source titles in notebook
EXISTING=$(notebooklm source list 2>&1 | grep "│" | grep -oP '(?<=│ )\S+\.md' | sort -u)

ADDED=0
SKIPPED=0

for dir in "${SYNC_DIRS[@]}"; do
  if [ ! -d "$dir" ]; then
    continue
  fi

  find "$dir" -name "*.md" -type f | while read -r file; do
    basename=$(basename "$file")

    # Check exclusions
    skip=false
    for pattern in "${EXCLUDE_PATTERNS[@]}"; do
      if [[ "$basename" == $pattern ]]; then
        skip=true
        break
      fi
    done
    if [ "$skip" = true ]; then
      continue
    fi

    # Check if already in notebook (by filename match)
    if echo "$EXISTING" | grep -q "^${basename}$" 2>/dev/null; then
      continue
    fi

    if [ "$DRY_RUN" = "--dry-run" ]; then
      echo "[DRY RUN] Would add: $file"
    else
      echo "Adding: $file"
      notebooklm source add "./$file" 2>&1 || echo "  Failed: $file"
      ADDED=$((ADDED + 1))
    fi
  done
done

echo ""
echo "Sync complete. Added: $ADDED new sources."
