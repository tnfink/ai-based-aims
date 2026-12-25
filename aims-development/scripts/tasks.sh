#!/usr/bin/env bash
#
# tasks.sh - Helper for handling AI tasks stored in aims-development/aitasks/.
#
# Usage:
#   aims-development/scripts/tasks.sh COMMAND
#
# Commands:
#   tasks.sh list [-deps] [STATE]        List tasks (ID, status, short description),
#                                        optionally only those with the given STATE;
#                                        -deps also shows the dependencies of each task
#   tasks.sh new SHORT_DESCRIPTION [--deps IDS] [--link URL] --body FILE
#                                        Create a complete task with the next free ID
#                                        (TASK-0001, TASK-0002, ...) and status open.
#                                        FILE (or - for standard input) contains the
#                                        sections "## Motivation", "## Task description"
#                                        and "## Acceptance criteria" (with at least one
#                                        "- [ ] ..."), and optionally further sections;
#                                        title, header table and History are added.
#                                        IDS: tasks that must be done first, e.g.
#                                        TASK-0002,TASK-0005; URL: an external task
#                                        (default of both: none)
#   tasks.sh new SHORT_DESCRIPTION       Create an empty template to be filled in with an editor;
#                                        the checks fail until this is done
#   tasks.sh check                       Check that all task files are well-formed: unique
#                                        ID, equal in file name, header table and title;
#                                        all sections; no template comments left
#   tasks.sh status ID STATE [COMMENT]
#                                        Set the status of task ID (e.g. TASK-0003) and
#                                        add a row to its History; COMMENT is required
#                                        for waiting and aborted (state the reason)
#   tasks.sh help                        Show this help
#
# STATE is one of: open, in-work, waiting, done, aborted
#
# Task files are all *.md files in aims-development/aitasks/.
# The directory can be overridden with the environment variable AITASKS_DIR.

# Note for developers: the comment block above is printed by "help" (it ends at the
# first non-comment line). Document every new command there.
# The template for new tasks is defined in the function print_template below.
# "new" holds a lock (the file .new.lock in aims-development/aitasks/) while it takes the next
# ID and creates the file; TASKS_LOCK_TIMEOUT sets how many seconds it waits for
# another call (used by the tests).
# Keep this script compatible with Bash 3.2 (see aims-development/doc/developerInfrastructure.md).

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TASKS_DIR="${AITASKS_DIR:-$REPO_DIR/aims-development/aitasks}"
VALID_STATES="open in-work waiting done aborted"

