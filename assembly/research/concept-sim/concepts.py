"""Equal-terms model of the station concepts: geometry, dose-driven shield, structure, N2,
spin stability, leak time, build-up of population. SI units inside, t and Mt in the tables.
Every concept gets the same people, the same floor rule, the same dose limit and the same materials.
Needs numpy. Run: python3 concepts.py  -> prints the tables and writes results.json
"""
import json
from math import pi, sqrt, log
import numpy as np
import dose as ds

G0 = 9.80665
RPM = 2*pi/60
# ---- shared inputs (IDs = calc/design-parameters.md) ----
P_AIR = 92e3            # Pa, D11 (DD2)
RHO_N2 = 0.8011         # kg/m3 at 69.7 kPa, 293 K (concept-brief K1)
SIG, RHO_AL = 200e6, 2700.0   # working stress and density of aluminium, chapters/02
RIBS = 156/120          # hull with ribs / bare skin, SP-413 D23 / printed skin (chapters/02 Check 4)
M_INT = 53e3            # kg/person interior (soil, water, buildings), D25 / R01
G_FLOOR = 0.95          # g at the main floor, R02
VOL_LIVE = 823.0        # m3/person, R10
VOL_FARM = 44.0*3.0     # m3/person: 44 m2 crop area (R12) x 3 m tier pitch (ASSUMPTION)
AREA_LIVE, AREA_FARM = 47.0, 20.0   # m2/person, R06, R07
E_RAW = 0.5*2380.0**2/0.7/1e6       # MJ/kg to throw 1 kg off the Moon: escape speed (ch01 C8), 70 % driver efficiency (ASSUMPTION)
E_AL = (115e6 + 76e6)*86400/150e3/1e6  # MJ/kg aluminium: SP-413 ch.5 plant, 115 MW el + 76 MW heat for 150 t/day
AL_IDX = E_AL/E_RAW + 1             # 1 kg of aluminium = this many kg of raw regolith, by energy
LEO_PROP = 35.0         # kg propellant per kg in LEO (ASSUMPTION: 2.5-3 % payload fraction)
MR_L5 = 1.1*np.exp(3911/(380*G0))     # kg in LEO per kg at L5: 3.91 km/s (ch01 C2), Isp 380 s, 10 % dry mass (ASSUMPTION)
E_N2 = LEO_PROP*MR_L5*10.9            # MJ/kg: methane-oxygen propellant 50 MJ/kg fuel / 4.6
N2_IDX = E_N2/E_RAW                   # 1 kg from Earth = this many kg of raw regolith, by energy
FLOW = 1.2e9            # kg/yr lunar material, SP-413 ch.6
IMMIG = 2000.0          # people/yr, SP-413 Table 6-7
SUB = 6.0               # m under the floor: 3 m crop tier + 3 m services (44 m2 of crops fit under 47 m2 of floor)
GAP, CLEAR_DRUM = 20.0, 8.0   # m: axial gap between twin drums; gap drum-shield (SP-413 torus: 1.5 m) (design choices)


def omega_for(g, R):
    return sqrt(g*G0/R)


def leak_hours(V, hole=1.0, cd=0.6, frac=0.7):
    """Hours until pressure falls to 70 % through a 1 m2 hole (choked flow, isothermal 293 K)."""
    return V/(198.5*cd*hole)*log(1/frac)/3600


def pack(name, **k):
    k['name'] = name
    return k


def points_dirs(n=6000, seed=2):
    return ds.isotropic(n, np.random.default_rng(seed))


def effort(c, al=None, n2=None):
    return c['shield_pp'] + (AL_IDX if al is None else al)*c['al_pp'] + (N2_IDX if n2 is None else n2)*c['n2_pp']


