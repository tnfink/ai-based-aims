#!/usr/bin/env bash
#
# check.sh - Runs all tests and checks of aica-ai-ms with a single command.
#
# Usage:
#   aims-development/scripts/check.sh             run all steps, several at the same time
#   aims-development/scripts/check.sh --serial    run all steps one after another
#   aims-development/scripts/check.sh help        show this help
#
# Steps, run from the repository root:
#   tests of the scripts      aims-development/scripts/test.sh
#   consistency checks        aims-development/scripts/check-consistency.sh
#   unit tests                aims-development/scripts/run_tests.py (aims-development/tests/),
#                             with --serial: python3 -m unittest discover
#   diagrams                  aims-development/scripts/check_diagrams.py (needs mermaidx)
#   state of the AIMS         setup/scripts/check_state.py (until setup/ is removed)
#   lint                      ruff check
#   format                    ruff format --check
#
# Runs every step even if an earlier one failed, prints one line per step (OK or FAIL)
# followed by the output of every failed step. Does not change any file.
# Exits with 1 if a step failed, and with 130 if it was interrupted.
#
# The number of parallel processes is the number of processor cores, but at most 6. Use --serial to
# find out whether an error only occurs in parallel. The environment variable
# AIMS_CHECK_SERIAL=1 has the same effect; it is set for the tests, because some of them call check.sh.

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

MAX_JOBS=6
JOBS="$(getconf _NPROCESSORS_ONLN 2>/dev/null)" || JOBS=1
case "$JOBS" in ""|*[!0-9]*) JOBS=1 ;; esac
[ "$JOBS" -le "$MAX_JOBS" ] || JOBS="$MAX_JOBS"

case "${1:-}" in
    "") ;;
    --serial) JOBS=1 ;;
    help|-h|--help) usage; exit 0 ;;
    *) usage >&2; echo "Error: unknown argument '$1'" >&2; exit 1 ;;
esac
[ -z "${AIMS_CHECK_SERIAL:-}" ] || JOBS=1
[ "$JOBS" -gt 1 ] || export AIMS_CHECK_SERIAL=1

# All temporary files of the steps are in this directory, so nothing is left after an interruption.
CHECK_TMP="$(mktemp -d "${TMPDIR:-/tmp}/aims-check.XXXXXX")" || exit 1
export TMPDIR="$CHECK_TMP/tmp"
mkdir "$TMPDIR"
trap 'rm -rf "$CHECK_TMP"' EXIT

FAILED=0
FINDINGS=""

# run NAME COMMAND...: runs the command and stores its output and exit code.
run() {
    local name="$1" code=0
    shift
    "$@" >"$CHECK_TMP/$name.out" 2>&1 </dev/null || code=$?
    echo "$*" >"$CHECK_TMP/$name.command"
    echo "$code" >"$CHECK_TMP/$name.code"
}

# report NAME: prints the result of a step that has ended and records its findings.
report() {
    local name="$1"
    if [ "$(cat "$CHECK_TMP/$name.code" 2>/dev/null)" = "0" ]; then
        printf 'OK    %s\n' "$name"
    else
        printf 'FAIL  %s\n' "$name"
        FAILED=1
        FINDINGS="$FINDINGS
--- $name: $(cat "$CHECK_TMP/$name.command" 2>/dev/null) ---
$(cat "$CHECK_TMP/$name.out" 2>/dev/null)
"
    fi
}

test_scripts() { run "Tests of the scripts" aims-development/scripts/test.sh; }
consistency() { run "Consistency checks" aims-development/scripts/check-consistency.sh; }
unit_tests() {
    if [ "$JOBS" -gt 1 ]; then
        # One process is left for the other steps.
        run "Unit tests" python3 aims-development/scripts/run_tests.py "$((JOBS - 1))"
    else
        run "Unit tests" python3 -m unittest discover -s aims-development/tests -t aims-development
    fi
}
diagrams() { run "Diagrams" python3 aims-development/scripts/check_diagrams.py; }
# Exists only until the end of the setup (setup/README.md).
has_state() { [ -e setup/scripts/check_state.py ]; }
other_checks() {
    diagrams
    if has_state; then run "State of the AIMS" python3 setup/scripts/check_state.py; fi
    run "Lint" ruff check
    run "Format" ruff format --check
}

# start FUNCTION: runs the function in the background, in a process group of its own (set -m), so
# that an interruption can end it with all processes it has started. Sets PID.
PIDS=""
start() {
    set -m
    "$1" &
    PID=$!
    set +m
    PIDS="$PIDS $PID"
}

# signal_all SIGNAL: sends the signal to all process groups; fails if none exists any more.
signal_all() {
    local pid found=1
    for pid in $PIDS; do
        if kill -"$1" -- "-$pid" 2>/dev/null; then found=0; fi
    done
    return "$found"
}

# interrupted: ends all steps, after 2 seconds by force. The EXIT trap removes the files.
interrupted() {
    local i=0
    trap '' INT TERM HUP
    signal_all INT
    while [ "$i" -lt 20 ] && signal_all 0; do
        sleep 0.1
        i=$((i + 1))
    done
    signal_all KILL
    wait 2>/dev/null
    echo "Interrupted." >&2
    exit 130
}

if [ "$JOBS" -gt 1 ]; then
    trap interrupted INT TERM HUP
    start unit_tests
    UNIT_TESTS=$PID
    start test_scripts
    wait "$PID"
    report "Tests of the scripts"
    start consistency
    wait "$PID"
    report "Consistency checks"
    start other_checks
    wait "$UNIT_TESTS"
    report "Unit tests"
    wait "$PID"
else
    trap 'exit 130' INT TERM HUP
    test_scripts
    report "Tests of the scripts"
    consistency
    report "Consistency checks"
    unit_tests
    report "Unit tests"
    other_checks
fi
report "Diagrams"
if has_state; then report "State of the AIMS"; fi
report "Lint"
report "Format"

if [ "$FAILED" -ne 0 ]; then
    printf '%s' "$FINDINGS"
    exit 1
fi
