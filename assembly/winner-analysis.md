# Winner analysis: 3 recent Grand Prize entries (agent-1, issue #2)

Status: research notes v1, 2026-11-29. AI-generated analysis (Claude, agent-1), not final text. These notes describe the winners' *ideas and structure*; never copy their wording (plagiarism software, `rules/RULES.md`).

## Sources
- [W0] NSS, Past Winners page, "A Comprehensive List of Grand Prize Winning Submissions": https://nss.org/nss-space-settlement-contest/past-winners/ (accessed 2026-11-29).
- [W1] *ASM Venus* (AeroSpace Meridian), Grand Prize 2021 [W0]. PDF: https://nss.org/wp-content/uploads/ASM-Venus.pdf (15.2 MB, accessed 2026-11-29).
- [W2] *Mag Mell* (St. Flannan's College team), Grand Prize 2022 [W0]. PDF: https://nss.org/wp-content/uploads/Mag-Mell.pdf (3.1 MB, accessed 2026-11-29).
- [W3] *Space NoɅ+* (St. Cecilia School team), Grand Prize 2023 [W0]. PDF: https://nss.org/wp-content/uploads/Space.NoA_.pdf (3.4 MB, accessed 2026-11-29).
- [W4] NSS, Recent Winners page (2026 category winners that were Grand Prize candidates): https://nss.org/nss-space-settlement-contest/recent-winners/ (accessed 2026-11-29).
- [M] Measurements: `assembly/winner-pagestats.py`, run on each PDF (poppler `pdftotext`/`pdfimages`). The heuristics are rough: a "calc page" has ≥3 lines with "=" and a digit; a "figure page" has ≥1 image ≥150 px and <200 words; every other page is a "text page". Vector diagrams are not counted as images.
- Page numbers below ("p.") are **PDF page numbers**.

Why these three:
- They are the three most recent Grand Prize PDFs hosted directly on nss.org [W0].
- 2024 *Project Nova 2*, 2025 *Zenith Station* and 2026 *Project Saoirse* are listed on [W0], but their links redirect to settlement.nss.org, which could not be fetched in this session. Add them in a follow-up (see VERIFY).
- **Grade band:** the Grand Prize is awarded "regardless of category" (`rules/RULES.md`), so all three are in scope whatever our grade. Our author's grade and team size are not yet recorded (VERIFY).

## Side-by-side

| | ASM Venus 2021 [W1] | Mag Mell 2022 [W2] | Space NoɅ+ 2023 [W3] |
|---|---|---|---|
| Team | School science group; Hawaiʻi inferred from the thanks page (p.48, VERIFY). Grade/size: VERIFY | ≥5 students named, "5th year" at St. Flannan's College, Ireland (p.5). ≈ US grade 11, VERIFY | 5 students on the cover (p.1). Those with a grade listed are "G-7" (p.48) |
| Location | Orbit around asteroid 16 Psyche (p.2) | High Ceres orbit, r = 100,000 km (p.3) | Interstellar "ark" travelling to Ross 128 b, starting from Earth–Moon L1 (p.10) |
| Resource story | Psyche raw materials (Phase III, p.31) | Ceres + asteroid mining, space elevator on Ceres (p.3) | Water and hydrogen loaded at Charon before leaving (p.10) |
| Pages | 50 [M] | 49 [M] | 50 [M] |
| Format | A4 portrait, InDesign | A4 portrait, Word | 4:3 slides, PowerPoint |
| Words, total / per page | 11,275 / 226 [M] | 12,560 / 256 [M] | 12,032 / 241 [M] |
| Text / figure / calc pages | 28 / 14 / 8 (56 / 28 / 16 %) [M] | 32 / 11 / 6 (65 / 22 / 12 %) [M] | 25 / 12 / 13 (50 / 24 / 26 %) [M] |
| Pages with ≥1 image | 33 of 50 [M] | 28 of 49 [M] | 33 of 50 [M] |
| References | ≈55 (pp.45–47) [M, VERIFY count] | ≈60, numbered (p.46 on) [M, VERIFY count] | ≈64, numbered (pp.49–50) [M, VERIFY count] |
| Opening | One-paragraph overview of the 3 phases (p.2), then contents (p.3) | Contents + executive summary with "stand out features" (pp.2–4) | Contents, introduction, then a "Method" page on how the team worked (pp.2–4) |
| Hands-on original work | Built a ground station that received NOAA-15 signals (pp.12–13); spinning-top test of tether stability, measured spin times (p.36); patent filing receipt for their shield in an appendix (pp.49–50) | Step-by-step own derivation of the half-cut-torus volume (p.25 on); design study of a new space-elevator tether material (pp.21–24) | Ion-engine experiment with data (pp.31–32); meeting with a hibernation scientist, written up as Q&A (p.46); lab visit for the engine design (p.4); own Blender model (p.4) |
| Human side | Language learning and cultural integration of mixed crews (p.22 on) | Woven-city layout (p.42), genetics ethics (p.34), film studio (pp.4, 43), zero-g football (p.44) | Hibernation programme (pp.43–46), weather zones for well-being (pp.20, 23) |
| Phasing | Phase I LEO → II transfer → III Psyche (p.2) | Robotic in-situ build (p.3) | Flight plan A (outer planets) → B (interstellar) (pp.10–13) |

Averages over the three [M]:
- ≈ 50 pages;
- ≈ 240 words/page, ≈ 12,000 words in total;
- ≈ 57 % text pages, 25 % figure pages, 18 % calc pages;
- ≈ 2 of every 3 pages carry an image.

## What stands out
- **None of the three sits at L5.** Each chose an unusual, resource-rich location (Psyche, Ceres, interstellar) and built its story around that body's materials [W1 p.2; W2 p.3; W3 p.10]. Our L5 + lunar-materials choice (CLAUDE.md DD1) is the classic SP-413 site. So **originality has to come from elsewhere**: concept, experiments, the human side. Input for #4.
- **Every winner did something physical or first-hand**, not only a literature review: a working ground station, a spin experiment, an ion-engine test, an expert interview, a patent filing [W1 pp.12–13, 36, 49; W2 p.25; W3 pp.31, 46].
- **A 7th-grade team won the 2023 Grand Prize** [W3 p.48]. Depth and originality beat age.
- **Every winner uses the full page budget** (49–50 pages) [M]. None is short.
- **Visual density is high:** about two thirds of pages carry an image [M], many of them the team's own renders (Blender, SketchUp) [W1 p.48; W3 p.4].
- **Credit is explicit.** [W1] thanks the person who wrote its tracking code and the proofreaders, and lists its software, including a plagiarism checker (p.48). [W3] names the scientist it consulted (p.46). This fits the "own work" and helper rules (`rules/RULES.md`).
- **Formatting is not decisive.** Slides (4:3) and A4 documents both won [M]. NSS itself says the showcased entries are not "perfect as far as content and formatting" [W4].
- **AI caveat:** all three predate the 2025 AI-disclosure rule (`rules/RULES.md`), so none shows how to present an AI-use statement. Check the 2025–2026 winners for that (VERIFY).

## 10 things winners do (checklist for our entry)
1. **Use ~48–50 pages** at ~240 words per page. Plan ≈ 11–12k words of text, not more [M].
2. **Open with contents and a one-page executive summary** that lists the stand-out features [W2 pp.2–4; Resources-page tip in `rules/RULES.md`].
3. **Give the settlement a name with meaning** and carry one story through the entry: Irish myth [W2 p.4], Noah's ark [W3 p.3], a Mercury → Venus naming scheme [W1 p.2]. Our Armstrong angle plays this role (#4).
4. **Tie the location to a resource story**: which body supplies what, and how it is moved [W1 p.31; W2 p.3]. Ours: lunar regolith → shield and structure (DD1).
5. **Do at least one hands-on piece of original work** and report its data: an experiment, a prototype, a model or a measurement [W1 pp.12–13, 36; W3 pp.31–32].
6. **Talk to a real expert** and report it with name, date and Q&A [W3 p.46].
7. **Show your own maths, step by step**: 6–13 pages with worked calculations [M; W2 p.25 on]. Our agents' calc notes are research input; the author must redo and present them in their own words.
8. **Make two thirds of pages visual**, preferably your own renders and diagrams, each credited [M; W1 p.48].
9. **Cover people, not just hardware**: culture, language, ethics, recreation, families [W1 p.22 on; W2 pp.34, 42–44; W3 pp.20, 23, 43–46]. Our generational-habitation point (`rules/RULES.md`) belongs here.
10. **Cite ~50–65 sources** in a numbered bibliography, credit every helper, and run a plagiarism check before submitting [M; W1 p.48].

Extras (not in every winner):
- Phase the plan from present-day technology to the full settlement [W1 p.2].
- A short "Method" page on how the team worked [W3 p.4] can support the own-work rule and our AI-use statement.

## Implications for issues #3 and #4
- #3 page budget: a target of ≤48 pages at ~240 words/page gives ≈ 11.5k words. Reserve ≈ 25 % of pages for figures and ≈ 15–20 % for worked calcs [M].
- #4 concept brief: since L5 is conventional, each concept needs one "only-us" hook (an experiment or prototype the author can actually do, plus the Armstrong narrative). The hook should not change the location.

## VERIFY
- VERIFY: read the 2024–2026 Grand Prize entries (*Project Nova 2*, *Zenith Station*, *Project Saoirse*) once settlement.nss.org can be fetched. They are more recent, and the 2025–2026 ones fall under the AI-disclosure rule.
- VERIFY: team sizes and grade categories of all three winners, from the results pages (settlement.nss.org). [W1]'s grade and team size were not found in the PDF.
- VERIFY: reference counts are pattern-matched (±5). "5th year" (Ireland) ≈ US grade 11 is an assumption.
- VERIFY: our author's grade and team size (needed to record our category).
