# Review of the iterated Wilson transport bounds

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, C14/C18 at B08.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
for the separate overlap estimates. Project input
**d835acd92f2a99c03047687a6575687e7d0065c0**. Li Botao, operator.
13 December 2026, Los Angeles. Independent internal AI review by
OpenAI Codex GPT-6 `/root/overlap_review` of the
[proof by `/root/wilson_review`](wilson_iterated_transport_dec13.md)
at Git blob **39a4a226476f115a47c27bcb87b40091df1b7578** and the
[diagnostic](check_wilson_iterated_transport_dec13.py)
at Git blob **8070f9676008fac99ae0288190bc2f844b0a89b9**. The companion inputs here are
[wide rectangles](wilson_wide_rectangles_dec13.md),
[smoothed transport](wilson_smoothed_transport_dec13.md) and
[inner slopes](wilson_inner_slopes_dec13.md).

## The rectangle estimates

In the quaternion identity, multiplying out the next link on the
right keeps the prefix difference to the left of both insertions.
The sum of the two-insertion absolute products is bounded by
$S^2/2$. The formula on each suffix then bounds its linear term
by $P(1+S^2/8)$, which yields the second bound in (3). On good
paths the singleton tests give $S\le d\sqrt{L\log\beta/\beta}$
and the remaining tests give $P^2\le Ld\log\beta/\beta$.

I checked the use of the [strip bound](../joint65_20261211/joint_strip_law_dec12.md)
at blob `0463a455ae4b7f3692359626d6d3490d8b8326c0`.
Reversing the two axes maps disjoint elementary faces to disjoint
increment coordinates once a cut is selected. Only the chord is
identified across gauges. The cut can be chosen for each specified
set of subintervals because their total number of covered cuts,
with multiplicity, is at most $d|I|$. Each retained Gaussian
integral has cost $(1-1/2)^{-2}=4$ in four real dimensions. The
resulting $\beta^{-L|I|/8}$ pays for the interval choices.
No independence of the different strips under the gauge law
is invoked.

Clipping at $1+1/d$ preserves a uniform bound on products,
and the expectation factors since different Gaussian blocks
are independent in the feature integral. For the random bad-path
cost the coefficient of each elementary squared increment has
order $|t_j|d$. After the second Cauchy–Schwarz inequality the
small tilt constant permits the Gaussian moment, whose log cost
per selected path is at most $C d/l$. Repeating the tilt on the
$l$ gaps gives the stated linear coefficient
$\sqrt{d^3l}(\log\beta)^{3/2}/\beta$. Thus the coloring loss occurs
once in converting the integrated moment to (5).

## Transport, pressure, and scope

The fixed-depth recursion (6) subtracts $F_{i+1}(v)$ in a
signed average of total mass zero. Each descent costs a factor
bounded by $C_p w_{i-1}/w_i$ and the product before stage $i$
is bounded by $C'_p/w_{i-1}$. For a displacement in the support
of a tent the next stage satisfies the corresponding distance
condition. Because the depth is fixed, the cumulative shift
$C_p r^{1-1/p}$ gives comparability with $r$ when $r$ is large,
and all remaining radii are bounded in terms of $p$. This
justifies averaging at fixed displacements in (7). In (8)
one merges the runs before counting rectangles, so the largest
short side is bounded by $C_p r^{1-1/p}$.

For the first trace the last sum converges at the claimed cost
since $1-1/p-2p/(2p+1)<0$. Below $R=1/v$ the leading residual
shell sum has ratio $2^{1/(2p)}$ and above it the ratio is
$2^{-1+1/(2p)}$. The additive $q$ per shell is absorbed at
fixed $p$. At $v=q$, $\beta^{-1/2}v^{1-1/(2p)}=q^2$, and
the inverse trace above $q$ sums a positive power $v^{1-1/p}$.
These comparisons need no massless inverse in the count.

I checked the real positive tests, moment losses and free Taylor
comparison against [cap slopes](wilson_cap_slopes_dec13.md),
[compact pressure](wilson_compact_pressure_dec12.md), and
[quartic comparison](../joint65_20261211/wilson_quartic_dec12.md).
The positive anchor has $a_0=\beta^{-(2p-1)/(2p+1)}$.
For fixed $p$ the complement cost is smaller than $V q^2$
and the secant width is smaller than $a_0$ by a vanishing
factor. At November QCD commit
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7` I read
`Disk.Valid` and the harmonic-kernel argument for `Disk.harnack`
linked in §6. The normalized quotient has every closed-core
zero removed before invoking the fifth-power bound.
The [residual disk proof](wilson_residual_disks_dec13.md) only
needs the indicated slopes under the real shifts since the negative
band has size at most $cg^2$. These shifts are smaller than $g^2$ by
a vanishing factor. The source bounds retain the row and separation
hypotheses of that proof.

**Verdict.** Accept the stated fixed-$p$ results. They leave the
physical Ward sign and critical tuning open. I separately author
a geometric variant requiring its own review. No extrapolation to
a growing $p$ is used here.

I ran `python3 -I -B check_wilson_iterated_transport_dec13.py`
under Python 3.12.16. All 19,146 finite checks passed, including
891 ordered-product and 5,764 reversed-cut checks. This is a replay
of the author's diagnostics, with no evaluation of a physical
integral, formal proof or external human review.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
