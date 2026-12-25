"""Figures for concept-simulation.md (AI-made). Needs numpy, matplotlib and results.json, robust.json, orbit_L5.json."""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'
INK, MUTED, GRID, ROCK = '#191919', '#666666', '#e4e4e4', '#b9b4ab'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': INK, 'axes.edgecolor': GRID, 'axes.labelcolor': MUTED,
                     'xtick.color': MUTED, 'ytick.color': MUTED, 'axes.spines.top': False, 'axes.spines.right': False,
                     'figure.facecolor': 'white', 'axes.titlesize': 13, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
R = json.load(open('results.json'))
Q = json.load(open('robust.json'))
L5 = json.load(open('orbit_L5.json'))
m = R['main']


def save(f, name):
    f.text(0.995, 0.005, 'Расчёт и рисунок: ИИ (Claude), 25.12.2026', ha='right', va='bottom', fontsize=7.5, color=MUTED)
    f.savefig(name, dpi=170)
    plt.close(f)


# ---- 1. cross-sections to scale + close-up of D
f, ax = plt.subplots(1, 2, figsize=(12, 6.2), width_ratios=[1.45, 1])
f.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.07, wspace=0.06)
a = ax[0]


def tube(x, y, r):
    a.add_patch(Circle((x, y), r + 3.2 + 1.5, color=ROCK, lw=0))
    a.add_patch(Circle((x, y), r, color=BLUE, lw=0))


for s in (1, -1):
    tube(-900, s*830, 65)
    tube(-150, s*830, 32.5)
    tube(-50, s*830, 32.5)
for x in (-900, -150, -50):
    a.plot([x, x], [-765 if x == -900 else -797, 765 if x == -900 else 797], color='#9a9a9a', lw=1.2, zorder=0)
a.plot([-190, -10], [0, 0], color='#9a9a9a', lw=4)
d = m['D']
Rr, W, H = d['R'], d['L'], d['H']


def twin(a, x0, sc=1):
    Rs, Ls = Rr + 6 + 8, 2*W + 20 + 16
    a.add_patch(Rectangle((x0 - Ls/2 - 4.5, -Rs - 4.5), Ls + 9, 2*Rs + 9, color=ROCK, lw=0))
    a.add_patch(Rectangle((x0 - Ls/2, -Rs), Ls, 2*Rs, color='white', lw=0))
    for s, c in ((-1, BLUE), (1, ORANGE)):
        x = x0 + s*(10 + W/2) - W/2
        a.add_patch(Rectangle((x, Rr - H), W, H + 6, color=c, lw=0))
        a.add_patch(Rectangle((x, -Rr - 6), W, H + 6, color=c, lw=0))
    a.plot([x0 - Ls/2, x0 + Ls/2], [0, 0], color='#9a9a9a', lw=3*sc)


twin(a, 800)
for x, t in ((-900, 'A  один тор\nэкран 19,1 Мт'), (-100, 'B  два тора\nэкран 19,3 Мт'), (800, 'D  Gemini Twin\nэкран 8,7 Мт')):
    a.text(x, 960 if x < 700 else 330, t, ha='center', va='bottom', fontsize=11, linespacing=1.4)
a.plot([-60, 440], [-1010, -1010], color=INK, lw=2)
a.text(190, -1045, '500 м', ha='center', va='top', color=MUTED)
a.set(xlim=(-1080, 1180), ylim=(-1120, 1140), aspect='equal'); a.axis('off')
a.set_title('Разрез вдоль оси в одном масштабе')
b = ax[1]
twin(b, 0, 1.6)
for s, c in ((-1, 'вращается →'), (1, '← вращается')):
    b.text(s*(10 + W/2), Rr - H/2 + 3, 'город-долина 1', ha='center', va='center', color='white', fontsize=10) if s < 0 else \
        b.text(s*(10 + W/2), Rr - H/2 + 3, 'город-долина 2', ha='center', va='center', color='#191919', fontsize=10)
