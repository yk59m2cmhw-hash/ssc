# 07-water-waste

Status: research notes v0.1 · issue #10 · agent-3, 2026-11-29

> AI-generated research notes (Claude, agent-3), not final text. The author writes the chapter prose. Any figure or sentence reused from here must be listed in the AI-use statement (chapter 14).

- Sources: `[S#]` = `sources/agent-3.md`. `D##`/`R##` = `calc/design-parameters.md` v0.2. `C#` = agent-4 calcs.
- Builds on the adopted air **DD2: 92 kPa, 23 % O2, pH2O 1.0 kPa** (D11–D15) and population 10,000 (R01).
- Calculations: `chapters/07-water-waste-calc.py`, blocks **W1–W9**. Output is under "Key numbers". Run with `python3 chapters/07-water-waste-calc.py`.
- 1 kg of water = 1 L. "kg/p/d" = kg per person per day.

## Research notes (cited bullets)

### 1. How much water a person needs
- Body balance (NASA reference crewmember, 82 kg, with exercise) [S5] Table 3-31 p.58:
  - In: 3.22 kg drinking water + 0.76 kg water in food + 0.49 kg metabolic water = 4.47 kg/p/d.
  - Out: 1.42 kg urine water + 0.10 kg fecal water + 2.95 kg breath and sweat vapour = 4.47 kg/p/d.
  - Balance closes exactly (W1).
- Domestic water use spans a factor of ~60 between spacecraft and Earth homes (W2):
  - ISS: 3.2 kg/p/d (drinking 2.0, food rehydration 0.5, urinal flush 0.3, hygiene 0.4). No shower or laundry; ISS also uses 2.18 kg/p/d for payloads [S5] Table 4-20 p.72.
  - NASA "mature planetary base": 9.1 kg/p/d, including one shower per week (1.08 kg/p/d), laundry 1.1 and dish washing 3.54 [S5] Table 4-20 p.72, note 92 p.73.
  - Devon Island Mars analog station, measured: 11.4 kg/p/d [S5] Table 4-20 p.72.
  - NASA base values with a daily shower and hand washing (4.08 kg/p/d [S5] Table 4-21 p.73): 19.7 kg/p/d (W2).
  - SP-413 colony: 10 kg/p/d potable + 50 kg/p/d other = 60 kg/p/d to each person [S1] Fig. 5-15 p.100. SP-413 says total use per person is 75 % of US domestic use, thanks to "recirculating showers, low volume lavatories" [S1] p.101.
  - US single-family homes, indoor: 138 gal per household per day, 2.65 people → ~197 L/p/d [S19] (VERIFY: search summary only).
- Design level proposed here: **60 kg/p/d** (SP-413 level).
  - About 3× a NASA base with daily showers, and about 30 % of a US home (W2).
  - It suits a permanent family home (laundry, cooking, bathing children), and the loop in §3 can supply it.
  - Because the water is recycled, a higher level costs processing capacity, not imported mass (§5).

### 2. ISS water recovery: what has been demonstrated
- Urine Processor Assembly (UPA):
  - vacuum distillation of pretreated urine plus flush water; nominal load 9 kg/day for a crew of 6 [S21] p.5;
  - designed for 85 % recovery, dropped to 75 % (US) and 70 % (Russian urine) after 2009 because of urine-quality problems, back to 85 % for US urine after a phosphate pretreatment in 2016 [S21] p.5.
- Water Processor Assembly (WPA): makes drinking water from the wastewater the Water Recovery System collects [S20].
- Brine Processor Assembly (BPA):
  - takes the UPA's leftover brine, passes it through a membrane and blows warm dry air over it to recover the rest of the water [S20];
  - launched in 2021 as a demonstration [S20] (VERIFY launch date; from search summary).
- Whole-system recovery: "between 93 and 94 %" before the BPA, 98 % with it (NASA, June 2023) [S20]. NASA says long missions need "close to 98 %" [S20].
  - VERIFY: a later conference paper reportedly says BPA operations were halted by a leak alarm in August 2023 (search summary only).
- 98 % means the ISS loses 2 kg for every 100 kg collected [S20]. ISS solid waste and brine still leave the station.

### 3. Closed-loop design: SP-413's "dual water supply", updated
- SP-413 design [S1] pp.98–101:
  - drinking water is condensed from the air;
  - 95 % of air moisture comes from plant evapotranspiration, so most dehumidifiers sit in the farm areas [S1] p.99;
  - recycled wastewater irrigates the crops;
  - all wastes go through continuous wet oxidation (about 1500 lb/in², 260 °C, 1.5 h), which returns water, CO2 and nutrients [S1] pp.53, 98, 99;
  - no wastes leave the habitat [S1] p.99.
