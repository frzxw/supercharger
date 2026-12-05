#!/usr/bin/env bash
# Apply the repository settings that live on GitHub rather than in the tree. Safe to run again.
# Run with the GitHub CLI signed in as a repository admin:  bash tools/github-setup.sh [owner/repo]
# Run it after main holds the final history and CI has run once, or the required checks block every merge.
set -euo pipefail
cd "$(dirname "$0")/.."
repo="${1:-frzxw/supercharger}"
skills=$(find plugins -mindepth 4 -maxdepth 4 -name SKILL.md | wc -l | tr -d ' ')

# About box and features. The squash commit keeps the pull request title and body, which release-please
# reads as the Conventional Commit.
gh repo edit "$repo" \
  --description "Claude skills and plugins by field: video, 3D, animation, engineering, UI design, writing. $skills skills, each with evals and a recorded source and license." \
  --homepage "https://github.com/$repo#readme" \
  --enable-issues --enable-discussions --enable-wiki=false --enable-projects=false \
  --delete-branch-on-merge --allow-update-branch --enable-auto-merge \
  --enable-squash-merge --enable-rebase-merge=false --enable-merge-commit=false
gh api -X PATCH "repos/$repo" \
  -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY >/dev/null

# Topics: replace the whole set so a re-run converges.
topics=(agent-skills claude-code claude-code-plugin claude-skills plugin-marketplace skill-evals
  video-production blender threejs llm animation cinematography ui-design)
args=()
for t in "${topics[@]}"; do args+=(-f "names[]=$t"); done
gh api -X PUT "repos/$repo/topics" "${args[@]}" >/dev/null

# Labels: one per plugin, plus the area labels the labeler and release notes use.
label() { gh label create "$1" --color "$2" --description "$3" --force --repo "$repo" >/dev/null; }
for p in plugins/*/; do n=$(basename "$p"); label "plugin: $n" 1d76db "Changes to the $n plugin"; done
label skill 0e8a16 "New or changed skill"
label evals fbca04 "Evals and test prompts"
label provenance 5319e7 "Source or license tracking"
label vendored c5def5 "Upstream copy"
label ci ededed "CI and tooling"
label skip-changelog ffffff "Leave out of release notes"

# Security features.
gh api -X PUT "repos/$repo/vulnerability-alerts"
gh api -X PUT "repos/$repo/automated-security-fixes"
gh api -X PUT "repos/$repo/private-vulnerability-reporting"
gh api -X PATCH "repos/$repo" --input - >/dev/null <<'JSON'
{"security_and_analysis":{"secret_scanning":{"status":"enabled"},"secret_scanning_push_protection":{"status":"enabled"}}}
JSON

# Rulesets for main and develop: create when missing, update in place otherwise.
for r in main develop; do
  file=".github/rulesets/$r.json"
  name=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["name"])' "$file")
  id=$(gh api "repos/$repo/rulesets" --jq ".[] | select(.name == \"$name\") | .id")
  if [ -n "$id" ]; then
    gh api -X PUT "repos/$repo/rulesets/$id" --input "$file" >/dev/null
  else
    gh api -X POST "repos/$repo/rulesets" --input "$file" >/dev/null
  fi
done

# Actions: read-only token by default, and allow it to open the release pull request.
gh api -X PUT "repos/$repo/actions/permissions/workflow" -f default_workflow_permissions=read \
  -F can_approve_pull_request_reviews=true
