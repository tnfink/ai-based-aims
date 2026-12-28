#!/usr/bin/env bash
#
# check.sh - Runs all tests and checks of aica-ai-ms with a single command.
#
# Usage:
#   aims-development/scripts/check.sh          run all steps
#   aims-development/scripts/check.sh help     show this help
#
# Steps, run from the repository root:
#   tests of the scripts      aims-development/scripts/test.sh
#   consistency checks        aims-development/scripts/check-consistency.sh
#   unit tests                python3 -m unittest discover (aims-development/tests/)
#   diagrams                  aims-development/scripts/check_diagrams.py (needs mermaidx)
#   state of the AIMS         setup/scripts/check_state.py (until setup/ is removed)
#   lint                      ruff check
#   format                    ruff format --check
#
# Runs every step even if an earlier one failed, prints one line per step (OK or FAIL)
# followed by the output of every failed step. Does not change any file.
# Exits with 1 if a step failed.

# Note for developers: the comment block above is printed by "help".
# Keep this script compatible with Bash 3.2 (see aims-development/doc/developerInfrastructure.md).
# test.sh tests this script with stubbed commands; do not call check.sh from test.sh in a way
# that runs test.sh again.

set -u

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_DIR" || exit 1

usage() {
    awk '
        NR == 1 { next }
        !/^#/   { exit }
        { sub(/^# ?/, ""); if (started || $0 != "") { started = 1; print } }
    ' "${BASH_SOURCE[0]}"
}

case "${1:-}" in
    "") ;;
    help|-h|--help) usage; exit 0 ;;
    *) usage >&2; echo "Error: unknown argument '$1'" >&2; exit 1 ;;
esac

FAILED=0
FINDINGS=""

# step NAME COMMAND...: runs the command and records its result.
step() {
    local name="$1" out
    shift
    if out="$("$@" 2>&1)"; then
        printf 'OK    %s\n' "$name"
    else
        printf 'FAIL  %s\n' "$name"
        FAILED=1
        FINDINGS="$FINDINGS
--- $name: $* ---
$out
"
    fi
}

step "Tests of the scripts" aims-development/scripts/test.sh
step "Consistency checks" aims-development/scripts/check-consistency.sh
step "Unit tests" python3 -m unittest discover -s aims-development/tests -t aims-development
step "Diagrams" python3 aims-development/scripts/check_diagrams.py
# Exists only until the end of the setup (setup/README.md).
if [ -e setup/scripts/check_state.py ]; then
    step "State of the AIMS" python3 setup/scripts/check_state.py
fi
step "Lint" ruff check
step "Format" ruff format --check

if [ "$FAILED" -ne 0 ]; then
    printf '%s' "$FINDINGS"
    exit 1
fi
