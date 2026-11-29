#!/usr/bin/env python3
"""Atmosphere trade calculations for chapter 06 (issue #9, agent-3).

Run:  python3 chapters/06-atmosphere-calc.py
Prints markdown tables that are pasted into chapters/06-atmosphere.md (blocks A1-A9).
Standard library only. Every input has a source tag; [S#] = sources/agent-3.md,
D##/R## = calc/design-parameters.md v0.1 (PR #18, BASELINE values from NASA SP-413).
This file sits in chapters/ because agent-3 may not edit calc/ (CLAUDE.md ownership).
agent-4 may move it to calc/ if preferred.
"""
import math

# ---------- constants ----------
R_GAS = 8.314462618        # J/(mol K)                CODATA 2018 [S18]
KPA_PER_MMHG = 0.133322387  # kPa per mmHg            NIST SP 811 [S18]
KPA_PER_PSI = 6.894757      # kPa per psi             NIST SP 811 [S18]
M = {"O2": 31.998e-3, "N2": 28.014e-3, "CO2": 44.009e-3, "H2O": 18.015e-3}  # kg/mol, CIAAW [S18]
G0 = 9.81                   # m/s^2, value that reproduces SP-413 eq. (2) result 2.08 cm [S1] p.111

# ---------- habitat (SP-413 Stanford torus baseline) ----------
POP = 10_000                # people            R01, [S1] p.1
R_MAJ = 830.0               # m                  D03, [S1] Table 4-1 p.44
R_MIN = 65.0                # m                  D04
VOL = 2 * math.pi**2 * R_MAJ * R_MIN**2   # m^3, torus volume (agent-4 C2 gives 6.922e7)
AREA_SHELL = 4 * math.pi**2 * R_MAJ * R_MIN  # m^2, torus shell area
T_AIR = 293.15              # K (20 C)           D17, [S1] Table 4-3 p.53
TOTAL_HABITAT_MASS_T = 10_642_000   # t          D26 (agent-4 C6)
EARTH_IMPORT_T = 510        # t                  D27 (agent-4 C6, Table 5-2 items only)

# SP-413 hull formula inputs, [S1] p.111
SIGMA_W = 200e6             # Pa working stress, aluminium
RHO_AL = 2700.0             # kg/m^3
P_G = 7.66e3                # Pa, "equivalent pressure of pseudogravity" (530 kt internal mass)
P0_SP413_HULL = 51.7e3      # Pa, pressure SP-413 used in the hull formula (Table 4-3 says 50.8 kPa)

# physiology
P_H2O_BODY = 6.27           # kPa, water vapour in lungs at 37 C [S3] p.3 (47 mmHg)
PIO2_NORMOXIA = (145, 155)  # mmHg, NASA-STD-3001 V2 6003 target [S3] p.10
PIO2_MILD_HYPOXIA = 127     # mmHg, indefinite with monitoring [S3] p.10
SUIT_P = 4.3 * KPA_PER_PSI  # kPa, ISS EVA suit [S3] p.12
FO2_OSHA = 23.5             # % by volume, "oxygen enriched" above this [S10]
FO2_ISS_MAX = 24.1          # % ISS max O2 concentration [S8] p.1; [S6] sec 7.1.3.2 (not used in tables)
FO2_MATERIALS_30 = 30.0     # % worst case materials qualified (Shuttle/ISS airlock, 10.2 psia) [S6]

# metabolic loads per person per day, BVAD Table 4-1 nominal [S5] p.63
O2_KG_PD = 0.90
CO2_KG_PD = 1.08
CO2_CREW_LIMIT_KPA = 3 * KPA_PER_MMHG  # 0.40 kPa, NASA-STD-3001 V2 6004 [S4]
CO2_PLANT_NOMINAL_KPA = 0.13           # kPa, BVAD Table 4-1 "accepted optimum for plant growth" [S5]

# ISS hardware capacities
CDRA_PERSONS = 6            # person-equivalents per CDRA (both beds) [S4] p.8
TAS_KG_PD = 3.7             # kg CO2/day at 2 mmHg, Thermal Amine Scrubber [S4] p.10

# leak scenario: hole 1 m in diameter, SP-413 p.13
HOLE_D = 1.0                # m
CD = 1.0                    # discharge coefficient, 1.0 = fastest leak (conservative)
GAMMA = 1.4                 # diatomic gas

# US Standard Atmosphere 1976, troposphere [S16]: P = P0 (1 - L h / T0)^(g0 M / (R L))
P_SL = 101.325
T0_STD, L_STD = 288.15, 0.0065
EXP_STD = 9.80665 * 0.0289644 / (8.3144598 * 0.0065)   # = 5.2559

