# The ordered spatial limit with multiple Wilson sheet sums

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use [the spatial algebra §§1–3](wilson_spread_algebra_dec19.md)
at **d527b24c91ff0b367fef149c7d5866e511f32111**.
Everything here is at fixed word length, with no translations
of a growing time interval.

## 1. Tests and comparison

Use $B=vF$, $L=K^{1/2}$ and the physical spatial density
$\rho'=(B^{1/2}KB^{1/2})^N/Z_1$. For a differential word $W$
read $R=B^{1/2}WB^{-1/2}$ in this state. We allow the following
ordered factors.

* Fixed local words of [mixed moments §5](../joint65_20261211/wilson_mixed_moments_dec12.md)
  with exponentially summable walks as in the spatial algebra.
  Their centers can vary. Allow finite tensor contractions, with
  complete site gauge invariance, including across factors at
  the same sites. Keep all intermediate components.
* Independently summed, gauge-invariant odd words
  $R(f)=\sum_{x\ {\rm spatial\ sites}} f(x)R_x$ with spatial
  counting norm $\|f\|_2\le1$. Use translates of the same local
  expression, keeping each length piece invariant. We require
  that their flat expressions defined below contain one linear
  gauge row times one linear canonical row, or a sum of these.
  Zero is allowed. Profiles, spin coefficients and masses can
  change at every cutoff. The local word bounds, support constants
  and exponential rates are fixed.

For the flat calculation use periodic space of the same side.
As in [patch §§3–4](../joint65_20261211/wilson_patch_limit_dec12.md)
replace unscaled links by identity, scaled spatial imaginary
coordinates by $x=C_s A$ with $C_s$ the spatial curl and $A$
the real bond coordinates, and scaled derivatives by $\partial/2$
in the **uncentered** expression. Keep the ordered product.
In particular the scalar part of a scaled difference vanishes,
and the imaginary generator factor of the original face is kept.
Use the Gaussian spatial multiplier with exponent
$-\|C_s A\|^2/2$ and $F_0=F(1)$ in conjugations. Thus in the
centered expression an uncentered $\partial/2$ becomes
$\partial/2+C_s^\dagger x/4$. The Gaussian vacuum reading
uses the finite-space Fourier multipliers of
[ordered slice (1)](../joint65_20261211/wilson_slice_limit_dec12.md)
with zero longitudinal derivative variance. It is the limit of
patch (9) with the auxiliary positive parameter decreasing to
zero at each finite spatial period. In the Fock space first
take the empty state of the modes of
[Fock limit (4)–(8)](../joint65_20261211/wilson_fock_limit_dec12.md)
with the ordinary annihilators at a zero block. We will also
allow the free thermal Fock state.

