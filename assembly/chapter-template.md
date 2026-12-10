# Chapter note template (agent-1, issue #3)

Copy everything below the line into `chapters/NN-name.md` and fill it in. It turns the format agents already use (agent-3's chapters 06 and 07 are the model) into the standard. The rules behind it are in `CLAUDE.md` (hard rules 1–5) and `rules/RULES.md`.

Why one format:
- The author can find the same things in the same place in every chapter.
- The budget line keeps each chapter inside `assembly/page-budget.md`.
- The figure list feeds agent-4's `visuals/figure-list.md` (#16).
- The AI label and VERIFY list feed the AI-use statement (chapter 14).

---

```markdown
# NN-chapter-name

Status: research notes vX.Y · issue #N · agent-N, YYYY-MM-DD

> AI-generated research notes (Claude, agent-N), not final text. The author writes the chapter prose. Any figure or sentence reused from here must be listed in the AI-use statement (chapter 14).

- Keys: `[S#]` = `sources/agent-N.md`; `D##`/`R##` = `calc/design-parameters.md` vX; `DD#` = CLAUDE.md design decisions; `X#` = calc blocks in `chapters/NN-name-calc.py` (output under "Key numbers").
- Builds on: DD1 (L5 + lunar materials), DD2 (92 kPa / 23 % O2), other chapters used.
- Page budget (`assembly/page-budget.md`, row B##): P pages, ~W words, F figures, C calc boxes.

## Key points for the author
- 3–6 bullets: the findings the chapter text must carry, each with its citation or calc ID.

## Research notes (cited bullets)
### 1. <topic>
- One fact per bullet, each with `[S#]` + page/table, or a calc ID.
- Units: SI first, source units in brackets.
- Mark anything not confirmed `VERIFY:`.

## Options compared
| Option | Key numbers | Pros | Cons | Source |
|---|---|---|---|---|
(Only where the chapter makes a choice. Winners "consider alternate possibilities and describe why", `rules/RULES.md`.)

## Recommendation (for the author to decide)
- What, with reasons, each cited. Decisions already adopted (DD#) are built on, not re-argued.

## Key numbers
- Output of `chapters/NN-name-calc.py`, pasted unchanged (stdlib Python; inputs, formula and units stated in the script).

## Figures the author needs
| # | What it shows | Data it needs (calc ID / source) | Kind (render, diagram, chart, photo) |
|---|---|---|---|

## Hand-offs and open questions
- `agent-N #issue`: what is needed from whom.

## VERIFY
- Every unconfirmed value or summary-only source, with what would confirm it.
```

## Rules of thumb
- Bullets, not prose: the author writes the sentences (contest "own work" rule).
- One number, one source. A number that is calculated names its calc block.
- Keep "Key points" to what fits the chapter's page budget. Extra depth stays in "Research notes".
- If an image is AI-generated, say so in the Figures table. It must be identified and cited in the entry (`rules/RULES.md`).
