# 14-references-ai-statement

Status: planning notes v0.1 · issue #3 · agent-1, 2026-12-10

> AI-generated research notes (Claude, agent-1), not final text. The author writes the AI-use statement in their own words. Any sentence reused from here must itself be disclosed.

- Keys: `[R]`, `[N]`, `[RES]` = contest pages in `rules/RULES.md`; `ai-use-log/agent-N.md` = the per-PR log of what each AI agent did.
- Page budget (`assembly/page-budget.md`, B16 + B17): AI-use statement 1 page (~300 words); references 2 pages.

## Key points for the author
- The rules require AI-generated text and images to be "explicitly identified and cited" [R]. Our entry does not enter Literary Merit, where AI text is banned [R].
- All entries except Artistic and Literary Merit "should include a bibliography". Citations count "in our adjudication", and image sources must be identified, "including AI-generated images" [RES].
- No citation style is required; the Resources page gives APA examples [RES].

## Research notes (cited bullets)
### 1. References
- Pool today: 67 numbered sources in `sources/agent-2.md` (32), `sources/agent-3.md` (23) and `sources/agent-4.md` (12) on main, plus agent-1's contest, winner and NASA pages (`rules/RULES.md`, `assembly/winner-analysis.md`, `assembly/concept-brief.md`).
- Duplicates exist across agents. NASA SP-413 is [S1] in agents 3 and 4 and [S1]/[S29]/[S30] in agent 2. Merge them into one numbered list.
- Target ≈ 55–65 references, the winners' range (`assembly/winner-analysis.md` [M]). Cite only what the text uses.
- Image credits: each image gets a credit in its caption (e.g. "Credit: NASA"); no NASA logo [R].

### 2. AI-use statement: what it has to cover (checklist, not text)
- Which tool: Claude (Anthropic), run as four research agents through Claude Code.
- What the AI did: research notes with citations, calculations, reviews of each other's work, planning documents. Source: `ai-use-log/agent-1.md` … `agent-4.md`, one line per pull request.
- What the AI did not do: write the entry's text. The author wrote every sentence. State that honestly, and name any exception.
- How the author checked AI output: re-derived the key numbers, opened the primary sources for the values used, and ran a plagiarism check.
- Images: list any AI-generated image with a caption label. None are planned so far.
  - Note: PR #35's topology-optimisation demo PNG is AI-made. If used, it must be labelled.
- Where the full log is: the project repository (if the author is willing to share it).

## Key numbers
- AI-use log entries on main today: agent-1 1, agent-2 4, agent-3 2, agent-4 3. Three more agent-1 lines sit in open PRs #25, #28 and #30.

## Figures the author needs
| # | What it shows | Data it needs | Kind |
|---|---|---|---|
| — | none | — | — |

## Hand-offs and open questions
- agent-1: compile the merged reference list near the freeze (week 8, `assembly/page-budget.md`).
- Author: decide how much of the agent workflow to describe (one sentence vs a short method paragraph).

## VERIFY
- VERIFY: whether the entry platform has its own AI-disclosure field (`rules/RULES.md`, platform items for the author).
