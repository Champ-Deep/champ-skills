#!/usr/bin/env bash
# Install the proof-first checks into a repository.
#
#   bash install.sh /path/to/repo [--deploy-only cloudflare] [--feature-map FILE] [--default-branch main]
#
# Copies .proof/proof.py and .proof/config.json, the proof-first and
# fresh-review workflows, a PR template (or adds the proof sections to an
# existing one), FEATURE_MAP.md if the repo has none, and the proof-first
# rules block in AGENTS.md or CLAUDE.md. It never commits or pushes.
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="${1:?usage: install.sh /path/to/repo [--deploy-only HOST] [--feature-map FILE] [--default-branch BRANCH]}"
shift
DEPLOY_ONLY=""
FEATURE_MAP=""
BRANCH="main"
while [ $# -gt 0 ]; do
  case "$1" in
    --deploy-only) DEPLOY_ONLY="$2"; shift 2 ;;
    --feature-map) FEATURE_MAP="$2"; shift 2 ;;
    --default-branch) BRANCH="$2"; shift 2 ;;
    *) echo "unknown option $1" >&2; exit 2 ;;
  esac
done

cd "$REPO"
mkdir -p .proof .github/workflows
cp "$KIT/proof.py" .proof/proof.py

if [ ! -f .proof/config.json ]; then
  if [ -n "$DEPLOY_ONLY" ]; then
    printf '{\n  "rules": { "deploy_only": "%s" }\n}\n' "$DEPLOY_ONLY" > .proof/config.json
  else
    printf '{\n  "rules": {}\n}\n' > .proof/config.json
  fi
fi

cp "$KIT/workflows/proof-first.yml" .github/workflows/proof-first.yml
cp "$KIT/workflows/fresh-review.yml" .github/workflows/fresh-review.yml

# PR template: add the proof sections, keep anything the repo already asks for.
existing=""
for t in .github/pull_request_template.md .github/PULL_REQUEST_TEMPLATE.md docs/pull_request_template.md pull_request_template.md; do
  if [ -f "$t" ]; then existing="$t"; break; fi
done
if [ -z "$existing" ]; then
  cp "$KIT/pull_request_template.md" .github/pull_request_template.md
elif ! grep -qi '^## Proof' "$existing"; then
  tmp="$(mktemp)"
  { cat "$KIT/pull_request_template.md"; printf '\n'; cat "$existing"; } > "$tmp"
  mv "$tmp" "$existing"
fi

if [ ! -f FEATURE_MAP.md ] && [ -n "$FEATURE_MAP" ]; then
  cp "$FEATURE_MAP" FEATURE_MAP.md
fi

# Agent instructions: AGENTS.md if the repo uses it, else CLAUDE.md.
target="CLAUDE.md"
[ -f AGENTS.md ] && target="AGENTS.md"
if ! grep -q '^## Proof-first rules' "$target" 2>/dev/null; then
  if [ ! -f "$target" ]; then
    printf '# Notes for coding agents\n' > "$target"
  fi
  sed "s#origin/main#origin/$BRANCH#g" "$KIT/agents-block.md" >> "$target"
  if [ -n "$DEPLOY_ONLY" ]; then
    printf '\n**Deploy target.** This app deploys to %s only. Champ: "I only want it on %s." Never redeploy on Railway. The deploy_only check fails any PR that adds config or commands for another host.\n' "$DEPLOY_ONLY" "$DEPLOY_ONLY" >> "$target"
  fi
fi

python3 .proof/proof.py selftest
echo "Installed. Review with: git -C \"$REPO\" status"
