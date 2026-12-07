# 2026-12-07 — Output Folder Reuse, English Documents, No Length Target

- **Date:** 2026-12-07
- **Component:** `shared` (Defaults and file delivery, copied into every skill), `econ-learn`, README, Storage Policy
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

A test run of the handout rules on a time-series course (in a web chat with a connected cloud drive) found three gaps, and the user decided each:

1. **Output folder names disagreed.** The README chat prompt says `Agent Outputs` inside the course folder; the skills named only the local `<Topic>_Agent_Outputs/` and deferred the cloud case to "the chat setup"; the course's drive already held a differently named output folder from earlier work. The user asked for one consistent rule.
2. **No document language rule.** The only language Default was "reply in the user's language", so a handout requested in a Chinese chat nearly came out in Chinese. The user: documents default to English.
3. **Length.** The user does not want any length target, for a lecture or a whole course.
4. **Unreadable Word equations.** In one lecture's `.docx`, equations made with the legacy Equation Editor are stored as WMF previews of OLE objects; `read_docx_math.py` reported them only as generic embedded objects, and in another lecture it reported 104 handwritten ink fragments the same way, so ink looked like missing math. The user approved a fallback procedure.

## Changes made

- `shared/defaults.md`: the Language Default adds that a created document is in English unless the user asks otherwise, while the chat reply follows the user's language. "Where files go" now includes the cloud-drive case (`Agent Outputs` inside the course or project folder) and says to reuse an output folder the course already has, even one named a little differently.
- `shared/deliver-file.md`: the destination steps add "Reuse what exists" before creating any folder (put files in its existing subfolders where they fit, and name the folder used) and the cloud-drive step; the TeX section adds the English-document Default and drops "a brief document stays brief".
- `skills/econ-learn/tasks/study.md`: the Length Default is "no target, for a lecture or a whole course", keeping only that worked examples, pictures of a mechanism and bridges are never cut.
- `skills/econ-learn/guides/reading-sources.md`: a three-step procedure for an equation the reader could not read: convert WMF/EMF to PNG and transcribe it when code runs; otherwise ask once for a PDF saved from Word; never skip silently, mark the gap in the document and list it in the reply.
- `skills/econ-learn/scripts/read_docx_math.py`: an OLE object whose ProgID starts with `Equation` or `MathType` is marked `[EQUATION OBJECT name]` and counted as `equation_objects`; ink (`contentPart`, or VML `o:ink`, including its fallback picture) is marked `[INK]` and counted as `ink`, not as an unread object. `tests/test_docx_math.py` adds a case for both.
- `STORAGE_POLICY.md` and `README.md`: say the skills now state the cloud rule too, the reuse rule, and the English-document Default.
- `tests/test_shared_and_defaults.py`: pinned phrases updated.

## Behavior and compatibility

Files go to an existing output folder for the course when there is one, instead of a second folder. Documents are English by default in every skill; replies are unchanged. A user who wants a Chinese document says so, and the Chinese templates remain. No re-paste of the README prompt is needed.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Re-read the changed Defaults, delivery steps and policy |
| Automated structural validation | Pass | `python3 tools/check_all.py` |
| Real slide / domain evaluation | Not run | The next handout request in the course is the first test |
| GitHub Actions or other CI | See PR | Runs on the pull request |

## Known limitations and risks

"Named a little differently" needs judgment; a folder that is clearly the course's agent output folder qualifies, an unrelated folder does not.

## Follow-up

None planned.
