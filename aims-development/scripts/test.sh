#!/usr/bin/env bash
#
# test.sh - Automated tests for the development scripts in aims-development/scripts/.
#
# Usage:
#   aims-development/scripts/test.sh
#
# Runs all tests in temporary directories (the repository itself is not changed),
# prints one line per failed check and a summary. Exits with 1 if a check failed.
#
# Run it after every change to a script in aims-development/scripts/.

# Note for developers: keep this script compatible with Bash 3.2
# (see aims-development/doc/developerInfrastructure.md). Add tests for every new script or command.

set -u

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
# The directory of the development files, in this repository and in the test repositories.
DEV="aims-development"
TASKS="$REPO_DIR/$DEV/scripts/tasks.sh"
CHECK="$REPO_DIR/$DEV/scripts/check-consistency.sh"
CHECK_ALL="$REPO_DIR/$DEV/scripts/check.sh"

# Without a template, mktemp ignores TMPDIR on macOS.
TMP="$(mktemp -d "${TMPDIR:-/tmp}/aims-test.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT
# Set by check.sh --serial and by the unit tests; the tests below set it themselves.
unset AIMS_CHECK_SERIAL

CHECKS=0
FAILURES=0

fail() {
    FAILURES=$((FAILURES + 1))
    echo "FAIL: $*"
}

# check DESCRIPTION COMMAND...: the command must succeed.
check() {
    local description="$1"
    shift
    CHECKS=$((CHECKS + 1))
    "$@" >/dev/null 2>&1 || fail "$description"
}

# check_fails DESCRIPTION COMMAND...: the command must fail.
check_fails() {
    local description="$1"
    shift
    CHECKS=$((CHECKS + 1))
    if "$@" >/dev/null 2>&1; then fail "$description (expected an error)"; fi
}

# check_equal DESCRIPTION EXPECTED ACTUAL
check_equal() {
    CHECKS=$((CHECKS + 1))
    [ "$2" = "$3" ] || fail "$1: expected '$2', got '$3'"
}

# check_contains DESCRIPTION TEXT PATTERN (fixed string)
check_contains() {
    CHECKS=$((CHECKS + 1))
    printf '%s\n' "$2" | grep -qF -- "$3" || fail "$1: '$3' not found"
}

# check_not_contains DESCRIPTION TEXT PATTERN (fixed string)
check_not_contains() {
    CHECKS=$((CHECKS + 1))
    if printf '%s\n' "$2" | grep -qF -- "$3"; then fail "$1: '$3' found"; fi
}

# field FILE LABEL: value of a header table row, like tasks.sh reads it.
field() {
    awk -F'|' -v label="**$2**" '{
        k = $2; gsub(/^[ \t]+|[ \t]+$/, "", k)
        if (k == label) { v = $3; gsub(/<!--.*-->/, "", v); gsub(/^[ \t]+|[ \t]+$/, "", v); print v; exit }
    }' "$1"
}

# ---------------------------------------------------------------------------
# tasks.sh
# ---------------------------------------------------------------------------

