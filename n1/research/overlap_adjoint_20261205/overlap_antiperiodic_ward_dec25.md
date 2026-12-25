# A local reading of the soft-mass condition with an antiperiodic axis

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, B09 and C16.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**.
Use [the Ward prescription](ward_mass_response.md),
blob **bfeb3590a2e32586bb552a71563ea9ea547b0acd**,
[the exact current identity](ward20_current_and_defect.md),
blob **b329e53892664337843c780a5750c964309e57af**,
[the compact residue](ward_mass_compact_residue.md),
blob **07ae48c4ee037b91b210932b6d5b2c05734268b9**,
[trajectory](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
[residue §4](overlap_charged_residue_dec25.md),
blob **b20784ba5ae0c2c7493fca72f976bfabae291ab4**, and
[the hierarchy note](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.

The operator has accepted spin that is antiperiodic on all four axes as the
finite-volume prescription of this route. The separated Ward reading of the
packets does not exist there: it sums the row $\gamma(F)\lambda$ over a whole
spatial slice, and that row changes sign across a spatial seam, so the sum
depends on where the slice is cut. We replace the slice sum by a fixed local
weight. The new reading is defined for every spin structure with at least one
antiperiodic axis. It satisfies the same exact identity, and at bare mass
zero it is zero wherever its determinant is not. We prove that the
determinant and the mass derivative are not identically zero in the coupling,
with a threshold **independent of the volume**. The application to the fitted
trajectory in §4 is conditional on the hierarchy note and its November inputs.

## 1. The reading

Let $\chi\in\{\pm1\}^4$ be seam signs, at least one of them $-1$. The torus
has equal physical sides $\ell$, spacing $a$ and even side $n=\ell/a$. Keep
the compact gauge weight, periodic links, trivial center and the rows
$$
 \chi_{\rm cl}=\gamma(F)\lambda,\qquad S_\mu=\gamma(F)\gamma_\mu\lambda,
 \qquad T_\mu=\sum_\nu\gamma_\nu F_{\mu\nu}\lambda ,
$$
with $F_{\mu\nu}$ and $\lambda$ paired in color. The probe is
$\chi_{\rm cl}(0)$, and $\ell_1(G)=\operatorname{tr}(CG)$,
$\ell_2(G)=\operatorname{tr}(C\gamma_4G)$ for the normalized
sink-then-probe matrix $G$. For $\rho>0$ put
$$
 K_\rho=\{y\in\mathbb R^4:\ |y-\rho e_4|\le\rho/4\} .
$$
Let $f\ge0$ be bounded with support in $K_\rho$, not zero on
$a\mathbb Z^4$. A single site is allowed. Assume $\rho\le\ell/4$ and
$a\le\rho/16$. Then the support, enlarged by three lattice steps, lies in one
fundamental domain and does not meet the three-step neighborhood of the
origin. Define for $i=1,2$
$$
\begin{aligned}
 c_i&=\sum_{x}a^4f(ax)\,\ell_i\big(G^{\chi_{\rm cl}}(x)\big),\\
 \sigma_i&=\sum_{x}a^4f(ax)\sum_{\mu=1}^4
   \tfrac12\ell_i\big(G^{J_\mu}(x+e_\mu)-G^{J_\mu}(x-e_\mu)\big),
\end{aligned}                                                      \tag{1}
$$
where $\sigma=s$ for $J=S$ and $\sigma=\tau$ for $J=T$. Here $x$ is the
integer lift with $|x_\mu|<n/2$, and $\lambda$ is continued with the seam
signs. Moving a seam between the probe and $K_\rho$ changes all six numbers
by one common sign. It changes none of the zeros below, nor $A$ or
$\mathfrak m$. The individual signs in (9) refer to this lift. The fit is
the original one,
$$
 s_i+A\tau_i+\mathfrak m\,c_i=0,\qquad
 \delta=c_1\tau_2-c_2\tau_1,\qquad P=s_2\tau_1-s_1\tau_2,\qquad
 \mathfrak m=P/\delta .                                             \tag{2}
$$
For a periodic space, $f=1$ on one time slice returns the original reading up
to a common constant factor, because the spatial differences then sum to zero.
That weight is not among the local ones used below.

**The exact identity.** Use (17)–(20) of the current note with the
parameter $\xi_x=f(ax)\xi_0$ on the lift, continued with the signs of
$\chi$. That note writes the parameter for the thermal seam only. For any
real seam signs both spinors in its link tangent (11) change sign together,
so $v$ is periodic, and the divergence (13) and the variation (14)–(18) are
unchanged. The link tangent is nonzero only on links that touch the support
of $f$, and the gluino shift only on that support. No link or gluino of the
probe is among them, so $Q_\xi O=0$ in (19). With the defect $B$ of (17)
there and $b_i$ the reading of $B-2m\chi_{\rm cl}$ with the weight $f$,
$$
 s_i+2m\,c_i+b_i=0,\qquad
 \mathfrak m=2m+\frac{b_1\tau_2-b_2\tau_1}{\delta}\quad(\delta\ne0). \tag{3}
$$
The four spatial and temporal currents all enter. None is dropped. The
defect contains the cubic term of (17). It comes from the integration by
parts in the links, not from the equation of motion (9) there.

**Bare mass zero.** The three facts used by the original prescription are
statements at one gauge field and one sink site.

* On an invertible field $D^{-1}-1$ is odd under $\mathrm{chir}$, the sinks
  are off the probe site, and $\chi_{\rm cl}$ is even while $S_\mu,T_\mu$
  are odd for **every** $\mu$. Hence $c_1=s_2=\tau_2=0$ site by site.
* On a singular field each chiral kernel is even-dimensional, by the
  quaternionic structure, which needs only real seam signs. The index is a
  multiple of four for the thermal signs by
  [the center note](nonabelian_center_index.md). For other signs join them
  by a flat $U(1)$ twist of the complexified adjoint field. It does not change
  the plaquettes of the hopping matrices, so the Wilson kernel keeps its gap
  along the path and the index is constant. A nonzero kernel has dimension at
  least four and every two-row cofactor vanishes.
* The vacuum is strictly positive by [measure §§1–5](measure_and_chiral.md).
  At identity links the momentum on an antiperiodic axis is
  $(2k+1)\pi/n$ with $n$ even, so its sine is not zero.

Therefore, for the full interacting measure at every $\beta>0$,
$$
 P(0)=0,\qquad \delta(0)=-c_2(0)\,\tau_1(0).                         \tag{4}
$$

## 2. The free kernels, uniformly in the volume

Write $X_{PQ}(x)$ for the color-traced covariance of two clovers in the
planes $P,Q$ in units $g^2$, as in the compact residue: the transform of
three times the Gram matrix of the clover curls divided by
$\sum_\mu4\sin^2(p_\mu/2)$, without the zero mode, plus $\delta_{PQ}n^{-4}$
from the constant commutator. Write $Y(x)$ and $W(x)$ for the vector part of
$D^{-1}$ and for the scalar part of $-(D^{-1}-1)^2$, on the momenta of
$\chi$. Put $y=ax\ne0$, $|y_\mu|\le\ell/2$, $\hat y=y/|y|$ and
$R_{\mu\nu}=\delta_{\mu\nu}-2\hat y_\mu\hat y_\nu$.

**Lemma.** With absolute constants,
$$
\begin{aligned}
 a^{-4}X_{\rho\sigma,\alpha\beta}(x)&=\frac{3}{\pi^2|y|^4}
      \big(R_{\rho\alpha}R_{\sigma\beta}-R_{\rho\beta}R_{\sigma\alpha}\big)
      +h^X+e^X,\\
 a^{-3}Y(x)&=\frac{\gamma\cdot\hat y}{\pi^2|y|^3}+h^Y+e^Y,\qquad
 a^{-2}W(x)=\frac1{\pi^2|y|^2}+h^W+e^W .
\end{aligned}                                                      \tag{5}
$$
Here $h^X,h^Y,h^W$ are smooth functions of $y$ that do not depend on $a$. On
$|y|\le\ell/2$ their derivatives of order $j\le2$ are at most $C\ell^{-4-j}$,
$C\ell^{-3-j}$ and $C\ell^{-2-j}$. The errors satisfy
$|e^X|\le Ca^2|y|^{-6}$, $|e^Y|\le Ca^2|y|^{-5}$ and
$|e^W|\le Ca^2|y|^{-4}$.

*Proof.* The three symbols are quotients of real analytic periodic functions.
The denominators are $\sum4\sin^2(p_\mu/2)$ and powers of $r+b-1$, where
$b=\sum(1-\cos p_\mu)$ and
$$
 r^2=(b-1)^2+\sum_\mu\sin^2p_\mu
    =1+2\sum_{\mu<\nu}(1-\cos p_\mu)(1-\cos p_\nu)\ge1 .
$$
So $r+b-1\ge b$ vanishes only at $p=0$. Taylor expansion there gives the
homogeneous symbols $3p^{-2}(\text{curl})(\text{curl})^T$, $-2i\gamma\cdot
p/p^2$ and $4/p^2$, of degrees $\kappa_0=0,-1,-2$. Let $\theta$ be
smooth, one near $p=0$ and supported inside the zone. The remainders $q$, the
symbol minus $\theta$ times the homogeneous one, are periodic, smooth away
from zero and satisfy $|\partial^jq|\le C_j|p|^{\kappa_0+2-j}$.

Let $\kappa>-4$ and $|\partial^jq|\le C_j|p|^{\kappa-j}$ for $j\le8$. Then
the sum $n^{-4}\sum q(p)e^{ip\cdot x}$ over the nonzero points of the mesh of
any $\chi$ is at most $C|x|^{-4-\kappa}$, for $\kappa\le2$ and
$|x_\mu|\le n/2$. Indeed split $q$ by a smooth dyadic partition in $|p|$. All
nonzero mesh points have $|p|\ge\pi/n$. On the shell $|p|\sim2^{-k}$ sum by
parts eight times in the coordinate with the largest $|x_\mu|$. The shift by
$2\pi/n$ multiplies the exponential by a number whose distance from one is at
least $4|x_\mu|/n$, and each finite difference gains $C2^k/n$. The shell
contributes at most $C2^{-(4+\kappa)k}\min\{1,(2^{-k}|x|)^{-8}\}$, and the
sum over $k$ converges to the claim. This bounds the remainders with
$\kappa=\kappa_0+2$. The other part, $1-\theta$ times the homogeneous symbol,
is summed over the infinite mesh $(2\pi/n)\mathbb Z^4+$ shift, as a
distribution in $x$ away from the periods. On the shells $|p|\sim2^k$,
$k\ge0$, the same summation by parts gives at most
$C2^{(4+\kappa_0-8)k}|x|^{-8}$. The sum over $k$ is at most $C|x|^{-8}$, which
is smaller than the errors in (5).

What is left is the continuum sum over the modes of the torus of side $\ell$.
It scales exactly with $\ell$. At $\ell=1$ subtract the displayed kernel on
$\mathbb R^4$. For $Y$ and $W$ the difference solves the homogeneous Dirac
and Laplace equations in $|y|<1$, and there is no zero mode. For $X$ it is
three times the curls of a function with constant Laplacian there, plus the
commutator constant. All are smooth on $|y|\le1/2$. The scale factors $\ell^{-4},\ell^{-3},\ell^{-2}$
give the bounds on $h$. The kernels on
$\mathbb R^4$ follow from $1/(4\pi^2|y|^2)$ for $p^{-2}$ by
differentiation. $\square$

## 3. Four constants

At fixed $n$ the limit $g\downarrow0$ of a two-clover reading divided by
$g^2$ is the contraction of $X$ with the central fermion kernel. The proof in
the compact residue uses the spin structure in one place, the nonzero
Pfaffian at the central orbits, which is §1. It allows any fixed sink site,
since its bound on two clovers holds for any two rows and its covariance is
evaluated at one pair of sites. Mass derivatives are included by residue §1. The sign of
$\operatorname{tr}(\Gamma\,P\,D^{-1}Q)$ is positive, by the thermal sign note.

Let $n=\gamma\cdot\hat y$ in this section, so $n^2=1$. Since
$\sum_\alpha R_{\mu\alpha}\gamma_\alpha=-n\gamma_\mu n$, the first kernel in
(5) replaces the probe bivector $Q$ by $nPn$. With the sum over the six
oriented planes,
$$
 \sum_PP^2=-6,\qquad \sum_PP\gamma_\mu P=0,\qquad
 \sum_{\nu\ne\mu}\gamma_\nu\gamma_\mu\gamma_\nu=-3\gamma_\mu,\qquad
 \sum_{\nu\ne\mu}\gamma_\nu\,n\gamma_\mu\gamma_\nu\,n
        =4\hat y_\mu n-\gamma_\mu .                                 \tag{6}
$$
Also $S_\mu=\gamma_\mu\chi_{\rm cl}-2T_\mu$ exactly. The leading sink matrices
are therefore
$$
\begin{array}{c|c|c}
 \text{row}&\text{massless, times }\pi^4|y|^7&
      \text{mass derivative, times }\pi^4|y|^6\\ \hline
 \chi_{\rm cl}&-18\,n&0\\
 T_\mu&-9\,\gamma_\mu n&3(4\hat y_\mu n-\gamma_\mu)\\
 S_\mu&-18\gamma_\mu n+18\gamma_\mu n=0&-6(4\hat y_\mu n-\gamma_\mu).
\end{array}                                                        \tag{7}
$$
Take the traces and the divergences, with $\partial_\mu(y_\mu|y|^{-8})
=-4|y|^{-8}$ and $\partial_\mu(4y_\mu\,\gamma\cdot y\,|y|^{-8}
-\gamma_\mu|y|^{-6})=-6\,\gamma\cdot y\,|y|^{-8}$. Write a hat for the
residue at one site in physical units: $a^{-7}$ for $c_2$ and for the
divergences of the mass derivatives, $a^{-8}$ for the divergences at mass
zero. Let
$$
  \varepsilon=(|y|/\ell)^2+a/|y| .
$$
By (5), and since a centered difference of an error costs one power of $a$,
$$
\boxed{\begin{aligned}
 \hat c_2&=-\frac{72\,y_4}{\pi^4|y|^8}+O(\varepsilon|y|^{-7}),&
 \hat\tau_1&=\frac{144}{\pi^4|y|^8}+O(\varepsilon|y|^{-8}),\\
 \hat s_2'&=\frac{144\,y_4}{\pi^4|y|^8}+O(\varepsilon|y|^{-7}),&
 \hat s_1&=O(\varepsilon|y|^{-8}),\qquad
 \hat\tau_2'=O(|y|^{-7}).
\end{aligned}}                                                     \tag{8}
$$
The constants are absolute. Here $s_2'$ is the derivative at zero of the
divergence. The relation $\hat s_2'=-2\hat c_2$ of the leading terms is the
free form of (3).

On $K_\rho$ one has $y_4\ge3\rho/4$ and $3\rho/4\le|y|\le5\rho/4$. So there
are absolute $\rho_0\le1/4$ and $\eta_0\le1/16$ with the following property.
If $\rho\le\rho_0\ell$ and $a\le\eta_0\rho$, then **for every side, every
$\chi$ and every admitted weight**
$$
 \lim_{g\downarrow0}g^{-2}c_2<0,\qquad
 \lim_{g\downarrow0}g^{-2}\tau_1>0,\qquad
 \lim_{g\downarrow0}g^{-4}\,\partial_mP\,\big|_{m=0}
      =\lim_{g\downarrow0}g^{-4}(s_2'\tau_1-s_1\tau_2')>0 .          \tag{9}
$$
Relative to their values with $\varepsilon=0$ the three limits stay between
$1/2$ and $2$. The slope $\partial_m\mathfrak m=\partial_mP/\delta$ of the
weak-coupling fit at $m=0$ is $2+O((\rho/\ell)^2)+O(a/\rho)$. All limits in $g$
are at a fixed finite regulator.

## 4. The interacting condition on the fitted trajectory

**At one regulator, without conditions.** Fix an even $n$, a spin structure
$\chi$ with an antiperiodic axis and an admitted weight with
$\rho\le\rho_0\ell$ and $a\le\eta_0\rho$. The undivided integrals $Zc_2$,
$Z\tau_1$ and the derivative of $Z^2P$ at $m=0$, without the common constant,
are entire in $\beta$. By (9) none is identically zero, and $Z(0)>0$. Hence
$\delta(0)\ne0$ and $\mathfrak m'(0)\ne0$ for all $\beta>0$ outside a set
without accumulation points in $(0,\infty)$. There $\mathfrak m(0)=0$ by (4).
This uses no estimate of the hierarchy.

**On the trajectory.** The rest of this section holds under the conditions of
the hierarchy note, including its November inputs. Fix $\rho=\rho_0$ in the unit of length of trajectory §1, where every side is
at least one, and one weight that is admitted at every cutoff, for example a smooth bump that
is positive on the interior of $K_{\rho_0}$. The lattices are nested, so it is
enough that the weight is not zero on the coarsest one. Take
$n_0\ge(\eta_0\rho_0)^{-1}$ when $n_0$ is chosen. The two constants come from
the free kernels only, so there is no circle. Then (9) holds at every depth
and period. More
generally take a countable family of weights, for example the weights
$f(y/3^i)$ at a distance proportional to the side.

The bare coefficient of trajectory (3)–(6) is a nonconstant analytic function of the displaced target. It has the same form
for $\chi=(-,-,-,-)$, by item 1 of the hierarchy note. So the zeros of each
of the three entire functions, composed with it, are isolated. Remove their countable union in the full-measure
selection of target §2, for all depths, periods and weights of the family and
for both characters. At the remaining targets, for the interacting measure,
$$
 c_1=s_2=\tau_2=0,\qquad \delta(0)=-c_2(0)\tau_1(0)\ne0,\qquad
 \mathfrak m(0)/a_N=0,\qquad \mathfrak m'(0)\ne0                    \tag{10}
$$
at every depth and period. This is trajectory (7), and (6) of the residue
note, for the reading (1). It supplies the item that the hierarchy note left
out: three renormalization conditions can now be stated for spin
antiperiodic on all four axes. The third is **replaced**, not transferred.
Trajectory (1) reads a slice sum at distance $1/3$, and (10) reads a local
weight at a distance $\rho_0\le1/4$.

The selected root $m=0$ does not depend on the weight. For thermal spin the
original slice reading vanishes at the same bare mass on the common set of
targets. Only this root is shown to be common.

## 5. What this does not give

* No lower bound for the interacting $\delta(0)$ or $\mathfrak m'(0)$, and no
  sign. Only (8) and (9) are uniform in the volume, and they are taken at
  weak coupling first.
* The root $m=0$ of $\mathfrak m$ is not shown to be the only one. Away from
  $m=0$ the readings with different weights may differ.
* $\rho_0$ and $\eta_0$ exist and are not computed. The good targets have full
  measure. No particular $x_*$ is certified.
* No completion of a gate by itself. The comparison of $\mathfrak m$ with the
  coefficient of the renormalized local action, in
  [the calibration note](overlap_charged_calibration_dec25.md), also uses the
  charged notes, which were not transferred to $\chi=(-,-,-,-)$. The
  hierarchy note's conditions and its November inputs are unchanged.
* Nothing about unsmeared currents in the continuum. The rows in (1) are the
  original bare ones at finite cutoff.

## 6. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_ward_dec25.py

The [checker](check_overlap_antiperiodic_ward_dec25.py) does the following.

* It verifies (6), (7) and the four constants of (8), with the divergences
  differentiated term by term, at integer vectors. All numbers are small
  Gaussian integers, so this part is exact.
* It evaluates the free readings on finite tori for three spin structures at
  $\rho/\ell=1/4$. At $\rho=12a$ the ratios to (8) still differ from one
  by up to 61 percent. Extrapolation in $(a/\rho)^2$ from $\rho=12a$ and
  $16a$ gives ratios between $0.90$ and $1.07$, $|s_1/\tau_1|<0.002$ and a
  slope within $0.02$ of two. The remaining difference is the
  $(\rho/\ell)^2$ term. Only $\rho=16a$ lies in the range $a\le\rho/16$ of §1.
* It compares the overlap at identity links with the free symbol and the
  clover on commuting links with its four plaquettes. On random links with
  five spin structures it tests the zeros behind (4) and invariance under
  site rotations. These links are not in the support of the gauge weight.

It does not test (3), the index statement for general $\chi$, the error bounds
in (5), or the interacting nonvanishing in (10). Of 25 deliberate errors in the
code it rejects 24. The other one drops the constant $\delta_{PQ}n^{-4}$,
which is too small here to be seen.

## 7. Review

A separate Claude agent, of the same model family as the author, read this
note and the first version of the checker adversarially. It re-derived (6)–(8)
with its own code, tested the algebra behind (3) on random links, and found
no error in the results. It found that (3) was cited to the wrong equation of the
current note, that the introduction claimed every spin structure, that the
conditions of (10) were not stated there, and that the torus test accepted
wrong constants in (8). All are repaired here, and the checker now rejects such
constants. The step to (3) and these repairs were checked by the author at the
source. This is not external refereeing. A reading by another model family is needed.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