def finish(c, limit, dirs, sigma=None):
    """Dose-driven shield + structure + totals. c needs: factors, surfaces, hull(sig_t)->dict, pop, volumes."""
    s_req = ds.required_sigma(c['factors'](dirs), limit) if sigma is None else sigma
    c['sigma_req'] = s_req                       # t/m2, all matter between people and space
    st = c['hull'](s_req)                        # kg of aluminium and skin credit per surface
    shield = 0.0
    for key, area in c['surfaces'].items():
        shield += area*max(s_req*1e3 - st['skin'].get(key, 0.0), 0.0)
    c['shield_t'] = shield/1e3
    c['al_t'] = st['al']/1e3
    c['n2_t'] = sum(c['volumes'])*RHO_N2/1e3
    pop = c['pop']
    c['shield_pp'] = c['shield_t']/pop
    c['al_pp'] = c['al_t']/pop
    c['n2_pp'] = c['n2_t']/pop
    c['effort_pp'] = effort(c)                   # t of raw-regolith equivalent per person
    c['area_pp'] = sum(c['surfaces'].values())/pop
    c['home_loss'] = max(c['vol_pop'])/pop               # people who lose their home if the worst volume fails
    c['refuge_m3'] = (sum(c['volumes']) - max(c['volumes']))/pop
    c['leak_h'] = leak_hours(min(c['volumes']))
    c['coriolis'] = 2*5.0/c['rim_v']
    return c


# ---------------------------------------------------------------- shapes
def torus(name, R, r, n, a_pp, rpm=1.0, spacing=100.0):
    w = rpm*RPM
    proj = 2*pi*R*2*r*n
    pop = proj/a_pp
    V1 = 2*pi**2*R*r*r
    As = 4*pi**2*R*(r + 2.35)*n
    zc = [(i - (n - 1)/2)*spacing for i in range(n)]

    def factors(d):
        out = []
        for z in (0.0, 0.45*r, 0.9*r):
            for h in (2.0, 0.3*r):
                if (h**2 + z**2) >= (0.97*r)**2:
                    continue
                p = np.array([R - h, 0, zc[0] + z])
                out.append(sum(ds.torus_factor(p, d, R, r, zz) for zz in zc))
        return out

    def hull(s):
        g = w*w*R
        pg = pop/n*M_INT*g/(2*pi*R*2*r)
        tm = P_AIR*r/SIG*(2*R - r)/(2*(R - r))
        th = (P_AIR/2*r/R + pg/pi)*R/(SIG - RHO_AL*g*R)
        t = max(tm, th)
        return dict(al=RHO_AL*t*4*pi**2*R*r*n*RIBS, skin={'tube': RHO_AL*t})
    return pack(name, kind='torus', R=R, r=r, rpm=rpm, pop=pop, volumes=[V1]*n, vol_pop=[pop/n]*n,
                surfaces={'tube': As}, factors=factors, hull=hull, rim_v=w*R, g_floor=w*w*R/G0,
                g_lo=w*w*(R - 0.5*r)/G0, open_width=2*r, height=r, stab=None,
                dims=f'{n} × R {R:.0f} м, труба Ø{2*r:.0f} м', moving=n, L=None)


def dome(R, k):
    """Spherical end dome of height k*R. Returns area, volume, aluminium mass at the cabin pressure (dome skin +
    compression ring at the joint), terrace floor area with r >= 0.9 R, and ring elements (fraction, r, z)."""
    Rc = R*(1 + k*k)/(2*k)
    area = pi*R*R*(1 + k*k)
    h = k*R
    vol = pi*h/6*(3*R*R + h*h)
    skin = RHO_AL*P_AIR*Rc/(2*SIG)*area
    cosb = sqrt(max(1 - (R/Rc)**2, 0))
    ring = 2*pi*R*RHO_AL*(P_AIR*Rc/2*cosb)*R/SIG
    z = np.linspace(0, h, 400)
    zc = h - Rc
    r = np.sqrt(np.maximum(Rc**2 - (z - zc)**2, 0))
    floor = float(np.trapezoid(np.where(r >= 0.9*R, 2*pi*r, 0), z)) if k >= 0.5 else 0.0
    return dict(area=area, vol=vol, skin=skin, ring=ring, floor=floor, z=z, r=r)


def inertia_ratio(rings):
    """Is/It about the centre of mass for ring elements (mass, radius, z)."""
    m = np.concatenate([np.atleast_1d(x[0]) for x in rings])
    r = np.concatenate([np.atleast_1d(x[1]) for x in rings])
    z = np.concatenate([np.atleast_1d(x[2]) for x in rings])
    zc = (m*z).sum()/m.sum()
    return float((m*r*r).sum()/(m*(r*r/2 + (z - zc)**2)).sum())