# usage: prints the header comment of this script (all comment lines after the
# shebang up to the first non-comment line), without the leading "# ".
# Skips the leading empty "#" line, so the help starts with the script name.
usage() {
    awk '
        NR == 1 { next }
        !/^#/   { exit }
        { sub(/^# ?/, ""); if (started || $0 != "") { started = 1; print } }
    ' "${BASH_SOURCE[0]}"
}

die() {
    echo "Error: $*" >&2
    exit 1
}

# Temporary directory and lock of this call; removed at the exit, also after an interruption.
WORK_DIR=""
LOCK_FILE=""
cleanup() {
    [ -z "$WORK_DIR" ] || rm -rf "$WORK_DIR"
    [ -z "$LOCK_FILE" ] || rm -f "$LOCK_FILE"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' HUP TERM

is_valid_state() {
    local state
    for state in $VALID_STATES; do
        [ "$state" = "$1" ] && return 0
    done
    return 1
}

# get_field FILE LABEL
# Prints the value of a row "| **LABEL** | value |" in the task's header table,
# with HTML comments and surrounding whitespace removed.
get_field() {
    awk -F'|' -v label="**$2**" '
        {
            key = $2
            gsub(/^[ \t]+|[ \t]+$/, "", key)
            if (key == label) {
                value = $3
                gsub(/<!--.*-->/, "", value)
                gsub(/^[ \t]+|[ \t]+$/, "", value)
                print value
                exit
            }
        }' "$1"
}

# task_files: prints all task files, one per line, sorted by name.
task_files() {
    local file
    for file in "$TASKS_DIR"/*.md; do
        [ -e "$file" ] || continue
        echo "$file"
    done
}

# cmd_list [-deps] [STATE]: options and STATE may be given in any order.
cmd_list() {
    local filter="" show_deps=false arg
    for arg in "$@"; do
        case "$arg" in
            -deps|--deps) show_deps=true ;;
            -*) die "unknown option '$arg' for 'list'" ;;
            *)
                [ -z "$filter" ] || die "only one STATE allowed for 'list'"
                filter="$arg"
                ;;
        esac
    done
    if [ -n "$filter" ] && ! is_valid_state "$filter"; then
        die "invalid state '$filter' (valid: $VALID_STATES)"
    fi

    # Rows are collected tab-separated first, so the column widths can be
    # computed from the content (the dependency lists vary in length).
    local file id status dependencies description
    {
        if $show_deps; then
            printf 'ID\tSTATUS\tDEPENDS ON\tSHORT DESCRIPTION\n'
        else
            printf 'ID\tSTATUS\tSHORT DESCRIPTION\n'
        fi
        while IFS= read -r file; do
            [ -n "$file" ] || continue
            status="$(get_field "$file" "Status")"
            if [ -n "$filter" ] && [ "$status" != "$filter" ]; then
                continue
            fi
            id="$(get_field "$file" "ID")"
            description="$(get_field "$file" "Short description")"
            if $show_deps; then
                dependencies="$(get_field "$file" "Dependencies")"
                case "$dependencies" in
                    ""|none|None|NONE) dependencies="-" ;;
                esac
                printf '%s\t%s\t%s\t%s\n' "${id:-?}" "${status:-?}" "$dependencies" "$description"
            else
                printf '%s\t%s\t%s\n' "${id:-?}" "${status:-?}" "$description"
            fi
        done <<EOF
$(task_files)
EOF
    } | format_columns
}

# format_columns: reads tab-separated rows and prints them as aligned columns
# (the last column is not padded).
format_columns() {
    awk -F'\t' '
        {
            rows[NR] = $0
            for (i = 1; i < NF; i++) if (length($i) > width[i]) width[i] = length($i)
        }
        END {
            for (r = 1; r <= NR; r++) {
                n = split(rows[r], cols, "\t")
                line = ""
                for (i = 1; i < n; i++) line = line sprintf("%-" width[i] "s   ", cols[i])
                print line cols[n]
            }
        }'
}

# next_id: prints the next free task ID (highest existing number + 1), considering
# both the ID fields and the file names of existing tasks.
next_id() {
    local file id number max=0
    while IFS= read -r file; do
        [ -n "$file" ] || continue
        for id in "$(get_field "$file" "ID")" "$(basename "$file")"; do
            number="$(echo "$id" | sed -n 's/^TASK-\([0-9][0-9]*\).*/\1/p')"
            [ -n "$number" ] || continue
            number=$((10#$number))
            [ "$number" -gt "$max" ] && max="$number"
        done
    done <<EOF
$(task_files)
EOF
    printf 'TASK-%04d\n' $((max + 1))
}

# slugify TEXT: lowercase, non-alphanumerics replaced by "-", at most 40 characters.
# Longer slugs are cut at a word boundary (a single word longer than 40 characters is cut).
slugify() {
    local slug short
    slug="$(echo "$1" | tr '[:upper:]' '[:lower:]' \
        | sed -e 's/[^a-z0-9][^a-z0-9]*/-/g' -e 's/^-//' -e 's/-$//')"
    if [ "${#slug}" -le 40 ]; then
        echo "$slug"
        return
    fi
    # Keep 41 characters, so a word ending exactly at position 40 is kept,
    # then drop the last (incomplete) word.
    short="$(echo "$slug" | cut -c1-41 | sed 's/-[^-]*$//')"
    if [ "${#short}" -gt 40 ] || [ -z "$short" ]; then
        short="$(echo "$slug" | cut -c1-40)"
    fi
    echo "$short"
}

# find_task ID: prints the file of the task with the given ID (TASK-0003, or just 3 / 0003).
find_task() {
    local id="$1" file
    case "$id" in
        TASK-*) ;;
        *[!0-9]*|"") die "invalid task ID '$1' (expected e.g. TASK-0003)" ;;
        *) id="$(printf 'TASK-%04d' $((10#$id)))" ;;
    esac
    while IFS= read -r file; do
        [ -n "$file" ] || continue
        if [ "$(get_field "$file" "ID")" = "$id" ]; then
            echo "$file"
            return
        fi
    done <<EOF
$(task_files)
EOF
    die "task $id not found in $TASKS_DIR"
}

# cmd_status ID STATE [COMMENT]: sets the status of a task and records the change
# in its History section.
cmd_status() {
    local file new_state="$2" comment="${3:-}" old_state timestamp
    file="$(find_task "$1")"
    is_valid_state "$new_state" || die "invalid state '$new_state' (valid: $VALID_STATES)"
    case "$comment" in
        *'|'*) die "COMMENT must not contain '|'" ;;
    esac
    if [ -z "$comment" ]; then
        case "$new_state" in
            waiting|aborted) die "a COMMENT with the reason is required for '$new_state'" ;;
        esac
    fi
    old_state="$(get_field "$file" "Status")"
    [ "$old_state" != "$new_state" ] || die "$1 already has the status '$new_state'"
    timestamp="$(date +%Y-%m-%dT%H:%M%z)"

    # Pass 1 finds the last table row of the History section; pass 2 replaces the
    # status value (keeping the comment in the cell) and appends the new history row.
    STATE="$new_state" ROW="| $timestamp | $new_state | $comment |" awk -F'|' -v OFS='|' '
        NR == FNR {
            if (/^## /) in_history = ($0 ~ /^## History/)
            if (in_history && /^\|/) last_row = FNR
            next
        }
        {
            key = $2
            gsub(/^[ \t]+|[ \t]+$/, "", key)
            if (key == "**Status**") {
                if (!sub(/^[ \t]*[a-z-]+/, " " ENVIRON["STATE"], $3)) $3 = " " ENVIRON["STATE"] " " $3
            }
            print
            if (FNR == last_row) print ENVIRON["ROW"]
        }
        END { if (!last_row) exit 1 }
    ' "$file" "$file" > "$file.tmp" || { rm -f "$file.tmp"; die "no History table found in $file"; }
    mv "$file.tmp" "$file"

    echo "$(get_field "$file" "ID"): ${old_state:-?} -> $new_state"
}

# print_template: prints the template for a new task. The placeholders {{ID}},
# {{DESCRIPTION}} and {{TIMESTAMP}} are replaced by cmd_new. The rows "ID", "Status",
# "Dependencies" and "Short description" are read by get_field, so keep their format intact.
print_template() {
    cat <<'TEMPLATE'
# {{ID}}: {{DESCRIPTION}}

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | {{ID}} |
| **Short description** | {{DESCRIPTION}} |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | <!-- Optional, e.g. https://jira.example.com/browse/PROJ-123; otherwise "none" -->  |
| **Dependencies**  | <!-- IDs of tasks that must be done first, e.g. TASK-0002, TASK-0005; otherwise "none" --> |

## Motivation

<!--
  Why is this task important? What problem does it solve, who benefits,
  and what happens if it is not done? Give the AI enough context to make
  sensible decisions in situations the task description does not cover.
-->

## Task description

<!--
  What needs to be done? Describe the expected changes, relevant files,
  components or documents in aims-development/doc/, constraints, and anything that is
  explicitly out of scope.
-->

## Acceptance criteria

<!--
  Concrete, verifiable conditions that must all be met for the task to be
  considered done. Prefer criteria that can be checked by a command, test,
  or inspection.
-->

- [ ] <!-- e.g. Feature X behaves as described when ... -->
- [ ] <!-- e.g. Automated tests for X exist and pass (aims-development/scripts/test.sh) -->
- [ ] <!-- e.g. Command Y prints Z for input W -->

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| {{TIMESTAMP}} | open   | Task created  |
TEMPLATE
}

# template_comments: prints the texts that identify the comments of the template which must be
# replaced: every one-line comment and the first text line of every longer comment, without
# the comments that stay in a task file (Status row and History).
template_comments() {
    print_template | awk '
        /^\| \*\*Status\*\*/ || /^<!-- All status changes/ { next }
        in_comment { sub(/^[ \t]+/, ""); print; in_comment = 0; next }
        /^<!--$/   { in_comment = 1; next }
        (pos = index($0, "<!--")) > 0 {
            text = substr($0, pos)
            print substr(text, 1, index(text, "-->") + 2)
        }'
}

# file_problems FILE: prints what is not well-formed in one task file, one problem per line.
# Lines in code blocks are neither sections nor comments.
file_problems() {
    NAME="$(basename "$1")" COMMENTS="$(template_comments)" awk -F'|' '
        BEGIN {
            name = ENVIRON["NAME"]
            file_id = match(name, /^TASK-[0-9]+/) ? substr(name, 1, RLENGTH) : ""
            if (file_id == "") print name ": the file name does not start with a task ID"
            comments = split(ENVIRON["COMMENTS"], comment, "\n")
            sections = split("Motivation,Task description,Acceptance criteria,History", section, ",")
        }
        { sub(/\r$/, "") }
        FNR == 1 && match($0, /^# TASK-[0-9]+:/) { title_id = substr($0, 3, RLENGTH - 3) }
        /^[ \t]*(```|~~~)/ { code = !code; next }
        code { next }
        /^## / { heading = substr($0, 4); sub(/[ \t]+$/, "", heading); found[heading] = 1 }
        heading == "" && id == "" {
            key = $2; gsub(/^[ \t]+|[ \t]+$/, "", key)
            if (key == "**ID**") { id = $3; gsub(/^[ \t]+|[ \t]+$/, "", id) }
        }
        {
            for (i = 1; i <= comments; i++)
                if (index($0, comment[i])) print name ":" FNR ": template comment not replaced"
        }
        END {
            if (id == "") print name ": no ID in the header table"
            else if (file_id != "" && id != file_id)
                print name ": the ID " id " does not match the file name"
            if (title_id == "") print name ": the title does not start with a task ID"
            else if (id != "" && title_id != id)
                print name ": the ID " title_id " of the title does not match the ID " id
            for (i = 1; i <= sections; i++)
                if (!(section[i] in found)) print name ": missing section \"" section[i] "\""
        }' "$1"
}

# task_ids: prints the ID and the file name of every task file, tab-separated.
task_ids() {
    local file
    while IFS= read -r file; do
        [ -n "$file" ] || continue
        printf '%s\t%s\n' "$(get_field "$file" "ID")" "$(basename "$file")"
    done <<EOF
$(task_files)
EOF
}

# cmd_check: prints the problems of all task files; fails if there are any.
cmd_check() {
    local file problems
    problems="$(
        while IFS= read -r file; do
            [ -n "$file" ] || continue
            file_problems "$file"
        done <<EOF
$(task_files)
EOF
        task_ids | awk -F'\t' '
            $1 != "" { files[$1] = files[$1] (count[$1]++ ? ", " : "") $2 }
            END { for (id in files) if (count[id] > 1) print "duplicate ID " id ": " files[id] }
        ' | sort
    )"
    [ -z "$problems" ] || { printf '%s\n' "$problems"; return 1; }
}

# body_problems FILE: prints why the sections in FILE cannot be the body of a new task.
# Missing sections are found by file_problems.
body_problems() {
    awk '
        /^[ \t]*(```|~~~)/ { code = !code; if (heading != "") text[heading] = 1; next }
        !code && /^## / { heading = substr($0, 4); sub(/[ \t]+$/, "", heading); seen[heading]++; next }
        /[^ \t]/ {
            if (heading == "") { if (!before++) print "text before the first section (\"## ...\")" }
            else text[heading] = 1
        }
        !code && heading == "Acceptance criteria" && /^- \[ \] *[^ \t]/ { criteria++ }
        END {
            if (code) print "a code block is not closed"
            if ("History" in seen) print "the section \"History\" is added by the script"
            for (h in seen) {
                if (seen[h] > 1) print "section \"" h "\" exists more than once"
                if (!(h in text)) print "section \"" h "\" is empty"
            }
            if (("Acceptance criteria" in seen) && !criteria)
                print "no acceptance criterion (\"- [ ] ...\")"
        }' "$1"
}

# check_value NAME VALUE: the value must fit into a cell of the header table.
check_value() {
    case "$2" in
        "") die "$1 must not be empty" ;;
        *'|'*) die "$1 must not contain '|'" ;;
        *$'\n'*|*$'\r'*) die "$1 must not contain line breaks" ;;
    esac
}