test_tasks() {
    export AITASKS_DIR="$TMP/tasks"
    local out file

    # help
    out="$("$TASKS" help)"
    check_contains "help lists 'list'" "$out" "tasks.sh list"
    check_contains "help lists 'new'" "$out" "tasks.sh new"
    check_contains "help lists 'status'" "$out" "tasks.sh status"
    check_fails "unknown command is rejected" "$TASKS" frobnicate

    # list without task directory
    out="$("$TASKS" list)"
    check_equal "list without tasks prints only the header" "ID   STATUS   SHORT DESCRIPTION" "$out"

    # new
    out="$("$TASKS" new "Define quality objectives based on ISO 25010")"
    file="$AITASKS_DIR/TASK-0001-define-quality-objectives-based-on-iso.md"
    check "new creates the file with a slug cut at a word boundary" test -f "$file"
    check_contains "new reports the created task" "$out" "Created TASK-0001"
    check_equal "new sets the ID" "TASK-0001" "$(field "$file" ID)"
    check_equal "new sets the short description" \
        "Define quality objectives based on ISO 25010" "$(field "$file" "Short description")"
    check_equal "new sets the status open" "open" "$(field "$file" Status)"
    check_contains "new sets the title" "$(cat "$file")" "# TASK-0001: Define quality objectives"
    check_contains "new adds the creation to the history" "$(tail -1 "$file")" "| open   | Task created"
    check_not_contains "new leaves no placeholders" "$(cat "$file")" "{{"

    "$TASKS" new 'Special & chars \1 "quoted"' >/dev/null
    check_equal "new keeps special characters" 'Special & chars \1 "quoted"' \
        "$(field "$AITASKS_DIR"/TASK-0002-*.md "Short description")"
    check_fails "new rejects an empty description" "$TASKS" new "   "
    check_fails "new rejects '|'" "$TASKS" new "a | b"
    check_fails "new rejects several arguments" "$TASKS" new a b

    # next ID after a gap
    mv "$AITASKS_DIR"/TASK-0002-*.md "$AITASKS_DIR/TASK-0009-gap.md"
    sed -i.bak 's/| TASK-0002 |/| TASK-0009 |/' "$AITASKS_DIR/TASK-0009-gap.md" && rm "$AITASKS_DIR"/*.bak
    "$TASKS" new "After the gap" >/dev/null
    check "new continues after the highest ID" test -f "$AITASKS_DIR/TASK-0010-after-the-gap.md"

    # list with filter and dependencies
    sed -i.bak 's/^| \*\*Dependencies\*\*  |.*/| **Dependencies**  | TASK-0001, TASK-0009 |/' \
        "$AITASKS_DIR/TASK-0010-after-the-gap.md" && rm "$AITASKS_DIR"/*.bak
    out="$("$TASKS" list)"
    check_not_contains "list hides dependencies by default" "$out" "DEPENDS ON"
    check_contains "list shows all tasks" "$out" "TASK-0010"
    out="$("$TASKS" list -deps)"
    check_contains "list -deps shows the dependency column" "$out" "DEPENDS ON"
    check_contains "list -deps shows dependencies" "$out" "TASK-0001, TASK-0009"
    check_fails "list rejects an invalid state" "$TASKS" list finished
    check_fails "list rejects an unknown option" "$TASKS" list -x
    check_fails "list rejects two states" "$TASKS" list open "done"

    # status
    file="$AITASKS_DIR/TASK-0001-define-quality-objectives-based-on-iso.md"
    out="$("$TASKS" status TASK-0001 in-work "Implementation started")"
    check_contains "status reports the change" "$out" "TASK-0001: open -> in-work"
    check_equal "status changes the status" "in-work" "$(field "$file" Status)"
    check_contains "status keeps the comment in the status cell" "$(cat "$file")" \
        "in-work <!-- One of: open, in-work, waiting, done, aborted -->"
    check_contains "status adds a history row" "$(tail -1 "$file")" "| in-work | Implementation started |"
    check_fails "status requires a reason for waiting" "$TASKS" status TASK-0001 waiting
    check_fails "status requires a reason for aborted" "$TASKS" status 1 aborted
    check_fails "status rejects '|' in the comment" "$TASKS" status 1 waiting "a | b"
    check_fails "status rejects the current status" "$TASKS" status 1 in-work
    check_fails "status rejects an invalid state" "$TASKS" status 1 finished
    check_fails "status rejects an unknown task" "$TASKS" status TASK-0099 "done"
    "$TASKS" status 1 "done" >/dev/null
    check_equal "status accepts a short ID" "done" "$(field "$file" Status)"
    check_equal "the history has one row per status change" "3" \
        "$(grep -c '^| 20[0-9][0-9]-' "$file")"
    out="$("$TASKS" list "done")"
    check_contains "list filters by status" "$out" "TASK-0001"
    check_not_contains "list filter excludes other tasks" "$out" "TASK-0010"

    unset AITASKS_DIR
}

