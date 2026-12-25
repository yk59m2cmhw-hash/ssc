"""Monte Carlo radiation dose inside each station shape (straight-line GCR rays).

For every inhabited point we shoot isotropic rays, sum the slant shield thickness
of every shell the ray crosses, and turn thickness into dose with the lunar-regolith
dose table of Globus & Strout 2017 (Table 2, solar minimum). Output: the areal
density each SHAPE needs so that the worst inhabited point gets the dose limit.
Needs numpy. Used by concepts.py; run alone for a self-test.
"""
import numpy as np

# Globus & Strout 2017, Table 2, lunar regolith, free space: t/m2 -> mSv/yr  [Q1]
TAB_S = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11.0])
TAB_D = np.array([660, 281, 275, 240, 194, 149, 109, 77, 52, 34.9, 22.8, 14.5])
# 0 t/m2: 1.8 mSv/d = 660 mSv/yr measured in the MSL cruise stage (chapters/01 [S6]); used only for leaks
SLOPE = np.log(TAB_D[-2] / TAB_D[-1])     # per t/m2, log-linear extrapolation beyond 11 t/m2


def dose(sigma):
    """mSv/yr behind sigma t/m2 of regolith (log-linear interpolation of the table)."""
    s = np.asarray(sigma, float)
    d = np.exp(np.interp(s, TAB_S, np.log(TAB_D)))
    return np.where(s > TAB_S[-1], TAB_D[-1] * np.exp(-SLOPE * (s - TAB_S[-1])), d)


def isotropic(n, rng):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def capsule_factor(p, d, R, Z, k0, k1):
    """1/|cos| at the single crossing of a closed convex drum: side |z| <= Z, spherical end domes of height k*R
    (k0 at -Z, k1 at +Z; k = 1 hemisphere, k -> 0 flat). p inside."""
    a = d[:, 0]**2 + d[:, 1]**2 + 1e-15
    b = p[0]*d[:, 0] + p[1]*d[:, 1]
    c = p[0]**2 + p[1]**2 - R**2
    t = (-b + np.sqrt(np.maximum(b*b - a*c, 0))) / a
    z = p[2] + t*d[:, 2]
    x, y = p[0] + t*d[:, 0], p[1] + t*d[:, 1]
    cos = np.abs(x*d[:, 0] + y*d[:, 1]) / R
    for k, sgn in ((k0, -1.0), (k1, 1.0)):
        hit = sgn*z > Z
        if not hit.any():
            continue
        k = max(k, 1e-3)
        Rc = R*(1 + k*k)/(2*k)
        cz = sgn*(Z + k*R - Rc)
        q = p - np.array([0, 0, cz])
        dq = d[hit] @ q
        ts = -dq + np.sqrt(np.maximum(dq*dq - (q @ q - Rc*Rc), 0))
        n = (q + ts[:, None]*d[hit]) / Rc
        cos[hit] = np.abs((n*d[hit]).sum(1))
    return 1/np.maximum(cos, 1e-6)


def sphere_factor(p, d, R):
    b = d @ p
    t = -b + np.sqrt(b*b - (p @ p - R*R))
    cos = np.abs(((p + t[:, None]*d) * d).sum(1)) / R
    return 1/np.maximum(cos, 1e-6)


def torus_factor(p, d, R, a, zc=0.0):
    """Sum of 1/|cos| over ALL forward crossings of a torus shell centred at z = zc."""
    q = p - np.array([0, 0, zc])
    # |x|^2 + R^2 - a^2 = 2 R rho  ->  quartic in t
    dd = d @ q
    k = q @ q + R*R - a*a
    A = d[:, 0]**2 + d[:, 1]**2
    B = q[0]*d[:, 0] + q[1]*d[:, 1]
    C = q[0]**2 + q[1]**2
    c3 = 4*dd
    c2 = 4*dd*dd + 2*k - 4*R*R*A
    c1 = 4*dd*k - 8*R*R*B
    c0 = np.full_like(dd, k*k - 4*R*R*C)
    M = np.zeros((len(d), 4, 4))
    M[:, 0, 0], M[:, 0, 1], M[:, 0, 2], M[:, 0, 3] = -c3, -c2, -c1, -c0
    M[:, 1, 0] = M[:, 2, 1] = M[:, 3, 2] = 1
    # scale the unknown by R for conditioning
    s = R
    M[:, 0, 0] /= s; M[:, 0, 1] /= s**2; M[:, 0, 2] /= s**3; M[:, 0, 3] /= s**4
    r = np.linalg.eigvals(M)
    real = (np.abs(r.imag) < 1e-7) & (r.real > 1e-9)
    t = np.where(real, r.real, 0) * s
    X = q + t[..., None] * d[:, None, :]
    rho = np.sqrt(X[..., 0]**2 + X[..., 1]**2) + 1e-30
    n = np.stack([(rho - R)/a * X[..., 0]/rho, (rho - R)/a * X[..., 1]/rho, X[..., 2]/a], -1)
    cos = np.abs((n * d[:, None, :]).sum(-1))
    return np.where(real, 1/np.maximum(cos, 1e-6), 0).sum(1)


def required_sigma(factors, limit):
    """Smallest areal density (t/m2) with worst-point dose <= limit; factors: list of ray arrays, one per point."""
    lo, hi = 0.0, 30.0
    for _ in range(40):
        mid = (lo + hi)/2
        if max(dose(mid*f).mean() for f in factors) > limit:
            lo = mid
        else:
            hi = mid
    return hi


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    d = isotropic(20000, rng)
    # self-tests: centre of a sphere must need the table value; torus with one ray checked by hand
    f = sphere_factor(np.zeros(3), d, 100.0)
    print('sphere centre, 20 mSv/yr ->', round(required_sigma([f], 20.0), 2), 't/m2 (table: 10.3)')
    f = capsule_factor(np.zeros(3), d, 100.0, 1e-6, 1.0, 1.0)
    print('same sphere built as a capsule     ->', round(required_sigma([f], 20.0), 2), 't/m2')
    f1 = torus_factor(np.array([830.0, 0, 0]), np.array([[1.0, 0, 0], [-1.0, 0, 0], [0, 0, 1.0]]), 830, 65)
    print('torus centre-line rays: outward 1 shell, inward 3 shells, up 1 shell ->', f1.round(3))
