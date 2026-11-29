#!/usr/bin/env python3
"""Chapter 11 economy: revenue-stream calculations (owner: agent-4, issue #14).

Standard library only. Run:  python3 chapters/11-economy-calc.py
Output is pasted unchanged into chapters/11-economy.md ("Key numbers").

Source keys [S#] = sources/agent-4.md. "PDF p." = page of the PDF file as downloaded;
SP-413 [S1] uses printed page numbers ("p."). Every input marked ASSUMPTION is a
scenario choice made by agent-4, not a sourced fact: the author must decide or replace it.
"""

HOURS_PER_YEAR = 365.25 * 24          # h/yr (definition)

# ---------------------------------------------------------------- E1 power satellites (SBSP)
CF_RD1 = 0.997                        # capacity factor, NASA RD1 design [S5] PDF p.53
PRICE_TERR_2050 = (0.02, 0.05)        # $/kWh, terrestrial renewables 2050 projection [S5] PDF p.8
PRICE_US_HOUSEHOLD_2022 = 0.167       # $/kWh, US household Aug 2022 [S5] PDF p.8 (citing BLS)
LCOE_EARTH_LAUNCHED = {"RD1": 0.61, "RD2": 1.59}     # $/kWh baseline [S5] PDF p.8
LAUNCH_SHARE = {"RD1": 0.71, "RD2": 0.77}            # share of lifecycle cost [S5] PDF p.8
SBSP_NASA_GW = 2.0                    # GW delivered, NASA reference systems [S5] PDF p.4
SBSP_SP413_GW = 10.0                  # GW per SSPS unit [S1] p.154
SSPS_KG_PER_KW = 6.5                  # kg/kW for a 10 GW SSPS [S1] p.74

# ---------------------------------------------------------------- E2 lunar materials and propellant
KUTTER_PRICE = {"LEO": 3000.0, "GEO": 1000.0, "lunar surface": 500.0}  # $/kg [S8] PDF p.4 (quoting Kutter)
SOWERS_DEMAND_T = 1100.0              # t/yr propellant bought on the Moon [S7] PDF p.12 (quoting Sowers)
SOWERS_PRICE = 500.0                  # $/kg [S7] PDF p.12
LAUNCH_LEO = {"Falcon 9": 2720.0, "Falcon Heavy": 1400.0}  # $/kg to LEO [S6] PDF p.1, p.3
LUNAR_MASS_T = 10_111_490             # t, SP-413 Table 5-2 lunar-ore column, calc/sp413-baseline.md C6
SETTLEMENT_SALES_T = 1100.0           # t/yr ASSUMPTION: settlement sells as much as the Sowers demand case

# ---------------------------------------------------------------- E3 visitors (tourism, private missions)
PAM_PER_PERSON_DAY = {"low": 88_000 + 2_000 + 40, "high": 164_000 + 2_000 + 1_500}  # $/person/day:
#   upmass/disposal + food + crew provisions, NASA private-astronaut pricing Table B [S9]
PAM_PER_MISSION = 4_800_000 + 5_200_000   # $/mission: integration + ISS crew time, Table B [S9]
CREW_PER_MISSION = 4                  # ASSUMPTION (typical private mission size)
STAY_DAYS = 10                        # ASSUMPTION
TRANSPORT_T_PER_PERSON = 2.2          # t/person "effective transport cost", [S1] Table 6-7 p.150 footnote
VISITORS = (100, 1000)                # visitors/yr ASSUMPTION; SP-413 moves 2,000-3,000 people/yr at peak ([S1] Table 6-7 p.150)

# ---------------------------------------------------------------- E4 research services
NASA_LEO_SPEND = 1.3e9 + 1.9e9        # $/yr: ISS ops & research + space transportation, FY2025 request [S11]
NASA_CLD = 170e6                      # $/yr Commercial LEO Development, FY2025 request [S11]
CREW_TIME_PRICE = 130_000             # $/h, NASA full-value price [S9] Table A
MARKET_SHARE = (0.10, 0.50)           # ASSUMPTION: share of a NASA-sized LEO research market captured
RESEARCH_STAFF, HOURS_EACH = 100, 1500  # ASSUMPTION: supply-side check only

# ---------------------------------------------------------------- E5 workforce
POP = 10_350                          # people, year 14 [S1] Table 4-15 p.73
EXPORT_WORKERS = 4_597                # "engaged in export activity", year 14 [S1] Table 4-15 p.73


def row(name, value, unit, note=""):
    print(f"| {name} | {value} | {unit} | {note} |")


def b(x):
    return f"{x / 1e9:,.2f}"


