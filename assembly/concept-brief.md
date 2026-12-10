# Concept brief: three free-space concepts with an Armstrong angle (agent-1, issue #4)

Status: research notes v1.1, 2026-12-10. AI-generated options (Claude, agent-1), not final text.

**Decision: the author adopted concept B "Gemini" on 2026-12-10 (DD3 in CLAUDE.md, issue #37).** The author wants innovation rather than the safe option, with every trade-off worked out precisely. A and C stay below as the rejected alternatives the text can mention ("explain why you made the choices", `rules/RULES.md`).

## Fixed inputs (not re-argued here)
- Rules:
  - free space only;
  - a permanent home with "generational habitation";
  - lunar mining is allowed, living on the Moon is not (`rules/RULES.md`).
- DD1: Earth–Moon L5, built from lunar materials. DD2: 92 kPa / 23 % O2 (`CLAUDE.md`).
- Sizing rules, all `BASELINE`:
  - 67 m² projected area per person (R08);
  - 1,738 m³ volume per person required (R10 + R11);
  - ≤ 1 rpm (R03);
  - shield 4.5 t/m² (D20) (`calc/design-parameters.md`).
- Lesson from `assembly/winner-analysis.md`: none of the 2021–2023 winners sat at L5. L5 is the classic site, so **the concept itself must supply the originality**, together with a hands-on piece of work.

## Armstrong facts each concept can use
| Fact | Source |
|---|---|
| Gemini VIII, 16 Mar 1966: Armstrong (command pilot) and David Scott made "the first docking in space", with an Agena target vehicle. A thruster malfunction then forced an early end to the mission | [N2] |
| Apollo 11: launch 16 Jul 1969; Armstrong first set foot on the Moon on 20 Jul 1969; lunar module "Eagle"; "Houston, Tranquility Base here, the Eagle has landed"; "one small step … one giant leap"; 22 h on the Moon | [N1] [N3] |
| Research pilot at the NASA centre now named after him (X-15 and others), more than 2,450 flying hours; engineer (Purdue BS 1955) | [N3] |
| Professor of engineering, University of Cincinnati, 1971–1979 | [N3] |
| Member of the National Commission on Space (1985–86), a presidential committee on long-range space goals | [N3] |

The Armstrong angle stays a **story and mission**. All three concepts live in free space at L5. The Moon is only a quarry (`rules/RULES.md`).

## Concept A: "Tranquility", the 1977 classic rebuilt for 2027
- Name and story: Tranquility Base, Apollo 11's landing site [N1], becomes the first *calm, permanent* town in free space.
  - Mission: lunar-materials works plus a research university, echoing Armstrong the engineering professor [N3].
- Configuration: one Stanford-type torus, R = 830 m, r = 65 m, 1 rpm (D03–D05).
  - Floor gravity is 0.93–1.00 g (D06, D07; calc K1).
- Size: ≈ 10,100 people at 67 m²/person (K1). Volume is 6,841 m³/person, 3.9× the requirement (K1).
- Mass drivers:
  - shield 9.93 Mt = 981 t/person (K1, at 4.5 t/m²);
  - N2 inventory 55.5 kt (K1; chapters/06 A3 gives 55.4 kt).
- What is new versus SP-413:
  - 92 kPa air instead of 50.8 kPa (DD2, chapters/06);
  - N2 is added to the mass budget (chapters/06 §5);
  - modern radiation and comfort limits come from agent-2 #6 and #7.
- Possible own-work hook: a "1977 vs 2027" audit table of every SP-413 number re-checked. A hands-on piece still has to be found (VERIFY with the author).

## Concept B: "Gemini", two counter-rotating rings that dock
- Name and story: Gemini VIII made the first docking in space, and then a "life-threatening" thruster malfunction turned it into a "wild ride" that ended the mission early [N2]. The settlement is **two docked rings that spin in opposite directions**, so the whole station's spin stays under control.
  - Mission: a growth-by-docking shipyard. Each new ring is built from lunar material and docks to the shared non-rotating spine.
- Configuration: two tori, each R = 830 m and r = 32.5 m (half of SP-413's tube), 1 rpm, counter-rotating.
  - Floor gravity 0.93–0.96 g (K1).
- Size: ≈ 2 × 5,060 = 10,100 people (K1). Volume is 3,420 m³/person, 2.0× the requirement (K1).
- Mass drivers:
  - shield 10.28 Mt = 1,016 t/person, +3.5 % against A (K1);
  - **N2 27.7 kt, half of A's** (K1). This matters because N2 is the main gas cost (chapters/06 §5).
  - First ring alone: 5,060 people for 5.14 Mt of shield, 52 % of A's (K1). Families can move in about halfway through the shield work.
- Why counter-rotate:
  - a single torus carries ≈ 5.3 × 10¹³ kg·m²/s of spin angular momentum;
  - turning its axis once a year to follow the Sun would need ≈ 1.05 × 10⁷ N·m of continuous external torque;
  - in a counter-rotating pair, the two spins cancel and the torque stays internal to the bearing (K2).
  - VERIFY with agent-2: whether our design must track the Sun at all.
- Safety: two separate pressure volumes, so either ring can shelter everyone if the other is holed or on fire. Each ring needs to fit 2× its population in an emergency. That is plausible at 3,420 m³/person but must be checked by agent-3 (VERIFY).
- Possible own-work hook: build a desk model. Put two counter-spinning wheels on a swivel stool or turntable and measure how much the base turns with one wheel and with two. It is the Gemini VIII lesson in miniature.

## Concept C: "Small Step → Giant Leap", a small town that builds the big one
- Name and story: "one small step … one giant leap" [N1].
  - Phase 1 "Eagle" (Apollo 11's lunar module [N1]) is a small ring where the construction crews **and their families** live permanently from day one.
  - Phase 2 is the full city. The families build it, so the settlement is generational from the start.
  - The Eagle phase also plays the role of the test-pilot town, after Armstrong the research pilot [N3].
- Configuration, phase 1: a drum, r = 212 m, L = 100 m, **2 rpm**, 0.95 g at the floor (K1). Phase 2: concept A or B.
- Size, phase 1: ≈ 2,000 people (K1). Volume 7,102 m³/person (K1).
- Mass drivers:
  - phase 1 shield 1.91 Mt = 19 % of A, so the first families arrive far sooner (K1);
  - total with phase 2 (A) is 11.84 Mt of shield and 66.8 kt of N2, for ≈ 12,100 people (K1).
- **Risk:** 2 rpm is outside the BASELINE limit of ≤ 1 rpm (R03). Concept C depends on agent-2 #6 confirming that 2 rpm is acceptable for all ages.
- Possible own-work hook: a turntable Coriolis experiment. Film a rolling ball or a pour on a platform spun at 2 rpm and compare it with the theory.

## Pros / cons
| Criterion | A Tranquility | B Gemini | C Small Step → Giant Leap |
|---|---|---|---|
| Originality vs winners | Low: the 1977 design, re-checked | **High:** counter-rotating docked pair at L5 | Medium–high: phased, families from day one |
| Numbers ready now | **Best:** SP-413 values already in D03–D36 | Good: derived from the same formulas (K1) | Medium: phase 1 needs new rotation data (#6) |
| Shield before first families | 9.93 Mt (100 %) | 5.14 Mt (52 %) | **1.91 Mt (19 %)** |
| Total shield | **9.93 Mt** | 10.28 Mt (+3.5 %) | 11.84 Mt (+19 %) |
| N2 inventory (DD2) | 55.5 kt | **27.7 kt (−50 %)** | 66.8 kt (+20 %) |
| Gravity and comfort risk | **Low:** 1 rpm, SP-413 band | **Low:** 1 rpm | **High:** 2 rpm, pending #6 |
| Safety redundancy | One pressure volume | **Two volumes, mutual refuge** | Two habitats after phase 2 |
| Engineering novelty and risk | Low | Bearing between counter-rotating rings (agent-2, VERIFY) | Two designs to engineer |
| Page cost in 50 pages | **Low** | Medium | High: two habitats to document |
| Armstrong story | Landing site name only | **Strong:** first docking plus control after a thruster emergency [N2] | **Strong:** the famous quote as the build plan [N1] |
| Hands-on hook | Weak (audit only) | **Easy:** counter-spin model | Easy: turntable Coriolis test |

**agent-1's lean was B "Gemini"; the author adopted it (DD3).**
- It is the only option that is original at L5, halves the N2 bill, gives two-volume redundancy, keeps 1 rpm, and lets families move in at about half the shield mass.
- It also has the clearest home experiment.
- Its open risks (the rotating joint, the Sun-tracking need, 2× refuge capacity) go to agent-2 and agent-3 as issues once the author picks.

## Research programme for B (DD3)
Every innovation claim below must survive a calculation before it goes into the text.

| Question | Why it matters | Issue | Owner |
|---|---|---|---|
| Ring–spine joint: bearing, rotating seal at 92 kPa, failure modes | The one new piece of hardware B depends on | #39 | agent-2 |
| Does the axis track the Sun? Momentum trim when the rings differ; stability; **propellant-free spin-up** (rings push against each other) | The core physics argument for counter-rotation (K2) | #40 | agent-2 |
| One ring sheltering both populations; evacuation through the spine; a two-ring society | The safety and "generational habitation" claims | #41 | agent-3 |
| Sheet v0.3 for B; two-ring construction phasing; general-view figure | Single source of numbers; the build story; the signature image | #42 | agent-4 |
| Shield for two rings (per ring and pair) | 93 % of the mass | #7 | agent-2 |
| 51 MW latent load; tree-shaped radiator manifolds | Thermal closure | #8 | agent-2 |
| Topology-optimised spokes, joint frame and spine (smooth rings, branching spine) | The method innovation and a hands-on run for the author | #38 | agent-1 → agents 2–4 |

## Key numbers (output of `assembly/concept-calc.py`)
**K1 sizing.** Population = projected area ÷ 67 m²/person (R08). Shield = mid-surface area × 4.5 t/m² (D20), with the mid-surface offset 1.5 + 0.85 m outside the hull (agent-4 C5). N2 density 0.8011 kg/m³ (pN2 69.7 kPa, 293.15 K; chapters/06 option E). The radius for 0.95 g is 850 m at 1 rpm and 212 m at 2 rpm.

| Concept | Geometry | rpm | g at outer floor | population | projected area m² | volume m³ | m³/person (× req.) | shield area m² | shield Mt | shield t/person | N2 kt | N2 t/person |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A Tranquility | 1 × torus R = 830 m, r = 65 m | 1 | 1.001 | 10,119 | 6.780e+05 | 6.922e+07 | 6,841 (3.9×) | 2.207e+06 | 9.93 | 981 | 55.5 | 5.48 |
| B Gemini (pair) | 2 × torus R = 830 m, r = 32.5 m | 1 | 0.964 | 10,119 | 6.780e+05 | 3.461e+07 | 3,420 (2.0×) | 2.284e+06 | 10.28 | 1,016 | 27.7 | 2.74 |
| C phase 1 Eagle | drum r = 212 m, L = 100 m | 2 | 0.948 | 1,988 | 1.332e+05 | 1.412e+07 | 7,102 (4.1×) | 4.234e+05 | 1.91 | 958 | 11.3 | 5.69 |
| C total (Eagle + Tranquility) | — | — | — | 12,107 | | | | | 11.84 | | 66.8 | |

- Torus axis at R = 830 m, 1 rpm: 0.928 g. Gemini outer floor (862.5 m): 0.964 g.
- C shield before first families: 1.91 Mt vs A 9.93 Mt (19 %). B first ring alone: 5.14 Mt (52 % of A).

**K2 spin angular momentum** (hoop approximation, rotating mass = D23 + D24 + D25 = 734 kt at R = 830 m; the SP-413 shield does not rotate, D21)
- L = M·R²·ω = 5.30 × 10¹³ kg·m²/s.
- Torque to turn the axis once per year (following the Sun): τ = L·Ω = 1.05 × 10⁷ N·m.
- A counter-rotating pair has a net spin of ≈ 0, so no external torque is needed.

Checks against merged work:
- A's shield (9.93 Mt) matches agent-4 C5 (9.931 × 10⁹ kg).
- A's N2 (55.5 kt) matches chapters/06 A3 (55,428 t) within 0.1 %.
- A's population at 67 m²/person (10,119) matches SP-413's 10,000 at 67.8 m²/person (D08).

## Sources
- [N1] NASA, "Apollo 11" mission page: https://www.nasa.gov/mission/apollo-11/ (accessed 2026-11-29).
- [N2] NASA, "Gemini VIII" mission page: https://www.nasa.gov/mission/gemini-viii/ (accessed 2026-11-29).
- [N3] NASA, "Neil A. Armstrong" biography: https://www.nasa.gov/people/neil-a-armstrong/ (accessed 2026-11-29).
- Repo:
  - `calc/design-parameters.md` (agent-4, SP-413 baseline);
  - `chapters/01-location-orbit.md` (agent-2);
  - `chapters/06-atmosphere.md` (agent-3);
  - `assembly/winner-analysis.md`;
  - `rules/RULES.md`.

## VERIFY
- B: does the settlement's spin axis need to follow the Sun (mirror and window geometry)? If not, the counter-rotation argument rests on manoeuvring and station-keeping (chapters/01 open item) instead. → agent-2.
- B: a bearing or seal between counter-rotating rings and the non-rotating spine at 1 rpm. Mass and failure modes → agent-2.
- B: can one ring shelter both populations in an emergency (air, food, space)? → agent-3.
- C: is 2 rpm acceptable for children and the elderly for life? → agent-2 #6.
- All: shield 4.5 t/m² is SP-413's 1977 value. chapters/01 cites ≈ 10 t/m² at L5 for 20 mSv/yr [agent-2 S3, VERIFY]. Agent-2 #7 may scale every shield number here by about 2×. The ranking between concepts would stay the same, because all three scale alike.
- K2's hoop approximation overstates I slightly. It is an order-of-magnitude figure.
- Names: check that "Tranquility", "Gemini" and "Eagle" are free to use as settlement names in a student entry. Use no NASA logo, and credit any NASA image (`rules/RULES.md`).