# NIST Antoine parameters for water, 344-373 K (Bridgeman & Aldrich 1964) [S17]
ANT_A, ANT_B, ANT_C = 5.08354, 1663.125, -45.622        # log10(P/bar) = A - B/(T + C)
ANT_LOW = (5.40221, 1838.675, -31.737)                   # 273-303 K set, same source [S17]

# ---------- options: partial pressures in kPa ----------
psi = KPA_PER_PSI
OPTIONS = {
    # name: (O2, CO2, H2O, total)  -> N2 is the balance
    "A Earth sea level / ISS": (21.2, 0.13, 1.0, 101.325),                        # [S3] p.2, p.8
    "B SP-413 baseline": (22.7, 0.4, 1.0, 50.8),                                  # [S1] Table 4-3 p.53
    "C NASA Exploration 8.2 psia/34%": (0.34 * 8.2 * psi, 0.13, 1.0, 8.2 * psi),  # [S7] pp.36-37, [S5] p.61
    "D Shuttle staged 10.2 psia/26.5%": (0.265 * 10.2 * psi, 0.13, 1.0, 10.2 * psi),  # [S7] p.1, p.37, [S5] p.61
    "E Proposed 92 kPa / 23% O2": (21.2, 0.13, 1.0, 92.0),                        # this calc, A9
}


def eaa_m(pio2_kpa):
    """Equivalent air altitude: altitude where breathing air (20.95 % O2) gives the same PIO2."""
    p_eq = pio2_kpa / 0.2095 + P_H2O_BODY
    return T0_STD / L_STD * (1 - (p_eq / P_SL) ** (1 / EXP_STD))


def boil_c(p_kpa):
    return ANT_B / (ANT_A - math.log10(p_kpa / 100.0)) - ANT_C - 273.15


def hull(p0_pa):
    t_m = p0_pa * R_MIN / SIGMA_W
    t_h = ((p0_pa / 2) * (R_MIN / R_MAJ) + P_G / math.pi) * R_MAJ / (SIGMA_W - RHO_AL * G0 * R_MAJ)
    t = max(t_m, t_h)
    mass_t = AREA_SHELL * t * RHO_AL / 1000
    return t_m, t_h, t, mass_t


def gas_mass(pp_kpa, gas):
    return pp_kpa * 1e3 * M[gas] / (R_GAS * T_AIR) * VOL   # kg


def leak_tau_s(pp):
    """Isothermal choked-flow blow-down time constant (s): p(t) = p0 exp(-t/tau)."""
    tot = sum(pp.values())
    m_mix = sum(pp[g] * M[g] for g in pp) / tot
    r_s = R_GAS / m_mix
    crit = (2 / (GAMMA + 1)) ** ((GAMMA + 1) / (2 * (GAMMA - 1)))
    area = math.pi * HOLE_D**2 / 4
    return VOL / (CD * area * math.sqrt(GAMMA * r_s * T_AIR) * crit)


def row(*cells):
    print("| " + " | ".join(str(c) for c in cells) + " |")


