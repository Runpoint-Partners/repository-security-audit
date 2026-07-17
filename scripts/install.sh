#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
destination="${CODEX_HOME:-$HOME/.codex}/skills"
archive_existing=false

if [[ "${1:-}" == "--archive-existing" ]]; then
  archive_existing=true
elif [[ $# -ne 0 ]]; then
  echo "Usage: scripts/install.sh [--archive-existing]" >&2
  exit 64
fi

python3 "$root/scripts/validate.py"
mkdir -p "$destination"

skills=(audit-repo-security remediate-security-findings)
legacy=(harden-diffs auto-harden security-audit audit-computer-security)
existing=()

for name in "${legacy[@]}" "${skills[@]}"; do
  if [[ -e "$destination/$name" ]]; then
    existing+=("$destination/$name")
  fi
done

if (( ${#existing[@]} > 0 )) && [[ "$archive_existing" != true ]]; then
  echo "Existing or legacy skills must be archived before installation:" >&2
  printf '  %s\n' "${existing[@]}" >&2
  echo "Review these paths, then rerun: scripts/install.sh --archive-existing" >&2
  exit 2
fi

if (( ${#existing[@]} > 0 )); then
  archive="$destination/.security-audit-archive/$(date -u +%Y%m%dT%H%M%SZ)-$$"
  mkdir -p "$archive"
  for path in "${existing[@]}"; do
    mv "$path" "$archive/"
  done
  echo "Archived previous skills in $archive"
fi

for name in "${skills[@]}"; do
  cp -R "$root/skills/$name" "$destination/$name"
done

echo "Installed repository-security skills in $destination"
