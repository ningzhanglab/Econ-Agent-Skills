# 2026-12-02 — Output folder: `<Topic>_Agent_Outputs/` locally; on the web, set by the README prompt

- **Date:** 2026-12-02
- **Component:** shared (all five skills), README, repository docs, tests
- **Change type:** Changed
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

While making a deck from a local PDF, the agent put the output in a separate `Agent Outputs/` folder because the skills required a folder with that exact name. The user asked why an output folder was forced and set the rule: with local files, the output goes next to the source in a folder named `<Topic>_Agent_Outputs`; in a web chat, the rule belongs in the README's prompt rather than in the skills. The web rule was refined the same day: sources from a cloud drive get `Agent Outputs` inside their folder, and uploaded files need no folder.

## Changes made

- `shared/defaults.md`: "Where files go" is a place the user or the chat setup names; otherwise, with local files, `<Topic>_Agent_Outputs/` next to the source.
- `shared/deliver-file.md`: the seven cloud `Agent Outputs` steps (exact name, root folder, legacy `outputs`, near-miss folder) are replaced by three steps: a named place, the local topic folder (reused for that topic, supporting files inside), or one question. Upload and read-back checks remain for when the destination is a cloud folder.
- econ-learn: learning logs, course state and the five course templates point to the course's output folder instead of `Agent Outputs/`.
- README: the chat Project prompt and the generated router block (`ROUTER` in `tools/build_link_editions.py`) gain "Files from a cloud drive: save outputs in `Agent Outputs` in their course or project folder. Uploaded files: no folder, give outputs in this chat." The local section and "Files" bullet describe `<Topic>_Agent_Outputs/`.
- `STORAGE_POLICY.md` rewritten around the new rule; `AGENTS.md` and `DESIGN_V2.md` #7 updated.
- Tests: preference pins changed to the new phrases; a new check that both web prompts carry the web-files sentence; the contract token in `sources-and-versions.md` is now `_Agent_Outputs`. Manual cases 15, 16, 19, 24, 25 and 34 updated, 16b added (cloud source in a web chat), 17 now names a user-chosen Drive folder, and 55 (near-miss `Agent Outputs`) retired.

## Same-day review

A review of the finished rule found four gaps, fixed before commit:

1. "With local files" could match files uploaded to a chat sandbox, where a folder there is unreachable for the user. The rule now says "files on the user's own computer", and with no folder to write to the file is given in the chat, so an installed skill without the README prompt also behaves sensibly.
2. A request with no source file had no default and fell to a question; it now uses the current working folder.
3. Sources in course subfolders (`lecture/`, `assignments/`) would have scattered one output folder per subfolder, and pages mixed `<Course>` and `<Topic>`. A course or project folder now gets one `<Topic>_Agent_Outputs/` at its root for all its outputs; a lone source file keeps the folder beside it. The cloud prompt likewise says the course or project folder.
4. `sources-and-versions.md` named only the local folder when flagging writes outside the output folder; the parenthesis was removed.

## Files affected

`shared/defaults.md`, `shared/deliver-file.md`, `shared/scripts/check_tex_bundle.py` (usage examples), `skills/econ-learn/tasks/learning-log.md`, `skills/econ-learn/tasks/course.md`, `skills/econ-learn/guides/sources-and-versions.md`, `skills/econ-learn/templates/*.md` (five), generated copies in `skills/` and `link/`, `tools/build_link_editions.py`, `README.md`, `STORAGE_POLICY.md`, `AGENTS.md`, `DESIGN_V2.md`, `tests/test_shared_and_defaults.py`, `tests/test_link_editions.py`, `tests/test_professor_contracts.py`, `tests/professor-evaluation.md`, `CHANGELOG.md`.

## Behavior and compatibility

- Local agents now create `<Topic>_Agent_Outputs/` beside the source instead of writing loose files next to it or into `Agent Outputs/`.
- Web chats with uploaded files no longer ask for an output folder; files come in the chat. Web chats reading a cloud drive save to `Agent Outputs` in the source folder, as instructed by the prompt. Users of the router block must re-paste it; the one-link prompt also gained the sentence, so re-pasting it is needed too.
- Existing `Agent Outputs/` folders are not moved or renamed; a user can still name one.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | Reviewed edited pages; no remaining `Agent Outputs` outside historical logs and `_Agent_Outputs` |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, validation, unit tests, whitespace all passed; homework route 46,789 bytes (< 48,000) |
| Real slide / domain evaluation | Not run | Behavior change is a folder default; no model run with old/new/no skill |
| GitHub Actions or other CI | Not run | Not pushed |

## Known limitations and risks

- `<Topic>` is chosen by the agent; two sessions may name the same topic differently. The rule asks to reuse an existing folder for the topic.
- A web host that cannot attach files can only give the content in chat text; no skill rule covers that beyond the existing "say exactly what was saved".

## Follow-up

Run manual cases 15, 16, 16b and 19 with a local agent and a chat Project.
