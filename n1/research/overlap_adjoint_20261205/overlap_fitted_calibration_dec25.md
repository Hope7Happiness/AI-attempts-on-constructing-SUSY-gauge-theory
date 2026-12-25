# Absolute Ward calibration on the fitted trajectory itself

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08.2.1, B08.2.2.1,
B08.2.2.2, B08.3–5, B09 and C16.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **cf9f9b5ba588d557e4eb1bdd909cfe9e25ecb4e6**.

The [question about B08](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/845#pullrequestreview-6507746606)
is substantive. The computable $K_0$ of
[calibration (3)–(4)](overlap_antiperiodic_calibration_dec25.md),
blob **fb547c74a060865e58a897a101757a0a025c9aff**,
does not give a bound on the fitted family. The sublevel
argument in [criterion §3](overlap_spin_criterion_dec25.md),
blob **5f2d0c083f1fe7b37c6dfaa36431b5ef55a1def2**,
gives existence thresholds but uses the unknown inverse-coupling map
in their definition. We give a terminating selection of the scales
using just the original finite integrals at rational bare couplings.
It includes the slope and both physical distances. It does not
compute the selected physical target.

## 1. One set of parameters

Use [common §1](overlap_antiperiodic_common_dec25.md),
blob **7b906167516995dad0b39bbe0d74309ae5ea4eb4**,
with [trajectory (3)–(9)](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
and [the four spin signs §1](overlap_ap_target_dec25.md),
blob **bc78596011fe33d7340b7e248b3e566f00433c40**.
Keep the periodic compact SU(2) links, trivial center, original collar,
single adjoint Majorana, half overlap, positive exponent and spin
antiperiodic on four axes. For $d=3^i$, depth $N$, put $n=n_N(i)=d/a_N$,
$a_N=(n_0 L^N)^{-1}$. Here $i\ge0$ and $N\ge1$ are integers as in trajectory §1.
Use the
same fitted bare $\beta=\beta_N-2\kappa$ and $m=0$ at both distances.

In [Ward (1)–(4), (9)–(10)](overlap_antiperiodic_ward_dec25.md),
blob **6ef50c5fd45efc5c925354a156d48a4df93dede7**,
take the two profiles of criterion §2,
$\varphi(y)=\max(0,\rho_0^2/16-|y-\rho_0e_4|^2)$
and $\varphi(y/d)$, at a fixed rational $\rho_0$ small enough there.
Take $n_0$ above the stated common threshold before varying the target.
Use the normalized nonnegative rational weights obtained by dividing
$a_N^4 f(a_N x)$ by their sum. Denote this sum by $s_f$ for the
unscaled test. The nearest axis site lies strictly inside the ball,
so $s_f>0$. In reverting to the unscaled test both the determinant
and numerator below acquire $s_f^2$, including their mass derivatives.
The mass quotient is unchanged. The gauge and wave readings are the
ones of common §1, including the prescribed change in the wave test.

Write $I$ for the open interval of $x_*=x+R_x t$, $0<t<1/8$,
in [target §2](overlap_division_target_dec24.md),
blob **6936a3f4221a396b3ca9ba879d862c113940fb99**.
Fix a rational $0<w\le |I|$ and a positive integer
$A\ge 3(x+\ell+|\kappa|+1)$, where $x_s=x+s\ell$ is the reference
line of trajectory §2. Only these rough bounds are needed. In fact
$c_N\le 3x_N/2$ there and $|\beta_N-c_N|\le r_N\le x_N$.
After the common delay, (3), (5) and (6) of trajectory give
$$
 \begin{gathered}
    0<\beta(x_*)<A(1+N),\\
   \frac{398}{399}|x_*'-x_*|
       \le|\beta(x_*')-\beta(x_*)|
       \le\frac{400}{399}|x_*'-x_*| .                              \tag{1}
 \end{gathered}
$$
The bare number increases strictly. For any union of bare intervals
of total length $l$ the inverse image in $I$ has length at most
$399l/398$. No evaluation of the fitted number at a sample target
is necessary.

## 2. Four integrals and their effective bounds

Use hats for the original undivided quantities with the common
$e^{6\beta n^4}$ removed from **each** integral. Thus
$\widehat\delta=\widehat c_1\widehat\tau_2-\widehat c_2\widehat\tau_1$
and $\widehat P=\widehat s_2\widehat\tau_1-\widehat s_1\widehat\tau_2$
are products and differences after independent integrations.
At mass zero consider the functions of $\beta$
$$
      \widehat Z,\quad \widehat c_2,\quad
                   \widehat\tau_1,\quad \partial_m\widehat P .       \tag{2}
$$
They are entire. For the last one differentiate all four factors
before setting $m=0$. The undivided zero-sector coefficients and
their derivatives are included by the polynomial rules of
[response](ward_mass_response.md),
blob **bfeb3590a2e32586bb552a71563ea9ea547b0acd**.
All four are nonidentically zero by Ward (4), (9), positivity of
the vacuum and $\widehat P(\beta,0)=0$. This uses the fixed-regulator
weak-coupling limit solely for nonidentity.

Write $p=6n^4$ for half the number of fermionic coordinates and put
$$
        M=2^{2p+2}(1+n^3)^2,\qquad E=n^4/4800 .
$$
For $\operatorname{Re}\beta\ge0$, $|m|\le1/2$, the exponential has
modulus at most one and its $\beta$ derivative costs at most $E$.
The original collar is retained. Use
[the energy and clover bounds](ward_mass_equal_action.md),
blob **c0af518171139f3aed0f5d6d8f74771d1cb5659e**.
The three extra current directions obey the same row bound by
unitarity of the spin matrices and the same six clover planes. The complementary Pfaffian of an
ordered $2k$-row coefficient costs at most $2^{p-k}$ times the product
of row norms, by [the calibrated domains](ward_mass_calibrated_domains.md),
blob **847d363ac6a1bc8c273dcc58bf1f90abe32a4275**.
Each of the three clover rows has norm at most one, each trace has
four terms in the stated spin basis and the four centered differences
have total absolute weight four. Thus the six readings are bounded
by $16\cdot2^{p-1}$ and the two differences of products by
$2(16\cdot2^{p-1})^2\le M$. This also bounds $\widehat Z$.
Differentiating a product in $\beta$ multiplies its absolute estimate
by $2E$. Cauchy at the mass origin with radius $1/2$ therefore gives
$$
             |\partial_\beta F|\le 4(1+E)M
           \quad\text{for each }F\text{ in (2) on }\beta\ge0 .      \tag{3}
$$

At any rational $\beta\ge0$ enclose (2) to any positive rational
absolute error by the cubature in the calibrated domains. In the
fourth entry use the coefficient of degree one in the finite
polynomials of $D+m(1-D)$, including the product rule.
In detail use the same continuous extension of $H(H^2)^{-1/2}$
on the support and the same uniform polynomial error. The entries
of $1-D$ use the same error. The derivative is a finite sum of
polynomial coefficients in these entries, hence the interval
enclosures converge under the same joint refinement. The signs
of the seams are fixed real constants. The new weights are
rational at both distances. For each requested precision dovetail
the polynomial degree, the dyadic mesh and the arithmetic precision.
Fix their order by increasing sum of the three indices, then
lexicographically. No quotient is evaluated inside a cubature box.

## 3. A terminating algorithm independent of the target

Enumerate $(i,N,\text{distance})$ by $r=1,2,\ldots$, in order of
$i+N=1,2,\ldots$, within each such diagonal in increasing $i$
from zero through $i+N-1$, then fixed distance before relative distance.
There are two entries even if $d=1$. Fix a positive integer $j$.
The same $j$ will serve the entire family. At entry $r$ do the following.

1. For $k=2,3,\ldots$ divide $[0,A(1+N)]$ into $2^k$ equal closed
   cells of length $\Delta=A(1+N)2^{-k}$. At each midpoint compute
   rational approximations to (2), with error at most $2^{-k}$ in
   each real and imaginary component.
2. For **each** function require the larger absolute component of
   its approximation to exceed
   $2\cdot2^{-k}+4(1+E)M\Delta/2$. If any function fails, mark the
   whole closed cell. For all points in any unmarked cell each
   modulus exceeds $2^{-k}$ by (3).
3. Stop on the first mesh on which the number of marked cells
   multiplied by $\Delta$ is at most
   $$
                      \frac{398}{399}w\,2^{-r-j}.
   $$
   Record $\eta_{r,j}=2^{-k}$ and the union of the marked cells.

Every search terminates. On a marked cell at least one of the four
functions has both absolute components at most
$3\cdot2^{-k}+4(1+E)M\Delta$ throughout. This tends to zero at
fixed $r$. Each function has finitely many zeros in the compact
bare interval, including its endpoints, by (2) and analyticity
across them. The measure of the union of these four sublevel sets
tends to zero. The marked cells overlap only on a null set.
All comparisons in the algorithm are rational and every failed
mesh uses a finite calculation. No zero location or unknown
physical response is an input.

By (1), discard a set of targets of length at most $w2^{-r-j}$
at entry $r$. Summing over the enumeration discards at most
$w2^{-j}\le |I|2^{-j}$. On the remainder, for every entry, writing
$\eta=\eta_{r,j}$,
$$
 \begin{aligned}
  &\widehat Z(\beta,0)\ge\eta,\qquad
    |\widehat c_2(\beta,0)|,\ |\widehat\tau_1(\beta,0)|,\
    |\partial_m\widehat P(\beta,0)|\ge\eta,\\
  &|\widehat\delta(\beta,0)|\ge\eta^2,\qquad
    |\delta(\beta,0)|\ge\eta^2,\qquad
    |\partial_m\mathfrak m(\beta,0)|\ge\eta/M .                       \tag{4}
 \end{aligned}
$$
Here $\widehat Z(\beta,0)\le1$, the normalized determinant is
$\widehat\delta/\widehat Z^2$, and the slope is
$\partial_m\widehat P/\widehat\delta$ by the exact zero of the
numerator. Each occurrence of $\beta$ in (4) is the actual coupling
in (1) at this $i,N$.

One may fix $j=1$ in advance and intersect the remainder with all
full-measure sets of common §1. It has positive measure. Alternatively
the union of the remainders over $j$ has full measure, since its
complement has relative measure at most $2^{-j}$ for every $j$.
Thus almost every target has one finite $j$ valid **simultaneously**
at all periods, depths and both distances. No nesting in $j$ is
required. This selection precedes the subsequences depending on
the target. It does not alter the trial maps, their thresholds or
the vacuum selection. For each $(i,N)$ one may use the smaller
of its two recorded $\eta$ throughout.

## 4. Domains of the original physical responses

At the fitted real $\beta$ put
$$
          r_m=\min\{1/4,\eta^2/(8M)\}.
$$
For $|m|\le r_m$ the Cauchy derivative bound on the quarter disk
is $4M$, whence
$$
 \begin{aligned}
  |\widehat Z|&\ge\eta/2,\qquad
  |\widehat\delta|\ge\eta^2/2,\qquad
  |\delta|\ge \eta^2/(2M^2),\\
  \left|\frac{\partial_m\delta}{\delta}\right|
     &\le 8M/\eta^2+16M/\eta .                                     \tag{5}
 \end{aligned}
$$
For example an arbitrary ordered $2k$-row coefficient of the
original normalized fermion integral with a bounded multiplier has
absolute bound
$$
   \frac{2^{p-k+1}}{\eta}\,\|\text{multiplier}\|_\infty
       \prod_{\substack{l=1,\ldots,2k\\\mathrm{rows}}}
           \|\text{row}_l\|_\infty .
$$
The row norm is the supremum of its Euclidean norm. For sums use
the sum of these bounds. For products take the separate integrations.
On the half-radius disk the $q$th mass derivative for fixed rows
costs at most the additional $q!(2/r_m)^q$. Coupling derivatives
of the undivided coefficients insert powers of the bounded energy.
For instance, at fixed $|m|\le r_m$ a displacement of $\beta$ of
modulus at most
$\min\{\beta/2,\eta^2/(8(1+E)M)\}$ preserves $\operatorname{Re}\beta>0$
and by §2 loses at most $\eta^2/4$ in either denominator in (5)
before normalization. This also supplies complex neighborhoods for
mixed responses. The original derivative rules of response apply,
with the differentiated multiplier, rows, compensators and contacts
where present. All orders of the exterior expansion are retained.
The estimates requiring ultraviolet uniformity on the critical
source family still come from common §2(S), at $m=0$.

The regular physical interval includes $0\le m\le r_m$.
Only $m=0$ is used for tuning. At that point Ward (4) gives
$\widehat P(\beta,0)=0$ exactly for every $\beta$. It is not
an identity in $m$. At each regulator the finite constants in
(4)–(5) therefore give $\mathfrak m/a_N=0$ before any limits.

## 5. The same bounds on the kinetic refit

Use [the charged slope (3)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
[inverse (1)–(4)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**,
[the refit (1)–(4)](overlap_charged_refit_dec25.md),
blob **9a0dc86784852ad5ebf35f0f10d4caac761ceb1d**,
[the conversion (4)–(5)](overlap_charged_calibration_dec25.md),
blob **1df30cdd9aeed946c100088a7a406fea8ea7ccda**,
and [the four-axis change §4](overlap_ap_ward_dec25.md),
blob **5545602909174af6e775806f92bcb4189b855a31**.
Choose a fixed closed $|u|\le R$ within the refit disk and its
local comparison disk. Here $m=b_N(\lambda(u))u$ in refit (1),
with $u$ in the physical units used there. Decrease $R$ once so
$|m|\le1/2$ and $\operatorname{Re}\beta_{\rm bare}(u)>0$.
Indeed $|b_N(\lambda)|\le a_0 L^{-99N/100}$ and the change in the
bare coupling is at most $(400/399)2K^2 R^2$ by the complex
trajectory (6) and refit (3), where $K$ is the constant there.
The lower bare band has a fixed positive floor after delay by
trajectory §2. The same choices work at fixed kinetic parameters
without refitting, taking also the local comparison disk for that case.

Write $H(u)=\mathfrak m(u)/a_N$ and $f(u)=\mu_0(u)/a_0$ as in
the conversion. For the charged direction $v$ of scalar §1,
$C_{N,0}v=c_{N,0}v$ and
$\|(C_{N,0})^{-1}\|\le(2 L^{-3})^N$ by inverse §1.
Consequently $b_N(0)/a_N=L^{-3N}c_{N,0}\ge2^{-N}$.
Since $m'(0)=b_N(0)$ and $\partial_\beta\widehat P(\beta,0)=0$,
$$
    |h_1|=|H'(0)|
     =\frac{b_N(0)}{a_N}
          \left|\frac{\partial_m\widehat P(\beta,0)}
                       {\widehat\delta(\beta,0)}\right|
       \ge 2^{-N}\eta/M .                                           \tag{6}
$$
This lower bound includes the slope of the **integrated** quotient.

On the $u$ disk of radius $R$ the shifted functions
$\widehat Z,\widehat\delta,\widehat P$ are bounded by $M$ by §2.
The exponential shift now depends on $u$ and cancels identically
in all normalized quantities. Choose
$$
 R_1=\min\{R/2,R\eta^2/(4M)\},\qquad
 R_2=\min\{R_1/2,\ 2^{-N}a_N\eta^3R_1^2/(8M^2)\}.
$$
On $|u|\le R_1$ the Taylor variation of the first two shifted
functions is at most $2MR_1/R\le\eta^2/2$. Their lower bounds
and that for the determinant in the first line of (5) apply,
and $|H|\le2M/(a_N\eta^2)$. On $|u|\le R_2$ one therefore has
$$
 |H(u)-h_1u|\le\frac{4M|u|^2}{a_N\eta^2R_1^2}
     \le \frac{2^{-N}\eta}{2M}|u|\le\tfrac12|h_1 u| .
$$
Refit (4) gives $1/2\le |f(u)/u|\le3/2$. With analytic values at
zero, the original physical comparison on the same neighborhood is
$$
  H(u)=2 f(u)\frac{H(u)/u}{2 f(u)/u},\qquad
   \frac{2^{-N}\eta}{6M}
       \le\left|\frac{H(u)/u}{2 f(u)/u}\right|
       \le\frac{3|h_1|}{2} .                                        \tag{7}
$$
This is the original half-overlap factor and the original signed
coefficient of the complete local logarithm. In particular none of
the higher-degree contractions of the local test is removed in (7).

## 6. Scope of the conjunction

For [the B08 refinement](../../milestones/B08_refinement_1_1.md),
blob **2384df47c50fca978b1f5a03385b9224c5fd1b9a**,
one can now take the fitted trajectory throughout.

| Requirement | On that trajectory |
|---|---|
| B08.1 and B08.2.1 | Ward (1)–(4), §§1–2 and (5) with the original complete physical responses |
| B08.2.2.1 | The terminating algorithm of §3 and (4) give an absolute lower bound, including the two independent integrations in the numerator of the determinant |
| B08.2.2.2 | The disk (5) contains the actual tuned mass for every pair $(i,N)$ at one target. Equations (6)–(7) cover also the kinetic refit |
| B08.3 and B08.4 | The exact-root alternative at zero, with $\beta_0=x_*$ and the prescribed wave. There is no divided nonzero residual to control |
| B08.5 | Use the local identification and critical source results of common §2 with (7). Both zeros hold before the limits on that same family |

This removes the need to join different coupling families in the
B08 prerequisite of B09. It leaves the independent requirements
of B09 in force. It uses the cited packet hypotheses for the
trajectory, local logarithm and critical sources. The scales need
not be uniform in $i,N$. There is no computed value of an interacting
cubature, no effective onset for the November estimates, no uniform
unscaled Ward slope and no estimate for tuning by an arbitrary
approximate zero. No criterion or grade is changed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
