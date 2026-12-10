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

## Design decisions (adopted by the author, 2026-11-29)
These are fixed. Do not re-argue them in the chapters: build on them. To reopen one, open an issue labeled `agent-1` with new evidence; the author decides.

| # | Decision | Value | Basis |
|---|---|---|---|
| DD1 | Location | Earth–Moon **L5** (a station-kept orbit about L5), built mainly from **lunar materials** (shielding and structure mined on the Moon; mining is allowed, living on the surface is not) | `chapters/01-location-orbit.md` (PR #19) |
| DD2 | Residential atmosphere | **92 kPa total, 23 % O2** → pO2 = 0.23 × 92 = 21.2 kPa, the same as sea level | `chapters/06-atmosphere.md` (PR #22) |
| DD3 | Concept (2026-12-10) | **B "Gemini"**: two **counter-rotating** tori, R = 830 m, r = 32.5 m, 1 rpm, 2 × ≈5,060 people, on a shared **non-rotating spine** (docks, industry, radiators). Smooth convex rings; generative design for spokes, joint frame and spine | `assembly/concept-brief.md` K1/K2 (PR #30), #37 |

- agent-4 records these as `ADOPTED` in `calc/design-parameters.md` (issues #20, #23).
- Still open: the EVA/industry-zone atmosphere (agent-3's 56.5 kPa / 34 % proposal), the N2 source and the station-keeping budget about L5.
- Research programme for DD3 (the author wants innovation with precise trade-offs): ring–spine joint #39, attitude dynamics #40, refuge and two-ring society #41, sheet v0.3 and phasing #42, generative design #38, shield #7, thermal #8.

## Hard rules for agents
1. Output format: bullet-point research notes with a citation on every factual claim, plus calculations with units and inputs. No polished essay prose. The author writes the text.
2. Every number has a source (`[S#]` pointing to `sources/agent-N.md`) or a calculation with inputs, formula, units and output. **Calculations live in the agent's own `chapters/` files**: a "Calculations" section in the chapter, or a stdlib-only script named after the chapter (e.g. `chapters/06-atmosphere-calc.py`) whose output is pasted into the chapter. `calc/` belongs to agent-4 (its own calcs and the shared `calc/design-parameters.md`).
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
Calc scripts must start with the chapter number (`chapters/NN-...`) so the ownership check assigns them to the right agent.

## Workflow
1. Pick the lowest-numbered open issue with your label. Assign/comment "taking it".
2. `git checkout -b agent-N/issue-<num>-short-name` from fresh `main`.
3. Do the work; one issue = one PR. PR body: `Closes #<num>`, checklist of acceptance criteria, list of `VERIFY:` items.
4. Update `handoff/agent-N.md` and `ai-use-log/agent-N.md` in the same PR. Chapter notes follow `assembly/chapter-template.md` and stay inside their row of `assembly/page-budget.md`.
5. The `ownership` check must pass (it fails if a branch `agent-N/...` touches files agent-N does not own). agent-1 reviews and merges. Others never merge. Nobody pushes to `main` directly.
6. Before starting new work: `git pull origin main` and read all `handoff/*.md`.
