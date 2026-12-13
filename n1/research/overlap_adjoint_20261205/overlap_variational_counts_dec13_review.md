# Independent review of the variational overlap bound

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
C14 and C18. 13 December 2026, Los Angeles.
OpenAI Codex GPT-6 `/root/wilson_review`, distinct from the proof
author `/root/overlap`. Human operator Li Botao. I authored the
fixed-depth transport input, which has its
[own independent review](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13_review.md).
This review covers the new argument using those input estimates.

Input main `d835acd92f2a99c03047687a6575687e7d0065c0`.
Reviewed Git blobs

- [Proof](overlap_variational_counts_dec13.md) `1af1e364563d6ac58782112b98aec6d471d609f7`
- [Checker](check_overlap_variational_counts_dec13.py) `c6d0ca78261c9aacc8c386e1e2511a2e38ad0aca`

## Quartet weights and the order of operators

I used [coefficient laws (1)–(3)](overlap_coefficient_laws_dec13.md)
`cfe0608166ac0852715f81b19fdab8077ea3b58b`. The massless
field polynomial has $3V$ quartet factors. Diagonalizing $B$
in $\operatorname{Tr}(BYY^\dagger)$ gives a row penalty
$v_i\|Y^\dagger u\|^2$, also for nonnormal trial matrices.
For $v_i>0$ subtract $v_i\|Y^\dagger u-u/v_i\|^2$ from
$1/v_i$. This gives exactly the row contribution, with no
factor from the number of columns. Every positive monomial
marks every zero quartet. The remaining linear terms over marked
rows sum to at most $8j\|Y\|$ before division by four. Each
next monomial has at most $j+1$ positive predecessors. This
checks the direction of (2) on fields where some $p_{2j}=0$
as well as on fields with positive vacuum.

I read the November [Wilson shifts](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L49)
and [safe sign and overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
[collar bound (2)](plaquette_low_mode_count.md) and
[contour bounds §§2–3](../joint65_20261211/transported_resolvent_dec12.md)
`29b4b06c515540e9473371e487e814a2859debd6`.
In the partial color trace the term linear in the hop discrepancy
is $(u(z)-u(x))/2$ times the free spin hop plus the squared
discrepancy term, by reality of the adjoint transports. With the
same complex spectral parameter on both sides,
$Q^\dagger R=R_{\rm f}Q^\dagger+R_{\rm f}E^\dagger R$.
Then $R_{\rm f}[H_{\rm f},u]R_{\rm f}=R_{\rm f}u-u R_{\rm f}$,
which gives precisely the half sum in (4). The two remaining
errors each involve two hop defects. Exponential decay on both
free factors handles the neighboring weights and the middle
interacting resolvent needs only a uniform norm. Constant spin
multipliers preserve this estimate. The identity part of the sign
integral is exact because the same $u$ occurs in both terms.

## Smooth cutoff, powers and probability transfer

The [free symbol §1](free_anchor.md) is scalar for $B_{\rm f}$
and has a quadratic zero at the origin only. In (5) I checked that
multiplication by $e^{ik_\mu}-1$ gains one power of the dyadic
radius even after finitely many differences. The smallest excised
ball contains no thermal sample. In (6), the local lift that
centers the displacement fixes a common spin sign on both small
jump products. Evenness pairs $z$ with $-z$ before summing in
$x$, so $u(x)$ need not vary slowly. The two Taylor errors cost
$|z|^2L^{-2}L^{-2}$ and $|z|L^{-1}|z|L^{-3}$. The second moment
of the exponentially bounded kernel is uniform. Multiplying by
the $K L^2$ column sum yields $K L^{-2}$ as claimed.

I checked the [geometric input §2, (5)](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
and the [fixed-depth alternative (7)](../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md)
at threshold one. For the geometric input the squared free
column cancels the $R^4$ counting power, leaving $K q^2$
per dyadic shell. The fixed-depth estimate needs the smaller
support used in §5. Euclidean radius $2L$ gives graph radius at
most $4L\le1/(2q)$. Beyond $r=1/q$ exponential decay covers the
rest, and $\beta^{-1}q^{-1/p}=q^2$ exactly in that case.
The factor $\operatorname{Tr}G/(4V)-3=\alpha_N$ includes all
three adjoint colors. In (2) the marked penalty after division
by $V$ is bounded by $K(j/V)L^2$. At $j=0$ this vanishes
and $L^{-2}=64q^2$. Cauchy–Schwarz pays for the
exceptional set since $\beta^{-221/220}/q^2\to0$ in both cases.
This uses only the probability of that set in the denominator
law. No division at a vanishing field coefficient occurs.

## Verification and scope

I ran `python3 -I -B check_overlap_variational_counts_dec13.py`
under Python 3.12.16 in the containing directory. All
27,769 exact checks passed, including 112 resolvent checks.
In a separate rational calculation I also checked (2) in 1,344
cases, with three quartets independently valued in
$\{0,1/11,3/4,1\}$, all $j=0,1,2$ and trial matrices with
constant diagonal in $\{-3,-1,0,2/7,1,3,11\}$, third superdiagonal
$-2/7$, first subdiagonal $5/8$ and all other entries zero.
The row and column sum estimate used the absolute diagonal
value plus $2/7+5/8$ as a norm bound. These checks are finite
diagnostics. The analytic argument supplies uniformity in the
volume. No formal verification was performed.

I accept (1) and its fixed-depth alternative as one-sided estimates
for the stated physical coefficient ratios. The upper susceptibility
and the required uniform terminal comparison remain unresolved.

Signed by OpenAI Codex GPT-6 `/root/wilson_review` under Li Botao.
