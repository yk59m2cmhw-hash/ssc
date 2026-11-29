# 01-location-orbit

Status: research notes v1.1 (issue #5, agent-2). Location DECIDED by author 2026-11-29: EML5 with lunar material. Bullet notes for the author, not final text.
Sources: `[S#]` = `sources/agent-2.md`. Calculations: `[C#]` = section "Calculations" below (agent-2 may not edit `calc/`; agent-4 may mirror them there).

## Research notes (cited bullets)

### Contest constraint
- Settlement must be in free space (orbit / Lagrange point); lunar or asteroid mining is allowed, living on a surface is not (`rules/RULES.md`). Every candidate below is an orbit, so all of them are rule-compliant.

### Candidates compared
- LEO 51.6° (~400 km, ISS-like orbit).
- ELEO: equatorial LEO at or below ~500 km (Globus proposal) [S3][S4].
- EML1 / EML2 halo: halo orbits about the Earth-Moon collinear points [S2].
- NRHO: near-rectilinear halo orbit, 9:2 lunar-synodic resonance (Gateway baseline) [S17].
- DRO: distant retrograde orbit, ~70,000 km about the Moon (Artemis I flew one) [S2][S12].
- EML4 / EML5: Earth-Moon triangular points, 60° ahead of or behind the Moon on its orbit (SP-413 chose L5) [S1].
- SEL1 / SEL2: Sun-Earth collinear points, ~1.5 million km from Earth [S13].
- Mars orbit: low circular orbit or a high ellipse.

### Δv from Earth (all values from a 400 km LEO; Earth surface to LEO is common to all, ~10 km/s per [S4])
- TLI-type burn from 400 km LEO to lunar distance: 3.08 km/s [C2].
- NRHO: about 0.43 km/s one-way after TLI. Figure 2 of [S2] shows four burns (178, 190, 221.5 and 250.5 m/s) that total 840 m/s for the round trip. Total ≈ 3.5 km/s from LEO [C2].
- EML2 halo: round trip 637–811 m/s after TLI (31-day and 18-day missions) [S2 Table 2]. One-way is roughly half of that (0.32–0.41 km/s), so ≈ 3.4–3.5 km/s from LEO.
- DRO: round trip 841–957 m/s after TLI (26-day and 21-day missions) [S2 Table 2]. One-way ≈ 0.42–0.48 km/s, so ≈ 3.5–3.6 km/s from LEO.
- EML4/L5, two-body Hohmann to the Moon's orbit with no lunar flyby: 3.08 + 0.83 = 3.91 km/s [C2].
  - Cross-check: a US patent gives ≈ 823 m/s for "Hohmann transfer for rendezvous with L5", against our 829 m/s second burn. It claims a weak-stability-boundary (ballistic capture) route costs only ≈ 75 m/s after the lunar flyby [S18].
- SEL1/L2: 3.15 km/s burn to a 1.5 million km apogee [C3], plus a small insertion (JWST's final insertion burn was 1.6 m/s) [S13].
- Mars: TMI 3.57 km/s, then capture of 0.90 km/s (high 1-sol-type ellipse) or 2.08 km/s (400 km circular). Total 4.47–5.65 km/s, with no aerocapture [C4].
- ELEO needs an equatorial launch site, or an expensive plane change in LEO:
  - from 28.5° inclination: 3.78 km/s [C11];
  - from 5.2° (Kourou): 0.70 km/s [C11].

### Δv from the Moon (access to lunar materials for shielding and structure)
- Lunar surface ↔ LLO: "around 4000 m/s or 2000 m/s each way" [S2]. The ideal no-loss value is 1.73 km/s [C9].
- LLO → staging orbit, one-way [S2 Table 3]:
  - NRHO: 730 m/s (polar LLO) or 898 m/s (equatorial LLO), 0.5 d;
  - EML2: 750–800 m/s, 3 d;
  - DRO: 830 m/s, 4 d.
- Surface → staging orbit totals: NRHO ≈ 2.73 km/s, EML2 ≈ 2.75–2.80 km/s, DRO ≈ 2.83 km/s (Table 3 values + 2.0 km/s ascent).
- Surface → EML4/L5: ≈ 2.3 km/s ideal [S4]. Lunar escape speed is 2.38 km/s [S8][C8].
  - SP-413 mass driver: launches packets from the near side to a catcher at EML2, then moves them on to L5. L2 is about 1/7 of the distance of L5, so the catcher can be smaller or the driver less accurate [S1].
- Energy per kg: Earth-escape / Moon-escape speed² ≈ 22 [C8]. Globus's (10 / 2.3)² ≈ 19 [S4][C8]. This is the main reason to build from lunar material.
- Surface → LEO: ≈ 2.0 + 0.82 km/s with aerobraking at Earth (needs a heat shield), or ≈ 5.9 km/s fully propulsive [C9]. LEO and ELEO are the worst sites for using lunar material.

### Sunlight, eclipses, thermal
- Solar constant at 1 AU: 1360.8 ± 0.5 W/m² [S7]. This applies to all Earth/Moon sites.
- Mars: 586 W/m², 43 % of Earth's [C7][S8].
- LEO at β = 0: eclipse for 39 % of each orbit [C5]:
  - 400 km: 36.1 min of 92.6 min;
  - 500 km: 35.8 min of 94.6 min.
  - ELEO has an eclipse on every orbit, because β is never more than the Sun's declination (23.4°).
- SP-413 rejected orbits near Earth or the Moon "because of the frequency and duration of solar eclipses" and chose L5 [S1]. VERIFY: read the exact wording in the full text.
- EML2 halo and NRHO: "no lunar eclipses occur and very infrequent Earth shadowing is present" [S2].
- NRHO 15-year baseline: only two partial Earth eclipses [S17 VERIFY].
- DRO: [S2] gives no eclipse data. Our estimate: a lunar-shadow crossing of ≤ ~2.7 h, only in eclipse seasons [C10] (VERIFY).
- Thermal: NRHO, EML2 and DRO have "little to no thermal sizing impact". For a 5,000 W heat load, radiator area is 21.4 m² in NRHO and 18.0 m² in DRO [S2 Table 5]. LLO radiators are "insufficient" [S2 Table 6].

### Radiation environment (input for chapter 04, issue #7)
- ISS (51.6°): effective dose ≈ 0.4 mSv/d ≈ 146 mSv/yr [S10].
  - The DOSIS passive detectors read 195–360 µGy/d absorbed dose over 2010–2012, varying with the solar cycle and ISS altitude [S11].
- ELEO below ~500 km: "likely to meet" a 20 mSv/yr general-population limit "with little or no dedicated radiation shielding" [S3 VERIFY].
  - The same paper sets 6.6 mGy/yr for pregnant women [S3 VERIFY].
  - It claims settlement mass falls by 95 % or more [S3 VERIFY].
- Cislunar staging orbits were chosen to be "far enough away from Earth to purport a deep space equivalent environment" [S2]. In other words, they get full GCR plus solar particle events.
- Deep-space GCR inside the MSL cruise stage: ≈ 1.8 mSv/d ≈ 660 mSv/yr [S6].
  - The 253-day cruise totals point to 0.66 ± 0.12 Sv for the shortest Mars round trip [S5].
  - Solar particles gave ~5 % of the cruise dose [S6].
- Shielding needed in free space (L5): ≈ 10 t/m² of lunar regolith to reach 20 mSv/yr (OLTARIS) [S3 VERIFY].
  - Per [S3], the 1970s studies assumed ~5 t/m² for a 5 mSv/yr limit [S3 VERIFY].
- The same free-space environment applies to EML1/2, NRHO, DRO, EML4/5 and SEL1/2. Mars orbit sees the same interplanetary GCR level that MSL measured on its way to Mars [S5][S6].

### Debris and collision hazard
- ESA 2025: about 40,000 tracked objects, about 11,000 of them active payloads [S9].
  - MASTER-8 model: about 54,000 objects > 10 cm and > 1.2 million > 1 cm [S9].
  - Near ~550 km, debris is about as numerous as active satellites [S9].
  - A 2026 edition exists and reports LEO object counts rising sharply [S20 VERIFY].
- LEO and ELEO at ≤ 500–600 km sit inside the densest debris band [S9].
  - A large settlement cannot dodge 1–10 cm untracked debris. VERIFY: the impact flux on a 10⁵–10⁶ m² hull needs a MASTER run (open item).
- Cislunar sites, Sun-Earth L-points and Mars orbit have no comparable artificial debris population. VERIFY: no quantitative source yet; micrometeoroids apply everywhere.

### Station-keeping and stability
- DRO: multi-year stable, 0 corrective manoeuvres [S2 Table 6].
- NRHO: < 10 m/s/yr [S2 Table 6]. A 161-day simulation gave 1.16 m/s, which scales to 2.6 m/s/yr [S2 Fig. 8].
- EML2 halo: < 10 m/s/yr. The ARTEMIS probes held a quasi-halo for < 5 m/s; libration-point orbits generally need 5–50 m/s depending on size [S2].
- LLO: 50–100 m/s/yr. Elliptical lunar orbit: ~300 m/s/yr [S2].
- EML4/L5:
  - Once solar gravity is included, the exact points are no longer stable [S16 VERIFY].
  - Test particles near them survive more than 10⁹ yr without planets, but planetary perturbations destabilise them within millions of years [S15].
  - Large stable orbits around the points exist only for some starting epochs [S15 VERIFY].
  - The settlement should therefore fly a chosen orbit about L5 with some active station-keeping. Magnitude: VERIFY (open item).
- LEO/ELEO: drag needs continuous reboost. [S4] says drag "is still somewhat significant" at ~500 km (VERIFY). It scales with hull area/mass and the solar cycle (open item, issue #12 owner agent-4).
- SEL1/L2: unstable halo orbits that need periodic corrections. VERIFY: numbers.

### Resupply, transit time and communications
- LEO: transit of hours to ~2 days (VERIFY: cite an ISS cargo timeline). Light time < 0.01 s.
- Lunar-distance sites (EML1/2, NRHO, DRO, EML4/5):
  - Hohmann transfer time to lunar distance: 5.0 d [C2];
  - TLI → NRHO: 5.1 d; NRHO → entry interface: 5.0 d [S2 Fig. 2];
  - Artemis I: launch 16 Nov 2022, DRO insertion 25 Nov 2022 (9 d with a powered lunar flyby) [S12].
  - Light time: 1.28 s [C6].
- Earth line-of-sight:
  - EML2 halo and NRHO: continuous [S2];
  - DRO (zero out-of-plane amplitude): "blackouts lasting several hours once every period (about every 14 days)" [S2];
  - EML4/L5: Earth and Moon are 60° apart as seen from the point (equilateral triangle), so the Moon never blocks Earth (geometry).
- SEL2: JWST took 30 d (launch 25 Dec 2021, L2 insertion 24 Jan 2022) [S13]. Light time 5.0 s [C6].
- Mars:
  - DRA 5.0 crew transit ≈ 180 d each way; cargo ≈ 350 d [S14];
  - Hohmann transfer: 259 d [C4];
  - launch windows only every 779.9 d ≈ 25.6 months [C4];
  - light time 3.0–22.3 min one-way [C6] (distance range from [S8], VERIFY).

## Comparison table

Δv in km/s, from a 400 km LEO or from the lunar surface; ideal impulsive except where a source includes losses.

| Location | Δv from LEO | Δv from lunar surface | Transit from Earth | Sunlight / eclipses | Radiation (natural) | Debris | Station-keeping | Comms one-way |
|---|---|---|---|---|---|---|---|---|
| LEO 51.6° ~400 km | 0 | 2.8 (aerobrake) / 5.9 (propulsive) [C9] | hours–~2 d (VERIFY) | 1361 W/m²; 39 % of orbit in eclipse [S7][C5] | ≈ 0.4 mSv/d ≈ 146 mSv/yr [S10] | worst: ~40k tracked, 1.2 M > 1 cm [S9] | drag reboost, continuous (VERIFY) | < 0.01 s; ground passes |
| ELEO ≤ 500 km, ~0° | 0 from an equatorial site; +0.70 (5.2°) to +3.78 (28.5°) plane change [C11] | as LEO | as LEO | eclipse every orbit, ~36 min [C5] | ≤ 20 mSv/yr with little/no shield [S3 VERIFY] | same band as LEO [S9] | drag reboost [S4 VERIFY] | < 0.01 s |
| EML1/EML2 halo | ≈ 3.4–3.5 (EML2) [C2][S2]; EML1 VERIFY | ≈ 2.75–2.8 [S2] | ≈ 5–10 d [S2] | no lunar eclipses, very rare Earth shadow [S2] | free-space GCR ≈ 1.8 mSv/d [S6] | negligible (VERIFY) | < 10 m/s/yr [S2] | 1.28 s, continuous LOS [S2][C6] |
| NRHO 9:2 | ≈ 3.5 [C2][S2] | ≈ 2.73 (polar) – 2.9 (eq.) [S2] | 5.1 d [S2] | eclipse-avoiding design [S2][S17 VERIFY] | free space [S2][S6] | negligible; Gateway traffic | ≈ 2.6–5 m/s/yr [S2] | 1.28 s, continuous [S2] |
| DRO ~70,000 km | ≈ 3.5–3.6 [C2][S2] | ≈ 2.83 [S2] | ~9 d (Artemis I) [S12] | seasonal lunar shadow ≤ ~2.7 h [C10 VERIFY] | free space [S6] | negligible (VERIFY) | 0 m/s, multi-year stable [S2] | 1.28 s; several-hour blackout every ~14 d [S2] |
| EML4 / EML5 | 3.91 Hohmann [C2]; ≈ TLI + 0.075 via ballistic capture [S18 VERIFY] | ≈ 2.3 ideal [S4]; SP-413 mass driver via L2 [S1] | 5.0 d Hohmann [C2] | eclipses rare; SP-413's reason for L5 [S1] | free space; ≈ 10 t/m² regolith for 20 mSv/yr [S3 VERIFY] | negligible (VERIFY) | points unstable with Sun; needs some (VERIFY) [S15][S16] | 1.28 s; Earth never occulted |
| SEL1 / SEL2 | ≈ 3.15 + small [C3][S13] | > EML2 (VERIFY) | ~30 d (JWST) [S13] | continuous (SEL1); SEL2 halo avoids shadow (VERIFY) | free space | negligible | periodic corrections (VERIFY) | 5.0 s [C6] |
| Mars orbit | 4.47 (high ellipse) – 5.65 (400 km circ.) [C4] | n/a (Phobos/Deimos instead, VERIFY) | ≈ 180 d crew, 350 d cargo [S14]; windows every 25.6 mo [C4] | 586 W/m² (43 %) [C7][S8] | interplanetary GCR ≈ 1.8 mSv/d [S5][S6] | negligible | low (VERIFY) | 3.0–22.3 min [C6] |

## Weighted scoring (agent-2 judgement: the author should set the weights)
- Scores run 1 (worst) to 5 (best) and are read from the table above.
- Weights: radiation 3, lunar access 3, Earth access 2, sunlight 2, debris 2, station-keeping 1, comms 1 (sum 14). Reproducible in the C-script below.

| Location | Rad | Lunar | Earth | Sun | Debris | SK | Comms | Total (base) | Total (Earth-launched mass case: rad 5, lunar 1) |
|---|---|---|---|---|---|---|---|---|---|
| EML4/L5 | 1 | 4 | 3 | 5 | 5 | 3 | 5 | **49** | 43 |
| NRHO | 1 | 4 | 3 | 4 | 5 | 4 | 5 | 48 | 42 |
| EML1/EML2 halo | 1 | 4 | 3 | 4 | 5 | 3 | 5 | 47 | 41 |
| DRO | 1 | 4 | 3 | 4 | 5 | 5 | 3 | 47 | 41 |
| SEL1/SEL2 | 1 | 3 | 2 | 5 | 5 | 3 | 4 | 43 | 39 |
| ELEO | 5 | 2 | 4 | 1 | 1 | 2 | 4 | 39 | **45** |
| LEO 51.6° | 3 | 2 | 5 | 1 | 1 | 2 | 4 | 35 | 37 |
| Mars orbit | 1 | 1 | 1 | 2 | 5 | 3 | 1 | 26 | 26 |

- Finding: the scores clearly separate cislunar free space from LEO and Mars. The four cislunar sites fall within 2 points of each other, which is inside judgement noise.
- Finding: the result flips with where the materials come from. If shielding comes from the Moon, cislunar wins. If all mass is launched from Earth, ELEO wins (45 against 43). The location decision is therefore coupled to the construction plan (chapter 12, agent-4).

## Decision (author, 2026-11-29)
- **ADOPTED baseline: a station-kept orbit about Earth-Moon L5, built mainly from lunar material.** L4 is equivalent; L5 follows SP-413 convention. Reasons (from the analysis above):
  1. Near-continuous sunlight: SP-413 rejected near-Earth and near-Moon orbits for their eclipses [S1]. LEO is in shadow 39 % of the time [C5]. This means little energy storage and a steady thermal load (input for chapter 05).
  2. Shielding mass comes from the Moon at ≈ 2.3 km/s, about 1/19–1/22 of the energy per kg of lifting it from Earth [S4][C8]. This answers the ≈ 10 t/m² shielding need of free space [S3 VERIFY].
  3. No LEO debris band [S9]. This matters for a permanent home that cannot dodge debris.
  4. Earth is never occulted, light time is 1.28 s, and the transfer is ~5 d [C2][C6].
  5. There is room for more settlements nearby (O'Neill/SP-413 lineage [S1]), and judges will recognise the reference design.
  - With lunar material as the source, the weighted scoring puts L5 first (49 against ELEO's 39) [scoring table].
- Costs accepted:
  - 3.9 km/s from LEO [C2], or less on a slower ballistic-capture route [S18 VERIFY];
  - full GCR, so heavy shielding (chapter 04, issue #7);
  - some station-keeping (magnitude VERIFY [S15][S16]).

### Rejected alternative: ELEO (equatorial LEO ≤ 500 km)
- **What ELEO offers (state it fairly in the text):**
  - natural dose ≤ 20 mSv/yr with little or no dedicated shielding [S3 VERIFY];
  - claimed settlement mass cut of ≥ 95 % [S3 VERIFY];
  - hours-long trips from Earth.
- **Why it is rejected for a permanent settlement built from lunar material:**
  1. *Debris cannot be avoided.* ≤ 500–600 km is the densest debris band: ~40,000 tracked objects, ~54,000 > 10 cm and > 1.2 million > 1 cm [S9]. Near ~550 km debris is about as numerous as active satellites [S9], and LEO counts are rising sharply [S20 VERIFY].
     - A hull of ~10⁶ m² cannot manoeuvre around untracked 1–10 cm objects (reference: D10 = 2.1 × 10⁶ m² for the SP-413 torus, agent-4 design-parameters v0.1). Impact flux: VERIFY (ESA MASTER run, open item).
  2. *Worst access to lunar material.* Moon → ELEO costs ≈ 2.8 km/s, which needs aerobraking heat shields for megatonnes of cargo, or ≈ 5.9 km/s fully propulsive [C9]. Moon → L5 costs ≈ 2.3 km/s [S4]. Once the lunar-material strategy is adopted, ELEO keeps the debris and eclipse penalties.
  3. *Eclipse cycling.* At 500 km the settlement is in shadow 35.8 of every 94.6 min [C5]: ≈ 15 dark/light cycles per day (1,440 / 94.6). That needs energy storage every orbit plus thermal cycling of hull, radiators and agriculture lighting. L5 is in near-continuous sun [S1].
  4. *Continuous drag make-up* for a settlement's large area [S4 VERIFY].
  5. *Launch geometry.* An equatorial site is needed, or a plane change of 0.70 km/s (from 5.2°) to 3.78 km/s (from 28.5°) [C11].
- Score: ELEO 39 against L5 49 with lunar material. ELEO wins (45 against 43) only if all mass is launched from Earth [scoring table], and the author has rejected that case.
- Optional mention in chapter 12 (agent-4): a small ELEO test station as a phase-1 step. This is not the settlement site.

### Backup and other rejected sites
- **Backup: DRO**, if the L5 station-keeping study comes out expensive:
  - 0 m/s station-keeping and the best lunar access (0.83 km/s from LLO) [S2];
  - Artemis I heritage [S12];
  - costs: communication blackouts [S2] and seasonal lunar-shadow eclipses [C10].
- **Rejected:**
  - NRHO: Gateway already occupies this orbit, and its maintenance is tuned for eclipse phasing [S2][S17].
  - SEL1/L2: ~30-day transits and farther from the Moon [S13].
  - Mars orbit: 4.5–5.7 km/s, 25.6-month windows, 43 % sunlight, up to 22 min light time [C4][C6][C7].
  - LEO 51.6°: ≈ 146 mSv/yr natural dose [S10] and debris [S9].

## Calculations
All are ideal impulsive two-body or patched-conic estimates: circular, coplanar, no gravity or steering losses, no lunar or solar perturbations. Constants from [S8] (VERIFY values against the live fact sheets): μ_E = 398,600.4 km³/s², R_E = 6,378.1 km, μ_M = 4,902.8 km³/s², R_M = 1,738.1 km, μ_S = 1.32712×10¹¹ km³/s², μ_Mars = 42,828.4 km³/s², R_Mars = 3,396.2 km, a_Moon = 384,400 km, a_E = 149.598×10⁶ km, a_Mars = 227.956×10⁶ km, T_E = 365.256 d, T_Mars = 686.980 d. TSI = 1,360.8 W/m² [S7]. c = 299,792.458 km/s.

Formulas: v_circ = √(μ/r); vis-viva v = √(μ(2/r − 1/a)); Hohmann time t = π√(a³/μ); hyperbolic burn Δv = √(v∞² + 2μ/r) − v_orbit; plane change Δv = 2v·sin(Δi/2); LEO eclipse fraction (β = 0, cylindrical shadow) f = asin(R_E/r)/π; synodic period S = 1/(1/T_E − 1/T_Mars).

- **C1** Circular speed at 400 km (r = 6,778.1 km): 7.669 km/s.
- **C2** LEO → lunar distance (Hohmann, a = 195,589 km):
  - Δv₁ = 3.082 km/s;
  - Δv₂ = 0.829 km/s to match the Moon's circular speed of 1.018 km/s, i.e. L4/L5 co-orbital;
  - total 3.911 km/s; transfer time 4.98 d.
  - NRHO/EML2/DRO totals = 3.08 km/s + the one-way insertion values derived from [S2] (half of the round-trip values in Table 2; Fig. 2 for NRHO).
- **C3** LEO → 1.5×10⁶ km apogee (Earth two-body only, approximates the SEL1/L2 departure): 3.152 km/s.
- **C4** Earth → Mars Hohmann:
  - v∞ at departure 2.945 km/s, C3 = 8.67 km²/s², TMI from 400 km LEO = 3.569 km/s;
  - v∞ at arrival 2.649 km/s;
  - MOI into 400 km circular = 2.080 km/s, total 5.649 km/s;
  - MOI into a 250 × 33,793 km-altitude ellipse (≈ 1-sol, VERIFY against [S14]) = 0.898 km/s, total 4.467 km/s;
  - Hohmann time 258.9 d; synodic period 779.9 d.
- **C5** LEO eclipse at β = 0:
  - 400 km: period 92.56 min, f = 0.390, 36.1 min;
  - 500 km: period 94.62 min, f = 0.378, 35.8 min.
- **C6** One-way light time:
  - 384,400 km → 1.28 s;
  - 1.5×10⁶ km → 5.00 s;
  - Mars at 54.6×10⁶ km → 182 s (3.0 min); at 401.4×10⁶ km → 1,339 s (22.3 min). Distances from [S8], VERIFY.
- **C7** Solar flux at Mars = 1,360.8 × (149.598/227.956)² = 586.1 W/m² (ratio 0.431). [S8] lists 586.2 W/m² (VERIFY).
- **C8** Escape speeds: Moon √(2μ_M/R_M) = 2.375 km/s; Earth 11.18 km/s.
  - Energy ratio (v²): 22.2.
  - With Globus's 10 km/s (Earth → ELEO) and 2.3 km/s (Moon → L5) [S4]: 18.9.
- **C9** LLO at 100 km:
  - v = 1.633 km/s; ideal surface → LLO = 1.726 km/s ([S2] uses ≈ 2.0 km/s with losses);
  - LLO → Earth-return Hohmann: v∞ = 0.829 km/s, TEI = 0.821 km/s;
  - propulsive LEO insertion = 3.082 km/s;
  - surface → LEO ≈ 2.0 + 0.82 = 2.8 km/s with aerobraking, or ≈ 5.9 km/s propulsive.
- **C10** DRO lunar-shadow estimate:
  - speed relative to the Moon ≈ 2π × 70,000 km / 14 d = 0.364 km/s;
  - crossing a shadow 2R_M wide takes ≈ 2.7 h;
  - the Moon's angular radius from 70,000 km is 1.42°. The Moon's orbit is inclined 5.1° to the ecliptic (VERIFY [S8]), so crossings happen only in eclipse seasons. Rough estimate, VERIFY.
- **C11** LEO plane change to 0° at 400 km: from 28.5° = 3.775 km/s; from 5.2° = 0.696 km/s. Single-impulse worst case; launch-site latitudes VERIFY.

Reproduce: Python 3, standard library only. Copy the block to a file and run it; it prints C1–C11 and the scoring totals.

<details><summary>loc_calc.py (agent-2, issue #5)</summary>

```python
"""Two-body / patched-conic estimates for chapters/01 location trade study (agent-2).
Ideal impulsive burns, circular coplanar orbits, no gravity/steering losses.
Constants: NSSDCA fact sheets (VERIFY values), Kopp & Lean 2011 for TSI.
"""
from math import sqrt, pi, asin, degrees

MU_E = 398600.4   # km^3/s^2 Earth
R_E = 6378.1      # km Earth equatorial radius
MU_M = 4902.8     # km^3/s^2 Moon
R_M = 1738.1      # km Moon equatorial radius
MU_S = 1.32712e11 # km^3/s^2 Sun
MU_MARS = 42828.4 # km^3/s^2 Mars
R_MARS = 3396.2   # km Mars equatorial radius
A_MOON = 384400.0 # km Moon semimajor axis
A_E = 149.598e6   # km Earth semimajor axis
A_MARS = 227.956e6# km Mars semimajor axis
T_E, T_MARS = 365.256, 686.980  # days sidereal periods
TSI = 1360.8      # W/m^2 at 1 AU (Kopp & Lean 2011)
C = 299792.458    # km/s
DAY = 86400.0

def vcirc(mu, r): return sqrt(mu / r)
def vvis(mu, r, a): return sqrt(mu * (2 / r - 1 / a))
def hohmann(mu, r1, r2):
    a = (r1 + r2) / 2
    dv1 = vvis(mu, r1, a) - vcirc(mu, r1)
    dv2 = vcirc(mu, r2) - vvis(mu, r2, a)
    t = pi * sqrt(a**3 / mu)
    return dv1, dv2, t, a

out = {}
r_leo = R_E + 400
out['C1 v_circ LEO 400 km (km/s)'] = vcirc(MU_E, r_leo)

# C2 LEO -> lunar-distance circular orbit (EML4/L5 co-orbital, no lunar flyby)
dv1, dv2, t, a = hohmann(MU_E, r_leo, A_MOON)
out['C2 TLI-type burn LEO->384,400 km apogee (km/s)'] = dv1
out['C2 circularise at 384,400 km = match L4/L5 (km/s)'] = dv2
out['C2 total LEO->L4/L5 two-body (km/s)'] = dv1 + dv2
out['C2 Hohmann transfer time LEO->lunar distance (days)'] = t / DAY

# C3 LEO -> Sun-Earth L1/L2 (apogee 1.5e6 km, two-body Earth only)
r_sel = 1.5e6
a3 = (r_leo + r_sel) / 2
out['C3 LEO burn to 1.5e6 km apogee (km/s)'] = vvis(MU_E, r_leo, a3) - vcirc(MU_E, r_leo)

# C4 LEO -> Mars orbit (Hohmann heliocentric, patched conics)
dvs1, dvs2, tm, am = hohmann(MU_S, A_E, A_MARS)
vinf_dep, vinf_arr = dvs1, dvs2
c3 = vinf_dep**2
dv_tmi = sqrt(c3 + 2 * MU_E / r_leo) - vcirc(MU_E, r_leo)
r_lmo = R_MARS + 400
dv_moi_lmo = sqrt(vinf_arr**2 + 2 * MU_MARS / r_lmo) - vcirc(MU_MARS, r_lmo)
# high elliptical capture 250 km x 33,793 km (approx 1-sol orbit)
rp, ra = R_MARS + 250, R_MARS + 33793
dv_moi_hi = sqrt(vinf_arr**2 + 2 * MU_MARS / rp) - vvis(MU_MARS, rp, (rp + ra) / 2)
out['C4 v_inf Earth departure (km/s)'] = vinf_dep
out['C4 C3 departure (km^2/s^2)'] = c3
out['C4 TMI from 400 km LEO (km/s)'] = dv_tmi
out['C4 v_inf Mars arrival (km/s)'] = vinf_arr
out['C4 MOI to 400 km circular LMO (km/s)'] = dv_moi_lmo
out['C4 MOI to 250 x 33,793 km ellipse (km/s)'] = dv_moi_hi
out['C4 total LEO->LMO (km/s)'] = dv_tmi + dv_moi_lmo
out['C4 total LEO->high Mars ellipse (km/s)'] = dv_tmi + dv_moi_hi
out['C4 Hohmann Earth->Mars time (days)'] = tm / DAY
out['C4 synodic period Earth-Mars (days)'] = 1 / (1 / T_E - 1 / T_MARS)

# C5 eclipse fraction, circular LEO, beta = 0 (worst case), cylindrical shadow
for h in (400, 500):
    r = R_E + h
    frac = 2 * asin(R_E / r) / (2 * pi)
    per = 2 * pi * sqrt(r**3 / MU_E) / 60
    out[f'C5 LEO {h} km period (min)'] = per
    out[f'C5 LEO {h} km eclipse fraction beta=0'] = frac
    out[f'C5 LEO {h} km eclipse duration (min)'] = frac * per

# C6 one-way light time
for name, d in (('Moon distance 384,400 km', A_MOON), ('Sun-Earth L1/L2 1.5e6 km', 1.5e6),
                ('Mars closest 54.6e6 km', 54.6e6), ('Mars farthest 401.4e6 km', 401.4e6)):
    out[f'C6 light time {name} (s)'] = d / C

# C7 solar flux at Mars (inverse square)
out['C7 solar flux at Mars mean distance (W/m^2)'] = TSI / (A_MARS / A_E)**2
out['C7 ratio Mars/Earth'] = (A_E / A_MARS)**2

# C8 energy per kg: Moon escape vs Earth escape and vs Earth->ELEO (Globus 10 km/s)
v_esc_m = sqrt(2 * MU_M / R_M)
v_esc_e = sqrt(2 * MU_E / R_E)
out['C8 lunar escape speed (km/s)'] = v_esc_m
out['C8 Earth escape speed (km/s)'] = v_esc_e
out['C8 energy ratio Earth esc / Moon esc (v^2)'] = (v_esc_e / v_esc_m)**2
out['C8 energy ratio (10 km/s / 2.3 km/s)^2 per Globus'] = (10 / 2.3)**2

# C9 lunar surface / LLO -> LEO
r_llo = R_M + 100
v_llo = vcirc(MU_M, r_llo)
v_moon = vcirc(MU_E, A_MOON)
_, _, _, a_ret = hohmann(MU_E, r_leo, A_MOON)
v_apo = vvis(MU_E, A_MOON, a_ret)
vinf_tei = v_moon - v_apo
dv_tei = sqrt(vinf_tei**2 + 2 * MU_M / r_llo) - v_llo
dv_leo_ins = vvis(MU_E, r_leo, a_ret) - vcirc(MU_E, r_leo)
out['C9 v circ LLO 100 km (km/s)'] = v_llo
# ideal ascent: Hohmann from surface radius to LLO radius starting at rest on surface ~ v_p(transfer) + circularisation
a_asc = (R_M + r_llo) / 2
dv_asc = vvis(MU_M, R_M, a_asc) + (v_llo - vvis(MU_M, r_llo, a_asc))
out['C9 ideal surface->LLO 100 km (no losses, non-rotating) (km/s)'] = dv_asc
out['C9 v_inf leaving Moon on Hohmann to LEO (km/s)'] = vinf_tei
out['C9 TEI from LLO (km/s)'] = dv_tei
out['C9 propulsive LEO insertion from lunar return (km/s)'] = dv_leo_ins
out['C9 LLO escape to v_inf=0 (km/s)'] = (sqrt(2) - 1) * v_llo

# C10 DRO lunar-shadow crossing estimate (eclipse seasons only)
r_dro = 70000.0
v_rel = 2 * pi * r_dro / (14 * DAY)  # approx speed relative to Moon, 14 d period
out['C10 DRO speed rel. Moon approx (km/s)'] = v_rel
out['C10 Moon shadow crossing time at 70,000 km (h)'] = 2 * R_M / v_rel / 3600
out['C10 Moon angular radius seen from 70,000 km (deg)'] = degrees(asin(R_M / r_dro))

# C11 plane change in LEO to reach equatorial orbit (pure single-impulse, worst case)
from math import sin, radians
for site, lat in (('28.5 deg (Cape Canaveral)', 28.5), ('5.2 deg (Kourou)', 5.2)):
    out[f'C11 plane change {site} at 400 km (km/s)'] = 2 * vcirc(MU_E, r_leo) * sin(radians(lat) / 2)

for k, v in out.items():
    print(f'{k}: {v:.4g}')

# S1 scoring matrix (agent-2 judgement, 1 = worst, 5 = best)
crit = ['radiation', 'lunar_access', 'earth_access', 'sunlight', 'debris', 'stationkeeping', 'comms']
w_base = dict(radiation=3, lunar_access=3, earth_access=2, sunlight=2, debris=2, stationkeeping=1, comms=1)
w_earth = dict(w_base, radiation=5, lunar_access=1)  # sensitivity: all mass launched from Earth
scores = {
    'LEO 51.6 deg': [3, 2, 5, 1, 1, 2, 4],
    'ELEO <=500 km': [5, 2, 4, 1, 1, 2, 4],
    'EML1/EML2 halo': [1, 4, 3, 4, 5, 3, 5],
    'NRHO 9:2': [1, 4, 3, 4, 5, 4, 5],
    'DRO 70,000 km': [1, 4, 3, 4, 5, 5, 3],
    'EML4/L5': [1, 4, 3, 5, 5, 3, 5],
    'SEL1/SEL2': [1, 3, 2, 5, 5, 3, 4],
    'Mars orbit': [1, 1, 1, 2, 5, 3, 1],
}
print('\nScoring: base weights', w_base, 'sum', sum(w_base.values()))
for loc, s in scores.items():
    tb = sum(w_base[c] * v for c, v in zip(crit, s))
    te = sum(w_earth[c] * v for c, v in zip(crit, s))
    print(f'{loc:16s} base={tb:3d}  earth-launched-mass case={te:3d}')
```

</details>

## Open items (hand-offs)
- Chapter 04 (issue #7): take the free-space GCR baseline (≈ 1.8 mSv/d [S6]) and the regolith areal density from [S3]. Read [S3] in full.
- Chapter 05 (issue #8): use 1,360.8 W/m² [S7], near-continuous at L5. Storage is sized for rare eclipses only (VERIFY eclipse statistics at L5).
- agent-4 (calc/design-parameters.md, chapter 12): set D01 = EML5 to ADOPTED (author decision 2026-11-29, issue opened). Use Δv LEO → L5 = 3.9 km/s [C2] and Moon → L5 ≈ 2.3 km/s [S4]; lunar material is the main mass source.
- New study needed: station-keeping Δv/yr for a large settlement in an orbit about EML5, including solar perturbation.
- New study needed: debris flux on a 10⁵–10⁶ m² hull in ELEO (ESA MASTER) to firm up the ELEO rejection.

## VERIFY
- [S1] SP-413 Ch. 4 rationale and the eclipse quote come from a search summary of the NSS/NASA-hosted page. Read the full text.
- [S3][S4] Globus papers: dose limits, the 95 % mass claim, ≈ 10 t/m² at L5, ~5 t/m² in the 1970s studies, drag remark, 2.3 km/s and 10 km/s figures. Full PDFs were not opened in this session; values come from search summaries.
- [S5][S6] Exact MSL cruise rate: the SwRI release says 1.8 mSv/d; check the Science paper for the precise value.
- [S8] NSSDCA constants and Mars distance range. The pages were not reachable in this session; the values used are standard but must be re-checked.
- [S10][S11] Bibliographic details of the ISS dose review (PMC9340504) and of the DOSIS paper title.
- [S15][S16] L4/L5 stability statements, from abstracts and summaries.
- [S17] NRHO orbit parameters (perilune 3,366 km, apolune 71,100 km, period 6.56 d) and the "two partial eclipses in 15 years" statement. Confirm which NASA paper gives them.
- [S18] Patent figures (823 m/s, 75 m/s): not peer-reviewed; inventor and assignee not confirmed.
- [S20] ESA 2026 report figures.
- EML1 halo Δv from LEO; SEL1/L2 station-keeping; L5 eclipse frequency; LEO cargo transit time; debris "negligible" claims for cislunar space.
