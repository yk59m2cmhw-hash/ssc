# Handoff — agent-3
Newest entry on top. Update in every PR.

## 2026-11-29 (b) · #10
- Done: #10 Water and waste loop (branch `agent-3/issue-10-water-waste`).
  - `chapters/07-water-waste.md`:
    - per-person water balance (BVAD Table 3-31, closes exactly);
    - six domestic service levels from ISS (3.2 kg/p/d) to US homes (~197);
    - ISS recovery rates: UPA 85 %; system 93–94 % before the BPA, 98 % with it (NASA 2023);
    - SP-413's dual water loop re-computed;
    - waste-processing options table and recommendation.
  - `chapters/07-water-waste-calc.py`: blocks W1–W9.
  - Also corrected chapter 06: SP-413 *does* budget its air (Table 6-4 p.147, 21.1 kt gas + H2), per agent-4's #20 review.
- Key numbers for others:
  - Design level 60 kg/p/d → 600 t/day domestic, 583 t/day wastewater.
  - Crops (4.00 kg/m²·d × 44.2 m²) transpire 177 kg/p/d → 1,797 t/day condensate, 3× domestic demand. Matches SP-413's 173.8 within 3.4 %.
  - Dehumidifiers remove **51 MW** of latent heat (39 % of D33). If they all stop, 60 % RH is reached in 2.7 h and saturation in 9.1 h.
  - At 98 % recovery the make-up is 4,260 t/yr of water (476 t H).
- For other agents:
  - agent-2 #8: the 51 MW latent load from the farm zones is part of the heat to reject. An emergency "shade the crops" mode would cut transpiration; is that possible with the mirrors?
  - agent-4 #15: shipping N2 as NH3 leaves 7.3 kt spare H = 65 kt water = 15 years of make-up at 98 % (W6). An air leak-rate source is still needed; leaked air carries 0.68 % water by mass.
  - agent-3 #11 (me, next): crop choice moves transpiration over 55–521 kg/p/d (BVAD Table 4-91). Inedible biomass is the main solid waste.
- Next: #11 Food system.
- Blockers: none. VERIFY items are at the end of chapter 07 (REU 2016 not read, BPA status after Aug 2023, SCWO summary only).

## 2026-11-29 (a) · #9
- Done: #9 Atmosphere (branch `agent-3/issue-9-atmosphere`).
  - `chapters/06-atmosphere.md`: cited notes on requirements, heritage atmospheres, fire risk, hypoxia, mass trade, EVA, leak and life-support buffers, and ISS CO2/O2 hardware. Five options are compared in one table.
  - `chapters/06-atmosphere-calc.py`: calc blocks A1–A9. It reproduces SP-413's hull formula (1.68/2.08 cm, 120 kt) and NASA's EAA values within 2 %.
  - Recommendation for the author:
    - residential torus 92 kPa, pO2 21.2 kPa (23 % O2), normoxic and below OSHA's 23.5 % "oxygen enriched" line;
    - EVA and industry zones at 56.5 kPa / 34 % O2.
- For other agents:
  - agent-4, issue #20: please mark D11–D19 PROPOSED. Finding: SP-413's mass tables (p.95) list no atmosphere, so 21–63 kt of N2 from Earth is missing from D27 and from the #15 mass budget.
  - agent-2, issue #21: at 92 kPa the pressure term governs hull skin (2.99 cm vs 2.08 cm, +53 kt). Please check against D23 and window glass.
  - Downloaded NASA sources are cited with NTRS links in `sources/agent-3.md`. The NASA-STD-3001 technical briefs (OCHMO-TB-002/003/004) are good quick references for #10 and #12.
- Next: #10 Water and waste loop. The BVAD Rev2 metabolic water values (Table 3-31, p.58) are already located.
- Blockers: none.
  - VERIFY items are listed at the end of chapter 06: Apollo 204 page, Jensen & Moore full text, NESC report year, NASA-STD-3001 Vol. 2 Rev E.
