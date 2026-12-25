"""Does the winner survive other assumptions? Sweeps of spin limit and town size, a Monte Carlo over uncertain
inputs, and random criterion weights. Needs numpy. Run: python3 robust.py -> robust.json
"""
import json
import numpy as np
import concepts as cc

dirs = cc.points_dirs(2500)
A_PP, LIM = 67.0, 20.0
out = {}

# 1. spin limit -------------------------------------------------------------
B = cc.finish(cc.torus('B', 830, 32.5, 2, A_PP), LIM, dirs)
A = cc.finish(cc.torus('A', 830, 65, 1, A_PP), LIM, dirs)
P0 = A['pop']
rp = np.arange(1.0, 3.01, 0.1)
D, K = [], []
for n in rp:
    d = cc.best_valley(P0, A_PP, n, LIM, dirs, 2, sig=8.0)
    D.append((d['effort_pp'], d['shield_pp'], d['R'], d['rpm']))
    k = cc.best_drum(P0, A_PP, n, LIM, dirs, sig=7.4)
    K.append((k['effort_pp'], k['shield_pp']) if k else (np.nan, np.nan))
D, K = np.array(D), np.array(K)
cross = float(np.interp(0, (B['effort_pp'] - D[:, 0]), rp))
cross_s = float(np.interp(0, (B['shield_pp'] - D[:, 1]), rp))
print(f'10,119 people, 67 m2: D beats B in total effort above {cross:.2f} rpm, in shield mass above {cross_s:.2f} rpm')
out['rpm'] = dict(rpm=rp.tolist(), D=D[:, 0].tolist(), D_shield=D[:, 1].tolist(), K=K[:, 0].tolist(), K_shield=K[:, 1].tolist(),
                  A=A['effort_pp'], B=B['effort_pp'], A_shield=A['shield_pp'], B_shield=B['shield_pp'], cross=cross, cross_shield=cross_s)

# 2. town size: per-person effort of D at 2 rpm --------------------------------
rows = []
for p in (3000, 5000, 10119, 15000, 20000):
    d = cc.best_valley(p, A_PP, 2.0, LIM, dirs, 2, sig=8.0)
    rows.append((p, d['effort_pp'], d['shield_pp'], d['R'], d['L']))
    print(f"  D for {p:6,d} people: R {d['R']:.0f} m, width {d['L']:.0f} m, shield {d['shield_pp']:,.0f} t/person, effort {d['effort_pp']:,.0f}")
out['size'] = rows

# 3. Monte Carlo over inputs, and over criterion weights --------------------------
rng = np.random.default_rng(7)
N = 1500
base_sig, base_lim = cc.SIG, (5.0, 20.0)
names = ['A', 'B', 'C', 'S', 'G', 'F', 'D']
sig_tab = {}                                                    # required t/m2 at 5 and 20 mSv/yr per shape
for lim in base_lim:
    r = cc.build_all(A_PP, lim, dirs)
    for k in names:
        sig_tab[k, lim] = r[k]['sigma_req'] if k != 'C' else None
    E = cc.finish(cc.drum('Eagle', 212, 100, 1, A_PP, ko=0.3), lim, dirs)
    sig_tab['E', lim] = E['sigma_req']


def s_of(k, lim, q):
    a, b = sig_tab[k, 5.0], sig_tab[k, 20.0]
    return q*(b + (a - b)*np.log(20.0/lim)/np.log(4.0))


