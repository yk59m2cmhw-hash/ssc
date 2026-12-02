"""GD1-GD3: why a 'fractal' pressurised hull costs shield mass. Stdlib only.
Inputs from assembly/concept-brief.md K1 (PR #30): concept B ring R = 830 m, tube r = 32.5 m,
shield 4.5 t/m2 (D20) on a mid-surface offset 2.35 m outside the hull (agent-4 C5)."""
from math import pi

R, r, off, sigma_t = 830.0, 32.5, 2.35, 4.5  # m, m, m, t/m2

def torus_shield_Mt(R, r, n=1):
    """n parallel tori of tube radius r; shield area = n * 4 pi^2 R (r + off)."""
    return n * 4 * pi**2 * R * (r + off) * sigma_t / 1e6

V = 2 * pi**2 * R * r**2
print(f"GD1 one ring of concept B: V = {V:.3e} m3, shield = {torus_shield_Mt(R, r):.2f} Mt")
print("GD2 same volume split into k^2 thinner tubes (one 'branching' level per k=2):")
base = torus_shield_Mt(R, r)
for k in (1, 2, 4, 8):
    m = torus_shield_Mt(R, r / k, k * k)
    print(f"   k={k}: {k*k:3d} tubes of r = {r/k:6.2f} m -> shield {m:6.2f} Mt  (x{m/base:.2f})")
print("   rule: surface/volume of a tube = 2/r, so halving r doubles shield per m3 enclosed")

# GD3 pressure-wall mass is (almost) shape-blind for membranes in pure tension:
# cylinder wall mass = 2 rho p V / s ; sphere = 1.5 rho p V / s  (thin-wall, hoop/membrane stress)
print("GD3 membrane wall mass / (rho p V / s): sphere 1.5, long cylinder/torus tube 2.0,"
      " any flat or concave panel > 2 (needs bending stiffness)")