def drum(name, R, L, n, a_pp, twin=False, static_shield=True, ko=1.0, ki=0.3):
    """n separate drums, or a coaxial counter-rotating twin (n = 2) in one common shield cocoon.
    L = straight length of one drum; ko / ki = outer / inner end-dome height divided by R."""
    w = omega_for(G_FLOOR, R)
    g = w*w*R
    Do, Di = dome(R, ko), dome(R, ki if twin else ko)
    pop = (2*pi*R*L + Do['floor'] + Di['floor'])*n/a_pp
    V1 = pi*R*R*L + Do['vol'] + Di['vol']
    off = CLEAR_DRUM if static_shield else 2.0
    Rs = R + off
    if twin:
        Ltot = 2*L + GAP + 2*ki*R                      # the side shield also covers the lens between the inner domes
        surf = {'side': 2*pi*Rs*Ltot, 'cap': 2*pi*Rs**2*(1 + ko*ko)}
    else:
        Ltot = L
        surf = {'side': 2*pi*Rs*L*n, 'cap': 2*pi*Rs**2*(1 + ko*ko)*n}

    def factors(d):
        zs = (Ltot/2 - 3, Ltot/2 - L/2, Ltot/2 - L + 3) if twin else (0.0, L/2 - 3)
        out = [ds.capsule_factor(np.array([R - h, 0, z]), d, Rs, Ltot/2, ko, ko) for h in (2.0, 18.0) for z in zs]
        if Do['floor'] > 0:                            # terrace at the 0.9 R line of the outer dome
            i = int(np.argmax(Do['r'] < 0.9*R))
            out.append(ds.capsule_factor(np.array([0.9*R - 2, 0, Ltot/2 + Do['z'][i]]), d, Rs, Ltot/2, ko, ko))
        return out

    def hull(s):
        qs = 0.0 if static_shield else s*1e3*g
        qi = M_INT*g/a_pp                              # interior load on every m2 of floor
        t = max((P_AIR + qs + qi)*R/(SIG - RHO_AL*g*R), P_AIR*R/2/SIG)
        dsk = Do['skin'] + Di['skin'] + Do['ring'] + Di['ring']
        dsk += RHO_AL/SIG*w*w*M_INT/a_pp*(Do['floor'] + Di['floor'])*(0.95*R)**2
        if not static_shield:                          # radial load of the spinning dome shield (virial theorem)
            for D, on in ((Do, 1), (Di, 0 if twin else 1)):
                wt = D['area']/len(D['r'])*s*1e3*on
                dsk += RHO_AL/SIG*w*w*float((wt*D['r']**2).sum())
        return dict(al=(RHO_AL*t*2*pi*R*L + dsk)*n*RIBS,
                    skin={'side': RHO_AL*t, 'cap': Do['skin']/Do['area']}, t=t, one=(RHO_AL*t*2*pi*R*L, dsk))

    def stab(s):
        side, dsk = hull(s)['one']
        z = np.linspace(-L/2, L/2, 200)
        ms = side*RIBS + 2*pi*R*L/a_pp*M_INT + (0 if static_shield else 2*pi*R*L*s*1e3)
        rings = [(np.full(200, ms/200), np.full(200, R), z)]
        for D, sg, sh in ((Do, 1, 1), (Di, -1, 0 if twin else 1)):
            nn = len(D['r'])
            m = (D['skin'] + D['ring'])*RIBS + D['floor']/a_pp*M_INT + (0 if static_shield else sh*D['area']*s*1e3)
            rings.append((np.full(nn, m/nn), D['r'], sg*(L/2 + D['z'])))
        return inertia_ratio(rings)
    return pack(name, kind='twin' if twin else 'drum', R=R, r=None, L=L, ko=ko, ki=ki, rpm=w/RPM, pop=pop,
                volumes=[V1]*n, vol_pop=[pop/n]*n, surfaces=surf, factors=factors, hull=hull,
                rim_v=w*R, g_floor=g/G0, g_lo=w*w*(R - 18)/G0, open_width=2*R, height=2*R, stab=stab,
                static=static_shield, dims=f'{n} × R {R:.0f} м, L {L:.0f} м, купола {ko:.1f}/{ki if twin else ko:.1f}R',
                moving=n if static_shield else (1 if twin else 0))