# task_body: prints the sections of a complete task.
task_body() {
    printf '## Motivation\n\nWhy & \\1 "how".\n\n## Task description\n\nDo it.\n\n'
    printf '## Acceptance criteria\n\n- [ ] It works.\n'
}

# refuse DESCRIPTION MESSAGE BODY ARGUMENTS...: "tasks.sh new" with BODY as standard input
# must fail and print MESSAGE.
refuse() {
    local description="$1" message="$2" text="$3" out
    shift 3
    CHECKS=$((CHECKS + 1))
    if out="$(printf '%s\n' "$text" | "$TASKS" new "$@" 2>&1)"; then
        fail "new accepts $description"
    fi
    check_contains "new explains $description" "$out" "$message"
}

test_new_task() {
    local out file body="$TMP/body.md" expected before i

    # The empty template
    export AITASKS_DIR="$TMP/template task"
    out="$("$TASKS" new "First")"
    check_contains "new without --body notes that the template must be filled in" "$out" \
        "Note: fill in the template"
    check_fails "tasks.sh check fails on an empty template" "$TASKS" check

    # A complete task in one call
    export AITASKS_DIR="$TMP/new tasks"
    task_body | "$TASKS" new "First" --body - >/dev/null
    task_body > "$body"
    out="$("$TASKS" new "Second" --deps 1 --link https://example.com/browse/P-1 --body "$body")"
    file="$AITASKS_DIR/TASK-0002-second.md"
    check_equal "new with --body prints only the created task" "Created TASK-0002: $file" "$out"
    check_equal "new sets the dependencies" "TASK-0001" "$(field "$file" Dependencies)"
    check_equal "new sets the external link" "https://example.com/browse/P-1" \
        "$(field "$file" "External link")"
    expected="$(task_body)"
    check_equal "new copies the sections unchanged" "$expected" \
        "$(sed -n '/^## Motivation/,/^## History/p' "$file" | sed '$d')"
    check_contains "new adds the creation to the history" "$(tail -1 "$file")" "| open   | Task created"
    { printf '\n'; task_body; printf '\n## Results\n\n```\n## History\n```\n\n'; } \
        | awk '{ printf "%s\r\n", $0 }' \
        | "$TASKS" new --body - --deps "TASK-0001, TASK-0002" "Third" >/dev/null
    file="$AITASKS_DIR/TASK-0003-third.md"
    check_equal "new accepts several dependencies" "TASK-0001, TASK-0002" "$(field "$file" Dependencies)"
    check_equal "new uses none without --link" "none" "$(field "$file" "External link")"
    check_equal "new uses none without --deps" "none" \
        "$(field "$AITASKS_DIR/TASK-0001-first.md" Dependencies)"
    check_contains "new accepts further sections" "$(cat "$file")" "## Results"
    check_equal "new removes carriage returns" "0" "$(tr -cd '\r' < "$file" | wc -c | tr -d ' ')"
    check "tasks.sh check passes on the created tasks" "$TASKS" check
    "$TASKS" status 3 in-work >/dev/null
    check_contains "status works on a created task" "$(tail -1 "$file")" "| in-work |"

    # Invalid input creates no file
    before="$(ls -A "$AITASKS_DIR")"
    for i in "Motivation" "Task description" "Acceptance criteria"; do
        refuse "a missing section $i" "missing section \"$i\"" \
            "$(task_body | sed "s/^## $i/## Other/")" "Bad" --body -
    done
    refuse "an empty section" 'section "Task description" is empty' \
        "$(task_body | sed '/^Do it/d')" "Bad" --body -
    refuse "a duplicate section" "exists more than once" "$(task_body; task_body)" "Bad" --body -
    refuse "a missing criterion" "no acceptance criterion" \
        "$(task_body | sed 's/^- \[ \]/-/')" "Bad" --body -
    refuse "a section History" "is added by the script" \
        "$(task_body; printf '\n## History\n\nx\n')" "Bad" --body -
    refuse "text before the sections" "text before the first section" \
        "$(echo "# Title"; task_body)" "Bad" --body -
    refuse "an open code block" "code block is not closed" "$(task_body; echo '```')" "Bad" --body -
    refuse "a template comment" "template comment not replaced" \
        "$(task_body; echo '- [ ] <!-- e.g. Command Y prints Z for input W -->')" "Bad" --body -
    refuse "an empty body" "missing section" "" "Bad" --body -
    refuse "an unknown dependency" "task TASK-0099 not found" "$expected" "Bad" --deps 1,99 --body -
    refuse "an invalid dependency" "invalid task ID" "$expected" "Bad" --deps First --body -
    refuse "'|' in the link" "must not contain '|'" "$expected" "Bad" --link "a|b" --body -
    refuse "'|' in the description" "must not contain '|'" "$expected" "a | b" --body -
    refuse "a line break in the description" "must not contain line breaks" "$expected" \
        "$(printf 'a\nb')" --body -
    refuse "a missing file" "file not found" "" "Bad" --body "$TMP/missing.md"
    refuse "--deps without --body" "need --body" "" "Bad" --deps 1
    refuse "an option without a value" "needs a value" "" "Bad" --body
    refuse "an unknown option" "unknown option" "" "Bad" --foo
    refuse "a missing description" "usage:" "$expected" --body -
    check_equal "new creates no file for invalid input" "$before" "$(ls -A "$AITASKS_DIR")"

    # Calls at the same moment
    before="$(cat "$AITASKS_DIR"/*.md | cksum)"
    for i in 1 2 3 4 5 6 7 8; do
        "$TASKS" new "Parallel $i" --body "$body" >"$TMP/parallel-$i" 2>&1 &
    done
    wait
    check_equal "every parallel call creates its own task with a unique ID" \
        "$(for i in 04 05 06 07 08 09 10 11; do echo "TASK-00$i"; done)" \
        "$(ls "$AITASKS_DIR" | sed -n 's/^\(TASK-[0-9]*\)-parallel-[1-8]\.md$/\1/p' | sort)"
    check "the tasks of parallel calls are well-formed" "$TASKS" check
    check_equal "parallel calls change no existing file" "$before" \
        "$(cat "$AITASKS_DIR"/TASK-000[123]-*.md | cksum)"

    # A lock left by an interrupted call
    : > "$AITASKS_DIR/.new.lock"
    out="$(TASKS_LOCK_TIMEOUT=0 "$TASKS" new "Locked" --body "$body" 2>&1)"
    check_contains "new explains how to remove a lock" "$out" "rm '$AITASKS_DIR/.new.lock'"
    check "new does not remove the lock of another call" test -f "$AITASKS_DIR/.new.lock"
    mv "$AITASKS_DIR/.new.lock" "$TMP/removed.lock"
    check "new works after the lock is removed" "$TASKS" new "Unlocked" --body "$body"
    check "new removes its lock" test ! -e "$AITASKS_DIR/.new.lock"

    unset AITASKS_DIR
}

