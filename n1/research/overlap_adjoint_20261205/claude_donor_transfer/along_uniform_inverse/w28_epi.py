"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).
Product defects Pi(B^dag, E) and Pi(B^dag E, B) of the W_eps step (eq. (3.3) of along_uniform_inverse.md).
  B^dag_x(z) = (1/9) delta_{z,-o(x)},  E_x(z) = 1[o(x)=0] 1[z in 3Z^4] E(z/3),  B_x(z) = (1/9) 1[o(x)=0] 1[z in {-1,0,1}^4];
  X(z1,z2) = min(s2(z1),s2(z2))/2 + (1/2) sum_{mu!=nu} |z1_mu||z2_nu|   ([biva] L2.3).
  Pi(B^dag,E):  R1(o)  = (1/9)  sum_Z n(Z) X(-o,3Z),            C1 = (1/9) sum_Z n(Z) sum_o X(-o,3Z);
  Pi(B^dag E,B): R2(o) = (1/81) sum_Z n(Z) sum_o' X(3Z-o,o'),   C2(o') = (1/81) sum_Z n(Z) sum_o X(3Z-o,o').
Float: n(Z) = ||E(Z)|| (spectral) from W24 w24_ekernel.ekernel(N) (all-antiperiodic N^4 grid, centred lifts).
Certified upper bounds from [BASC] T2(e) moments (m0, sum n|z|_1):
  R1 <= (3 m0 + 4.5 S1)/9,  C1 <= 12 m0 + 27 S1,  R2 <= (16/3) m0 + 3 S1,  C2 <= 7 m0 + 4.5 S1.
usage: python3 w28_epi.py [N=32]
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, math, itertools, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..") if os.path.isdir(os.path.join(HERE, "..", "blocked_involution_vs_art")) else os.path.join(HERE, "route")
sys.path.insert(0, os.path.join(R, "blocked_involution_vs_art"))
import numpy as np
import w24_ekernel as EK

OFFS = list(itertools.product((-1, 0, 1), repeat=4))
REPS = [tuple([1] * d + [0] * (4 - d)) for d in range(5)]


def s2v(a):
    return sum(a[m] * a[n] for m in range(4) for n in range(m + 1, 4))


def main():
    t0 = time.time()
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 32
    C0, CM, zl = EK.ekernel(N)
    n = EK.norms_chunked(C0, CM)
    del C0, CM
    A = [np.abs(zl).astype(float)[tuple(slice(None) if k == m else None for k in range(4))] for m in range(4)]
    A = [np.broadcast_to(a, (N,) * 4) for a in A]
    l1 = A[0] + A[1] + A[2] + A[3]
    s2Z = s2v(A)
    out = {"N": N, "m0": float(n.sum()), "m1_axis0": float((n * A[0]).sum()), "S1=sum n|z|_1": float((n * l1).sum()),
           "M2": float((n * s2Z).sum())}

    def X(z1, z2):          # z1, z2: lists of 4 arrays/scalars of absolute values
        return 0.5 * np.minimum(s2v(z1), s2v(z2)) + 0.5 * sum(z1[m] * z2[k] for m in range(4) for k in range(4) if k != m)

    # Pi(B^dag, E)
    R1 = {}
    for o in REPS:
        oa = [float(abs(t)) for t in o]
        R1[str(o)] = float((n * X(oa, [3 * a for a in A])).sum()) / 9
    acc = np.zeros((N,) * 4)
    for o in OFFS:
        acc += X([float(abs(t)) for t in o], [3 * a for a in A])
    C1 = float((n * acc).sum()) / 9
    # Pi(B^dag E, B): need signed 3Z - o
    Zs = [np.broadcast_to(zl.astype(float)[tuple(slice(None) if k == m else None for k in range(4))], (N,) * 4) for m in range(4)]
    R2 = {}
    for o in REPS:
        acc = np.zeros((N,) * 4)
        z1 = [np.abs(3 * Zs[m] - o[m]) for m in range(4)]
        for op in OFFS:
            acc += X(z1, [float(abs(t)) for t in op])
        R2[str(o)] = float((n * acc).sum()) / 81
    C2 = {}
    for op in REPS:
        acc = np.zeros((N,) * 4)
        opa = [float(abs(t)) for t in op]
        for o in OFFS:
            acc += X([np.abs(3 * Zs[m] - o[m]) for m in range(4)], opa)
        C2[str(op)] = float((n * acc).sum()) / 81
    out["Pi(Bdag,E)"] = {"R_reps": R1, "C": C1, "Pi": math.sqrt(max(R1.values()) * C1)}
    out["Pi(BdagE,B)"] = {"R_reps": R2, "C_reps": C2, "Pi": math.sqrt(max(R2.values()) * max(C2.values()))}
    # certified bounds from [BASC] T2(e) (upper bounds on spectral-norm moments, T2(a))
    m0, S1 = Fr("7.553504"), Fr("16.879503")
    r1, c1 = (3 * m0 + Fr(9, 2) * S1) / 9, 12 * m0 + 27 * S1
    r2, c2 = Fr(16, 3) * m0 + 3 * S1, 7 * m0 + Fr(9, 2) * S1

    def sqrt_up(q, digits=6):
        s = 10 ** digits
        v = math.isqrt(q.numerator * s * s // q.denominator) + 1
        return Fr(v, s)
    p1, p2 = sqrt_up(r1 * c1), sqrt_up(r2 * c2)
    out["certified"] = {"m0<=": str(m0), "S1<=": str(S1), "R1<=": float(r1), "C1<=": float(c1), "Pi(Bdag,E)<=": float(p1),
                        "R2<=": float(r2), "C2<=": float(c2), "Pi(BdagE,B)<=": float(p2), "sum<=": float(p1 + p2),
                        "Pi(Bdag,E)<= (fraction)": str(p1), "Pi(BdagE,B)<= (fraction)": str(p2)}
    # cross-check of the alias normalization of w28_kernels2 (kernel w): w_x(3Z+o'-o) = chir delta + (E(Z) - chir delta_Z0)/81,
    # row sum R_w = sum_{Z!=0} ||E(Z)|| + (80/81)||E(0)-chir|| + ||(80/81) chir + E(0)/81||  (independent of o)
    import w24_common as WC
    C0, CM, _zl = EK.ekernel(N)
    c0 = np.array([C0[0, 0, 0, 0]]); cm = [np.array([x[0, 0, 0, 0]]) for x in CM]
    E0 = WC.assemble(np.zeros(1, complex), c0, cm)[0]
    del C0, CM
    n0 = float(n[0, 0, 0, 0])
    Rw = (out["m0"] - n0) + (80 / 81) * float(np.linalg.norm(E0 - WC.CHIR, 2)) + float(np.linalg.norm((80 / 81) * WC.CHIR + E0 / 81, 2))
    out["R_w from E (compare [[w]] of kernels2)"] = Rw
    out["||E(0)||"] = n0
    out["time_s"] = time.time() - t0
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "epi_N%d.json" % N), "w"), indent=1)


if __name__ == "__main__":
    main()