trim() {
    printf '%s\n' "$1" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//'
}

# resolve_deps IDS: prints the comma-separated IDs in the form "TASK-0002, TASK-0005".
resolve_deps() {
    local rest="$1," item file result=""
    if [ "$1" = "none" ]; then
        echo "none"
        return
    fi
    while [ -n "$rest" ]; do
        item="$(trim "${rest%%,*}")"
        rest="${rest#*,}"
        file="$(find_task "$item")" || exit 1
        result="$result${result:+, }$(get_field "$file" "ID")"
    done
    echo "$result"
}

# render_task ID DESCRIPTION [DEPENDENCIES LINK BODY_FILE]: prints a new task file. Without
# BODY_FILE it is the template, otherwise a complete task.
# Values are passed via the environment and replaced literally (no regex, so
# characters like "&" or "\" in the description are kept as they are).
render_task() {
    print_template | ID="$1" DESCRIPTION="$2" DEPS="${3:-}" LINK="${4:-}" BODY="${5:-}" \
        TIMESTAMP="$(date +%Y-%m-%dT%H:%M%z)" awk '
        function replace(line, placeholder, value,    out, pos) {
            out = ""
            while ((pos = index(line, placeholder)) > 0) {
                out = out substr(line, 1, pos - 1) value
                line = substr(line, pos + length(placeholder))
            }
            return out line
        }
        BEGIN { body = ENVIRON["BODY"] }
        body != "" && /^\| \*\*External link\*\*/ { print "| **External link** | " ENVIRON["LINK"] " |"; next }
        body != "" && /^\| \*\*Dependencies\*\*/  { print "| **Dependencies**  | " ENVIRON["DEPS"] " |"; next }
        body != "" && /^## Motivation/ {
            while ((getline line < body) > 0) print line
            print ""
            skip = 1
        }
        /^## History/ { skip = 0 }
        skip { next }
        {
            line = replace($0, "{{ID}}", ENVIRON["ID"])
            line = replace(line, "{{DESCRIPTION}}", ENVIRON["DESCRIPTION"])
            line = replace(line, "{{TIMESTAMP}}", ENVIRON["TIMESTAMP"])
            print line
        }
    '
}

