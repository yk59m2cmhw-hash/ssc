"""Where should the station fly? Free flight (no thrust) of thousands of test stations for years in the real
Earth-Moon-Sun geometry (ERFA lunar and solar ephemerides shipped with astropy; point masses, no light pressure).
Needs numpy, astropy. Run: python3 orbit.py L5|L4|DRO|lin|leo   -> orbit_<case>.json
"""
import json
import sys
import numpy as np

MU_E, MU_M, MU_S = 398600.4418, 4902.800, 1.32712440018e11   # km3/s2
R_E, R_M, R_S = 6378.1, 1737.4, 695700.0
DAY = 86400.0


def ephemeris(jd0, days, h):
    """Geocentric Moon and Sun (km, J2000 axes) on a grid of h/2 seconds."""
    from astropy.coordinates import get_body_barycentric, solar_system_ephemeris
    from astropy.time import Time
    n = int(round(days*DAY/h))*2 + 1
    t = Time(jd0, format='jd', scale='tdb') + np.arange(n)*(h/2)/DAY*1.0*__import__('astropy.units', fromlist=['day']).day
    with solar_system_ephemeris.set('builtin'):
        e = get_body_barycentric('earth', t).xyz.to_value('km').T
        m = get_body_barycentric('moon', t).xyz.to_value('km').T
        s = get_body_barycentric('sun', t).xyz.to_value('km').T
    return m - e, s - e


def acc(r, m, s):
    dm, dsn = m - r, s - r
    r3 = (r*r).sum(1)**1.5
    m3 = (dm*dm).sum(1)**1.5
    s3 = (dsn*dsn).sum(1)**1.5
    return (-MU_E*r/r3[:, None] + MU_M*(dm/m3[:, None] - m/np.dot(m, m)**1.5)
            + MU_S*(dsn/s3[:, None] - s/np.dot(s, s)**1.5))


def fly(r, v, M, S, h, sample, alive_fn):
    """RK4 for all test stations at once. alive_fn marks the ones that left; returns life (days) and samples."""
    n = (len(M) - 1)//2
    life = np.full(len(r), n*h/DAY)
    alive = np.ones(len(r), bool)
    out = []
    idx = np.arange(len(r))
    for i in range(n):
        if i % sample == 0:
            ok = alive_fn(r, M[2*i], v)
            if not ok.all():
                gone = idx[~ok]
                life[gone] = i*h/DAY
                r, v, idx = r[ok], v[ok], idx[ok]
                if len(r) == 0:
                    break
            out.append((i*h, idx.copy(), r.copy()))
        m0, m1, m2, s0, s1, s2 = M[2*i], M[2*i+1], M[2*i+2], S[2*i], S[2*i+1], S[2*i+2]
        k1 = acc(r, m0, s0)
        v2 = v + h/2*k1
        k2 = acc(r + h/2*v, m1, s1)
        v3 = v + h/2*k2
        k3 = acc(r + h/2*v2, m1, s1)
        v4 = v + h*k3
        k4 = acc(r + h*v3, m2, s2)
        r = r + h/6*(v + 2*v2 + 2*v3 + v4)
        v = v + h/6*(k1 + 2*k2 + 2*k3 + k4)
    return life, out, idx


def moon_frame(m, vm):
    ex = m/np.linalg.norm(m)
    ez = np.cross(m, vm); ez /= np.linalg.norm(ez)
    return np.array([ex, np.cross(ez, ex), ez])


def shadow(r, m, s):
    """0..1 part of the Sun hidden from r (geocentric) by Earth or Moon; simple disc overlap (linear in penumbra)."""
    best = 0.0
    ds = s - r
    rs = np.linalg.norm(ds)
    a_s = np.arcsin(R_S/rs)
    for body, rad in ((np.zeros(3), R_E), (m, R_M)):
        db = body - r
        rb = np.linalg.norm(db)
        if rb > rs:
            continue
        ang = np.arccos(np.clip(db @ ds/(rb*rs), -1, 1))
        a_b = np.arcsin(rad/rb)
        best = max(best, np.clip((a_b + a_s - ang)/(2*min(a_s, a_b)), 0, 1)*min(1, (a_b/a_s)**2))
    return best


def lpoint_frames(M, h, sign):
    """Position of the L4/L5 point and local axes (radial, along-track, normal) on the ephemeris grid."""
    vm = np.gradient(M, h/2, axis=0)
    ez = np.cross(M, vm); ez /= np.linalg.norm(ez, axis=1)[:, None]
    ey = np.cross(ez, M)
    L = 0.5*M + sign*np.sqrt(3)/2*ey
    vL = np.gradient(L, h/2, axis=0)
    er = L/np.linalg.norm(L, axis=1)[:, None]
    return L, vL, er, np.cross(ez, er), ez


