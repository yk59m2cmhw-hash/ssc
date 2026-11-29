#!/usr/bin/env python3
"""Baseline checks for calc/design-parameters.md (owner: agent-4).

Re-derives the NASA SP-413 (1977) Stanford-torus numbers from their stated
inputs, so every derived value in the parameter sheet has a reproducible
calculation. Standard library only. Run:  python3 calc/sp413_baseline.py

Source keys ([S#]) point to sources/agent-4.md.
Page numbers are the printed page numbers of SP-413 [S1].
"""
import math

# ---------------------------------------------------------------- constants
G0 = 9.80665            # m/s^2, standard gravity (exact by definition) [S2]
SIGMA = 5.670374419e-8  # W m^-2 K^-4, Stefan-Boltzmann constant, CODATA 2018 [S3]
R_GAS = 8.314462618     # J mol^-1 K^-1, molar gas constant, CODATA 2018 [S3]
MMHG = 133.322387415    # Pa per mmHg (conventional) [S2]
SV_PER_REM = 0.01       # Sv per rem (definition) [S2]
# Molar masses, kg/mol, from IUPAC conventional atomic weights [S4]:
# H 1.008, C 12.011, N 14.007, O 15.999
M = {"O2": 2 * 15.999e-3, "N2": 2 * 14.007e-3,
     "CO2": (12.011 + 2 * 15.999) * 1e-3, "H2O": (2 * 1.008 + 15.999) * 1e-3}

# ---------------------------------------------------------------- SP-413 inputs [S1]
POP = 10_000                 # people, p.1, Table 3-4 p.28
R_MAJ = 830.0                # m, torus major radius, Table 4-1 p.44
R_MIN = 65.0                 # m, tube radius (tube diameter 130 m, p.1), Table 4-1 p.44
RPM = 1.0                    # rev/min, p.1; Table 3-3 limit <=1 rpm, p.28
G_TARGET = (0.90, 1.00)      # g, "0.95 +/- 0.05 g", text p.47
P_GAS_KPA = {"O2": 22.7, "N2": 26.6, "CO2": 0.4, "H2O": 1.0}  # Table 4-3 p.53 (CO2 is "<0.4")
P_TOTAL_PRINTED_KPA = 50.8   # Table 4-3 p.53
T_AIR_K = 273.15 + 20.0      # 20 +/- 5 C, Table 4-3 p.53
SHIELD_AREAL = 4.5e3         # kg/m^2 (4.5 t/m^2), p.44
SHIELD_THICK = 1.7           # m, p.89
SHIELD_GAP = 1.5             # m, "approximately 1-1/2 m" gap shield-to-torus, p.89
E_PER_CAP_W = 3e3            # W/person electrical, p.103
HEAT_IN_MW = {"solar to agriculture": 66, "solar illumination, living areas": 35,
              "electricity": 30}           # Fig. 5-18 p.102
T_RAD_K = 280.0              # radiator temperature, p.103
RAD_EFF = 0.60               # "60 percent effective radiator", p.103
RAD_PEAK_FACTOR = 1.5        # +50 % area for peak daytime solar load, p.103
RAD_AREAL = 2.5              # kg/m^2 radiator, p.103 (Woodcock estimate)
DOSE_REM = 0.5               # rem/yr, general population, Table 3-3 p.28; p.15
# Habitat component masses, t, Table 5-2 p.95  (lunar-ore column, Earth column)
MASS_T = {
    "Shield": (9_900_000, 0), "Torus shell": (156_000, 0), "Glass solars": (48_000, 0),
    "Spokes": (2_400, 0), "Central hub": (1_600, 0), "Docking module": (100, 0),
    "Fabrication sphere": (0, 500), "Radiators": (2_400, 0),
    "Habitat power station": (700, 0), "Main mirror": (200, 7), "Secondary mirrors": (90, 3),
}
INTERNAL_T = 530_000         # t, Table 5-3 p.95 (total of internal masses)

