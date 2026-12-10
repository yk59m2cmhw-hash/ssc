"""Check assembly/page-budget.md (agent-1, issue #3). Python 3 stdlib only.
Run: python3 assembly/page-budget-check.py   Output is pasted into assembly/page-budget.md.

Reads the budget table (rows starting with '| B'), sums pages, words, figures and calc boxes,
compares them with the winner metrics in assembly/winner-analysis.md [M], and works out the
writing pace one author needs to reach the internal freeze (rules/RULES.md).
"""
import datetime as dt
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TEXT = (HERE / 'page-budget.md').read_text(encoding='utf-8')

LIMIT_RULE = 50          # pages, rules/RULES.md ("significantly penalized" above)
LIMIT_TARGET = 48        # pages, issue #3 acceptance criterion
WIN_WORDS_PER_PAGE = (226, 256)   # winner-analysis.md [M]
WIN_IMAGE_PAGE_SHARE = (28 / 49, 33 / 50)  # pages with >= 1 image [M]
WIN_CALC_PAGES = (6, 13)          # [M]
TODAY = dt.date(2026, 12, 10)     # date of this budget
FREEZE = dt.date(2027, 2, 8)      # internal content freeze, rules/RULES.md

rows = []
for line in TEXT.splitlines():
    if not re.match(r'^\| B\d\d ', line):
        continue
    cells = [c.strip() for c in line.strip('|').split('|')]
    rid, name, pages, words, figs, calcs = cells[:6]
    rows.append((rid, name, float(pages), int(words), int(figs), int(calcs)))

pages = sum(r[2] for r in rows)
words = sum(r[3] for r in rows)
figs = sum(r[4] for r in rows)
calcs = sum(r[5] for r in rows)
content_pages = sum(r[2] for r in rows if r[0] not in ('B00', 'B17'))  # without cover/contents and references

print('| Check | Value | Target / winners | OK |')
print('|---|---|---|---|')
print(f'| rows in budget table | {len(rows)} | 18 (front, 00-13, original work, 14 split in AI statement + references) | {len(rows) == 18} |')
print(f'| total pages | {pages:g} | <= {LIMIT_TARGET} (rule limit {LIMIT_RULE}) | {pages <= LIMIT_TARGET} |')
print(f'| spare pages before the 50-page rule | {LIMIT_RULE - pages:g} | >= 2 | {LIMIT_RULE - pages >= 2} |')
wpp = words / content_pages
print(f'| words (body text, excl. references) | {words:,} | winners 11.3k-12.6k incl. references [M] | {words <= 12600} |')
print(f'| words per content page | {wpp:.0f} | <= {WIN_WORDS_PER_PAGE[1]} (winners {WIN_WORDS_PER_PAGE[0]}-{WIN_WORDS_PER_PAGE[1]} avg) | {wpp <= WIN_WORDS_PER_PAGE[1]} |')
lo, hi = (s * pages for s in WIN_IMAGE_PAGE_SHARE)
print(f'| figures (min) | {figs} | winners: images on {lo:.0f}-{hi:.0f} of {pages:g} pages [M] | {figs >= lo * 0.9} |')
print(f'| calc boxes (~0.5 page each) | {calcs} = {calcs/2:g} pages | winners {WIN_CALC_PAGES[0]}-{WIN_CALC_PAGES[1]} calc pages [M] | {WIN_CALC_PAGES[0] <= calcs / 2 <= WIN_CALC_PAGES[1]} |')
days = (FREEZE - TODAY).days
weeks = days / 7
print(f'| days from {TODAY} to freeze {FREEZE} | {days} | | |')
print(f'| writing pace, one author | {words/weeks:,.0f} words/week, {figs/weeks:.1f} figures/week, {pages/weeks:.1f} pages/week | | |')
