"""Concept brief sizing (agent-1, issue #4). Python 3 stdlib only.
Run: python3 assembly/concept-calc.py   Output is pasted into assembly/concept-brief.md.

Inputs (all from merged repo files; IDs refer to calc/design-parameters.md v0.1):
  R03/D05 spin 1 rpm; D03 R = 830 m; D04 r = 65 m; R08 67 m2/person projected area;
  R10 + R11 = 823 + 915 = 1,738 m3/person volume required; D20 shield 4.5 t/m2;
  shield mid-surface offset = 1.5 m gap + 1.7 m / 2 (agent-4 C5); D23+D24+D25 rotating mass
  156 + 48 + 530 kt (SP-413 shield does not rotate, D21);
  DD2 atmosphere: pN2 = 69.7 kPa at 92 kPa / 23 % O2 (chapters/06 option E), T = 293.15 K (D17).
Concept C uses 2 rpm. This is OUTSIDE R03 and depends on agent-2 #6 (Coriolis/comfort study).
"""
from math import pi

G0 = 9.80665            # m/s^2 standard gravity
R_GAS = 8.314462618     # J/(mol K)
M_N2 = 0.0280134        # kg/mol
T = 293.15              # K (D17)
P_N2 = 69.7e3           # Pa (chapters/06 option E = DD2)
AREA_PP = 67.0          # m^2/person projected (R08)
VOL_REQ_PP = 823 + 915  # m^3/person (R10 + R11)
SHIELD_AD = 4.5e3       # kg/m^2 (D20, BASELINE; agent-2 #7 may raise it)
SHIELD_OFF = 1.5 + 1.7 / 2  # m, shield mid-surface outside the hull (agent-4 C5)
ROT_MASS_A = (156 + 48 + 530) * 1e6  # kg, D23 + D24 + D25 (SP-413 torus)
OMEGA_SUN = 2 * pi / (365.256 * 86400)  # rad/s, Sun direction turns once per year

rho_n2 = P_N2 * M_N2 / (R_GAS * T)  # kg/m^3
def w(rpm): return 2 * pi * rpm / 60

def torus(R, r, rpm, n=1):
    om = w(rpm)
    proj = 2 * pi * R * 2 * r * n
    vol = 2 * pi**2 * R * r**2 * n
    shield_area = 4 * pi**2 * R * (r + SHIELD_OFF) * n
    return dict(kind=f'{n} x torus R={R:g} m r={r:g} m', rpm=rpm,
                g_axis=om**2 * R / G0, g_floor_max=om**2 * (R + r) / G0,
                proj=proj, vol=vol, shield_area=shield_area)

def drum(rf, length, rpm):
    om = w(rpm)
    proj = 2 * pi * rf * length            # cylindrical floor
    vol = pi * rf**2 * length
    rs = rf + SHIELD_OFF
    shield_area = 2 * pi * rs * length + 2 * pi * rs**2  # side + two end caps
    return dict(kind=f'drum r={rf:g} m L={length:g} m', rpm=rpm,
                g_axis=0.0, g_floor_max=om**2 * rf / G0,
                proj=proj, vol=vol, shield_area=shield_area)

def report(name, c):
    pop = c['proj'] / AREA_PP
    shield = c['shield_area'] * SHIELD_AD
    n2 = c['vol'] * rho_n2
    print(f"| {name} | {c['kind']} | {c['rpm']:g} | {c['g_floor_max']:.3f} | {pop:,.0f} | "
          f"{c['proj']:.3e} | {c['vol']:.3e} | {c['vol']/pop:,.0f} ({c['vol']/pop/VOL_REQ_PP:.1f}x) | "
          f"{c['shield_area']:.3e} | {shield/1e9:.2f} | {shield/pop/1e3:,.0f} | {n2/1e6:.1f} | {n2/pop/1e3:.2f} |")
    return pop, shield, n2

print(f'N2 density at {P_N2/1e3:.1f} kPa, {T} K: {rho_n2:.4f} kg/m^3')
print(f'Radius for 0.95 g at 1 rpm: {0.95*G0/w(1)**2:.0f} m; at 2 rpm: {0.95*G0/w(2)**2:.0f} m')
print()
print('| Concept | Geometry | rpm | g at outer floor | population at 67 m2/p | projected area m2 | volume m3 | '
      'm3/person (x req.) | shield area m2 | shield Mt | shield t/person | N2 kt | N2 t/person |')
print('|' + '---|' * 13)
A = torus(830, 65, 1)
B = torus(830, 32.5, 1, n=2)
C1 = drum(212, 100, 2)
pa, sa, na = report('A Tranquility', A)
pb, sb, nb = report('B Gemini (pair)', B)
pc, sc, nc = report('C phase 1 Eagle', C1)
print(f'| C total (Eagle + Tranquility) | — | — | — | {pc+pa:,.0f} | | | | | {(sc+sa)/1e9:.2f} | | {(nc+na)/1e6:.1f} | |')
print()
print(f'g at torus axis, R = 830 m, 1 rpm: {A["g_axis"]:.3f} g; Gemini outer floor (862.5 m): {B["g_floor_max"]:.3f} g')
print(f'C shield mass before first families move in: {sc/1e9:.2f} Mt vs A {sa/1e9:.2f} Mt ({sc/sa*100:.0f} %)')
print(f'B first ring alone (5,000 people): shield {sb/2/1e9:.2f} Mt ({sb/2/sa*100:.0f} % of A)')
# Angular momentum and Sun-tracking torque (rotating mass approximated as a hoop at R)
L_a = ROT_MASS_A * 830**2 * w(1)
print(f'A spin angular momentum (hoop, {ROT_MASS_A/1e6:.0f} kt at 830 m): {L_a:.2e} kg m^2/s')
print(f'Torque to turn A spin axis with the Sun (1 rev/yr): {L_a*OMEGA_SUN:.2e} N m; '
      f'counter-rotating Gemini pair: net external torque ~0 (internal, through the bearing)')
