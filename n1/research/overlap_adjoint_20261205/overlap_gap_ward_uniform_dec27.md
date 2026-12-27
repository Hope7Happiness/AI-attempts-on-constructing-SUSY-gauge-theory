# A common mass threshold for the direct integral

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap, after D08, D09 and F05,
for the E15.2 and E16.2 calculation in this directory.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **fd51be19139e4eccc88401304d7f292a406dc87c**.
The first missing estimate is uniform suppression of a shrinking
aperture of **boosted** vacuum momenta in different sectors.

Use [Nonvanishing (1), (11)](../mass_gap_20261227/gap_nonvanishing_dec27.md)
**db9b5c803b8e8a260c570a14ef044d43b34a7564** with all its hypotheses.
Keep the selected massless adjoint Majorana half-overlap, periodic
SU(2) gauge links, four antiperiodic spin axes, zero angle, trivial
imposed center, all undivided coefficients and the original vacuum.
Take the cutoff limit at fixed physical period before the selected
period limit. Keep the almost-every-coupling and zero-energy
selections and the cited November estimates, in particular
[Lemma 125.5](https://github.com/yang-mills-group/OpenAI-informal-20261115/blob/6ca21d98b4022263fd7f2a3de5b5913b8495ee02/continuum-yang-mills-theory.pdf),
pp. 1020–1022, PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
as extended in the adjoint energy estimates below.

* [Operators (5)–(9)](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Sectors (4), Theorems 3–4](overlap_schedule_sectors_dec26.md)
  **6796a9758621aeedf3eb7ae0f3dc992f681d19de**.
* [Energy norm (5), (6), (20) and §6](overlap_schedule_expansion_operators_dec27.md)
  **f372b94642123f4cdaf66743b9c0386515359e29**.
* [Descent (1)–(9), §§3–5](../mass_gap_20261227/gap_separated_descent_dec27.md)
  **a046b43518cbd0b8e5e67475ab84aad0e2a076db**.
* [Curl (1)–(20)](../mass_gap_20261227/gap_curl_locality_dec27.md)
  **245ece04edc5cc37323482d22c8e54d2e7b28239**.
* [Sector (2)–(9)](../mass_gap_20261227/gap_sector_dec27.md)
  **83446d92ef8b538238f644477c7d1870041ae275**.

**Theorem.** In one selected theory let $H,\mathbf P$ be the
Hamiltonian and momentum on the original Hilbert space, and
$\mathsf E$ the projection onto all translation-invariant vectors.
Under the preceding analytic inputs there exists a **single** $d>0$
such that
$$
 \boxed{\displaystyle
  1_{[0,d]}(H)=\mathsf E,\qquad
  \operatorname{supp}(H,\mathbf P)\setminus\{0\}
  \subseteq\{p:p^0\ge0,\ (p^0)^2-|\mathbf p|^2\ge d^2\}.}
 \tag{1}
$$
The same $d$ works for almost every sector, where $\mathsf E$
is the vacuum line. The proof uses two different limits. First
take limits of vacua at **unchanged** physical energies. Only after
excluding null momenta in each such limit do we rescale energies.
Passing a sector-dependent threshold through a direct integral
without this step would be unjustified.

## 1. Uniform input before imposing a gap

Use a common full-measure set in Sectors and Energy norm. Include
the adjoints, variations, all finite lists of basis labels and
test functions by countable density on compact boxes. Include
successively all rational positive margins and all compact ranges
of distinct sites. Energy norm §6 supplies the simultaneous
remainder bound, with the original central subtractions. For
the extension from a dense set of displacements use (6) there
on the differentiated fields, with temperature parameters fixed
and positive, and continuity of the common coefficients in (20).
Then pass to energy powers as in (5). The local charge identity
(9) of Operators is simultaneous on compact tests with a strict
margin by (5) there. Write $\lambda$ for a sector in this set,
$\Omega_\lambda$ for its vacuum and $P_L$ for its energy
projection onto $[0,L]$ when the sector is understood.

For any fixed homogeneous product $A$ of compact real-time
smears, put $\omega_\lambda(A)=\langle\Omega_\lambda,A\Omega_\lambda\rangle$.
For $0<u\le1/2$,
$$
 \|P_u(A-\omega_\lambda(A)1)\Omega_\lambda\|
 \le
 \begin{cases}
    C_A u^{3/2}& A\text{ odd},\\
    C_A u^{1/2}& A\text{ even}.
 \end{cases}                                                     \tag{2}
$$
For the odd case insert a spatial transfer cutoff equal to one on
the momentum ball of radius $u$ and supported in the ball of radius
$2u$. Apply Curl (2) with input the vacuum. For the even case
take $F=P_u$ in Curl (3), using transverse intervals of length
$2u$ and fixed outer energy one. In both inequalities the constants
use the localization radius, fixed smears and polynomial graph
bounds of the products, adjoints and variations. These bounds
are uniform by Operators (5), (8) and Sectors Theorem 3. The
identification of the constant in Curl §1 is made in each sector
separately. It requires no uniform rate of spacelike averaging.

The sector value $v$ of the chiral scalar satisfies $v^2=\xi>0$
by Descent (5) and Nonvanishing (1). In particular
$|v|^{-1}=\xi^{-1/2}$ is fixed. All finite-part coefficients in
Descent §2 are taken **in the original theory**. In particular
the subtraction inside a radial integral has the same bound
$C b^\delta/\delta$ for its omitted remainder from zero to $b$,
with $\delta>0$. This follows from Energy norm (5) on the full
space. Charge variations and translations raise the two energy
powers by fixed amounts. No inverse of a sector-dependent
detecting matrix is needed.

For later use, on fixed bands a point insertion can be smeared
in spacetime by any test whose Fourier transform is one on the
possible transfers. The norm between bands is independent of the
choice. The polynomial bound follows also from (6) of Energy norm
at heat time $(1+L)^{-1}$. For a product at fixed separated spatial
sites, use the time-transfer decomposition of Descent §3. On
bands below $L$, shells at $K>C(1+L)$ contain a lowering factor.
Moving it to the right costs $C_N K^{-N}$ for any $N$ after the
other polynomial losses, since each exchange uses only the
tails of the two time kernels outside a fixed spacelike margin.
Consequently on every compact range away from collisions the
point products with a common compact time smear are limits of
local polynomial smears, **uniformly in $\lambda$**, in the norm
from a sufficiently high graph power to each fixed graph power.
Indeed first keep both external energies bounded. The high
shell error is summable, while on the finitely many low shells
the mollifiers converge uniformly by the bounded intermediate
energies. For the external tails use Curl (13) in physical units,
increasing the input power. A smooth joint smear on a compact
box can be replaced by sums of tensor products by Fourier expansion.
These arguments apply to adjoints and fixed charge variations.
They also apply to the segment integrals, first cutting at $b>0$,
using Riemann sums on the compact interval and then the preceding
remainder bound. Supports stay in a fixed slight enlargement.

Thus all bounded-band estimates for the finite-part operators
are common estimates. In the large-distance estimates of Descent
§4, centering uses the bounded number $v$. The coarse estimates
Curl (7)–(9) use only these bounds, the finitely many spin frames
and $\xi^{-1/2}$. In particular their constants, the initial
small energy threshold and the polynomial large-energy bounds
are independent of $\lambda$.

## 2. Limits in fixed physical units

From any sequence of these sectors choose a subsequence on
which $v$ is constant and all vacuum word distributions converge
on fixed tests. Indeed there are only two possible values of
$v$. Iterate Operators (5) on the vacuum, increasing the input
graph powers from left to right. This bounds every word by a
product of fixed Schwartz seminorms. A diagonal subsequence on
countable dense tests and multilinearity give all the limits.
On joint tests one may use the nuclear tensor product of the
Schwartz spaces or the convergent box expansions of §1.
Use the limiting inner products of words on the vacuum, divide
by their zero seminorm and complete. Denote the resulting cyclic
vector by $\Omega_*$ and Hamiltonian by $H_*$.

Here are details ensuring that this limit can itself enter Curl
and Sector.

1. Simultaneous Poincaré action on the words gives isometries
   with inverses. They are strongly continuous by test continuity
   and density. The spectral condition passes by testing
   translations against Schwartz functions with Fourier support
   off the cone. For each fixed word vector the spectral
   measures converge against smooth compact momentum functions,
   by integration of the bounded continuous matrix elements
   against the inverse transforms. The same holds for centered
   vectors. For a smooth multiplier bounded by one, supported
   in energy below $u$ on the cone and equal to one at zero,
   (2) bounds the norm on each centered word by $C_A\sqrt u$.
   Thus the zero-energy projection in the limit kills every
   centered word. Cyclicity gives
   $1_{\{0\}}(H_*)=|\Omega_*\rangle\langle\Omega_*|$.

2. Time derivatives on a word converge in every fixed energy norm.
   More explicitly, the powers of $H$ acting on the word vector
   are fixed sums of differentiated words. In the limit these
   are the derivatives of its translation orbit by continuity
   on tests, hence the corresponding powers of $H_*$. A zero
   vector has zero norms for all these derivatives. Therefore
   Operators (5) descends to the quotient, for each output
   power. Compact time convolution maps Hilbert norm to every
   fixed graph norm. Riemann sums on word vectors and then an
   approximate identity prove that words are graph dense.
   Adjoint, covariance and graded locality pass first on words,
   then on the smooth domain.

3. Apply the charge to a word by Operators (8), moving it
   through to the vacuum which it kills. The bound by a
   constant times the norm of $H^{1/2}$ passes by the word
   inner products with $H$. The adjoints, square identities,
   covariance and localized commutator (9) pass this way as
   well. For each real row its action commutes with time
   convolution on the core, hence with smooth spectral cutoffs
   by Fourier integration and the graph bound. On each band
   it gives a bounded symmetric operator preserving the band,
   by smooth outer cutoffs decreasing to that band. Their
   compatible spectral sum is self-adjoint, with the required
   square on the smooth domain. Parity is preserved. These
   facts supply all charges used in Curl and Sector.

4. The identities of Descent can be carried as **equalities**
   with the original coefficients. For point forms first smear
   the common time and use §1, including the uniform limit of
   the subtracted radial integral. The resulting word matrix
   elements converge with their adjoints and variations. Bounds
   between two graph powers pass by the word inequalities in
   item 2. A further center mollification can be removed on
   fixed bands by transfer multipliers. The mixed, curl and
   stress identities and the representation types pass by
   linearity, as does the translated stress commutator of
   Sector (7) at every sufficiently large fixed radius for a
   fixed word. The full assertion of Descent (9) at each
   finite upper endpoint passes by the same compact approximation.
   In particular the bounded-band estimates on $M_r,W_r$ in
   the units $rH_*$ hold for every $r\ge1$ with the same
   constants. One can also obtain these last estimates directly
   from Descent §§3–4 in the limiting theory. The value of the
   shifted scalar there is the fixed $v$. No new operator
   expansion or cohomology computation in a possibly smaller
   field quotient is used.

In this single fixed limiting theory the strict vacuum argument
of Curl §2 applies to its **own** spectral measures. Curl §§3–6
then give (1) of Curl. All inputs for Sector §§1–3 are present,
including the local translation test on the cyclic domain and
the nonzero common coefficient of the mixed bracket. Consequently
for some $d_*>0$ the joint spectrum in this limit avoids
$$
        \{p:p^0\ge0,\quad 0\le (p^0)^2-|\mathbf p|^2<d_*^2\}
                    \setminus\{0\}.                              \tag{3}
$$
No common lower bound on these $d_*$ was used.

## 3. Uniform strict vacuum estimate

Let $A$ be one fixed odd compact smear used in the boost
estimate Curl (5), including an inner charge variation used
in (6). Its support and its adjoint's support are in a fixed
bounded region. Let $\mu_\lambda$ be the joint spectral measure
of $A\Omega_\lambda$. For the segment operators or separated
groups this notation includes the compact time smear of §1.
By (2) of Curl, on the vacuum, the spatial marginal has density
bounded by a common $C_A$. Indeed testing it against
$|\widehat h|^2$ gives the bound by the spatial $L^2$ norm of
$h$ with the fixed Plancherel constant. For any fixed $c>0$
we claim
$$
 \lim_{\epsilon\downarrow0}\ \sup_\lambda
 \int_{\substack{p^0\le c\\0\le p^0-|\mathbf p|\le c\epsilon^2}}
             |\mathbf p|^{-2}\,d\mu_\lambda(p)=0.                  \tag{4}
$$
The part $|\mathbf p|\le b$ is at most $4\pi C_A b$.
If the rest fails for fixed $b>0$ choose a violating sequence,
then use §2. The measures of $A\Omega_\lambda$ converge on
compact smooth multipliers also for the composite smears, by
the uniform approximation in §1. At $|\mathbf p|\ge b$ the
limiting closed target is compact, on the punctured null cone.
By (3) a nonnegative smooth compact function equal to one on a
neighborhood of this target and supported away from the limiting
spectrum integrates to zero in the limit. It majorizes the
indicator there for all sufficiently small $\epsilon$, by
compactness. Multiplication by $b^{-2}$ gives the contradiction.
Take $b\downarrow0$. The same calculation applies to $A^*$.

For $\epsilon=Es$ the boosted vacuum region of Curl §2 lies
inside the set of (4) with $|\mathbf p_\perp|\le c\epsilon$.
Convolve the spatial rotations of $A$ with a smooth Haar
approximate identity $f_\delta$ of mass one. For fixed
$\mathbf p\ne0$ the angular fraction is at most
$C\min(1,\epsilon^2/|\mathbf p|^2)$. Cauchy–Schwarz bounds the
squared projected vacuum norm for the convolution divided by
$\epsilon^2$ by $C\|f_\delta\|_2^2$ times (4)'s integral.
The residual and its adjoint have vacuum norms tending to
zero uniformly in the sectors as $\delta\downarrow0$. For
ordinary smears this follows from the common graph bounds
and continuous spin and test actions. For the others use
the common approximants in §1 first and unitarity of rotations.
The rotation of a segment or its compact smearing stays inside
one ball. Applying the vacuum form of Curl (2) to the residual
with a spatial cutoff of widths $C\epsilon,C\epsilon,C$ bounds
its divided square by $C$ times the sum of those two squared
vacuum norms. First take $\epsilon\downarrow0$, then
$\delta\downarrow0$.

This proves the strict version of Curl (5) on the vacuum
uniformly in the sectors for **all** final momenta. For an
even form in Curl (6) the outer charge preserves the spectral
cutoff, kills the vacuum and costs at most $C\sqrt{EL}$.
Divide on the original transfer patch as there. For each
fixed $L,s,r$ this gives the strict version of (6) in the
units $rH$ needed for $M_r$. The fixed change of units
affects neither the compactness argument nor (3).

## 4. The second limit and one threshold

For the non-strict estimates in Curl (5) the only error
in the boosted anticommutator at fixed $L,s$ is bounded by
$C_{L/s,A}\sqrt{2EL}$ in the squared estimate after removal
of the spatial volume. The coefficient is uniform by §1.
This gives Curl (5), (6) with the same constants for arbitrary
sequences of sectors as $E\downarrow0$. The constants after
the limit use just the vacuum norm bounds. For the integral
in Curl §3 divide by $E^3$. The majorant
$C r^{-1}L^{5/2}s^{1/2}$ for $M_r$ is integrable on $[1,\infty)$
against $dr/r$, after setting the integrand to zero above
$(EL)^{-1}$. Apply the upper bound for a limsup of integrals
to each sequence, using §3 at each fixed $r$ for the vacuum
version. The coarse compressed endpoint bound on $W_{1/(EL)}$
gains the extra curl factor $CEs$. Thus for the odd polarized
curl $C(z)$ in Curl §3, with transfer shell $Es$ and fixed
polarization $z$, one has
$$
 \begin{aligned}
 \limsup_{E\downarrow0}\ \sup_\lambda
 E^{-9/2}\|P_{EL}C(z)_{Es}P_{EL}\|
     &\le C(Ls^{7/2}+s^{9/2}),\\
 \lim_{E\downarrow0}\ \sup_\lambda E^{-9/2}
 \big(\|P_E C(z)\Omega_\lambda\|
         +\|P_E C(z)^*\Omega_\lambda\|\big)&=0 .
 \end{aligned}                                                     \tag{5}
$$
In the second line sum over the shells using
$C L^3s^{3/2}$ from Curl (9) and the derivative at zero
transfer. The constant in the first line is independent of
$L,s$. The arguments apply to the finite polarization sets
needed for both chiralities.

If strict compression failed uniformly, take $\lambda_i$
and $E_i\downarrow0$ with unit-band matrix elements bounded
away from zero in the units $H_{\lambda_i}/E_i$. Repeat
Curl §§4–6 on those Hilbert spaces. To specify the dependence
of this second limit on the sectors, (12)–(13) of Curl use
only the common coarse bound and the large-energy polynomial.
The first line of (5) gives the limiting linear bound (14).
For the local square in Curl (15) the zero-transfer part in
sector $\lambda_i$ is the square of the corresponding smeared
vacuum norm. It tends to zero by the second line of (5) and
(13) of Curl. The low transfer remainder is bounded by
$C_{L,f}R^{-1/2}$ by the same graph bounds, localization and
charge estimates. The varying vacuum vectors need not give
a cyclic vector in this second limit. All the hypotheses of
the doubled-operator and positive-contraction argument of
Curl (16)–(20) therefore hold. Its zero compression contradicts
the retained matrix elements. This proves
$$
             \lim_{E\downarrow0}\sup_\lambda
                E^{-9/2}\|P_E C(z)P_E\|=0 .                       \tag{6}
$$

Use the same real hook $D$ of Sector (3)–(4), including the
coefficient $-3\varsigma/8$. For its maximum compressed component
norm $B(E)$ take the supremum also over the good sectors.
Equation (6) and the charge bound give $B(E)/E^5\to0$.
The second estimate of Sector (5) is common by Curl (9).
So is the test of Sector (7) on mollified hook components
of support in a fixed ball, since the margins depend on
support alone. With $G$ the corresponding supremum for first
derivatives, the high-band estimate and Sector (8)–(9) hold
for these suprema. In fact at each stage the same positive
constants bound the two terms in every sector, and $B$ at
each sampled energy bounds its sector value. For the initial
energy $e$, put $E_n=e(1+2^{-n})/2$ and $b_n=B(E_n)/e^5$.
For $L\ge4$ the common recurrence is
$$
 b_{n+1}\le C L^{12/5}2^{24n/5} b_n^{6/5}
               + C_N L^{(12-3N)/5}2^{(24-3N)n/5}.
$$
With $N$ greater than 55 and twice the common large-energy
power, first choose $c_0$ small and $L$ large as in Sector
§3. Only now choose **one** $e>0$ with $b_0\le c_0L^{-12}$.
Induction gives $b_n\le c_0L^{-12}2^{-25n}$, whence
$B(e/2)=0$. Sector §3 with $d=e/4$ applies in each sector.
The spectral projection of an open forbidden energy or momentum
set is decomposed fiberwise by the joint spectral theorem.
Integrating the zero projections and the vacuum projections
proves (1). This is a common threshold within the selected
theory. The argument gives no numerical first mass or lower
bound uniform in the reference coupling.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
