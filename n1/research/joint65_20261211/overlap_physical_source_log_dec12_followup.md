# Full physical source logarithm after conditional overlap integration

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
task overlap-adjoint-20261205, route adjoint_overlap, C14/C15/C18 supplier.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/overlap_supplier. Date: 12 December 2026.
Input main: **b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4**.
These new statements extend the reviewed physical conditional-copy bound
in PR 511. They do not complete a massless gate.

## 1. Original physical law and source budget

Keep the original adjoint half-overlap, gauge collar, twelve fine Majorana
coordinates per site, and temporal antiperiodic seam. Use exactly the thermal
family and coupling regime of [the whole-coarse theorem, section 5](whole_coarse_haar_covariance_20261212.md):
$N=32\cdot3^j$ with $j\ge1$, $V=81V_c$, $\beta\ge960^2$, and
$\beta/\log N$ in a fixed compact positive interval, at sufficiently large
cutoff for the input pressure bound. The source estimates require
$0<m\le1$. The existing input notation is

$$
 D_m=m+(1-m)D,\qquad
 M_{\rm phys}=\frac{3072}{\beta}
 \left(C+11000+\frac{6\log\beta}{V_c}\right),\qquad
 S=(1+256/m)^4.                                                    \tag{1}
$$

The constant in $M_{\rm phys}$ is the input's pressure constant. In source
matrices below, $C$ is the original unitary charge matrix. These two
existing uses belong to their respective source formulas.

Integrate **all** retained Berezin variables in the original normalized UV20
identity before reading the physical source polynomial. Its zero-source
density is the original positive Pfaffian $p(D_m)$ times the original gauge
weight, divided by the original unsquared physical partition $Z_m$.
The actual coarse links and original fine Haar frames are the outer
conditional variables. In $\mathbb E_{\rm hard}$, fix both; the independent
hard copies share both. Their complete original outer marginal is denoted
by $\mathbb E_{\rm coarse,frames}$. No bound on a worst conditional fiber
is assumed.

Let $F_i$ be complete original fine-source rows, fixed in the chosen frame,
or obtained from fixed physical rows by the shared original fine-frame
rotations. The input's deterministic sitewise row norm envelopes are
unchanged by these rotations. General hard-link-dependent current rows
require an additional estimate and are not included by renaming them.

Use the complete finite ordered Grassmann source list $\eta_i$, positive
weights $h_i$, and the existing absolute coefficient norm
$\|\cdot\|_h$: sum all absolute coefficients multiplied by the products of
their tag weights. This norm is submultiplicative. Zero weights are included
by continuity, giving the corresponding seminorm. With the source-quadratic
notation of PR 458, the **physical** fine-source quadratic is

$$
 A_U=\sum_{i<j}\eta_i\eta_j
           F_iD_m(U)^{-1}C^{-1}F_j^T.                              \tag{2}
$$

Equation (2) is read after the full retained integral. It is not the
joint lifted quadratic with bound 159. Every original fine linear source
row in this stated fixed-row family can be included in the list, and no
source degree is removed. Assume

$$
                  m^{-1/2}\sum_i h_i\|F_i\|\le\frac12.              \tag{3}
$$

The full circle bound $\|D_m^{-1}\|\le1/m$ and unordered-pair sum give

$$
 \|A_U\|_h\le\frac1{2m}\left(\sum_i h_i\|F_i\|\right)^2\le\frac18,
 \qquad
 \|A_U-\mathbb E_{\rm hard}A_U\|_h\le\frac14.                       \tag{4}
$$

## 2. Every conditional source interaction

The complete finite nilpotent logarithm obeys

$$
\begin{split}
 &\mathbb E_{\rm coarse,frames}
 \left\|\log\mathbb E_{\rm hard}e^{A_U}
                    -\mathbb E_{\rm hard}A_U\right\|_h\\
 &\quad\le
 \min\left\{
  \frac{12288}{85m^4}(1-m)^2S^2M_{\rm phys},
  \frac{48}{85m^2}\right\}
                 \left(\sum_i h_i\|F_i\|\right)^4.                \tag{5}
\end{split}
$$

The expectation outside the norm is essential: the input controls an
averaged conditional copy difference. Every generated conditional source
degree remains in the logarithm in (5).

The exact independent-copy identity and the physical input bound imply

$$
\begin{split}
 &\mathbb E_{\rm coarse,frames}\operatorname{Var}_{\rm hard}
                 (F_iD_m^{-1}C^{-1}F_j^T)\\
 &\quad\le\frac{1024}{m^4}(1-m)^2S^2M_{\rm phys}
                         \|F_i\|^2\|F_j\|^2.                    \tag{6}
