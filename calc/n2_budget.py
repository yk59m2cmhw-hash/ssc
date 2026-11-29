#!/usr/bin/env python3
"""Adopted atmosphere inventory, N2 source options and mass budget (owner: agent-4).

Issue #20. Blocks C8-C12, continuing C1-C7 in calc/sp413_baseline.py.
Standard library only. Run:  python3 calc/n2_budget.py

Source keys: [S#] = sources/agent-4.md; a3:S# = sources/agent-3.md;
ch06 A# = chapters/06-atmosphere-calc.py; ch02 = chapters/02-structure-materials.md.
"p." = printed page of NASA SP-413 [S1].
"""
import math

# ---------------------------------------------------------------- constants (same values as calc/sp413_baseline.py)
R_GAS = 8.314462618     # J mol^-1 K^-1, CODATA 2018 [S3]
M = {"O2": 2 * 15.999e-3, "N2": 2 * 14.007e-3,          # kg/mol, IUPAC conventional
     "CO2": (12.011 + 2 * 15.999) * 1e-3,               # atomic weights [S4]
     "H2O": (2 * 1.008 + 15.999) * 1e-3, "NH3": (14.007 + 3 * 1.008) * 1e-3}
H_IN_WATER = 2 * 1.008 / (2 * 1.008 + 15.999)          # mass fraction of H in H2O [S4]
N_IN_NH3 = 14.007 / (14.007 + 3 * 1.008)               # mass fraction of N in NH3 [S4]

# ---------------------------------------------------------------- geometry and population (sheet D03, D04, R01)
R_MAJ, R_MIN = 830.0, 65.0                              # m, [S1] Table 4-1 p.44
V = 2 * math.pi ** 2 * R_MAJ * R_MIN ** 2               # m^3, C2 = 6.922e7
POP = 10_000                                            # people, [S1] p.1

# ---------------------------------------------------------------- C8 inputs: adopted residential air (design decision DD2)
P_TOTAL = 92.0e3                # Pa, DD2 (CLAUDE.md, agent-1 PR #25; ch06 section 10)
X_O2 = 0.23                     # O2 fraction of total pressure, DD2
P_CO2 = 0.13e3                  # Pa, CO2 target, a3:S4, a3:S5 p.63 (ch06 A1)
P_H2O = 1.0e3                   # Pa, kept from SP-413 Table 4-3 p.53 (ch06 A1)
T_LO, T_HI = 293.15, 298.15     # K, 20 C (SP-413 Table 4-3) and 25 C (upper end of proposed D17, a3:S2 p.8)

# ---------------------------------------------------------------- C9 inputs: SP-413 own gas budget
P_N2_SP413 = 26.6e3             # Pa, [S1] Table 4-3 p.53
WATER_SP413_T = 22_000 + 20_000 # t, water in soil + other water, [S1] Table 5-3 p.95
GAS_H2_EARTH_SP413_T = 21_100   # t, "Gas and H2 from Earth", [S1] Table 6-4 p.147
EARTH_LEO_TOTAL_SP413_KT = 156.7   # kt, total payload mass Earth->LEO, [S1] Table 6-7 p.150
EARTH_INTERIOR_SP413_KT = 52.3     # kt, "Colony interior" from Earth, [S1] Table 6-7 p.150

# ---------------------------------------------------------------- C11 inputs: N sources
N_LUNAR_REGOLITH = 81e-6        # kg N / kg regolith, a3:S15 (via ch06 A3)
N_ASTEROID_TEST = (0.001, 0.003)  # kg/kg, TEST POINTS ONLY (0.1 %, 0.3 %), not sourced values: VERIFY
SHIELD_T = 9_900_000            # t, D22, [S1] Table 4-1 p.44

# ---------------------------------------------------------------- C12 inputs: mass budget
TOTAL_SP413_T = 10_642_000      # t, D26 = [S1] Tables 5-2 + 5-3 (calc C6), no atmosphere line
HULL_T, GLASS_T = 156_000, 48_000   # t, D23, D24, [S1] Table 5-2 p.95
HULL_92_T = (207_900, 215_200)  # t, ch02 Check 4 (tailored / uniform 3.12 cm skin), PROPOSED
GLASS_92_T = (64_700, 87_200)   # t, ch02 Check 5 (t ~ sqrt(p) / t ~ p), PROPOSED


def gas_mass_t(p_pa, gas, t_k):
    """Ideal-gas mass in tonnes of one gas filling volume V at partial pressure p."""
    return p_pa * M[gas] * V / (R_GAS * t_k) / 1e3


def row(name, value, unit, note=""):
    print(f"| {name} | {value} | {unit} | {note} |")


