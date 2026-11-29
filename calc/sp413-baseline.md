# Calc: SP-413 Stanford-torus baseline (owner agent-4)

Purpose: give every derived number in `calc/design-parameters.md` a reproducible calculation, and check that the SP-413 values we copy are self-consistent.

- Script: `calc/sp413_baseline.py` (Python 3, standard library only). Run `python3 calc/sp413_baseline.py`; the output below is pasted unchanged.
- Main source: [S1] NASA SP-413 (1977). "p." means the printed page number (PDF page = printed page + 17 in the NTRS scan).
- Constants: [S2] NIST SP 811 (g0, mmHg, rem), [S3] CODATA 2018 (sigma, R), [S4] IUPAC conventional atomic weights (molar masses).

## Inputs (all from [S1] unless stated)

| Symbol | Value | Unit | Source |
|---|---|---|---|
| N (population) | 10,000 | people | [S1] p.1; Table 3-4 p.28 |
| R (torus major radius) | 830 | m | [S1] Table 4-1 p.44 |
| r (tube radius) | 65 | m | [S1] Table 4-1 p.44 (tube diameter 130 m, p.1) |
| n (spin rate) | 1 | rev/min | [S1] p.1 |
| Gravity requirement | 0.95 ± 0.05 | g | [S1] text p.47 (see note 1) |
| pO2, pN2, pCO2, pH2O | 22.7, 26.6, <0.4, 1.0 | kPa | [S1] Table 4-3 p.53 |
| Air temperature | 20 ± 5 | °C | [S1] Table 4-3 p.53 |
| Shield areal density | 4.5 | t/m² | [S1] p.44 |
| Shield thickness; gap to hull | 1.7; ≈1.5 | m | [S1] p.89 |
| Electrical use per person | 3 | kW | [S1] p.103 |
| Heat loads: agriculture sunlight, living-area sunlight, electricity | 66, 35, 30 | MW | [S1] Fig. 5-18 p.102 |
| Radiator: temperature, effectiveness, peak margin, areal mass | 280 K, 0.60, +50 %, 2.5 kg/m² | — | [S1] p.103 |
| Component masses | Table 5-2 rows | t | [S1] Table 5-2 p.95 |
| Internal masses (soil, water, buildings, machinery …) | 530,000 | t | [S1] Table 5-3 p.95 |
| Dose limit, general population | 0.5 | rem/yr | [S1] Table 3-3 p.28; p.15 |

## Formulas

- C1 spin gravity: ω = 2πn/60; a = ω²·r_floor; radius for a target gravity r = a/ω².
- C2 torus: V = 2π²·R·r²; hull area A = 4π²·R·r; projected (floor) area ≈ 2πR·(2r) (assumes the floor strip is as wide as the tube diameter).
- C3 per person: quantity / N.
- C4 atmosphere: ideal gas, ρ = Σ(p_i·M_i)/(R_gas·T); m = ρ·V; O2 fraction x = pO2/p_total (printed total 50.8 kPa).
- C5 shield: separate shell at tube radius r_s = r + gap + thickness/2; m = σ_areal·4π²·R·r_s; dose 1 rem = 0.01 Sv [S2].
- C6 mass budget: sum of Table 5-2 + Table 5-3.
- C7 power/heat: P_e = 3 kW·N; Q = 66 + 35 + 30 MW; radiator area A = Q/(ε·σT⁴) × 1.5; mass = 2.5 kg/m² × A.

## Output (`python3 calc/sp413_baseline.py`)