\end{split}
$$

Variance in (6) is the expectation of the squared absolute value after
subtracting the conditional mean. It is one-half the expected squared
difference of two independent copies. Apply the scalar $L^2$ triangle
inequality in the **joint** original outer/inner probability, then sum all
unordered pairs. The result is

$$
\begin{split}
 &\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}
          \|A_U-\mathbb E_{\rm hard}A_U\|_h^2\\
 &\quad\le\frac{256}{m^4}(1-m)^2S^2M_{\rm phys}
                        \left(\sum_i h_i\|F_i\|\right)^4.          \tag{7}
\end{split}
$$

The independent bound on this same second moment is
$m^{-2}(\sum_i h_i\|F_i\|)^4$, from (4). At each fiber the centered norm is
at most $1/4$. The exact scalar inequalities used in PR 458 are

$$
 e^x-1-x\le\frac6{11}x^2\quad(0\le x\le1/4),\qquad
 \frac6{11}\frac1{16}=\frac3{88},\qquad
 (1-3/88)^{-1}=\frac{88}{85}.                                    \tag{8}
$$

Even Grassmann elements commute. The full conditional exponential therefore
factors as the exponential of its conditional quadratic mean times the
expectation of its centered exponential. The centered linear term has
zero expectation. The latter factor differs from one by norm at most
$(6/11)\mathbb E_{\rm hard}\|A_U-\mathbb E_{\rm hard}A_U\|_h^2$,
and at most $3/88$. Its full finite logarithm costs at most $88/85$.
The resulting multiplier is $48/85$. Integrate this fiberwise inequality
over the original outer marginal and use (7). This proves (5), since
$256\cdot48/85=12288/85$.

## 3. The full physical logarithm retains the outer mixture

The original fully normalized generating polynomial is
$\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}e^{A_U}$. Keeping the
complete outer exponential of the conditional mean gives

$$
\begin{split}
 &\left\|
 \log\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}e^{A_U}
 -\log\mathbb E_{\rm coarse,frames}
                      e^{\mathbb E_{\rm hard}A_U}\right\|_h\\
 &\quad\le
 \min\left\{
 \frac{2048}{11m^4}(1-m)^2S^2M_{\rm phys},
 \frac8{11m^2}\right\}
                   \left(\sum_i h_i\|F_i\|\right)^4.               \tag{9}
\end{split}
$$

For proof, multiply the centered exponential remainder in (8) by
$e^{\mathbb E_{\rm hard}A_U}$, whose norm is at most $e^{1/8}\le8/7$.
Both complete outer mixtures in (9) are within $1/7$ of one. Their joining
segment stays there and has inverse norm at most $7/6$. Integrating that
inverse times the polynomial difference gives exactly their finite
logarithm difference. The multiplier on the joint second moment in (7) is

$$
                        \frac6{11}\frac87\frac76=\frac8{11}.
$$

This proves (9). Its second logarithm retains every fluctuation of the
actual coarse and frame conditional means. It is not replaced by an
unconditional quadratic mean. All mixed terms and Gaussian contacts were
integrated by the full normalized UV20 identity before this comparison.
Equation (9) was derived independently also by the analytic reviewer
/root/credit_audit. The root agent separately checked this jointly supplied
corollary, including the physical marginal, mixture ordering and constants.

## 4. All three four-source pairings

For four original rows, the degree-four coefficient of the complete
conditional source logarithm is

$$
\begin{split}
 &\operatorname{Cov}_{\rm hard}
 (F_1D_m^{-1}C^{-1}F_2^T,F_3D_m^{-1}C^{-1}F_4^T)\\
 &-\operatorname{Cov}_{\rm hard}
 (F_1D_m^{-1}C^{-1}F_3^T,F_2D_m^{-1}C^{-1}F_4^T)\\
 &+\operatorname{Cov}_{\rm hard}
 (F_1D_m^{-1}C^{-1}F_4^T,F_2D_m^{-1}C^{-1}F_3^T).                 \tag{10}
\end{split}
$$

Here covariance is $\mathbb E(XY)-\mathbb E(X)\mathbb E(Y)$, without
complex conjugation. Its absolute value is bounded by the Hermitian
variances of (6). Cauchy--Schwarz, first in the hard fiber and then in the
outer marginal, bounds the expected absolute value of (10) by

$$
           \frac{3072}{m^4}(1-m)^2S^2M_{\rm phys}
                                \prod_{i=1}^4\|F_i\|.              \tag{11}
$$

The three signs in (10) come from the complete four-row Pfaffian and the
quadratic-mean exponential. For the connected expectation of the two
**composite bilinears** with row pairs $(1,2)$ and $(3,4)$, the exact
formula instead is

