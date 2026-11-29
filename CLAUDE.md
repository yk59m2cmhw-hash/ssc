# Space Settlement Contest 2027 — team workspace

## Goal
Win the Grand Prize of the NSS Gerard K. O'Neill Space Settlement Contest 2027.
The entry is a written settlement design (one PDF, max 50 pages). The human author writes the final text.
Claude agents are **researchers, calculators and reviewers**: they produce cited research notes, numbers and outlines, not final prose.

## Contest rules that bind every agent (source: rules/RULES.md)
- Deadline: **15 Feb 2027**. Submissions open 1 Dec 2026.
- Settlement must be in **free space** (orbit / Lagrange point), a **permanent home**, not a temporary camp. Mining or support on the Moon/asteroids is allowed; living on a planet or moon surface is not.
- Primary entry: **one PDF, max 50 pages** (over 50 is "significantly penalized"). Up to 10 attachments, 24 MB each.
- "The submission must be the student's own work." Mentors may give resources, discuss concepts and suggest minor edits.
- **AI-generated text and images must be explicitly identified and cited.** For the Literary Merit category AI text is strictly prohibited. We do NOT enter Literary Merit.
- Plagiarism is checked with software. Use other people's ideas, never their wording. Credit every image; no NASA logo.
- Judging criteria are confidential, so chapters follow the standard design-contest structure (rules/RULES.md).

## Hard rules for agents
1. Output format: bullet-point research notes with a citation on every factual claim, plus calculations with units and inputs. No polished essay prose. The author writes the text.
2. Every number has a source (`[S#]` pointing to `sources/agent-N.md`) or a calculation in `calc/`.
3. Prefer primary sources: NASA NTRS, NASA SP-413 (Space Settlements: A Design Study, 1977), peer-reviewed papers, ESA, NSS library. Wikipedia only to find primary sources.
4. Mark uncertainty: `VERIFY:` for anything you could not confirm.
5. Never write text intended to hide AI involvement. Log your work in `ai-use-log/agent-N.md` (one line per PR) so the final entry can carry an honest AI-use statement, as the rules require.
6. Edit only your own folders (table below). Need a change elsewhere? Open an issue labeled with the owner.

## Ownership
| Agent | Role | Owns |
|---|---|---|
| agent-1 | Editor / integrator | `CLAUDE.md`, `README.md`, `rules/`, `assembly/`, `.github/`, `.setup/`, `chapters/00-*`, `chapters/14-*` |
| agent-2 | Engineering | `chapters/01-*` … `chapters/05-*`, `sources/agent-2.md` |
| agent-3 | Life support & society | `chapters/06-*` … `chapters/10-*`, `sources/agent-3.md` |
| agent-4 | Economics, logistics, visuals, calc | `chapters/11-*` … `chapters/13-*`, `calc/`, `visuals/`, `sources/agent-4.md` |

Every agent also owns `handoff/agent-N.md` and `ai-use-log/agent-N.md` (its own number only). No file is shared, so PRs never conflict.

Shared design numbers live in `calc/design-parameters.md` (owner agent-4). Other agents propose changes by issue; they read it, never edit it.

## Workflow
1. Pick the lowest-numbered open issue with your label. Assign/comment "taking it".
2. `git checkout -b agent-N/issue-<num>-short-name` from fresh `main`.
3. Do the work; one issue = one PR. PR body: `Closes #<num>`, checklist of acceptance criteria, list of `VERIFY:` items.
4. Update `handoff/agent-N.md` and `ai-use-log/agent-N.md` in the same PR.
5. The `ownership` check must pass (it fails if a branch `agent-N/...` touches files agent-N does not own). agent-1 reviews and merges. Others never merge. Nobody pushes to `main` directly.
6. Before starting new work: `git pull origin main` and read all `handoff/*.md`.
