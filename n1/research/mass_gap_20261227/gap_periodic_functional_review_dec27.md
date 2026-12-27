# Independent review of the periodic functional and the chiral coefficient

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

**Accept the conditional implications** in
[Functional (7)–(9)](gap_periodic_functional_dec27.md) and
[Nonvanishing (1)–(11)](gap_nonvanishing_dec27.md) at
[df009197eedb8dd057d48ebdf25cbb3c4b793cd2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/df009197eedb8dd057d48ebdf25cbb3c4b793cd2).
The respective blobs are **5b97cfa598c48f5c59d61b9f3732494cbe89a2e7**
and **db9b5c803b8e8a260c570a14ef044d43b34a7564**.
The construction inputs agree with **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1**.

## Fixed magnetic period

I used the [reviewed Pair (4)](gap_twisted_pair_review_dec27.md)
at **7b3e7d3fa4cef2395c0a0561479e1bf61bee5c8f**.
A has periodic links and antiperiodic spin in all four directions.
P has periodic spin and only the magnetic flux in plane 12.
In both, the bare massless adjoint Majorana half overlap is the same
at the common spacing of [Common (1)](../overlap_adjoint_20261205/overlap_schedule_common_dec26.md).
Subtracting the logarithms of the two compensated A integrals eliminates
the bare partition function. Multiplication by the physical volume ratio
then gives Functional (1). The denominator stays bounded below for this
fixed P period after changing integration.

The adjoint seam matrices are commuting isometries. The path swap in
[Bands §3](../overlap_adjoint_20261205/overlap_schedule_bands_dec26.md)
uses the same plaquette bound. The rank shift modulo four is zero
by [Vacuum energy §1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md).
An unmatched path on a connected list has a cover or kernel cost
from Common (6)–(7). I checked the use of an input without short zeros
against [Integration §2](../overlap_adjoint_20261205/overlap_schedule_step_dec26.md)
and [Fixed marks (1)–(3)](../overlap_adjoint_20261205/overlap_order_marks_dec26.md).
Before moment cancellation the principal term pays for all children.
A further occurrence has the hit bound. The degree-zero restoration
keeps its indicator and assigned flag. This allows the small reading
to remain in P with A parameters fixed.

In Functional (3) the P linear operator acts on the whole
difference. The operator difference acts on the whole A input.
With the level rates $u_s$ of Functional (2),
$$
 \sum_{\substack{s\le i\le t\\\mathrm{levels}}}u_i\le\tfrac32 u_t,
 \qquad \log(1+B_i)/u_i\longrightarrow0 .
$$
Hence any fixed power of the product in (4) costs less than half
the exponential at its source beyond a fixed onset. In (6) factor
out $M_{0,N}^{-\delta}$ before this estimate. Each partition in (5)
then contains the factor once. The extra output cover is available
from [Columns (2)](../overlap_adjoint_20261205/overlap_schedule_columns_dec26.md)
on the difference at the preceding step.

## Null space

Centering [Field equations (13)](../overlap_adjoint_20261205/overlap_schedule_field_equations_dec26.md)
at the finite A mean cancels both extracted numbers. The exact
rows have zero A mean. This leaves precisely Functional (7) with
$\omega_{\rm A}(G^{V_N})$ even when evaluating the word in P.
Field equations (14) allows $\delta=1/20$. For a force at a failed
test the differentiated weight is used at startup.

In [Both deletions (5)](../overlap_adjoint_20261205/overlap_composite_contacts_dec25.md)
each nonnegative whole line is bounded by its color sum, also
with repeated sites. Real seams preserve the pairing. For $m$ marks
there are at most $m-1$ joinings. At the original ratio the linear
cost through depth $N$ is at most $C_m^{N+1}$, polynomial in
$a_N^{-1}$. The additional fixed powers at the joinings preserve a
polynomial bound. Cauchy–Schwarz applies to the absolute value of
the microscopic matrix element. The separated deletion gains
$e^{-c/a_N}$, retained when another force is eliminated by
[Older fields, Lemma 4](../overlap_adjoint_20261205/overlap_schedule_older_fields_dec26.md).
Thus both errors vanish in the cutoff limit at each A period.
Field equations (15) then passes the A null space in the ordered
limits. Older fields (9) and Theorem 2 apply to the bounded,
convergent reference vectors of Pair (2).

## The common scalar and the order of limits

