# Independent reading of the local mass test and its derivative

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Cross-family internal AI reading of Claude Opus 5.6,
[Ward §§1–4](overlap_antiperiodic_ward_dec25.md)
and [transfer §5](overlap_antiperiodic_transfer_dec25.md)
at **9b72af1a1ed5d32b17979a72bc2e566fa7ef23d9**.
Use [the prescription](overlap_ap_target_dec25.md)
at **7f1f947e8f4d6a5d758ccfaf3391c51ebe57306e**.
The separated weight is the local weight of Ward (1).
This decision concerns the replacement test, including
the response at $m=0$ on the fitted sequence.

## 1. Signs of the original insertion

Use [current (11)–(20)](ward20_current_and_defect.md),
blob **b329e53892664337843c780a5750c964309e57af**.
The two endpoint spinors in a translated link
variation acquire the same sign, so the variation
of a link is periodic. Summation by parts of its
Ward identity on any one axis has unit seam multiplier
$\chi_\mu^2$. With $\xi_x=f(ax)\xi_0$ on the stated
lift, all link variations touching the probe and
the variation at the probe site vanish. In fact
$3\rho/4\ge12a$ and $5\rho/4+3a<\ell/2$.
Thus the right side of current (19) has just the
defect part, and the left side gives the four
centered differences of the entire products. With
the same two spin traces and $b_i$ the reading of
$B-2m\chi_{\rm cl}$,
$$
 \begin{aligned}
  s_i&=-2m c_i-b_i,\\
  s_2\tau_1-s_1\tau_2
    &=2m(c_1\tau_2-c_2\tau_1)+b_1\tau_2-b_2\tau_1 .
 \end{aligned}
$$
In particular the term with $XD_m$ in current (17)
retains coefficient $-g^2/4$. Moving a cut across
the entire lifted sink multiplies each reading by
a common sign. If a new cut crosses the support,
transform the spinor weight point by point.

For a real seam replace the time lift in
[response](ward_mass_response.md) by the indicated
spin lift. At $m=0$ on invertible fields the
offsite covariance uses $D^{-1}-1$, odd under
chirality. The identity part is absent even at
each shifted sink. The two-row coefficients
on a singular field are zero. Indeed every
unitary scalar flat twist keeps the Wilson
plaquette commutators and gap bound, hence
the index. Quaternionic multiplicity is used
only at real endpoints, where the index is
divisible by four and a nonempty kernel has
at least four complex slots. Thus $c_1=s_2=\tau_2=0$.
For a derivative do not discard those fields.
Differentiate the unreduced two-row cofactors.

## 2. Checking the kernel remainder

For the [compact residue §1](ward_mass_compact_residue.md),
blob **07ae48c4ee037b91b210932b6d5b2c05734268b9**,
one needs the Pfaffian and the differentiated
cofactors at the central orbits. All sixteen
have trivial adjoint holonomy. Any one negative
spin sign removes the free zero on an even side.
The fixed-side bound $C_n S_W$ on the absolute
product of two clovers is unchanged with spatial
separation. On the compact support the undivided
cofactors and their first mass derivatives are
continuous, by the finite polynomial and the
Wilson gap. Thus the central replacement with
fixed $n$ is valid by the argument of
[residue §1](overlap_charged_residue_dec25.md).
No uniform small-$g$ expansion on growing tori
is used.

For the positive exponent the ordered contraction
is $-D_m^{-1} C^{-1}$. The transposed probe
bivector $Q$ satisfies $Q^TC=-CQ$. After taking
the indicated spin trace, moving $C$ cyclically
therefore leaves the positive sign in front
of the product of the sink, $D_m^{-1}$ and $Q$.
At the central orbits put $K=D^{-1}-1$ as in residue.
Then
$$
  (D_m^{-1})'\big|_{m=0}=-K-K^2,\qquad
  -K^2=\frac{\sum_{\mu\ \mathrm{axes}}\sin^2 p_\mu}{(r+b-1)^2}\,1.
$$
Only the second term enters $s_2',\tau_2'$.
The clover curl Gram symbol has its constant
commutator added in position space. Its
degree-zero principal symbol is three times
the two-form curl Gram symbol divided by $|p|^2$.
The vector and scalar principal symbols are
$-2\mathrm i\gamma\cdot p/|p|^2$ and $4/|p|^2$.
In particular the scalar derivative uses the
square of the half-normalization factor.

Here is an independent error check for Ward (5).
Subtract the principal symbol with a cutoff
equal to one in a neighborhood of zero. The
clover symbol uses midpoint curls with cosine
factors on both edges of its plane. The two
half-angle factors in a repeated coordinate
ensure periodicity of the Gram product. Expanding
the sines, cosines and $r^2-1$ shows that the
three remainders at radius $h\le1$ cost
$C_j h^{\kappa-j}$ at derivative order $j\le8$,
with $\kappa=2,1,0$ respectively. This follows
also after differentiating the inverses, since
$r+b-1\ge b$ and its Taylor part starts at order
two. Use a smooth dyadic shell. A shift by
$2\pi/n$ preserves every mesh, and in a largest
displacement coordinate changes the phase by a
factor whose distance from one is at least
$2|x|/n$. For $h\ge\pi/n$ there are at most
$C(nh)^4$ shifted samples on each shell and
its eight translates. Use the direct estimate
for $h|x|\le1$ and eight differences otherwise.
The two geometric sums are
$$
 \sum_{\substack{h\le 1/|x|\\\mathrm{dyadic\ shells}}}h^{4+\kappa}
 +|x|^{-8}
 \sum_{\substack{1/|x|<h\le1\\\mathrm{dyadic\ shells}}}h^{\kappa-4}
        \le C |x|^{-4-\kappa}.
