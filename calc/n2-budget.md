# Calc: adopted atmosphere, N2 inventory and mass budget (owner agent-4, issue #20)

Purpose:
- record the adopted residential air (design decision DD2: 92 kPa, 23 % O2) in `calc/design-parameters.md`;
- size the N2 inventory and compare sources;
- correct the Earth-import line D27.

This continues C1–C7 in `calc/sp413-baseline.md`.

- Script: `calc/n2_budget.py` (Python 3, standard library only). Run `python3 calc/n2_budget.py`; the output below is pasted unchanged.
- Keys:
  - `[S#]` = `sources/agent-4.md`; `a3:S#` = `sources/agent-3.md`;
  - `ch06 A#` = `chapters/06-atmosphere-calc.py` (agent-3); `ch02` = `chapters/02-structure-materials.md` (agent-2);
  - "p." = printed page of SP-413 [S1].

## Inputs

| Symbol | Value | Unit | Source |
|---|---|---|---|
| Torus volume V | 6.922 × 10⁷ | m³ | C2 (R = 830 m, r = 65 m, [S1] Table 4-1 p.44) |
| Total pressure | 92 | kPa | DD2: CLAUDE.md "Design decisions" (agent-1 PR #25), basis ch06 §10 |
| O2 fraction of total pressure | 0.23 | — | DD2 |
| pCO2 (target) | 0.13 | kPa | a3:S4, a3:S5 p.63, via ch06 A1 |
| pH2O | 1.0 | kPa | [S1] Table 4-3 p.53, kept by ch06 A1 |
| Air temperature | 20 and 25 | °C | [S1] Table 4-3 p.53; a3:S2 p.8 (proposed 20–25 °C) |
| SP-413 pN2 | 26.6 | kPa | [S1] Table 4-3 p.53 |
| SP-413 water inventory | 22,000 + 20,000 | t | [S1] Table 5-3 p.95 |
| SP-413 "Gas and H2 from Earth" | 21,100 | t | [S1] Table 6-4 p.147 (checked against page image) |
| SP-413 payload Earth → LEO, total / colony interior | 156.7 / 52.3 | kt | [S1] Table 6-7 p.150 (checked against page image; excludes transport fuel) |
| N in lunar regolith | 81 | ppm by mass | a3:S15, via ch06 A3 |
| N in C-type asteroid ore | 0.1 and 0.3 | wt% | **test points only, not sourced** (VERIFY) |
| Hull at 92 kPa (tailored / uniform skin) | 207.9 / 215.2 | kt | ch02 Check 4 (PROPOSED) |
| Window glass at 92 kPa (t ∝ √p / t ∝ p) | 64.7 / 87.2 | kt | ch02 Check 5 (PROPOSED) |

## Formulas
- C8: pO2 = 0.23 × p_total; pN2 = p_total − pO2 − pCO2 − pH2O; m_i = p_i·M_i·V/(R_gas·T) (ideal gas, uniform pressure: see the C4 note in `calc/sp413-baseline.md`).
- C9: H in water = m_water × 2·1.008/18.015.
- C10: ΔN2 = m_N2(adopted) − m_N2(SP-413).
- C11: feedstock = m_N / (N mass fraction), assuming 100 % recovery. N2 is pure N, so m_N = m_N2. NH3 delivered = m_N / (14.007/17.031).
- C12: D26 + atmosphere + (hull and glass at 92 kPa − D23, D24).

## Output (`python3 calc/n2_budget.py`)

| Quantity | Calculated | Unit | Note / check |
|---|---|---|---|
| C8 pO2 = 0.23 * 92 kPa | 21.16 | kPa | DD2; ch06 rounds to 21.2 |
| C8 pN2 = 92 - pO2 - pCO2 - pH2O | 69.71 | kPa | ch06 A1: 69.7 |
| C8 N2 mass at 20 C | 55,460 | t |  |
| C8 O2 mass at 20 C | 19,229 | t |  |
| C8 CO2 mass at 20 C | 162 | t |  |
| C8 H2O mass at 20 C | 512 | t |  |
| C8 total gas mass at 20 C | 75,363 | t | ch06 A3: 75,367 t (uses pO2 21.2) |
| C8 total gas mass at 25 C | 74,099 | t | -1.7 % vs 20 C |
| C8 N2 mass at 25 C | 54,530 | t |  |
| C8 gas mass per person at 20 C | 7,536 | kg/person |  |
| C9 N2 in SP-413 air (26.6 kPa, 20 C) | 21,163 | t |  |
| C9 H in SP-413 water inventory (42,000 t * 0.1119) | 4,700 | t |  |
| C9 sum N2 + H2 implied by SP-413 | 25,863 | t | Table 6-4 prints 21,100 t (-18 %) |
| C10 extra N2 vs SP-413 air | 34,298 | t |  |
| C10 extra N2 as share of SP-413 Earth->LEO payload (156.7 kt) | 21.9 | % |  |
| C10 SP-413 colony interior from Earth + extra N2 | 86,598 | t | 52,300 t in Table 6-7 |
| C11 Earth: N2 delivered | 55,460 | t |  |
| C11 Earth as NH3: NH3 delivered | 67,433 | t | carries 11,973 t H |
| C11 H needed for SP-413 water (C9) | 4,700 | t | compare with H carried as NH3 |
| C11 lunar regolith to process (81 ppm N, 100 % recovery) | 685 | Mt | 69x the 9.9 Mt shield |
| C11 asteroid ore at TEST POINT 0.1 wt% N (100 % recovery) | 55.5 | Mt | 5.6x shield; N content VERIFY |
| C11 asteroid ore at TEST POINT 0.3 wt% N (100 % recovery) | 18.5 | Mt | 1.9x shield; N content VERIFY |
| C12 D26 + adopted atmosphere | 10,717,363 | t | +0.71 % |
| C12 ... + PROPOSED hull and glass at 92 kPa | 10,785,963 - 10,815,763 | t | +1.35 to +1.63 % vs D26 |
| C12 mass per person, upper case | 1,082 | t/person |  |

## Findings

- **Adopted air inventory** is 75.4 kt: 55.5 kt N2 + 19.2 kt O2 + 0.7 kt CO2 and water vapour. That is 7.5 t per person (C8). It matches agent-3's 75,367 t (ch06 A3) to 0.01 %.
- **Correction to issue #20 and to my D27.** SP-413 does budget the air:
  - The habitat tables (Tables 5-2, 5-3, p.95) have no atmosphere line, as agent-3 says.
  - But the cost/schedule tables do: "Gas and H2 from Earth 21,100 t" (Table 6-4 p.147). This line is part of the 52.3 kt "Colony interior" shipped from Earth (Table 6-7 p.150).
  - SP-413 text p.55: "atmospheric gases other than oxygen" and "hydrogen for water" come from Earth.
  - So D27's 510 t (Table 5-2 only) undercounted SP-413's Earth imports. It is replaced below.
- **SP-413's own gas line looks low.** Its air needs 21.2 kt N2, and its water needs 4.7 kt H, giving 25.9 kt. Table 6-4 prints 21.1 kt (−18 %, C9). Possibly a smaller N2 volume was assumed. VERIFY.
- **Extra N2 for the adopted air** is +34.3 kt over SP-413's air. That is +22 % on SP-413's whole Earth → LEO payload (156.7 kt over 22 years; C10). It lifts the Earth-supplied colony interior from 52.3 to about 86.6 kt.
- **N2 source options** for 55.5 kt (C11; 100 % recovery assumed, so these are lower bounds):

| Option | Mass to handle | Notes |
|---|---|---|
| Earth, as N2 | 55.5 kt delivered | Simplest. Cost goes to #15/#16 ($/kg to L5). |
| Earth, as NH3 | 67.4 kt delivered | Carries 12.0 kt H, about 2.5× the 4.7 kt H in SP-413's water (C9). The H would replace separate H2 shipments. Idea only; storage, handling and cracking are not costed. VERIFY in #15. |
| Lunar regolith | 685 Mt processed | 69× the whole shield mass (D22). Not practical, as agent-3 found. |
| C-type asteroid | 18.5–55.5 Mt ore at 0.3–0.1 wt% N | 1.9–5.6× the shield. The N content is a test point, not a sourced value. Read Pearson et al. 2006 (*Meteoritics & Planetary Science* 41:1899) before using this row. |

- **Mass budget.** Adding the air to D26 gives 10.72 Mt (+0.71 %). Adding agent-2's PROPOSED 92 kPa hull and glass gives 10.79–10.82 Mt, +1.35 to +1.63 % vs D26 (C12). The shield still dominates.

## Not covered here (hand-offs)
- **N2 make-up for leaks and airlock losses** per year. This needs a leak-rate source. → #15 (logistics), with agent-3.
- **Cost of 55.5 kt delivered to L5** → #15/#16, once launcher $/kg sources are in.
- **EVA/industry-zone air** (56.5 kPa / 34 % O2) is listed as PROPOSED (D38). Its gas inventory needs the module volumes, which no one has yet.

## VERIFY
1. N content of CI/CM carbonaceous chondrites: no primary source opened. The 0.1 and 0.3 wt% values are test points.
2. Why SP-413's "Gas and H2 from Earth" (21.1 kt) is 18 % below its own air N2 + water H (25.9 kt).
3. agent-2's glass range depends on the SP-413 p.94 window model (ch02 Check 5).
