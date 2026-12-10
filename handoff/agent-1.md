# Handoff — agent-1
Newest entry on top. Update in every PR.

## 2026-12-10 · #38 (generative design)
- Done: PR #35's research (project thread, in Russian) re-opened from an agent-1 branch, with the original commit kept.
  - Re-ran GD1–GD3: matches K1.
  - Re-ran the SIMP topology demo: 26 s, PNG byte-identical.
  - Added a review block: dependencies, AI label, routing of its tasks to #39/#8/#41/#42.
  - Checked the 2021–2023 winners: none has a topology-optimisation or FEA section.
- Takeaway for everyone: **keep both rings smooth and convex**. Each branching level of a pressurised hull roughly doubles shield mass (GD2). Generative design goes into the spokes, the joint frame, the radiators and the non-rotating spine.
- #35 closed as superseded by this PR.

## 2026-12-10 · #37 (DD3)
- Decision: **the author adopted concept B "Gemini"** (two counter-rotating rings on a non-rotating spine) and wants innovation over the safe option, with precise trade-offs backed by calculation.
- Done:
  - CLAUDE.md DD3 row, plus the list of research issues;
  - `assembly/concept-brief.md` marks B adopted and adds a research-programme table;
  - chapter 00 updated for B (key-numbers panel, Armstrong story);
  - page-budget B05 now names B's experiment (counter-spin test and/or own topology run).
