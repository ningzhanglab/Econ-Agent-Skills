# 2026-12-07 — First Comparison Run of the econ-learn Modes

- **Date:** 2026-12-07
- **Component:** `econ-learn` (evaluation only; no skill text changed)
- **Change type:** Testing
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The [modes change](2026-12-07-econ-learn-modes.md) and the two handout changes before it had passed structural tests only. The user asked for the comparison the change policy requires: the same request with the new pages, the previous pages and no skill, on real course material.

## Run

- **Material:** the user's own files from two courses, an econometrics course and a time-series course, read in place. Nothing from them is stored in this repository; the replies and handouts stayed in a temporary folder.
- **Requests, one per mode:**
  - `explain` (econometrics): why 2SLS leans toward OLS with weak instruments, with the IV lecture attached.
  - `solve` (time series): one assignment problem (autocovariance of an MA(2) process, derived without the class formula).
  - `check` (time series): "is my answer right?" with a student answer written for the test, correct except one planted error (a lag-1 autocovariance with the wrong coefficient product), which carries into the final comment.
  - `study` (econometrics): "make a handout so I can learn this lecture from zero, as .tex and .pdf", with a 75-page difference-in-differences lecture attached.
- **Versions:** the route pages of this branch (`explain`, `solve`, `check`, `study`); the route pages on `main` before the change (`explain`, `homework`, `homework`, `lecture`; `main` has no check page, so the homework page stood in); and no page.
- **Agents:** 12 fresh Claude Code subagents (Opus 5.5), one per request and version, each told to read only its page and the course files, not earlier agent outputs, and to write only to its own folder.
- **Grading:** one blind grader per mode (a fresh subagent) saw the three replies as A/B/C with the `Skill:` line removed, the source material, and criteria taken from each mode's "Finished when" and professor cases 61–62. Labels were mapped back afterwards.

## Results

| Mode | Ranking (best first) | Reading |
| --- | --- | --- |
| `check` | **new** > no skill > old | Only the new page located the Step 2 error, treated the final comment as carried forward and left the fix to the student. Both others gave the full corrected answer unasked (the user's chosen default is errors, not corrections). No mathematical error in any reply |
| `solve` | old > **new** > no skill | Old and new both fully correct, using the course's covariance expansion and keeping the forbidden formula to a labeled check. The new reply was longest (a simulation check, a strict-stationarity aside, a file-naming reminder). No skill had a wrong explanatory sentence and a wrong cross-reference. The solve page changed little, so the old–new gap is likely run-to-run variation |
| `explain` | **new** ≈ no skill > old (23, 23, 21 of 25) | New ranked first for separating what the slides state from what it derived. Old had the richest content (a derivation and simulation of the slide's bias ratio) but was longest and used a course file that was not attached. No substantive error in any |
| `study` | **new** (32/35) > old (27) > no skill (22) | New: one question, a roadmap of questions with no results, a running numeric example worked by hand through every step, three figures beside their text, four variant questions with answers apart; the grader solved one from the text alone. 12 pages. Old: the strongest prerequisite scaffolding and five figures, but no check-yourself questions at all and 16 pages. No skill: a faithful slide-by-slide walk-through with no numeric examples, a roadmap that gives results first and mostly recall questions; 17 pages |

The new pages ranked first in three of four modes and second in `solve`, where both skill versions were correct. The `check` and `study` results test exactly what the change added: errors without corrections, and variant questions with a newcomer structure.

## Observed failures (not yet fixed)

- **Process notes inside a handout.** Both skill versions put a note on how the lecture was read into the document itself (new: "本 handout 的依据：已逐页查看…"; old: "全部 75 页都按页面图像看过" and simulation remarks). `study.md` says to cut status chatter, and its Coverage section says to state which pages were reviewed without saying where. A one-line fix would say the coverage statement goes in the chat reply, not the document.
- **Unrequested Homework.** Both skill versions added a mapping to a homework file found in the course folder that the student had not attached. `study.md` includes "only relevant Homework"; whether a found homework counts as relevant is not settled.
- **Image-only formula.** In `explain`, all three versions took an equation that exists only as an image on one slide to be the familiar $1/F$ bias ratio and attributed it to the slide. The grader, reading text only, could not confirm it; the agents may have viewed the rendered page. Not counted as a failure without that evidence.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | N/A | No skill text changed |
| Automated structural validation | Pass | `python3 tools/check_all.py` on the branch |
| Real slide / domain evaluation | Pass (partial) | 12 runs and 4 blind gradings above |
| GitHub Actions or other CI | See PR | |

## Known limitations

- One request per mode and one run per version: a single run can flip close rankings such as `solve` and `explain`.
- Agents and graders are the same model family; the grader was blind to version labels but not to model style.
- The subagents started inside this repository, so the no-skill runs may have seen its maintenance instructions (`AGENTS.md`) in their context; they were told not to read the repository.
- The links inside the new route pages point to `main`, where the new task pages do not exist yet; agents that followed such a link would not have found it.
- Two courses, both quantitative methods; no macro or micro theory course was used.

## Follow-up

- Decide whether to apply the two one-line fixes above (coverage note in chat, not in the document; Homework only when attached or asked for).
- Repeat with a theory course and a second run per version before merging the `explain` pages (phase 2).