win_eff = {k: 0 for k in names}
win_w = {k: 0 for k in names}
win_w_sky = {k: 0 for k in names}
win_g = {k: 0 for k in names}
win_g_sky = {k: 0 for k in names}
ratio = []
for i in range(N):
    lim, q = 5.0*4.0**rng.random(), rng.uniform(0.85, 1.15)      # dose limit 5-20 mSv/yr; +-15 % on the dose table
    cc.SIG = rng.uniform(120e6, 400e6)
    al, n2 = 10*6**rng.random(), rng.uniform(50, 450)
    a_pp = rng.uniform(47, 67)
    H = rng.uniform(35, 70)
    rmax = rng.uniform(1.5, 2.5)
    # flat shape parameters are re-optimised only for D (its R follows the spin limit); the others keep their design
    cA = cc.finish(cc.torus('A', 830, 65, 1, a_pp), lim, dirs, s_of('A', lim, q))
    cB = cc.finish(cc.torus('B', 830, 32.5, 2, a_pp), lim, dirs, s_of('B', lim, q))
    P = cA['pop']
    cE = cc.finish(cc.drum('Eagle', 212, 100, 1, a_pp, ko=0.3), lim, dirs, s_of('E', lim, q))
    cC = cc.combine('C', cE, cA, '')
    cS = cc.finish(cc.sphere('S', 224*np.sqrt(P/cc.sphere('', 224, 2, a_pp)['pop']), 2, a_pp), lim, dirs, s_of('S', lim, q))
    cG = cc.finish(cc.dumbbell('G', P), lim, dirs, s_of('G', lim, q))
    cF = None
    for R in (255, 285, 308, 340):
        L = (P*a_pp - 2*cc.dome(R, 0.5)['floor'])/(2*np.pi*R)
        if L < 30:
            continue
        f = cc.drum('F', R, L, 1, a_pp, ko=0.5)
        if f['stab'](8) >= 1.2:
            f = cc.finish(f, lim, dirs, s_of('F', lim, q))
            cF = f if cF is None or f['shield_pp'] < cF['shield_pp'] else cF
    Rm = cc.G_FLOOR*cc.G0/(rmax*cc.RPM)**2
    cD = None
    for R in Rm*np.array([1, 1.15, 1.35]):
        d = cc.valley('D', R, P*a_pp/(2*np.pi*R*2), 2, a_pp, H)
        if d['stab'](0) >= 1.2:
            d = cc.finish(d, lim, dirs, s_of('D', lim, q))
            cD = d if cD is None or d['shield_pp'] < cD['shield_pp'] else cD
    cs = dict(A=cA, B=cB, C=cC, S=cS, G=cG, F=cF, D=cD)
    cs = {k: v for k, v in cs.items() if v is not None}
    eff = {k: cc.effort(v, al, n2) for k, v in cs.items()}
    win_eff[min(eff, key=eff.get)] += 1
    ratio.append(eff['D']/eff['B'])
    # criteria, smaller = better
    X = []
    for k, v in cs.items():
        ph = v.get('phases') or cc.phases_of(v)
        clear = {'A': 87/1.5, 'B': 87/1.5, 'C': 87/1.5, 'G': 0.0}.get(k, v['rim_v']/8)
        X.append([np.log(eff[k]), ph[0][0]/cc.FLOW, v['home_loss'], -min(v['refuge_m3'], 1738), -np.log(v['leak_h']), v['coriolis'],
                  -min(v['height'], 100), clear, v['moving']])
    X = np.array(X)
    X = (X - X.min(0))/np.maximum(np.ptp(X, axis=0), 1e-9)
    ks = list(cs)
    # nine separate criteria; and the same nine in five groups, because three of them only measure air volume
    g = np.stack([X[:, 0], X[:, 1], X[:, 2:5].mean(1), X[:, 5:7].mean(1), X[:, 7:9].mean(1)], 1)
    sg = g @ rng.dirichlet(np.ones(5))
    win_g[ks[int(np.argmin(sg))]] += 1
    jj = [t for t, k in enumerate(ks) if k != 'G']
    win_g_sky[ks[jj[int(np.argmin(sg[jj]))]]] += 1
    sc = X @ rng.dirichlet(np.ones(X.shape[1]))
    win_w[ks[int(np.argmin(sc))]] += 1
    j = [t for t, k in enumerate(ks) if k != 'G']                 # without the windowless dumbbell
    win_w_sky[ks[j[int(np.argmin(sc[j]))]]] += 1
cc.SIG = base_sig
ratio = np.array(ratio)
pr = lambda d: ', '.join(f'{k} {100*v/N:.0f} %' for k, v in d.items())
print(f'Monte Carlo, {N} runs, spin limit 1.5-2.5 rpm')
print('  lowest effort:        ', pr(win_eff))
print('  random weights, 9 criteria:', pr(win_w))
print('  same, dumbbell excluded:   ', pr(win_w_sky))
print('  random weights, 5 groups:  ', pr(win_g))
print('  same, dumbbell excluded:   ', pr(win_g_sky))
print(f'  effort D / B: median {np.median(ratio):.2f}, 5-95 % {np.percentile(ratio, 5):.2f}-{np.percentile(ratio, 95):.2f}, D worse in {100*(ratio > 1).mean():.0f} % of runs')
out['mc'] = dict(n=N, win_eff=win_eff, win_w=win_w, win_w_sky=win_w_sky, win_g=win_g, win_g_sky=win_g_sky, ratio=ratio.tolist())
json.dump(out, open('robust.json', 'w'), indent=1, default=float)