def main():
    print("| Quantity | Calculated | Unit | Note |")
    print("|---|---|---|---|")

    # E1
    per_gw = {p: 1e6 * HOURS_PER_YEAR * CF_RD1 * p for p in (*PRICE_TERR_2050, PRICE_US_HOUSEHOLD_2022)}
    for p, v in per_gw.items():
        row(f"E1 revenue per GW-year at {p} $/kWh (CF 0.997)", b(v), "$B/yr")
    for k in LCOE_EARTH_LAUNCHED:
        rest = LCOE_EARTH_LAUNCHED[k] * (1 - LAUNCH_SHARE[k])
        row(f"E1 {k} LCOE with launch cost removed", f"{rest:.3f}", "$/kWh",
            f"{rest / PRICE_TERR_2050[1]:.1f}-{rest / PRICE_TERR_2050[0]:.1f}x terrestrial 2050")
    row("E1 SP-413 SSPS mass, 10 GW at 6.5 kg/kW", f"{SBSP_SP413_GW * 1e6 * SSPS_KG_PER_KW / 1e3:,.0f}", "t")
    e1_lo = SBSP_NASA_GW * per_gw[PRICE_TERR_2050[0]]
    e1_hi = SBSP_SP413_GW * per_gw[PRICE_TERR_2050[1]]
    row("E1 scenario: one 2 GW unit at 0.02 $/kWh .. one 10 GW unit at 0.05 $/kWh",
        f"{b(e1_lo)} - {b(e1_hi)}", "$B/yr")

    # E2
    sowers = SOWERS_DEMAND_T * 1e3 * SOWERS_PRICE
    row("E2 Sowers case: 1,100 t/yr x 500 $/kg", b(sowers), "$B/yr", "source says $550M")
    e2_lo = SETTLEMENT_SALES_T * 1e3 * KUTTER_PRICE["lunar surface"]
    e2_hi = SETTLEMENT_SALES_T * 1e3 * KUTTER_PRICE["GEO"]
    row("E2 scenario: 1,100 t/yr at lunar-surface .. GEO price", f"{b(e2_lo)} - {b(e2_hi)}", "$B/yr")
    for k, v in LAUNCH_LEO.items():
        row(f"E2 Earth-launch cost of SP-413's lunar-ore mass to LEO ({k})",
            f"{LUNAR_MASS_T * 1e3 * v / 1e12:,.1f}", "$T", "avoided cost, LEO only")
    row("E2 ratio Kutter GEO price / Falcon Heavy LEO price", f"{KUTTER_PRICE['GEO'] / LAUNCH_LEO['Falcon Heavy']:.2f}", "-")

    # E3
    host = {k: v * STAY_DAYS + PAM_PER_MISSION / CREW_PER_MISSION for k, v in PAM_PER_PERSON_DAY.items()}
    row("E3 NASA-benchmark hosting charge, 10-day stay, 4-person mission",
        f"{host['low'] / 1e6:.2f} - {host['high'] / 1e6:.2f}", "$M/person")
    for k, v in LAUNCH_LEO.items():
        row(f"E3 transport floor to LEO, 2.2 t/person ({k})", f"{TRANSPORT_T_PER_PERSON * 1e3 * v / 1e6:.1f}", "$M/person",
            "L5 costs more (VERIFY #15)")
    e3_lo = VISITORS[0] * host["low"]
    e3_hi = VISITORS[1] * host["high"]
    row("E3 scenario: 100 visitors at low charge .. 1,000 at high charge", f"{b(e3_lo)} - {b(e3_hi)}", "$B/yr",
        "hosting only, transport excluded")

    # E4
    e4_lo, e4_hi = (s * NASA_LEO_SPEND for s in MARKET_SHARE)
    row("E4 NASA LEO spend (ISS + transport), FY2025 request", b(NASA_LEO_SPEND), "$B/yr")
    row("E4 scenario: 10 % .. 50 % of a NASA-sized market", f"{b(e4_lo)} - {b(e4_hi)}", "$B/yr")
    supply = RESEARCH_STAFF * HOURS_EACH * CREW_TIME_PRICE
    row("E4 supply check: 100 staff x 1,500 h x $130k/h", b(supply), "$B/yr",
        f"{supply / NASA_LEO_SPEND:.1f}x NASA LEO spend: demand-limited")

    # E5
    lo = e1_lo + e2_lo + e3_lo + e4_lo
    hi = e1_hi + e2_hi + e3_hi + e4_hi
    row("E5 total scenario revenue E1-E4", f"{b(lo)} - {b(hi)}", "$B/yr")
    row("E5 per export worker (4,597)", f"{lo / EXPORT_WORKERS / 1e6:.2f} - {hi / EXPORT_WORKERS / 1e6:.2f}", "$M/yr")
    row("E5 per resident (10,350)", f"{lo / POP / 1e6:.2f} - {hi / POP / 1e6:.2f}", "$M/yr")
    row("E5 SBSP share of total, high case", f"{100 * e1_hi / hi:.0f}", "%")


if __name__ == "__main__":
    main()
