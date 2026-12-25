# Absolute calibration of the local soft-mass reading

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08.2, B08.3 and B08.4.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ae488a8fc812ecec4a2e87af6e2953581db3f38d**. Use
[the local Ward reading (1)–(4), (9)](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**,
[the calibrated domains](ward_mass_calibrated_domains.md),
blob **847d363ac6a1bc8c273dcc58bf1f90abe32a4275**,
[the energy measures](ward_mass_equal_action.md),
blob **c0af518171139f3aed0f5d6d8f74771d1cb5659e**, and
[the finite responses](ward_mass_response.md),
blob **bfeb3590a2e32586bb552a71563ea9ea547b0acd**.

The completed records B08.2.1 to B08.4 rest on one construction: a single coupling
constant $K_0$, found by a terminating computation, at which the Ward determinant has
an explicit positive lower bound at every cutoff. It was written for the thermal
slice reading. The [transfer note §5](overlap_antiperiodic_transfer_dec25.md) says
that it also works for the local reading with spin antiperiodic on all four axes
(AP). Here is the construction with its new constants. No grade is changed.

## 1. The family

Fix a physical side $\ell$ and put $\rho=\rho_0\ell$, with $\rho_0,\eta_0$ from Ward
§3. The cutoffs are the even $N\ge n_*$ with $n_*\ge(\eta_0\rho_0)^{-1}$. The spacing
is $a=\ell/N$ and $\beta_N=4\log N/K$ with one $K\in[1,2]$. At each $N$ choose
finitely many sites $x$ with $ax\in K_\rho$ and nonnegative rational weights
$\phi_x$, $\sum_x\phi_x=1$. These are the numbers $a^4f(ax)$ of Ward (1) up to a
common factor, and $\eta_N$ and (3) below use this normalization. One site is allowed.
With sites and weights fixed in lattice units nothing below depends on $\ell$, so one
$K_0$ serves every physical side. The condition of the family is
$\mathfrak m_N/a\to0$, as in the original record.

A hat denotes the undivided integral without its common factor $e^{6\beta N^4}$. At
$m=0$ Ward (4) gives
$$
 \widehat P=0,\qquad \widehat\delta=-\widehat c_2\,\widehat\tau_1 .        \tag{1}
$$
By Ward (9) neither $\widehat c_2$ nor $\widehat\tau_1$ vanishes identically in
$\beta$, for every $N$ of the family. $\widehat Z$ is positive.

## 2. Bounds

*Variation.* A row of $\chi_{\rm cl}$ has norm at most $1/10$ and a row of $T_\mu$ at
most $1/20$. The two-row coefficient is at most the product of the row norms, since
$\|D\|\le1$. This uses no property of the spin signs. The trace has four unit
pairings. In $\tau_1$ there are four centered differences, each with absolute
coefficient sum one. So the two signed energy measures of the energy note have total
variation at most
$$
 \tfrac1{25}\ \text{ for }\widehat c_2,\qquad
 \tfrac2{25}\ \text{ for }\widehat\tau_1 .                                  \tag{2}
$$
The factor $N^3$ of the slice sum is absent. The energy $S_W/4$ still lies in
$[0,N^4/4800]$.

*Coupling.* For $K\in[1,2]$ the derivatives in $K$ of $\widehat Z$, $\widehat c_2$
and $\widehat\tau_1$ are at most $4\log N\cdot N^4/4800\le N^5/1200$, by
$|\widehat Z|\le1$ and (2).

## 3. The selection

Enumerate the cutoffs $n_*\le N_1<N_2<\dots$ At stage $j$ search the rational points
$K$ in the interior of the preceding closed interval, starting from $[1,2]$, until
the three integrals $\widehat Z,\widehat c_2,\widehat\tau_1$ at $m=0$, $N=N_j$ are
certified to be nonzero. The search ends. The two entire functions have isolated
zeros, the vacuum is positive, and the cubature below has arbitrarily small absolute
error. Let $\eta_N=2^{-h}$, $h\ge2$, be the largest such power below half the
least certified distance from zero. Take the closed interval about the point with radius
the smallest of half the distance to the old boundary, $2^{-j-2}$ and
$\eta_N\cdot1200/(2N^5)$. On it the three integrals exceed $\eta_N$ in modulus. The
intersection of the intervals is one computable $K_0$, and
$$
 \boxed{\ |\delta_N(0)|=\frac{|\widehat c_2\widehat\tau_1|}{\widehat Z^2}
      \ge\eta_N^2,\qquad \mathfrak m_N(0)=0,\qquad
      \beta_N=4\log N/K_0,\quad N\ge n_* .\ }                               \tag{3}
$$

*Cubature.* The original one encloses finitely many Haar integrals of the undivided
Pfaffian and of ordered two-row minors. The signs of the seams enter as fixed entries
$\pm1$ of the hopping matrices. The three facts used are $\|H\|\le13$, $H^2\ge\frac12$ on
the support, and continuity. The first holds for any unitary shifts. The second is a
statement on plaquettes, and a flat sign on each axis changes none. So the procedure
applies word for word, with the finitely many rational $\phi_x$ in place of the slice
sum.

## 4. A neighborhood of the mass

Put $n=6N^4$ and $M_N=2^{2n+2}(1+N^3)^2$ as in the calibrated note. An undivided
$2k$-row coefficient is at most $2^{n-k}$ times its row norms for complex
$|m|\le\frac12$. So $M_N$ bounds $\widehat Z$, the six readings and $\widehat\delta$
there. The readings are smaller than before. Cauchy's estimate gives, for
$r_N=\min(\frac14,\eta_N^2/(8M_N))$ and $|m|\le r_N$,
$$
 |\widehat Z(m)|\ge\tfrac12\eta_N,\qquad
 |\widehat\delta(m)|\ge\tfrac12\eta_N^2,\qquad
 \left|\frac{\partial_m\delta_N}{\delta_N}\right|
   \le\frac{8M_N}{\eta_N^2}+\frac{16M_N}{\eta_N} .                          \tag{4}
$$
All finite source coefficients are analytic there, since they share the denominator
$\widehat Z$. The physical interval is $[0,r_N]$. The numerator in (1) is identically
zero, so the finite losses in (3) and (4) multiply zero. On this family $m=0$ is an
exact zero of the prescription. We do not show that it is the only one.

## 5. Which clauses this serves

| Record | What it needed from the reading | Here |
|---|---|---|
| B08.1 | A gauge-invariant prescription with its domain and exact response | Ward (1)–(3). The response formulas are the quotient rule for a finite linear combination of the same undivided coefficients |
| B08.2.1 | One family, nonempty regular domains, a complex disk | (3), (4) |
| B08.2.2.1 | An absolute lower bound with its cutoff dependence | $\eta_N^2$ in (3), defined by a terminating computation |
| B08.2.2.2 | The bound applies where the tuning happens | At $m=0$ itself, by (1) and (3) |
| B08.3, B08.4 | An exact zero on one interacting family | (3) |

B08.5 uses the fitted trajectory and not this family. It is treated in transfer §5
and in [Codex's Ward note §4](overlap_ap_ward_dec25.md).

**Limits.** $n_*$ exists and is not computed, since $\rho_0$ and $\eta_0$ are not. For
a given $N$ the two limits in Ward (9) are finite sums over momenta. If they are certified
to be nonzero, that $N$ is admitted. So one can run over all even $N$ and keep those that
pass. All $N\ge n_*$ do, and $n_*$ need not be known. The thermal record starts at
$N=6$. No value of $\eta_N$ is computed here or there. Nothing is uniform in $N$.
The opposite-sign patches of the thermal packet use a spatial zero mode and are not
transferred. They are not used.

**Review.** A separate agent of the author's model family checked (2), the coupling
derivative, the radius in §3, (3), (4) and the table against the two source notes. It
found no error and asked for the normalization, the remark on $\ell$, the wording on the
zero and the admission rule, which are included above. A reading by another model family
is needed.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