# ---------------------------------------------------------------------------
# check-consistency.sh
# ---------------------------------------------------------------------------

# make_check_repo DIR: creates a minimal repository that passes all checks: two
# tasks (TASK-0002 depends on TASK-0001), one skill and a valid link.
make_check_repo() {
    local dir="$1"
    mkdir -p "$dir/$DEV/scripts" "$dir/$DEV/aitasks" "$dir/skills/demo" "$dir/.claude" "$dir/$DEV/doc"
    cp "$CHECK" "$TASKS" "$dir/$DEV/scripts/"
    printf -- '---\nname: demo\ndescription: A demo skill.\n---\n' > "$dir/skills/demo/SKILL.md"
    ln -s ../skills "$dir/.claude/skills"
    printf '# AGENTS.md\n\n| Skill | Use |\n|---|---|\n| `demo` | demo |\n' > "$dir/AGENTS.md"
    echo "# Doc" > "$dir/$DEV/doc/a.md"
    echo "See [a](aims-development/doc/a.md) and [web](https://example.com)." > "$dir/README.md"
    task_body | "$dir/$DEV/scripts/tasks.sh" new "First" --body - >/dev/null
    task_body | "$dir/$DEV/scripts/tasks.sh" new "Second" --deps TASK-0001 --body - >/dev/null
}