def valley(name, R, W, n, a_pp, H=50.0, common=True):
    """n ring-shaped 'valleys' (wide annular drums): floor radius R, width W, clear height H, vacuum core.
    Radial ties (tension 'trees') hold floor and ceiling together, so hoop tension is p*H instead of p*R.
    common = True: all rings sit in ONE static shield cylinder with flat ends and spin in opposite directions."""
    w = omega_for(G_FLOOR, R)
    g = w*w*R
    pop = 2*pi*R*W*n/a_pp
    Ro, Ri = R + SUB, R - H
    V1 = pi*(Ro**2 - Ri**2)*W
    Rs = Ro + CLEAR_DRUM
    Ls = n*W + (n - 1)*GAP + 2*CLEAR_DRUM
    if common:
        surf = {'side': 2*pi*Rs*Ls, 'cap': 2*pi*Rs**2}
    else:
        Ls = W + 2*CLEAR_DRUM
        surf = {'side': 2*pi*Rs*Ls*n, 'cap': 2*pi*Rs**2*n}

    def factors(d):
        zout = Ls/2 - CLEAR_DRUM
        return [ds.capsule_factor(np.array([R - h, 0, z]), d, Rs, Ls/2, 0, 0) for h in (2.0, 18.0, 0.8*H)
                for z in (zout - 3, zout - W/2, zout - W + 3)]

    def hull(s):
        m_load = pop/n*M_INT
        # virial theorem, every load path uniaxial (no biaxial credit): 3 p V + w^2 m r^2
        al = RHO_AL/SIG*(3*P_AIR*V1 + w*w*m_load*R*R)
        al /= 1 - RHO_AL*w*w*R*R/SIG                    # the metal carries its own weight
        return dict(al=al*n*RIBS, skin={'side': RHO_AL*(P_AIR*H + M_INT*g/a_pp*R)/SIG})

    def stab(s):
        m = np.full(200, 1.0)
        return inertia_ratio([(m, np.full(200, R), np.linspace(-W/2, W/2, 200))])
    return pack(name, kind='twin' if common and n == 2 else 'drum', R=R, r=None, L=W, H=H, rpm=w/RPM, pop=pop,
                volumes=[V1]*n, vol_pop=[pop/n]*n, surfaces=surf, factors=factors, hull=hull, rim_v=w*R,
                g_floor=g/G0, g_lo=w*w*(R - 18)/G0, open_width=W, height=H, stab=stab, static=True,
                dims=f'{n} × R {R:.0f} м, ширина {W:.0f} м, высота {H:.0f} м', moving=n)


def best_valley(pop, a_pp, rpm_max, limit, dirs, n=2, H=50.0, common=True, ratio=1.2, sig=None):
    Rmin = G_FLOOR*G0/(rpm_max*RPM)**2
    best = None
    for R in Rmin*np.array([1, 1.05, 1.1, 1.2, 1.3, 1.45, 1.6, 1.8, 2.1, 2.5]):
        c = valley('x', R, pop*a_pp/(2*pi*R*n), n, a_pp, H, common)
        if c['stab'](0) < ratio:
            continue
        c = finish(c, limit, dirs, sig)
        if best is None or c['effort_pp'] < best['effort_pp']:
            best = c
    return best


def sphere(name, R, n, a_pp):
    """Bernal-type sphere(s) in a static shield: homes on terraces where gravity is 0.9 of the equator or more."""
    w = omega_for(1.0, R)
    th = np.arccos(0.9)
    floor = 2*pi*R*R*(th + np.sin(th)*np.cos(th))*n
    pop = floor/a_pp
    V1 = 4/3*pi*R**3
    Rs = R + CLEAR_DRUM

    def factors(d):
        return [ds.sphere_factor(np.array([(R - h)*np.cos(t), 0, (R - h)*np.sin(t)]), d, Rs)
                for h in (2., 18.) for t in (0., th)]

    def hull(s):
        al = RHO_AL/SIG*(1.5*P_AIR*V1*n + w*w*pop*M_INT*(0.95*R)**2)
        return dict(al=al*RIBS, skin={'shell': al/(4*pi*R*R*n)})

    def stab(s):
        z = np.linspace(-R, R, 801)
        z = (z[1:] + z[:-1])/2
        r = np.sqrt(R*R - z*z)
        zi = np.linspace(-R*np.sin(th), R*np.sin(th), 200)
        ri = np.sqrt(R*R - zi*zi)
        return inertia_ratio([(np.full(800, hull(s)['al']/n/800), r, z), (pop/n*M_INT*ri**2/(ri**2).sum(), ri, zi)])
    return pack(name, kind='sphere', R=R, r=None, L=None, rpm=w/RPM, pop=pop, volumes=[V1]*n,
                vol_pop=[pop/n]*n, surfaces={'shell': 4*pi*Rs**2*n}, factors=factors, hull=hull,
                rim_v=w*R, g_floor=1.0, g_lo=0.9, open_width=2*R, height=2*R, stab=stab, static=True,
                dims=f'{n} × R {R:.0f} м', moving=n)