For the fixed words use the polynomial expressions in the
generators of this rule, the inverse spatial Wilson walks, and
their products and conjugations as in mixed moments §5. For a
summed word the linear gauge rows in the flat expression are
linear combinations of $x,\partial/2$ in centered variables,
with the same length summability. In particular they include
the corrected derivatives, magnetic components and gauge forces
of [the complete sheet (1)](../joint65_20261211/wilson_sheet_limit_dec12.md).
The allowed evolution of a word uses the one-step replacement
in §2 below. For any such ordered product we prove
$$
 \boxed{\displaystyle
 \operatorname{Tr}(\rho' R_1\cdots R_k)
      -\langle R_{1,\rm flat}\cdots R_{k,\rm flat}\rangle_{\rm flat}
                        \longrightarrow0 .}                         \tag{1}
$$
This is uniform in the data just listed. In particular (1)
does not require a bound $1/N$ on individual coefficients.

For fixed pieces without sums this is the ordered slice theorem
and the local tree computation in patch §3. To see the uniformity,
truncate lengths first. On any subsequence group the finitely many
centers into patches of bounded displacement separated by distances
tending to infinity, passing to a further subsequence. All internal
displacements can be held fixed. In each patch transport the
components to one site, using invariance of the whole contraction.
The difference of two fixed paths costs a finite sum of face
chords. A derivative hit on such an unscaled transport costs
$\beta^{-1/2}$. A hit on a scaled face gives its linear boundary
with generator factor $1/2$, and higher hits vanish in the limit.
The force $(d\log v)$ gives $-C_s^\dagger x/2$ and the differentiated
Fock term $F^{-1}(dF)$ has a factor $\beta^{-1/2}$. These are
precisely the rules just specified. All errors are controlled
by mixed moments (7)–(10). For separated patches the flat
contractions between them vanish by the Fourier argument of
ordered slice §6, with the free spin estimate in Fock limit
(5)–(8). The latter estimate also permits replacing the free
thermal state by the empty state on any fixed number of site
rows. At bounded lengths there are only finitely many elementary
choices apart from bounded coefficients. Now use the exponential
tail of the spatial algebra. The flat estimates hold by the
same graded induction, since the fixed Gaussian covariances and
the fixed-power Fock conjugations have uniformly bounded symbols.
For locality one can first work with the positive auxiliary
parameter of patch §4, retaining the common uncentered algebra,
or use the limiting $x,\partial/2$ relations. Longitudinal
derivatives at zero variance commute with all these generators.

## 2. Splitting a summed row at the two thermal ends

Use [odd spectrum (1)–(10)](../joint65_20261211/wilson_odd_spectrum_dec12.md).
For a summed row put $W^{(0)}=W$ and iterate on its local pieces
$$
 W^{(j+1)}=B^{-1}\mathcal P(W^{(j)})B,\qquad
 R^{(j)}=B^{1/2}W^{(j)}(f)B^{-1/2}.
$$
Use sufficiently high fixed Casimir orders at each step,
also above the coordinate degree of the incoming flat expression.
The rule is linear. Fixed local bounds follow from
[kinetic transport (7)](../joint65_20261211/wilson_kinetic_transport_dec12.md)
and mixed moments §5. In the flat calculation this is exactly
the transfer of the linear rows in
[sheet limit §3](../joint65_20261211/wilson_sheet_limit_dec12.md).
Indeed the conjugation on the gauge part is the terminating
exponential of $-\operatorname{ad}_{\sum\partial^2}/2$
from patch (7), where the sum runs over bond and color
components, followed by the Gaussian multiplication conjugation.
On canonical rows it is conjugation by $F_0$. These operations
preserve the one-gauge, one-fermion form. The $1/\beta$ terms
in the Casimir polynomial vanish by the local estimates.
With $C_s^\dagger C_s+\epsilon 1$ throughout the auxiliary
calculation the additional $\epsilon A$ terms have vanishing
moments as $\epsilon\downarrow0$ by patch (9).

Take the positive measure $\nu$ of the two flat vacuum orders
at finite spatial period. A row from the top bra to a pair
of excitations has weight its squared modulus at
$r=\exp(-\omega(k)-E_m(l))$, and a row from the top ket to
that pair has weight its squared modulus at the reciprocal.
Here $k,l$ are the gauge and fermion momenta, $E_m$ is given
by Fock limit (4) and $2\cosh\omega=2+\sum_{i\ {\rm spatial\ axes}}
|e^{ik_i}-1|^2$. Sum over momenta and the supplied polarization,
color and spin bases. At gauge zero frequency the row vanishes.
This is the finite Fourier sum version of sheet limit (3)
with the actual row in both orders. The multiplier of a
successor on either entry is $r$ by (5) there, including its
orientation. In particular the squared norm of the two flat
orders of the $j$th row is $\int r^{2j}\,d\nu$.

For clarity this argument applies also to a single endpoint
derivative or a single gauge force multiplied by a canonical
row. At $a(k)=\sum_{i\ {\rm spatial\ axes}}|e^{ik_i}-1|^2$
put $h=\sqrt{a(k)(a(k)+4)}$. In the flat top-vector calculation
the rows of $x$ are $C_s(k)/\sqrt h$ and those of the centered
$\partial/2$ are $\sqrt h\,\Pi(k)/4$ with the transverse
projection $\Pi(k)$, changing sign on adjunction of the derivative.
Those of the gauge force use $C_s(k)^\dagger x$. All have
squared amplitudes at most $C|k|$ on the principal cube.
The canonical amplitudes are bounded uniformly on $J$.
For a plane-wave profile each permitted pair of momenta with
the prescribed total has squared coefficient at most
$C |k|/N^3$ by the unitary spatial Fourier normalization.
For a general profile the distinct total momenta are orthogonal
and their squared profile weights sum to at most one. Thus
$\nu$ has bounded mass, support in a common compact subinterval
of $(0,\infty)$, and
$$
       \nu(|\log r|\le u)\le C u (u+1/N)^3,\qquad 0<u\le1.           \tag{2}
$$
Indeed $\omega(k)\ge c|k|$ and the grid ball contains at most
$C(1+Nu)^3$ points. Exponentially summable translations have
bounded Fourier sums and preserve these estimates.

In the spatial transfer eigenbasis write $w_i=\tau_i^N/Z_1$
for eigenvalues $\tau_i>0$, $r=\tau_j/\tau_i$ at entry $ij$,
and $\mu_R$ for the measure placing mass
$(w_i+w_j)|R_{ij}|^2$ there. For every fixed $j$ the two-order
square mass of $R^{(j)}$ differs from $\int r^{2j}\,d\nu$
by a quantity tending to zero. In fact these masses are
anticommutators. After the uncentered adjoint expansion in
[spatial algebra §2](wilson_spread_algebra_dec19.md), their
length pieces vanish at disjoint supports. Sum first at fixed
displacement by $\sum_{x\ {\rm sites}}|f(x)f(x+z)|\le1$.
For bounded lengths use the no-sums result in §1 on each
remaining fixed product in both orders. The same disjoint
support cancellation holds in the flat calculation. The tail
is exponentially small with the polynomial neighborhood counts.
This proves the moment input of odd spectrum without invoking
(1) for two summed factors.

Write $s=r/(1+r)$ only for the compact spectral coordinate in
this paragraph. By odd spectrum (4),(10) and its §4, along
any subsequence where $\nu$ converges weakly on this coordinate,
the measures for all fixed successors have the respective
limits of $r^{2j}\nu$, with no mass at the two endpoints.
On each compact $r$ interval in $(0,\infty)$ the entries of
$R^{(j)}$ differ from $r^j R$ by a quantity tending to zero
in the square norm with weights $w_i+w_j$. This follows by
iterating (10) there since $1-s$ is bounded below.
No assertion about $r^j R$ outside that interval is needed.

Given $\epsilon>0$ choose a real polynomial $P$ with
$0\le P\le1$ on the common compact interval apart from error
$\epsilon$. Approximate a continuous function which is one
for $\log r\le-u$, zero for $\log r\ge u$, and between zero
and one elsewhere. Use a slightly larger compact interval
and approximation error at most $\epsilon$. Put
$R(P)=\sum_j P_j R^{(j)}$ with $P_j$ the polynomial coefficients
and the sum over its powers. Taking $u$ sufficiently small
using (2) and, if necessary, improving the approximation gives
$$
 \limsup\big(\|(\rho')^{1/2}(R-R(P))\|_2+
                       \|R(P)(\rho')^{1/2}\|_2\big)\le\epsilon .     \tag{3}
$$
Indeed on the compact interval the two fractions of the total
weight are $1/(1+r^N)$ and $r^N/(1+r^N)$. Outside the transition
band the wrong one is at most $e^{-Nu}$. Inside it use a continuous
majorant on the doubled band and (2). Outside the larger compact
interval use vanishing mass of $R$ and the finitely many successors
separately. This argument on every convergent subsequence is
uniform. In the flat empty state the same bounds follow directly
from the two orders of $\nu$.

They hold also with the free thermal Fock state. To see this
use the same Gaussian top vector. Each linear gauge row still
connects that vector to a single gauge excitation in either
order. In the squared norm the one-fermion covariance in a
mode of momentum $l$ changes by at most $e^{-N E_m(l)}$ by
the diagonal occupation formula. For a fixed polynomial the
row amplitudes remain bounded. For each total momentum the
change in the square is at most
$$
 \frac{C_P}{N^3}\sum_{l\ {\rm fermion\ momenta}} e^{-N E_m(l)}
 \le C'_P/N^3
$$
by Fock limit (5), $E_m(l)\ge c_J|l|$. This includes a possible
zero momentum. Sum with the squared profile weights as before.

## 3. Induction on the number of summed operators

Work with parity-homogeneous fixed factors by linearity.
Move the first summed operator to the left through the preceding
fixed factors. Each graded commutator restricts its position
to a neighborhood of a fixed factor after expansion in lengths.
The resulting terms have one less sum, so their two readings
agree up to a vanishing error by induction. More explicitly,
at fixed truncation the number of positions per commutator is
bounded, including when the fixed centers move. Retain both
orders as fixed pieces in the commutator, with all contractions.
Their remaining products have uniform errors. The tails can
then be removed by the exponential estimates of the algebra.
No fermion sign has been replaced by an absolute value in
this operation.

For the word starting with $R$, replace it by $R(P)$ at the
left, at cost at most $\epsilon$ times a uniform square bound
on the remaining word by (3) and Cauchy–Schwarz. Commute $R(P)$
in graded order all the way to the right. The final uncontracted
term is bounded by the other half of (3), times the square
bound on that same remaining word. A graded commutator with a
fixed factor is treated as above. With a second summed odd
factor $Y(g)$ the commutator is the anticommutator. Its terms
are now **both fixed** at $x,x+z$. For each displacement use
$\sum_{x\ {\rm sites}}|f(x)g(x+z)|\le1$, and apply induction
to the remaining sums. Only overlapping lengths contribute.
The two readings of every such term agree in the limit for
the fixed polynomial. The uncentered products and their
flat evaluations have the same graded locality and relative
order. If fixed factors carry contracted color legs, keep
their full invariant sum through these operations.
Length cutoffs may be taken on invariant walk expressions,
or with site averaging on their stated support.

The errors of the two replacements use only the norm of the
word **without** the first operator, independent of the degree
and coefficients chosen for $P$. Send $N$ to infinity first,
then $\epsilon$ to zero. This proves (1) for either flat
Fock prescription, including concentrated spatial profiles.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