- SP-413 flows per person per day [S1] Fig. 5-15 p.100, Fig. 5-16 p.101:
  - condensed from air 173.8 kg; plant evapotranspiration 165 kg;
  - irrigation 120 kg plus 50 kg irrigation return;
  - water for waste transport 250 kg;
  - emergency/fire storage 200 kg/person; fish ponds 260 kg/person; water vapour in air 60 kg/person.
- Same loop with today's numbers (W3), per person per day:
  - crop transpiration: 4.00 kg/m²·d (NASA mature-base value [S5] Table 4-20 p.72) × 44.2 m² of crops (SP-413 Table 5-4 p.98, R12) = 176.8 kg/p/d;
  - air humidity is condensed: 176.8 from plants + 2.9 from people = 179.7 kg/p/d. That is 3.0× the 60 kg/p/d domestic demand.
  - Cross-check: SP-413's own figures are 173.8 condensed (+3.4 %) and 164.9 evapotranspired (+7.2 %) (W3).
  - Domestic supply 60 → wastewater 58.3 kg/p/d (60 − 3.2 drunk + 1.5 urine and feces water).
  - Irrigation needs 176.8 kg/p/d. Available: 119.7 condensate surplus + 58.3 treated wastewater = 178.1. The 1.3 kg/p/d excess is "chemical" water (food water and metabolic water) that returns via food and waste oxidation (W3).
- Design consequence:
  - Plants and condensers are the main water purifier. Condensate is near-distilled; SP-413 uses it directly as potable supply [S1] p.99.
  - Treated wastewater only has to reach irrigation quality, not drinking quality. NASA notes that water for plants may differ from crew standards and that "plants might provide some water reclamation functions" [S5] p.72 notes 90, 93.
  - Plant choice moves the flow a lot. Transpiration ranges from 1.24 (celery) to 11.79 kg/m²·d (wheat) [S5] Table 4-91 p.174, i.e. 55–521 kg/p/d at 44.2 m². Crop list is set in #11.

