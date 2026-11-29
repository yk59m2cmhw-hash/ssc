#!/usr/bin/env python3
"""Water and waste loop calculations for chapter 07 (issue #10, agent-3).

Run:  python3 chapters/07-water-waste-calc.py
Prints the blocks W1-W9 that are pasted into chapters/07-water-waste.md.
Standard library only. [S#] = sources/agent-3.md; D##/R##/C## = calc/design-parameters.md
v0.2 and agent-4 calcs. Adopted air: DD2 = 92 kPa, 23 % O2, pH2O 1.0 kPa (D11-D15).
"""
import math

# ---------- settlement ----------
POP = 10_000                    # R01, [S1] p.1
VOL = 2 * math.pi**2 * 830 * 65**2   # m^3, torus volume (D09, agent-4 C2) = 6.922e7
T_AIR = 293.15                  # K, 20 C (D17 lower bound)
P_H2O = 1.0                     # kPa, D15 (ADOPTED)
CROP_AREA = 44.2                # m^2/person, SP-413 Table 5-4 p.98 (R12 = 44)
R_GAS, M_H2O = 8.314462618, 18.015e-3   # [S18]
M_H2, M_O = 2.016e-3, 15.999e-3

# ---------- human water balance, BVAD Table 3-31 p.58 [S5] (kg per crewmember-day) ----------
HUMAN_IN = {"drinking water": 3.217, "water in food": 0.760, "metabolic water": 0.490}
HUMAN_OUT = {"urine water": 1.420, "fecal water": 0.101, "respiration + perspiration": 2.946}

# ---------- domestic service levels, kg/person/day ----------
BVAD_MATURE = {  # BVAD Table 4-20 p.72, "Mature Planetary Base"
    "drinking": 2.00, "food rehydration": 0.50, "urinal flush": 0.50, "personal hygiene": 0.40,
    "shower (1/week)": 1.08, "laundry": 1.10, "dish wash": 3.54}
HAND_WASH = 4.08                # BVAD Table 4-21 p.73 (planetary base hygiene wastewater)
LEVELS = {
    "ISS (no shower, no laundry)": 2.50 + 0.30 + 0.40,   # Table 4-20 p.72 ISS column, without payload water
    "BVAD mature planetary base": sum(BVAD_MATURE.values()),
    "Devon Island Mars analog (measured)": 11.42,           # Table 4-20 p.72
    "BVAD base + daily shower + hand wash": sum(BVAD_MATURE.values()) - 1.08 + 7 * 1.08 + HAND_WASH,
    "SP-413 colony (10 potable + 50 other)": 60.0,          # [S1] Fig. 5-15 p.100
    "US single-family home, indoor": 138 / 2.65 * 3.785411784,   # [S19] 138 gal/household/day, 2.65 people (VERIFY)
}
DESIGN_LEVEL = "SP-413 colony (10 potable + 50 other)"

# ---------- plants ----------
TRANSPIRATION = 4.00            # kg/m^2/day, BVAD Table 4-20 p.72 mature base biomass water
TRANSP_RANGE = (1.24, 11.79)    # kg/m^2/day, BVAD Table 4-91 p.174 (celery ... wheat)
SP413_CONDENSED = 173.753       # kg/person/day, [S1] Fig. 5-16 p.101
SP413_EVT = 164.9               # kg/person/day, [S1] Fig. 5-16 p.101 (Fig. 5-15: 165)

# ---------- recovery rates (fraction of wastewater returned as water) ----------
# (the ISS urine processor alone recovers 85 % of urine water [S21] p.5; not applied to all wastewater)
RECOVERY = {
    "ISS total before BPA": 0.935,          # [S20] "between 93 and 94%"
    "ISS total with BPA (2023)": 0.98,      # [S20]
}

# ---------- water inventory and hydrogen ----------
SP413_WATER_T = 22_000 + 20_000          # t, [S1] Table 5-3 p.95 (soil water + other)
SP413_STORAGE_KG_P = 200                 # kg/person emergency + fire, [S1] p.101, Fig. 5-15
NH3_H_T = 11_973                         # t of H if the N2 (D37) is shipped as NH3, agent-4 C11
LCROSS_WT = 0.056                        # water mass fraction in Cabeus regolith, [S15] (Colaprete 2010)

# ---------- solid waste, BVAD Table 4-43 p.102 (packaged-food lunar outpost) ----------
WASTE_NO_BRINE = 1.49     # kg/CM-d
WASTE_FECES = 0.14
WASTE_BRINE = 0.41

