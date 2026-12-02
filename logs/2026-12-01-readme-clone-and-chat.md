# 2026-12-01 — README: Clone the Repository and Chat with a Local Agent

- **Date:** 2026-12-01
- **Component:** repository maintenance (README, installation)
- **Change type:** Documentation
- **Status:** Implemented
- **Related commit / PR:** See Git history for this change

## Motivation

The user asked for another way to use the skills: clone the repository to one's own computer and chat with an agent based on it. The README described only the chat-Project link setup and installing release zips.

## Changes made

- New README section "Or clone the repository and chat with a local agent", after "Or install a skill":
  - `git clone` command.
  - Start the agent in the course or project folder, not in the clone, so private material stays out of the repository, requested files go to that folder's `Agent Outputs/` (Storage Policy), and the root `AGENTS.md` (maintainer instructions) is not taken as instructions for the user's work.
  - An opening prompt telling the agent to read the fitting `SKILL.md` and its task page for every message and to name what it used. Local `SKILL.md` files have no `Skill:` line, so the prompt asks the agent to name the skill and page instead.
  - Claude Code: `--add-dir` for read access, or symlinking `skills/econ-*` into `~/.claude/skills` so the skills trigger on their own and update with `git pull`.
  - Other agents: add the clone to the workspace or give the full path.
  - Update with `git -C ~/Econ-Agent-Skills pull`.
- CHANGELOG entry.

## Files affected

- `README.md`: the new section.
- `CHANGELOG.md`: entry under Unreleased.
- `logs/2026-12-01-readme-clone-and-chat.md`: this log.

## Behavior and compatibility

No skill text changed. Existing setups (Project link, release zips) are unchanged.

## Verification and evidence

| Check | Result (Pass / Fail / Not run / N/A) | Evidence or reason |
| --- | --- | --- |
| File / syntax inspection | Pass | New section and links reviewed |
| Automated structural validation | Pass | `python3 tools/check_all.py`: build, structural validation, unit tests (including README link checks) and whitespace all passed |
| Real slide / domain evaluation | Not run | Documentation change; the clone-and-chat setup was not tried end to end in a fresh agent session |
| GitHub Actions or other CI | Not run | Not pushed at the time of writing |

## Known limitations and risks

- The symlink option assumes Claude Code follows symlinked skill folders; not tested here.
- Whether an agent reliably reopens the right task page for every later message, without the `Skill:` line check, is untested.

## Follow-up

- Try the setup in Claude Code and Codex on a real course folder and record whether the right task page is read for each message.