def tri_fly(sign, years, dr, dv, h, jd0=2462502.5, far=3.0e5, sample=None):
    """Free flight from offsets (dr, dv) given in the rotating local axes at the point; lost when > far km away."""
    M, S = ephemeris(jd0, years*365.25, h)
    L, vL, er, et, ez = lpoint_frames(M, h, sign)
    G = np.stack([er[0], et[0], ez[0]], 1)
    om = np.linalg.norm(np.cross(L[0], vL[0]))/(L[0] @ L[0])
    dvi = dv + np.cross([0, 0, om], dr)             # rotating -> inertial
    r, v = L[0] + dr @ G.T, vL[0] + dvi @ G.T
    pos = {'i': 0}
    step = sample or int(DAY/h)

    def ok(r, m, v):
        i = pos['i']; pos['i'] += 2*step
        return np.linalg.norm(r - L[i], axis=1) < far
    life, out, idx = fly(r, v, M, S, h, step, ok)
    amp = np.zeros(len(dr)); mean = np.zeros(len(dr)); cnt = np.zeros(len(dr))
    for t, ii, x in out:
        d = np.linalg.norm(x - L[int(round(t/(h/2)))], axis=1)
        amp[ii] = np.maximum(amp[ii], d); mean[ii] += d; cnt[ii] += 1
    return dict(life=life, out=out, idx=idx, amp=amp, mean=mean/cnt, M=M, S=S, L=L, er=er, et=et, h=h)


def run_tri(sign, name):
    # start family: Sun-synchronous 2:1 ellipses around the point (Kolenkiewicz & Carpenter type), all phases and sizes
    w = 2*np.pi/(29.5306*DAY)
    A, P, Q = np.meshgrid(np.linspace(0, 190e3, 20), np.arange(24)*np.pi/12, [0.45, 0.55], indexing='ij')
    A, P, Q = A.ravel(), P.ravel(), Q.ravel()
    z = np.zeros_like(A)
    dr = np.stack([Q*A*np.sin(P), A*np.cos(P), z], 1)
    dv = np.stack([Q*A*w*np.cos(P), -A*w*np.sin(P), z], 1)         # clockwise, against the orbital motion
    a = tri_fly(sign, 3.0, dr, dv, 10800.0)
    n1, s1 = len(dr), a['idx']
    life0 = float(a['life'][0])
    print(f"{name}: {n1} starts, 3 yr free flight: {len(s1)} stay within 300,000 km; from rest at the exact point: {life0:.0f} d")
    rng = np.random.default_rng(5)
    best = s1[np.argsort(a['amp'][s1])[:8]]
    cr, cv = dr[best], dv[best]
    for sp in (1.0, 0.4):                           # refine
        rr = np.repeat(cr, 30, 0); vv = np.repeat(cv, 30, 0)
        j = (np.arange(len(rr)) % 30 > 0)[:, None]
        rr = rr + sp*j*rng.normal(size=rr.shape)*[8e3, 12e3, 3e3]; vv = vv + sp*j*rng.normal(size=vv.shape)*[0.02, 0.02, 0.004]
        q = tri_fly(sign, 4.0, rr, vv, 10800.0)
        o = q['idx'][np.argsort(q['amp'][q['idx']])[:8]]
        cr, cv = rr[o], vv[o]
    rr = np.repeat(cr, 8, 0); vv = np.repeat(cv, 8, 0)
    j = (np.arange(len(rr)) % 8 > 0)[:, None]
    rr = rr + j*rng.normal(size=rr.shape)*[2e3, 2e3, 1e3]; vv = vv + j*rng.normal(size=vv.shape)*[0.005, 0.005, 0.001]
    b = tri_fly(sign, 20.0, rr, vv, 5400.0)
    s20 = b['idx']
    k = int(s20[np.argmin(b['amp'][s20])]) if len(s20) else int(np.argmax(b['life']))
    print(f"  {len(rr)} refined starts, 20 yr: {len(s20)} stay within 300,000 km with no thrust at all")
    T, d, tr = [], [], []
    for t, ii, x in b['out']:
        q = np.where(ii == k)[0]
        if len(q) == 0:
            break
        i = int(round(t/(b['h']/2)))
        e = x[q[0]] - b['L'][i]
        T.append(t/DAY); d.append(np.linalg.norm(e)); tr.append([e @ b['er'][i], e @ b['et'][i]])
    d = np.array(d)
    # fine re-flight of the chosen orbit: eclipses, step-size check, error growth
    h, yr = 1800.0, 6.0
    f = tri_fly(sign, yr, rr[[k]], vv[[k]], h, sample=1)
    sh = np.array([shadow(x[0], f['M'][int(round(t/(h/2)))], f['S'][int(round(t/(h/2)))]) for t, _, x in f['out']])
    ev = np.flatnonzero(np.diff((sh > 0.01).astype(int)) == 1)
    runs, cur = [0], 0
    for q in sh > 0.01:
        cur = cur + 1 if q else 0
        runs.append(cur)
    js = int(yr*365.25) - 5
    tb, ib, xb = b['out'][js]
    jf = int(round(tb/h))
    chk = float(np.linalg.norm(xb[np.where(ib == k)[0][0]] - f['out'][jf][2][0])) if jf < len(f['out']) and k in ib else float('nan')
    e4 = tri_fly(sign, 1.0, np.repeat(rr[[k]], 4, 0), np.repeat(vv[[k]], 4, 0) + 1e-5*np.vstack([np.zeros(3), np.eye(3)]), 5400.0)
    xe = e4['out'][-1][2]
    out = dict(name=name, exact_point_days=life0, survive3=int(len(s1)), n3=n1, survive20=int(len(s20)), n20=len(rr),
               years_free=float(b['life'][k]/365.25), max_km=float(d.max()), mean_km=float(d.mean()), T=T[::4], d=d[::4].tolist(),
               track=tr[:1500], ecl_hours_per_year=float(sh.sum()*h/3600/yr), ecl_events_per_year=len(ev)/yr,
               ecl_longest_h=max(runs)*h/3600, step_check_km=chk,
               err_1cms_1yr_km=float(np.linalg.norm(xe[1:] - xe[0], axis=1).max()))
    print(f"  chosen orbit: {out['years_free']:.0f} yr free, max {out['max_km']:,.0f} km, mean {out['mean_km']:,.0f} km from {name}; "
          f"eclipses {out['ecl_events_per_year']:.1f}/yr, {out['ecl_hours_per_year']:.1f} h/yr, longest {out['ecl_longest_h']:.1f} h; "
          f"1 cm/s error -> {out['err_1cms_1yr_km']:,.0f} km after 1 yr; step check {chk:.1f} km after 6 yr")
    return out


