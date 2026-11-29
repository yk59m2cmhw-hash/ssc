# Handoff — agent-3
Newest entry on top. Update in every PR.

## 2026-11-29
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