def dumbbell(name, pop, rpm=1.0):
    """Two spherical pods on a tether, filled with stacked decks (no open sky): the mass-only optimum."""
    w = rpm*RPM
    Rc = G_FLOOR*G0/w**2
    a = (pop/2*(VOL_LIVE + 915.0)*3/4/pi)**(1/3)     # stacked decks: full SP-413 volume R10 + R11
    V1 = 4/3*pi*a**3
    g = G_FLOOR*G0

    def factors(d):
        return [ds.sphere_factor(np.array([x, 0, 0]), d, a + 2) for x in (0.0, a - 2)]

    def hull(s):
        m_pod = 4*pi*(a + 2)**2*s*1e3 + pop/2*M_INT
        al = RHO_AL/SIG*(1.5*P_AIR*V1 + m_pod*g*(a + Rc))      # pod shell + load frame + tether to the hub
        return dict(al=2*al*RIBS, skin={'shell': RHO_AL*P_AIR*a/2/SIG})
    return pack(name, kind='dumbbell', R=Rc, r=a, L=None, rpm=rpm, pop=pop, volumes=[V1]*2, vol_pop=[pop/2]*2,
                surfaces={'shell': 8*pi*(a + 2)**2}, factors=factors, hull=hull, rim_v=w*Rc, g_floor=G_FLOOR,
                g_lo=w*w*(Rc - a)/G0, open_width=2*a, height=17.5, stab=None,
                dims=f'2 сферы Ø{2*a:.0f} м, плечо {Rc:.0f} м', moving=0)


# ---------------------------------------------------------------- optimiser for the drum families
def best_drum(pop, a_pp, rpm_max, limit, dirs, n=1, twin=False, static_shield=True, ratio=1.2, key='effort_pp', sig=None):
    """Smallest-effort drum for a given population. Scan R and dome heights; L follows from the floor area;
    each drum must be spin-stable on its own (Is/It >= ratio)."""
    Rmin = G_FLOOR*G0/(rpm_max*RPM)**2
    best = None
    for R in Rmin*np.array([1, 1.05, 1.1, 1.2, 1.3, 1.45, 1.6, 1.8, 2.1, 2.5]):
        for ko in (0.3, 0.5, 0.7, 1.0):
            for ki in ((0.15, 0.2, 0.3, 0.4, 0.5) if twin else (ko,)):
                fl = dome(R, ko)['floor'] + dome(R, ki)['floor']
                L = (pop*a_pp/n - fl)/(2*pi*R)
                if L < 0.1*R:
                    continue
                c = drum('x', R, L, n, a_pp, twin, static_shield, ko, ki)
                s0 = 7.5 if sig is None else sig
                if c['stab'](s0) < ratio:
                    continue
                c = finish(c, limit, dirs, s0)
                if best is None or c[key] < best[key]:
                    best = c
    if best is None:
        return None
    b = drum(best['name'], best['R'], best['L'], n, a_pp, twin, static_shield, best['ko'], best['ki'])
    return finish(b, limit, dirs)


def timeline(phases, years=40, flow=FLOW):
    """phases: list of (raw-equivalent mass kg, people housed). Returns t, population(t), first-family year."""
    t = np.linspace(0, years, years*50 + 1)
    pop = np.zeros_like(t)
    done, cap_t, tot = 0.0, [], 0.0
    for m, p in phases:
        done += m/flow
        cap_t.append((done, p))
    dt = t[1] - t[0]
    for i in range(1, len(t)):
        cap = sum(p for td, p in cap_t if t[i] >= td)
        pop[i] = min(cap, pop[i-1] + IMMIG*dt)
    first = cap_t[0][0]
    return t, pop, first, float(np.trapezoid(pop[t <= 30], t[t <= 30]))


