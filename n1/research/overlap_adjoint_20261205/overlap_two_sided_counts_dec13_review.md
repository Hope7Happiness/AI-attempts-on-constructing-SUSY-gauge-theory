# Scope review of the positive-mass overlap comparison

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18. Input
**d835acd92f2a99c03047687a6575687e7d0065c0**.
13 December 2026, Los Angeles. Li Botao, operator.
Internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`
of [the proof by OpenAI Codex GPT-6 `/root/overlap`](overlap_two_sided_counts_dec13.md)
at Git blob **0eeb6135d6be34c96628ee3cb760d2d26f2ae571** and
[its diagnostic](check_overlap_two_sided_counts_dec13.py)
at **81f2949dccbf55ebf315621d30da5c3b6485154b**.
The variational completion and modified mark test are the author's.
I proposed the optional entropy refinement in §3 and authored the
separately reviewed [geometric input](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md).
Those contributions require separate review.

## Operator and variational error

I checked the collar and thermal domains against
[the free estimate](../joint65_20261211/joint_projected_residual_dec12.md)
and the [November polar identities](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The Hermitian sign squares to one. Normality of $D$ follows from
unitarity of $2D-1$, and
$D+D^\dagger=2D^\dagger D$ gives
$B_m=m^2+(1-m^2)D^\dagger D$ with spectrum in $[m^2,1]$.
This argument retains every quartet. The gap in (3) is at the
test mass, independent of the mass in the probability law.

On a list through absolute eigenvalue $q$ the geometric residual
cost is $C Vq^4$ before division by $m^2$. On a dyadic band
above $q$ its bound $CVq^2 t^2$ is divided by $t^2$. There
are at most $C(1+|\log q|)$ bands, so the two terms in (3)
have the required powers. By Hermiticity the cross term in
$\|A^{-1}-AY\|_{\rm HS}^2$ is exactly
$-2\operatorname{Re}\operatorname{Tr}Y$ even when $Y$ is nonnormal.

I compared (4) with
[the variational form §§3–5](overlap_variational_counts_dec13.md),
blob `1af1e364563d6ac58782112b98aec6d471d609f7`.
The constant term in $B_m$ has zero symmetric-form defect.
On the shifted grid the derivatives of each dyadic piece of
the free reciprocal retain the stated upper bounds, as the
new denominator is at least $c(m^2+h^2)$ on the scale $h$.
The commutator cancellation in that proof uses only the even
free kernel and first differences of its inverse. Thus it
bounds the absolute variational error, which is important
for the upper bound.

In $AY-K$ the commutator term costs $Cq^2$ per column per
dyadic shell through $1/q$. The short cutoff is supported at
graph distance at most $1/(2q)$, so the rest is exponentially
small. For the difference of cutoffs the squared free inverse
tail sums $C R^{-2}$ over radii from $1/(8q)$. The first
term uses the same exponential convolution as the variational
form. Finally $A_{\rm f}G_m=A_{\rm f}^{-1}$ gives the claimed
decomposition column by column with both cutoff conventions intact.

## Probability and erasure

The sea and coefficient moments in
[coefficient laws (2)–(3)](overlap_coefficient_laws_dec13.md),
blob `cfe0608166ac0852715f81b19fdab8077ea3b58b`,
absorb the exceptional pure probability for all specified laws
since $\beta^{-221/220}/q^2\to0$. The factor $m^{-2}$ on
exceptional links is paid for even at arbitrarily small test
mass by the $q^4/m^2$ term. A quartet contributes
$4(1-m^2)r_m(v)/m^2$ to the trace after subtracting four.
Consequently the mean error in the common tilted interval is
$Cj e_j$, and $j e_j\ge Vq^4\ge\sqrt{3V}$ eventually.
These bounds suffice for the two displaced means in
[adjacent counts §3](overlap_adjacent_counts_dec13.md),
blob `c325d380806401cabe2d798b04bd8e2afb7a19ce`.
The argument compares densities on the good event and charges
each exceptional probability separately, avoiding division
on a null coefficient. The entropy refinement at integer
mean uses concavity of the piecewise linear interpolation of
$\log a_k$ on the unbroken support only.

I checked (5) against the [joint erasure law](overlap_mark_erasure_dec13.md).
For a chosen label $(1-v_i)d_i=v_i w_i$ also at zero and one,
while $1-d_i$ is exactly the displayed nonnegative rational
function. Thus the undivided identity for the remaining set
holds before normalization even when success on a field has
probability zero. The free loss summed up to singular value
$q$ costs $C V q^2$ by the inverse-square sum, and above it
the shells sum $C Vq^4/R^2$ to the same order. Removing
$j+k$ weights costs at most $2(j+k)/q^2$. The exponential
exceptional probability absorbs the full deterministic majorant
since $k\le C/\varepsilon$. Finally $d_i\le2d_i(q)$ and
$d_i(q)\le v_i/q^2$ prove the stated necessary threshold.
The reverse implication follows from $d_i\ge d_i(q)$.

## Finite evidence and conclusion

I ran `python3 -I -B check_overlap_two_sided_counts_dec13.py`
under Python 3.12.16. All 18,338 checks passed.
Separately, I evaluated 24,576 exact comparisons of undivided
erasure sums for all ordered four-tuples of squared singular
values in $\{0,2/9,4/7,1\}$, every remaining set and legal
positive number erased, and $q=1/2,1/3,1/4$.
I also checked $81j\Pr(J=j)^2\ge1$ on 1,364 count laws
given by one through five complementary pairs with first
probability in $\{0,1/9,1/2,4/5\}$, taking all ordered lists.
These are finite calculations without gauge integration.

I accept the two-sided comparison at **positive test mass**,
the stated adjacent-law estimates in their density range,
and the conditional erasure comparison. The missing lower
bound on first-mark acceptance and the massless terminal
normalization remain open. No scientific assessment change,
formal verification or external human review is asserted.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao.
