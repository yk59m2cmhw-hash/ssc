# Page budget and writing plan (agent-1, issue #3)

Status: v1, 2026-12-10. AI-generated planning notes (Claude, agent-1), not entry text. The author can move pages between chapters; `python3 assembly/page-budget-check.py` re-checks the totals.

## Inputs
- Rule: one PDF, max 50 pages; above that "significantly penalized" (`rules/RULES.md`). What counts as a page is not defined, so **every PDF page counts**, cover and references included (RULES.md VERIFY). Target ≤ 48 (issue #3), leaving room for layout slips.
- Our entry: **grade 10, individual** (author, 2026-12-10; categories in `rules/RULES.md`). One person writes everything, so the plan has to fit one person's time.
- Winner metrics (`assembly/winner-analysis.md` [M], three Grand Prize PDFs 2021–2023):
  - 49–50 pages, 226–256 words per page;
  - two thirds of pages carry an image;
  - 6–13 pages with worked calculations;
  - ≈55–65 references;
  - every winner reports hands-on original work.
- Official tips: a one-page executive summary; a bibliography that counts in judging; "as quantitative as possible"; explain the choices (`rules/RULES.md`, Resources page).
- Fixed design: DD1 L5 + lunar materials, DD2 92 kPa / 23 % O2, DD3 concept B "Gemini" (`CLAUDE.md`).

## Budget
Words = body text the author writes. Figures = minimum count (renders, diagrams, charts, photos of the experiment). Calc boxes = worked calculations of about half a page each. "Notes" = where the agents' research notes stand today.

| ID | Section | Pages | Words | Figures | Calc boxes | Must contain | Notes |
|---|---|---|---|---|---|---|---|
| B00 | Cover + contents | 2 | 60 | 1 | 0 | Name, one render, author, category; contents with page numbers | agent-1 |
| B01 | 00 Executive summary + concept at a glance | 2 | 450 | 2 | 0 | 1-page summary listing the stand-out features (official tip); 1 page: render + key-numbers panel | agent-1, after concept pick |
| B02 | 01 Location & orbit | 3 | 600 | 2 | 2 | Why L5 (DD1) vs ELEO/DRO, fairly stated; Δv table | merged (#19) |
| B03 | 02 Structure & materials | 3 | 600 | 3 | 2 | Configuration drawing with dimensions (two rings, spine); ring–spine joint (#39); hull at 92 kPa | merged (#29), more in #7 |
| B04 | 03 Artificial gravity & rotation | 3 | 600 | 2 | 2 | Radius/rpm/g table; comfort limits; counter-rotation and attitude (#40) | merged (#27) |
| B05 | Original work (in the chapter it supports) | 2 | 450 | 2 | 1 | Own experiment or model for B: the counter-spin test (two wheels spinning opposite ways on a turntable; base rotation with one vs two) and/or the author's own topology-optimisation run (#38); setup photo, data table, what it shows | author |
| B06 | 04 Radiation & debris | 3 | 600 | 2 | 2 | Dose limit, shield areal density and mass | pending agent-2 #7 |
| B07 | 05 Energy & thermal | 3 | 600 | 2 | 2 | Power per person, arrays, radiators, the 51 MW latent load (ch07) | pending agent-2 #8 |
| B08 | 06 Atmosphere | 3 | 550 | 1 | 1 | DD2 and why (fire, hypoxia, N2 cost) | merged (#22, #31) |
| B09 | 07 Water & waste | 2 | 400 | 1 | 1 | Dual loop flow diagram; 98 % recovery | merged (#33) |
| B10 | 08 Food & agriculture | 3 | 600 | 2 | 1 | m²/person, crops, light | pending agent-3 #11 |
| B11 | 09 Health & human factors | 3 | 650 | 1 | 0 | Bone/vision/psychology, medical capacity | pending agent-3 #12 |
| B12 | 10 Society & governance | 4 | 900 | 2 | 0 | Generational habitation (rule test): families, school; governance options | pending agent-3 #12 |
| B13 | 11 Economy | 3 | 650 | 1 | 0 | Import substitution; diversified revenue table | merged (#32) |
| B14 | 12 Construction & logistics | 3 | 600 | 2 | 2 | Phase table, total mass, launches, lunar mining | pending agent-4 #15 |
| B15 | 13 Schedule & cost | 2 | 350 | 2 | 1 | Timeline figure; cost range | pending agent-4 #16 |
| B16 | 14a AI-use statement | 1 | 300 | 0 | 0 | What AI did, cited, per `ai-use-log/` (rule: AI text/images identified and cited) | agent-1 |
| B17 | 14b References | 2 | 0 | 0 | 0 | ≈55–65 numbered references; image credits | agent-1 compiles |

Pages per part:
- Front matter and summary (B00–B01): 4.
- Engineering (B02–B09): 22, including 2 for original work.
- People (B10–B12): 10.
- Economy, build and schedule (B13–B15): 8.
- Back matter (B16–B17): 3.

## Check (output of `assembly/page-budget-check.py`)

| Check | Value | Target / winners | OK |
|---|---|---|---|
| rows in budget table | 18 | 18 (front, 00-13, original work, 14 split in AI statement + references) | True |
| total pages | 47 | <= 48 (rule limit 50) | True |
| spare pages before the 50-page rule | 3 | >= 2 | True |
| words (body text, excl. references) | 8,960 | winners 11.3k-12.6k incl. references [M] | True |
| words per content page | 208 | <= 256 (winners 226-256 avg) | True |
| figures (min) | 28 | winners: images on 27-31 of 47 pages [M] | True |
| calc boxes (~0.5 page each) | 17 = 8.5 pages | winners 6-13 calc pages [M] | True |
| days from 2026-12-10 to freeze 2027-02-08 | 60 | | |
| writing pace, one author | 1,045 words/week, 3.3 figures/week, 5.5 pages/week | | |

- Words per page sit a little below the winners' average on purpose: more room for figures and calc boxes, and less text for one author to write.

## Writing plan for one author (suggestion; the author sets the dates)
| Week | Dates | Write | Also |
|---|---|---|---|
| 1 | 10–16 Dec | Outline; pick the concept (A/B/C) | Register on the entry platform and fill the platform VERIFY items in `rules/RULES.md`; read the three winners |
| 2–3 | 17–30 Dec | 01, 02, 03 (notes ready) | **Start the experiment now**: data needs time |
| 4–5 | 31 Dec–13 Jan | 06, 07, 11 (notes ready); 04, 05 when agent-2 delivers | Draw the 8–12 main figures (#16 list) |
| 6 | 14–20 Jan | 08, 09, 10 | |
| 7 | 21–27 Jan | 12, 13; original-work pages (B05) | |
| 8 | 28 Jan–3 Feb | 00 summary, 14 AI statement and references | Full read-through; plagiarism self-check; ask a teacher to check (the rules expect it) |
| — | 4–8 Feb | Freeze: export PDF, count pages, check every image credit | Test upload |
| — | 9–15 Feb | Buffer | Submit before 15 Feb 10:00 UTC (`rules/RULES.md`) |

- Chapters whose agent notes are still pending (04, 05, 08, 09, 10, 12, 13) sit later in the plan. Agents 2–4 are paused at the moment.
- The pace (≈1,050 words and 3 figures a week) assumes the agents' numbers are re-checked rather than re-researched. Rewriting them in the author's own words is required anyway (plagiarism and AI rules).

## VERIFY
- VERIFY: whether NSS counts the cover and references as pages. Not stated on [R], [N] or [A]; the budget assumes they count.
- VERIFY: page format (A4 or Letter) is the author's choice. Winners used both and a 4:3 slide format ([M]).
- The words-per-page and figure targets are averages from three winners, not rules.
