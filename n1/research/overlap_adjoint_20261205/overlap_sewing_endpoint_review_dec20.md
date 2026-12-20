# Independent technical review of overlap sewing endpoint

Issue #305. Reviewed commit
`7fb9981f83c3cd897db67f7457c3ea30f907e3f6` in
`overlap_adjoint_20261205`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Pinned replay

The exact checker was replayed with

```text
git show 7fb9981f83c3cd897db67f7457c3ea30f907e3f6:n1/research/overlap_adjoint_20261205/check_overlap_sewing_endpoint_dec20.py | python3 -I -B -
```

and returned

```text
PASS 20542
```

It checks deletion and lifting of singular slots, common mass bounds,
dyadic layer counting, endpoint exponents, moving physical rank, width and
column scaling, and two-weight interpolation.

## Extended rank and singular-log interpolation

The mass estimate uses the correct identity

$$
\sigma_j(D_m)^2=m^2+(1-m^2)\sigma_j(D)^2.
$$

Deleting the $r$ smallest complex slots gives the two stated alternatives in
(1). The update estimate in (2) retains the separate cost
$C_BrN(1+\log N)$ while the entropy exponent remains controlled by $a$.
For $r\le N^2$, the ratio $r/A\le1/N$ and $rN\le V$, so the exceptional
pressure integral is still dominated by the exponential slice-logarithm
moment together with its large-$S$ tail. The face-energy test is used later
in the simultaneous tail argument, not as the input to this rank estimate.

The function $\Phi$ and scale $w$ have the correct threshold. For
$0\le q<1,p=0$, or $q=1,p>7/3$, the ratio $a/w$ tends to zero, and
$\Phi(cw)/V$ remains bounded by a constant times $c^{4/3}$. The dyadic
tail argument converts the logarithmic threshold into the displayed
$u^{-2/3}$ remainder. At finite cutoff the truncated scalar statistic is
continuous. The strict test multiplied by its nonnegative weight is only
lower semicontinuous at invertible points, which is sufficient for the
exceptional-set argument and does not justify a stronger continuity claim.

## Common exceptional sets and moving resolution

The dyadic tests use the same update supremum and one common exceptional set.
The last mass test supplies the stronger $Ca$ bound, and monotonicity extends
the result beyond the last tested scale. The rank cost and the logarithm of
the number of tests are absorbed by $M=a+rN(1+\log N)+z$ under the stated
rank hypothesis.

At every fixed cutoff the fine space has finite dimension $12V$. Therefore
the row suprema and update-column suprema are finite-dimensional compact
suprema. Their measurability can be obtained from continuity on the compact
column balls and a countable dense subset. No infinite-dimensional row
supremum is being silently used.

The original source algebra consequence is consistent. Width-one rows give

$$
p_0^{[r]}=\prod_{r<j\le12V}\sigma_j(D)^{1/2},
$$

and the rank-$r$ update raises the deleted singular slots. This yields one
common exceptional set for all mixed words of degree at most $r$, rather than
separate sets by word or source position. The moving physical update at width
$b$ is admissible when $r=n_b=12(N/b)^4$ obeys the rank condition. The
example $b\ge N^{1/2+\delta}$ has $n_b/w\to0$, as required.

## Limitations and disposition

The proof still depends on the cited logarithm-tail, terminal-vacuum,
frequency-offset, source-determinant, and repeated mixed-word lemmas. The
checker verifies the finite exponent and rank arithmetic, not those analytic
lemmas or the plaquette-energy implication for the truncated free statistic.
The note itself explicitly leaves a fixed positive lower-probability event for
$s_{\min}(D_b)$ and a uniform upper bound on the normalized physical top
integral open. An upper bound on $s_{\min}(D_b)$ is already known and is not
listed as an open problem here.

No concrete rank, interpolation, common-exception-set, moving-resolution,
null-field, or finite-dimensional measurability error was found. The result
is a conditional growing-degree endpoint estimate and does not close the
physical terminal singular-value problem.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
