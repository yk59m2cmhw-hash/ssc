"""How hard is it to bring lunar shield material to a distant retrograde orbit (DRO) and to L5?
Circular Earth-Moon three-body problem, planar. Each trajectory is flown BACKWARDS from the station: arrival speed dv
relative to the station in every direction; if it meets the lunar surface within TMAX days, a mass driver there can throw
the load to the station, and dv is what the station has to absorb. Needs numpy, scipy.
Run: python3 delivery.py  -> delivery.json (about 50 s, needs orbit_L5.json from orbit.py L5)
"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

MU = 4902.800/(398600.4418 + 4902.800)
LU, RM = 384400.0, 1737.4/384400.0
TU = 27.321661*86400/(2*np.pi)          # s
VU = LU/TU                              # km/s
TMAX = 60*86400/TU                      # 60 days: SP-413 ch.5 gives 2 months for L2 -> L5


def acc(x, y, vx, vy):
    r1 = ((x + MU)**2 + y*y)**1.5
    r2 = ((x - 1 + MU)**2 + y*y)**1.5
    return (2*vy + x - (1 - MU)*(x + MU)/r1 - MU*(x - 1 + MU)/r2,
            -2*vx + y - (1 - MU)*y/r1 - MU*y/r2)


def jacobi(x, y, v2):
    return x*x + y*y + 2*(1 - MU)/np.hypot(x + MU, y) + 2*MU/np.hypot(x - 1 + MU, y) - v2


def f(t, s):
    return [s[2], s[3], *acc(*s)]


def dro(R):
    """Periodic DRO that crosses the Earth-Moon line R km on the Earth side of the Moon: start speed and period."""
    x0 = 1 - MU - R/LU
    hit = lambda t, s: s[1]
    hit.terminal, hit.direction = 2, 0

    def half(vy):
        s = solve_ivp(f, (0, 8), [x0, 0, 0, vy], events=hit, rtol=1e-10, atol=1e-12)
        return s.t_events[0][-1], s.y_events[0][-1]
    # moving retrograde around the Moon in the rotating frame: +y on the Earth side
    vs = np.linspace(0.97, 1.4, 60)*(np.sqrt(MU*LU/R) + R/LU)      # circular speed + turning of the frame
    g = []
    for v in vs:
        try:
            g.append(half(v)[1][2])
        except IndexError:
            g.append(np.nan)
    g = np.array(g)
    for i in range(len(vs) - 1):
        if np.isfinite(g[i]*g[i+1]) and g[i]*g[i+1] < 0 and abs(g[i]) < 0.5 and abs(g[i+1]) < 0.5:
            v = brentq(lambda q: half(q)[1][2], vs[i], vs[i+1])
            return x0, v, 2*half(v)[0]
    raise RuntimeError('no DRO')


def backward(x, y, vx, vy):
    """RK4 back in time, own step for each trajectory. Returns flight days to the lunar surface (nan = never)."""
    n = len(x)
    s = np.array([x, y, vx, vy]); t = np.zeros(n); out = np.full(n, np.nan); idx = np.arange(n)
    while len(idx):
        r2 = np.hypot(s[0] - 1 + MU, s[1]); r1 = np.hypot(s[0] + MU, s[1])
        h = -np.minimum(0.03, 0.06*np.minimum(np.sqrt(r2**3/MU), np.sqrt(r1**3)))
        def d(q):
            a = acc(*q); return np.array([q[2], q[3], a[0], a[1]])
        k1 = d(s); k2 = d(s + h/2*k1); k3 = d(s + h/2*k2); k4 = d(s + h*k3)
        s = s + h/6*(k1 + 2*k2 + 2*k3 + k4); t -= h
        r2 = np.hypot(s[0] - 1 + MU, s[1]); r1 = np.hypot(s[0] + MU, s[1])
        hit = r2 < RM
        out[idx[hit]] = t[hit]*TU/86400
        keep = ~hit & (t < TMAX) & (r1 > 6500/LU) & (r1 < 3.0)
        s, t, idx = s[:, keep], t[keep], idx[keep]
    return out


def miss(p, dv, th, days):
    """Fly the found route forwards from the Moon with precise steps; km of miss at the station per 1 mm/s of launch error."""
    a = [p[0], p[1], p[2] + dv/VU*np.cos(th), p[3] + dv/VU*np.sin(th)]
    T = days*86400/TU
    moon = solve_ivp(f, (0, -T), a, rtol=1e-11, atol=1e-13).y[:, -1]
    e = 1e-6/VU
    ends = [solve_ivp(f, (0, T), moon + np.array([0, 0, ux*e, uy*e]), rtol=1e-11, atol=1e-13).y[:2, -1] for ux, uy in ((0, 0), (1, 0), (0, 1))]
    u = moon[2:]/np.hypot(*moon[2:])
    along = np.hypot(*(u[0]*(ends[1] - ends[0]) + u[1]*(ends[2] - ends[0])))*LU          # speed error
    across = np.hypot(*(-u[1]*(ends[1] - ends[0]) + u[0]*(ends[2] - ends[0])))*LU        # direction error
    return max(along, across), float(np.hypot(moon[0] - 1 + MU, moon[1])*LU)


LIMITS = (10, 20, 60)                                          # allowed flight time, days


def search(points, dvs, nang=480):
    """points: rows x, y, vx, vy of the station (rotating frame). For each time limit: the smallest arrival speed
    (km/s) that still reaches the Moon, flight days, launch speed, miss per mm/s."""
    th = np.arange(nang)*2*np.pi/nang
    P, D, T = np.meshgrid(np.arange(len(points)), dvs/VU, th, indexing='ij')
    p = points[P.ravel()]
    vx = p[:, 2] + (D*np.cos(T)).ravel(); vy = p[:, 3] + (D*np.sin(T)).ravel()
    t = backward(p[:, 0], p[:, 1], vx, vy).reshape(P.shape)
    C = jacobi(p[:, 0], p[:, 1], vx**2 + vy**2).reshape(P.shape)
    vs = np.sqrt(np.maximum(0, (1 - MU)**2 + 2*(1 - MU) + 2*MU/RM - C))*VU
    res = {}
    for lim in LIMITS:
        rows = []
        for i in range(len(points)):
            ok = np.where(t[i] < lim, t[i], np.inf)
            j = np.flatnonzero(np.isfinite(ok).any(1))
            if len(j) == 0:
                rows.append([np.nan]*4); continue
            k = int(np.argmin(ok[j[0]]))
            m, _ = miss(points[i], dvs[j[0]], th[k], t[i, j[0], k])
            rows.append([dvs[j[0]], t[i, j[0], k], vs[i, j[0], k], m])
        res[lim] = rows
    return res


def show(name, res):
    for lim, rows in res.items():
        a = np.array(rows)
        n = np.isfinite(a[:, 0]).sum()
        if n == 0:
            print(f'{name:12s} до {lim} сут: нет пути'); continue
        q = np.nanmedian(a, 0)
        print(f'{name:12s} до {lim} сут: путь есть для {n} из {len(a)} мест; встреча {np.nanmin(a[:,0]):.2f} / {q[0]:.2f} / {np.nanmax(a[:,0]):.2f} км/с '
              f'(мин / медиана / макс), полёт {q[1]:.0f} сут, старт {q[2]:.2f} км/с, промах {q[3]:.1f} км на 1 мм/с')


DVS = np.concatenate([np.arange(0.02, 0.4, 0.02), np.arange(0.4, 1.3, 0.05)])


def target(name):
    if name == 'L2':
        # check against SP-413 ch.5: a load launched from the Moon meets the L2 catcher at 200 m/s
        x2 = brentq(lambda x: x - (1 - MU)/(x + MU)**2 - MU/(x - 1 + MU)**2, 1 - MU + 0.05, 1.5)
        return name, search(np.array([[x2, 0, 0, 0]]), DVS), {}
    if name.startswith('DRO'):
        x0, v, T = dro(float(name[4:])*1e3)
        s = solve_ivp(f, (0, T), [x0, 0, 0, v], t_eval=np.linspace(0, T, 13)[:-1], rtol=1e-10, atol=1e-12).y.T
        far = np.hypot(s[:, 0] - 1 + MU, s[:, 1])*LU
        return name, search(s, DVS), dict(period_d=T*TU/86400, min_km=far.min(), max_km=far.max(), vy=v*VU)
    ex = np.array([0.5 - MU, -np.sqrt(3)/2])
    if name == 'L5 точка':
        return name, search(np.array([[*ex, 0, 0]]), DVS), {}
    # 12 places of the 20-year orbit found by orbit.py (radial, along-track offsets, daily)
    tr = np.array(json.load(open('orbit_L5.json'))['track'])/LU
    v = np.gradient(tr, 86400/TU, axis=0)
    er = np.array([0.5, -np.sqrt(3)/2]); et = np.array([np.sqrt(3)/2, 0.5])
    i = np.linspace(20, 1400, 12).astype(int)
    return name, search(np.hstack([ex + tr[i, :1]*er + tr[i, 1:]*et, v[i, :1]*er + v[i, 1:]*et]), DVS), {}


if __name__ == '__main__':
    from multiprocessing import Pool
    out = {}
    with Pool(4) as pool:
        for nm, res, info in pool.imap(target, ['L5 орбита', 'DRO 70', 'DRO 60', 'DRO 45', 'DRO 30', 'L5 точка', 'L2'], chunksize=1):
            if info:
                print(nm, {k: round(v, 3) for k, v in info.items()})
            show(nm, res)
            out[nm] = dict(routes=res, **info)
    # station D at both places: reaction mass to stop the shield loads, Earth cargo, build time
    import concepts as c
    d = c.best_valley(10119, 67.0, 2.0, 20.0, c.points_dirs(), 2)
    VE = 4.0                                    # km/s, rotary pellet launcher, SP-413 ch.5
    print('\nСтанция D: экран %.2f Мт' % (d['shield_t']/1e6))
    for nm, key, lim, leo in (('L5', 'L5 орбита', 20, 3.91), ('DRO 70', 'DRO 70', 10, 3.55), ('DRO 60', 'DRO 60', 10, 3.55), ('DRO 45', 'DRO 45', 10, 3.55)):
        q = np.nanmedian(np.array(out[key]['routes'][lim]), 0)          # leo: km/s from low Earth orbit, chapters/01
        fr = np.exp(q[0]/VE) - 1
        n2 = c.N2_IDX*np.exp((leo - 3.91)*1e3/(380*c.G0))
        e = d['shield_pp']*(1 + fr) + c.AL_IDX*d['al_pp'] + n2*d['n2_pp']
        yr = d['shield_t']*1e3*(1 + fr)/c.FLOW
        out['station ' + nm] = dict(dv=q[0], days=q[1], reaction_mass_share=fr, years_shield=yr, effort_pp=e)
        print(f'  {nm}: встреча {q[0]:.2f} км/с, полёт {q[1]:.0f} сут, грунт на торможение {100*fr:.1f} % ({fr*d["shield_t"]/1e3:.0f} кт), '
              f'экран за {yr:.2f} года, затраты {e:,.0f} т-экв/чел')
    # check: low lunar orbit (100 km) -> DRO by the same routes, NASA gives 0.83 km/s for 4 days (polar)
    q = np.nanmedian(np.array(out['DRO 70']['routes'][10]), 0)
    mu, r0, r1 = 4902.8, 1737.4, 1837.4
    print(f"  проверка: с низкой орбиты Луны на DRO 70 {np.sqrt(q[2]**2 - 2*mu*(1/r0 - 1/r1)) - np.sqrt(mu/r1) + q[0]:.2f} км/с, у NASA 0,83")
    json.dump(out, open('delivery.json', 'w'), ensure_ascii=False, default=float)