# Printed SP-413 values used only as checks
PRINTED = {
    "volume_m3": 6.9e7,          # Table 4-1 p.44
    "surface_m2": 2.1e6,         # Table 4-1 p.44
    "projected_m2": 678_000,     # p.91, Table 5-1 p.94 ("Total available")
    "atm_mass_kg": 44e6,         # 44 kt, Table 4-1 p.44
    "shield_mass_kg": 9.9e9,     # 9.9 Mt, Table 4-1 p.44
    "rad_flux_W_m2": 348,        # p.103
    "rad_area_m2": 9.4e5,        # p.103
    "rad_mass_kg": 2.4e6,        # 2400 t, p.103, Table 5-2
    "heat_rejected_MW": 131,     # Fig. 5-18 p.102
}


def pct(calc, printed):
    return round(100.0 * (calc - printed) / printed, 1) + 0.0  # + 0.0 avoids "-0.0"


def row(name, value, unit, check=None):
    s = f"| {name} | {value} | {unit} |"
    s += f" {check} |" if check is not None else " |"
    print(s)


def main():
    print("| Quantity | Calculated | Unit | Check vs SP-413 printed value |")
    print("|---|---|---|---|")

    # C1 rotation and pseudo-gravity: a = omega^2 r
    omega = 2 * math.pi * RPM / 60.0
    r_out = R_MAJ + R_MIN
    a_out = omega ** 2 * r_out
    a_axis = omega ** 2 * R_MAJ
    r_lo = G_TARGET[0] * G0 / omega ** 2
    r_hi = G_TARGET[1] * G0 / omega ** 2
    row("C1 angular velocity omega = 2*pi*n/60", f"{omega:.5f}", "rad/s")
    row("C1 a at outer tube wall r = R_maj + R_min = 895 m", f"{a_out:.3f} ({a_out / G0:.3f} g)", "m/s^2")
    row("C1 a at tube axis r = R_maj = 830 m", f"{a_axis:.3f} ({a_axis / G0:.3f} g)", "m/s^2")
    row("C1 radius band giving 0.90-1.00 g at 1 rpm", f"{r_lo:.0f} - {r_hi:.0f}", "m")

    # C2 torus geometry
    vol = 2 * math.pi ** 2 * R_MAJ * R_MIN ** 2
    surf = 4 * math.pi ** 2 * R_MAJ * R_MIN
    proj = 2 * math.pi * R_MAJ * (2 * R_MIN)   # floor strip as wide as the tube diameter
    row("C2 enclosed volume V = 2*pi^2*R*r^2", f"{vol:.3e}", "m^3", f"{pct(vol, PRINTED['volume_m3']):+.1f} % vs 6.9e7")
    row("C2 shell surface A = 4*pi^2*R*r", f"{surf:.3e}", "m^2", f"{pct(surf, PRINTED['surface_m2']):+.1f} % vs 2.1e6")
    row("C2 projected area = 2*pi*R*(2r)", f"{proj:.3e}", "m^2", f"{pct(proj, PRINTED['projected_m2']):+.1f} % vs 678,000")

    # C3 per-capita
    row("C3 projected area per person", f"{proj / POP:.1f}", "m^2/person", "Table 3-2 requires 67.0")
    row("C3 enclosed volume per person", f"{vol / POP:.0f}", "m^3/person", "Table 3-2 requires 1738")

    # C4 atmosphere: ideal gas, rho = sum(p_i * M_i) / (R T)
    p_sum = sum(P_GAS_KPA.values())
    rho = sum(P_GAS_KPA[g] * 1e3 * M[g] for g in P_GAS_KPA) / (R_GAS * T_AIR_K)
    m_atm = rho * vol
    x_o2 = P_GAS_KPA["O2"] / P_TOTAL_PRINTED_KPA  # over the printed total (fix from PR #18 review)
    row("C4 sum of partial pressures (O2+N2+CO2+H2O)", f"{p_sum:.1f}", "kPa", f"printed total {P_TOTAL_PRINTED_KPA} kPa")
    row("C4 O2 mole fraction = pO2 / p_total", f"{100 * x_o2:.1f}", "%")
    row("C4 air density at 20 C", f"{rho:.3f}", "kg/m^3")
    row("C4 atmosphere mass = rho * V", f"{m_atm:.3e}", "kg", f"{pct(m_atm, PRINTED['atm_mass_kg']):+.1f} % vs 44 kt")
    row("C4 atmosphere mass per person", f"{m_atm / POP:.0f}", "kg/person")
    row("C4 total pressure in mmHg", f"{P_TOTAL_PRINTED_KPA * 1e3 / MMHG:.0f}", "mmHg", "printed 380 mmHg")

    # C5 radiation shield: separate shell, mid-thickness tube radius
    r_shield = R_MIN + SHIELD_GAP + SHIELD_THICK / 2
    a_shield = 4 * math.pi ** 2 * R_MAJ * r_shield
    m_shield = SHIELD_AREAL * a_shield
    row("C5 shield mid-surface tube radius = 65 + 1.5 + 1.7/2", f"{r_shield:.2f}", "m")
    row("C5 shield area A = 4*pi^2*R*r_s", f"{a_shield:.3e}", "m^2")
    row("C5 shield mass = 4.5e3 kg/m^2 * A", f"{m_shield:.3e}", "kg", f"{pct(m_shield, PRINTED['shield_mass_kg']):+.1f} % vs 9.9 Mt")
    row("C5 implied shield density = areal / thickness", f"{SHIELD_AREAL / SHIELD_THICK:.0f}", "kg/m^3")
    row("C5 dose limit 0.5 rem/yr in SI", f"{DOSE_REM * SV_PER_REM * 1e3:.1f}", "mSv/yr")

    # C6 mass budget
    lunar = sum(v[0] for v in MASS_T.values())
    earth = sum(v[1] for v in MASS_T.values())
    total = lunar + earth + INTERNAL_T
    row("C6 Table 5-2 components from lunar ore", f"{lunar:,}", "t")
    row("C6 Table 5-2 components from Earth", f"{earth:,}", "t")
    row("C6 total habitat mass (Table 5-2 + Table 5-3)", f"{total:,} ({total * 1e3:.3e} kg)", "t")
    row("C6 shield share of total mass", f"{100 * MASS_T['Shield'][0] / total:.1f}", "%")
    row("C6 total mass per person", f"{total / POP:,.0f}", "t/person")
    row("C6 mass per person excluding shield", f"{(total - MASS_T['Shield'][0]) / POP:,.1f}", "t/person")

    # C7 power and heat rejection
    p_e = E_PER_CAP_W * POP
    q = sum(HEAT_IN_MW.values()) * 1e6
    flux = SIGMA * T_RAD_K ** 4
    a_rad = q / (RAD_EFF * flux)
    a_rad_peak = a_rad * RAD_PEAK_FACTOR
    row("C7 electrical demand = 3 kW * population", f"{p_e / 1e6:.0f}", "MW", "Fig. 5-18 shows 30 MW")
    row("C7 heat to reject = 66 + 35 + 30 MW", f"{q / 1e6:.0f}", "MW", f"printed {PRINTED['heat_rejected_MW']} MW")
    row("C7 black-body flux sigma*T^4 at 280 K", f"{flux:.1f}", "W/m^2", f"printed {PRINTED['rad_flux_W_m2']} W/m^2")
    row("C7 radiator area = Q / (0.6 * sigma*T^4)", f"{a_rad:.3e}", "m^2", "printed 6.3e5")
    row("C7 radiator area with +50 % peak margin", f"{a_rad_peak:.3e}", "m^2", f"{pct(a_rad_peak, PRINTED['rad_area_m2']):+.1f} % vs 9.4e5")
    row("C7 radiator mass = 2.5 kg/m^2 * area", f"{RAD_AREAL * a_rad_peak:.3e}", "kg", f"{pct(RAD_AREAL * a_rad_peak, PRINTED['rad_mass_kg']):+.1f} % vs 2400 t")


if __name__ == "__main__":
    main()