def run_dro():
    jd0, h = 2462502.5, 1800.0
    M, S = ephemeris(jd0, 10*365.25, h)
    m = M[0]; vm = (-3*M[0] + 4*M[1] - M[2])/h
    F = moon_frame(m, vm)
    om = np.linalg.norm(np.cross(m, vm))/(m @ m)
    cand = [(R, u) for R in (60e3, 65e3, 70e3, 75e3) for u in np.linspace(-0.62, -0.40, 23)]
    # start on the Earth-Moon line beyond the Earth side of the Moon, moving retrograde in the rotating frame
    r = np.array([m + F.T @ np.array([-R, 0, 0]) for R, _ in cand])
    v = np.array([vm*(np.linalg.norm(m) - R)/np.linalg.norm(m) + F.T @ np.array([0, -u, 0]) for R, u in cand])
    ok = lambda r, m, v: (np.linalg.norm(r - m, axis=1) < 1.4e5) & (np.linalg.norm(r - m, axis=1) > 3e3)
    life, o, idx = fly(r, v, M, S, h, 2, ok)
    best = idx[0] if len(idx) else int(np.argmax(life))
    dist = []
    sh = []
    for t, ii, x in o:
        w = np.where(ii == best)[0]
        if len(w) == 0:
            break
        i = int(round(t/(h/2)))
        dist.append(np.linalg.norm(x[w[0]] - M[i])); sh.append(shadow(x[w[0]], M[i], S[i]))
    dist, sh = np.array(dist), np.array(sh)
    ev = np.flatnonzero(np.diff((sh > 0.01).astype(int)) == 1)
    yrs = len(sh)*2*h/DAY/365.25
    runs, cur = [0], 0
    for q in sh > 0.01:
        cur = cur + 1 if q else 0
        runs.append(cur)
    out = dict(name='DRO', survive=int(len(idx)), n=len(cand), start=cand[best], life_yr=float(life[best]/365.25), min_km=float(dist.min()), max_km=float(dist.max()),
               ecl_hours_per_year=float(sh.sum()*2*h/3600/yrs), ecl_events_per_year=len(ev)/yrs, ecl_longest_h=max(runs)*2*h/3600)
    print(out)
    return out