def phases_of(c):
    s = c['shield_t']*1e3
    k = c['kind']
    al = c['al_t']*1e3
    if k == 'twin':          # half the cocoon plus a temporary inner wall; the wall is later re-used for drum 2
        a = c['surfaces']
        tot = sum(a.values())
        first = (a['side']/2 + a['cap']/2 + pi*c['R']**2)/tot*s
        return [(first + al/2, c['pop']/2), (s - first + al/2, c['pop']/2)]
    n = len(c['volumes'])
    if k == 'dumbbell':
        n = 1                # cannot spin with one pod
    return [((s + al)/n, c['pop']/n)]*n


def combine(name, a, b, dims):
    """Concept C: a + b built one after the other."""
    pop = a['pop'] + b['pop']
    c = dict(name=name, kind='combo', pop=pop, dims=dims, R=b['R'], L=None, r=b['r'], rpm=a['rpm'],
             volumes=a['volumes'] + b['volumes'], shield_t=a['shield_t'] + b['shield_t'], al_t=a['al_t'] + b['al_t'],
             n2_t=a['n2_t'] + b['n2_t'], sigma_req=(a['sigma_req']*a['pop'] + b['sigma_req']*b['pop'])/pop,
             home_loss=b['pop']/pop, refuge_m3=sum(a['volumes'])/pop, leak_h=min(a['leak_h'], b['leak_h']),
             coriolis=max(a['coriolis'], b['coriolis']), open_width=b['open_width'], height=b['height'],
             moving=a['moving'] + b['moving'], g_floor=a['g_floor'], rim_v=a['rim_v'],
             area_pp=(a['area_pp']*a['pop'] + b['area_pp']*b['pop'])/pop, phases=phases_of(a) + phases_of(b))
    for k in ('shield', 'al', 'n2'):
        c[k + '_pp'] = c[k + '_t']/pop
    c['effort_pp'] = effort(c)
    c['stab_val'] = a.get('stab_val')
    return c


def build_all(a_pp, limit, dirs, rpm_max=2.0):
    out = {}
    A = finish(torus('A «Tranquility»', 830, 65, 1, a_pp), limit, dirs)
    pop = A['pop']                                 # everyone else is sized for the same number of people
    B = finish(torus('B «Gemini»', 830, 32.5, 2, a_pp), limit, dirs)
    E1 = finish(drum('Eagle', 212, 100, 1, a_pp, ko=0.3), limit, dirs)
    E1['stab_val'] = E1['stab'](E1['sigma_req'])
    C = combine('C «Small Step»', E1, A, 'барабан R 212 × 100 м, потом тор A')
    # two spheres scaled to the same population as A; not below 224 m (2 rpm at 1 g)
    S = finish(sphere('Сферы Бернала', max(224.0, 224*sqrt(pop/sphere('', 224, 2, a_pp)['pop'])), 2, a_pp), limit, dirs)
    D = finish(dumbbell('Гантель (этажи)', pop), limit, dirs)
    F = best_drum(pop, a_pp, rpm_max, limit, dirs); F['name'] = 'Один открытый барабан (тип Kalpana)'
    H1 = best_drum(pop, a_pp, rpm_max, limit, dirs, n=2, twin=True); H1['name'] = 'Два открытых барабана, общий экран'
    V1 = best_valley(pop, a_pp, rpm_max, limit, dirs, n=1); V1['name'] = 'Одна кольцевая долина'
    V2 = best_valley(pop, a_pp, rpm_max, limit, dirs, n=2, common=False); V2['name'] = 'Две долины, раздельные экраны'
    V = best_valley(pop, a_pp, rpm_max, limit, dirs, n=2); V['name'] = 'D «Gemini Twin»'
    for k, c in zip('A B C S G F H1 V1 V2 D'.split(), (A, B, C, S, D, F, H1, V1, V2, V)):
        if c.get('stab') is not None:
            c['stab_val'] = c['stab'](c['sigma_req'])
        if 'phases' not in c:
            c['phases'] = phases_of(c)
        t, p, first, py = timeline(c['phases'])
        c.update(first_yr=first, py30=py, last_yr=float(sum(m for m, _ in c['phases'])/FLOW))
        out[k] = c
    return out