# ---------- NIST Antoine 273-303 K for water [S17] ----------
ANT = (5.40221, 1838.675, -31.737)


def p_sat_kpa(t_k):
    a, b, c = ANT
    return 10 ** (a - b / (t_k + c)) * 100


def latent_heat_j_per_kg(t_k):
    """Clausius-Clapeyron (ideal vapour) from the Antoine fit: L = R T^2 dlnP/dT / M."""
    a, b, c = ANT
    dlnp_dt = math.log(10) * b / (t_k + c) ** 2
    return R_GAS * t_k**2 * dlnp_dt / M_H2O


def vapour_mass_t(p_kpa):
    return p_kpa * 1e3 * M_H2O * VOL / (R_GAS * T_AIR) / 1e3


def row(*c):
    print("| " + " | ".join(str(x) for x in c) + " |")


def main():
    # W1
    print("### W1 Human water balance (BVAD Table 3-31), kg/person/day\n")
    row("In", "kg", "Out", "kg"); row("---", "---", "---", "---")
    ins, outs = list(HUMAN_IN.items()), list(HUMAN_OUT.items())
    for (a, x), (b, y) in zip(ins, outs):
        row(a, f"{x:.3f}", b, f"{y:.3f}")
    si, so = sum(HUMAN_IN.values()), sum(HUMAN_OUT.values())
    row("**total in**", f"{si:.3f}", "**total out**", f"{so:.3f}")
    print(f"\nBalance in - out = {si - so:+.3f} kg/person/day")

    # W2
    print("\n### W2 Domestic water service levels\n")
    row("Level", "kg/person/day", "t/day for 10,000", "x ISS")
    row("---", "---", "---", "---")
    iss = LEVELS["ISS (no shower, no laundry)"]
    for k, v in LEVELS.items():
        row(("**" + k + "** (design)") if k == DESIGN_LEVEL else k, f"{v:.1f}", f"{v*POP/1e3:,.0f}", f"{v/iss:.1f}")

    # W3 loop
    dom = LEVELS[DESIGN_LEVEL]
    drink = HUMAN_IN["drinking water"]
    black = HUMAN_OUT["urine water"] + HUMAN_OUT["fecal water"]
    vapour_h = HUMAN_OUT["respiration + perspiration"]
    waste_w = dom - drink + black
    transp = TRANSPIRATION * CROP_AREA
    cond = transp + vapour_h
    irrig_need = transp
    print("\n### W3 Dual water loop per person per day (design level, crops as in SP-413)\n")
    row("Stream", "kg/person/day", "t/day (10,000)", "Basis")
    row("---", "---", "---", "---")
    for name, val, basis in (
        ("Domestic supply (potable quality)", dom, "W2 design level"),
        ("  of which drunk", drink, "BVAD T3-31"),
        ("Wastewater to treatment = supply - drunk + urine + feces water", waste_w, "W1"),
        ("Crop transpiration = 4.00 kg/m2/d x 44.2 m2", transp, "BVAD T4-20; SP-413 T5-4"),
        ("Human respiration + perspiration vapour", vapour_h, "BVAD T3-31"),
        ("Condensate from dehumidifiers = transpiration + human vapour", cond, "sum"),
        ("Condensate surplus after domestic supply", cond - dom, "sum"),
        ("Irrigation needed (= transpiration)", irrig_need, "steady state"),
        ("Irrigation available = surplus + treated wastewater (r = 1)", cond - dom + waste_w, "sum"),
    ):
        row(name, f"{val:.1f}", f"{val*POP/1e3:,.0f}", basis)
    print(f"\nCondensate / domestic demand = {cond/dom:.1f} x. Check vs SP-413: condensed {SP413_CONDENSED:.1f} "
          f"kg/p/d ({100*(cond-SP413_CONDENSED)/SP413_CONDENSED:+.1f} %), plant E+T {SP413_EVT:.1f} "
          f"({100*(transp-SP413_EVT)/SP413_EVT:+.1f} %).")
    print(f"Transpiration range over BVAD crops {TRANSP_RANGE[0]}-{TRANSP_RANGE[1]} kg/m2/d -> "
          f"{TRANSP_RANGE[0]*CROP_AREA:.0f}-{TRANSP_RANGE[1]*CROP_AREA:.0f} kg/p/d.")
    print(f"Mismatch irrigation available - needed = {cond - dom + waste_w - irrig_need:+.2f} kg/p/d "
          f"(= food water + metabolic water: chemical water, closes through food and waste oxidation).")

    # W4 heat
    lat = latent_heat_j_per_kg(T_AIR)
    q_p = cond * lat / 86400
    print("\n### W4 Latent heat removed by the dehumidifiers\n")
    print(f"Latent heat at 20 C (Clausius-Clapeyron from NIST Antoine): {lat/1e6:.3f} MJ/kg")
    print(f"Per person: {cond:.1f} kg/d x {lat/1e6:.3f} MJ/kg = {cond*lat/1e6:.0f} MJ/d = {q_p/1e3:.2f} kW")
    print(f"Settlement: {q_p*POP/1e6:.0f} MW = {100*q_p*POP/66e6:.0f} % of sunlight into agriculture (66 MW, D32), "
          f"{100*q_p*POP/131e6:.0f} % of total waste heat (131 MW, D33)")

    # W5 humidity buffer
    m_now = vapour_mass_t(P_H2O)
    print("\n### W5 Humidity buffer if all dehumidifiers stop (whole torus, well mixed, 20 C)\n")
    print(f"Water vapour in air at {P_H2O} kPa: {m_now:.0f} t ({m_now*1e3/POP:.0f} kg/person; SP-413 Fig. 5-15: 60)")
    for label, p_lim in (("60 % RH (comfort limit, D18)", 0.60 * p_sat_kpa(T_AIR)),
                         ("100 % RH (condensation on surfaces)", p_sat_kpa(T_AIR))):
        head = vapour_mass_t(p_lim) - m_now
        hours = head / (cond * POP / 1e3) * 24
        print(f"- to {label}: p = {p_lim:.2f} kPa, headroom {head:.0f} t, reached in {hours:.1f} h")

    # W6 losses and make-up
    print("\n### W6 Make-up water if the wastewater residue is discarded (loss = (1 - r) x wastewater)\n")
    row("Recovery r", "loss kg/p/d", "make-up t/yr", "H in make-up t/yr", "years covered by spare NH3 hydrogen",
        "lunar ice regolith t/yr (5.6 wt%)")
    row(*["---"] * 6)
    h_frac = M_H2 / M_H2O
    h_initial = SP413_WATER_T * h_frac
    spare_h = NH3_H_T - h_initial
    for name, r in RECOVERY.items():
        loss = (1 - r) * waste_w
        mk = loss * POP * 365 / 1e3
        row(f"{name} ({100*r:.1f} %)", f"{loss:.2f}", f"{mk:,.0f}", f"{mk*h_frac:,.0f}",
            f"{spare_h/(mk*h_frac):.1f}", f"{mk/LCROSS_WT:,.0f}")
    print(f"\nInitial inventory {SP413_WATER_T:,} t (SP-413 Table 5-3) holds {h_initial:,.0f} t H; "
          f"NH3 delivery of the N2 brings {NH3_H_T:,} t H (agent-4 C11) -> spare H {spare_h:,.0f} t "
          f"= {spare_h/h_frac:,.0f} t of water with lunar O.")
    print("Recovery needed so that 10 years of make-up fit in the spare H: "
          f"r >= {1 - spare_h/h_frac/10/(waste_w*POP*365/1e3):.4f}")

    # W7 inventory and buffers
    print("\n### W7 Inventory and storage buffers\n")
    stor = SP413_STORAGE_KG_P * POP / 1e3
    print(f"Inventory (SP-413 Table 5-3): {SP413_WATER_T:,} t = {SP413_WATER_T*1e3/POP:,.0f} kg/person")
    print(f"Storage tank 200 kg/person = {stor:,.0f} t: {stor/(dom*POP/1e3):.1f} days of full domestic supply, "
          f"{stor/(drink*POP/1e3):.0f} days of drinking water only")

    # W8 solid waste
    print("\n### W8 Solid waste and brine (BVAD Table 4-43, packaged-food outpost; crops add inedible biomass, #11)\n")
    for name, v in (("solid waste, no brine", WASTE_NO_BRINE), ("feces (wet)", WASTE_FECES),
                    ("wastewater brine", WASTE_BRINE)):
        print(f"- {name}: {v:.2f} kg/p/d = {v*POP/1e3:.1f} t/day = {v*POP*365/1e3:,.0f} t/yr")

    # W9 settlement totals
    print("\n### W9 Settlement totals (10,000 people)\n")
    print(f"Domestic supply {dom*POP/1e3:,.0f} t/d; wastewater {waste_w*POP/1e3:,.0f} t/d; "
          f"condensate {cond*POP/1e3:,.0f} t/d; irrigation {irrig_need*POP/1e3:,.0f} t/d")


if __name__ == "__main__":
    main()