b.text(0, 70, 'сердцевина: вакуум,\nпричал, склад, зеркала', ha='center', va='center', color=MUTED, fontsize=10)
b.text(0, -18, 'неподвижная ось', ha='center', va='top', color=MUTED, fontsize=9)
b.annotate('каменный экран\nне вращается', xy=(150, -Rr - 16), xytext=(150, -300), ha='center', va='top', color=MUTED, fontsize=10,
           arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
b.annotate('', xy=(-10, -Rr - 40), xytext=(-10 - W, -Rr - 40), arrowprops=dict(arrowstyle='<->', color=INK, lw=1))
b.text(-10 - W/2, -Rr - 48, f'{W:.0f} м', ha='center', va='top')
b.annotate('', xy=(-310, 0), xytext=(-310, Rr), arrowprops=dict(arrowstyle='<->', color=INK, lw=1))
b.text(-320, Rr/2, f'{Rr:.0f} м', ha='right', va='center', rotation=90)
b.set(xlim=(-355, 310), ylim=(-360, 300), aspect='equal'); b.axis('off')
b.set_title('D крупно: долины крутятся навстречу')
save(f, 'fig1-sections.png')

# ---- 2. build effort per person
order = ['D', 'B', 'G', 'A', 'C', 'S', 'F']
names = {'A': 'A  один тор', 'B': 'B  два тора (сейчас принят)', 'C': 'C  барабан, потом тор', 'S': 'Две сферы Бернала', 'G': 'Гантель, этажи без неба',
         'F': 'Открытый барабан (Kalpana)', 'D': 'D  Gemini Twin (новый)'}
AL, N2 = 28.2, 296
order.sort(key=lambda k: m[k]['effort_pp'])
f, a = plt.subplots(figsize=(10, 5.2))
f.subplots_adjust(left=0.27, right=0.94, top=0.80, bottom=0.12)
for i, k in enumerate(order):
    x = 0
    for v, c in ((m[k]['shield_pp'], BLUE), (AL*m[k]['al_pp'], ORANGE), (N2*m[k]['n2_pp'], AQUA)):
        a.barh(i, max(v - 18, 1), left=x, height=0.55, color=c)
        x += v
    a.text(x + 60, i, f"{x:,.0f}".replace(',', ' '), va='center', fontweight='bold' if k == 'D' else 'normal')
a.set_yticks(range(len(order)), [names[k] for k in order], color=INK); a.invert_yaxis()
a.tick_params(length=0); a.spines['left'].set_visible(False)
a.xaxis.grid(True, color=GRID, lw=0.8); a.set_axisbelow(True); a.set_xlim(0, 6900)
a.xaxis.set_major_formatter(lambda v, p: f'{v:,.0f}'.replace(',', ' '))
a.set_xlabel('тонн лунного грунта на жителя (энергетический эквивалент)')
f.text(0.02, 0.945, 'Во что обходится место для одного жителя', fontsize=13, fontweight='bold')
h = [Rectangle((0, 0), 1, 1, color=c) for c in (BLUE, ORANGE, AQUA)]
f.legend(h, ['экран из реголита', 'алюминий (×28)', 'азот с Земли (×296)'], loc='upper left', bbox_to_anchor=(0.01, 0.925), ncol=3, frameon=False, fontsize=10)
save(f, 'fig2-effort.png')

# ---- 3. spin limit
r = Q['rpm']
f, a = plt.subplots(figsize=(10, 5))
f.subplots_adjust(left=0.09, right=0.80, top=0.86, bottom=0.13)
a.plot(r['rpm'], r['D'], color=BLUE, lw=2)
a.axhline(r['B'], color=ORANGE, lw=2)
a.plot([r['cross']], [r['B']], 'o', ms=9, color=INK, mec='white', mew=2, zorder=5)
a.annotate(f"с {r['cross']:.1f} об/мин\nвыгоднее D".replace('.', ','), (r['cross'], r['B']), xytext=(r['cross'] + 0.12, r['B'] + 650), color=INK,
           arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
a.text(2.52, r['B'], 'B  два тора\n(1 об/мин)', va='center'); a.text(2.52, r['D'][15], 'D  Gemini Twin', va='center')
a.axvline(2, color=MUTED, lw=1.5, ls=(0, (6, 4))); a.text(2.03, 5600, 'предложенный предел\n2 об/мин', color=MUTED, va='top')
a.set(xlim=(1, 2.5), ylim=(0, 6000), xticks=[1, 1.25, 1.5, 1.75, 2, 2.25, 2.5]); a.yaxis.grid(True, color=GRID, lw=0.8); a.set_axisbelow(True); a.tick_params(length=0)
a.yaxis.set_major_formatter(lambda v, p: f'{v:,.0f}'.replace(',', ' '))
a.xaxis.set_major_formatter(lambda v, p: f'{v:.2f}'.replace('.', ',').rstrip('0').rstrip(','))
a.set_xlabel('допустимая скорость вращения, об/мин'); a.set_ylabel('т грунта-экв. на жителя')
a.set_title('Всё решает предел вращения', pad=16)
save(f, 'fig3-spin-limit.png')

# ---- 4. L5 orbit
f, ax = plt.subplots(1, 2, figsize=(12, 5), width_ratios=[1, 1.5])
f.subplots_adjust(left=0.07, right=0.97, top=0.86, bottom=0.14, wspace=0.22)
t = np.array(L5['track'])/1e3
a = ax[0]
a.plot(t[:365, 1], t[:365, 0], color=BLUE, lw=1.2); a.plot(0, 0, '+', ms=12, mew=2, color=INK)
a.text(3, 2.5, 'L5', color=INK, fontweight='bold', bbox=dict(fc='white', ec='none', pad=1))
a.set(aspect='equal', xlabel='вдоль орбиты Луны, тыс. км', ylabel='от Земли, тыс. км'); a.grid(color=GRID, lw=0.8); a.set_axisbelow(True)
a.set_title('Путь вокруг L5 за первый год')
b = ax[1]
b.plot(np.array(L5['T'])/365.25, np.array(L5['d'])/1e3, color=BLUE, lw=1.2)
b.axhline(L5['mean_km']/1e3, color=MUTED, lw=1.5, ls=(0, (6, 4)))
b.text(19.8, 278, f"пунктир: среднее, {L5['mean_km']/1e3:.0f} тыс. км", ha='right', color=MUTED)
b.set(xlim=(0, 20), ylim=(0, 300), xlabel='годы', ylabel='расстояние до L5, тыс. км', xticks=[0, 5, 10, 15, 20]); b.yaxis.grid(True, color=GRID, lw=0.8); b.set_axisbelow(True)
b.set_title('20 лет без единого включения двигателя')
for q in ax:
    q.tick_params(length=0)
save(f, 'fig4-l5.png')