def run_lin():
    """Growth time of a small error at the collinear points (circular three-body problem)."""
    mu = MU_M/(MU_E + MU_M)
    n = 2*np.pi/(27.321661*DAY)
    out = {}
    from math import sqrt
    for nm, lo, hi in (('L1', 0.5, 1 - mu - 1e-6), ('L2', 1 - mu + 1e-6, 1.5), ('L3', -1.5, -0.5)):
        f = lambda x: x - (1-mu)*(x+mu)/abs(x+mu)**3 - mu*(x-1+mu)/abs(x-1+mu)**3
        a, b = lo, hi
        for _ in range(200):
            c = (a+b)/2
            if f(a)*f(c) <= 0: b = c
            else: a = c
        x = (a+b)/2
        A = (1-mu)/abs(x+mu)**3 + mu/abs(x-1+mu)**3
        b1 = 2 - A
        lam = sqrt((-b1 + sqrt(b1*b1 + 4*(1+2*A)*(A-1)))/2)
        ef = 1/(lam*n)/DAY
        # time for a 1 cm/s error to grow to 10,000 km: start displacement ~ dv/(lam n)
        d0 = 1e-5/(lam*n)
        out[nm] = dict(x=x, efold_days=ef, days_to_10000km=ef*np.log(1e4/d0))
        print(f'{nm}: x = {x:.4f}, error grows e-fold every {ef:.1f} d; 1 cm/s error reaches 10,000 km in {out[nm]["days_to_10000km"]:.0f} d')
    return out


def run_leo():
    """Low equatorial orbit (500 km) against L5 for station D: debris, drag, Earth-launched mass, holding cost, light."""
    import concepts as cc
    d = cc.best_valley(10119, 67.0, 2.0, 20.0, cc.points_dirs(2000), 2)
    R, Lz, pop = d['R'] + cc.SUB, 2*d['L'] + cc.GAP, d['pop']
    surf = 2*np.pi*R*Lz + 2*np.pi*R*R
    f1cm_cube, scale = 2.88e-6, 2.05e-4/9.92e-5       # NASA MMOD handbook: Table 2-2 (>= 1 cm, whole 1 m cube, 400 km, 2002), Table 2-3 (500 / 400 km)
    out = dict(hits_1cm_per_year=f1cm_cube/6*surf*scale)
    gas = d['n2_t']*1.36                               # N2 + O2 + rest, D19 / D37
    inner = pop*cc.M_INT/1e3
    dry = inner + d['al_t'] + gas
    out['mass_no_shield_kt'] = dry/1e3
    out['mass_L5_kt'] = (dry + d['shield_t'])/1e3
    for rho in (1e-13, 5e-13, 2e-12):                 # kg/m3 at 500 km, low / mean / high solar activity (ASSUMPTION)
        out[f'drag_dv_{rho:g}'] = 0.5*rho*2.2*2*R*Lz*7612.0**2/(dry*1e3)*365.25*DAY
    e_leo = cc.LEO_PROP*10.9                           # MJ per kg in LEO
    earth_L5 = d['n2_t'] + pop*(25.0 + 5.9)/10.0       # N2 + furnishings 25.0 kt + biomass 5.9 kt per 10,000 people (D27)
    lunar = d['shield_t'] + inner + gas - earth_L5
    out['earth_kt_ELEO'], out['earth_kt_L5'] = dry/1e3, earth_L5/1e3
    out['PJ_ELEO'] = dry*1e3*e_leo/1e9
    out['PJ_L5'] = (lunar*1e3*cc.E_RAW + d['al_t']*1e3*(cc.E_AL + cc.E_RAW) + earth_L5*1e3*cc.E_N2)/1e9
    for nm, dv in (('L2_10', 10.0), ('NRHO_2.6', 2.6)):
        out[f'ion_t_per_year_{nm}'] = out['mass_L5_kt']*1e3*dv/30000.0
    core = np.pi*(d['R'] - d['H'])**2                  # sunlight through one open end of the vacuum core
    out['sun_MW_per_end'] = core*1360.8/1e6
    out['led_MW'] = 101*0.45/0.55                      # SP-413 needs 66 + 35 MW of sunlight; 45 % is visible, LED 55 % (ASSUMPTION)
    out['pv_m2_all'] = (out['led_MW'] + 30)*1e6/(1360.8*0.25)
    for k, v in out.items():
        print(f'  {k}: {v:.3g}')
    return out


if __name__ == '__main__':
    case = sys.argv[1]
    fn = dict(L5=lambda: run_tri(-1, 'L5'), L4=lambda: run_tri(1, 'L4'), DRO=run_dro, lin=run_lin, leo=run_leo)[case]
    json.dump(fn(), open(f'orbit_{case}.json', 'w'), indent=1, default=float)