# set_deps FILE DEPENDENCIES: sets the Dependencies row of a task file.
set_deps() {
    sed -i.bak "s/^| \*\*Dependencies\*\*  |.*/| **Dependencies**  | $2 |/" "$1" && rm "$1.bak"
}

test_check() {
    local repo out

    check_contains "check help shows the usage" "$("$CHECK" help)" "Usage:"
    check_fails "check rejects an unknown argument" "$CHECK" foo

    repo="$TMP/check-ok"
    make_check_repo "$repo"
    check "check passes on a consistent repository" "$repo/$DEV/scripts/check-consistency.sh"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_equal "check prints one OK line per check" "5" "$(printf '%s\n' "$out" | grep -c '^OK ')"

    repo="$TMP/check-script"
    make_check_repo "$repo"
    chmod -x "$repo/$DEV/scripts/tasks.sh"
    mkdir "$repo/scripts"
    printf 'if then\n' | tee "$repo/$DEV/scripts/broken.sh" > "$repo/scripts/broken.sh"
    chmod +x "$repo/$DEV/scripts/broken.sh" "$repo/scripts/broken.sh"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_fails "check fails on a script error" "$repo/$DEV/scripts/check-consistency.sh"
    check_contains "check finds a non-executable script" "$out" "not executable: aims-development/scripts/tasks.sh"
    check_contains "check finds a syntax error" "$out" "syntax error: aims-development/scripts/broken.sh"
    check_contains "check finds a syntax error in an AIMS script" "$out" "syntax error: scripts/broken.sh"

    repo="$TMP/check-deps"
    make_check_repo "$repo"
    set_deps "$repo/$DEV/aitasks/TASK-0002-second.md" "TASK-0001, TASK-0009"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds an unknown dependency" "$out" "TASK-0002: unknown dependency TASK-0009"
    set_deps "$repo/$DEV/aitasks/TASK-0002-second.md" "TASK-0001"
    set_deps "$repo/$DEV/aitasks/TASK-0001-first.md" "TASK-0002"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds a dependency cycle" "$out" "cycle: TASK-0001 -> TASK-0002 -> TASK-0001"
    check_contains "a cycle fails only QA-4" "$out" "OK    QA-3"

    repo="$TMP/check-tasks"
    make_check_repo "$repo"
    cp "$repo/$DEV/aitasks/TASK-0002-second.md" "$repo/$DEV/aitasks/TASK-0002-other.md"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_fails "check fails on a duplicate task ID" "$repo/$DEV/scripts/check-consistency.sh"
    check_contains "check finds a duplicate task ID" "$out" \
        "duplicate ID TASK-0002: TASK-0002-other.md, TASK-0002-second.md"
    mv "$repo/$DEV/aitasks/TASK-0002-other.md" "$repo/$DEV/aitasks/TASK-0003-other.md"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds an ID that does not match the file name" "$out" \
        "TASK-0003-other.md: the ID TASK-0002 does not match the file name"
    sed -e 's/^| \*\*ID\*\*.*/| **ID**            | TASK-0003 |/' -e '/^## Motivation/d' \
        "$repo/$DEV/aitasks/TASK-0002-second.md" > "$repo/$DEV/aitasks/TASK-0003-other.md"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds an ID that does not match the title" "$out" \
        "the ID TASK-0002 of the title does not match the ID TASK-0003"
    check_contains "check finds a missing section" "$out" \
        'TASK-0003-other.md: missing section "Motivation"'

    repo="$TMP/check-template"
    make_check_repo "$repo"
    "$repo/$DEV/scripts/tasks.sh" new "Template" >/dev/null
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check reports template comments in QA-3" "$out" "FAIL  QA-3"
    check_equal "check finds every template comment" "8" \
        "$(printf '%s\n' "$out" | grep -c 'template comment not replaced')"
    check_contains "template comments fail only QA-3" "$out" "OK    QA-4"

    repo="$TMP/check-skills"
    make_check_repo "$repo"
    mkdir "$repo/skills/other"
    printf -- '---\nname: wrong\n---\n' > "$repo/skills/other/SKILL.md"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds bad skill frontmatter" "$out" "bad frontmatter: skills/other/SKILL.md"
    check_contains "check finds a skill missing in AGENTS.md" "$out" "not in the skills table of AGENTS.md: other"

    repo="$TMP/check-links"
    make_check_repo "$repo"
    echo "[missing](missing.md)" >> "$repo/$DEV/doc/a.md"
    out="$("$repo/$DEV/scripts/check-consistency.sh")"
    check_contains "check finds a broken link" "$out" "aims-development/doc/a.md: missing.md"
    check_contains "check reports the failed check" "$out" "FAIL  QA-6"
}

