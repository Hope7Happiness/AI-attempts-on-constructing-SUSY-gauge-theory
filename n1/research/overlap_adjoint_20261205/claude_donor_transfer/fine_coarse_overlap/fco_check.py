#!/usr/bin/env python3
"""W38 (Issue #305, route adjoint_overlap, C15 row 'one-step interface': cost_c, altar, Hops, ship_t).
Float64 checks of fine_coarse_overlap.md (not part of the proof); Part C constants with mpmath (60 digits).

usage: python3 -I fco_check.py ROUTE_DIR [out.json]
  ROUTE_DIR = claude_donor_transfer/ (read only). Part B loads the lattice builders of
  majorana_all_levels/w33_check.py by ast (function/class definitions and spin constants only; its
  module-level checks are not executed). Default out.json: ../check_out.json relative to this file.
"""
import os
import sys
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
import ast
import hashlib
import itertools
import json
import math
import time
import numpy as np
import mpmath

np.seterr(all="ignore")   # Accelerate matmul raises spurious FP flags on small products; finiteness checked at the end
HERE = os.path.dirname(os.path.abspath(__file__))
ROUTE = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "check_out.json")
T0 = time.time()
RES = {}

SJ4 = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], float)   # spinJ [w33_check.py:37]
CH4 = np.diag([1.0, 1.0, -1.0, -1.0])                                                  # chir [w33_check.py:36]


def on(X):
    return float(np.linalg.norm(X, 2)) if X.size else 0.0


def mxl(v):
    return float(max(v)) if len(v) else 0.0


def pfaffian(A):
    """Parlett-Reid skew LTL^T with pivoting; returns (log|pf|, phase)."""
    A = np.array(A, dtype=complex, copy=True)
    n = A.shape[0]
    if n % 2:
        return -np.inf, 0j
    la, ph = 0.0, 1 + 0j
    for k in range(0, n - 1, 2):
        kp = k + 1 + int(np.abs(A[k + 1:, k]).argmax())
        if kp != k + 1:
            t = A[k + 1, k:].copy(); A[k + 1, k:] = A[kp, k:]; A[kp, k:] = t
            t = A[k:, k + 1].copy(); A[k:, k + 1] = A[k:, kp]; A[k:, kp] = t
            ph = -ph
        v = A[k, k + 1]
        if v == 0:
            return -np.inf, 0j
        la += math.log(abs(v))
        ph *= v / abs(v)
        if k + 2 < n:
            tau = A[k, k + 2:] / v
            col = A[k + 2:, k + 1].copy()
            A[k + 2:, k + 2:] += np.outer(tau, col) - np.outer(col, tau)
    return la, ph


def pfv(A):
    la, ph = pfaffian(A)
    return ph * math.exp(la)


# ======================= Part A: Fock space (donor definitions, small n) =======================
def popcount(a):
    a = np.asarray(a, dtype=np.int64)
    c = np.zeros_like(a)
    while np.any(a):
        c += a & 1
        a = a >> 1
    return c