| Quantity | Calculated | Unit | Check vs SP-413 printed value |
|---|---|---|---|
| C1 angular velocity omega = 2*pi*n/60 | 0.10472 | rad/s | |
| C1 a at outer tube wall r = R_maj + R_min = 895 m | 9.815 (1.001 g) | m/s^2 | |
| C1 a at tube axis r = R_maj = 830 m | 9.102 (0.928 g) | m/s^2 | |
| C1 radius band giving 0.90-1.00 g at 1 rpm | 805 - 894 | m | |
| C2 enclosed volume V = 2*pi^2*R*r^2 | 6.922e+07 | m^3 | +0.3 % vs 6.9e7 |
| C2 shell surface A = 4*pi^2*R*r | 2.130e+06 | m^2 | +1.4 % vs 2.1e6 |
| C2 projected area = 2*pi*R*(2r) | 6.780e+05 | m^2 | +0.0 % vs 678,000 |
| C3 projected area per person | 67.8 | m^2/person | Table 3-2 requires 67.0 |
| C3 enclosed volume per person | 6922 | m^3/person | Table 3-2 requires 1738 |
| C4 sum of partial pressures (O2+N2+CO2+H2O) | 50.7 | kPa | printed total 50.8 kPa |
| C4 O2 mole fraction = pO2 / p_total | 44.7 | % | |
| C4 air density at 20 C | 0.618 | kg/m^3 | |
| C4 atmosphere mass = rho * V | 4.280e+07 | kg | -2.7 % vs 44 kt |
| C4 atmosphere mass per person | 4280 | kg/person | |
| C4 total pressure in mmHg | 381 | mmHg | printed 380 mmHg |
| C5 shield mid-surface tube radius = 65 + 1.5 + 1.7/2 | 67.35 | m | |
| C5 shield area A = 4*pi^2*R*r_s | 2.207e+06 | m^2 | |
| C5 shield mass = 4.5e3 kg/m^2 * A | 9.931e+09 | kg | +0.3 % vs 9.9 Mt |
| C5 implied shield density = areal / thickness | 2647 | kg/m^3 | |
| C5 dose limit 0.5 rem/yr in SI | 5.0 | mSv/yr | |
| C6 Table 5-2 components from lunar ore | 10,111,490 | t | |
| C6 Table 5-2 components from Earth | 510 | t | |
| C6 total habitat mass (Table 5-2 + Table 5-3) | 10,642,000 (1.064e+10 kg) | t | |
| C6 shield share of total mass | 93.0 | % | |
| C6 total mass per person | 1,064 | t/person | |
| C6 mass per person excluding shield | 74.2 | t/person | |
| C7 electrical demand = 3 kW * population | 30 | MW | Fig. 5-18 shows 30 MW |
| C7 heat to reject = 66 + 35 + 30 MW | 131 | MW | printed 131 MW |
| C7 black-body flux sigma*T^4 at 280 K | 348.5 | W/m^2 | printed 348 W/m^2 |
| C7 radiator area = Q / (0.6 * sigma*T^4) | 6.264e+05 | m^2 | printed 6.3e5 |
| C7 radiator area with +50 % peak margin | 9.397e+05 | m^2 | +0.0 % vs 9.4e5 |
| C7 radiator mass = 2.5 kg/m^2 * area | 2.349e+06 | kg | -2.1 % vs 2400 t |

## Findings

- Geometry, shield mass, atmosphere mass, heat rejection and radiator size all reproduce SP-413's printed values within 3 %. The baseline holds together.
- At 1 rpm only the outer part of the tube gets 0.90–1.00 g: radii 805–894 m (C1). The tube spans 765–895 m, so the main floor must lie in the outer ~90 m of the tube. Flag for agent-2 (#6).
- Mass is dominated by the shield: 93 % of 10.64 Mt (C6). Without the shield the habitat is ~74 t per person. Matters for agent-4 #15 (launch mass) and agent-2 #7 (shield choice).
- Enclosed volume is 6,922 m³/person, ~4× the 1,738 m³/person SP-413 requires (Table 3-2 p.26). SP-413 itself notes 74 % of the volume is "extra" (p.91). This is the main room for redesign (smaller tube or more people).
- O2 makes up 44.7 % of the gas (C4, pO2 over the printed 50.8 kPa total; v0.1 said 44.8 % because it divided by the sum of partial pressures). Resolved by design decision DD2 (92 kPa / 23 % O2), see `calc/n2-budget.md`.

## Notes, inconsistencies in SP-413 itself (VERIFY)

1. Table 3-3 (p.28) prints pseudogravity "0.95 ± 0.5 g". The text on p.47 says "0.95 ± 0.05 g". We use ±0.05 g, read from the scan image on 2026-11-29; the table value looks like a misprint.
2. Table 5-1 (p.94): surface-area rows 980,000 + 650,000 = 1,630,000 m², but the printed "Total required" is 1,680,000 m².
3. Radiator area: p.103 calculates 9.4 × 10⁵ m² (reproduced in C7), but the narrative on p.89 says "4.9 × 10⁵ m²". We use the calculated value.
4. Electrical power: p.103 gives 3 kW/person (= 30 MW, matching Fig. 5-18), but p.90 says the solar cells "supply 50 MW". We list 30 MW demand and 50 MW installed supply separately.
5. Hull mass: Table 4-1 (p.44) gives 150 kt "at 1/2 atm"; Table 5-2 (p.95) gives 156 kt for the torus shell including ribs (p.95 text). We use 156 kt.

## Assumptions and limits

- Atmosphere mass assumes uniform pressure. Under spin, pressure rises toward the floor by about g·h·M/(R·T) ≈ 1.5 % over the 130 m tube height (h = 130 m, M ≈ 0.0297 kg/mol, T = 293 K). This is negligible at this stage.
- pCO2 is entered at its upper bound (0.4 kPa).
- Shield area uses the shield mid-surface. SP-413's chevron shield over the windows is not modelled separately.
