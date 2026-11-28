"""Model: a pencil of null generators of a local Rindler horizon, Jacobson-style.

Geometry.  Null congruence with affine parameter lambda, zero vorticity, zero shear (the
perturbation is modelled as null dust with no Weyl source, so sigma stays zero if it starts
zero).  With two transverse dimensions, Raychaudhuri reads

    dtheta/dlambda = -theta^2/2 - sigma^2 - R_kk ,      R_kk := R_ab k^a k^b ,

and theta = d ln A / dlambda for the transverse area element A.  Writing A = psi^2 turns this
into an EXACT linear problem,

    psi'' = -(1/2) R_kk psi ,        theta = 2 psi'/psi ,       A = psi^2 ,

a 1-D Schroedinger/Hill equation.  No approximation is made anywhere in the solver.

Boundary condition (Jacobson's).  The local Rindler horizon is instantaneously stationary at
the point P at lambda = 0: theta(0) = 0, i.e. psi'(0) = 0, with psi(0) = 1.  We integrate
BACKWARD over the pulse train, lambda in [-L, 0].

Where Einstein's equation enters.  Raychaudhuri is pure geometry and delta Q is pure matter;
the bridge R_kk = 8 pi G T_kk is Einstein's equation contracted twice with a null vector (the
trace terms drop).  Jacobson DERIVES that bridge from delta Q = T delta S; here we assume it
and ask what the two sides see.  Units: 8 pi G = 1, so R_kk = T_kk.
"""
import numpy as np
from scipy.integrate import solve_ivp

A0_AMP, A1_AMP = 1.0, 2.0          # the two fixed nonnegative pulse amplitudes
SLOT_H = 1.0                       # slot spacing in affine parameter
WIDTH = SLOT_H/10.0           # Gaussian half-width; 5 sigma to the window edge, see README


def slot_centres(N, h=SLOT_H):
    """Slot centres on [-L, 0] with L = N h; slot n is centred at -L + (n+1/2) h."""
    L = N*h
    return np.array([-L + (n + 0.5)*h for n in range(N)]), L


def flux(word, eps, h=SLOT_H, w=WIDTH):
    """R_kk(lambda) = eps * sum_n a_{s_n} g(lambda - lambda_n), g a unit-mass Gaussian."""
    c, L = slot_centres(len(word), h)
    amps = np.array([A1_AMP if s else A0_AMP for s in word])
    norm = 1.0/(w*np.sqrt(2*np.pi))
    def R(lam):
        lam = np.atleast_1d(lam)[:, None]
        return eps*np.sum(amps*norm*np.exp(-0.5*((lam - c)/w)**2), axis=1)
    return R, L, c, amps


def moments(word, h=SLOT_H):
    """(zeroth, first) moment of the flux, exactly, in units of eps.

    The Gaussians are symmetric about their centres, so int R = eps*sum a_n and
    int lambda R = eps*sum a_n lambda_n exactly (up to the negligible tail truncation).
    """
    c, _ = slot_centres(len(word), h)
    amps = np.array([A1_AMP if s else A0_AMP for s in word])
    return float(amps.sum()), float((amps*c).sum())


def evolve(word, eps, h=SLOT_H, w=WIDTH, rtol=1e-12, atol=1e-14, n_out=4001):
    """Exact backward integration of psi'' = -(1/2) R_kk psi from lambda = 0 to -L."""
    R, L, _, _ = flux(word, eps, h, w)
    def rhs(lam, y):
        return [y[1], -0.5*R(lam)[0]*y[0]]
    lam_out = np.linspace(0.0, -L, n_out)
    sol = solve_ivp(rhs, (0.0, -L), [1.0, 0.0], t_eval=lam_out,
                    rtol=rtol, atol=atol, method="DOP853", dense_output=False)
    assert sol.success, sol.message
    psi, dpsi = sol.y[0], sol.y[1]
    lam = sol.t
    return dict(lam=lam, psi=psi, theta=2*dpsi/psi, area=psi**2,
                L=L, dA=float(1.0 - psi[-1]**2))


def first_order_dA(word, eps, h=SLOT_H):
    """delta A to first order: int_{-L}^0 (lambda + L) R_kk dlambda = M1 + L*M0, times eps."""
    m0, m1 = moments(word, h)
    L = len(word)*h
    return eps*(m1 + L*m0)


def cumulative_counts(word):
    """D_n = (#ones in the first n letters) - n*beta, the discrepancy of the word."""
    import math
    beta = math.log(2.0)/math.log(3.0)
    ones = np.cumsum(np.array(word, dtype=float))
    n = np.arange(1, len(word)+1, dtype=float)
    return ones - n*beta