$$
A last shell meeting the lowest sample may be
enlarged by a factor two. There is no zero
sample in the spin sums. Omit the gauge zero
sample before applying these estimates.
The homogeneous extension to the infinite
mesh uses the same second sum above one
with $\kappa$ replaced by $\kappa-2$.
It converges off the periods. The difference
of the continuum Green function and its
Euclidean singularity solves the homogeneous
equation on a ball of radius $\ell$ for
the shifted spin mesh. For the periodic gauge
Laplacian the right hand side is constant.
Interior smoothness at unit period and scaling
bound all derivatives needed in Ward (5).
In particular the extra commutator term scales
as $\ell^{-4}$.

## 3. Four traces before taking the weight

Use $n=\gamma\cdot\hat y$ just in this calculation,
as in Ward §3. The two-form action of the reflection
matrix in Ward (5) on the probe is $P\mapsto n P n$.
To check the sign, each vector has action
$\gamma_\mu\mapsto-n\gamma_\mu n$. There are
two minus signs on the probe and $n^2=1$.
For $\chi_{\rm cl}$ the two contractions with
the common factor $3$ are
$$
 3\sum_{P\ \mathrm{planes}}P n n P n=-18n,\qquad
 3\sum_{P\ \mathrm{planes}}P n P n=0.
$$
The second sum cancels between three planes
containing a chosen component and three omitting it.
For $T_\mu$ they are
$$
 \begin{aligned}
 3\sum_{\substack{\nu\ne\mu\\\mathrm{axes}}}
     \gamma_\nu n n\gamma_\mu\gamma_\nu n
       &=-9\gamma_\mu n,\\
 3\sum_{\substack{\nu\ne\mu\\\mathrm{axes}}}
     \gamma_\nu n\gamma_\mu\gamma_\nu n
       &=3(4\hat y_\mu n-\gamma_\mu).
 \end{aligned}
$$
For the second line include the missing axis
first. The scalar part of $n\gamma_\mu$ contributes
$4\hat y_\mu$ and the bivector part cancels.
Remove the $\nu=\mu$ term after multiplication
by $n$. Now $S_\mu=\gamma_\mu\chi_{\rm cl}-2T_\mu$
gives zero and $-6(4\hat y_\mu n-\gamma_\mu)$.
The summed divergence of $y_\mu |y|^{-8}$
is $(4-8)|y|^{-8}$. That of
$4y_\mu\gamma\cdot y\,|y|^{-8}-\gamma_\mu|y|^{-6}$
is $[4(4+1-8)+6]\gamma\cdot y\,|y|^{-8}$.
The four leading traces, in the physical units
of Ward (8), are consequently
$$
 \pi^4 |y|^8
   (\hat c_2,\hat\tau_1,\hat s_2',\hat\tau_2')_{\rm leading}
                 =(-72 y_4,144,144 y_4,-72 y_4).
$$
For the smooth principal and image terms take
a difference **of the product** by the first
derivative formula with a second derivative
remainder. For the lattice error use twice the
value bound divided by $2a$. On the enlarged
support all radii are between fixed positive
multiples of $\rho$. Relative to the nonzero
leading scales the errors are bounded by
$C((\rho/\ell)^2+a/\rho)$, also for $\hat s_1$
using the $\hat\tau_1$ scale. Since $y_4\ge3\rho/4$,
nonnegative weights give the same relative
bounds after summation. In particular the product
$s_1\tau_2'$ cannot cancel the leading $s_2'\tau_1$
at the stated small ratios. This proves the signs
of (9) with fixed-side weak coupling taken first.

## 4. Consequence on the fitted mass line

The three entire functions after removing the
common gauge exponential are those of Ward §4.
The derivative of $Z^2P$ at zero is $Z^2\partial_m P$
since $P(\beta,0)=0$. Their nonidentity follows
from §3. The real displacement derivative bound
of trajectory (5)–(6) ensures a nonconstant
analytic $\beta_{\rm bare}$ at every depth.
Preimages of the isolated zeros are countable.
Remove their union for the two specified distances
and all the depths and periods in the full-measure
selection of target §2. Take the lower bound on
$n_0$ into the constant of [first boxes §1](overlap_division_small_dec24.md)
before the displacement is varied. This checks
the quantifiers in Ward (10).

For [scalar (4)–(5)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
the sixteen momenta of transfer (2) are allowed
since $n_s(i)/n_0$ is odd. In the average the
two legs occur with both orders and the set is
reflection invariant. The normalized plane-wave
factor $n_s(i)^{-4}$ still cancels the number
of translates. The short error uses
$|p|=2\pi/n_0$ by its first moment and the
long error retains $e^{-A m_L}$. Neither the
signed tangent nor the fourth-degree contraction
in scalar (5) is changed. At a refit the derivative
of $P$ in the coupling direction is exactly zero
at zero mass. Thus for the same tangent $b_N$
of scalar (3),
$$
 \left.\frac{d}{du}\frac{\mathfrak m}{a_N}\right|_{u=0}
       =\frac{b_N}{a_N}\frac{\partial_mP(0)}{-c_2(0)\tau_1(0)}\ne0 .
$$
The local disk argument of
[calibration (4)–(5)](overlap_charged_calibration_dec25.md),
blob **1df30cdd9aeed946c100088a7a406fea8ea7ccda**,
therefore applies with the new weight under the
same charged estimates. Its radius may depend
on the regulator.

**Decision.** I accept Ward §§1–4 and the change
of test and response in transfer §5 at these pins.
This establishes the replacement calibration in
the stated sense. It gives neither a lower bound
on the interacting derivative uniform in the
cutoffs nor identity of the two prescriptions
away from their common root. No map decision,
external refereeing or formal verification.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
