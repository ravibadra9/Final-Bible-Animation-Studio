#!/usr/bin/env bash
# AUTOMATIC GITHUB SYNC, LOCKED (owner, 2026-12-24). Runs by itself in Claude Code (.claude/settings.json): "start" when a chat begins, "end" whenever Claude finishes an answer.
#   bash scripts/sync.sh start   -> get the newest version from GitHub
#   bash scripts/sync.sh end     -> save the changes and push them
# The repo is PUBLIC. So it refuses keys, private addresses, strange new files, very big files and mass deletions. It never forces, never deletes, never throws work away. It always ends with 0: it may not block a chat.
export GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never LC_ALL=C.UTF-8
main() {
  cat >/dev/null 2>&1 </dev/null; local mode="$1" ev=SessionStart; [ "$mode" = end ] && ev=Stop
  cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 0
  clean() { printf '%s' "$1" | tr '\n\t' '  ' | tr -d '"\\\r' | cut -c1-900; }
  say() { if [ "$ev" = SessionStart ]; then printf '{"systemMessage":"%s","hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"%s"}}\n' "$(clean "$1")" "$(clean "$1 $2")"; else printf '{"systemMessage":"%s"}\n' "$(clean "$1")"; fi; }
  local G; G=$(git rev-parse --git-dir 2>/dev/null) || exit 0
  local L="$G/studio-sync.lock"; [ -d "$L" ] && [ -n "$(find "$L" -maxdepth 0 -mmin +5 2>/dev/null)" ] && rmdir "$L" 2>/dev/null
  mkdir "$L" 2>/dev/null || exit 0; trap 'rmdir "'"$L"'" 2>/dev/null' EXIT   # another chat is syncing right now
  if [ -d "$G/rebase-merge" ] || [ -d "$G/rebase-apply" ] || [ -f "$G/MERGE_HEAD" ]; then say "GitHub sync: an unfinished merge is open in the studio. Claude must finish it first."; exit 0; fi
  local B; B=$(git symbolic-ref --short -q HEAD); [ "$B" = main ] || { say "GitHub sync: not on main (${B:-no branch}), nothing was done."; exit 0; }

  save() { # put the changes into one commit. returns 1 = refused (reason in WHY)
    WHY=""; [ -n "$(git status --porcelain)" ] || return 0
    local del; del=$(git ls-files -d | wc -l); if [ "$del" -gt 20 ]; then WHY="$del files are missing on this PC. Not pushed, so GitHub keeps them. Ask the owner."; return 1; fi
    git add -u; local f s skip=""
    while IFS= read -r -d '' f; do
      s=$(wc -c <"$f" 2>/dev/null || echo 0)
      case "$f" in
        *.env|*.env.*|*secret*|*credential*|*password*|*.pem|*.key|*_key.txt|*settings.local.json) skip="$skip $f"; continue;;
        *.py|*.sh|*.bat|*.md|*.txt|*.json|*.ts|*.tsx|*.js|*.css|*.html|*.yml|*.yaml|*.toml|*.csv|*.srt|*.gitkeep|HANDOFF.pdf) [ "$s" -lt 3000000 ] && git add -- "$f" || skip="$skip $f";;
        projects/*/new/*.png|projects/*/new/*.jpg|docs/*.png|docs/*.jpg|library/*.png|library/*.jpg|library/*.shadow|library/*.mp3|library/*.wav) [ "$s" -lt 8000000 ] && git add -- "$f" || skip="$skip $f";;
        *) skip="$skip $f";;
      esac
    done < <(git ls-files -o --exclude-standard -z)
    SKIP="$skip"; git diff --cached --quiet && return 0
    local big; big=$(git diff --cached --name-only --diff-filter=AM -z | while IFS= read -r -d '' f; do [ "$(wc -c <"$f" 2>/dev/null || echo 0)" -gt 45000000 ] && echo "$f"; done)
    [ -n "$big" ] && { git reset -q; WHY="a file is too big for GitHub: $big"; return 1; }
    local P='(sk[-_][A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[A-Za-z0-9_-]{30,}|AKIA[A-Z0-9]{16}|-----BEGIN [A-Z ]*PRIVATE KEY|Bearer [A-Za-z0-9._-]{24,}|(api[-_ ]?key|token|secret|password)["'"'"' ]*[:=][ ]*["'"'"'][A-Za-z0-9_-]{20,}["'"'"']|[A-Za-z0-9._%+-]+@(gmail|yahoo|outlook|hotmail)\.com)'
    local leak=""; while IFS= read -r -d '' f; do git diff --cached -U0 -- "$f" | grep '^+' | grep -v '^+++' | grep -qiE -- "$P" && leak="$leak $f"; done < <(git diff --cached --name-only --diff-filter=AM -z)
    [ -n "$leak" ] && { git reset -q; WHY="something that looks like a key, password or private address is in:$leak. Nothing was pushed."; return 1; }
    local n names; n=$(git diff --cached --name-only | wc -l | tr -d ' '); names=$(git diff --cached --name-only | head -4 | xargs -d '\n' -n1 basename 2>/dev/null | paste -sd, - | sed 's/,/, /g')
    git commit -q -m "Auto save: $names$([ "$n" -gt 4 ] && echo " and $((n - 4)) more")" -m "Co-Authored-By: Claude <noreply@anthropic.com>" 2>/dev/null || { git reset -q; WHY="git could not save (is the git name set on this PC?)"; return 1; }
    SAVED="$n"
  }
  behind() { git rev-list --count HEAD..origin/main 2>/dev/null || echo 0; }; ahead() { git rev-list --count origin/main..HEAD 2>/dev/null || echo 0; }
  join() { [ "$(behind)" -gt 0 ] || return 0; if [ "$(ahead)" -gt 0 ]; then git rebase -q origin/main >/dev/null 2>&1 || { git rebase --abort >/dev/null 2>&1; return 1; }; else git merge -q --ff-only origin/main >/dev/null 2>&1; fi; }
  get() { timeout 45 git fetch -q origin main 2>/dev/null || timeout 45 git fetch -q origin main 2>/dev/null; }

  if [ "$mode" = start ]; then
    get || { say "GitHub sync: GitHub could not be reached. This may be an old version of the studio." "Run bash scripts/sync.sh start again before you change anything."; exit 0; }
    local n old setup=""; { [ -d .venv ] && [ -d engine/node_modules ]; } || setup=" This PC is not set up yet: follow NEW_PC.md (Windows) or SETUP_LINUX.sh."
    n=$(behind); old=$(git rev-parse HEAD)
    if [ "$n" -gt 0 ]; then
      git diff --quiet HEAD || save || { say "GitHub sync: $n new version(s) on GitHub, but not taken over: $WHY"; exit 0; }
      join || { say "GitHub sync: this PC and GitHub changed the same place. Nothing was lost, Claude must join them by hand." "Look at git log HEAD..origin/main, merge carefully, keep both sides."; exit 0; }
      say "GitHub sync: studio updated, $n new version(s) taken over.$setup" "Changed: $(git diff --name-only "$old" HEAD | head -15 | paste -sd' ' -). Read HANDOFF.md first."
    else say "GitHub sync: the studio is already the newest version.$setup" "Read HANDOFF.md first."; fi
    exit 0
  fi
  local py; for py in .venv/Scripts/python.exe .venv/bin/python; do [ -x "$py" ] && [ -f scripts/cast_library.py ] && timeout 40 "$py" -X utf8 scripts/cast_library.py save >/dev/null 2>&1; done   # new finished pictures go into library/cast
  SAVED=0; SKIP=""; save || { say "NOT pushed to GitHub: $WHY"; exit 0; }
  local extra=""; [ "$SAVED" != 0 ] && [ -n "$SKIP" ] && extra=" Left on this PC only: $(echo $SKIP | wc -w) file(s)."
  [ "$(ahead)" -gt 0 ] || exit 0   # nothing new: be quiet
  get || { say "Saved on this PC, but GitHub could not be reached. It is pushed next time."; exit 0; }
  join || { say "Saved on this PC, NOT pushed: another PC changed the same place. Nothing was lost, Claude must join them by hand."; exit 0; }
  local c; c=$(ahead); if timeout 90 git push -q origin main 2>/dev/null || timeout 90 git push -q origin main 2>/dev/null; then say "GitHub sync: pushed, GitHub = this PC ($c change(s)).$extra"; else say "Saved on this PC, but the push failed. It is tried again next time."; fi
  exit 0
}
main "$@"; exit 0
