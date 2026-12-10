# 00-executive-summary

Status: planning notes v0.2 · issues #3, #37 · agent-1, 2026-12-10

> AI-generated research notes (Claude, agent-1), not final text. The author writes the summary. Any figure or sentence reused from here must be listed in the AI-use statement (chapter 14).

- Keys: `chNN §x` = chapter notes; `D##` = `calc/design-parameters.md` v0.2; `DD#` = CLAUDE.md; `E#`, `W#`, `A#`, `G#`, `H#` = calc blocks in the named chapters.
- Builds on: DD1 (L5 + lunar materials), DD2 (92 kPa / 23 % O2), DD3 (concept B "Gemini", `assembly/concept-brief.md`).
- Page budget (`assembly/page-budget.md`, B00 + B01): cover + contents 2 pages; summary 1 page (~350 words) + concept at a glance 1 page (~100 words + render + key-numbers panel).

## Key points for the author
- NSS tip: a one-page executive summary that names the original ideas, the major focus and the best parts, so judges find them (`rules/RULES.md`, Resources page).
- Write it **last** (week 8 in the page-budget plan). It points to pages that must already exist.

## Research notes (cited bullets)
### 1. Candidate stand-out features already supported by merged notes
- Air at 92 kPa / 23 % O2: normoxic for children and pregnancy, and not O2-enriched (≤ 23.5 %), so Earth fire behaviour applies (ch06 §10, A1).
- Nitrogen, not hull mass, is the real cost of Earth-like pressure: 55.5 kt N2 for one SP-413-size torus (D37). Concept B halves it to 27.7 kt (K1).
  - **Trade-off found (agent-1 calc, 2026-12-10):** the NH3 bonus shrinks with it. N2 shipped as NH3 carries H = N2 × 3·1.008/14.007.
    - One torus: 11,973 t H; spare after the 42 kt water inventory (4,700 t H, agent-4 C9) = 7,273 t = 65.0 kt water = **15.3 yr** of make-up at 98 % (ch07 W6, 4,256 t/yr).
    - Concept B: 5,980 t H; spare 1,280 t = 11.4 kt water = **2.7 yr**.
    - So under B, lunar polar ice (ch07 §5) is needed much earlier. VERIFY: B's water inventory may also differ from SP-413's 42 kt (#41, #42).
- Hull at 92 kPa costs only +0.49 to +0.56 % of habitat mass (ch02 Check 4).
- Water: a dual loop with 98 % recovery. The hidden risk is a 51 MW latent-heat load and a 2.7 h humidity margin (ch07 §4, W4–W5).
- Rotation: all five historic comfort guidelines accept 2 rpm (ch03; proposal R03 → ≤ 2 rpm in #26).
- Economy: building from lunar material avoids $14–28 T of Earth launch (ch11 E2). Revenue is spread over 4 streams ($1.56–11.24 B/yr, ch11 E5).
- **Concept B "Gemini" (DD3):** two counter-rotating rings on a non-rotating spine. Half the N2 of a single SP-413-size torus (27.7 vs 55.5 kt), two pressure volumes as mutual refuge, families move in after the first ring's 5.14 Mt of shield (52 % of the total) (concept-brief K1). Claims still being proven: #39–#41.
- Armstrong story: Gemini VIII made the first docking in space, then survived a thruster emergency [concept-brief N2]. The settlement docks two rings and keeps their spin under control.
- Method innovation (if #38 lands): smooth rings, generatively designed spokes, joint frame and spine.
- Pending: the author's experiment (page budget B05: counter-spin test and/or own topology run).

### 2. What winners put up front
- Contents, then a summary of the stand-out features (Mag Mell pp.2–4); a short phase overview (ASM Venus p.2) (`assembly/winner-analysis.md`).

## Key numbers
- At-a-glance panel, first-order values for B (`assembly/concept-brief.md` K1; replace with sheet v0.3 values from #42):
  - population ≈ 10,100 (2 × 5,060); 2 tori, R = 830 m, r = 32.5 m; 1 rpm; floor 0.93–0.96 g;
  - air 92 kPa / 23 % O2 (DD2); volume 3.46 × 10⁷ m³ (3,420 m³/person);
  - shield 10.28 Mt at 4.5 t/m² (#7 may change it); N2 27.7 kt.

## Figures the author needs
| # | What it shows | Data it needs | Kind |
|---|---|---|---|
| 0.1 | Cover image: two smooth rings on a branching spine at L5 | K1 dimensions; general-view spec in #42 | render (author's own) |
| 0.2 | Key-numbers panel | K1, D11–D19, D37, D39 | infographic |

## Hand-offs and open questions
- Author: plan the experiment (B05) early, in weeks 2–3 of `assembly/page-budget.md`.

## VERIFY
- Every feature above must be re-checked against its chapter's final version before the summary is written.