def main():
    print(f"Torus volume V = {VOL:.4e} m^3; shell area = {AREA_SHELL:.4e} m^2\n")

    # A1 composition and physiology
    print("### A1 Composition, hypoxia and fire indicators\n")
    row("Option", "Total kPa", "pO2 kPa", "pN2 kPa", "O2 mole %", "PIO2 mmHg", "EAA m",
        "> 23.5 % (OSHA)?", "pN2 / suit (R)")
    row(*["---"] * 9)
    res = {}
    for name, (o2, co2, h2o, tot) in OPTIONS.items():
        n2 = tot - o2 - co2 - h2o
        fo2 = o2 / tot
        fio2_dry = o2 / (tot - h2o)
        pio2 = (tot - P_H2O_BODY) * fio2_dry
        pio2_mm = pio2 / KPA_PER_MMHG
        res[name] = dict(o2=o2, co2=co2, h2o=h2o, tot=tot, n2=n2, fo2=fo2, fio2=fio2_dry, pio2=pio2)
        row(name, f"{tot:.1f}", f"{o2:.1f}", f"{n2:.1f}", f"{100*fo2:.1f}", f"{pio2_mm:.0f}",
            f"{eaa_m(pio2):.0f}" if eaa_m(pio2) > 0 else "<= 0 (sea level)", "yes" if 100 * fo2 > FO2_OSHA else "no", f"{n2/SUIT_P:.2f}")
    print(f"\nNormoxia target PIO2 {PIO2_NORMOXIA[0]}-{PIO2_NORMOXIA[1]} mmHg; mild-hypoxia limit "
          f"{PIO2_MILD_HYPOXIA} mmHg. Suit pressure {SUIT_P:.1f} kPa.")
    # check EAA method against NASA/TM-2013-217377 Table 5 (8.2/34 -> 1213 m; 8.0/32 -> 1880 m)
    for p_psi, f, ref in ((8.2, 0.34, 1213), (8.0, 0.32, 1880)):
        pio2 = (p_psi * psi - P_H2O_BODY) * f
        print(f"EAA check {p_psi}/{int(f*100)}: PIO2 {pio2/KPA_PER_MMHG:.1f} mmHg, EAA {eaa_m(pio2):.0f} m "
              f"vs NASA {ref} m ({100*(eaa_m(pio2)-ref)/ref:+.1f} %)")

    # A2 hull
    print("\n### A2 Hull skin thickness and mass vs pressure (SP-413 eqs. 1-2, p.111)\n")
    tm, th, t, mass = hull(P0_SP413_HULL)
    print(f"Reproduce SP-413 at 51.7 kPa: t_m = {100*tm:.2f} cm (printed 1.68), t_h = {100*th:.2f} cm "
          f"(printed 2.08), M = {mass:,.0f} t (printed 120,000 t)\n")
    base_mass = hull(OPTIONS["B SP-413 baseline"][3] * 1e3)[3]
    row("Option", "t_m cm", "t_h cm", "governing", "skin mass t", "delta vs B, t", "delta % of total habitat")
    row(*["---"] * 7)
    for name, r in res.items():
        tm, th, t, mass = hull(r["tot"] * 1e3)
        res[name]["hull_t"] = mass
        row(name, f"{100*tm:.2f}", f"{100*th:.2f}", "t_m" if tm >= th else "t_h", f"{mass:,.0f}",
            f"{mass-base_mass:+,.0f}", f"{100*(mass-base_mass)/TOTAL_HABITAT_MASS_T:+.2f}")
    # crossover pressure where t_m = t_h
    denom = SIGMA_W - RHO_AL * G0 * R_MAJ
    p_x = (P_G / math.pi * R_MAJ / denom) / (R_MIN / SIGMA_W - R_MIN / 2 / denom)
    print(f"\nCrossover: above {p_x/1e3:.1f} kPa the pressure-only term t_m governs (skin mass then rises "
          f"linearly with pressure).")

    # A3 gas inventory
    print("\n### A3 Gas inventory for V = 6.92e7 m^3 at 20 C (ideal gas)\n")
    row("Option", "N2 t", "O2 t", "total gas t", "kg/person", "N2 vs SP-413 Earth import list (510 t)",
        "air density kg/m^3")
    row(*["---"] * 7)
    for name, r in res.items():
        n2m = gas_mass(r["n2"], "N2") / 1e3
        o2m = gas_mass(r["o2"], "O2") / 1e3
        tot_m = n2m + o2m + (gas_mass(r["co2"], "CO2") + gas_mass(r["h2o"], "H2O")) / 1e3
        res[name].update(n2m=n2m, o2m=o2m)
        row(name, f"{n2m:,.0f}", f"{o2m:,.0f}", f"{tot_m:,.0f}", f"{tot_m*1e3/POP:,.0f}",
            f"{n2m/EARTH_IMPORT_T:.0f} x", f"{tot_m*1e3/VOL:.3f}")
    lunar_n_ppm = 81   # [S15] Table 1 (Fegley & Swindle 1993)
    n2_e = res["E Proposed 92 kPa / 23% O2"]["n2m"]
    print(f"\nRegolith to process for option E nitrogen at {lunar_n_ppm} ppm N, 100 % extraction: "
          f"{n2_e*1e3/(lunar_n_ppm*1e-6)/1e9:,.0f} Mt (shield is 9.9 Mt, D22)")

    # A4 water boiling point
    print("\n### A4 Boiling point of water (NIST Antoine, 344-373 K)\n")
    row("Option", "Total kPa", "boils at C")
    row(*["---"] * 3)
    for name, r in res.items():
        row(name, f"{r['tot']:.1f}", f"{boil_c(r['tot']):.1f}")

    print("\nRelative humidity at pH2O = 1.0 kPa (NIST Antoine, 273-303 K):")
    for t_c in (20, 22, 25):
        a_, b_, c_ = ANT_LOW
        p_sat = 10 ** (a_ - b_ / (t_c + 273.15 + c_)) * 100
        print(f"  {t_c} C: p_sat = {p_sat:.2f} kPa, RH = {100 * 1.0 / p_sat:.0f} %")

    # A5 buffers if life support stops
    print("\n### A5 Buffer time if all CO2 removal or all O2 supply stops (whole torus, well mixed)\n")
    co2_rate = POP * CO2_KG_PD / M["CO2"] * R_GAS * T_AIR / VOL / 1e3   # kPa/day
    o2_rate = POP * O2_KG_PD / M["O2"] * R_GAS * T_AIR / VOL / 1e3      # kPa/day
    days_co2 = (CO2_CREW_LIMIT_KPA - CO2_PLANT_NOMINAL_KPA) / co2_rate
    print(f"CO2 rise {co2_rate*1e3:.1f} Pa/day; from {CO2_PLANT_NOMINAL_KPA} to {CO2_CREW_LIMIT_KPA:.2f} kPa "
          f"(3 mmHg) in {days_co2:.0f} days (same for every option)")
    print(f"O2 drawdown {o2_rate*1e3:.1f} Pa/day\n")
    row("Option", "days until PIO2 = 127 mmHg (O2 supply stopped)")
    row("---", "---")
    for name, r in res.items():
        # find pO2 where PIO2 hits 127 mmHg; total pressure falls with O2
        lo, hi = 0.0, r["o2"]
        for _ in range(60):
            mid = (lo + hi) / 2
            tot = r["tot"] - (r["o2"] - mid)
            pio2 = (tot - P_H2O_BODY) * mid / (tot - r["h2o"])
            lo, hi = (mid, hi) if pio2 < PIO2_MILD_HYPOXIA * KPA_PER_MMHG else (lo, mid)
        days = (r["o2"] - hi) / o2_rate
        row(name, f"{days:.0f}" if days > 0 else "0 (already at or below limit)")

    # A6 leak
    print("\n### A6 Leak through a 1 m diameter hole (SP-413 p.13 scenario), isothermal, Cd = 1\n")
    row("Option", "tau h", "60 % lost, h", "PIO2 reaches 127 mmHg, h")
    row(*["---"] * 4)
    for name, r in res.items():
        pp = {"O2": r["o2"], "N2": r["n2"], "CO2": r["co2"], "H2O": r["h2o"]}
        tau = leak_tau_s(pp)
        p_star = P_H2O_BODY + PIO2_MILD_HYPOXIA * KPA_PER_MMHG / r["fio2"]
        t_hyp = tau * math.log(r["tot"] / p_star) / 3600 if r["tot"] > p_star else 0
        row(name, f"{tau/3600:.0f}", f"{tau*math.log(1/0.4)/3600:.0f}", f"{t_hyp:.0f}")

    # A7 CO2 removal scale
    print("\n### A7 Scale of physico-chemical CO2 removal for the whole population\n")
    co2_day = POP * CO2_KG_PD
    print(f"CO2 produced: {co2_day/1e3:.1f} t/day; ISS CDRA-equivalents: {POP/CDRA_PERSONS:,.0f}; "
          f"TAS units at 3.7 kg/day: {co2_day/TAS_KG_PD:,.0f}")
    o2_day = POP * O2_KG_PD
    print(f"O2 consumed: {o2_day/1e3:.1f} t/day; with ISS Sabatier loop (~50 % O2 recovery) "
          f"make-up O2 = {0.5*o2_day/1e3:.1f} t/day = {0.5*o2_day*365/1e3:,.0f} t/yr")

    # A8 constraint solution
    print("\n### A8 Lowest total pressure meeting C1 (PIO2 >= 145 mmHg) and C2 (O2 <= 23.5 %)\n")
    for f in (0.235, 0.230):
        p_min = P_H2O_BODY + PIO2_NORMOXIA[0] * KPA_PER_MMHG / f   # dry fraction ~ total fraction here
        print(f"O2 fraction {100*f:.1f} %: P_min = {p_min:.1f} kPa ({p_min/P_SL:.3f} atm), pO2 = {f*p_min:.1f} kPa")

    # A9 recommended point
    r = res["E Proposed 92 kPa / 23% O2"]
    print("\n### A9 Option E check\n")
    print(f"O2 {100*r['fo2']:.1f} % (margin {FO2_OSHA-100*r['fo2']:.1f} points to 23.5 %), PIO2 "
          f"{r['pio2']/KPA_PER_MMHG:.0f} mmHg (normoxia band 145-155), total {r['tot']} kPa within 34.5-103 kPa")
    a = res["A Earth sea level / ISS"]
    print(f"Savings vs A: N2 {a['n2m']-r['n2m']:,.0f} t ({100*(a['n2m']-r['n2m'])/a['n2m']:.0f} %), "
          f"hull {a['hull_t']-r['hull_t']:,.0f} t")
    b = res["B SP-413 baseline"]
    print(f"Extra vs B: N2 {r['n2m']-b['n2m']:+,.0f} t, hull {r['hull_t']-b['hull_t']:+,.0f} t, "
          f"sum {(r['n2m']-b['n2m'])+(r['hull_t']-b['hull_t']):+,.0f} t = "
          f"{100*((r['n2m']-b['n2m'])+(r['hull_t']-b['hull_t']))/TOTAL_HABITAT_MASS_T:+.2f} % of total habitat mass")


if __name__ == "__main__":
    main()
