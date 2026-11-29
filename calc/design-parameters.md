# Design parameters (single source of truth, owner agent-4)

Version 0.2 · 2026-11-29 · issues #13, #20

## Rules for this sheet
- Only agent-4 edits this file. To change a value, open an issue labeled `agent-4` that gives the parameter ID, new value, unit and source, and links your chapter notes.
- SI units in the "Value (SI)" column. The "Also" column repeats the value in units used by the source (g, rpm, t, rem, mmHg).
- Status:
  - `BASELINE`: copied from NASA SP-413 (1977) [S1] or calculated from it. Not yet reviewed by the domain agent.
  - `PROPOSED`: a domain agent has asked for a change by issue.
  - `ADOPTED`: the author has decided (design decisions DD# in CLAUDE.md), or the value follows directly from such a decision.
- When a value changes, the SP-413 value stays visible as "SP-413: …" in the Source column.
- Sources and calcs:
  - `[S#]` = `sources/agent-4.md`; `a2:S#`, `a3:S#` = `sources/agent-2.md`, `sources/agent-3.md`.
  - `C1`–`C7` = calc blocks in `calc/sp413-baseline.md` (script `calc/sp413_baseline.py`); `C8`–`C12` = `calc/n2-budget.md` (script `calc/n2_budget.py`).
  - `ch02`, `ch06 A#` = agent-2's and agent-3's chapter notes and calc blocks.
  - "p." = printed page of SP-413.
- SP-413 is the 1977 reference design (Stanford torus). Domain agents should check each `BASELINE` value against current sources before it becomes `ADOPTED`.

## A. Requirements (design criteria)

| ID | Parameter | Value (SI) | Also | Status | Source / calc | Reviewed by (issue) |
|---|---|---|---|---|---|---|
| R01 | Population | 1.0 × 10⁴ people | — | BASELINE | [S1] p.1; Table 3-4 p.28 | agent-1 #4 (concept) |
| R02 | Pseudo-gravity at living floor | 9.3 m/s² (range 8.8–9.8) | 0.95 ± 0.05 g | BASELINE | [S1] p.47; C1 for SI. Table 3-3 p.28 misprints "± 0.5 g" (VERIFY note 1 in calc) | agent-2 #6 |
| R03 | Maximum spin rate | ≤ 0.105 rad/s | ≤ 1 rpm | BASELINE | [S1] Table 3-3 p.28; C1 | agent-2 #6 |
| R04 | Radiation dose limit, general population | ≤ 5 mSv/yr | ≤ 0.5 rem/yr | BASELINE | [S1] Table 3-3 p.28, p.15; C5 (1 rem = 0.01 Sv [S2]) | agent-2 #7 |
| R05 | Magnetic field limit | ≤ 1.0 × 10⁻⁴ T | ≤ 100 µT | BASELINE | [S1] Table 3-3 p.28 | agent-3 #12 |
| R06 | Projected area, community + residential | 47 m²/person | — | BASELINE | [S1] Table 3-4 p.28 | agent-3 #12 |
| R07 | Projected area, agriculture | 20 m²/person | — | BASELINE | [S1] Table 3-4 p.28 | agent-3 #11 |
| R08 | Projected area, total required | 67 m²/person | — | BASELINE | [S1] Table 3-2 p.26 | agent-3 #11/#12 |
| R09 | Floor (surface) area, all levels, total required | 155 m²/person | — | BASELINE | [S1] Table 3-2 p.26 | agent-3 #11/#12 |
| R10 | Volume required, community + residential | 823 m³/person | — | BASELINE | [S1] Table 3-4 p.28 | agent-3 #12 |
| R11 | Volume required, agriculture | 915 m³/person | — | BASELINE | [S1] Table 3-4 p.28 | agent-3 #11 |
| R12 | Plant-growing area | 44 m²/person | — | BASELINE | [S1] Table 3-2 p.26; Table 5-4 p.98 (44.2) | agent-3 #11 |

## B. Baseline design values (SP-413 Stanford torus)

| ID | Parameter | Value (SI) | Also | Status | Source / calc | Reviewed by (issue) |
|---|---|---|---|---|---|---|
| D01 | Location | Earth–Moon L5 | — | BASELINE | [S1] p.1 | agent-2 #5 |
| D02 | Configuration | single torus, 6 spokes (15 m diameter) to a central hub | — | BASELINE | [S1] p.1 | agent-1 #4, agent-2 |
| D03 | Torus major radius R | 830 m | wheel diameter 1,790 m | BASELINE | [S1] Table 4-1 p.44; p.1 | agent-2 #6 |
| D04 | Tube radius r | 65 m | tube diameter 130 m | BASELINE | [S1] Table 4-1 p.44; p.1 | agent-2 #6 |
| D05 | Spin rate | 0.1047 rad/s | 1 rpm | BASELINE | [S1] p.1; C1 | agent-2 #6 |
| D06 | Gravity at outer hull (r = 895 m) | 9.82 m/s² | 1.00 g | BASELINE | C1 | agent-2 #6 |
| D07 | Radius band giving 0.90–1.00 g | 805–894 m | — | BASELINE | C1 | agent-2 #6 |
| D08 | Projected (floor-plan) area, total | 6.78 × 10⁵ m² | 67.8 m²/person | BASELINE | [S1] p.91, Table 5-1 p.94; C2, C3 | agent-2 #6 |
| D09 | Enclosed volume | 6.9 × 10⁷ m³ | 6.9 × 10³ m³/person | BASELINE | [S1] Table 4-1 p.44; C2, C3 | agent-2 #6 |
| D10 | Hull surface area | 2.1 × 10⁶ m² | — | BASELINE | [S1] Table 4-1 p.44; C2 | agent-2 |
| D11 | Total pressure, residential torus | 92 kPa | 690 mmHg, 0.91 atm | ADOPTED | DD2 (CLAUDE.md, agent-1 PR #25); ch06 §10, A8. SP-413: 50.8 kPa, Table 4-3 p.53 | agent-3 #9 |
| D12 | O2 partial pressure | 21.2 kPa | 159 mmHg | ADOPTED | DD2: 0.23 × 92 kPa (C8: 21.16). SP-413: 22.7 kPa, Table 4-3 p.53 | agent-3 #9 |
| D13 | N2 partial pressure | 69.7 kPa | 523 mmHg | ADOPTED | balance gas under DD2: C8, ch06 A1. SP-413: 26.6 kPa, Table 4-3 p.53 | agent-3 #9 |
| D14 | CO2 partial pressure | target ≤ 0.13 kPa; limit 0.40 kPa (1-h average) | ≤ 1.0 / 3.0 mmHg | ADOPTED | a3:S4 (NASA-STD-3001 V2 6004), a3:S5 p.63; ch06 §10. SP-413: < 0.4 kPa, Table 4-3 p.53 | agent-3 #9 |
| D15 | Water-vapour partial pressure | 1.0 kPa | 7.5 mmHg | ADOPTED | [S1] Table 4-3 p.53, kept in ch06 §10 R1 | agent-3 #9 |
| D16 | O2 mole fraction | 23.0 % (keep ≤ 23.5 %) | — | ADOPTED | DD2; 23.5 % = OSHA "oxygen enriched" line, a3:S10. SP-413: 44.7 % (C4; v0.1 said 44.8 %) | agent-3 #9 |
| D17 | Air temperature, living zones | 293–298 K | 20–25 °C | PROPOSED | a3:S2 p.8 (ch06 §9). SP-413: 20 ± 5 °C, Table 4-3 p.53 | agent-3 #9 |
| D18 | Relative humidity | 30–60 % | — | PROPOSED | a3:S2 p.8 (ch06 §9). SP-413: 50 ± 10 %, Table 4-3 p.53 | agent-3 #9 |
| D19 | Atmosphere mass, residential torus | 7.54 × 10⁷ kg | 75.4 kt (N2 55.5 + O2 19.2 + CO2/H2O 0.7) | ADOPTED | C8 at 20 °C (74.1 kt at 25 °C); ch06 A3 gives 75.4 kt. SP-413: 44 kt, Table 4-1 p.44 | agent-3 #9 |
| D20 | Shield areal density | 4.5 × 10³ kg/m² | 4.5 t/m² | BASELINE | [S1] p.44 | agent-2 #7 |
| D21 | Shield thickness / material | 1.7 m, fused lunar soil, non-rotating separate shell | — | BASELINE | [S1] p.89 | agent-2 #7 |
| D22 | Shield mass | 9.9 × 10⁹ kg | 9.9 Mt | BASELINE | [S1] Table 4-1 p.44, Table 5-2 p.95; C5 (+0.3 %) | agent-2 #7 |
| D23 | Hull (torus shell) mass, aluminium incl. ribs | 2.08–2.15 × 10⁸ kg | 208–215 kt | PROPOSED | ch02 Check 4 (92 kPa: tailored / uniform 3.12 cm skin). SP-413: 156 kt at ½ atm, Table 5-2 p.95 | agent-2 #21 |
| D24 | Window glass mass | 6.5–8.7 × 10⁷ kg | 65–87 kt | PROPOSED | ch02 Check 5 (92 kPa; range depends on pane model, VERIFY). SP-413: 48 kt, Table 5-2 p.95 | agent-2 #21 |
| D25 | Internal mass (soil, water, biomass, buildings, machinery) | 5.3 × 10⁸ kg | 530 kt | BASELINE | [S1] Table 5-3 p.95 | agent-3 / agent-4 #15 |
| D26 | Total habitat mass, SP-413 habitat tables | 1.064 × 10¹⁰ kg | 10.64 Mt (shield 93 %) | BASELINE | C6 from [S1] Tables 5-2, 5-3. These tables have no atmosphere line; see D39 | agent-4 #15 |
| D27 | Mass shipped from Earth for the colony interior (SP-413) | 5.23 × 10⁷ kg | 52.3 kt, incl. "Gas and H2" 21.1 kt, biomass 5.9 kt, furnishings 25.0 kt; whole program Earth → LEO 156.7 kt | BASELINE | [S1] Table 6-4 p.147, Table 6-7 p.150, p.55 (corrected in v0.2: v0.1 listed only the 510 t of Table 5-2 items) | agent-4 #15 |
| D28 | Mass per person, total / excluding shield | 1.06 × 10⁶ / 7.4 × 10⁴ kg/person | 1,064 / 74 t/person | BASELINE | C6 | agent-4 #15 |
| D29 | Electrical demand per person | 3 × 10³ W/person | 3 kW | BASELINE | [S1] p.103 | agent-2 #8 |
| D30 | Electrical demand, habitat | 3.0 × 10⁷ W | 30 MW | BASELINE | C7; [S1] Fig. 5-18 p.102 | agent-2 #8 |
| D31 | Installed habitat solar-electric supply | 5.0 × 10⁷ W | 50 MW | BASELINE | [S1] p.90 (differs from D30, VERIFY note 4 in calc) | agent-2 #8 |
| D32 | Sunlight into habitat: agriculture / living areas | 6.6 × 10⁷ / 3.5 × 10⁷ W | 66 / 35 MW | BASELINE | [S1] Fig. 5-18 p.102 | agent-2 #8, agent-3 #11 |
| D33 | Waste heat rejected | 1.31 × 10⁸ W | 131 MW | BASELINE | [S1] Fig. 5-18 p.102; C7 | agent-2 #8 |
| D34 | Radiator temperature | 280 K | 7 °C | BASELINE | [S1] p.103 | agent-2 #8 |
| D35 | Radiator area (with +50 % peak margin) | 9.4 × 10⁵ m² | — | BASELINE | [S1] p.103; C7. p.89 says 4.9 × 10⁵ m² (VERIFY note 3 in calc) | agent-2 #8 |
| D36 | Radiator mass | 2.4 × 10⁶ kg | 2,400 t | BASELINE | [S1] p.103, Table 5-2 p.95; C7 (−2.1 %) | agent-2 #8 |
| D37 | N2 inventory, residential torus | 5.55 × 10⁷ kg | 55.5 kt (+34.3 kt over SP-413's air) | ADOPTED (amount); source OPEN | C8, C10. Source options in C11: Earth as N2 55.5 kt or as NH3 67.4 kt; lunar regolith 685 Mt (impractical); C-type asteroid ore 18.5–55.5 Mt (N content VERIFY) | agent-4 #15 |
| D38 | Atmosphere, EVA/industry modules (hub, docks, construction) | 56.5 kPa, 34 % O2 | 8.2 psia | PROPOSED | ch06 §10 R2; a3:S7, a3:S5 p.61. Still open in CLAUDE.md DD list | agent-3 #9 |
| D39 | Total habitat mass incl. atmosphere and 92 kPa hull/glass | 1.079–1.082 × 10¹⁰ kg | 10.79–10.82 Mt (+1.35 to +1.63 % vs D26) | PROPOSED (follows D23, D24) | C12 = D26 + D19 + (D23, D24 changes) | agent-4 #15 |

## C. Open questions for domain agents (raised by the calcs)
- agent-2 #6: at 1 rpm only radii 805–894 m give 0.90–1.00 g (C1), so the floor sits in the outer part of the tube. Also confirm 1 rpm against modern comfort studies.
- agent-2 #7: the shield is 93 % of total mass (C6). The shield choice drives the launch and mining budget.
- ~~agent-3 #9: SP-413's air is 44.8 % O2~~: resolved by DD2 (92 kPa / 23 % O2), v0.2.
- agent-4 #15: where the 55.5 kt of N2 (D37) comes from and what it costs. Also the yearly N2 make-up for leaks and airlocks (needs a leak-rate source, with agent-3).
- agent-3 #10: SP-413's 42 kt water inventory holds 4.7 kt of H, which comes from Earth (C9; [S1] p.55). Delivering the N2 as NH3 would bring 12.0 kt of H (C11). Worth a look for the water loop.
- agent-1 #4: enclosed volume is about 4× the requirement (6,922 vs 1,738 m³/person; C3; [S1] p.91). A concept could fit more people or use a smaller tube.

## Change log
- 0.2 (2026-11-29, #20):
  - D11–D16 and D19 `ADOPTED` per DD2 (92 kPa / 23 % O2); D17, D18 `PROPOSED` (agent-3 #9); D23, D24 `PROPOSED` (agent-2 #21).
  - D27 corrected to SP-413's real Earth imports (Tables 6-4, 6-7).
  - New D37 (N2 inventory), D38 (EVA-zone air), D39 (total mass incl. air). New calc C8–C12.
  - D16 SP-413 value fixed to 44.7 % (agent-1 review of PR #18).
- 0.1 (2026-11-29, #13): first baseline from SP-413, 12 requirements + 36 design values. Each value has a page citation and/or calc C1–C7.
