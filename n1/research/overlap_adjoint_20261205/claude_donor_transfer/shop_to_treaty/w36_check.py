#!/usr/bin/env python3
"""W36 (Issue #305, route adjoint_overlap, C15 row 'one-step interface').
Checks for shop_to_treaty.md.

Part A  Theorem V (float64, brute-force Fock space, n <= 12):
        S real, S^T = -S = S^{-1}; P star projection with S Pbar = P S
        => <Omega_P, pairWave S> has modulus 1, rank P even, filled(P,S) unit vector,
           filled(U P U^*, S) = Gamma(U) filled(P,S) for unitary U with U S U^T = S.
        pairWave C = sum_k (1/k!) (1/2 sum_ij C_ij a_i^+ a_j^+)^k |0>   [donor Fock/Pairs.lean:13-16]
        filled P C = lineOp P (pairWave C) = <Omega_P, pairWave C> Omega_P [Fock/Compressed.lean:59, Fock/Line.lean:67-72]
Part B  hypercubic spinor generators R: R spinJ R^T = spinJ (gamma, chir, spinJ of donor Lattice/Cliff.lean:14-34).
Part C  route grams/auric constants at N = 8, Z = K0 = 2 from W35 constants (log10, mpmath).

usage: python3 -I w36_check.py ROUTE_DIR [out.json]
  ROUTE_DIR = claude_donor_transfer/ (read only: shop_inputs/constants_out.json).
"""
import os
import sys
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
import json
import math
import time
import numpy as np
import mpmath

ROUTE = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else "check_out.json"
T0 = time.time()
i_ = 1j
RNG = np.random.default_rng(20261205)

# ---------------- donor spin matrices, YM/CF/Lattice/Cliff.lean:14-34 ----------------
GAMMA = np.array([
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]], dtype=complex)
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
SJ = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], dtype=complex)
RES = {}


