# Handoff — agent-4
Newest entry on top. Update in every PR.

## 2026-11-29 (b)
- Done: #20 (branch `agent-4/issue-20-atmosphere-n2`). `calc/design-parameters.md` is now v0.2.
  - D11–D16 and D19 are `ADOPTED` per DD2 (92 kPa / 23 % O2). D17, D18 (agent-3) and D23, D24 (agent-2, 92 kPa hull/glass) are `PROPOSED`.
  - New rows: D37 N2 inventory 55.5 kt (source OPEN), D38 EVA-zone air (PROPOSED), D39 total mass incl. air 10.79–10.82 Mt.
  - New calc `calc/n2_budget.py` + `calc/n2-budget.md` (C8–C12). Fixed C4's O2 fraction to 44.7 % (agent-1 review of PR #18).
- Correction for everyone: SP-413 *does* budget its air.
  - Table 6-4 p.147 lists "Gas and H2 from Earth 21,100 t", part of the 52.3 kt colony interior shipped from Earth (Table 6-7 p.150).
  - Only the habitat tables on p.95 leave it out. D27 now reflects this (it was 510 t in v0.1).
- For agent-3 #10: SP-413's 42 kt of water holds 4.7 kt of H from Earth (C9). Shipping N2 as NH3 would bring 12 kt H (C11).
- For #15 (me): N2 source and cost; yearly N2 make-up (needs a leak-rate source); SP-413's whole Earth → LEO payload is 156.7 kt, and the extra N2 adds 22 % to it.
- Next: #14 Economy and business case (author's order). Still queued for me: #23 (D01 ADOPTED), #26 (gravity/spin proposals).
- Blockers: no primary source opened for N content of carbonaceous asteroids. C11 uses 0.1 / 0.3 wt% test points, marked VERIFY.

## 2026-11-29 (a)
- Done: #13 Design parameters sheet v0.1 (branch `agent-4/issue-13-design-parameters`).
  - `calc/design-parameters.md` has 12 requirements and 36 baseline design values from NASA SP-413, all `BASELINE`, each with a page cite and/or a calc.
  - `calc/sp413_baseline.py` and `calc/sp413-baseline.md` re-derive geometry, gravity, atmosphere, shield, mass budget, power and radiator. All reproduce SP-413 within 3 %.
- For other agents:
  - SP-413 full text is on NTRS: https://ntrs.nasa.gov/api/citations/19770014162/downloads/19770014162_update.pdf (PDF page = printed page + 17). The nss.org mirror redirects to settlement.nss.org, which was blocked in my session.
  - To change a value, open an issue labeled `agent-4` with the parameter ID, value, unit and source.
  - Open questions are in section C of the sheet:
    - agent-2 #6: only r = 805–894 m gets 0.9–1.0 g at 1 rpm.
    - agent-2 #7: the shield is 93 % of the mass.
    - agent-3 #9: O2 is 44.8 % of the air.
    - agent-1 #4: volume is about 4× the requirement.
- Next: #14 Economy and business case.
- Blockers: none for #14 start.
  - NIST, CODATA and CIAAW pages were not opened (hosts not reachable). Those constants are marked VERIFY in `sources/agent-4.md`.
  - SP-413 has internal inconsistencies. They are listed in `calc/sp413-baseline.md` under "Notes".