# lock: waits until no other call creates a task. With noclobber, Bash creates the file only if
# it does not exist, in one atomic step. Do not use mkdir for this: the mkdir of Ubuntu 26.04
# (uutils) can succeed for two calls at the same moment.
lock() {
    local file="$TASKS_DIR/.new.lock" tries=$((${TASKS_LOCK_TIMEOUT:-30} * 10))
    until (set -C; : > "$file") 2>/dev/null; do
        if [ "$tries" -le 0 ]; then
            [ -e "$file" ] || die "cannot write to $TASKS_DIR"
            die "another call of 'new' is creating a task. If none is running, it was" \
                "interrupted; then remove its lock with: rm '$file'"
        fi
        tries=$((tries - 1))
        sleep 0.1
    done
    LOCK_FILE="$file"
}

# cmd_new SHORT_DESCRIPTION [--deps IDS] [--link URL] [--body FILE]
cmd_new() {
    local usage="usage: tasks.sh new SHORT_DESCRIPTION [--deps IDS] [--link URL] [--body FILE]"
    local description="" deps="" link="" body="" has_description=false
    while [ $# -gt 0 ]; do
        case "$1" in
            --deps|--link|--body)
                [ $# -ge 2 ] || die "$1 needs a value ($usage)"
                check_value "$1" "$2"
                case "$1" in
                    --deps) deps="$2" ;;
                    --link) link="$2" ;;
                    --body) body="$2" ;;
                esac
                shift 2
                ;;
            -*) die "unknown option '$1' ($usage)" ;;
            *)
                ! $has_description || die "$usage (quote SHORT_DESCRIPTION if it contains spaces)"
                has_description=true
                description="$(trim "$1")"
                shift
                ;;
        esac
    done
    $has_description || die "$usage"
    check_value SHORT_DESCRIPTION "$description"
    [ -n "$body" ] || [ -z "$deps$link" ] || die "--deps and --link need --body"

    # Everything is checked before the lock, with a placeholder instead of the ID.
    local id slug file problems body_file=""
    WORK_DIR="$(mktemp -d)"
    if [ -n "$body" ]; then
        deps="$(resolve_deps "${deps:-none}")" || exit 1
        [ "$body" = "-" ] || [ -f "$body" ] || die "file not found: $body"
        body_file="$WORK_DIR/body"
        # Without carriage returns and without empty lines at the beginning and the end.
        { if [ "$body" = "-" ]; then cat; else cat "$body"; fi; } | awk '
            { sub(/\r$/, "") }
            /^[ \t]*$/ { if (started) empty = empty "\n"; next }
            { printf "%s%s\n", empty, $0; empty = ""; started = 1 }' > "$body_file"
        render_task TASK-0000 "$description" "$deps" "${link:-none}" "$body_file" \
            > "$WORK_DIR/TASK-0000.md"
        problems="$(body_problems "$body_file"; file_problems "$WORK_DIR/TASK-0000.md" \
            | sed 's/^TASK-0000\.md:[0-9: ]*//')"
        [ -z "$problems" ] || die "no task was created:
