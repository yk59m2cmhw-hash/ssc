"""Shapes of past Grand Prize winners in the same equal-terms model as concepts.py (67 m2 of floor per person,
20 mSv/yr, 92 kPa, aluminium, lunar regolith shield). Sizes: concept page of each winner, see ../winners-comparison.md.
Only geometry is taken from the entries; people, shield, metal and nitrogen are computed here on our terms.
Run: python3 winners.py  -> prints a table and writes winners.json
"""
import json
import concepts as c

A_PP, LIMIT = 67.0, 20.0
dirs = c.points_dirs()
drum = lambda n, R, L, k, twin=False: c.drum(n, R, L, k, A_PP, twin=twin, ko=0.5, ki=0.5)
valley = lambda n, R, W, k, H, common=False: c.valley(n, R, W, k, A_PP, H, common)
torus = lambda n, R, r, k, rpm: c.torus(n, R, r, k, A_PP, rpm, spacing=2*r + 60)   # tori must not overlap
cases = [
    ('2024 Nova 2', valley('', 200, 50, 2, 50)),
    ('2024 Nova 2 + общий экран', valley('', 200, 50, 2, 50, True)),
    ('2022 Mag Mell', valley('', 1100, 400, 1, 200)),
    ('2020 Stern (одна пара из двух)', drum('', 500, 2100, 2, True)),
    ('2019 ASM Corporis', drum('', 263, 289, 1)),
    ('2016 Divinity', valley('', 200, 65, 1, 45)),
    ('2014 VONA', valley('', 1095, 314, 1, 178.5)),
    ('2011 Hyperion', torus('', 932, 130, 2, 0.97)),
    ('2010 Aresam', valley('', 1200, 400, 1, 90)),
    ('2007 PINTA', torus('', 4000, 500, 1, 0.473)),
    ('2002 Aether', torus('', 2000, 250, 1, 0.668)),
    ('2001 Avalon', torus('', 322, 181, 1, 1.665)),
]
out = {}
print('| Победитель | людей | об/мин | экран т/м² | экран Мт | экран т/чел | Al т/чел | N₂ т/чел | усилие т-экв/чел | Is/It |')
for name, k in cases:
    k = c.finish(k, LIMIT, dirs)
    k['stab_val'] = k['stab'](k['sigma_req']) if k.get('stab') else None
    out[name] = c.clean(k)
    print(f"| {name} | {k['pop']:,.0f} | {k['rpm']:.2f} | {k['sigma_req']:.1f} | {k['shield_t']/1e6:.1f} | {k['shield_pp']:,.0f} | "
          f"{k['al_pp']:.1f} | {k['n2_pp']:.2f} | {k['effort_pp']:,.0f} | {k['stab_val'] or 0:.2f} |")
# long cylinders of the winners: is the spin axis the axis of largest inertia? (rule: Is/It >= 1.2)
print('\nдлинные цилиндры, L/R и Is/It тонкой трубы без торцов:')
for name, R, L in (('2021 ASM Venus', 64.16, 2533), ('2009 ASTEN', 500, 1600), ('1997 SCORE', 3559, 12500), ('1996 Tango III', 1580, 5000),
                   ('2020 Stern, один цилиндр', 500, 2100), ('2019 ASM Corporis', 263, 289)):
    print(f'  {name}: L/R {L/R:.1f}, Is/It {1/(0.5 + (L/R)**2/12):.2f}')
    out['cyl ' + name] = 1/(0.5 + (L/R)**2/12)
# D with the lesson of Stern Habitat: 25 m of clearance to the static shield instead of 8 m
pop = c.finish(c.torus('A', 830, 65, 1, A_PP), LIMIT, dirs)['pop']
for gap in (8.0, 25.0):
    c.CLEAR_DRUM = gap
    d = c.best_valley(pop, A_PP, 2.0, LIMIT, dirs, n=2)
    out[f'D gap {gap:.0f}'] = c.clean(d)
    print(f"D, зазор {gap:.0f} м: экран {d['shield_t']/1e6:.2f} Мт, усилие {d['effort_pp']:,.0f}")
json.dump(out, open('winners.json', 'w'), ensure_ascii=False)

# ---- figure: where the 39 Grand Prize settlements were placed (table in ../winners-comparison.md)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROWS = ['Точки L4 и L5\nЗемля–Луна', 'Другие орбиты\nу Земли и Луны', 'Марс, астероиды,\nТитан, орбита Солнца', 'Полёт к звёздам', 'Не в космосе\nили неизвестно']
YEARS = [[1996, 1998, 2000, 2001, 2001, 2002, 2003, 2004, 2007, 2007, 2008, 2011, 2012],
         [1997, 2006, 2009, 2015, 2016, 2018],
         [1995, 2010, 2013, 2014, 2019, 2020, 2021, 2022, 2024, 2025, 2026],
         [2012, 2023],
         [1995, 1999, 2005, 2007, 2009, 2014, 2017]]
assert sum(map(len, YEARS)) == 39
INK, MUTED, GRID = '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK})
f, a = plt.subplots(figsize=(11, 4.6))
f.subplots_adjust(left=0.2, right=0.93, top=0.86, bottom=0.12)
for i, ys in enumerate(YEARS):
    a.axhline(-i, color=GRID, lw=1, zorder=0)
    for j, y in enumerate(ys):
        k, n = ys[:j].count(y), ys.count(y)
        a.plot(y, -i + (k - (n - 1)/2)*0.34, 'o', ms=11, color='#f47230' if i == 0 else '#257de0', mec='white', mew=2)
    a.text(2027.3, -i, str(len(ys)), va='center', fontweight='bold')
a.axvline(2012.5, color=MUTED, lw=1.5, ls=(0, (6, 4)), zorder=0)
a.text(2012.8, 0.42, 'после 2012 года ни одного', color=MUTED, va='center')
a.text(2027.3, 0.62, 'всего', color=MUTED, ha='center')
a.set(xlim=(1994, 2026.8), ylim=(-4.6, 0.75), xticks=range(1995, 2027, 5), yticks=[-i for i in range(5)])
a.set_yticklabels(ROWS)
a.tick_params(length=0, labelcolor=INK)
for s in a.spines.values():
    s.set_visible(False)
f.text(0.012, 0.93, 'Где стояли станции победителей, 1995–2026', fontsize=13, fontweight='bold')
f.text(0.995, 0.005, 'Расчёт и рисунок: ИИ (Claude), 25.12.2026', ha='right', va='bottom', fontsize=7.5, color=MUTED)
f.savefig('fig5-winners-location.png', dpi=170)
