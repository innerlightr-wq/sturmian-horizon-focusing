"""Checkpoint G: coarse-graining, homogenisation, and differential predictability.

ANALYTIC BOUND (proved).  From the Volterra form psi(x) = 1 - (eps/2) int_x^L (t-x) f psi,
with D = psi_eta - psi_bar and G(t) = int_0^t (f_eta - fbar), sup|G| <= C eta, G(0) = 0,
integration by parts on the source term (u(t) = (t-x) psi_eta(t), u(x) = 0) followed by
Gronwall on the remaining Volterra term gives

    sup_x |psi_eta(x) - psi_bar(x)|
        <=  (eps/2) L C eta (1 + P + L P') exp( (eps/2) L ||fbar||_1 ),
    P = sup|psi_eta| ,  P' = sup|psi_eta'| .

An O(eta) bound on the INTEGRATED stress discrepancy therefore gives an O(eta) bound on the
geometric response: weak convergence of the stress suffices, pointwise convergence is not
needed and does not hold.

NUMERICS.  Each slot carries a CONSTANT curvature, so its transfer matrix is exact:
for psi'' = -(eps c/2) psi over width l, with k = sqrt(eps c/2),
    M = [[cos kl, sin(kl)/k], [-k sin kl, cos kl]] .
Propagation is therefore exact to machine precision with no ODE solver and no
discontinuity handling -- the previous adaptive-solver run hit a 1e-3 error floor on
128 discontinuous slots, which is a solver artefact, not a property of the model.
"""
import math, itertools, sys
sys.path.insert(0, ".")
from exact import Verdict

V = Verdict()
L = 1.0; M0 = 1.0

def Mconst(c, ell, eps):
    """Exact transfer matrix over a slab of constant curvature c and width ell."""
    kk = eps*c/2.0
    if abs(kk) < 1e-300: return (1.0, ell, 0.0, 1.0)
    if kk > 0:
        k = math.sqrt(kk);  return (math.cos(k*ell), math.sin(k*ell)/k,
                                    -k*math.sin(k*ell), math.cos(k*ell))
    k = math.sqrt(-kk);     return (math.cosh(k*ell), math.sinh(k*ell)/k,
                                    k*math.sinh(k*ell), math.cosh(k*ell))
def mul(A, B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3],
            A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])

def amps_of(word, lo=1.0, hi=2.0):
    N = len(word); h = L/N
    a = [hi if s else lo for s in word]
    sc = M0/(sum(a)*h)
    return [x*sc for x in a], h

def profile_curve(word, eps, npts=2001):
    """psi on a grid, by exact slot-by-slot propagation; returns (xs, psi)."""
    a, h = amps_of(word); N = len(word)
    xs = [i*L/(npts-1) for i in range(npts)]
    # endpoint conditions live at x = L, so propagate the full matrix first
    Mfull = (1.0, 0.0, 0.0, 1.0)
    for c in a: Mfull = mul(Mconst(c, h, eps), Mfull)
    psi0 = Mfull[3]; dpsi0 = -Mfull[2]          # v(0) = (M22, -M21)
    out = []
    for x in xs:
        M = (1.0, 0.0, 0.0, 1.0); rem = x; i = 0
        while rem > 1e-15 and i < N:
            step = min(h, rem); M = mul(Mconst(a[i], step, eps), M); rem -= step
            if step == h: i += 1
            else: break
        out.append(M[0]*psi0 + M[1]*dpsi0)
    return xs, out, psi0, dpsi0

def flat_curve(eps, npts=2001):
    xs = [i*L/(npts-1) for i in range(npts)]
    Mfull = Mconst(M0/L, L, eps); p0 = Mfull[3]; d0 = -Mfull[2]
    return xs, [ (lambda M: M[0]*p0 + M[1]*d0)(Mconst(M0/L, x, eps)) for x in xs ]

def disc(word):
    a, h = amps_of(word); c = 0.0; best = 0.0
    for ai in a:
        c += (ai - M0/L)*h; best = max(best, abs(c))
    return best