# ---------------------------------------------------------------------------
# check.sh
# ---------------------------------------------------------------------------

# make_check_all_repo DIR: creates a repository with check.sh and stubs for all the
# commands it calls (test.sh and check-consistency.sh in aims-development/scripts/, python3 and
# ruff in DIR/bin). The real test.sh is never called, so there is no recursion.
make_check_all_repo() {
    local dir="$1" stub
    mkdir -p "$dir/$DEV/scripts" "$dir/bin"
    cp "$CHECK_ALL" "$dir/$DEV/scripts/"
    for stub in $DEV/scripts/test.sh $DEV/scripts/check-consistency.sh bin/python3 bin/ruff; do
        printf '#!/usr/bin/env bash\necho "stub %s $*"\n' "$stub" > "$dir/$stub"
        chmod +x "$dir/$stub"
    done
}

# results OUTPUT: the results without the findings, e.g. "OK Lint,FAIL Format".
results() {
    printf '%s\n' "$1" | sed -E '/^$/,$d; s/^(OK|FAIL) +//' | tr '\n' ','
}

test_check_all() {
    local repo out order

    check_contains "check.sh help shows the usage" "$("$CHECK_ALL" help)" "Usage:"
    check_fails "check.sh rejects an unknown argument" "$CHECK_ALL" foo

    repo="$TMP/check-all-ok"
    make_check_all_repo "$repo"
    check "check.sh passes when all steps pass" env PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh"
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_equal "check.sh prints one OK line per step" "6" "$(printf '%s\n' "$out" | grep -c '^OK ')"

    mkdir -p "$repo/setup/scripts" && touch "$repo/setup/scripts/check_state.py"
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_contains "check.sh checks the state while setup/ exists" "$out" "OK    State of the AIMS"

    order="Tests of the scripts,Consistency checks,Unit tests,Diagrams,State of the AIMS,Lint,Format,"
    # Shows which command runs the unit tests; the slow first step ends after the others.
    printf '#!/usr/bin/env bash\necho "stub $*"\nexit 1\n' > "$repo/bin/python3"
    printf '#!/usr/bin/env bash\nsleep 0.3\n' > "$repo/$DEV/scripts/test.sh"
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_equal "check.sh keeps the order of the steps" "$order" "$(results "$out")"
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh" --serial)"
    check_equal "check.sh --serial has the same order" "$order" "$(results "$out")"
    check_contains "check.sh --serial does not split the unit tests" "$out" "stub -m unittest discover"
    out="$(AIMS_CHECK_SERIAL=1 PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_contains "AIMS_CHECK_SERIAL has the same effect" "$out" "stub -m unittest discover"
    check_contains "check.sh help describes --serial" "$("$CHECK_ALL" help)" "check.sh --serial "

    repo="$TMP/check-all-fail"
    make_check_all_repo "$repo"
    printf '#!/usr/bin/env bash\necho "lint finding in $*"\nexit 1\n' > "$repo/bin/ruff"
    check_fails "check.sh fails when a step fails" env PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh"
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_contains "check.sh checks the diagrams" "$out" "OK    Diagrams"
    check_contains "check.sh reports the failed step" "$out" "FAIL  Lint"
    check_contains "check.sh runs the steps after a failure" "$out" "FAIL  Format"
    check_contains "check.sh keeps the earlier steps" "$out" "OK    Unit tests"
    check_contains "check.sh prints the output of a failed step" "$out" "lint finding in check"
}

