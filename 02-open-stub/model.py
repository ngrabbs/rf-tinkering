"""2D electrostatic field solve for bare microstrip, SI except grid coordinates in mm.
Rev B assumes FR-1, Dk 4.5 for a first cut. No measured RF material data.
Finite-volume discretization, half cross section, symmetry at x=0, distant open
boundary approximated with zero flux. Requires numpy and scipy. Run python3 model.py.
"""

import numpy as np
import scipy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from math import sqrt

c = 299792458


def cap(w, h, t, er, n=1, box=48):
    # Uniform refinement next to the trace, coarser toward outer box
    def grade(a, b, m):
        u = np.linspace(0, 1, n * m + 1)[:-1]
        return a + (b - a) * np.sinh(u * 6) / np.sinh(6)

    x = np.r_[w / 2 - grade(0, w / 2, 42)[1:][::-1], grade(w / 2, box, 96), box]
    x = np.r_[0, x]
    y = np.r_[
        0,
        h - grade(0, h, 54)[1:][::-1],
        np.linspace(h, h + t, 7 * n + 1)[:-1],
        grade(h + t, box, 96),
        box,
    ]
    X, Y = np.meshgrid(x, y)
    e = np.where(Y[:-1, :-1] < h, er, 1.0)
    a = np.arange(X.size).reshape(X.shape)
    dx, dy = np.diff(x)[None, :], np.diff(y)[:, None]
    rows = []
    cols = []
    vals = []
    for p, q, g in [
        (
            a[:, :-1],
            a[:, 1:],
            np.pad(e * dy / dx, ((1, 0), (0, 0)))
            + np.pad(e * dy / dx, ((0, 1), (0, 0))),
        ),
        (
            a[:-1, :],
            a[1:, :],
            np.pad(e * dx / dy, ((0, 0), (1, 0)))
            + np.pad(e * dx / dy, ((0, 0), (0, 1))),
        ),
    ]:
        for u, v, z in [(p, q, -g), (q, p, -g), (q, q, g), (p, p, g)]:
            rows.extend(u.ravel())
            cols.extend(v.ravel())
            vals.extend(z.ravel())
    K = coo_matrix((vals, (rows, cols))).tocsr()
    phi = (
        ((X <= w / 2 + 1e-9) & (Y >= h - 1e-9) & (Y <= h + t + 1e-9))
        .ravel()
        .astype(float)
    )
    i = (phi == 0) & (Y.ravel() > 0)
    phi[i] = spsolve(K[i, :][:, i], -(K @ phi)[i])
    # 1/2 edge weights cancel the factor of two from mirroring
    return 8.8541878128e-12 * phi.dot(K @ phi)


def calc(w, er, n=1, box=48):
    t = 0.035  # nominal 1 oz foil on each face
    h = 1.524 - 2 * t  # assume 0.060 in includes both foils
    C0 = cap(w, h, t, 1, n, box)
    C = cap(w, h, t, er, n, box)
    ee = C / C0
    z = 1 / (c * sqrt(C * C0))
    u = w / h
    dl = 0.412 * h * (ee + 0.3) * (u + 0.264) / ((ee - 0.258) * (u + 0.8))
    return z, ee, dl


def notch(length_mm, ee, dl):
    return c / (4 * (length_mm + dl) * sqrt(ee)) / 1000  # MHz


def transmission(f_mhz, f0, z):
    # Ideal shunt admittance j*tan(beta L)/Z between matched 50 ohm ports
    return -10 * np.log10(1 + (25 / z * np.tan(np.pi / 2 * f_mhz / f0)) ** 2)


if __name__ == "__main__":
    print("NumPy", np.__version__, "SciPy", scipy.__version__)
    print("Dk    mesh   box    Z0/ohm  Eeff     end/mm   33.5mm/MHz  32.5mm/MHz")
    for er, n, box in [(4.0, 1, 48), (5.0, 1, 48), (4.5, 1, 48), (4.5, 2, 96)]:
        z, ee, dl = calc(2.69, er, n, box)
        f0 = notch(33.5, ee, dl)
        print(
            f"{er}     {n}     {box}    {z:6.2f}   {ee:.4f}   {dl:.4f}    {f0:.2f}    {notch(32.5,ee,dl):.2f}"
        )
    print("MHz, ideal S21 in dB (no loss, launches, radiation or T discontinuity)")
    for f in range(300, 2001, 50):
        print(f"{f}, {transmission(f,f0,z):.2f}")