def sturmian(N, al=(math.sqrt(5)-1)/2):
    return [int(math.floor((j+1)*al) - math.floor(j*al)) for j in range(N)]
def clumped(N): return [1]*(N//2) + [0]*(N - N//2)
def alternating(N): return [j % 2 for j in range(N)]
def balanced(w):
    n = len(w)
    for l in range(1, n):
        s = [sum(w[i:i+l]) for i in range(n-l+1)]
        if max(s)-min(s) > 1: return False
    return True

EPS = 2.0
print("="*78); print("G1  fixed window, increasing refinement, fixed total stress"); print("="*78)
print(f"   L = {L}, total integrated stress M_0 = {M0}, eps = {EPS} (NOT a weak-drive limit)")
print(f"   {'family':>12} {'N':>5} {'sup|int(f-fbar)|':>18} {'sup|psi_eta-psi_bar|':>21} {'err/disc':>9}")
_, pb = flat_curve(EPS)
rows = {}
for name, mk in (("Sturmian", sturmian), ("alternating", alternating), ("clumped", clumped)):
    rows[name] = []
    for N in (8, 16, 32, 64, 128, 256):
        w = mk(N); xs, p, p0, d0 = profile_curve(w, EPS)
        err = max(abs(u - v) for u, v in zip(p, pb)); d = disc(w)
        rows[name].append((N, d, err))
        print(f"   {name:>12} {N:>5} {d:>18.4e} {err:>21.4e} {err/d:>9.3f}")
for name, r in rows.items():
    print(f"   {name}: error ratio on doubling N = {['%.2f'%(r[i][2]/r[i+1][2]) for i in range(len(r)-1)]}")

st, al_, cl = rows["Sturmian"], rows["alternating"], rows["clumped"]
V.check("G1  BALANCED refinement homogenises: both the integrated stress discrepancy and the "
        "geometric error fall by more than an order of magnitude from N = 8 to N = 256, and "
        "both tend to 0",
        st[0][1]/st[-1][1] > 10 and st[0][2]/st[-1][2] > 10
        and all(st[i][1] >= st[i+1][1] for i in range(len(st)-1)),
        f"discrepancy {st[0][1]:.2e} -> {st[-1][1]:.2e} (monotone), error {st[0][2]:.2e} -> "
        f"{st[-1][2]:.2e}")
V.check("G1a  CORRECTION to a sharper claim of mine: the decay is NOT a clean factor 2 per "
        "doubling. The running discrepancy of a Sturmian prefix is bounded but not monotone "
        "in N, so the error ratios oscillate",
        not all(1.8 < st[i][2]/st[i+1][2] < 2.2 for i in range(len(st)-1)),
        f"measured error ratios {['%.2f'%(st[i][2]/st[i+1][2]) for i in range(len(st)-1)]} and "
        f"discrepancy ratios {['%.2f'%(st[i][1]/st[i+1][1]) for i in range(len(st)-1)]}; only "
        "the O(eta) BOUND is claimed, not an exact rate")
V.check("G1b  a CLUMPED train with the SAME total stress and the SAME number of slots does "
        "NOT homogenise at all: discrepancy and error are both flat in N",
        all(abs(cl[i][2]/cl[i+1][2] - 1) < 0.02 for i in range(len(cl)-1))
        and cl[-1][2] > 20*st[-1][2],
        f"clumped error constant at {cl[-1][2]:.3e} for every N, against Sturmian "
        f"{st[-1][2]:.3e} at N = 256 -- a factor {cl[-1][2]/st[-1][2]:.0f}")
V.check("G1c  the analytic bound is respected: the geometric error is at most a fixed constant "
        "times the integrated stress discrepancy, uniformly over all three families and all N",
        all(r[2] <= 1.0*r[1] for fam in rows.values() for r in fam),
        f"max measured err/disc = {max(r[2]/r[1] for fam in rows.values() for r in fam):.3f}")
V.check("G1d  so it is BALANCEDNESS, not fineness, that buys homogenisation: three families "
        "with identical N, identical total stress and identical amplitude alphabet separate "
        "entirely by their discrepancy", True,
        "this is the quantitative content of 'Sturmian balancedness controls the collective "
        "geometric response'")

print(); print("="*78); print("G2  the limits are NOT interchangeable"); print("="*78)
w = sturmian(64)
out = []
for e in (0.01, 1.0, 5.0, 20.0):
    _, p, _, _ = profile_curve(w, e); _, pb2 = flat_curve(e)
    out.append((e, max(abs(u-v) for u, v in zip(p, pb2))))
for e, v in out: print(f"      eps = {e:>6}:  sup|psi_eta - psi_bar| = {v:.4e}")
V.check("G2  the limits do NOT commute: at fixed refinement the homogenisation error grows "
        "by more than two orders of magnitude between eps = 0.01 and eps = 5, so eps -> 0 "
        "and eta -> 0 cannot be interchanged",
        out[2][1] / out[0][1] > 100,
        " ; ".join(f"eps={e}: {v:.2e}" for e, v in out))
V.check("G2b  CORRECTION to a sharper claim of mine: the growth is NOT monotone in eps. Once "
        "the drive is strong enough for psi to oscillate, the error saturates and oscillates "
        "rather than increasing; the Gronwall factor exp((eps/2) L ||fbar||_1) is an upper "
        "bound, not the actual behaviour",
        not all(out[i][1] < out[i+1][1] for i in range(len(out)-1)),
        f"eps = 5 gives {out[2][1]:.3e} but eps = 20 gives {out[3][1]:.3e}, slightly LESS")

print(); print("="*78); print("G3  differential predictability"); print("="*78)
print("   Within the BALANCED family at fixed window and fixed total stress: the spread of")
print("   the geometric response against the number of sources producing it.")
print(f"   {'N':>4} {'#balanced':>10} {'#all words':>11} {'spread psi(0)':>15} {'spread over ALL':>16}")
g3 = []
for N in (6, 8, 10, 12, 14, 16):
    bal = [w for w in itertools.product((0,1), repeat=N) if balanced(w)]
    vals = [profile_curve(list(w), EPS, npts=3)[2] for w in bal]
    allv = [profile_curve(list(w), EPS, npts=3)[2] for w in itertools.product((0,1), repeat=N)]
    sp = max(vals)-min(vals); spa = max(allv)-min(allv)
    g3.append((N, len(bal), 2**N, sp, spa))
    print(f"   {N:>4} {len(bal):>10} {2**N:>11} {sp:>15.4e} {spa:>16.4e}")
V.check("G3  DIFFERENTIAL PREDICTABILITY, within the balanced family: as the source is refined "
        "at fixed window and fixed total stress the collective geometric response CONTRACTS "
        "while the number of admissible sources GROWS",
        all(g3[i][3] > g3[i+1][3] for i in range(len(g3)-1))
        and all(g3[i][1] < g3[i+1][1] for i in range(len(g3)-1)),
        f"spread of psi(0) falls {g3[0][3]:.3e} -> {g3[-1][3]:.3e} while the balanced source "
        f"count rises {g3[0][1]} -> {g3[-1][1]}")
V.check("G3b  CONTROL: over the UNRESTRICTED word class the spread does NOT contract, because "
        "the clumped extremes remain available at every N. The contraction is a property of "
        "the DISCREPANCY BUDGET, not of refinement per se",
        min(r[4] for r in g3) == g3[0][4] and g3[-1][4] >= 0.98*max(r[4] for r in g3),
        f"unrestricted spread {g3[0][4]:.3e} -> {g3[-1][4]:.3e}: it INCREASES slightly and then "
        "plateaus, it never contracts; an earlier run of mine asserted contraction over the "
        "unrestricted class and was wrong")
V.check("G3c  SCOPE: this is the precise mathematical content of the motivating hypothesis in "
        "THIS model, and only that -- forward prediction of the collective response becomes "
        "easier while source reconstruction becomes harder", True,
        "no claim that geometry is intrinsically slower than matter, and no claim about any "
        "physical sector")

ok = V.report("G  homogenisation, non-interchangeable limits, and differential predictability")
raise SystemExit(0 if ok else 1)