def table(res):
    print('| Концепт | Размеры | об/мин | людей | экран нужен т/м² | площадь экрана м²/чел | экран Мт | экран т/чел | Al кт | '
          'усилие т-экв/чел | N₂ т/чел | Is/It | без дома при потере 1 объёма | укрытие м³/чел | падение до 70 % ч | первые семьи, год | чел-лет к 30 г |')
    print('|' + '---|'*17)
    for k, c in res.items():
        sv = c.get('stab_val')
        print(f"| {c['name']} | {c['dims']} | {c['rpm']:.2f} | {c['pop']:,.0f} | {c['sigma_req']:.1f} | {c['area_pp']:.0f} | "
              f"{c['shield_t']/1e6:.2f} | {c['shield_pp']:,.0f} | {c['al_t']/1e3:,.0f} | {c['effort_pp']:,.0f} | {c['n2_pp']:.2f} | "
              f"{'—' if sv is None else f'{sv:.2f}'} | {100*c['home_loss']:.0f} % | {c['refuge_m3']:,.0f} | {c['leak_h']:.0f} | "
              f"{c['first_yr']:.1f} | {c['py30']/1e3:,.0f} тыс. |")


def clean(c):
    return {k: v for k, v in c.items() if isinstance(v, (int, float, str, list, dict, type(None))) and not callable(v)}


if __name__ == '__main__':
    dirs = points_dirs()
    print(f'E_raw = {E_RAW:.2f} MJ/kg, E_Al = {E_AL:.0f}, E_N2 = {E_N2:.0f}; 1 kg Al = {AL_IDX:.1f} kg raw, 1 kg N2 = {N2_IDX:.0f} kg raw\n')
    save = {}
    for tag, a, lim in (('main', AREA_LIVE + AREA_FARM, 20.0), ('farm_under', AREA_LIVE, 20.0), ('dose5', AREA_LIVE + AREA_FARM, 5.0)):
        print(f'\n### {tag}: {a:.0f} м²/чел открытого пола, предел {lim:.0f} мЗв/год\n')
        r = build_all(a, lim, dirs)
        table(r)
        save[tag] = {k: clean(c) for k, c in r.items()}
    # dose that the old 4.5 t/m2 shield really gives
    print('\n### Доза при старом экране 4,5 т/м²\n')
    for k, c in (('A', torus('A', 830, 65, 1, 47)), ('B', torus('B', 830, 32.5, 2, 47))):
        d = [ds.dose(4.5*f).mean() for f in c['factors'](dirs)]
        print(f'  {k}: {min(d):.0f}–{max(d):.0f} мЗв/год')
        save['old_dose_' + k] = [float(min(d)), float(max(d))]
    # D: second estimate of the metal from separate walls, and the case where the side shield spins with the valleys
    d = build_all(67.0, 20.0, dirs)['D']
    R, W, H, w = d['R'], d['L'], d['H'], d['rpm']*RPM
    Ro, Ri, D_ = R + SUB, R - H, H + SUB
    floor = (P_AIR*D_ + M_INT*w*w*R/67.0*R)/(SIG - RHO_AL*w*w*R*R)*2*pi*Ro*W        # hoop
    ceil = P_AIR*D_/2/SIG*2*pi*Ri*W                                                  # axial pull of the end walls
    ends = P_AIR*D_/2/SIG*pi/2*2*pi*(Ro**2 - Ri**2)                                  # half-round end walls
    ties = P_AIR/SIG*2*pi*(Ro + Ri)/2*W*D_                                           # radial ties floor-ceiling
    al = 2*RIBS*RHO_AL*(floor + ceil + ends + ties)/1e6
    print(f"\nD, металл по отдельным стенкам: {al:.0f} кт (модель: {d['al_t']/1e3:.0f} кт)")
    Rs = Ro + CLEAR_DRUM
    extra = RIBS*RHO_AL/SIG*w*w*Rs**2*2*pi*Rs*(2*W + GAP)*d['sigma_req']*1e3
    print(f"D, если боковой экран вращается вместе с долинами: +{extra/1e6:.0f} кт металла, "
          f"усилие {d['effort_pp'] + AL_IDX*extra/1e3/d['pop']:,.0f} т-экв/чел")
    json.dump(save, open('results.json', 'w'), ensure_ascii=False, indent=1, default=float)
