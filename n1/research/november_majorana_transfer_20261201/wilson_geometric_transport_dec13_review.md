# Review of logarithmic endpoint averaging and signed pressure

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
Wilson–Majorana B08/C14/C18. The two spectral estimates also apply
separately to [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
adjoint overlap. Project input **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. Internal AI review by OpenAI Codex GPT-6
/root/wilson, 13 December 2026. The new proof is by OpenAI Codex GPT-6
/root/overlap_review. I supplied the earlier one-step argument,
suggested the short-step and secant clarifications in this review,
and checked the independent geometric construction.

- [Geometric argument](wilson_geometric_transport_dec13.md)
  **fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
- [Exact tests](check_wilson_geometric_transport_dec13.py)
  **4608921ab24220745e109042aeb70b206f4283d5**.
- The preceding [iterated argument](wilson_iterated_transport_dec13.md)
  **39a4a226476f115a47c27bcb87b40091df1b7578**.

## Why the logarithmic depth works

I checked the paired kernel argument at the new side bounds directly.
With $d\le D_*\sqrt\beta/\log\beta$, $l\le D_*\sqrt\beta$, the sum of
single-step errors in a good gap path is at most
$D_*\sqrt{L/\log\beta}$ in the notation of the iterated proof.
The midpoint bound requires $S\le1$ eventually, and the clipping
remainder is smaller than every fixed negative power by
$\beta/d^2\ge (\log\beta)^2/D_*^2$.
Each subinterval uses the original elementary faces after
interchanging the two axes. Disjointness is preserved, and a cut
chosen after fixing the witnessing subintervals retains at least
half. The interval choices cost at most $D_*^2\beta$ per path.
The final deterministic multiplier is bounded by $D_*^2$.
This verifies (3) with uniform constants and the stated failure
probability.

Independent intermediate centers permit telescoping the weight
change **one coordinate of the path at a time**. The coefficient
difference at one vertex sums to zero with the bypass path held
fixed. Its total variation is at most $C/w_i$ and the absolute
weights summed over all other vertices cost one. Thus there is
no product of constants over the growing number of levels.
If both consecutive widths are one at both endpoints, the two
intermediate positions collapse onto the endpoints and the
bypass is exact. The final jump has ratio $r/W\le1+3\log\beta$.
Consequently the square-root area contributions sum at cost
$C\log\beta/\sqrt\beta$, and the root-mean-square exceptional
contributions at cost $C r q/\sqrt\beta$ apart from the exponentially
small tail in the threshold. For the trace, an appended endpoint
can leave one extra junction across the unit step, costing an
area bounded by $Cr$. This fits $CWr$ as $W\ge1$.
Expanding the two path averages independently legitimizes the
real orthogonal trace identity without using an inverse of the
averaged transport.

## Errors and gap dependence

The first trace in (7) receives a term from the two overlap
defects even at radius one. I obtain
$C_B(\beta^{-1}\log\beta + T^2 q^2/\beta + q^2
+q^2\log\beta/\beta)$ for the shell sum, sufficient at
$T^2=\beta$. For (8) the split at $vR=1$ needs a strictly
positive exponent on the small shells. The $3/2$ power gives
$\sum_{R<1/v} qv^{3/2} R^{1/2}\le C qv$ for dyadic $R$.
The upper shells cost $Cqv$, and even summing $q/\sqrt\beta$
once per shell adds at most $Cq^2\le Cqv$. No additional
logarithm enters the low spectral count. The list at threshold
$t$ counts all spin and color slots and includes exact zeros.
For the trace the low contribution needs the actual gap $u$,
and the remaining terms sum by $\sum_v q^2v\le C q^2$.
The same free diagonal and the two nonunitary intertwining
identities used in the single-step proof apply unchanged.

## Signed mass and source domains

I checked that the pressure test did not require a strict
little-oh estimate on the pure second-moment log. Its bound
is $C V q^2$ with $C$ independent of the selected failure
exponent. Taking $B_0$ larger than that fixed coefficient
and the all-field insertion costs before fixing the good-event
constants leaves the needed anchor probability. Before specializing to (9), the
complex spin weight retains site diagonality,
the color identity, and the original charge skew relation
of [the signed insertion calculation](wilson_signed_shift_cost_dec13.md).
Its upper bound at $a'=M/\beta$ is $C_M V(\log\beta)^2/\beta^2$.

At $m=a'=a$, the vacuum insertion factor in (1) of that
calculation and $s=1$ cancel the positive anchor density.
The centered free linear term agrees with $\gamma(z-a)$.
This yields (10) and the upper bound on the real axis.
The supporting tangent for the original signed pressure
at the positive anchor yields the lower bound to the same
order $V a^2$. Real secants of width $a/4$ then fit in
$|x|\le3a$ and yield the asserted slope, independent of
proximity to any complex zero. I checked the November
Disk.Valid and Disk.harnack hypotheses as in the inner
slopes proof. The product factor normalization uses the
closed core and the exponent after restoring the prefactor
is $-5CVa^2+CVa^2=-4CVa^2$.

For (11), $V a r=2048\kappa$ at the stated real test radius
and $V r^2$ tends to zero. The all-spin result still requires
the one-sided mass condition and the original separation,
row and derivative hypotheses. Neither the disk nor (9)
gives a cutoff-independent physical sign margin. No physical
mass tuning, overlap pressure transfer or score change follows.

I checked separately the thermal bound I suggested for the
larger interval $m\ge-a/2$ inside the stated upper cap.
The ratio $r/a=\kappa/(V a^2)$ tends to zero, so both real
shifts remain in the slope interval. The centered analytic
partition has constant coefficient one and vanishing linear
term. Its outer modulus is at most $e^{1/2}$ by transfer
positivity with Schatten Hölder. Thus on the inner quarter
the modulus is at least $1-2(1/4)^2/(1-1/4)=5/6$.
This is precisely the hypothesis for the fixed-order
[physical sheet estimate (7)](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
including its spatial normalization and collisions. The
positivity pertains to this thermal transfer. Extension to all
spin signs still needs the hypotheses of (11).

I ran `python3 -I -B check_wilson_geometric_transport_dec13.py`
in the packet directory. All 34,708 exact finite assertions
passed, including the noncommuting path and inactive-width
cases. I accept (1)–(11) and the separate thermal consequence
with their stated quantifiers. This internal review does not
supply a formal verification or a numerical physical gauge integral.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