$(printf '%s\n' "$problems" | sort -u | sed 's/^/  /')"
    fi

    mkdir -p "$TASKS_DIR"
    slug="$(slugify "$description")"
    lock
    id="$(next_id)"
    file="$TASKS_DIR/$id${slug:+-$slug}.md"
    render_task "$id" "$description" "$deps" "${link:-none}" "$body_file" > "$WORK_DIR/new"
    # noclobber: never overwrite a file, even if something else just created it.
    (set -C; : > "$file") 2>/dev/null || die "cannot create $file (does it already exist?)"
    cat "$WORK_DIR/new" > "$file" || { rm -f "$file"; die "cannot write $file"; }

    echo "Created $id: $file"
    [ -n "$body" ] || echo "Note: fill in the template; aims-development/scripts/check.sh fails until then."
}

main() {
    local command="${1:-help}"
    [ $# -gt 0 ] && shift
    case "$command" in
        list)
            cmd_list "$@"
            ;;
        new)
            cmd_new "$@"
            ;;
        check)
            [ $# -eq 0 ] || die "usage: tasks.sh check"
            cmd_check
            ;;
        status)
            [ $# -ge 2 ] && [ $# -le 3 ] \
                || die "usage: tasks.sh status ID STATE [COMMENT] (quote COMMENT if it contains spaces)"
            cmd_status "$@"
            ;;
        help|-h|--help)
            usage
            ;;
        *)
            usage >&2
            die "unknown command '$command'"
            ;;
    esac
}

main "$@"
