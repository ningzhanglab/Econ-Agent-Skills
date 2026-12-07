# 2026-12-07 — check_all lists generated files left out of a commit

- **Date:** 2026-12-07
- **Component:** repository maintenance (`tools/check_all.py`, `link/`)
- **Change type:** Fixed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

Commit `efcdf11` changed `tools/build_link_editions.py` (a single bundled file is now "is on this page", not "are") but did not include the regenerated `link/` pages. The committed pages kept the old wording in `link/route/check.md` and `link/route/explain.md` and old edition codes in 14 pages, and `python3 tools/build_all.py --check` (the CI step) failed on `main`. Locally `tools/check_all.py` passed, because it rebuilds the files before validating them, so the working tree was correct while the commit was not.

## Changes made

- The 14 stale `link/` pages were regenerated and committed separately.
- `tools/check_all.py`, without `--check`, ends with a `NOTE` listing generated files that differ from `HEAD` or are untracked, with a reminder to commit them with their sources. It is a note, not a failure: during an edit, uncommitted generated files are expected.
- "Generated" means files written only by the generators: the whole-file shared copies (`sync_shared.FILES` targets) and the `link/` pages. `SKILL.md` and `README.md` are left out because they are also edited by hand.
- README's maintainer section mentions the note.

## Files affected

- `tools/check_all.py`: `generated_paths()`, `uncommitted()` and the closing note.
- `tests/test_check_all.py`: new; checks which paths count as generated and that `uncommitted()` reports changed and untracked files only (in a temporary Git repository).
- `link/` (14 pages): regenerated.
- `README.md`, `CHANGELOG.md`: documentation.

## Behavior and compatibility

No skill behavior changes. `check_all.py` exit codes are unchanged; `--check` mode (CI) is unchanged.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| Committed `link/` stale before the fix | Pass (reproduced) | With the regenerated pages stashed, `build_link_editions.py --check` reported 14 pages out of date, exit 1 |
| Note appears on a simulated incident | Pass | Appended a line to `shared/deliver-file.md`, ran `check_all.py`: the note listed the changed copies and link pages; change reverted and rebuilt |
| `python3 tools/check_all.py` | Pass | Build, structural validation, unit tests and whitespace all PASS |
| `tests/test_check_all.py` | Pass | 2 tests OK |
| GitHub Actions | Not run | Commits not yet pushed at the time of writing |

## Known limitations and risks

- A shared block changed inside a `SKILL.md` but left uncommitted is not listed, since `SKILL.md` is excluded.
- The note checks the working tree against `HEAD`, not what a later partial commit will contain; staging only some files can still leave a generated file out.

## Follow-up

- Confirm the CI run on `main` passes once pushed.
