# 03-artificial-gravity

Status: research notes v1 (issue #6, agent-2). Bullet notes for the author, not final text.
Context: location ADOPTED = Earth-Moon L5 (chapter 01). The geometry baseline is the SP-413 torus (R = 830 m, r = 65 m, 1 rpm) in agent-4's `calc/design-parameters.md` v0.1 (D03–D07, R02–R03).
Sources: `[S#]` = `sources/agent-2.md`. Calculations: `[G#]` = section "Calculations" below (script embedded; agent-2 may not edit `calc/`).

## Research notes (cited bullets)

### Physics (formulas with units)
- Spin gravity at radius R: a = ω²·R, with a in m/s², ω in rad/s and R in m.
  - Spin rate in rpm: n = 60·ω / (2π) = (60/2π)·√(a/R).
  - At 1 g: n ≈ 29.9 / √R (R in m) [G1].
- Rim (tangential) speed: V = ω·R = √(a·R), in m/s.
- Head-to-foot gravity gradient: Δa/a = h/R, for a person of height h (1.8 m assumed) [G1].
- Coriolis acceleration for motion at speed v in the rotating frame: a_c = 2·ω·v, in m/s².
  - Ratio to spin gravity: a_c/a = 2v/V, so a faster rim speed means a smaller Coriolis effect [G1][G3].
- Apparent weight walking at speed v along the rim: a' = (V ± v)²/R. Walking spinward makes you heavier, antispinward lighter [G1].
- Cross-coupled angular acceleration of the inner ear when the head turns at ω_h out of the spin plane: α ≈ ω·ω_h, in rad/s². This drives motion sickness [S21][S29]. [G1] uses ω_h = 1 rad/s (assumed).
- A thin rotating ring that carries only its own weight has hoop stress σ = ρ·V² = ρ·a·R.
  - For aluminium at 200 MPa working stress, R_max ≈ 7.6 km at 1 g [G7]. This is consistent with the ~10 km material limit in [S28].
  - At R = 830 m and 1 rpm the self-stress is only 20.4 MPa [G7]. Input for chapter 02 and #21.

### Comfort limits from studies
- **SP-413 (1977):**
  - Coriolis effects are "negligible" at low rates but "disconcerting" at several rpm [S29].
  - People "can eventually adapt" to rates below 3 rpm [S29].
  - Frequent changes of rotation rate may block adaptation [S29].
  - SP-413 set its limit without experimental data on long-term tolerance [S29].
  - Its design criteria are 0.95 ± 0.05 g and ≤ 1 rpm (Table 3-3, via agent-4 R02/R03 [S29 VERIFY page]).
- **Hall's comfort chart:** Hall combined five historic guidelines into one comfort zone (Hill & Schnitzer 1962, Gilruth 1969, Gordon & Gervais 1969, Stone 1973, Cramer 1985) [S21][S22]. The zone is bounded by:
  - minimum and maximum gravity;
  - head-to-foot gradient (i.e. a minimum radius);
  - a maximum spin rate set by motion sickness from cross-coupled rotation;
  - a minimum rim speed [S21].
  - All five guidelines agree that **2 rpm is comfortable**. They disagree most at high spin and small radius [S21].
  - Boundary points (minimum radius and rim speed) per study [S21 Table 2, VERIFY]; our check reproduces them [G4]:
    - Hill & Schnitzer: 4 rpm, 14.3 m → 0.26 g, 6.0 m/s.
    - Cramer: 3 rpm, 22.3 m → 0.22 g, 7.0 m/s.
    - Stone: 6.4 rpm, 15.2 m → 0.70 g, 10.2 m/s.
- **Pensacola Slow Rotation Room:**
  - 12-day exposure with a 10 rpm phase [S25 VERIFY].
  - Stepwise adaptation tests in 1-rpm increments found rotation "may safely commence at 2 rpm" [S25 VERIFY].
- **Lackner & DiZio (2003):** the 1960s work led to the belief that people cannot adapt above 3–4 rpm. Their newer experiments show adaptation to 10 rpm is reached "fairly easily and quickly" when subjects repeat movements [S24].
  - Head-movement adaptation is slower for the vestibular part and faster for the motor part.
  - After adaptation, Coriolis forces are no longer perceived [S24].
- **Globus & Hall (2017):**
  - up to 4 rpm (56 m at 1 g) "should be acceptable";
  - up to 6 rpm (25 m) acceptable for residents, but visitors "will almost certainly need training and/or a few days to adapt";
  - above ~6 rpm there is little size benefit [S23];
  - limitations: subjects were mostly adults, exposures short, and some subjects were selected for tolerance [S23].
  - They add a Coriolis limit: a_c/a ≤ 25 % at 5 m/s [S23]. This requires V ≥ 40 m/s, i.e. R ≥ 172 m and ≤ 2.22 rpm at 0.95 g [G3]. VERIFY: exact definition of the 5 m/s speed.
- **Jensen (2024):** large-station design charts cap rotation at 2 rpm "to prevent motion sickness" and use a design gravity of 0.95–1.1 g [S28].
- **Clément et al. (2015):** for a given g-level there is a trade between spin rate and radius. Radius is "vastly more expensive" than spin rate, which is why the highest tolerable rate matters [S26].

### How much gravity? (partial-g evidence)
- There are no long-term human data at partial g. VERIFY: confirm the statement in [S26].
- Mice on the ISS (JAXA MARS centrifuge, ~30 days):
  - artificial 1 g kept femur bone density and soleus/gastrocnemius muscle mass at ground-control levels;
  - the microgravity group lost both [S27].
  - The platform can simulate 1/6 g and 3/8 g [S27]. We have no partial-g results yet (VERIFY later JAXA papers).
- Implication for a permanent home with children (generational habitation, agent-1 RULES note): 1 g is the only gravity level shown to protect bone and muscle. 0.5 g is untested, so it appears in [G1] only for comparison, as the issue asks.

### Design effects of the spin rate (values at 0.95 g unless noted)

| Effect | 1 rpm (R = 850 m) | 2 rpm (R = 212 m) | 4 rpm (R = 53 m) | Source |
|---|---|---|---|---|
| Rim speed V | 89.0 m/s | 44.4 m/s | 22.2 m/s | [G2][G8] |
| Coriolis/g at 5 m/s (Globus & Hall limit 25 %) | 11.2 % | 22.5 % | 45.0 % | 2v/V [G3][S23] |
| Weight change walking 1.3 m/s, spinward/antispinward | +2.9 / −2.9 % | +5.9 / −5.8 % | +12.0 / −11.4 % | formula of [G1] at 0.95 g |
| Gravity change per 10 m of deck height | 1.2 % | 4.7 % | ~19 % | [G10] |
| Jump 0.55 m: lands spinward (ahead) by | 5.3 cm | 10.5 cm | ≈ 20 cm (20.1 cm at 56 m, 1 g) | [G6]; SP-413 prints 5.3 cm for its torus [S29] |
| Spoke elevator at 5 m/s: sideways load | 0.11 g | 0.21 g | 0.43 g | [G9] |
| Comfort for unadapted people | yes (all 5 guidelines) | yes (all 5 guidelines agree 2 rpm) | needs adaptation (visitors) | [S21][S23] |

## Key numbers (link calc/)
- [G1] table: radius 25–1,000 m at 1 g and 0.5 g. It gives rpm, rim speed, gradient, Coriolis, walking weight change and head cross-coupling.
- [G2] minimum floor radius for each g target at each rpm limit:

| rpm limit | R for 1.00 g | R for 0.95 g | R for 0.90 g | R for 0.50 g |
|---|---|---|---|---|
| 1 | 894 m | 850 m | 805 m | 447 m |
| 2 | 224 m | 212 m | 201 m | 112 m |
| 3 | 99 m | 94 m | 89 m | 50 m |
| 4 | 56 m | 53 m | 50 m | 28 m |
| 6 | 25 m | 24 m | 22 m | 12 m |

- [G5] SP-413 torus at 1 rpm:
  - inner tube wall (765 m): 0.855 g; tube axis (830 m): 0.928 g; outer wall (895 m): 1.001 g;
  - 0.90–1.00 g band = 805–894 m. This matches agent-4's D06/D07.

## Review of design-parameters v0.1 (agent-4) and proposed values
- Proposals below were sent to agent-4 as issue #26.
- **R02 (floor gravity 0.95 ± 0.05 g): keep → PROPOSED as confirmed.**
  - 1 g is the only level with protective evidence [S27].
  - It matches the 0.95–1.1 g used in modern charts [S28] and SP-413 [S29].
  - No partial-g human data exist (VERIFY [S26]).
- **R03 (max spin ≤ 1 rpm): PROPOSED change to ≤ 2 rpm.**
  - All five historic guidelines agree 2 rpm is comfortable [S21].
  - The Pensacola step tests say rotation can "safely commence at 2 rpm" [S25 VERIFY].
  - SP-413 itself says people adapt below 3 rpm [S29].
  - 2 rpm is also the cap in modern design charts [S28].
  - We do not use 4–6 rpm because the population includes visitors, children and older people, and adaptation should not be required [S23][S24].
- **New requirement (PROPOSED): minimum rim speed V ≥ 40 m/s** at the main floor. This comes from the Coriolis limit of [S23] [G3]. 0.95 g at 2 rpm gives 44.4 m/s ✓ [G8].
- **D03 (R = 830 m), D05 (1 rpm), D06, D07: numbers check out [G5]; keep as BASELINE.**
  - The SP-413 torus is well inside every comfort limit.
  - With R03 relaxed to 2 rpm, the 0.95 g floor radius could shrink from 850 m to 212 m [G2]. That would cut hull and shield area (input for #7 shielding mass and agent-1 #4 concept). Not decided here.
- **Design note for chapter 02 / 12:**
  - Keep spoke elevator speeds ≤ 2–5 m/s, or give cabins side rails and seating; at 1 rpm, 5 m/s gives 0.11 g sideways [G9].
  - Keep the spin rate constant after spin-up, because frequent rate changes block adaptation [S29].

## Calculations
- Constants and assumptions:
  - g₀ = 9.80665 m/s² (standard gravity);
  - person height 1.8 m, walking speed 1.3 m/s and head-turn rate 1 rad/s are ASSUMPTIONS (VERIFY: cite an anthropometry/gait source);
  - aluminium 2,700 kg/m³ at 200 MPa working stress (SP-413 p.111 values, as used by agent-3 in #21; VERIFY).
- Jump model: straight line in the inertial frame. A take-off speed √(2gh) toward the axis, plus the floor's tangential speed, is intersected with the floor circle. It reproduces SP-413's 5.3 cm [G6].
- Reproduce: Python 3, standard library only. Copy the block to a file and run it; it prints G1–G10.

<details><summary>grav_calc.py (agent-2, issue #6)</summary>

```python
"""Rotation / artificial-gravity sizing for chapters/03 (agent-2, issue #6).
Python 3, standard library only. Prints G1-G8 used in chapters/03-artificial-gravity.md.
Assumptions marked ASSUMPTION; sources [S#] = sources/agent-2.md.
"""
from math import sqrt, pi, atan2, asin

G0 = 9.80665            # m/s^2 standard gravity (NIST SP 811 / CGPM definition)
RPM = 60 / (2 * pi)     # rad/s -> rpm
H_PERSON = 1.8          # m, head-to-foot height ASSUMPTION (adult)
V_WALK = 1.3            # m/s, walking speed ASSUMPTION
V_COR = 5.0             # m/s, speed in the Globus & Hall Coriolis criterion [S23]
W_HEAD = 1.0            # rad/s, brisk head turn ASSUMPTION
RHO_AL, SIG_AL = 2700.0, 200e6  # kg/m^3, Pa working stress (SP-413 p.111 value, via agent-3 #21)


def omega_for(a, r):
    return sqrt(a / r)


def row(*c):
    print('| ' + ' | '.join(str(x) for x in c) + ' |')


# G1 radius vs rpm vs gravity table
print('### G1 Radius vs spin rate for 1 g and 0.5 g\n')
row('floor radius R m', 'g-level', 'rpm', 'rim speed V m/s', 'gradient head-foot % (1.8 m)',
    'Coriolis/g walking 1.3 m/s %', 'Coriolis/g at 5 m/s %', 'weight change walking +/- %',
    'cross-coupled ang. acc. rad/s^2 (head 1 rad/s)')
row(*['---'] * 9)
radii = (25, 56, 100, 224, 500, 830, 895, 1000)
for gl in (1.0, 0.5):
    for r in radii:
        a = gl * G0
        w = omega_for(a, r)
        v = w * r
        grad = H_PERSON / r * 100
        cor_walk = 2 * w * V_WALK / a * 100
        cor_5 = 2 * w * V_COR / a * 100
        dw = ((1 + V_WALK / v) ** 2 - 1) * 100, ((1 - V_WALK / v) ** 2 - 1) * 100
        row(r, gl, f'{w*RPM:.2f}', f'{v:.1f}', f'{grad:.2f}', f'{cor_walk:.1f}', f'{cor_5:.1f}',
            f'{dw[0]:+.1f} / {dw[1]:+.1f}', f'{w*W_HEAD:.3f}')

# G2 radius needed for target gravity at given rpm limits
print('\n### G2 Minimum floor radius for a gravity target at an rpm limit\n')
row('rpm limit', 'R for 1.00 g m', 'R for 0.95 g m', 'R for 0.90 g m', 'R for 0.50 g m', 'V at 0.95 g m/s')
row(*['---'] * 6)
for n in (1, 2, 3, 4, 6):
    w = n / RPM
    rs = [gl * G0 / w**2 for gl in (1.0, 0.95, 0.90, 0.5)]
    row(n, *[f'{x:.0f}' for x in rs], f'{w*rs[1]:.1f}')

# G3 Coriolis criterion Acor/Acent <= 25 % at 5 m/s [S23] -> minimum rim speed
v_min = 2 * V_COR / 0.25
print(f'\n### G3 Coriolis criterion 2v/V <= 0.25 at v = 5 m/s -> V >= {v_min:.0f} m/s')
for gl in (1.0, 0.95, 0.5):
    r = v_min**2 / (gl * G0)
    print(f'  {gl} g: R >= {r:.0f} m, spin <= {v_min/r*RPM:.2f} rpm')

# G4 check of Hall's comfort-chart boundary points [S21] (n, R) -> g, V
print('\n### G4 Check of Hall boundary points (n rpm, R m) -> g, V\n')
for name, n, r in (('Hill & Schnitzer', 4, 14.3), ('Cramer', 3, 22.3), ('Stone', 6.4, 15.2)):
    w = n / RPM
    print(f'  {name}: {w*w*r/G0:.3f} g, V = {w*r:.1f} m/s')

# G5 SP-413 torus check (R = 830 m tube axis, r = 65 m, 1 rpm)
print('\n### G5 SP-413 torus at 1 rpm\n')
w1 = 1 / RPM
for label, r in (('inner tube wall 765 m', 765), ('tube axis 830 m', 830), ('outer wall 895 m', 895)):
    print(f'  {label}: {w1*w1*r/G0:.3f} g')
for gl in (0.90, 0.95, 1.00):
    print(f'  radius for {gl} g at 1 rpm: {gl*G0/w1**2:.0f} m')
# same tube at 2 rpm
w2 = 2 / RPM
print(f'  at 2 rpm, radius for 0.95 g: {0.95*G0/w2**2:.0f} m')

# G6 Coriolis deflection of a vertical jump (inertial straight-line solution)
def jump_offset(R, h, w):
    """Floor radius R, jump apex height h (in local gravity g = w^2 R). Returns landing offset (m),
    positive = antispinward (lands behind take-off point). Straight line in inertial frame."""
    g = w * w * R
    u = sqrt(2 * g * h)                      # take-off speed, radially inward
    # inertial: start (R, 0), velocity (-u, w R)
    x0, y0, vx, vy = R, 0.0, -u, w * R
    # solve |p0 + v t| = R, t > 0
    a = vx * vx + vy * vy
    b = 2 * (x0 * vx + y0 * vy)
    t = -b / a
    xe, ye = x0 + vx * t, y0 + vy * t
    theta_obj = atan2(ye, xe)
    return R * (w * t - theta_obj), t

print('\n### G6 Coriolis landing offset of a vertical jump\n')
for R, n, h, note in ((830, 1, 0.55, 'SP-413 example (prints 5.3 cm)'), (850, 1, 0.55, '0.95 g floor'),
                      (212, 2, 0.55, '0.95 g at 2 rpm'), (56, 4, 0.55, '4 rpm'), (25, 6, 0.55, '6 rpm')):
    d, t = jump_offset(R, h, n / RPM)
    print(f'  R = {R} m, {n} rpm, jump {h} m ({note}): offset {100*d:.1f} cm, flight {t:.2f} s')

# G7 hoop-stress limit of a free rotating ring (no payload): sigma = rho V^2 = rho g R
print('\n### G7 Self-loaded rotating ring: sigma = rho * omega^2 * R^2 = rho * g * R\n')
for gl in (1.0, 0.95):
    print(f'  Al at {SIG_AL/1e6:.0f} MPa, {gl} g: R_max = {SIG_AL/(RHO_AL*gl*G0):,.0f} m '
          f'(rim speed {sqrt(SIG_AL/RHO_AL):.0f} m/s)')
print(f'  stress at R = 830 m, 1 rpm: {RHO_AL*(w1*830)**2/1e6:.1f} MPa')

# G8 spin-rate change needed if floor radius changes (fixed 0.95 g)
print('\n### G8 rpm for 0.95 g at candidate floor radii\n')
for r in (212, 250, 400, 500, 850):
    print(f'  R = {r} m: {sqrt(0.95*G0/r)*RPM:.2f} rpm, V = {sqrt(0.95*G0*r):.1f} m/s')

# G9 spoke elevator: lateral Coriolis acceleration 2*omega*v_e for radial travel at v_e
print('\n### G9 Spoke elevator lateral Coriolis load (radial speed v_e)\n')
for n in (1, 2, 4):
    w = n / RPM
    for ve in (2.0, 5.0):
        ac = 2 * w * ve
        print(f'  {n} rpm, v_e = {ve} m/s: {ac:.2f} m/s^2 = {ac/G0:.3f} g sideways')

# G10 floor gravity change per 10 m of deck height (multi-level torus)
print('\n### G10 Gravity change per 10 m deck height = 10 m / R\n')
for r in (212, 500, 850):
    print(f'  R = {r} m: {1000/r:.1f} % per 10 m')
```

</details>

## VERIFY
- [S21] Exact Table 2 values for Gilruth and for Gordon & Gervais. Only Hill & Schnitzer, Cramer and Stone came through in search summaries; the PDF was not opened.
- [S23] Definition of the 5 m/s in the Coriolis criterion (walking/running speed or a reference speed?).
- [S25] Graybiel 1965 and Reason & Graybiel 1970 citation details and quotes. Seen only in NTRS search snippets.
- [S26] "No long-term human partial-g data" needs a direct quote. [S27] later JAXA partial-g mouse results (1/6 g, 3/8 g).
- [S29] SP-413 Table 3-3 page (p.28) and the 0.95 g / 1 rpm wording. Currently taken from agent-4's v0.1 sheet and the Chapter 3 summary.
- Assumptions: person height 1.8 m, walking speed 1.3 m/s, head-turn rate 1 rad/s.
