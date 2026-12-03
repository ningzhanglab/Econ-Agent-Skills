# 2026-12-02 — Old-Address Redirect Pages Removed

- **Date:** 2026-12-02
- **Component:** link editions (`tools/build_link_editions.py`, `link/`)
- **Change type:** Removed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

A review of historical and redundant files found four generated pages that only forwarded old addresses: `link/econ-teaching.md` and `link/econ-writing.md` (skills renamed to `econ-learn` and `econ-write`, 2026-11-12 and 2026-11-16) and `link/econ-learn/term-or-screenshot.md` and `link/econ-learn/homework-exam.md` (combined pages replaced by `link/route/`, 2026-11-20). The user asked to delete them.

## Changes made

- `tools/build_link_editions.py`: `RENAMED`, `MOVED` and their two page templates removed; the generator's existing cleanup deleted the four pages.
- `tests/test_link_editions.py`: the test that the old combined pages point to their route removed.
- `README.md`: the sentence saying old addresses still lead to the right page removed.
- Every link page's edition code changed, because the code covers the generator; no page text changed otherwise.

## Behavior and compatibility

**Breaking for old setups.** A chat whose Project instructions or pasted prompt still use one of the four old addresses now gets a 404 from GitHub and no rules. The README prompts already use `link/econ-skills.md` and `link/route/`; re-pasting the README's prompt fixes an old setup. Installed skills are unaffected.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Diff reviewed; no remaining reference to the four pages outside logs and CHANGELOG |
| Automated structural validation | Pass | `python3 tools/check_all.py --check`: generated files, structural validation, unit tests and whitespace PASS |
| GitHub Actions | Not run | Checked after push, see the commit |

## Known limitations and risks

Anyone still on an old address loses the skill silently until they re-paste the README prompt.

## Follow-up

None.