# A part of the unit tests that fails or does not run, with the real run_tests.py.
test_check_unit_tests() {
    local repo="$TMP/check-unit" out mode tests
    make_check_all_repo "$repo"
    rm "$repo/bin/python3"
    cp "$REPO_DIR/$DEV/scripts/run_tests.py" "$repo/$DEV/scripts/"
    echo 'print("diagrams")' > "$repo/$DEV/scripts/check_diagrams.py"
    tests="$repo/$DEV/tests"
    mkdir "$tests"
    touch "$tests/__init__.py"
    cat > "$tests/test_good.py" <<'END'
import unittest


class GoodTest(unittest.TestCase):
    run_alone = True

    def test_one(self):
        pass

    def test_two(self):
        pass
END
    out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
    check_contains "check.sh passes with real unit tests" "$out" "OK    Unit tests"

    sed -e 's/GoodTest/BadTest/' -e '/run_alone/d' -e 's/pass/self.fail("unit finding")/' \
        "$tests/test_good.py" > "$tests/test_bad.py"
    for mode in "" --serial; do
        check_fails "check.sh $mode fails when a unit test fails" \
            env PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh" $mode
        out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh" $mode)"
        check_contains "check.sh $mode reports the failed unit tests" "$out" "FAIL  Unit tests"
        check_contains "check.sh $mode prints the output of the failed test" "$out" "unit finding"
    done

    # unittest does not count the tests of a class that is skipped as a whole.
    cat > "$tests/test_bad.py" <<'END'
import unittest


class MissingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        raise unittest.SkipTest("missing")

    def test_missing(self):
        pass
END
    out="$(python3 "$repo/$DEV/scripts/run_tests.py" 2)"
    check_fails "run_tests.py fails when a test did not run" \
        python3 "$repo/$DEV/scripts/run_tests.py" 2
    check_contains "run_tests.py compares the numbers" "$out" "Ran 2 of 3 tests"
    check_contains "run_tests.py names the missing test" "$out" \
        "Ran 0 instead of 1 tests: tests.test_bad.MissingTest.test_missing"
    if [ "$(getconf _NPROCESSORS_ONLN)" -gt 1 ]; then
        out="$(PATH="$repo/bin:$PATH" "$repo/$DEV/scripts/check.sh")"
        check_contains "check.sh fails when a test did not run" "$out" "FAIL  Unit tests"
    fi

    echo "import missing_module" > "$tests/test_bad.py"
    check_contains "run_tests.py reports a test file that cannot be loaded" \
        "$(python3 "$repo/$DEV/scripts/run_tests.py" 2)" "No module named 'missing_module'"
    check_fails "run_tests.py needs the number of processes" \
        python3 "$repo/$DEV/scripts/run_tests.py"
}

# ---------------------------------------------------------------------------

test_tasks
test_new_task
test_check
test_check_all
test_check_unit_tests

echo "$CHECKS checks, $FAILURES failed."
[ "$FAILURES" -eq 0 ]
