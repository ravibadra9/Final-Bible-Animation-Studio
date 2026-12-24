#!/usr/bin/env bash
# Tests scripts/sync.sh with two pretend PCs and a pretend GitHub in a temporary folder. Never touches the real repo. usage: bash tests/test_sync.sh
S="$(cd "$(dirname "$0")/.." && pwd)/scripts/sync.sh"; T=$(mktemp -d); bad=0; ok() { if [ "$2" = 0 ]; then echo "[OK] $1"; else echo "[X]  $1 :: $3"; bad=1; fi; }
has() { grep -q -- "$2" <<<"$1"; echo $?; }; q() { git -C "$T/$1" "${@:2}"; }
git init -q --bare -b main "$T/hub"; git clone -q "$T/hub" "$T/a" 2>/dev/null; for p in a; do q $p config user.name t; q $p config user.email t@example.invalid; q $p checkout -q -B main; done
mkdir -p "$T/a/scripts" "$T/a/docs" "$T/a/.venv" "$T/a/engine/node_modules"; cp "$S" "$T/a/scripts/"; printf '.venv/\nengine/\n.env\n' >"$T/a/.gitignore"; echo one >"$T/a/docs/rule.md"; for i in $(seq 30); do echo $i >"$T/a/docs/f$i.md"; done; q a add -A; q a commit -qm first; q a push -q origin main 2>/dev/null
git clone -q "$T/hub" "$T/b"; q b config user.name t; q b config user.email t@example.invalid; mkdir -p "$T/b/.venv" "$T/b/engine/node_modules"; run() { bash "$T/$1/scripts/sync.sh" "$2" </dev/null; }
same() { [ "$(q "$1" rev-parse HEAD)" = "$(git -C "$T/hub" rev-parse main)" ]; echo $?; }
o=$(run a end); ok "nothing changed = quiet" "$([ -z "$o" ]; echo $?)" "$o"
echo two >>"$T/a/docs/rule.md"; echo new >"$T/a/docs/new.md"; o=$(run a end); ok "a changed rule and a new file are pushed" "$(same a)" "$o"; ok "the message is valid JSON" "$(has "$o" '^{"systemMessage":".*pushed.*"}$')" "$o"
o=$(run b start); ok "the other PC gets it at the start" "$([ -f "$T/b/docs/new.md" ] && has "$o" updated)" "$o"; ok "Claude is told to read HANDOFF" "$(has "$o" additionalContext)" "$o"
o=$(run b start); ok "already newest = says so" "$(has "$o" 'already the newest')" "$o"
echo "key = 's""k_abcdefghijklmnop1234567890'" >"$T/a/docs/x.md"; h=$(git -C "$T/hub" rev-parse main); o=$(run a end); ok "a key is never pushed" "$([ "$h" = "$(git -C "$T/hub" rev-parse main)" ] && has "$o" 'NOT pushed')" "$o"; ok "the message does not show the key" "$([ "$(has "$o" sk_abc)" = 1 ]; echo $?)" "$o"; rm "$T/a/docs/x.md"
echo "write to some.body@""gmail.com" >"$T/a/docs/x.md"; o=$(run a end); ok "a private address is never pushed" "$(has "$o" 'NOT pushed')" "$o"; rm "$T/a/docs/x.md"
echo x >"$T/a/holiday.wav"; echo y >>"$T/a/docs/rule.md"; o=$(run a end); ok "a strange new file stays on the PC, the rest is pushed" "$([ "$(same a)" = 0 ] && ! q a ls-files --error-unmatch holiday.wav >/dev/null 2>&1; echo $?)" "$o"
rm "$T"/a/docs/f*.md; o=$(run a end); ok "a mass deletion is not pushed" "$(has "$o" 'files are missing')" "$o"; q a checkout -q -- docs
echo bb >"$T/b/docs/fromb.md"; echo aa >"$T/a/docs/froma.md"; run a end >/dev/null; o=$(run b end); ok "two PCs, different files = both are kept" "$([ "$(same b)" = 0 ] && [ -f "$T/b/docs/froma.md" ] && [ -f "$T/b/docs/fromb.md" ]; echo $?)" "$o"
run a start >/dev/null; echo A >"$T/a/docs/rule.md"; echo B >"$T/b/docs/rule.md"; run a end >/dev/null; o=$(run b end); ok "two PCs, same place = nothing lost, Claude is asked" "$([ "$(cat "$T/b/docs/rule.md")" = B ] && [ ! -d "$T/b/.git/rebase-merge" ] && has "$o" 'by hand')" "$o"
q b reset -q --hard origin/main; echo later >"$T/b/docs/later.md"; mv "$T/hub" "$T/hub_off"; o=$(run b end); ok "no internet = saved on the PC" "$(has "$o" 'could not be reached')" "$o"; mv "$T/hub_off" "$T/hub"; o=$(run b end); ok "pushed the next time" "$(same b)" "$o"
rm -rf "$T/b/.venv"; o=$(run b start); ok "a PC without setup = one clear message" "$([ "$(wc -l <<<"$o")" = 1 ] && has "$o" "not set up")" "$o"
echo half >"$T/a/docs/half.md"; o=$(run a start); ok "unsaved work survives the update at the start" "$([ -f "$T/a/docs/half.md" ] && [ -f "$T/a/docs/later.md" ]; echo $?)" "$o"
rm -rf "$T"; [ $bad = 0 ] && echo "SYNC TEST PASSED" || { echo FAILED; exit 1; }
