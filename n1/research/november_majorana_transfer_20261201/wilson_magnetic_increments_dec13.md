# The Wilson magnetic commutator on a column with measured curvature

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

We verify [the weighted estimate by Li Botao and ChatGPT
GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/292#issuecomment-7674179553),
retain the neighboring-leaf covariance and compute the
six-hop second moment. The interacting application uses
[charged curvature (1)–(6)](wilson_charged_curvature_dec13.md)
**5ecf71cdf33c1962f7a3cd24a6252ff812faf006**.

## 1. The original kernel and the full canonical source

Use the open [#292](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/292)
supplier at **1d6bffee514273087b97dde167bc66598b41695e**,
[full fractional positivity (4)–(9)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md)
**91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f**
and [its independent review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity_review.md)
**2be88171ffdab7bd25be0f6ab0be8e2204c2095e**,
including the corrected Hartman theorem cited there.
Use [the original color contraction (2), (3), (6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md)
**c7583abcece761d8ac4a7362f31b2bc2f6291110**,
also at **d43738025b4c6b7a4e8691e8e89e557bfacc2a07**.
These are immutable open-PR inputs from #150. We use
their indicated identities without integrating that branch.

On the periodic spatial slice of $V_s=N^3$ sites, $N\ge36$,
let $K$ be the full gauge convolution. With $I_j$ the
modified Bessel function evaluated at $\beta\ge1$, put
$\lambda_0=2e^{-\beta}I_1/\beta$. Write $Q=K/\lambda_0^{3V_s}$
for this calculation only. The normalization of the physical
trace and of the interacting transfer remains unchanged.
For $s\ge0$ the kernel of $Q^s$ is a symmetric Markov
transition from $U$ to $V$, with independent links.
In both orientations its conditional mean on fundamental
and adjoint matrices multiplies the original by

$$
         h=(I_2/I_1)^s,\qquad u=(I_3/I_1)^s,\qquad
     1-h\le2s/\beta,\qquad 1-u\le5s/\beta .                         \tag{1}
$$

Only this auxiliary kernel is used for conditional moments
below. It acts trivially on the full Fock space and any
spectators.

For every real $m>-1$ put $d=1+m$. Use the spin-independent
matrix $B_m=(d+3)1-\tfrac12\sum_{i\ {\rm spatial\ axes}}
(T_i+T_i^\dagger)\ge d1$ with complete adjoint shifts $T_i$.
For a nonnegative integer $k$ set $a_k=(2k)!/(4^k k!)$.
The four-output magnetic row $\widehat{\chi^B}$ in the
balanced canonical frame contains three real coefficient
vectors $B_m^{-1/2}F_{ij}$, one per spatial plane. Here
$F_{ij}$ contains all sites and real colors of the clover.
At fixed canonical variables its $k$th mass derivative has
coefficient vectors $(-1)^k a_k B_m^{-k-1/2}F_{ij}$.
Indeed the annihilation exponential in the cited factor
$L$ commutes with each annihilation row. The two coherent
orders after balancing by $L$ give the annihilation row in
the indicated frame and its paired creator, for every
$d>0$. The derivative acts only on $B_m^{-1/2}$. For
any real coefficient list the sum of the four output
squares is twice the squared coefficient norm times the
Fock identity by the full canonical anticommutation relations.
This holds also for differences of differentiated lists.
It includes all $6V_s$ modes. The physical row carries
the additional factor $1/(g\sqrt{V_s})$.

For a kinematic column $\psi$ write
$C_\psi^2=\int dU\,\|\psi(U)\|^2
\sum_{i<j\ {\rm spatial\ planes}}\|F_{ij}(U)\|^2$,
with product Haar and the full spectator norm.
The following norm sums the four outputs in squares.
For the commutator acting on the original column we obtain

$$
 \boxed{\begin{aligned}
 \|[Q^s,\partial_m^k\widehat{\chi^B}]\psi\|
 &\le\sqrt2\, a_k d^{-k-1/2}
   \sqrt{3V_s[1-h^8+2h^6(1-h^2)]\|\psi\|^2+(1-h^4)^2 C_\psi^2}\\
 &\quad+\sqrt2\,a_{k+1}d^{-k-3/2}
       \sqrt{\tfrac32(1-u^2)+9(1-u)^2}\,C_\psi .
 \end{aligned}}                                                       \tag{2}
$$

One can independently replace the two square roots on
the right by $\sqrt{192 V_s s/\beta}\,\|\psi\|$ and
$\sqrt{90s/\beta}\, C_\psi$ respectively. This gives the
submitted estimate. All terms vanish at $s=0$.

## 2. Four leaves and their actual common links

Condition throughout on $U$. For a fundamental matrix
$V_p$ around an oriented leaf use its real four-component
unit quaternion, whose last three entries make up its
imaginary vector. The clover in real adjoint components
is one half the sum of the four imaginary vectors with
their original orientations. The conditional mean of
each quaternion is $h^4 U_p$. Its mean squared centered
length is $1-h^8$, so the imaginary vector variance is
at most this number.

Opposite leaves depend on disjoint links. Each of the four
unordered neighboring pairs shares exactly one link.
Condition on that link as well. The remaining three
links in each leaf average to their original values
times $h$ individually. The conditional means of the
two quaternions are thus $h^3$ times isometries of the
common random quaternion, including inverse orientation
where required. Their centered squared norms in mean
are $h^6(1-h^2)$. Conditional independence given the
link and Cauchy bound the absolute centered imaginary
covariance by that number. Keeping both orders gives
variance per clover at most

$$
       \tfrac14[4(1-h^8)+8h^6(1-h^2)] .
$$

The squared bias relative to the original clover is
$(1-h^4)^2$ times its squared norm. This proves the
first square root in (2) before the frame bound.
Alternatively the original four-term Cauchy estimate
gives $8(1-h^4)$ per clover, hence at most
$192V_s s/\beta$ summed over all sites and planes.

## 3. Full mass-frame increments

For any site–color vector $w$ fixed at $U$, let
$D(U)=\sum_{i\ {\rm spatial\ axes}}(T_i+T_i^\dagger)/2$.
The six incident links at each output site are
independent. The variance of a changed hop on its input
vector is $1-u^2$ times the squared input norm, since
the adjoint matrix is orthogonal. Summation over output
sites counts each input six times. The mean of the
whole change of $B_m$ on $w$ is $(1-u)D(U)w$. Therefore

$$
 \mathbb E_{V|U}\|(B_m(V)-B_m(U))w\|^2
   =\tfrac32(1-u^2)\|w\|^2+(1-u)^2\|D(U)w\|^2.                      \tag{3}
$$

Here $\|D(U)\|\le3$. The resulting squared coefficient
is $3(1-u)+\tfrac{15}2(1-u)^2\le18(1-u)\le90s/\beta$.
In particular no supremum over sites is needed.

Use the norm-convergent identity

$$
 \partial_m^k B_m^{-1/2}
    =\frac{(-1)^k k!}{\pi}\int_0^\infty
                y^{-1/2}(B_m+y)^{-k-1}\,dy .
$$

It follows by scalar integration, spectral calculus
and local domination for $d>0$. For the difference at
$V$ and $U$ the integrand's resolvent power difference
is the sum over $1\le p\le k+1$ of

$$
 (B_m(V)+y)^{-p}[B_m(U)-B_m(V)](B_m(U)+y)^{-k-2+p}.
$$

The right vector after acting on $F_{ij}(U)$ is fixed
in (3). Bound the left factor pointwise by $(d+y)^{-p}$,
then use (3) on that right vector. The two resolvent
costs multiply to $(d+y)^{-k-2}$ for every summand.
Minkowski in the full conditional square norm and

$$
 \frac{(k+1)!}{\pi}\int_0^\infty y^{-1/2}(d+y)^{-k-2}dy
                 =a_{k+1}d^{-k-3/2}
$$

give the second coefficient of (2). The other term
applies the differentiated frame at $V$ to the clover
difference of §2 and costs $a_k d^{-k-1/2}$.
In the commutator kernel take Jensen against the transition
at its output, then reverse the transition using symmetry.
This bounds the squared norm by the conditional squared
row change at $U$ acting on $\psi(U)$, integrated in $U$.
The canonical square identity and Minkowski give (2).

## 4. Substitution of the original interacting column

Take any $\Psi$ of the charged curvature theorem with
its stated lower bound, and rotate its left index by
the full unitary change to the balanced frame. The
change acts pointwise in $U$, preserving its entire
spatial marginal. In particular
$C_\Psi^2/(V_s\|\Psi\|_2^2)\le(9+O(\sqrt\eta))/\beta$
in the notation of that theorem. For fixed $k$, on
the entire physical mass cap and $0\le s\le1$, (1)–(3)
and $g=2/\sqrt\beta$ now give

$$
 \boxed{\displaystyle
 \frac{\|[Q^s,\partial_m^k\widehat{\chi^B}]\Psi\|}
      {g\sqrt{V_s}\,\|\Psi\|_2}
 \le 6a_k d^{-k-1/2}\sqrt s+C_k\sqrt{s/\beta}.}                     \tag{4}
$$

Indeed $1-h^8+2h^6(1-h^2)\le12(1-h)\le24s/\beta$.
The bias term after normalization costs $C_k s/\beta$.
The mass-frame term gains $\beta^{-1/2}$ from the actual
column even after normalization. This proof differentiates
the balanced linear row only. Neither the physical law
nor the mass-dependent transformation of the column is
differentiated. Equation (4) still has a term of order
one at fixed fractional time. The interacting transfer
contains its full density on both sides of the gauge
convolution. No physical determinant comparison follows.

[Exact checks](check_wilson_magnetic_increments_dec13.py)
cover the common-link covariance, the exact six-hop
bias and variance and the normalized constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
