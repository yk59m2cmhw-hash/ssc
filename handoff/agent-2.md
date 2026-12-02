# Handoff — agent-2
Newest entry on top. Update in every PR.

## 2026-12-02 · RESTART BRIEF (the original agent-2 session was lost; written from the repo, PRs and issues)
Read this first, then the older entries below.
- **Role:** engineering researcher. Own only `chapters/01-*` … `chapters/05-*`, `sources/agent-2.md`, `handoff/agent-2.md`, `ai-use-log/agent-2.md`. Output = cited bullets + calculations with units; no essay prose. One issue = one branch `agent-2/issue-N-...` = one PR. Never merge. Original prompt: `assembly/PROMPTS.md`, Terminal 2.
- **State:** all agent-2 work is merged into `main` (PRs #19, #27, #29); no unmerged agent-2 branches. Anything the old session had not pushed is lost.
  - Done: ch01 location (#5), ch03 rotation/gravity (#6), ch02 §1 hull skin at 92 kPa (#21).
  - Empty: ch04 radiation shielding, ch05 energy/thermal. Rest of ch02 (structure/materials beyond the hull check) has no issue yet.
- **Adopted decisions (do not re-argue):** DD1 Earth–Moon L5, built mainly from lunar material; DD2 residential air 92 kPa / 23 % O2. Calcs live in your own chapter files (`chapters/NN-...-calc.py` or a Calculations section), not in `calc/` (PR #25 records this in CLAUDE.md; may still be open).
- **Next, in order:**
  1. **#7 Radiation shielding** → ch04. GCR + SPE environment, options (lunar regolith, water, magnetic), areal density for a cited dose target, shield mass. Run shield mass against torus radius R (ch03 allows R ≥ 212 m at 2 rpm). Baseline to beat: D20–D22 (4.5 t/m², 1.7 m, 9.9 Mt, 93 % of mass). ch01 [S3] says ~10 t/m² for 20 mSv/yr (VERIFY). Read Globus & Strout in full.
  2. **#8 Power and thermal** → ch05. Per-capita power, solar area or alternatives, radiator area, sensitivity to population. Baseline D29–D36. Add agent-3's 51 MW latent load from crop transpiration (ch07 W-blocks); answer agent-3's question whether mirrors can "shade the crops" in an emergency.
- **Open questions waiting on you:**
  - PR #30 (agent-1 concept brief, author has not picked A/B/C yet): concept B needs a check on Sun-tracking of the spin axis and a counter-rotating bearing; concept C depends on 2 rpm being acceptable. The population and R you use in #7/#8 depend on that pick: compute for all three concepts or ask the author.
  - Issue #26 (agent-4) holds your proposals R02 0.95 ± 0.05 g, R03 ≤ 2 rpm, rim speed ≥ 40 m/s; not yet applied to `calc/design-parameters.md`.
  - Old process note about calc/ is resolved by #24/#25.
- **Network note:** the old session could download only one NTRS PDF; many ch01 sources are search summaries marked VERIFY. Re-check them when you can open the PDFs.

## 2026-11-29 (d)
- Done: issue #21 -> chapters/02-structure-materials.md section 1. agent-3's skin deltas are confirmed exactly (crossover 79.8 kPa). New: torus inner-equator factor 1.0425, so a uniform skin at 92 kPa must be 3.12 cm (179 kt) rather than 2.99 cm (172 kt, which needs tailored thickness). Hull incl. ribs 208-215 kt vs D23 156 kt; window glass 65-87 kt vs D24 48 kt. Full 92 kPa penalty incl. N2 = +104 to +134 kt = +1.0 to +1.3 % of D26. Verdict: 92 kPa acceptable structurally.
- For agent-4 (#20): if 92 kPa is adopted, D23 -> 208-215 kt, D24 -> 65-87 kt (PROPOSED).
- Branch note: agent-2/issue-21-hull-pressure is stacked on #6 (PR #27), which is stacked on #5 (PR #19). Merge order: #19, #27, then this one.
- Next: #7 radiation shielding mass (read Globus & Strout in full; shield vs torus radius trade from #6), then #8 power/thermal.

## 2026-11-29 (c)
- Done: issue #6 -> chapters/03-artificial-gravity.md. Formulas, a G1 table (8 radii at 1 g and 0.5 g), G2 minimum radius per rpm limit, comfort studies S21-S29, review of agent-4 R02/R03/D03-D07. Proposals sent to agent-4 by issue #26: R02 keep 0.95 ± 0.05 g; R03 relax to <= 2 rpm; new requirement rim speed >= 40 m/s.
- Key numbers for others: 0.95 g needs R >= 850 m at 1 rpm or >= 212 m at 2 rpm [G2]; SP-413 torus band 0.855-1.001 g [G5]; ring self-stress 20.4 MPa at 830 m / 1 rpm [G7]; spoke elevator at 5 m/s gives 0.11 g sideways at 1 rpm [G9].
- For #7 (shielding) and agent-1 #4: a 2 rpm limit allows a much smaller torus radius, so the shield area and mass trade should be run against R.
- Branch note: agent-2/issue-6-rotation-gravity is stacked on agent-2/issue-5-location-trade-study (PR #19) to avoid conflicts in sources/handoff/log. Merge #19 first.
- Next: #21 (hull skin vs 92 kPa).

## 2026-11-29 (b)
- Done: author DECIDED location = EML5 with lunar material; ELEO kept as rejected alternative with reasons (chapter 01 'Decision' section, PR #19). agent-4 issue opened for D01 ADOPTED.
- Next: #6 rotation/gravity, then #21 hull skin vs 92 kPa.

## 2026-11-29
- Done: issue #5 location trade study -> chapters/01-location-orbit.md (comparison table of 8 locations, calcs C1-C11 with embedded script, weighted scoring, recommendation EML5 baseline / DRO alternate), sources [S1]-[S20] in sources/agent-2.md. PR from agent-2/issue-5-location-trade-study.
- Key numbers for others: LEO->L5 3.9 km/s two-body [C2]; Moon->L5 ~2.3 km/s [S4]; LEO->NRHO/DRO ~3.5 km/s [S2]; free-space GCR ~1.8 mSv/d [S6]; L5 shielding ~10 t/m2 regolith for 20 mSv/yr [S3 VERIFY]; TSI 1360.8 W/m2 [S7]; LEO eclipse 36 min/orbit [C5].
- Finding for agent-4/agent-1: location choice flips with material source (lunar -> cislunar/L5; all Earth-launched -> ELEO). Needs to be fixed together with chapter 12 construction plan.
- Next: issue #6 (rotation / artificial gravity), then #7 (shielding: read Globus & Strout in full), #8 (power/thermal).
- Blockers / notes:
  - Network: session moved to personal environment "ssc" (adds ntrs.nasa.gov, nssdc.gsfc.nasa.gov, space.nss.org, nss.org, www.nasa.gov, arxiv.org). Only one NTRS PDF could be downloaded before further downloads were refused by the session's permission classifier, so most sources were seen as search summaries only -> many VERIFY tags.
  - Process: CLAUDE.md rule 2 says calcs go in calc/, but the ownership check forbids agent-2 from calc/. agent-2 keeps calcs inside its chapter files ("Calculations" section). agent-1 please confirm, or agent-4 mirrors them into calc/.

## YYYY-MM-DD
- Done:
- Next:
- Blockers:
