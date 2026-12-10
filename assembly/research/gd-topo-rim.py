"""2D SIMP topology optimisation (port of Andreassen et al. 2011 'top88', density filter, OC update).
Problem: one rim panel between two spokes of a rotating ring.
Domain nelx x nely, spoke attachments = fixed nodes at the two bottom corners (inner side),
load = uniform outward (centrifugal + air pressure) line load along the top edge (the floor).
Units are normalised (E=1); this is a shape study, not a sizing calc."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, sys, time
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

def top(nelx, nely, volfrac, penal=3.0, rmin=2.0, iters=120):
    E0, Emin, nu = 1.0, 1e-9, 0.3
    k = np.array([1/2-nu/6, 1/8+nu/8, -1/4-nu/12, -1/8+3*nu/8, -1/4+nu/12, -1/8-nu/8, nu/6, 1/8-3*nu/8])
    KE = E0/(1-nu**2)*np.array([
        [k[0],k[1],k[2],k[3],k[4],k[5],k[6],k[7]],[k[1],k[0],k[7],k[6],k[5],k[4],k[3],k[2]],
        [k[2],k[7],k[0],k[5],k[6],k[3],k[4],k[1]],[k[3],k[6],k[5],k[0],k[7],k[2],k[1],k[4]],
        [k[4],k[5],k[6],k[7],k[0],k[1],k[2],k[3]],[k[5],k[4],k[3],k[2],k[1],k[0],k[7],k[6]],
        [k[6],k[3],k[4],k[1],k[2],k[7],k[0],k[5]],[k[7],k[2],k[1],k[4],k[3],k[6],k[5],k[0]]])
    ndof = 2*(nelx+1)*(nely+1)
    edof = np.zeros((nelx*nely, 8), dtype=int)
    for ex in range(nelx):
        for ey in range(nely):
            el = ey+ex*nely; n1 = (nely+1)*ex+ey; n2 = (nely+1)*(ex+1)+ey
            edof[el] = [2*n1+2, 2*n1+3, 2*n2+2, 2*n2+3, 2*n2, 2*n2+1, 2*n1, 2*n1+1]
    iK = np.kron(edof, np.ones((8, 1))).flatten(); jK = np.kron(edof, np.ones((1, 8))).flatten()
    # filter
    H = []; r = int(np.ceil(rmin))-1
    rows, cols, vals = [], [], []
    for i1 in range(nelx):
        for j1 in range(nely):
            e1 = i1*nely+j1
            for i2 in range(max(i1-r, 0), min(i1+r+1, nelx)):
                for j2 in range(max(j1-r, 0), min(j1+r+1, nely)):
                    w = rmin-np.hypot(i1-i2, j1-j2)
                    if w > 0: rows.append(e1); cols.append(i2*nely+j2); vals.append(w)
    Hf = sp.coo_matrix((vals, (rows, cols)), shape=(nelx*nely,)*2).tocsc(); Hs = np.asarray(Hf.sum(1)).ravel()
    # loads: node (ix, iy) -> index (nely+1)*ix+iy; iy=0 is TOP row in top88 convention
    F = np.zeros(ndof)
    for ix in range(nelx+1):
        F[2*((nely+1)*ix+0)+1] = 1.0/(nelx+1)   # +y in top88 = downward on plot; we flip image so it reads 'outward'
    # supports: bottom corners (iy = nely), small patches = spoke attachments
    fixed = []
    for ix in list(range(0, 3))+list(range(nelx-2, nelx+1)):
        n = (nely+1)*ix+nely; fixed += [2*n, 2*n+1]
    free = np.setdiff1d(np.arange(ndof), fixed)
    x = volfrac*np.ones(nelx*nely); xPhys = x.copy(); U = np.zeros(ndof)
    for it in range(iters):
        sK = ((KE.flatten()[None]).T*(Emin+xPhys**penal*(E0-Emin))).flatten(order='F')
        K = sp.coo_matrix((sK, (iK, jK)), shape=(ndof, ndof)).tocsc()
        K = K[free, :][:, free]; U[:] = 0; U[free] = spla.spsolve(K, F[free])
        ce = (U[edof]@KE*U[edof]).sum(1)
        c = ((Emin+xPhys**penal*(E0-Emin))*ce).sum()
        dc = -penal*xPhys**(penal-1)*(E0-Emin)*ce; dv = np.ones(nelx*nely)
        dc = np.asarray(Hf@(dc/Hs)); dv = np.asarray(Hf@(dv/Hs))
        l1, l2, move = 0, 1e9, 0.2
        while (l2-l1)/(l1+l2) > 1e-3:
            lm = 0.5*(l2+l1)
            xn = np.maximum(0, np.maximum(x-move, np.minimum(1, np.minimum(x+move, x*np.sqrt(-dc/dv/lm)))))
            xPhys = np.asarray(Hf@xn)/Hs
            if xPhys.mean() > volfrac: l1 = lm
            else: l2 = lm
        change = np.abs(xn-x).max(); x = xn
        if it % 20 == 0: print(f"it {it:3d} compliance {c:.4f} vol {xPhys.mean():.3f} change {change:.3f}", flush=True)
    return xPhys.reshape((nelx, nely)).T, c

if __name__ == "__main__":
    nelx, nely, vf = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    t = time.time(); xp, c = top(nelx, nely, vf)
    print(f"done in {time.time()-t:.0f} s, final compliance {c:.4f}")
    fig, ax = plt.subplots(figsize=(10, 10*nely/nelx+0.6))
    ax.imshow(1-xp, cmap='gray', interpolation='none', vmin=0, vmax=1)
    ax.set_axis_off(); ax.set_title(f"SIMP topology optimisation, rim panel between two spokes, volume {vf:.0%}\nload: outward floor pressure on top edge; supports: spoke attachments at bottom corners", fontsize=9)
    fig.savefig(f"rim_{nelx}x{nely}_{int(vf*100)}.png", dpi=150, bbox_inches='tight')