### 4. Dehumidifier load and failure margin (W4, W5)
- Latent heat removed: 179.7 kg/p/d × 2.457 MJ/kg = 442 MJ/p/d = 5.1 kW per person → **51 MW for the settlement** (W4).
  - That is 77 % of the 66 MW of sunlight into the farms (D32) and 39 % of the 131 MW of total waste heat (D33).
  - The thermal system (chapter 05, agent-2 #8) must carry it.
  - Latent heat is from a Clausius–Clapeyron fit to NIST vapour-pressure data [S17]. The textbook value is ~2.45 MJ/kg.
- If all dehumidifiers stop (whole torus, well mixed, 20 °C) (W5):
  - the air holds 512 t of vapour (51 kg/person; SP-413: 60);
  - 60 % RH (top of the D18 comfort band) is reached in **2.7 h**;
  - saturation (100 % RH, condensation on surfaces, mould) in **9.1 h**.
  - SP-413 warns about the same failure ("the air would quickly saturate") [S1] p.99.
- Design consequence (proposal):
  - many independent dehumidifier units (N+2) in each farm zone;
  - an emergency way to cut transpiration, e.g. shading crops with the mirror system (needs agent-2 confirmation).

### 5. Losses, make-up water and where the hydrogen comes from (W6)
- If the wastewater residue is thrown away, loss = (1 − r) × 58.3 kg/p/d (W6):
  - r = 93.5 % (ISS before BPA): 3.8 kg/p/d = 13,800 t/yr of make-up water;
  - r = 98 % (ISS with BPA): 1.2 kg/p/d = 4,260 t/yr, containing 476 t/yr of hydrogen.
- Hydrogen is the scarce part of water; lunar rock supplies the oxygen [S1] p.55.
  - SP-413 imports the hydrogen for its water from Earth [S1] p.55. Its 42 kt water inventory holds 4.7 kt H (agent-4 C9).
  - If the 55.5 kt N2 (D37) is shipped as ammonia (NH3), it brings 12.0 kt H (agent-4 C11).
  - That leaves 7.3 kt H after filling the inventory = 65 kt of water when combined with lunar O (W6).
  - This covers 15 years of make-up at 98 % recovery, or 10 years at r ≥ 96.95 % (W6).
  - Synergy with #15: NH3 solves both the N2 and the water-hydrogen question.
- Later make-up from the Moon:
  - LCROSS measured 5.6 ± 2.9 wt % water ice in shadowed regolith at Cabeus crater [S15] (Colaprete et al. 2010);
  - 4,260 t/yr of water would need about 76,000 t/yr of such regolith at 100 % extraction (W6). That is small next to construction mining (shield 9.9 Mt, D22);
  - VERIFY: ice distribution beyond Cabeus is not known [S15].
- In a full SP-413/MELiSSA-type loop, residues are oxidized and returned to the plants. The real losses are then air leakage (humidity in leaked air), EVA, and exported products. No leak-rate source yet (shared open item with agent-4 #15).

### 6. Waste processing options
| Option | How it works | Pros | Cons | Source |
|---|---|---|---|---|
| ISS physico-chemical (UPA, WPA, BPA) | Distillation, filtration, catalytic oxidation, brine drying | Flight-proven; 98 % water recovery | Built for 6 people; brine/solids leave the loop; UPA recovery fell to 70–75 % when urine quality changed | [S20] [S21] p.5 |
| Wet oxidation (Zimmerman), SP-413 baseline | Waste + air at ~1500 lb/in², 260 °C, 1.5 h | Sterile effluent, CO2 for plants, nutrients returned; nothing leaves the habitat | High-pressure, hot hardware; 1977 concept, not flown | [S1] pp.53, 99 |
| Supercritical water oxidation (SCWO) | Waste in water above its critical point | Destroys organics fast | Complex, costly, hazardous; corrosion and salt fouling (Cl, S) | [S23] (VERIFY: summary only) |
| Biological loop, ESA MELiSSA | 5 compartments: thermophilic anaerobic bacteria (waste liquefaction) → photoheterotrophic bacteria → nitrifying bacteria → photosynthetic bacteria and higher plants → crew | Closes C and N loops; the plant compartment also makes potable water | Waste compartment reached ~70 % degradation at pilot scale; >90 % only with extra steps (fibre liquefaction, high-P/T unit, hyperthermophiles); "efficiency of the complete loop is totally dependent on the weakest process" | [S22] pp.3–4 |

- Solid waste and brine for a packaged-food outpost [S5] Table 4-43 p.102 (W8):
  - solid waste without brine 1.49 kg/p/d (14.9 t/day for 10,000);
  - feces 0.14 kg/p/d (76 % water);
  - brine 0.41 kg/p/d.
  - In the settlement, inedible crop biomass will dominate. SP-413 gives 7.2 kg/p/d of harvest waste and 1.9 kg/p/d of human waste [S1] Fig. 5-16 p.101. To be sized in #11.

### 7. Inventory and storage (W7)
- SP-413 water inventory: 22 kt in soil + 20 kt other = 42 kt = 4.2 t/person [S1] Table 5-3 p.95. Soil water depends on the growing method (#11).
- Emergency and fire storage, 200 kg/person [S1] p.101 = 2,000 t. That is 3.3 days of full domestic supply, or 62 days of drinking water only (W7).

### 8. Recommendation (for the author)
- **Dual water loop (SP-413 concept, updated with ISS data):**
  - potable water from dehumidifier condensate, polished by ISS-type post-treatment (WPA heritage [S20]);
  - wastewater and residues treated to irrigation quality and fed back to the crops.
- **Domestic service level 60 kg/p/d** (W2). Sizing at this level:
  - 600 t/day domestic supply, 583 t/day wastewater;
  - 1,797 t/day condensate; 1,768 t/day irrigation (W9).
- **Wastewater recovery ≥ 98 %**, the ISS-demonstrated level [S20]. Recover water from residues (oxidation, biological loop) rather than discarding it.
- **Make-up hydrogen:** first from the NH3 used to deliver N2 (15 years at 98 %, W6), later from lunar polar ice [S15].
- **Dehumidification:** 51 MW latent load and a 2.7 h comfort margin → redundant units plus a way to shade crops (W4, W5).
- **Storage:** keep SP-413's 200 kg/person emergency/fire reserve (W7).

## Key numbers (from `chapters/07-water-waste-calc.py`)

**W1 Human water balance** (BVAD Table 3-31 p.58), kg/p/d

| In | kg | Out | kg |
|---|---|---|---|
| drinking water | 3.217 | urine water | 1.420 |
| water in food | 0.760 | fecal water | 0.101 |
| metabolic water | 0.490 | respiration + perspiration | 2.946 |
| **total in** | 4.467 | **total out** | 4.467 |

**W2 Domestic service levels**

| Level | kg/p/d | t/day (10,000) | × ISS |
|---|---|---|---|
| ISS (no shower, no laundry) [S5] T4-20 | 3.2 | 32 | 1.0 |
| NASA mature planetary base [S5] T4-20 | 9.1 | 91 | 2.9 |
| Devon Island Mars analog, measured [S5] T4-20 | 11.4 | 114 | 3.6 |
| NASA base + daily shower + hand wash [S5] T4-20, T4-21 | 19.7 | 197 | 6.2 |
| **SP-413 colony, 10 potable + 50 other [S1] Fig. 5-15 (design)** | 60.0 | 600 | 18.8 |
| US single-family home, indoor [S19] (VERIFY) | 197.1 | 1,971 | 61.6 |

**W3 Dual water loop**, per person per day

| Stream | kg/p/d | t/day (10,000) |
|---|---|---|
| Domestic supply (potable quality) | 60.0 | 600 |
| … of which drunk | 3.2 | 32 |
| Wastewater to treatment (supply − drunk + urine + feces water) | 58.3 | 583 |
| Crop transpiration (4.00 kg/m²·d × 44.2 m²) | 176.8 | 1,768 |
| Human breath and sweat vapour | 2.9 | 29 |
| Condensate from dehumidifiers | 179.7 | 1,797 |
| Condensate surplus after domestic supply | 119.7 | 1,197 |
| Irrigation needed (= transpiration) | 176.8 | 1,768 |
| Irrigation available (surplus + treated wastewater) | 178.1 | 1,780 |

- Condensate is 3.0× domestic demand.
- SP-413 check: condensed 173.8 (+3.4 %), evapotranspiration 164.9 (+7.2 %).

**W4 Latent heat:** 2.457 MJ/kg; 442 MJ/p/d = 5.11 kW/person; 51 MW total = 77 % of D32 farm sunlight, 39 % of D33 waste heat.

**W5 Humidity buffer** (all dehumidifiers off):
- 512 t vapour in air.
- 60 % RH (1.40 kPa) after 2.7 h.
- 100 % RH (2.34 kPa) after 9.1 h.

**W6 Make-up water if residue is discarded**

| Recovery r | loss kg/p/d | make-up t/yr | H t/yr | years covered by spare NH3 hydrogen | lunar ice regolith t/yr (5.6 wt %) |
|---|---|---|---|---|---|
| ISS before BPA (93.5 %) | 3.79 | 13,833 | 1,548 | 4.7 | 247,011 |
| ISS with BPA (98.0 %) | 1.17 | 4,256 | 476 | 15.3 | 76,003 |

- Inventory 42,000 t holds 4,700 t H.
- NH3 delivery brings 11,973 t H (agent-4 C11). Spare 7,273 t H = 64,991 t water.
- 10 years of make-up needs r ≥ 0.9695.

**W7 Storage:** inventory 42,000 t = 4,200 kg/person. The 2,000 t reserve lasts 3.3 days (full domestic use) or 62 days (drinking only).

**W8 Solid waste** (BVAD T4-43, packaged-food outpost):
- solid waste 1.49 kg/p/d = 14.9 t/day = 5,438 t/yr;
- feces 0.14 kg/p/d;
- brine 0.41 kg/p/d = 1,496 t/yr.

**W9 Totals:** domestic 600 t/d; wastewater 583 t/d; condensate 1,797 t/d; irrigation 1,768 t/d.

## Open questions and hand-offs
- agent-3 #11 (food): crop list and area set transpiration (55–521 kg/p/d range), soil-water inventory and inedible-biomass waste. W3–W7 use SP-413's 44.2 m² and NASA's 4.00 kg/m²·d.
- agent-2 #8 (thermal): the 51 MW latent load sits inside the farm zones and must reach the radiators. Shading crops as an emergency transpiration cut needs the mirror design.
- agent-4 #15: NH3 vs N2 delivery now also decides the make-up hydrogen (W6). The air leak rate is still needed (it also carries water vapour, 0.68 % of air mass at 1.0 kPa: 512 t of 75.4 kt, C8).
- agent-3 #12 (health): drinking-water quality limits and microbial control; NASA potable specs are in [S5] Table 4-83 (not yet read).

## VERIFY
- [S19] US indoor use (138 gal/household/day, 2.65 people): from a search summary of the Water Research Foundation report, not read. An errata exists for the first printing.
- [S20] BPA launch year 2021 and the August 2023 halt are from search summaries. The 93–94 % and 98 % figures were read on the NASA page.
- [S23] SCWO pros/cons: from the NTRS abstract and a search summary only.
- SP-413 wet-oxidation pressure: the OCR text reads "10 7 MPa (1500 lb/in²)". 1500 lb/in² = 10.3 MPa. Check the page image.
- Transpiration 4.00 kg/m²·d is NASA's single planning value. Real values depend on crop, light and CO2 (#11).
- Humidity buffer (W5) assumes one well-mixed volume. Separate farm air volumes would change the times.
- Domestic design level (60 kg/p/d) is a proposal, not a standard. The author decides.