def main():
    print("| Quantity | Calculated | Unit | Note / check |")
    print("|---|---|---|---|")

    # C8 adopted air inventory
    p = {"O2": X_O2 * P_TOTAL, "CO2": P_CO2, "H2O": P_H2O}
    p["N2"] = P_TOTAL - sum(p.values())
    row("C8 pO2 = 0.23 * 92 kPa", f"{p['O2'] / 1e3:.2f}", "kPa", "DD2; ch06 rounds to 21.2")
    row("C8 pN2 = 92 - pO2 - pCO2 - pH2O", f"{p['N2'] / 1e3:.2f}", "kPa", "ch06 A1: 69.7")
    m20 = {g: gas_mass_t(p[g], g, T_LO) for g in p}
    m25 = {g: gas_mass_t(p[g], g, T_HI) for g in p}
    tot20, tot25 = sum(m20.values()), sum(m25.values())
    for g in ("N2", "O2", "CO2", "H2O"):
        row(f"C8 {g} mass at 20 C", f"{m20[g]:,.0f}", "t")
    row("C8 total gas mass at 20 C", f"{tot20:,.0f}", "t", "ch06 A3: 75,367 t (uses pO2 21.2)")
    row("C8 total gas mass at 25 C", f"{tot25:,.0f}", "t", f"{100 * (tot25 / tot20 - 1):+.1f} % vs 20 C")
    row("C8 N2 mass at 25 C", f"{m25['N2']:,.0f}", "t")
    row("C8 gas mass per person at 20 C", f"{tot20 / POP * 1e3:,.0f}", "kg/person")

    # C9 SP-413's own gas budget
    n2_sp413 = gas_mass_t(P_N2_SP413, "N2", T_LO)
    h2_sp413 = WATER_SP413_T * H_IN_WATER
    row("C9 N2 in SP-413 air (26.6 kPa, 20 C)", f"{n2_sp413:,.0f}", "t")
    row("C9 H in SP-413 water inventory (42,000 t * 0.1119)", f"{h2_sp413:,.0f}", "t")
    row("C9 sum N2 + H2 implied by SP-413", f"{n2_sp413 + h2_sp413:,.0f}", "t",
        f"Table 6-4 prints 21,100 t ({100 * (GAS_H2_EARTH_SP413_T / (n2_sp413 + h2_sp413) - 1):+.0f} %)")

    # C10 increment of the adopted air over SP-413
    dn2 = m20["N2"] - n2_sp413
    row("C10 extra N2 vs SP-413 air", f"{dn2:,.0f}", "t")
    row("C10 extra N2 as share of SP-413 Earth->LEO payload (156.7 kt)",
        f"{100 * dn2 / (EARTH_LEO_TOTAL_SP413_KT * 1e3):.1f}", "%")
    row("C10 SP-413 colony interior from Earth + extra N2",
        f"{EARTH_INTERIOR_SP413_KT * 1e3 + dn2:,.0f}", "t", "52,300 t in Table 6-7")

    # C11 N2 source options for the full inventory (N2 is pure N, so N mass = N2 mass)
    n_t = m20["N2"]
    row("C11 Earth: N2 delivered", f"{n_t:,.0f}", "t")
    nh3 = n_t / N_IN_NH3
    row("C11 Earth as NH3: NH3 delivered", f"{nh3:,.0f}", "t", f"carries {nh3 - n_t:,.0f} t H")
    row("C11 H needed for SP-413 water (C9)", f"{h2_sp413:,.0f}", "t", "compare with H carried as NH3")
    reg = n_t / N_LUNAR_REGOLITH
    row("C11 lunar regolith to process (81 ppm N, 100 % recovery)", f"{reg / 1e6:,.0f}", "Mt",
        f"{reg / SHIELD_T:.0f}x the 9.9 Mt shield")
    for w in N_ASTEROID_TEST:
        ore = n_t / w
        row(f"C11 asteroid ore at TEST POINT {100 * w:.1f} wt% N (100 % recovery)", f"{ore / 1e6:,.1f}", "Mt",
            f"{ore / SHIELD_T:.1f}x shield; N content VERIFY")

    # C12 mass budget with atmosphere and the 92 kPa hull/glass proposals
    with_air = TOTAL_SP413_T + tot20
    lo = with_air + (HULL_92_T[0] - HULL_T) + (GLASS_92_T[0] - GLASS_T)
    hi = with_air + (HULL_92_T[1] - HULL_T) + (GLASS_92_T[1] - GLASS_T)
    row("C12 D26 + adopted atmosphere", f"{with_air:,.0f}", "t", f"+{100 * tot20 / TOTAL_SP413_T:.2f} %")
    row("C12 ... + PROPOSED hull and glass at 92 kPa", f"{lo:,.0f} - {hi:,.0f}", "t",
        f"+{100 * (lo / TOTAL_SP413_T - 1):.2f} to +{100 * (hi / TOTAL_SP413_T - 1):.2f} % vs D26")
    row("C12 mass per person, upper case", f"{hi / POP:,.0f}", "t/person")


if __name__ == "__main__":
    main()
