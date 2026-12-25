"""Rotation dynamics: is the spin stable, how much does the ring move when people move, how do we spin it up.
Rigid body with an internal viscous damper (Euler equations, total angular momentum is conserved).
Needs numpy, scipy. Run: python3 spin.py -> spin.json
"""
import json
from math import pi, sqrt
import numpy as np
from scipy.integrate import solve_ivp
import concepts as cc

OM_SUN = 2*pi/(365.256*86400)


def nutation(Is, It, w0, tilt=np.radians(1.0), t_end=3*86400.0, kd=0.05, tau=60.0):
    """Tilt of the spin axis against the fixed angular-momentum vector, degrees, over time.
    kd = damper inertia / It (sloshing water, air), tau = its viscous time constant in s."""
    I = np.array([It, It, Is])/It
    Id = kd

    def f(t, y):
        w, wd = y[:3], y[3:]
        T = Id*(wd - w)/tau
        dw = (T - np.cross(w, I*w))/I
        dwd = -T/Id - np.cross(w, wd)
        return np.concatenate([dw, dwd])
    wz = w0*np.cos(tilt)
    wx = w0*np.sin(tilt)*I[2]/I[0]
    s = solve_ivp(f, (0, t_end), [wx, 0, wz, 0, 0, wz], rtol=1e-8, atol=1e-11, max_step=20, dense_output=False)
    L = I[:, None]*s.y[:3] + Id*s.y[3:]
    ang = np.degrees(np.arccos(np.clip(L[2]/np.linalg.norm(L, axis=0), -1, 1)))
    drift = np.ptp(np.linalg.norm(L, axis=0))/np.linalg.norm(L[:, 0])
    return s.t/3600, ang, drift


def rotor(c, n):
    """Mass, inertias and spin of one rotating ring (interior + metal + air; the shield does not rotate)."""
    m = c['pop']/n*cc.M_INT + c['al_t']*1e3/n + c['volumes'][0]*1.09
    w = c['rpm']*cc.RPM
    if c['kind'] == 'torus':
        Is, It = m*c['R']**2, m*(c['R']**2/2 + c['r']**2*0.6)
    else:
        Is, It = m*c['R']**2, m*(c['R']**2/2 + c['L']**2/12)
    return m, Is, It, w


if __name__ == '__main__':
    dirs = cc.points_dirs()
    res = cc.build_all(67.0, 20.0, dirs)
    out = {}
    print('| | A | B (одно кольцо) | D (одна долина) |\n|---|---|---|---|')
    rows = {}
    for key, n, half, gap in (('A', 1, 65, 1.5), ('B', 2, 32.5, 1.5), ('D', 2, None, cc.CLEAR_DRUM)):
        c = res[key]
        m, Is, It, w = rotor(c, n)
        L = Is*w
        half = half or c['L']/2
        crowd = 5000*80.0                          # kg: 5,000 people gather at one spot on the rim, worst axial edge
        shift = crowd*c['R']/m
        tilt = crowd*c['R']*half/(Is - It)
        rows[key] = dict(mass_kt=m/1e6, ratio=Is/It, L=L, E_MWh=0.5*Is*w*w/3.6e9, sun_torque=L*OM_SUN,
                         spin_days_5MW=0.5*Is*w*w*n/5e6/86400, shift_m=shift, rim_axial_m=tilt*c['R'],
                         gap_m=gap, rim_v=c['rim_v'], prop_t=m*c['rim_v']/3500/1e3)
    lab = [('масса ротора, кт', 'mass_kt', '{:.0f}'), ('Is/It', 'ratio', '{:.2f}'), ('момент импульса, кг·м²/с', 'L', '{:.2e}'),
           ('энергия вращения, МВт·ч', 'E_MWh', '{:,.0f}'), ('раскрутка всех колец при 5 МВт, сут', 'spin_days_5MW', '{:.1f}'),
           ('топливо, если раскручивать двигателями (3,5 км/с), т', 'prop_t', '{:,.0f}'),
           ('момент для слежения оси за Солнцем, Н·м', 'sun_torque', '{:.2e}'),
           ('сдвиг оси: 5 000 чел. в одной точке, м', 'shift_m', '{:.2f}'), ('осевой ход обода от того же, м', 'rim_axial_m', '{:.2f}'),
           ('зазор до экрана, м', 'gap_m', '{:.1f}'), ('скорость обода у экрана, м/с', 'rim_v', '{:.0f}')]
    for t, k, f in lab:
        print(f'| {t} | ' + ' | '.join(f.format(rows[q][k]) for q in 'ABD') + ' |')
    out['rows'] = rows
    # nutation: the valley of D against the same drum stretched beyond the stability limit
    c = res['D']
    w = c['rpm']*cc.RPM
    cases = {'D': c['L']/c['R'], 'limit 1.2': 2.0, 'too long': 3.0}
    for k, lr in cases.items():
        q = 1/(0.5 + lr**2/12)
        t, a, dr = nutation(q, 1.0, w)
        out['nut_' + k] = dict(L_over_R=lr, ratio=q, t_h=t[::20].tolist(), deg=a[::20].tolist())
        print(f'{k}: L/R = {lr:.2f}, Is/It = {q:.2f}: axis tilt 1.00 deg -> {a[-1]:.2f} deg after {t[-1]:.0f} h (momentum error {dr:.1e})')
    json.dump(out, open('spin.json', 'w'), ensure_ascii=False, indent=1, default=float)
