# 06-atmosphere

Status: research notes v0.1 · issue #9 · agent-3, 2026-11-29

> AI-generated research notes (Claude, agent-3), not final text. The author writes the chapter prose. Any figure or sentence reused from here must be listed in the AI-use statement (chapter 14).

- Sources: `[S#]` = `sources/agent-3.md`. `D##`/`R##` = `calc/design-parameters.md` v0.1 (agent-4, PR #18, still `BASELINE`).
- Calculations: `chapters/06-atmosphere-calc.py`, blocks **A1–A9**. Output is under "Key numbers" below. Run with `python3 chapters/06-atmosphere-calc.py`.
- Units: kPa, with mmHg/psia where the source uses them. 1 mmHg = 0.1333 kPa, 1 psi = 6.895 kPa [S18].

## Research notes (cited bullets)

### 1. Requirements the air must meet
- Total pressure for indefinite exposure: 34.5 kPa < P ≤ 103 kPa (5.0–15.0 psia), NASA-STD-3001 Vol. 2 Rev D [V2 6006] [S3] p.3.
- At least 30 % inert diluent gas, i.e. O2 ≤ 70 % [V2 6002] [S3] p.3. The diluent prevents lung collapse (atelectasis) and lowers flammability [S3] p.2.
- Inspired O2: PIO2 = (P − 47 mmHg) × FIO2, where 47 mmHg (6.27 kPa) is water vapour in the lungs at 37 °C [S3] p.3–4.
  - Normoxia target 145–155 mmHg. Sea-level air gives 149.7 mmHg [S3] p.4, p.10.
  - Mild-hypoxia lower limit 127 mmHg, "indefinite with monitoring" [S3] p.10 (Table 6.2-1, [V2 6003]).
  - Indefinite hyperoxia limit 356 mmHg [S3] p.10.
- CO2: 1-hour average ≤ 3 mmHg (0.40 kPa) [V2 6004] [S4] p.4, p.6. Older NASA limits allowed 3.8–7.5 mmHg [S4] p.4.
  - To keep headache risk below 1 %, the 7-day average must stay below 2.5 mmHg (0.33 kPa) [S4] p.5, from ISS crew data (Law et al. [S11]).
  - Normal indoor air on Earth: 0.08–0.1 % CO2 (0.61–0.76 mmHg) [S4] p.6.
- Temperature and humidity: health limits 18–27 °C and 25–75 % RH [V2 6012]; comfort zone 20–25 °C and 30–60 % RH [V2 6013] [S2] p.8.
- SP-413 (1977) criteria, for comparison:
  - pO2 22.7 ± 9 kPa; inert gas 26.7–78.9 kPa; pCO2 < 0.4 kPa; pH2O 1.00 ± 0.33 kPa; T 23 ± 8 °C [S1] Table 3-3 p.28.
  - Design point: total 50.8 kPa; O2 22.7, N2 26.6, CO2 < 0.4, H2O 1.0 kPa; 20 ± 5 °C; RH 50 ± 10 % [S1] Table 4-3 p.53 (= D11–D18).
  - Method: "the minimum pressure needed to meet the criteria for atmospheric safety" [S1] p.53. Two reasons:
    - nitrogen "must come from the Earth" [S1] p.53, p.55;
    - lower pressure means a thinner hull [S1] p.41.
- **Finding: SP-413 misstates sea-level O2.** It says sea-level pO2 is 22.7 kPa (170 mmHg) [S1] p.22. The real value is 20.95 % × 101.3 kPa = 21.2 kPa (159 mmHg) [S3] p.2. So SP-413's pO2 is about 7 % above sea level. Its PIO2 (152 mmHg, A1) is still inside today's normoxia band, so the error causes no health problem.

### 2. Heritage atmospheres

| Vehicle / standard | Total pressure | O2 | Notes | Source |
|---|---|---|---|---|
| Apollo 204 ground test, 27 Jan 1967 | 16.7 psia (115 kPa) | 100 % | Cabin fire killed 3 crew. The board found pure O2 "presents severe fire hazards" unless combustibles are restricted | [S12] (VERIFY page) |
| Mercury / Gemini / Apollo in flight | ~5 psia (~34 kPa) | ~100 % | | [S3] p.10 figure; [S8] p.1 |
| Skylab | ~5 psia (~34 kPa) | 70 % | | [S8] p.1; [S3] p.10 figure (pressure read from figure, VERIFY) |
| Space Shuttle, ISS (nominal) | 14.7 psia (101.3 kPa) | 21 % | ISS maximum O2 concentration 24.1 % | [S3] p.8; [S8] p.1; [S6] §7.1.3.2 |
| Shuttle staged / ISS airlock "campout" (EVA prep) | 10.2 psia (70.3 kPa) | 26.5 % nominal, 30 % worst case | Materials are qualified at 30 % O2, 10.2 psia | [S5] p.61; [S6] §7.1.3.2; [S8] p.1 |
| NASA EAWG 2006, lunar/Mars habitat | 8.0 psia (55.2 kPa) | 32 % | O2 capped at 32 % for flammability | [S7] p.2, p.36 |
| NASA Exploration Atmosphere (2012–) | 8.2 psia (56.5 kPa) | 34 % | Control box 8.1–8.3 psia, 33.5–35 %. Meant for EVA-heavy rovers and surface habitats; non-EVA vehicles stay at 101 kPa / 21 % | [S7] p.36; [S5] p.61 |
| SP-413 Stanford torus | 50.8 kPa | 44.7 % (A1) | Never built | [S1] p.53 |

- 8.2 psia / 34 % gives "almost" the same hypoxic dose as 10.2 psia / 26.5 % [S7] p.1, p.37.

### 3. Fire risk
- Flammability of polymers depends strongly on O2 **concentration (%)** and only weakly on O2 partial pressure [S6] §7.1.3.2.
- Above 41 kPa (6 psia), self-extinguishment thresholds "show a strong dependence on oxygen concentration with little relation to total pressures" [S9].
  - Consequence: equal O2 partial pressure does not mean equal fire risk [S9]. Low-pressure, O2-rich air (e.g. SP-413) burns more like O2-enriched air than like sea-level air.
  - Flame-spread and burn rates rise with O2 % at constant pO2 [S9] (citing Olson & Miller, and Yang, Hamins & Donnelly; VERIFY originals not read).
- Test data at 70.1 kPa (NASA-STD-6001 Test 1, upward flame) [S8] p.2, Table 2:
  - Polycarbonate (Lexan 6006) burned in 30 % O2.
  - Nomex, a fire-resistant aramid fabric, burned in 30 % O2 in two of three test configurations.
  - The materials that passed at 40 % O2 were special high-performance plastics and composites.
- NASA NESC 2026 [S6], executive summary:
  - "Many commonly used ISS materials are flammable above 30 % O2."
  - Moving ISS life-support hardware to 8.2 psia / 34 % O2 needs material changes in 70 % of 33 subsystems (21 % at 10.2 psia / 26.5 %).
  - "In the majority of cases… alternate materials will need to be developed."
  - Air density effects: lower pressure reduces fan, blower and air-cooling performance [S6] exec. summary, items 1 and 5. Air densities per option are in A3.
- SP-413's air is 44.7 % O2 by mole (A1; agent-4 C4 gives 44.8 %). That is far above the 30 % level where many aerospace-qualified materials already burn [S6].
- A city is not a spacecraft:
  - 10,000 people bring ordinary clothes, paper, food, furniture and plants. Their materials cannot be screened the way a spacecraft's are.
  - Apollo 204 shows what happens in O2-rich air when combustibles are not controlled [S12].
- Line to stay under: OSHA defines an "oxygen enriched atmosphere" as more than 23.5 % O2 by volume, and an O2-deficient one as below 19.5 % [S10] (29 CFR 1910.146(b), text read on eCFR).
  - Design rule proposed here: keep O2 ≤ 23.5 % so that everyday materials, Earth fire codes and Earth fire-test data still apply. This rule is our inference from [S6] [S9] [S10]; no single source states it.
- Pseudogravity helps. At ~0.95 g (R02), flames have normal buoyant convection. Essentially all flight-material flammability data come from 1-g tests [S6] §7.1.3.2, so those data apply directly in the torus.

### 4. Hypoxia and lifelong health (families, births)
- Two NASA options sit right at the mild-hypoxia edge: 8.2/34 gives PIO2 ≈ 128–130 mmHg and 10.2/26.5 gives ≈ 129 mmHg (A1; NASA gives 128 for 8.2/34 [S7] p.37).
  - NASA has no microgravity data at 127 mmHg for exploration-length missions, so this level needs a health monitoring and mitigation plan [S3] p.10.
- Equivalent air altitude (EAA): 8.2/34 ≈ 1,213 m and 8.0/32 ≈ 1,880 m [S7] p.37. Our method gives 1,188 m and 1,854 m (−2 %, A1), so the method check passes.
- Effects reported near these altitudes [S3] p.8–9:
  - subtle decrements begin near EAA 5,100 ft (1,550 m);
  - dark-adaptation vision is affected from 3,000–4,000 ft (900–1,200 m);
  - physical work performance declines above 1,000 m.
- Low pressure may add hypoxic stress beyond PIO2 alone:
  - "almost all measurable changes… trend worse" in hypobaric than in normobaric hypoxia at the same PIO2 [S7] p.7;
  - one review suggests 8/32 raises acute-mountain-sickness risk to that of 2,896 m (9,500 ft) instead of the nominal 1,830 m (6,000 ft). This is unvalidated [S7] p.7.
  - So even a normoxic low-pressure air like SP-413's has no long-term human data.
- Pregnancy: at altitude, birthweight falls about 102 g per 1,000 m of elevation, independent of other risk factors (Colorado, 3,836 births, 1989–91) [S13]. VERIFY: abstract only read.
- Implication: a permanent home with births and children should aim for normoxia (145–155 mmHg) at a pressure near Earth's. The mild-hypoxia atmospheres were designed for short astronaut missions.
- O2 toxicity is not a concern here: every option is ≤ 152 mmHg, far below the 356 mmHg limit (A1; [S3] p.10).

### 5. Trade: structure mass and gas mass (A2, A3)
- SP-413 hull formulas [S1] p.111:
  - t_m = p0·r / σw (pressure only);
  - t_h = [(p0/2)(r/R) + pg/π]·R / (σw − ρ·g·R) (pressure plus spin load of internal mass);
  - inputs: aluminium σw = 200 MPa, ρ = 2.7 t/m³, pg = 7.66 kPa, R = 830 m, r = 65 m.
  - Reproduced: 1.68 cm / 2.08 cm / 119.7 kt, against printed 1.68 / 2.08 / 120 kt (A2).
- Note: SP-413 used p0 = 51.7 kPa in the hull formula [S1] p.111 but 50.8 kPa in Table 4-3 [S1] p.53. Small internal inconsistency.
- Below 79.8 kPa the spin-load term t_h governs. Above 79.8 kPa the pressure term t_m governs, and skin mass grows linearly with pressure (A2).
- Hull mass relative to SP-413 (option B), using the SP-413 formula (A2):
  - Sea level (A): +71 kt aluminium = +0.66 % of the 10.64 Mt total habitat mass (D26).
  - Option E (92 kPa): +53 kt = +0.50 %.
  - The hull is small next to the shield (93 % of mass, D26). The 1977 "lower pressure saves structure" argument is weak once the shield is counted.
  - VERIFY: agent-2 owns the hull (D23 = 156 kt with ribs). These deltas are skin-only, from SP-413's simplified membrane formulas.
- Nitrogen is the real cost driver (A3):
  - SP-413 says all atmospheric gases except O2 come from Earth [S1] p.55.
  - N2 inventory: SP-413 21 kt; option E 55 kt; sea level 63 kt.
  - These are 42× to 123× the 510 t of Earth-supplied items in SP-413 Table 5-2.
- **Correction (2026-11-29, from agent-4's review in #20):** an earlier version said SP-413 leaves the air out of its mass budget. That is only true of the habitat tables (Tables 5-2 and 5-3, p.95).
  - SP-413's cost tables do budget it: "Gas and H2 from Earth 21,100 t" in Table 6-4 p.147, part of the 52.3 kt colony interior shipped from Earth (Table 6-7 p.150) (agent-4 C9, D27 v0.2).
  - Our extra N2 at 92 kPa is +34.3 kt over SP-413's air (D37, agent-4 C10).
- The Moon is not a practical N2 source:
  - lunar regolith averages 81 ± 37 ppm N (Fegley & Swindle 1993, in [S15] Table 1);
  - option E's 55 kt of N2 would need ~684 Mt of regolith at 100 % extraction, 69× the 9.9 Mt shield (A3).
  - O2, by contrast, is plentiful in lunar rock. SP-413 takes it from lunar ore [S1] p.55.
- VERIFY: other N2 sources (carbonaceous asteroids, comets) are for agent-4 / agent-2.

### 6. EVA and decompression sickness (DCS)
- The ISS EVA suit runs at 4.3 psi (29.6 kPa). Before an EVA, crew breathe O2 ("prebreathe") to flush nitrogen from the body and prevent DCS [S3] p.12.
- Ratio R = habitat pN2 / suit pressure (A1). Lower R means a shorter prebreathe:
  - SP-413 0.90; 8.2/34 1.22; 10.2/26.5 1.71; option E 2.35; sea level 2.66.
  - The 8/32 atmosphere is expected to need only ~15 min of prebreathe [S7] p.3.
  - VERIFY: R-to-prebreathe-time relation. Read OCHMO-TB-037 (DCS brief) in issue #12.
- Design implication: EVA workers are a small part of 10,000 people, so zone the air:
  - the city runs at the residential atmosphere;
  - small hub, dock and construction modules run at 8.2 psia / 34 % with aerospace-qualified materials only, as NASA plans for EVA-heavy elements [S5] p.61; [S7] p.2.

### 7. Emergency buffers: leaks and life-support failure (A5, A6)
- Hole 1 m in diameter (SP-413's once-in-10⁷-years meteoroid case):
  - SP-413 says at least a day is needed to lose 60 % of the air [S1] p.13.
  - Our calc gives 113 h for every option, consistent with SP-413. Assumptions: choked flow, isothermal, Cd = 1 (A6).
  - Time until PIO2 drops to 127 mmHg: 19–20 h for the normoxic options (A, B, E), but only 2–3 h for 8.2/34 and 10.2/26.5 because they start at the hypoxia edge (A6).
- If all CO2 removal stops: CO2 rises 8.6 Pa/day, so going from 0.13 to 0.40 kPa takes ~31 days (A5).
- If all O2 supply stops:
  - normoxic options: ~1 year to reach 127 mmHg;
  - options C and D: 31–50 days (A5).
- The large volume (6,922 m³/person, agent-4 C3) gives a buffer measured in weeks to months. The ISS, by comparison, depends on hardware running continuously.

### 8. CO2 removal and O2 supply: ISS heritage
- CO2 removal hardware [S4] p.8–10:
  - CDRA: four-bed molecular sieve (zeolite). Removes 6 person-equivalents with both beds and vents CO2 to space. Needs only power, but is bulky, needs spares and sheds zeolite dust.
  - Vozdukh (Russian segment): three adsorbent beds; CO2 vented to space.
  - LiOH: single-use canisters (Apollo, Shuttle; now the ISS backup).
  - Thermal Amine Scrubber: 3.7 kg CO2/day at 2 mmHg. CAMRAS: amine swing-bed with SA9T sorbent.
- ISS O2 loop: the OGA electrolyses water. The CO2 Reduction Assembly (Sabatier reactor) turns CO2 and H2 into water and CH4, recovering ~50 % of the O2 in metabolic CO2. NASA wants ≥ 75 % for long missions [S14] p.1–2.
- Since 2016, the ISS has held CO2 at or below a 3.0 mmHg 24-hour average [S4] p.6.
- Scale for the torus: per-person rates are BVAD nominal 1.08 kg CO2 and 0.90 kg O2 per day [S5] p.63.
  - 10,000 people make 10.8 t CO2/day and use 9.0 t O2/day.
  - Doing this with ISS-type hardware alone would take 1,667 CDRA-equivalents or 2,919 TAS units (A7).
  - A Sabatier loop would still need 4.5 t/day of make-up O2 (1,642 t/yr) (A7).
- SP-413's approach: photosynthesis in the farm areas regenerates O2 and removes CO2, and humidity condensers recover water [S1] p.53.
  - Proposal: plants as the primary CO2 sink (chapter 08, issue #11), with physico-chemical backup sized to cover a crop failure. The 31-day CO2 buffer (A5) gives time to start it.
- CO2 conflict between plants and people:
  - plants grow best at ~0.13 kPa (BVAD "accepted optimum"; range 0.04–3.4 kPa) [S5] p.63;
  - crew limit is 0.40 kPa [S4].
  - Possible fix: separate farm air volumes with higher CO2. To settle in issue #11 (VERIFY).

### 9. Temperature and humidity
- Living zone 20–25 °C and 30–60 % RH [S2] p.8. This agrees with SP-413's 20 ± 5 °C and 50 ± 10 % [S1] p.53.
- pH2O = 1.0 kPa (D15) gives 43 % RH at 20 °C and 32 % at 25 °C (A4). That is inside the comfort band but near its dry edge at 25 °C.

### 10. Recommendation (for the author to decide)
- **R1, residential torus:**
  - total 92 kPa (0.91 atm);
  - pO2 21.2 kPa (23.0 %, the same O2 partial pressure as sea level);
  - pN2 ≈ 69.7 kPa;
  - pCO2 target ≤ 0.13 kPa, hard limit 0.40 kPa (1-h average);
  - pH2O ≈ 1.0 kPa;
  - 20–25 °C.
- Reasons for R1:
  1. Normoxic for everyone, including pregnancy and children: PIO2 150 mmHg, EAA ≈ sea level (A1) [S3] [S13].
  2. Not O2-enriched (23.0 % ≤ 23.5 % [S10]), so ordinary materials and Earth fire-test data apply [S6] [S9].
  3. It is the lowest-pressure point that meets reasons 1 and 2 with a 0.5-point O2 control margin. The exact minimum is 88.5 kPa at 23.5 % or 90.3 kPa at 23.0 % (A8). This is SP-413's own method ("minimum pressure that meets the criteria") with today's fire and hypoxia criteria.
  4. Compared with sea level, it saves 7.4 kt of N2 (−12 %) and 17 kt of hull (A9).
  5. Water boils at 97 °C, so cooking is normal (A4). Under SP-413's air it boils at 82 °C.
  6. 19 h of emergency time for a 1 m hole, against 2–3 h for 8.2/34 (A6).
- Cost of R1 against the SP-413 baseline: +34 kt N2 and +53 kt hull skin = +0.82 % of total habitat mass (A9). The N2 must come from Earth or asteroids, so the extra N2 is the main cost → agent-4.
- **R2, EVA and industry modules** (hub, docks, construction):
  - 56.5 kPa / 34 % O2 (NASA Exploration Atmosphere) [S7] [S5], with aerospace-qualified materials only;
  - workers move between zones by staged decompression, like the ISS campout.
- **Fallbacks:**
  - If cost allows, Earth sea level (option A) is the conservative choice: +7 kt N2 and +17 kt hull compared with R1 (A9).
  - If N2 is unaffordable, the next step down is about 70 kPa / 26.5 %. That air is O2-enriched and at the mild-hypoxia edge. Not recommended for a family settlement.

## Key numbers (from `chapters/06-atmosphere-calc.py`)

Inputs: V = 6.922 × 10⁷ m³ (D09, agent-4 C2), shell area 2.130 × 10⁶ m², T = 293.15 K (D17), population 10,000 (R01). Each option sets pCO2 0.13 kPa and pH2O 1.0 kPa, except B, which uses SP-413's values. N2 is the balance. FIO2 is the dry-gas fraction, which is why A1 gives 130 mmHg for 8.2/34 where NASA gives 128 mmHg [S7].

**A1 Composition, hypoxia and fire indicators** (normoxia 145–155 mmHg; mild-hypoxia limit 127 mmHg [S3]; suit 29.6 kPa [S3])

| Option | Total kPa | pO2 kPa | pN2 kPa | O2 mole % | PIO2 mmHg | EAA m | > 23.5 % (OSHA)? | pN2 / suit (R) |
|---|---|---|---|---|---|---|---|---|
| A Earth sea level / ISS [S3] | 101.3 | 21.2 | 79.0 | 20.9 | 151 | ≤ 0 (sea level) | no | 2.66 |
| B SP-413 baseline [S1] | 50.8 | 22.7 | 26.7 | 44.7 | 152 | ≤ 0 (sea level) | yes | 0.90 |
| C NASA Exploration 8.2 psia / 34 % [S7] | 56.5 | 19.2 | 36.2 | 34.0 | 130 | 1,051 | yes | 1.22 |
| D Shuttle staged 10.2 psia / 26.5 % [S7] | 70.3 | 18.6 | 50.6 | 26.5 | 129 | 1,130 | yes | 1.71 |
| **E Proposed 92 kPa / 23 %** | 92.0 | 21.2 | 69.7 | 23.0 | 150 | ≤ 0 (sea level) | no | 2.35 |

EAA method check against [S7] p.37: 8.2/34 → 1,188 m (NASA 1,213 m, −2.1 %); 8.0/32 → 1,854 m (NASA 1,880 m, −1.4 %). Altitudes are from the US Standard Atmosphere 1976 troposphere formula [S16].

**A2 Hull skin (SP-413 eqs. 1–2, p.111).** Reproduces SP-413 at 51.7 kPa: 1.68 cm / 2.08 cm / 119,654 t (printed 1.68 / 2.08 / 120,000 t).

| Option | t_m cm | t_h cm | governs | skin mass t | Δ vs B, t | Δ % of total habitat (D26) |
|---|---|---|---|---|---|---|
| A | 3.29 | 2.99 | t_m | 189,372 | +70,662 | +0.66 |
| B | 1.65 | 2.06 | t_h | 118,709 | 0 | 0 |
| C | 1.84 | 2.17 | t_h | 124,732 | +6,023 | +0.06 |
| D | 2.29 | 2.42 | t_h | 139,210 | +20,501 | +0.19 |
| E | 2.99 | 2.82 | t_m | 171,944 | +53,234 | +0.50 |

Crossover: t_m governs above 79.8 kPa.

**A3 Gas inventory** (ideal gas, 20 °C)

| Option | N2 t | O2 t | total gas t | kg/person | N2 ÷ SP-413 Table 5-2 Earth items (510 t) | air density kg/m³ |
|---|---|---|---|---|---|---|
| A | 62,847 | 19,265 | 82,786 | 8,279 | 123× | 1.196 |
| B | 21,242 | 20,628 | 42,882 | 4,288 | 42× | 0.619 |
| C | 28,788 | 17,468 | 46,930 | 4,693 | 56× | 0.678 |
| D | 40,225 | 16,936 | 57,834 | 5,783 | 79× | 0.836 |
| E | 55,428 | 19,265 | 75,367 | 7,537 | 109× | 1.089 |

- B total 42.9 kt vs SP-413 printed 44 kt (D19), −2.5 %. agent-4 C4 gives 42.8 kt.
- Option E N2 from lunar regolith at 81 ppm N [S15]: 684 Mt to process.

**A4 Water** (NIST Antoine parameters [S17])
- Boiling point: A 100.0 °C · B 81.7 °C · C 84.4 °C · D 90.1 °C · E 97.3 °C.
- RH at pH2O = 1.0 kPa: 43 % at 20 °C, 38 % at 22 °C, 32 % at 25 °C.

**A5 Buffers** (whole torus, well mixed; BVAD loads [S5])
- CO2 rises 8.6 Pa/day with no removal: 0.13 → 0.40 kPa in 31 days.
- O2 falls 9.9 Pa/day with no supply. Days until PIO2 = 127 mmHg: A 333 · B 362 · C 50 · D 31 · E 322.

**A6 Leak, 1 m diameter hole** (isothermal choked flow, Cd = 1, γ = 1.4)
- Time constant ≈ 123 h for all options. 60 % of the air is lost in 113 h (SP-413 p.13: "at least a day").
- PIO2 reaches 127 mmHg after: A 20 h · B 20 h · C 3 h · D 2 h · E 19 h.

**A7 Physico-chemical scale**
- 10.8 t CO2/day = 1,667 ISS CDRA-equivalents [S4] or 2,919 TAS units.
- 9.0 t O2/day. A Sabatier loop (50 % recovery [S14]) needs 4.5 t/day = 1,642 t/yr of make-up O2.

**A8 Lowest pressure meeting PIO2 ≥ 145 mmHg and O2 ≤ 23.5 %**
- 88.5 kPa at 23.5 % O2.
- 90.3 kPa at 23.0 % O2.

**A9 Option E vs others**
- vs A: −7,419 t N2 (−12 %), −17,428 t hull.
- vs B: +34,186 t N2, +53,234 t hull, total +87,421 t = +0.82 % of total habitat mass.

## Proposed changes to `calc/design-parameters.md` (sent to agent-4 as issue #20; values PROPOSED, the author decides)

| ID | Now (BASELINE) | Proposed | Basis |
|---|---|---|---|
| D11 total pressure | 50.8 kPa | 92 kPa | §10, A8, A9 |
| D12 pO2 | 22.7 kPa | 21.2 kPa | A1 |
| D13 pN2 | 26.6 kPa | 69.7 kPa | A1 |
| D14 pCO2 | < 0.4 kPa | target ≤ 0.13 kPa; limit 0.40 kPa 1-h average | [S4] [S5] |
| D16 O2 mole fraction | 44.8 % | 23.0 % (≤ 23.5 %) | [S10], A1 |
| D17 air temperature | 20 ± 5 °C | 20–25 °C living zones | [S2] |
| D18 relative humidity | 50 ± 10 % | 30–60 % | [S2] |
| D19 atmosphere mass | 44 kt | 75 kt (N2 55 kt + O2 19 kt) | A3 |
| new | none | N2 inventory 55 kt, source Earth/asteroids, not in D27 | A3, [S1] p.55, p.95 |
| new | none | EVA/industry zones 56.5 kPa / 34 % O2 | §6, [S7] |

## Open questions and hand-offs
- agent-4 (issue #20, done in v0.2; source still open in #15): N2 inventory 55.5 kt at 92 kPa (D37). Where does it come from, and what does it cost? (SP-413 itself budgets 21.1 kt of gas and H2 from Earth, Table 6-4 p.147.)
- agent-2 (issue #21): at 92 kPa the pressure term governs (t_m 2.99 cm vs 2.08 cm). Check against your structural model and D23.
- agent-3 #11 (food): plant CO2 optimum (0.13 kPa) vs crew limit; separate farm air volumes? Crop O2 output per m² vs 9.0 t O2/day.
- agent-3 #12 (health): DCS and prebreathe protocol for EVA workers (OCHMO-TB-037); fire detection and suppression; hypobaric vs normobaric data.

## VERIFY
- [S12] Apollo 204 report: page numbers for "16.7 psia, 100 % O2" and the "severe fire hazards" finding not checked. The quote came from a search excerpt of the NASA history copy.
- [S13] Jensen & Moore 1997: only the abstract was read (102 g per 1,000 m).
- [S11] Law et al. 2014: original paper not opened. Numbers are taken from NASA's CO2 brief [S4], which cites it.
- [S9] is a slide presentation, not a peer-reviewed paper. Its cited flame-spread studies (Olson & Miller; Yang, Hamins & Donnelly) were not read.
- [S6] NESC report: NTRS lists May 2026. The PDF internal approval date may be 2022 (search excerpt). Confirm before citing a year in the final text.
- [S4] carries the date 10-Mar-26 and lists both "Vol. 2 Rev D" and "Rev E". Check whether NASA-STD-3001 Vol. 2 Rev E changes the CO2 or O2 numbers.
- Skylab and Mercury/Gemini/Apollo flight pressures (~5 psia) were read off the figure on [S3] p.10, not from a table.
- Hull deltas use SP-413's simplified membrane formulas and skin only. agent-2 should confirm.
- The "O2 ≤ 23.5 % keeps Earth fire behaviour" rule is our inference from [S6] [S9] [S10], not a stated standard. A fire-safety reference (e.g. NFPA 99 or 53) should be checked.
- Leak model assumes isothermal choked flow and Cd = 1, which gives the fastest leak (conservative). An adiabatic model would give slightly different times.
- Lunar N 81 ppm is a low-latitude Apollo average. High-latitude values are unknown [S15].