# ---------------- Fock space on bitmasks ----------------
class Fock:
    def __init__(self, n):
        self.n = n
        self.dim = 1 << n
        t = np.arange(self.dim)
        self.idx = t
        self.sign = []
        self.free = []
        for i in range(n):
            below = t & ((1 << i) - 1)
            par = np.array([bin(x).count("1") & 1 for x in below])
            self.sign.append(np.where(par == 1, -1.0, 1.0))
            self.free.append((t >> i) & 1 == 0)

    def vac(self):
        v = np.zeros(self.dim, dtype=complex)
        v[0] = 1.0
        return v

    def cr(self, i, v):
        """a_i^+ v."""
        out = np.zeros_like(v)
        m = self.free[i]
        src = self.idx[m]
        out[src | (1 << i)] = self.sign[i][m] * v[m]
        return out

    def crv(self, u, v):
        """a^+(u) v = sum_i u_i a_i^+ v."""
        out = np.zeros_like(v)
        for i in range(self.n):
            if u[i] != 0:
                out += u[i] * self.cr(i, v)
        return out

    def pairwave(self, C):
        """sum_k (1/k!) coupl(C)^k |0>, coupl = 1/2 sum_ij C_ij a_i^+ a_j^+  [Pairs:13-16]."""
        def coupl(v):
            out = np.zeros_like(v)
            for j in range(self.n):
                w = self.cr(j, v)
                for i in range(self.n):
                    if C[i, j] != 0:
                        out += 0.5 * C[i, j] * self.cr(i, w)
            return out
        term = self.vac()
        tot = term.copy()
        for k in range(1, self.n // 2 + 1):
            term = coupl(term) / k
            tot += term
        return tot

    def slater(self, U):
        """a^+(u_1)...a^+(u_r)|0>, u_k = columns of U."""
        v = self.vac()
        for k in reversed(range(U.shape[1])):
            v = self.crv(U[:, k], v)
        return v

    def gamma_op(self, g, v):
        """Gamma(g) v for v a combination of Slater vectors: computed per basis ket."""
        out = np.zeros_like(v)
        nz = np.nonzero(np.abs(v) > 0)[0]
        for t in nz:
            occ = [i for i in range(self.n) if (t >> i) & 1]
            w = self.vac()
            for i in reversed(occ):
                w = self.crv(g[:, i], w)
            out += v[t] * w
        return out


def tau(X, S):
    return S @ X.T @ np.linalg.inv(S)


def pos_proj(H):
    w, V = np.linalg.eigh(H)
    U = V[:, w > 0]
    return U @ U.conj().T, U


def rand_herm(n):
    A = RNG.normal(size=(n, n)) + i_ * RNG.normal(size=(n, n))
    return (A + A.conj().T) / 2


def rand_so3():
    A = RNG.normal(size=(3, 3))
    Q, Rr = np.linalg.qr(A)
    Q = Q @ np.diag(np.sign(np.diag(Rr)))
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def theorem_v(F, S, P, U):
    """returns c = <Omega_P, pairWave S>, J = c Omega_P, checks."""
    Om = F.slater(U)
    pw = F.pairwave(S)
    c = np.vdot(Om, pw)
    J = c * Om
    M = U.conj().T @ S @ U.conj()          # U^* S Ubar, r x r
    r = U.shape[1]
    return {
        "rank": int(r),
        "|tau(P)-P|": float(np.abs(tau(P, S) - P).max()),
        "|S Pbar - P S|": float(np.abs(S @ P.conj() - P @ S).max()),
        "| |c| - 1 |": float(abs(abs(c) - 1.0)),
        "| ||J|| - 1 |": float(abs(np.linalg.norm(J) - 1.0)),
        "|M M^* - 1| (M = U^* S Ubar)": float(np.abs(M @ M.conj().T - np.eye(r)).max()) if r else 0.0,
        "| |c|^2 - |det M| |": float(abs(abs(c) ** 2 - abs(np.linalg.det(M)))) if r else 0.0,
        "|(lineOp P)J - J| (Sea)": float(np.abs(np.vdot(Om, J) * Om - J).max()),
    }, c, J, Om


# ---- Part A1: one site, n = 12 (spin x colour, order spin -> colour), S = spinJ (x) 1_3 ----
A = {}
n = 12
F12 = Fock(n)
S12 = np.kron(SJ, np.eye(3)).real.astype(complex)
A["S12: |S^T+S|, |S S^T - 1|"] = [float(np.abs(S12.T + S12).max()), float(np.abs(S12 @ S12.T - np.eye(n)).max())]
rows = []
gauge = []
for trial in range(4):
    B = rand_herm(n)
    H = B + tau(B, S12)
    P, U = pos_proj(H)
    chk, c, J, Om = theorem_v(F12, S12, P, U)
    rows.append(chk)
    # gauge covariance: g = 1_4 (x) O, O in SO(3); g S g^T = S
    g = np.kron(np.eye(4), rand_so3()).astype(complex)
    Pg = g @ P @ g.conj().T
    Pg2, Ug = pos_proj(g @ H @ g.conj().T)
    chk2, c2, J2, Om2 = theorem_v(F12, S12, Pg2, Ug)
    GJ = F12.gamma_op(g, J)
    gauge.append({"|g S g^T - S|": float(np.abs(g @ S12 @ g.T - S12).max()),
                  "|Pg - g P g^*|": float(np.abs(Pg2 - Pg).max()),
                  "|J(gPg^*) - Gamma(g) J(P)|": float(np.abs(J2 - GJ).max())})
A["n12 tau-invariant P (4 trials)"] = rows
A["n12 gauge covariance (4 trials)"] = gauge
# control: P without tau-invariance
ctrl = []
for trial in range(4):
    P, U = pos_proj(rand_herm(n))
    Om = F12.slater(U)
    c = np.vdot(Om, F12.pairwave(S12))
    ctrl.append({"rank": int(U.shape[1]), "|c|": float(abs(c)), "|tau(P)-P|": float(np.abs(tau(P, S12) - P).max())})
A["n12 control, generic P (no tau-invariance)"] = ctrl

# ---- Part A2: two sites x 4 spins, n = 8, S = 1_2 (x) spinJ; lattice symmetries ----
n = 8
F8 = Fock(n)
S8 = np.kron(np.eye(2), SJ).astype(complex)
syms = {
    "site swap (translation)": np.kron(np.array([[0, 1], [1, 0]]), np.eye(4)),
    "antiperiodic sign diag(1,-1)": np.kron(np.diag([1, -1]), np.eye(4)),
    "rotation (1+g0 g1)/sqrt2 + swap": np.kron(np.array([[0, 1], [1, 0]]), (np.eye(4) + GAMMA[0] @ GAMMA[1]) / np.sqrt(2)),
    "rotation (1+g2 g3)/sqrt2": np.kron(np.eye(2), (np.eye(4) + GAMMA[2] @ GAMMA[3]) / np.sqrt(2)),
    "reflection g3 chir + swap": np.kron(np.array([[0, 1], [1, 0]]), GAMMA[3] @ CHIR),
    "reflection g0 chir": np.kron(np.eye(2), GAMMA[0] @ CHIR),
}
rows = []
for name, T in syms.items():
    T = T.astype(complex)
    B = rand_herm(n)
    H = B + tau(B, S8)
    P, U = pos_proj(H)
    chk, c, J, Om = theorem_v(F8, S8, P, U)
    PT, UT = pos_proj(T @ H @ T.conj().T)
    chk2, c2, J2, Om2 = theorem_v(F8, S8, PT, UT)
    GJ = F8.gamma_op(T, J)
    rows.append({"T": name,
                 "|T T^* - 1|": float(np.abs(T @ T.conj().T - np.eye(n)).max()),
                 "|T S T^T - S|": float(np.abs(T @ S8 @ T.T - S8).max()),
                 "| |c| - 1 |": chk["| |c| - 1 |"], "rank": chk["rank"],
                 "|J(TPT^*) - Gamma(T) J(P)|": float(np.abs(J2 - GJ).max())})
A["n8 lattice symmetries T (T S T^T = S)"] = rows
RES["A"] = A

# ---------------- Part B: R spinJ R^T for hypercubic spinor generators ----------------
Bp = {}
gens = {}
for mu in range(4):
    for nu in range(mu + 1, 4):
        gens[f"(1+g{mu} g{nu})/sqrt2"] = (np.eye(4) + GAMMA[mu] @ GAMMA[nu]) / np.sqrt(2)
for mu in range(4):
    gens[f"g{mu} chir"] = GAMMA[mu] @ CHIR
Bp["max |R spinJ R^T - spinJ|"] = float(max(np.abs(R @ SJ @ R.T - SJ).max() for R in gens.values()))
Bp["max |R R^* - 1|"] = float(max(np.abs(R @ R.conj().T - np.eye(4)).max() for R in gens.values()))
Bp["tau_s(gamma)=gamma, tau_s(chir)=chir"] = [
    float(max(np.abs(SJ @ G.T @ np.linalg.inv(SJ) - G).max() for G in GAMMA)),
    float(np.abs(SJ @ CHIR.T @ np.linalg.inv(SJ) - CHIR).max())]
RES["B"] = Bp

# ---------------- Part C: route grams/auric constants ----------------
mpmath.mp.dps = 60
mpf = mpmath.mpf
with open(os.path.join(ROUTE, "shop_inputs", "constants_out.json")) as fh:
    W35 = json.load(fh)
KEY_Y = "log10 Plum factor max(1,12 e^{-d/2} h(d/2)) * K_P^2"
KEY_Q = "log10 K_q/C'_N = (1/2) K_P max(1,24 e^{-d/2} h(d/2))"
Cc = {}
Nj = 8
Z = mpf(2)
Wn = mpf(2) ** Nj                       # worth 8 = 2^8 ||mul_R C||, ||mul_R C|| = 1
for lev in ("b1", "b3", "b>=9"):
    L = W35[lev]
    rho = mpf(1) / 1024 if L["chosen"]["rho"] == "1/1024" else mpf(L["chosen"]["rho"])
    logd_hi = mpf(L["log10 d"][1])
    d = mpf(10) ** logd_hi * (mpf(1) + mpf(10) ** -12)   # upper end of d: e^t enters C_b increasingly
    t = d / 2
    Cp = mpmath.factorial(Nj) * (1 + mpf(2) ** Nj / rho) ** Nj * (1 + mpf(2) ** Nj * Z ** 2) ** Nj
    up = mpf(1) + mpf(10) ** -12
    y = Cp * mpf(10) ** mpf(L[KEY_Y][1]) * up          # K_A = 1
    Kq = Cp * mpf(10) ** mpf(L[KEY_Q][1]) * up
    Ke = mpf(L["K_e = 6 e^{d/2}"][1]) * up
    v = 2 * mpmath.log(Wn) + 12 * Wn ** 3 * (mpmath.e ** t + 2 * Kq) ** 2 * (Ke + Kq)
    Cb = Wn + v * Wn ** 4 * (mpmath.e ** t + 2 * y) ** 2 + 12 * Wn ** 3 * (mpmath.e ** t + 2 * y) ** 2 * y
    Cc[lev] = {"rho_b": str(L["chosen"]["rho"]), "log10 t_b=d_b/2 (upper)": float(mpmath.log10(t)),
               "log10 C'_8(rho_b,2)": float(mpmath.log10(Cp)),
               "log10 y_b (K_A=1)": float(mpmath.log10(y)), "log10 K_q": float(mpmath.log10(Kq)),
               "log10 v_b": float(mpmath.log10(v)), "log10 C_b (K_A=1)": float(mpmath.log10(Cb))}
RES["C"] = Cc
RES["elapsed_s"] = time.time() - T0
with open(OUT, "w") as fh:
    json.dump(RES, fh, indent=1)
print(json.dumps(RES, indent=1))
