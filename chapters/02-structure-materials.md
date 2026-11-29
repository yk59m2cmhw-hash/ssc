# 02-structure-materials

Status: research notes v0.1. Section 1 answers issue #21 (agent-2). Other structure topics are still to come. Bullet notes for the author, not final text.
Context: Earth-Moon L5, SP-413 torus R = 830 m, r = 65 m, 1 rpm (agent-4 `calc/design-parameters.md` v0.1, D03–D05). Shield: a separate non-rotating shell (D21), so it does not load the hull.
Sources: `[S#]` = `sources/agent-2.md`. Calculations: `[H#]` = "Calculations" below (script embedded; agent-2 may not edit `calc/`).

## 1. Hull skin vs cabin pressure (issue #21: agent-3's 92 kPa proposal from #9)

### Model and inputs
- SP-413 stressed-skin torus, eqs. 1–2 [S30], with inputs as quoted by agent-3 (#21) and agent-4 (v0.1):
  - σ_w = 200 MPa (aluminium), ρ = 2,700 kg/m³;
  - p_g = 7.66 kPa, the "equivalent pressure" of the 530 kt internal mass;
  - R = 830 m, r = 65 m; g = 9.81 m/s² (this value reproduces SP-413's 2.08 cm).
- Meridional (around the tube), pressure only: t_m = p·r / σ_w.
- Ring direction (around the wheel), pressure + contents load + self-spin: t_h = [(p/2)(r/R) + p_g/π]·R / (σ_w − ρ·g·R).
- SP-413 method: build the skin to the pressure thickness, and let internal hoops supply any extra ring-direction area [S30].
- Hull area 4π²Rr = 2.130 × 10⁶ m² [H1]. About 1/3 of the surface is windows (the "solars") [S30].

### Check 1: reproduce agent-3 (A2): confirmed

| case | p (kPa) | t_m (cm) | t_h (cm) | governs | skin (kt, full area) |
|---|---|---|---|---|---|
| SP-413 Table 4-3 | 50.8 | 1.65 | 2.06 | t_h | 118.7 |
| SP-413 hull formula | 51.7 | 1.68 | 2.08 | t_h | 119.7 (printed 120) |
| agent-3 proposal | 92.0 | 2.99 | 2.82 | t_m | 171.9 |
| sea level | 101.3 | 3.29 | 2.99 | t_m | 189.4 |

- Crossover at 79.8 kPa: above it, pressure (t_m) governs [H1]. This matches agent-3 exactly.
- Consequence: at 92 kPa the hull is sized by **meridional pressure stress**. The ring direction then has margin, and SP-413's extra hoop area is no longer needed.

### Check 2: torus geometry factor (missing from the cylinder formula)
- Exact membrane solution for a torus under internal pressure: meridional stress = (p·r / t)·k(φ), with k = (2R + r·sin φ) / (2(R + r·sin φ)) [H2]. This is a standard thin-shell result. VERIFY: cite a shell textbook.
  - Inner equator (765 m from the axis): k = 1.0425.
  - Crown: k = 1.000.
  - Outer equator: k = 0.964.
- **Uniform skin** must be sized at the inner equator: 1.0425 × 2.99 = **3.12 cm**, giving 179.2 kt (+7.3 kt over agent-3's 171.9 kt) [H2].
- **Tailored skin**, with thickness following k(φ): the area-weighted mean of k is exactly 1. The mass equals the cylinder formula, 171.9 kt [H2]. agent-3's +53 kt is therefore the minimum and needs a thickness that varies around the tube.
- At 50.8 kPa this factor costs nothing: the skin is 2.06 cm (t_h governs) and the inner-equator meridional stress is only 167 MPa [H2].

### Check 3: biaxial stress at 92 kPa (von Mises against 200 MPa)
- Loads in the model:
  - ring stress = pressure p·r/2 + contents p_g·R/π, divided by t, plus spin self-stress ρω²ρ²;
  - meridional stress = k·p·r/t, with the floor load added as extra pressure on the outer skin (upper bound) [H3].

| location | t = 2.99 cm: merid. / ring / von Mises (MPa) | t = 3.12 cm: merid. / ring / von Mises (MPa) |
|---|---|---|
| inner equator | 208 / 186 / 198 | 200 / 180 / 191 |
| crown | 200 / 190 / 195 | 192 / 183 / 188 |
| outer equator (with floor load) | 209 / 193 / 201 | 200 / 186 / 194 |

- With 2.99 cm the meridional stress at both equators is 4 % over σ_w. With 3.12 cm every point is ≤ 200 MPa [H3].
- The biaxial (von Mises) combination does not govern; the meridional stress does.

### Check 4: total hull against D23 (156 kt incl. ribs)
- ASSUMPTION: non-skin hull structure (ribs/hoops) = D23 − SP-413's printed skin = 156 − 120 = 36 kt, held constant with pressure. It may in fact fall at 92 kPa, since the hoops are no longer needed for ring-direction area.

| case | skin (kt) | hull = skin + 36 kt | vs D23 | % of total habitat D26 (10.64 Mt) |
|---|---|---|---|---|
| SP-413 formula, 50.8 kPa | 118.7 | 154.7 | −1.3 kt | −0.01 % |
| 92 kPa, tailored skin | 171.9 | 207.9 | +51.9 kt | +0.49 % |
| 92 kPa, uniform 3.12 cm | 179.2 | 215.2 | +59.2 kt | +0.56 % |
| 101.3 kPa, uniform | 197.4 | 233.4 | +77.4 kt | +0.73 % |

### Check 5: window glass at 92 kPa (SP-413: 2.8 cm at 1/2 atm, p.94 via agent-3, VERIFY)
- Cross-check of SP-413's numbers: D24 = 48 kt of glass at 2.8 cm and 2,500 kg/m³ (ASSUMPTION) gives 6.86 × 10⁵ m², which is 32 % of the hull. That matches SP-413's "approximately 1/3 of the surface" [S30][H5].
- How glass thickness scales with pressure depends on how the panes carry load (VERIFY: SP-413 p.94 design):
  - flat panes in bending, t ∝ √p: **3.77 cm, 64.7 kt (+16.7 kt)** [H5];
  - curved panes in membrane action, t ∝ p: **5.08 cm, 87.2 kt (+39.2 kt)** [H5].

### Result for agent-3 / agent-4
- Full 92 kPa penalty against the SP-413 baseline:
  - skin +53 to +61 kt;
  - glass +17 to +39 kt;
  - N2 +34 kt (agent-3 A9);
  - total **+104 to +134 kt = +0.98 to +1.26 % of D26** [H6].
  - This is still small next to the 9.9 Mt shield (D22), and smaller still if the shield grows to ~10 t/m² (chapter 01 [S3]).
- From the structure side, 92 kPa is acceptable. The design must then:
  1. size the skin for meridional pressure stress (3.12 cm uniform, or tailored);
  2. re-size the windows for 92 kPa.
- If agent-4 adopts 92 kPa (#20), the values change as follows:
  - D23 → 208–215 kt (PROPOSED);
  - D24 → 65–87 kt (PROPOSED; pick after the SP-413 p.94 window model is read).

### Caveats
- This is a membrane model only. It leaves out joints, window frames, local bending at the floor and spoke attachments, meteoroid impact and fatigue. VERIFY all of these in a later structure pass.
- σ_w = 200 MPa is 1.95 × the typical yield and 2.38 × the typical ultimate strength of 2219-T87 aluminium (390 / 476 MPa) [S31][H7]. Check these factors against NASA-STD-5001B for pressurised structures [S32 VERIFY]; if a higher factor is required, all skin masses scale up with it.

## Calculations
- Reproduce: Python 3, standard library only. Copy the block to a file and run it; it prints H1–H7.

<details><summary>hull_calc.py (agent-2, issue #21)</summary>

```python
"""Hull skin vs cabin pressure check for chapters/02 (agent-2, issue #21).
Independent check of agent-3's A2 block (#9). Python 3, standard library only. Prints H1-H7.
Inputs: SP-413 p.111 (via agent-3 #21 and agent-4 v0.1), [S#] = sources/agent-2.md.
"""
from math import pi, sin, sqrt

SIG_W = 200e6      # Pa, SP-413 working stress, aluminium (p.111)
RHO_AL = 2700.0    # kg/m^3 (p.111)
G_SP = 9.81        # m/s^2, value that reproduces SP-413's 2.08 cm (agent-3 note)
R, r = 830.0, 65.0 # m, D03, D04
P_G = 7.66e3       # Pa, SP-413 "equivalent pressure of pseudogravity" of 530 kt internal mass (p.111)
A_HULL = 4 * pi**2 * R * r          # m^2 torus surface
D23, D24, D26 = 156e3, 48e3, 10.64e6  # t: hull incl. ribs, window glass, total habitat (agent-4 v0.1)
SKIN_SP413_PRINTED = 120e3           # t, SP-413 p.111 result
RIBS = D23 - SKIN_SP413_PRINTED      # t, ASSUMPTION: non-skin hull structure (ribs/hoops) = 36 kt, held constant
RHO_GLASS = 2500.0                   # kg/m^3 ASSUMPTION soda-lime/silica glass (VERIFY)
T_GLASS_SP413, P_GLASS_SP413 = 0.028, 101.325e3 / 2  # m at "1/2 atm" (SP-413 p.94 via agent-3)
N2_DELTA_92 = 34.186e3               # t, agent-3 A9 (extra N2 at 92 kPa vs SP-413)
YIELD_2219, UTS_2219 = 390e6, 476e6  # Pa, 2219-T87 typical (vendor data, VERIFY vs MMPDS) [S31]

P_CASES = (('SP-413 Table 4-3', 50.8e3), ('SP-413 hull formula', 51.7e3),
           ('agent-3 proposal', 92.0e3), ('sea level', 101.325e3))


def t_m(p):
    return p * r / SIG_W


def t_h(p):
    return ((p / 2) * (r / R) + P_G / pi) * R / (SIG_W - RHO_AL * G_SP * R)


def mass_t(t, area=A_HULL):
    return area * t * RHO_AL / 1000


print(f'A_hull = {A_HULL:.4e} m^2; ribs (D23 - printed skin) = {RIBS/1e3:.0f} kt\n')

# H1 reproduce SP-413 / agent-3
print('### H1 SP-413 eqs. 1-2 (same model as agent-3 A2)\n')
print('| case | p kPa | t_m cm | t_h cm | governs | skin kt (max t, full area) |')
print('|---|---|---|---|---|---|')
for name, p in P_CASES:
    a, b = t_m(p), t_h(p)
    print(f'| {name} | {p/1e3:.1f} | {100*a:.2f} | {100*b:.2f} | {"t_m" if a >= b else "t_h"} | {mass_t(max(a, b))/1e3:.1f} |')
den = SIG_W - RHO_AL * G_SP * R
p_x = (P_G / pi * R / den) / (r / SIG_W - r / 2 / den)
print(f'\nCrossover t_m = t_h at p = {p_x/1e3:.1f} kPa')

# H2 torus meridional stress factor k(phi) = (2R + r sin phi) / (2 (R + r sin phi)), phi = +90 deg outer equator
k_in = (2 * R - r) / (2 * (R - r))
k_out = (2 * R + r) / (2 * (R + r))
print('\n### H2 Torus meridional stress factor vs cylinder formula p r / t\n')
print(f'  inner equator k = {k_in:.4f}; crown k = 1.0000; outer equator k = {k_out:.4f}')
# tailored thickness t(phi) = k(phi) * t_m ; area element dA = 2 pi (R + r sin phi) r dphi
n = 200000
s_tail = 0.0
for i in range(n):
    ph = 2 * pi * (i + 0.5) / n
    rho = R + r * sin(ph)
    k = (2 * R + r * sin(ph)) / (2 * rho)
    s_tail += k * 2 * pi * rho * r * (2 * pi / n)
print(f'  area-weighted mean k for tailored skin = {s_tail/A_HULL:.6f} (analytic: exactly 1)')
p92 = 92e3
print(f'  92 kPa: tailored skin = {mass_t(t_m(p92))/1e3:.1f} kt; uniform skin at inner-equator t = '
      f'{100*k_in*t_m(p92):.2f} cm -> {mass_t(k_in*t_m(p92))/1e3:.1f} kt')
print(f'  50.8 kPa (t_h governs, uniform {100*t_h(50.8e3):.2f} cm) inner-equator meridional stress = '
      f'{k_in*50.8e3*r/t_h(50.8e3)/1e6:.0f} MPa (< 200: no torus penalty when t_h governs)')

# H3 biaxial check at 92 kPa
print('\n### H3 Biaxial stress at 92 kPa (membrane), von Mises vs 200 MPa\n')
w = sqrt(G_SP / R)  # SP-413 convention g = 9.81 at R
print('| location | t cm | sigma_meridional MPa | sigma_ring MPa | von Mises MPa |')
print('|---|---|---|---|---|')
for t in (t_m(p92), k_in * t_m(p92)):
    for loc, s, floor in (('inner equator', -1, 0.0), ('crown', 0, 0.0), ('outer equator', 1, P_G)):
        rho = R + r * s
        k = (2 * R + r * s) / (2 * rho)
        s_mer = k * (p92 + floor) * r / t          # floor load as extra pressure on outer skin (upper bound)
        s_ring = (p92 * r / 2 + P_G * R / pi) / t + RHO_AL * w**2 * rho**2
        vm = sqrt(s_mer**2 - s_mer * s_ring + s_ring**2)
        print(f'| {loc} | {100*t:.2f} | {s_mer/1e6:.0f} | {s_ring/1e6:.0f} | {vm/1e6:.0f} |')

# H4 hull total vs D23
print('\n### H4 Hull total (skin + ribs 36 kt constant) vs D23 = 156 kt\n')
skin_b = mass_t(max(t_m(50.8e3), t_h(50.8e3)))
for label, skin in (('SP-413 formula 50.8 kPa', skin_b), ('92 kPa tailored', mass_t(t_m(p92))),
                    ('92 kPa uniform (inner-equator t)', mass_t(k_in * t_m(p92))),
                    ('101.3 kPa uniform', mass_t(k_in * t_m(101.325e3)))):
    tot = skin / 1e3 * 1e3 + RIBS
    print(f'  {label}: skin {skin/1e3:.1f} kt, hull {tot/1e3:.1f} kt, vs D23 {(tot-D23)/1e3:+.1f} kt '
          f'({100*(tot-D23)/D26:+.2f} % of D26)')

# H5 window glass
print('\n### H5 Window glass at 92 kPa (scaled from SP-413 2.8 cm at 1/2 atm)\n')
area_glass = D24 * 1e3 / (RHO_GLASS * T_GLASS_SP413)
print(f'  implied glass area = {area_glass:.3e} m^2 = {100*area_glass/A_HULL:.0f} % of hull area '
      f'(SP-413 Appx A: ~1/3 of surface is windows)')
for label, f in (('plate bending t ~ sqrt(p)', sqrt(p92 / P_GLASS_SP413)), ('membrane t ~ p', p92 / P_GLASS_SP413)):
    t = T_GLASS_SP413 * f
    m = D24 * f
    print(f'  {label}: t = {100*t:.2f} cm, mass = {m/1e3:.1f} kt ({(m-D24)/1e3:+.1f} kt)')

# H6 summary of deltas vs SP-413 baseline at 92 kPa
print('\n### H6 Mass deltas at 92 kPa vs SP-413 baseline\n')
d_skin_lo = mass_t(t_m(p92)) - skin_b
d_skin_hi = mass_t(k_in * t_m(p92)) - skin_b
d_glass_lo = D24 * (sqrt(p92 / P_GLASS_SP413) - 1)
d_glass_hi = D24 * (p92 / P_GLASS_SP413 - 1)
lo = d_skin_lo + d_glass_lo + N2_DELTA_92
hi = d_skin_hi + d_glass_hi + N2_DELTA_92
print(f'  skin {d_skin_lo/1e3:+.1f} to {d_skin_hi/1e3:+.1f} kt; glass {d_glass_lo/1e3:+.1f} to {d_glass_hi/1e3:+.1f} kt; '
      f'N2 (agent-3) {N2_DELTA_92/1e3:+.1f} kt')
print(f'  total {lo/1e3:+.1f} to {hi/1e3:+.1f} kt = {100*lo/D26:+.2f} to {100*hi/D26:+.2f} % of D26')

# H7 implied safety factor of SP-413 working stress
print('\n### H7 SP-413 working stress vs 2219-T87 typical properties\n')
print(f'  factor on yield = {YIELD_2219/SIG_W:.2f}; factor on ultimate = {UTS_2219/SIG_W:.2f}')
```

</details>

## VERIFY
- [S30] SP-413 Ch. 5 Appendix A: eq. 1–2 wording and the "~1/3 windows" statement. Seen as a search summary; inputs taken from agent-3 #21 and agent-4 v0.1.
- SP-413 p.94 window design (2.8 cm at 1/2 atm; flat or curved panes?). This decides √p or p scaling.
- Glass density of 2,500 kg/m³ (assumed). A thin-shell textbook reference for the torus meridional formula.
- [S31] 2219-T87 values are vendor "typical" values. Use MMPDS design minimums. [S32] NASA-STD-5001B pressurised-structure factors of safety (not confirmed).
- Ribs held at a constant 36 kt (assumed).