class Fock:
    """basis |s> = a+_{i1}...a+_{ik}|0>, i1<...<ik ascending (wedge [Quant:12])."""

    def __init__(self, n):
        self.n, self.N = n, 1 << n
        s = np.arange(self.N, dtype=np.int64)
        self.deg = popcount(s)
        self.tab = []
        for i in range(n):
            fr = s[((s >> i) & 1) == 0]
            self.tab.append((fr, fr | (1 << i), (-1.0) ** popcount(fr & ((1 << i) - 1))))

    def vac(self):
        v = np.zeros(self.N, complex)
        v[0] = 1
        return v

    def cr(self, v, psi):           # a+(v) psi
        out = np.zeros(self.N, complex)
        for i in range(self.n):
            if v[i] != 0:
                fr, to, sg = self.tab[i]
                out[to] += v[i] * sg * psi[fr]
        return out

    def slater(self, cols):         # a+(c_1)...a+(c_k)|0>
        psi = self.vac()
        for c in reversed(list(cols)):
            psi = self.cr(c, psi)
        return psi

    def pairwave(self, C):          # sum_k (k!)^-1 coupl^k |0>, coupl = (1/2) sum C_ij a+_i a+_j [Pairs:13-16]
        term, out = self.vac(), self.vac()
        for k in range(1, self.n // 2 + 1):
            new = np.zeros(self.N, complex)
            for j in range(self.n):
                fr, to, sg = self.tab[j]
                tj = np.zeros(self.N, complex)
                tj[to] = sg * term[fr]
                for i in range(self.n):
                    if C[i, j] != 0:
                        fi, ti, si = self.tab[i]
                        new[ti] += 0.5 * C[i, j] * si * tj[fi]
            term = new / k
            out = out + term
        return out

    def quant(self, T, psi):        # Gamma(T) psi = sum_s psi_s wedge(T, s) [Quant:12-15]
        out = np.zeros(self.N, complex)
        for s in np.nonzero(np.abs(psi) > 1e-15)[0]:
            cols = [T[:, i] for i in range(self.n) if (s >> i) & 1]
            out += psi[s] * self.slater(cols)
        return out

    def lineop(self, P, psi):       # quant P * selector(tr P) [Line:19]
        m = int(round(np.trace(P).real))
        return self.quant(P, np.where(self.deg == m, psi, 0))

    def filled(self, P, C):         # [Compressed:59]
        return self.lineop(P, self.pairwave(C))


def rand_c(rng, *sh):
    return rng.normal(size=sh) + 1j * rng.normal(size=sh)


def adapted(rng, S, m, n):
    """C-adapted ONB (u_1..u_m, Cu_1..Cu_m), C v = S conj(v)."""
    us = []
    for _ in range(m):
        v = rand_c(rng, n)
        for _ in range(2):
            for b in us + [S @ u.conj() for u in us]:
                v = v - (b.conj() @ v) * b
        us.append(v / np.linalg.norm(v))
    return np.array(us + [S @ u.conj() for u in us]).T


def proj(B):
    return B @ B.conj().T


def tau(X, S):
    return S @ X.T @ np.linalg.inv(S)


def Mmat(U, S):                     # M_ab = <u_a, S conj(u_b)>
    return U.conj().T @ S @ U.conj()


def gl_invoice(A, nodes=48):        # invoice A = int_0^1 tr((1+xA)^-1 A) dx [Invoice:39-41]
    x, w = np.polynomial.legendre.leggauss(nodes)
    x, w = 0.5 * (x + 1), 0.5 * w
    one = np.eye(A.shape[0])
    return complex(sum(wi * np.trace(np.linalg.solve(one + xi * A, A)) for xi, wi in zip(x, w)))


def ell_int(dl, Dl, n=4000):        # (1/2) int_0^1 (dl + Dl)/((1 - t(2-t) dl^2)^(1/2) - t Dl) dt (float, check only)
    x, w = np.polynomial.legendre.leggauss(200)
    t, w = 0.5 * (x + 1), 0.5 * w
    return float(0.5 * np.sum(w * (dl + Dl) / (np.sqrt(1 - t * (2 - t) * dl ** 2) - t * Dl)))


def overlap_identities(P, W, Xi_from=None):
    """route identities of Theorem O/S/L for star projections P, W (dense)."""
    n = P.shape[0]
    one = np.eye(n)
    eP, eW = 2 * P - one, 2 * W - one
    X = 0.5 * (one + eW @ eP)
    D = P - W
    ld, VD = np.linalg.eigh(0.5 * (D + D.conj().T))
    dl = float(np.abs(ld).max())
    sgn, la = np.linalg.slogdet(X)
    return X, D, ld, VD, dl, sgn, la


def partA():
    A = {}
    rng = np.random.default_rng(20261205)
    # pfaffian routine against explicit 4x4 formula and pf^2 = det
    pf_err = []
    for _ in range(20):
        Z = rand_c(rng, 4, 4); Z = Z - Z.T
        pf_err.append(abs(pfv(Z) - (Z[0, 1] * Z[2, 3] - Z[0, 2] * Z[1, 3] + Z[0, 3] * Z[1, 2])))
        Z = rand_c(rng, 10, 10); Z = Z - Z.T
        pf_err.append(abs(pfv(Z) ** 2 - np.linalg.det(Z)) / abs(np.linalg.det(Z)))
    A["pfaffian: max err (4x4 formula, pf^2=det 10x10 rel)"] = mxl(pf_err)
    cases = [(8, 1), (8, 2), (8, 3), (12, 2), (12, 3), (12, 4)]
    rec = {k: [] for k in (
        "F1 |<Omega_u,Psi_S> - pf(M_u)|", "F1 ||filled(P,S) - pf(M_u) Omega_u||", "V ||pf(M_u)|-1| (tau P = P)",
        "F2 ||M_adapted - [[0,-1],[1,0]]||", "F2 |pf - (-1)^{m(m+1)/2}|", "tau ||tau(P)-P||",
        "F3 |Im <J_W,J_P>|", "F3 min Re <J_W,J_P>", "F3 |<J_W,J_P> - det(1-(P-W)^2)^{1/4}|",
        "F3 |<J_W,J_P> - det_RanP(PWP)^{1/2}|", "F3 |<J_W,J_P> - det G (adapted)|", "F3 ||G - [[A,B],[-Bbar,Abar]]||",
        "F3 |det G - |det G|| (det G >= 0)", "F6 |phase det X_K - 1|", "F6 |<J_W,J_P>^2 - det X_K|",
        "F6 ||X X^* - X^* X||", "F6 ||X^*X - (1-(P-W)^2)||", "F6 ||H - H^*|| (X^-1 = 1+iH)",
        "F6 |<J_W,J_P> - det(1+H^2)^{-1/4}|", "F4 |<J_W,Gamma(X_K)J_P> - <J_W,J_P>|", "F4 |<J_W,Gamma(T)J_P> - <J_W,J_P>| (WTP=WP)",
        "F4b ||Gamma(lake)J_P - <J_W,J_P> J_W||", "F4 lake=X_K P=W X_K, pine=X^-1 W=P X^-1",
        "S1 |<J_W,Gamma(1+X)J_P> - e^altar det(1+coatG)|", "S2 |<J_1-W,Gamma(1-X^*)J_1-P> - e^altar det(1+leftN)|",
        "S3 ||coatG||,||leftN|| - ||X^-1|| ||A|| (<=0)", "S4 |exp(invoice coatG) - det(1+coatG)|",
        "prismK ||<J_W,Gamma(T)J_P>|^2 - det(AA^*+1-W)| / max(1,|det|)", "L1 |sum_x a_x - altar|", "L1 min(a_c + 2 log||X^-1||) (>=0), 4 indices per group",
        "L3 ||L^rho|| - ell(delta,Delta) (<=0)", "L1 |Tr L - altar|")}
    ctrl = {"C1 non-tau P: min ||pf(M_u)|-1|": [], "C2 non-tau W,P: max |arg <J_W,J_P>|": [],
            "C3 random T (WTP != WP): min |<J_W,Gamma(T)J_P> - <J_W,J_P>|": [],
            "C4 non-tau W,P: min ||<J_W,J_P>| - det(1-(P-W)^2)^{1/4}|": []}
    for (n, m) in cases:
        F = Fock(n)
        S = np.kron(SJ4, np.eye(n // 4))
        for trial in range(2):
            Bu, Bw = adapted(rng, S, m, n), adapted(rng, S, m, n)
            P, W = proj(Bu), proj(Bw)
            rec["tau ||tau(P)-P||"].append(on(tau(P, S) - P))
            Ur, _ = np.linalg.qr(rand_c(rng, 2 * m, 2 * m))
            U = Bu @ Ur                                 # generic ONB of Ran P
            Om = F.slater(U.T)
            Psi = F.pairwave(S)
            pfu = pfv(Mmat(U, S))
            rec["F1 |<Omega_u,Psi_S> - pf(M_u)|"].append(abs(np.vdot(Om, Psi) - pfu))
            JP = F.filled(P, S)
            JW = F.filled(W, S)
            rec["F1 ||filled(P,S) - pf(M_u) Omega_u||"].append(float(np.linalg.norm(JP - pfu * Om)))
            rec["V ||pf(M_u)|-1| (tau P = P)"].append(abs(abs(pfu) - 1))
            M0 = np.block([[np.zeros((m, m)), -np.eye(m)], [np.eye(m), np.zeros((m, m))]])
            rec["F2 ||M_adapted - [[0,-1],[1,0]]||"].append(on(Mmat(Bu, S) - M0))
            rec["F2 |pf - (-1)^{m(m+1)/2}|"].append(abs(pfv(Mmat(Bu, S)) - (-1) ** (m * (m + 1) // 2)))
            ov = np.vdot(JW, JP)
            one = np.eye(n)
            X, D, ld, VD, dl, sgn, la = overlap_identities(P, W)
            d14 = float(np.prod(1 - ld ** 2)) ** 0.25
            rec["F3 |Im <J_W,J_P>|"].append(abs(ov.imag))
            rec["F3 min Re <J_W,J_P>"].append(-ov.real)          # stored negated: max over list = -min
            rec["F3 |<J_W,J_P> - det(1-(P-W)^2)^{1/4}|"].append(abs(ov - d14))
            rec["F3 |<J_W,J_P> - det_RanP(PWP)^{1/2}|"].append(abs(ov - np.sqrt(np.linalg.det(Bu.conj().T @ W @ Bu).real)))
            G = Bw.conj().T @ Bu
            Ab, Bb = G[:m, :m], G[:m, m:]
            rec["F3 ||G - [[A,B],[-Bbar,Abar]]||"].append(on(G - np.block([[Ab, Bb], [-Bb.conj(), Ab.conj()]])))
            dG = np.linalg.det(G)
            rec["F3 |<J_W,J_P> - det G (adapted)|"].append(abs(ov - dG))
            rec["F3 |det G - |det G|| (det G >= 0)"].append(abs(dG - abs(dG)))
            rec["F6 |phase det X_K - 1|"].append(abs(sgn - 1))
            rec["F6 |<J_W,J_P>^2 - det X_K|"].append(abs(ov ** 2 - sgn * math.exp(la)))
            rec["F6 ||X X^* - X^* X||"].append(on(X @ X.conj().T - X.conj().T @ X))
            rec["F6 ||X^*X - (1-(P-W)^2)||"].append(on(X.conj().T @ X - (one - D @ D)))
            Xi = np.linalg.inv(X)
            H = (Xi - one) / 1j
            rec["F6 ||H - H^*|| (X^-1 = 1+iH)"].append(on(H - H.conj().T))
            rec["F6 |<J_W,J_P> - det(1+H^2)^{-1/4}|"].append(abs(ov - np.linalg.det(one + H @ H).real ** -0.25))
            rec["F4 |<J_W,Gamma(X_K)J_P> - <J_W,J_P>|"].append(abs(np.vdot(JW, F.quant(X, JP)) - ov))
            T = one + (one - W) @ rand_c(rng, n, n) + rand_c(rng, n, n) @ (one - P) + (one - W) @ rand_c(rng, n, n) @ (one - P)
            rec["F4 |<J_W,Gamma(T)J_P> - <J_W,J_P>| (WTP=WP)"].append(abs(np.vdot(JW, F.quant(T, JP)) - ov))
            Tr_ = rand_c(rng, n, n)
            ctrl["C3 random T (WTP != WP): min |<J_W,Gamma(T)J_P> - <J_W,J_P>|"].append(abs(np.vdot(JW, F.quant(Tr_, JP)) - ov))
            Am = W @ Tr_ @ P
            dA = np.linalg.det(Am @ Am.conj().T + one - W)
            rec["prismK ||<J_W,Gamma(T)J_P>|^2 - det(AA^*+1-W)| / max(1,|det|)"].append(
                abs(abs(np.vdot(JW, F.quant(Tr_, JP))) ** 2 - dA) / max(1.0, abs(dA)))
            lake = X @ P
            pine = P @ Xi @ W
            rec["F4b ||Gamma(lake)J_P - <J_W,J_P> J_W||"].append(float(np.linalg.norm(F.quant(lake, JP) - ov * JW)))
            rec["F4 lake=X_K P=W X_K, pine=X^-1 W=P X^-1"].append(max(on(lake - W @ X), on(lake - W @ P), on(pine - Xi @ W), on(pine - P @ Xi)))
            # sourced (Theorem S)
            Asrc = rand_c(rng, n, n)
            Xs = (one - P) @ Asrc @ P
            sc = 0.6 / max(on(pine @ Xs), 1e-12)
            Asrc, Xs = sc * Asrc, sc * Xs
            coat = pine @ Xs
            leftN = -(one - P) @ Xi @ P @ Asrc.conj().T @ (one - P)
            JWn, JPn = F.filled(one - W, S), F.filled(one - P, S)
            e_alt = d14
            rec["S1 |<J_W,Gamma(1+X)J_P> - e^altar det(1+coatG)|"].append(abs(np.vdot(JW, F.quant(one + Xs, JP)) - e_alt * np.linalg.det(one + coat)))
            rec["S2 |<J_1-W,Gamma(1-X^*)J_1-P> - e^altar det(1+leftN)|"].append(
                abs(np.vdot(JWn, F.quant(one - Xs.conj().T, JPn)) - e_alt * np.linalg.det(one + leftN)))
            rec["S3 ||coatG||,||leftN|| - ||X^-1|| ||A|| (<=0)"].append(max(on(coat), on(leftN)) - on(Xi) * on(Asrc))
            if on(coat) < 1:
                rec["S4 |exp(invoice coatG) - det(1+coatG)|"].append(abs(np.exp(gl_invoice(coat)) - np.linalg.det(one + coat)))
            # density and Log (Theorem L), sites = groups of 4 spin indices
            alt = 0.25 * float(np.sum(np.log(1 - ld ** 2)))
            ax = 0.25 * (np.abs(VD) ** 2 @ np.log(1 - ld ** 2))
            nsite = n // 4
            ax = ax.reshape(4, nsite).sum(0)        # index = spin * k + colour; site <-> colour slot
            rec["L1 |sum_x a_x - altar|"].append(abs(ax.sum() - alt))
            rec["L1 min(a_c + 2 log||X^-1||) (>=0), 4 indices per group"].append(-float(np.min(ax + 2 * math.log(on(Xi)))))
            hh, VH = np.linalg.eigh(0.5 * (H + H.conj().T))
            Lg = -0.5 * (VH * np.log(1 + 1j * hh)) @ VH.conj().T
            rec["L1 |Tr L - altar|"].append(abs(np.trace(Lg) - alt))
            rho = np.diag(np.exp(rng.uniform(0, 0.02, n)))
            rhoi = np.linalg.inv(rho)
            Dl = on(rho @ X @ rhoi - X)
            smin = math.sqrt(max(1 - dl ** 2, 0))
            if Dl < smin:
                rec["L3 ||L^rho|| - ell(delta,Delta) (<=0)"].append(on(rho @ Lg @ rhoi) - ell_int(dl, Dl))
            # controls
            Wc = proj(np.linalg.qr(rand_c(rng, n, 2 * m))[0])
            Uc = np.linalg.qr(rand_c(rng, n, 2 * m))[0]
            Pc = proj(Uc)
            ctrl["C1 non-tau P: min ||pf(M_u)|-1|"].append(abs(abs(pfv(Mmat(Uc, S))) - 1))
            ovc = np.vdot(F.filled(Wc, S), F.filled(Pc, S))
            ctrl["C2 non-tau W,P: max |arg <J_W,J_P>|"].append(abs(np.angle(ovc)))
            ldc = np.linalg.eigvalsh(Pc - Wc)
            ctrl["C4 non-tau W,P: min ||<J_W,J_P>| - det(1-(P-W)^2)^{1/4}|"].append(abs(abs(ovc) - float(np.prod(1 - ldc ** 2)) ** 0.25))
        print("A", n, m, round(time.time() - T0, 1), flush=True)
    for k, v in rec.items():
        A[k] = mxl(v)
    A["F3 min Re <J_W,J_P>"] = -A["F3 min Re <J_W,J_P>"]
    A["L1 min(a_c + 2 log||X^-1||) (>=0), 4 indices per group"] = -A["L1 min(a_c + 2 log||X^-1||) (>=0), 4 indices per group"]
    for k, v in ctrl.items():
        A[k] = mxl(v) if k.startswith("C2") else float(min(v))
    A["cases (n, m), 2 trials each"] = cases
    # hoist (Theorem O (O1)) with a toy block map: fine = 3 sites x C^4, coarse = 1 site x C^4
    H_ = {"||QQ^*-1||": [], "||S Q^T - Q^T S'||": [], "||chi' Q - Q chi||": [], "||Q R||": [], "||tau(R)-R||": [],
          "||filled(W,S) - hoist(J_c) ^ J_R||": [], "|<hoist(J_c)^J_R, J_f> - det(X_K)^{1/2}|": [], "rank W - rank P_f": []}
    F = Fock(12)
    Fc = Fock(4)
    S = np.kron(np.eye(3), SJ4)
    chi = np.kron(np.eye(3), CH4)
    one = np.eye(12)
    for trial in range(3):
        q = rng.normal(size=3); q /= np.linalg.norm(q)
        Q = np.kron(q[None, :], np.eye(4))
        P = Q.T @ Q
        Pic = proj(adapted(rng, SJ4, 1, 4))
        R = 0.5 * (one + chi) @ (one - P)
        W = Q.T @ Pic @ Q + R
        epsW = Q.T @ (2 * Pic - np.eye(4)) @ Q + chi @ (one - P)
        assert on(W - 0.5 * (one + epsW)) < 1e-12
        H_["||QQ^*-1||"].append(on(Q @ Q.T - np.eye(4)))
        H_["||S Q^T - Q^T S'||"].append(on(S @ Q.T - Q.T @ SJ4))
        H_["||chi' Q - Q chi||"].append(on(CH4 @ Q - Q @ chi))
        H_["||Q R||"].append(on(Q @ R))
        H_["||tau(R)-R||"].append(on(tau(R, S) - R))
        Jc = Fc.filled(Pic, SJ4)
        JR = F.filled(R, S)
        lift = np.zeros(F.N, complex)
        for t in np.nonzero(np.abs(Jc) > 1e-15)[0]:
            v = JR
            for i in reversed([i for i in range(4) if (t >> i) & 1]):
                v = F.cr(Q.T[:, i], v)
            lift += Jc[t] * v
        H_["||filled(W,S) - hoist(J_c) ^ J_R||"].append(float(np.linalg.norm(F.filled(W, S) - lift)))
        Pf = proj(adapted(rng, S, 3, 12))
        H_["rank W - rank P_f"].append(abs(np.trace(W).real - np.trace(Pf).real))
        X = 0.5 * (one + epsW @ (2 * Pf - one))
        H_["|<hoist(J_c)^J_R, J_f> - det(X_K)^{1/2}|"].append(abs(np.vdot(lift, F.filled(Pf, S)) - np.sqrt(np.linalg.det(X).real)))
    A["hoist (toy Q = q^T (x) 1_4, 3 trials)"] = {k: mxl(v) for k, v in H_.items()}
    return A


# ======================= Part B: route objects on (3,3,3,6) -> (1,1,1,2) =======================
def load_w33():
    path = os.path.join(ROUTE, "majorana_all_levels", "w33_check.py")
    src = open(path).read()
    FN = {"beta_b", "g_of", "v_mine", "c_of_v", "kernel", "Lat", "su2_near1", "su2_haar", "Ad", "eta_of", "step",
          "compose", "theta_all", "assemble", "SJbig", "spin_conj", "tau_mat", "block_Q", "coarse_field", "nrm", "mx", "tau_s"}
    CN = {"TWO_PI", "i_", "GAMMA", "CHIR", "SJ", "SJI", "I4", "PAULI"}
    mod = ast.parse(src)
    keep = [nd for nd in mod.body if (isinstance(nd, (ast.FunctionDef, ast.ClassDef)) and nd.name in FN) or
            (isinstance(nd, ast.Assign) and all(isinstance(t, ast.Name) and t.id in CN for t in nd.targets))]
    ns = {"np": np, "itertools": itertools, "__name__": "w33_builders"}
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, "exec"), ns)
    got = sorted(n.name if hasattr(n, "name") else n.targets[0].id for n in keep)
    return ns, hashlib.sha256(src.encode()).hexdigest(), got


def level_checks(hold, Ac, Q, nf, nc, ns, do_pf, rng):
    r = {}
    Af = hold.pop("Af")
    Df, Dc = nf * 12, nc * 12
    one = np.eye(Df)
    chi = np.kron(np.eye(nf), np.kron(CH4, np.eye(3)))
    Sf = ns["SJbig"](nf, 3).real
    Sc = ns["SJbig"](nc, 3).real
    P = Q.conj().T @ Q
    lam, U = np.linalg.eigh(0.5 * (Af + Af.conj().T))
    r["min|eig A_f|"] = float(np.abs(lam).min())
    del Af
    epsb = (U * np.sign(lam)) @ U.conj().T
    EP, EPn = U[:, lam > 0].copy(), U[:, lam < 0].copy()
    del U
    lc, Uc = np.linalg.eigh(0.5 * (Ac + Ac.conj().T))
    r["min|eig A_c|"] = float(np.abs(lc).min())
    epsc = (Uc * np.sign(lc)) @ Uc.conj().T
    Ec = Uc[:, lc > 0].copy()
    epsW = Q.conj().T @ epsc @ Q + chi @ (one - P)
    lw, UW = np.linalg.eigh(0.5 * (epsW + epsW.conj().T))
    EW, EWn = UW[:, lw > 0].copy(), UW[:, lw < 0].copy()
    del UW
    r["rank P_f, rank W"] = [int(EP.shape[1]), int(EW.shape[1])]
    r["||eps_W^2-1||"] = on(epsW @ epsW - one)
    Pf, W = 0.5 * (one + epsb), 0.5 * (one + epsW)
    Dm = Pf - W
    ld, VD = np.linalg.eigh(0.5 * (Dm + Dm.conj().T))
    dl = float(np.abs(ld).max())
    r["delta_b = ||P_f - W||"] = dl
    if dl >= 1 - 1e-12 or EP.shape[1] != EW.shape[1]:
        r["note"] = "delta = 1 or rank mismatch: X_K singular, overlap 0"
        sg, la = np.linalg.slogdet(0.5 * (one + epsW @ epsb))
        r["slogdet X_K (phase, log|.|)"] = [complex(sg).real, complex(sg).imag, float(la)]
        return r
    alt = 0.25 * float(np.sum(np.log1p(-ld ** 2)))
    r["altar_b = (1/4) sum log(1-lambda^2)"] = alt
    ax = (0.25 * (np.abs(VD) ** 2 @ np.log1p(-ld ** 2))).reshape(nf, 12).sum(1)
    del VD
    X = 0.5 * (one + epsW @ epsb)
    del epsW, epsb
    r["||X X^* - X^* X||"] = on(X @ X.conj().T - X.conj().T @ X)
    r["||X^*X - (1-(P_f-W)^2)||"] = on(X.conj().T @ X - (one - Dm @ Dm))
    del Dm
    sg, la = np.linalg.slogdet(X)
    r["|phase det X_K - 1|"] = abs(sg - 1)
    r["|log det X_K - 2 altar|"] = abs(la - 2 * alt)
    Xi = np.linalg.inv(X)
    nXi = on(Xi)
    r["||X_K^-1||"] = nXi
    r["|  ||X_K^-1|| - (1-delta^2)^-1/2 |"] = abs(nXi - (1 - dl ** 2) ** -0.5)
    H = (Xi - one) / 1j
    r["||H-H^*||/||H||"] = on(H - H.conj().T) / on(H)
    r["lake/pine identities max"] = max(on(X @ Pf - W @ X), on(Xi @ W - Pf @ Xi))
    r["a_x: min, max"] = [float(ax.min()), float(ax.max())]
    r["|sum a_x - altar|"] = abs(float(ax.sum()) - alt)
    r["min a_x + 6 log||X^-1|| (>=0)"] = float(ax.min()) + 6 * math.log(nXi)
    hh, VH = np.linalg.eigh(0.5 * (H + H.conj().T))
    del H
    Lg = -0.5 * (VH * np.log(1 + 1j * hh)) @ VH.conj().T
    del VH
    r["|Tr L - altar|"] = abs(np.trace(Lg) - alt)
    r["||L|| vs (1/2)int delta/m_t (<=0)"] = on(Lg) - ell_int(dl, 0.0)
    trx = np.array([np.trace(Lg[12 * x:12 * x + 12, 12 * x:12 * x + 12]) for x in range(nf)])
    r["max|Re tr_x L(x,x) - a_x|"] = float(np.abs(trx.real - ax).max())
    # Combes-Thomas check (Lemma L3): block-constant weight, f = coarse distance to block 0
    Xc = ns["Lat"]((3, 3, 3, 6)).x // 3
    blk = Xc[:, 3]                                  # coarse (1,1,1,2): block index = coarse time
    fsite = blk.astype(float)
    smin = math.sqrt(1 - dl ** 2)
    ct = []
    for kap in (0.05, 0.2, 1.0):
        w = np.repeat(np.exp(kap * fsite), 12)
        Xr = (w[:, None] * X) / w[None, :]
        Dl = on(Xr - X)
        if Dl < smin:
            Lr = (w[:, None] * Lg) / w[None, :]
            ct.append([kap, Dl, on(Lr), ell_int(dl, Dl), on(Lr) - ell_int(dl, Dl)])
        else:
            ct.append([kap, Dl, None, None, None])
    r["L3 [kappa, Delta, ||L^rho||, ell, diff(<=0)]"] = ct
    del Lg
    # sourced (Theorem S), route size
    A0 = (rng.normal(size=(Df, Df)) + 1j * rng.normal(size=(Df, Df))) / math.sqrt(2 * Df)
    Xs = (one - Pf) @ A0 @ Pf
    coat0 = Pf @ Xi @ Xs
    sc = 0.5 / on(coat0)
    A0, Xs, coat = sc * A0, sc * Xs, sc * coat0
    del coat0
    leftN = -(one - Pf) @ Xi @ Pf @ A0.conj().T @ (one - Pf)
    r["||coatG||, ||leftN||, ||X^-1|| ||A||"] = [on(coat), on(leftN), nXi * on(A0)]
    s0, l0 = np.linalg.slogdet(EW.conj().T @ EP)
    s1, l1 = np.linalg.slogdet(EW.conj().T @ (one + Xs) @ EP)
    s2, l2 = np.linalg.slogdet(one + coat)
    r["S1 |det(E_W^*(1+X)E_P)/det(E_W^*E_P) - det(1+coatG)|"] = abs(s1 / s0 * math.exp(l1 - l0) - s2 * math.exp(l2))
    s0, l0 = np.linalg.slogdet(EWn.conj().T @ EPn)
    s1, l1 = np.linalg.slogdet(EWn.conj().T @ (one - Xs.conj().T) @ EPn)
    s2, l2 = np.linalg.slogdet(one + leftN)
    r["S2 |false side ratio - det(1+leftN)|"] = abs(s1 / s0 * math.exp(l1 - l0) - s2 * math.exp(l2))
    del A0, Xs, coat, leftN, Xi, X
    # overlap via Pfaffians (Theorems V, O): <J_W,J_f> = conj(pf M_W) pf M_P det(E_W^* E_P)
    if do_pf:
        lp, php = pfaffian(Mmat(EP, Sf))
        lw_, phw = pfaffian(Mmat(EW, Sf))
        s0, l0 = np.linalg.slogdet(EW.conj().T @ EP)
        ovph = np.conj(phw) * php * s0
        r["V |log|pf M_P||, |log|pf M_W||"] = [abs(lp), abs(lw_)]
        r["O |phase <J_W,J_f> - 1|"] = abs(ovph - 1)
        r["O |log|<J_W,J_f>| - altar|"] = abs(l0 + lp + lw_ - alt)
        # hoist structure (O1): basis (Q^T E_c, E_R)
        R = 0.5 * (one + chi) @ (one - P)
        lr, UR = np.linalg.eigh(0.5 * (R + R.conj().T))
        ER = UR[:, lr > 0.5].copy()
        del UR
        Sc_ = Sc
        r["hoist ||S Q^T - Q^T S'||, ||Q R||, ||tau(R)-R||, rank R"] = [
            on(Sf @ Q.conj().T - Q.conj().T @ Sc_), on(Q @ R), on(Sf @ R.T @ Sf.T - R), int(ER.shape[1])]
        B = np.hstack([Q.conj().T @ Ec, ER])
        MB = Mmat(B, Sf)
        k = Ec.shape[1]
        r["hoist ||M off-diagonal block||"] = on(MB[:k, k:])
        lB, pB = pfaffian(MB)
        lC, pC = pfaffian(Mmat(Ec, Sc_))
        lR, pR = pfaffian(Mmat(ER, Sf))
        r["hoist |pf M_B - pf M_c pf M_R|"] = abs(pB * math.exp(lB) - pC * pR * math.exp(lC + lR))
        s0, l0 = np.linalg.slogdet(B.conj().T @ EP)
        r["hoist |<Gamma_Q*(J_c)^J_R, J_f>/e^altar - 1| (pf form)"] = abs(np.conj(pB) * php * s0 * math.exp(lB + lp + l0 - alt) - 1)
    return r


def partB():
    ns, sha, got = load_w33()
    B = {"w33_check.py sha256": sha, "loaded": got}
    KER = {}
    for key, (b, N, Rz, K) in {"3": (3, 19, 6, None), "9": (9, 13, 6, None), "27": (27, 5, 2, None), "inf": (0, 11, 5, 6)}.items():
        KER[key], _ = ns["kernel"](b, N, Rz, K)
        print("kernel", key, round(time.time() - T0, 1), flush=True)
    Lat = ns["Lat"]
    lat, latc0 = Lat((3, 3, 3, 6)), Lat((1, 1, 1, 2))
    nf, nc = lat.n, latc0.n
    orders = list(itertools.permutations(range(4)))
    Zfine = sorted(set().union(*[set(KER[k].keys()) for k in ("3", "9", "inf")]))
    Zc = sorted(set().union(*[set(KER[k].keys()) for k in ("9", "27", "inf", "3")]))
    GAMMA = ns["GAMMA"]
    I4 = ns["I4"]
    fields = {"near1": ns["su2_near1"](nf, 2e-3, np.random.default_rng(11)), "haar": ns["su2_haar"](nf, np.random.default_rng(12))}
    rng = np.random.default_rng(38)
    for fname, U in fields.items():
        rec = {"eta": ns["eta_of"](lat, U)}
        AdU, _ = ns["Ad"](U)
        TH = ns["theta_all"](lat, AdU, Zfine, orders)
        Vc, sc = ns["coarse_field"](lat, latc0, U)
        latc = Lat((1, 1, 1, 2), signs=sc)
        rec["eta_coarse"] = ns["eta_of"](latc, Vc)
        AdV, _ = ns["Ad"](Vc)
        THc = ns["theta_all"](latc, AdV, Zc, orders)
        Q = ns["block_Q"](lat, latc, U)
        for b in ("1", "3", "9", "inf"):
            if b == "1":   # H = chir(3 - sum(P^-_mu T_mu + P^+_mu T_mu^*)) [biva 11], as w33_check.py
                n3 = nf * 3
                Af = 3 * np.eye(nf * 12, dtype=complex)
                for mu in range(4):
                    Wm, sig = ns["step"](lat, AdU.astype(complex), mu, 1)
                    T = np.zeros((nf, 3, nf, 3), complex)
                    T[np.arange(nf), :, sig, :] = Wm
                    T = T.reshape(n3, n3)
                    Pm, Pp = (I4 - GAMMA[mu]) / 2, (I4 + GAMMA[mu]) / 2
                    for S_, T_ in ((Pm, T), (Pp, T.conj().T)):
                        Af -= np.einsum('st,xayb->xsaytb', S_, T_.reshape(nf, 3, nf, 3)).reshape(nf * 12, -1)
                Af = np.kron(np.eye(nf), np.kron(CH4, np.eye(3))) @ Af
                cb = "3"
            else:
                Af = ns["assemble"](lat, KER[b], TH, 3)
                cb = {"3": "9", "9": "27", "inf": "inf"}[b]
            Ac = ns["assemble"](latc, KER[cb], THc, 3)
            hold = {"Af": Af}
            del Af
            rec["b=" + b] = level_checks(hold, Ac, Q, nf, nc, ns, do_pf=True, rng=rng)
            rec["b=" + b]["coarse_L"] = cb
            del Ac
            print(fname, "b", b, round(time.time() - T0, 1), flush=True)
        del TH, THc
        B[fname] = rec
    return B


# ======================= Part C: constants (mpmath) =======================
def partC():
    mp = mpmath.mp
    mp.dps = 60
    C = {}
    c = (1 + mp.sqrt(3)) / (2 * mp.sqrt(2))
    dG = 1 / mp.sqrt(2)
    eta, Mm = mp.mpf("0.3"), mp.mpf("2.4")

    def N_cs(k):     # [W32 132], b = 3^k >= 9
        g = lambda t: mp.coth(t) ** 4
        return mp.sqrt(32) * Mm * mp.sqrt(g(eta - k) - 2 * g(eta - k / 2) + g(eta))

    def N_3(k):      # convexity, N_3(log 1.01) <= 0.171681 [BASC 148], [W35 R2]
        if k > mp.log(mp.mpf("1.01")):
            return mp.inf
        return k * mp.mpf("0.171681") / mp.log(mp.mpf("1.01"))

    def sig_L(N):    # 2 ||P^rho - P|| <= 2 c N/(d_G (d_G - N)) [W32 115-123]
        if N >= dG:
            return mp.inf
        return 2 * c * N / (dG * (dG - N))

    def sig_1(k):    # [aui (5.2)], [W32 138]: a >= 0.707109
        a = mp.mpf("0.707109")
        be = 4 * (mp.e ** k - 1)
        if be >= a:
            return mp.inf
        return (2 * be / mp.pi) * mp.acos(-be / a) / mp.sqrt(a * a - be * be)

    lev = {"1": (sig_1, lambda k: sig_L(N_3(k)), mp.mpf("7.0810")),
           "3": (lambda k: sig_L(N_3(k)), lambda k: sig_L(N_cs(k)), mp.mpf("23.636")),
           ">=9": (lambda k: sig_L(N_cs(k)), lambda k: sig_L(N_cs(k)), mp.mpf("23.636"))}

    def ell(dl, Dl):
        return mp.quad(lambda t: (dl + Dl) / (mp.sqrt(1 - t * (2 - t) * dl ** 2) - t * Dl), [0, 1 - 1 / mp.mpf(10) ** 3, 1]) / 2

    for name, (sb, s3b, Bb) in lev.items():
        DX = lambda k: (s3b(k) * (1 + sb(k)) + sb(k)) / 2
        lo, hi = mp.mpf("1e-9"), mp.mpf("5e-3")
        for _ in range(200):
            mid = (lo + hi) / 2
            if Bb * DX(mid) < mp.mpf("0.5"):
                lo = mid
            else:
                hi = mid
        e10 = mp.floor(mp.log10(lo)) - 3
        kap = mp.floor(lo / mp.mpf(10) ** e10) * mp.mpf(10) ** e10
        assert Bb * DX(kap) <= mp.mpf("0.5")
        sb_, sw_, dx_ = sb(kap), s3b(kap), DX(kap)
        dl = mp.sqrt(1 - 1 / Bb ** 2)
        Ak = Bb / (1 - Bb * dx_)
        C["b=" + name] = {
            "||X_K^-1|| <= B_b": float(Bb), "delta_b <= (1-B^-2)^(1/2)": float(dl),
            "kappa_b (coarse l1, B Delta_X <= 1/2)": float(kap), "B Delta_X": float(Bb * dx_),
            "sigma_b": float(sb_), "Delta_W = sigma_3b": float(sw_), "Delta_X": float(dx_),
            "A_kappa (X^-1 prefactor)": float(Ak),
            "pine prefactor (1+s_b/2)(1+D_W/2)A": float((1 + sb_ / 2) * (1 + sw_ / 2) * Ak),
            "lake prefactor (1+D_X)(1+s_b/2)": float((1 + dx_) * (1 + sb_ / 2)),
            "ell_b(kappa_b) (L prefactor)": float(ell(dl, dx_)),
            "ell_b(0) >= ||L||": float(ell(dl, 0)),
            "12 ell_b(0) >= |tr_x L(x,x)|": float(12 * ell(dl, 0)),
            "6 log B_b >= -a_x": float(6 * mp.log(Bb)),
            "1/B_b (Hops: ||A|| < 1/B_b)": float(1 / Bb),
        }
    C["c, d_Gamma"] = [float(c), float(dG)]
    C["N_cs(3e-4) (W32: <= 0.343838)"] = float(N_cs(mp.mpf("3e-4")))
    return C


RES["A"] = partA()
print("A done", round(time.time() - T0, 1), flush=True)
RES["C"] = partC()
print("C done", round(time.time() - T0, 1), flush=True)
RES["B"] = partB()
RES["elapsed_s"] = round(time.time() - T0, 1)


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, complex):
        return [o.real, o.imag]
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.complexfloating):
        return [float(o.real), float(o.imag)]
    return o


def nonfinite(o):
    if isinstance(o, dict):
        return sum(nonfinite(v) for v in o.values())
    if isinstance(o, list):
        return sum(nonfinite(v) for v in o)
    return int(isinstance(o, float) and not math.isfinite(o))


RES = clean(RES)
RES["nonfinite entries"] = nonfinite(RES)
with open(OUT, "w") as f:
    json.dump(RES, f, indent=1)
print(json.dumps(RES, indent=1))