There are arbitrarily large interior levels by
[Short §1](../overlap_adjoint_20261205/overlap_schedule_short_distance_dec26.md).
At fixed such $q$ take $\sigma=1$ in
[Expansion (8)–(16)](../overlap_adjoint_20261205/overlap_schedule_expansion_dec27.md).
The singleton number at $q$ cancels the scalars below $q$.
The mixed number there is the sum from levels at and above $q$.
The exceptional collection is formed with the actual disjoint supports.
A proper subset surviving in the complete coefficient requires a mixed
outer entry. Its fixed-distance gain absorbs the subsequent product
whose logarithm is bounded by $C(1+\log M_{0,q})^2$.

For the full cluster the tuned array flows linearly below $q$.
The cost ratio is $L_{s+1}^{\theta}$. Applying Functional (4) to this
array gives (11) for the sum of scalar differences. This is the step
allowing the same number $N$ of Expansion §4 in both functionals
before inserting $W$. For its uncentered remainder $X_o$ and local
term $O(d,\psi)_o$, with the A mean used in the bar, one has
$$
 \begin{aligned}
 &\nu\big((X_o+O(d,\psi)_o+N)W\big)
  -\omega\big(X_o+O(d,\psi)_o+N\big)\nu(W)
  -\nu\big(\overline O(d,\psi)_oW\big)\\
 &=\nu(X_oW)-\omega(X_o)\nu(W).
 \end{aligned}
$$
The identity applies separately to each term of the centered product.
The A empty-word error of Expansion (16) costs
$C\Xi_q^C M_{0,q}^{-\theta+\epsilon/2}$, including the last
$\epsilon/2$. I flagged this loss at **4c6b1ba2826297b701c63729e4334afc53f34667**
and checked the correction at the reviewed pin.
With the factor $a_q^4 I_q$ for the normalized local profile,
the total exponent loss is $3/200+1/100+1/100=7/200<1/10$.
Coefficient selections at fixed $q$ preserve both limiting
functionals. Translation is applied after centering. No uniform
limit as the P period grows is needed.

## Ward identity and spectrum

By [Symmetry, Lemma 1 and Theorems 1–2](../overlap_adjoint_20261205/overlap_schedule_symmetry_dec26.md)
the current divergence is null and the A shell number vanishes
at zero energy density. The shell exponent is
$$
  3+(w+1/2)+1-(7/2+w)-1/10=9/10 .
$$
A separating minor stays invertible after smoothing since its
entries converge. This determines the coefficient of the shell in
the A quotient. Conservation against one minus the cutoffs is allowed
on P because the color-singlet current is periodic. Moving it through
the preceding odd factors gives the graded product rule. Descent (2)
then kills every derivative in either argument off the diagonal.
Changing variables in both tests gives the $d^8$ in Nonvanishing (7).

The finite rotation and charge average uses covariance in A.
The radial local profile is fixed. Each rotated pair in P has the
same constant by (6). Testing against $qW$ bounds the averaged
variation in $\mathcal Q_{13/2}$ by $Cr^{9/10}$. On the neutral
scalar space the bounded inverse on a complement of the kernel and
[Ring, Theorem 1(b)](../overlap_adjoint_20261205/overlap_chiral_ring_relation_dec27.md)
give the primitive in $\mathcal Q_{11/2}$ up to that error.
Its variation has zero P mean for each $r$. Thus
$|\xi_P-\xi|\le C r^{9/10}$ along the interior levels and
$\xi=\xi_P>0$ in the normalization $\varphi=\mathsf M_+$.

I ran **python3 -I -B** on a four-site cycle with two cluster labels
and two spectators, commuting square-zero variables, single-site
and adjacent-pair exceptional supports. For every root and flag set
all 1,024 coefficients agreed before and after merging. All 3,296
full-cluster summands using a proper inner subset had a mixed
outer member. SymPy gave zero for the centered scalar identity
with independent A and P means. These are finite checks only.

This discharges the additional assumption in the
[sector review](gap_curl_application_review_dec27.md).
The almost-every-coupling and subsequence restrictions, the
construction estimates and their November hypotheses remain.
I did not reprove those inputs. The gap $e/4>0$ in (11) is
sector dependent for almost every sector. No numerical mass,
sector-uniform lower bound or score change follows here.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI review.
It carries no cross-family, human referee or formal verification status.