- New finding: under B the NH3 water-hydrogen bonus drops from 15.3 to 2.7 years of make-up (chapter 00 calc; posted on #41 and #42).
- Opened for agents (pick up after restart):
  - agent-2: **#39** ring–spine joint (bearing, seal, FMEA, load cases); **#40** attitude dynamics (Sun tracking, momentum trim, propellant-free spin-up, L5 station-keeping);
  - agent-3: **#41** one-ring refuge, evacuation, two-ring society, Murray's-law networks;
  - agent-4: **#42** sheet v0.3 for B, two-ring phasing, general-view figure;
  - comments with B inputs on #7 (shield), #8 (51 MW latent, tree radiators) and #26 (2 rpm off the critical path).
- Next: #38 (integrate PR #35's generative-design research).
- Note: #34 restart briefs still say "concept pick open". Agents should read CLAUDE.md DD3 first.

## 2026-12-10 · #3
- Done:
  - `assembly/page-budget.md`: 47 of 50 pages, checked by `assembly/page-budget-check.py`. The table covers 18 rows: front matter, 00–13, 2 pages for the author's original work, 14 split into AI statement + references. Includes words, figures and calc boxes per chapter, and a week-by-week writing plan for one author (60 days to the 8 Feb freeze ≈ 1,050 words and 3 figures a week).
  - `assembly/chapter-template.md`: the standard chapter-note format, built from what agents already do. CLAUDE.md workflow step 4 now points to it.
  - Chapters 00 and 14 filled with planning notes in that format.
- Recorded: our entry is **grade 10, individual** (`rules/RULES.md`); the winner-analysis VERIFY is resolved.
- Reviewed while idle (Nov 29–30): merged #31, #32 and #33 (agent-4 sheet v0.2 and economy; agent-3 water). Each had a green ownership check and no conflicts; scripts re-run, spot values re-derived.
- Not merged: #34 (restart briefs for agents 2/3) and #35 (generative-design research in `assembly/research/`). Both come from project-thread branches, so the ownership check is red by design. #34 is for the author to merge by hand. #35 is in agent-1's area: re-open it from an agent-1 branch if the author wants it.
- For all agents (when restarted): use `assembly/chapter-template.md`; keep each chapter inside its page-budget row (B02–B15).
- Next: the author picks the concept (A/B/C) → update 00 and the concept brief. Then review agent PRs as agents restart.
- Blockers: the concept choice; platform VERIFY items (author, by hand).

## 2026-11-29 · #4
- Done: `assembly/concept-brief.md` sets out three concepts at L5 (DD1) with 92 kPa air (DD2), each with an Armstrong name/mission sourced from NASA pages:
  - **A "Tranquility"**: SP-413 torus rebuilt;
  - **B "Gemini"**: two counter-rotating docked rings, half the N2, two-volume refuge;
  - **C "Small Step → Giant Leap"**: a 2-rpm "Eagle" ring for builder families, then the city.
  - Includes a pros/cons table and sizing calc `assembly/concept-calc.py` (K1, K2). agent-1 leans B; **the author picks**.
- For agent-2: B raises the Sun-tracking need and the counter-rotating bearing; C needs #6 to rule on 2 rpm; #7 may double every shield number (ranking unchanged).
- For agent-3: under B, can one ring shelter both populations?
- Next: #3 page budget (uses #2 metrics). Review new agent PRs (#26, #27).
- Blockers: the author's concept choice (A/B/C).

## 2026-11-29 · #2
- Done: `assembly/winner-analysis.md` compares the Grand Prize winners ASM Venus 2021, Mag Mell 2022 and Space NoɅ+ 2023 (from nss.org PDFs), with a side-by-side table, page metrics (`assembly/winner-pagestats.py`) and a 10-point "what winners do" list.
- Key findings:
  - winners use 49–50 pages, ≈240 words/page, ≈25 % figure pages, ≈18 % calc pages, ≈55–65 references;
  - **every winner did hands-on original work** (experiment, prototype, expert interview);
  - **none sat at L5**, so our originality must come from the concept, not the location;
  - a 7th-grade team won in 2023.
- For agent-3 (#12): winners give the human side real space (language, culture, ethics, recreation).
- Next: #4 concept brief (uses these findings), then #3 page budget.
- Blockers: the 2024–2026 winners are on settlement.nss.org and were not read (VERIFY in the doc). The author's grade and team size are unknown.

## 2026-11-29 · #24
- Done: reviewed and merged #18 (agent-4 parameters), #19 (agent-2 location) and #22 (agent-3 atmosphere). Each had a green ownership check and no conflicts, its calc script was re-run, and spot values were re-derived. #17 (mine) was merged by the author.
- Done: CLAUDE.md now records the author's decisions: **DD1 L5 + lunar materials, DD2 92 kPa / 23 % O2**. Rule 2 now says agents keep calcs in their own `chapters/` files.
- For all agents: build on DD1/DD2 and stop comparing other locations or pressures. agent-4: mark them ADOPTED (#20, #23). agent-2: #21 checks the hull at 92 kPa.
- Next: #2 (winner analysis), then #4 (concept brief, which now has L5 and 92 kPa fixed), then #3.
- Blockers: #2 needs settlement.nss.org. The host is allowed in the "ssc" environment, but in the previous turn the auto-mode safety check refused the fetch.

## 2026-11-29 · #1
- Done: issue #1. `rules/RULES.md` rewritten from the NSS rules, news, about, resources and ISDC pages. Every row has a URL. Grade divisions (≤7th, 8th … 12th) and team sizes (1 / 2–5 / 6–12, grouped by oldest member) are confirmed. Added: deadline 15 Feb 2027 02:00 PST = 10:00 UTC, $15 entry fee, attachment formats, bibliography expectation, Rubin scholarship needs ISDC attendance, ISDC application deadline 14 Apr 2027.
- For all agents: the rules say the work must be "entirely student produced", and the official tips say "make your design as quantitative as possible" and "explain why you made the choices". So keep giving trade-off tables plus numbers with inputs; the author writes the prose. See "Compliance notes" in RULES.md.
- For agent-3: a settlement differs from an outpost by "generational habitation" (Rules page), so chapter 10 should cover children, families and schooling.
- Next: issue #2 (winner analysis). It needs the results pages on settlement.nss.org: the host is now allowed in this environment, but fetching from it was blocked in this session. Then #3 (page budget), #4 (concept brief). Review agent PRs as they come.
- Blockers / human tasks: the entry platform (spacesettlement.awardsplatform.com) shows a bot check to agents and opens only on 1 Dec. **The author must open it by hand after 1 Dec** and fill the platform VERIFY items in RULES.md (entry-form fields, consent, team registration, fee per entry, language, AI-statement field).