$$
\begin{split}
 &\operatorname{Cov}_{\rm hard}
 (F_1D_m^{-1}C^{-1}F_2^T,F_3D_m^{-1}C^{-1}F_4^T)\\
 &-\mathbb E_{\rm hard}
 [(F_1D_m^{-1}C^{-1}F_3^T)(F_2D_m^{-1}C^{-1}F_4^T)]\\
 &+\mathbb E_{\rm hard}
 [(F_1D_m^{-1}C^{-1}F_4^T)(F_2D_m^{-1}C^{-1}F_3^T)].              \tag{12}
\end{split}
$$

Only the direct pairing is subtracted in that composite definition.
The two Wick exchange terms in (12) remain even when every two-source
coefficient is constant in the hard variables. The copy variance alone
is not the full connected composite expectation.

## 5. Explicit positive-mass rates and the remaining endpoint

If $V_c\ge\log\beta$, use $S^2\le(257/m)^8$ in (5). Throughout the entire
source domain (3), its right side is at most

$$
       \frac{2359296\,257^8(C+11006)}{85\beta m^{10}}(1-m)^2.       \tag{13}
$$

For $m\ge\beta^{-1/20}$ this is bounded by
$2359296\cdot257^8(C+11006)(1-m)^2/(85\sqrt\beta)$.
Every source degree is controlled simultaneously in the explicitly
shrinking budget (3). Equation (9) has the corresponding bound

$$
       \frac{393216\,257^8(C+11006)}{11\beta m^{10}}(1-m)^2.        \tag{14}
$$

For a fixed complete list of $2k$ rows, $k\ge2$, choose
$h_i=\sqrt m/(4k\|F_i\|)$ in (5); a zero-norm row gives zero by
multilinearity. This choice is an estimate on the original coefficient,
not a change of the physical source normalization. Dividing (5) by the
weight product bounds the expected absolute value of the complete
$2k$-tag logarithm coefficient by

$$
  \frac{768(4k)^{2k}}{85m^{k+2}}
    (1-m)^2S^2M_{\rm phys}\prod_{i=1}^{2k}\|F_i\|.                 \tag{15}
$$

For $V_c\ge\log\beta$ and $m\ge\beta^{-1/(2(k+10))}$, this is at most

$$
 \frac{2359296(4k)^{2k}257^8(C+11006)}{85\sqrt\beta}
                   (1-m)^2\prod_{i=1}^{2k}\|F_i\|.                \tag{16}
$$

The sharper four-row bound (11) uses the original PR 511 mass window
$m\ge\beta^{-1/24}$. Every statement retains strictly positive mass.
The inverse-mass costs and shrinking source radii do not give the prescribed
massless physical hierarchy. Full mass-zero source integrability, general
current-row budgets, calibrated coarse/frame mean fluctuations, the next
interaction/complement norm, and arbitrary-depth admission remain open.
No score or acceptance criterion changes.

## 6. Inputs and exact finite verification

Every input below is pinned to the stated main revision.

| Source | Git blob | Used content |
|---|---|---|
| [Whole-coarse Haar covariance](whole_coarse_haar_covariance_20261212.md) | 811434d856895a272c14a55992e59a220797a380 | Physical normalization, shared frames, equations (19)--(23) |
| [Flat-fiber exterior argument](overlap_flat_fiber_finite_beta_20261212.md) | a73d799a67e3dff80dea8e0c7196de57dd0de10a | Complete even exterior logarithm and exact constants |
| [UV20 blocking](../overlap_adjoint_20261205/uv20_exact_blocking.md) | f1c9be16f985bef85869c7c86f04981537aa3ca4 | Full retained integration and physical source identity |
| [Spectral mass](../overlap_adjoint_20261205/spectral_mass.md) | a810a09999f758d7e4cd4db668409fff03e6bf27 | Half-overlap circle and positive-mass inverse |
| [Gauge weight](../overlap_adjoint_20261205/gauge_weight.md) | b48862a87ad76d1e70707bb647f582671a73238f | Original gauge support |

Run the adjacent exact checker:

~~~sh
python -I -B n1/research/joint65_20261211/check_overlap_physical_source_log_dec12_followup.py
~~~

It verifies complete rational even exterior polynomials, nested probability
mixtures, conditional-log ordering, all three four-row pairings, the
composite connected formula, and the displayed constants. Finite Gaussian
fixtures test this algebra; they do not integrate the interacting Haar law.
The analytic uniformity follows from the physical copy input and the proof
above. A distinct internal AI analytic review is required before acceptance.
