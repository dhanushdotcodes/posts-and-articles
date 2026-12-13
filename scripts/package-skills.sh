#!/usr/bin/env bash
# Build one .skill file per skill into dist/, bundling the guides each one needs
# in references/ so the skill also works outside this repo (e.g. in the Claude app).
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/dist"
rm -rf "$out"
mkdir -p "$out"

for dir in "$root"/.claude/skills/*/; do
  name="$(basename "$dir")"
  tmp="$(mktemp -d)"
  cp -R "$dir" "$tmp/$name"
  mkdir -p "$tmp/$name/references"
  cp "$root/guides/STRUCTURE.md" "$tmp/$name/references/"
  case "$name" in
    twt-brainstorm|twt-article|twt-post)
      cp "$root/guides/ARTICLE_RULES.md" "$root/guides/POSTS_PLAYBOOK.md" "$tmp/$name/references/"
      ;;
  esac
  case "$name" in
    twt-brainstorm|twt-post)
      cp "$root/guides/HOOKS.md" "$root/guides/reference/x-hooks-swipe-file.jpg" "$tmp/$name/references/"
      ;;
  esac
  # copy the templates so /twt-brainstorm and /twt-add-memory can create folders anywhere
  case "$name" in
    twt-brainstorm|twt-add-memory)
      cp -R "$root/templates" "$tmp/$name/references/templates"
      ;;
  esac
  (cd "$tmp" && zip -qr "$out/$name.skill" "$name" -x '*/__pycache__/*' '*.pyc')
  rm -rf "$tmp"
  echo "built dist/$name.skill"
done
