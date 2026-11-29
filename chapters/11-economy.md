# 11-economy

> AI-generated research notes (Claude, agent-4), not final text. The author writes the chapter prose. Any figure or sentence reused from here must be listed in the AI-use statement (chapter 14).

Status: research notes v1 (issue #14), 2026-11-29.
- Keys: `[S#]` = `sources/agent-4.md`; `E#` = calc block in `chapters/11-economy-calc.py` (output below); `C#`, `D#` = `calc/`.
- "p." = printed page of SP-413 [S1]; "PDF p." = page of the downloaded PDF.
- All $ are nominal in the year of each source. SP-413 uses 1975 $. No inflation conversion is made here; that belongs to #16.

## Research notes (cited bullets)

### 1. The 1977 business case (SP-413)
- **Main export:** satellite solar power stations (SSPS) built at L5 from lunar material and beamed to Earth [S1] p.154–155.
- **Unit size:** 10 GW per SSPS [S1] p.154. Specific mass 6.5 kg/kW, so 65,000 t per unit (E1). A crew of fewer than 50 can assemble a 10 GW satellite [S1] p.74.
- **Market assumed:** new US power-plant demand plus foreign demand at half the US level; 10 years to penetrate the market; 5 %/yr market growth; SSPS lifetime 30 years [S1] p.153–154.
- **Price:** "competitive cost" of 14.1 mills/kWh (1 mill = $0.001), the projected cost of nuclear electricity [S1] p.155. Elsewhere SP-413 uses $0.012/kWh to value solar energy in space [S1] p.11.
- **Cost:** $196.9 billion (1975 $) through completion of the first colony, excluding the SSPS programme. Add $14.7 B to prepare SSPS production. The demonstration SSPSs cost $21.7 B more than the electricity they produce [S1] p.155.
- **Result:**
  - annual benefits exceed annual costs by year 28 [S1] p.155;
  - busbar cost falls from 8.5 mills/kWh (year 22) to 4.8 mills/kWh (year 70) [S1] p.155;
  - benefit-to-cost ratio is 1.02 at a 10 % discount rate and 1.5 at 8 % [S1] p.155;
  - starting the second-generation shuttle in year 3 instead of year 15 raises it to 1.3 and lowers the colony's cost to $112.7 B [S1] p.155.
- **Why space colonies beat building on Earth:** lunar materials "cost hundreds of times less at the use point in space" than terrestrial materials [S1] p.155.
- **Workforce:** at full population (year 14 of construction) 10,350 people, 7,523 in the labour force, **4,597 in export activity** [S1] Table 4-15 p.73.
- **Other benefits named but not costed** [S1] p.171:
  - satellite servicing and power/stability platforms for communication satellites (up to 40 % of a comsat's in-orbit mass is power and stabilisation equipment);
  - space manufacturing (large crystals, composites);
  - lunar titanium returned to Earth in lifting bodies.

### 2. Market data per stream (current sources)

**2.1 Power satellites (SBSP)**
- NASA OTPS (2024) assessed two 2 GW reference systems, RD1 and RD2, both launched from Earth [S5] PDF p.4, p.8.
  - Baseline lifecycle cost: **RD1 $0.61/kWh, RD2 $1.59/kWh** [S5] PDF p.8.
  - **Launch is 71 % (RD1) and 77 % (RD2) of the lifecycle cost.** Manufacturing is the next biggest share: 22 % and 18 % [S5] PDF p.8.
  - Terrestrial renewables projected for 2050 cost **$0.02–0.05/kWh**, so RD1 is 12–31× and RD2 32–80× more expensive [S5] PDF p.8. The US household price in Aug 2022 was $0.167/kWh [S5] PDF p.8.
  - Only a combination of improvements makes SBSP competitive, at $0.03 (RD1) and $0.08/kWh (RD2) [S5] PDF p.9.
  - RD1 delivers power 99.7 % of the year [S5] PDF p.53.
  - Baseline launch price assumed: $1,000/kg ($850/kg with block discount). The sensitivity case uses $500/kg [S5] PDF p.38.
- Settlement angle: building from lunar material at L5 (DD1) attacks the 71–77 % launch share, as SP-413 argued.
  - But even with launch cost set to zero, the rest of the cost is still **$0.18 (RD1) to $0.37/kWh (RD2)**, 3.5–18× the 2050 terrestrial range (E1).
  - So lunar material alone is not enough: in-space manufacturing and assembly costs must also fall.

**2.2 Lunar materials and propellant (sold to other space users)**
- **Price ladder for lunar-derived LO2/LH2** (Kutter, as quoted by NASA Langley): $3M/t in LEO = $1M/t at GEO = $0.5M/t at the Moon, i.e. the same business case [S8] PDF p.4.
- **Business case** (Sowers, as quoted by NASA Ames): ULA demand of 1,100 t/yr bought on the lunar surface at $500/kg gives **$550M/yr** revenue, 9 % ROI and $2B profit over 15 years, for $2.5B of investment [S7] PDF p.12.
- **Counter-evidence:** NASA Langley found lunar propellant 97 % more expensive than Earth-launched propellant under near-term assumptions (citing Jones et al.) [S8] PDF p.4. ISRU plants need more than 5 years of autonomous life to break even [S8] PDF p.1.
- **Earth-launch benchmarks:**
  - Falcon 9: $2,720/kg to LEO, vs the Shuttle's $54,500/kg, a 20× drop [S6] PDF p.1.
  - Falcon Heavy: $1.4k/kg (2018 $) [S6] PDF p.3.
  - NASA's SBSP baseline assumes $500–1,000/kg [S5] PDF p.38.
- Settlement angle:
  - Using lunar material for its own 10.1 Mt of structure and shield avoids $14–28 **trillion** of Earth launch just to LEO (E2). This import substitution is the real economic base.
  - Selling materials to others is a smaller market, about $0.55–1.1B/yr at Sowers-scale demand (E2).
  - **Risk:** the GEO price of $1,000/kg [S8] is already below Falcon Heavy's 2018 LEO price (ratio 0.71, E2), and Earth launch keeps getting cheaper [S5] [S6]. The margin for lunar materials shrinks over time.

**2.3 Visitors (tourism, private astronaut missions)**
- **NASA's full-value ISS prices for private astronaut missions** (updated 29 Apr 2021) [S9] Table B:
  - food $2,000 per person-day; crew provisions $40–1,500 per person-day;
  - upmass/disposal $88,000–164,000 per person-day;
  - integration $4.8M and ISS crew time $5.2M per mission;
  - downmass $40,000/kg.
- **Hosting benchmark:** a 10-day stay on a 4-person mission costs **$3.4–4.2M per person** at NASA prices, before transport (E3; mission size and stay are ASSUMPTIONS).
- **Transport floor:** SP-413 counts 2.2 t of launch mass per person moved [S1] Table 6-7 p.150. At 2018 launch prices that is $3.1–6.0M per person **to LEO** (E3). L5 needs a further ~3.9 km/s from LEO (chapter 01 C2), so the true fare is higher (→ #15).
- **Capacity check:** SP-413's transport system moved 2,000 colonists and up to 3,000 crew per year at peak [S1] Table 6-7 p.150. So 100–1,000 visitors per year is within the logistics scale (ASSUMPTION, no demand source).

**2.4 Research and testing services**
- **NASA's LEO spending, FY2025 request:**
  - ISS operations and research $1.3B; space transportation $1.9B; Commercial LEO Development $170M [S11].
  - Together this is a **$3.2B/yr** government LEO market (E4).
- **Commercial stations:** NASA funded commercial LEO destinations with $415.6M in Space Act Agreements on 2 Dec 2021: Blue Origin $130M, Nanoracks $160M, Northrop Grumman $125.6M [S10].
- **Transition savings:** NASA expects $1.3B (2031) rising to $1.8B (2033) per year from moving from ISS to commercial stations [S12] PDF p.10. So NASA plans to pay commercial stations *less* than ISS costs today.
- **NASA full-value prices** for commercial users: crew time $130,000/h; upmass $20,000/kg; downmass $40,000/kg [S9] Table A.
- Settlement angle:
  - unique products: a 1 g rim and a 0 g hub in one place; partial-g at intermediate spoke radii; deep-space radiation outside the magnetosphere; and a closed ecology at city scale.
  - Revenue is **demand-limited**, not supply-limited. 100 staff at NASA's crew-time price would "earn" $19.5B/yr, 6× NASA's whole LEO budget (E4).

**2.5 Other streams (no market number found, VERIFY)**
- Satellite servicing and GEO platforms [S1] p.171.
- Space manufacturing, e.g. crystals [S1] p.171.
- Lunar titanium returned to Earth [S1] p.171.
- Building the next settlement: SP-413's colonies replicate to make more SSPSs [S1] p.154.

### 3. Revenue-stream table (acceptance criterion)

| # | Stream | What the settlement sells | Market data (sourced) | Settlement scenario, $B/yr | Main risk | Confidence |
|---|---|---|---|---|---|---|
| 1 | Power satellites | SBSP units built at L5 from lunar material, or their electricity | Earth-launched SBSP $0.61–1.59/kWh vs terrestrial $0.02–0.05/kWh; launch 71–77 % of cost [S5]. SP-413: 10 GW units, B/C 1.02–1.5 [S1] p.155 | 0.35–4.37 (one 2 GW unit at $0.02 to one 10 GW unit at $0.05/kWh; E1) | Non-launch costs alone are 3.5–18× terrestrial (E1) | Low–medium |
| 2 | Lunar materials and propellant | LO2/LH2, shielding, structural metal delivered in cislunar space | $0.5–3M/t by location [S8]; 1,100 t/yr demand case = $0.55B/yr [S7]; ISRU can lose to Earth launch [S8] | 0.55–1.10 (1,100 t/yr at lunar-surface to GEO price; E2) | Falling Earth launch prices [S5] [S6] | Medium |
| 3 | Visitors | Hosting stays (housing, food, life support, guides) | NASA charges $90k–168k per person-day + $10M per mission [S9]; transport ≥ $3.1–6.0M per person to LEO (E3) | 0.34–4.17 (100–1,000 visitors/yr; E3) | Fare to L5; no demand data | Low |
| 4 | Research and testing | Variable-g lab, crew time, deep-space exposure, closed-ecology data | NASA LEO spend $3.2B/yr [S11]; CLD awards $415.6M [S10]; crew time $130k/h [S9] | 0.32–1.60 (10–50 % of a NASA-sized market; E4) | NASA plans to spend less after 2030 [S12] | Medium |
| 5 | Servicing, manufacturing, Ti return, next settlement | Services and goods named in SP-413 | qualitative only [S1] p.171 | not estimated | No market data | — |
| | **Total, streams 1–4** | | | **1.56–11.24** (E5): $0.34–2.45M per export worker, $0.15–1.09M per resident | | |

### 4. What this means for the design (for the author to decide)
- **Diversify.**
  - SP-413 relied on one product (SSPS). Today's NASA numbers [S5] make SBSP the least certain stream, so no single stream should carry the case.
  - In the high case SBSP is 39 % of revenue (E5).
- **The strongest economic argument is import substitution:** building the settlement from lunar material avoids $14–28 T of Earth launch to LEO (E2). This links the economy chapter to DD1.
- **Design features that make the streams possible:**
  - SSPS fabrication facility (SP-413's fabrication sphere [S1] p.89);
  - a propellant depot at the docks;
  - a visitor hotel sized for ~1 % of the population (ASSUMPTION);
  - a hub 0 g lab plus a rim 1 g lab.
  - These go into chapters 02 and 12 (agent-2, agent-4 #15).
- **Labour budget:** SP-413 assumes 44 % of residents in export work [S1] Table 4-15 p.73. Revenue per export worker in our scenarios is $0.34–2.45M/yr (E5). Whether that pays for imports and the build is the #16 question.

## Key numbers (from `chapters/11-economy-calc.py`)

ASSUMPTIONS in the script, for the author to accept or change:
- 4 visitors per mission, 10-day stays, 100–1,000 visitors/yr;
- 1,100 t/yr of materials sold;
- 10–50 % share of a NASA-sized research market;
- 100 research staff × 1,500 h for the supply check.

Every other input is sourced in the script header comments.

| Quantity | Calculated | Unit | Note |
|---|---|---|---|
| E1 revenue per GW-year at 0.02 $/kWh (CF 0.997) | 0.17 | $B/yr |  |
| E1 revenue per GW-year at 0.05 $/kWh (CF 0.997) | 0.44 | $B/yr |  |
| E1 revenue per GW-year at 0.167 $/kWh (CF 0.997) | 1.46 | $B/yr |  |
| E1 RD1 LCOE with launch cost removed | 0.177 | $/kWh | 3.5-8.8x terrestrial 2050 |
| E1 RD2 LCOE with launch cost removed | 0.366 | $/kWh | 7.3-18.3x terrestrial 2050 |
| E1 SP-413 SSPS mass, 10 GW at 6.5 kg/kW | 65,000 | t |  |
| E1 scenario: one 2 GW unit at 0.02 $/kWh .. one 10 GW unit at 0.05 $/kWh | 0.35 - 4.37 | $B/yr |  |
| E2 Sowers case: 1,100 t/yr x 500 $/kg | 0.55 | $B/yr | source says $550M |
| E2 scenario: 1,100 t/yr at lunar-surface .. GEO price | 0.55 - 1.10 | $B/yr |  |
| E2 Earth-launch cost of SP-413's lunar-ore mass to LEO (Falcon 9) | 27.5 | $T | avoided cost, LEO only |
| E2 Earth-launch cost of SP-413's lunar-ore mass to LEO (Falcon Heavy) | 14.2 | $T | avoided cost, LEO only |
| E2 ratio Kutter GEO price / Falcon Heavy LEO price | 0.71 | - |  |
| E3 NASA-benchmark hosting charge, 10-day stay, 4-person mission | 3.40 - 4.17 | $M/person |  |
| E3 transport floor to LEO, 2.2 t/person (Falcon 9) | 6.0 | $M/person | L5 costs more (VERIFY #15) |
| E3 transport floor to LEO, 2.2 t/person (Falcon Heavy) | 3.1 | $M/person | L5 costs more (VERIFY #15) |
| E3 scenario: 100 visitors at low charge .. 1,000 at high charge | 0.34 - 4.17 | $B/yr | hosting only, transport excluded |
| E4 NASA LEO spend (ISS + transport), FY2025 request | 3.20 | $B/yr |  |
| E4 scenario: 10 % .. 50 % of a NASA-sized market | 0.32 - 1.60 | $B/yr |  |
| E4 supply check: 100 staff x 1,500 h x $130k/h | 19.50 | $B/yr | 6.1x NASA LEO spend: demand-limited |
| E5 total scenario revenue E1-E4 | 1.56 - 11.24 | $B/yr |  |
| E5 per export worker (4,597) | 0.34 - 2.45 | $M/yr |  |
| E5 per resident (10,350) | 0.15 - 1.09 | $M/yr |  |
| E5 SBSP share of total, high case | 39 | % |  |

## VERIFY
1. Kutter's and Sowers's figures are taken from NASA papers that quote them ([S8], [S7]). The original ULA sources were not opened.
2. NASA SBSP baseline launch price ($1,000/kg): check which orbit it refers to (assumed LEO) [S5] PDF p.38.
3. ISS pricing [S9] dates from 2021. Check for a newer NASA update.
4. Visitor demand: no market source. 100–1,000/yr is a scenario only.
5. Fare from LEO to L5: not costed here (→ #15).
6. 1975 $ vs today's $: not converted (→ #16; needs an inflation index source).
7. SP-413 Fig. 6-6 (p.155) seems to draw cumulative "payback" later than year 28. The text says annual benefits exceed costs by year 28. Read the figure again before quoting a payback year.
