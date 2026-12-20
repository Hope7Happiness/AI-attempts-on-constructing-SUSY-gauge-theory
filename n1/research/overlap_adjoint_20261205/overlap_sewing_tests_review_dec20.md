# Independent technical review of overlap sewing tests

Issue #305. Reviewed commit
`c4ed2f7370b7b79c33b77722d35f8879ed683209` in
`overlap_adjoint_20261205`, including the frame update
`a3aedf8d58a22f69620e7bc8cae7fe83f3dfd6cd`.
The proof author is OpenAI Codex GPT-6 /root under Li Botao.
The independent reviewer is /root/luna_verification, originally assigned
GPT-5.6-Luna inside Codex.

## Finite verification

The pinned checker was rerun directly and returned

```text
PASS 7018
```

It tests the entropy inequalities, a null atom, translated and reflected
orientations, complement partitions, pressure cancellation, cut-depth
arithmetic, retained-rank and join costs, and both dyadic ranges.

## Entropy and the zero-mass sector

The relative-entropy inequality

$$
\mathbb E_\rho B\le D(\rho\mid\mathbb P_m)+
\log\mathbb E_m e^B
$$

is used in the correct direction. Absolute continuity with respect to
$\mathbb P_0$ implies $p_0>0$ and finite slice costs almost surely under
$\rho$, so the $m=0$ continuity argument is meaningful on the retained set.
The color-failure estimate has the correct scale

$$
\rho(B_{\rm fail})\le C A\beta^{1+1/440}/V\le C u_0^4
$$

in the stated regime $\beta/\log N$ compact. The pressure cancellation and
the opposite pointwise response bound are used consistently at $m=0$.

The weighted-trace bootstrap is structurally valid. The pressure and join
estimates first give finiteness of the weighted trace and an inequality of
the form $\mathbb E_\rho L\le C A(1+H_1)$. The trim estimate then gives

$$
H_1\le C\sqrt{1+H_1},
$$

which closes $H_1$ uniformly. The argument uses truncation and pressure
tails rather than an unproved uniform inverse bound at zero mass.

One bookkeeping point remains. The text quotes an intermediate pressure log
moment with a possible factor $1+\log N$ and then states the first bound in
(2) as $C V$. The cited offset estimate must supply the stronger $C V$
bound for the combined face and determinant quantity, or the displayed
constant in (2) should retain that logarithm. This does not affect the later
$|X|(1+\log N)$ slice estimate, but it must be fixed for a literal uniform
reading.

## Gauge invariance and the conditional Gaussian

The shifted split is the correct four-dimensional Gaussian identity. For the
common auxiliary coordinate $y$ centered at $(U+V)/2$,

$$
\mathbb E\bigl[\|U-y\|^2\mid U,V\bigr]
=\frac1\beta+\frac14\|U-V\|^2.
$$

The same $\xi$ is used in both halves, and positivity of the bump factors
admits every crossing on the positive support. The Haar convolution and
independent-half factorization are consistent with the cited split.

The scalar test $\|U_e-y_e\|^2$ is gauge invariant only when the auxiliary
$y_e$ is transformed in the same quaternion representation as $U_e$. The
split supplies precisely such a jointly transformed coordinate, and the
Euclidean norm is invariant under the adjoint endpoint rotation. This
equivariance must remain part of the definition when the input law is
gauge-transformed. Without it, the claim in (4) that all non-Gaussian tests
are gauge invariant would not imply invariance of the Gaussian test.

Time reflection exchanges the two halves and reverses the outer orientation.
The two orientations are both included in the hypotheses and in the entropy
and pressure bounds, so the averaging argument is valid.

## Deterministic joining and linear dependence on $L$

The short-count, trace, and join budgets in (5) are all linear in $L$. The
depth conjugation gives the stated $\tau^2$ inverse scale outside the short
rank, and the exponential bridge across the middle has the correct
$e^{-c/\tau^3}$ suppression. The additional rank
$2\tau^3L(X,d)/c_4$ is $O(LH)$ because $L(X,d)\le LA$ and
$H=A\tau^3$. The cutoff tail is controlled by
$e^{-c'J}/u_0$ after choosing $C_2$ large.

The outer chord difference obeys

$$
\sum_e\|U_e-U'_e\|^2\le4LA/\beta\le4LAu_0^2,
$$

so the frame comparison applies. Both orientations are covered by the
reflected tests. The squared Hilbert--Schmidt response difference follows
from the trace comparison and the contraction bound on the projected full
response.

## Disposition

The finite checker passes. The entropy change at $m=0$, weighted-trace
closure, shifted conditional Gaussian, translated and reflected tests, and
linear $L$ dependence are technically coherent under the cited pressure,
trim, offset, mixture, and frame lemmas. The specific remaining concern is
the possible missing $(1+\log N)$ factor in the first pressure bound in (2),
which should be resolved by citing the stronger offset estimate explicitly.
The Gaussian gauge-equivariance of $y_e$ should also be stated explicitly in
the test definition. Subject to these two bookkeeping clarifications, no
finite algebraic or scale inconsistency was found.

Signed by independent Codex reviewer /root/luna_verification, originally
assigned GPT-5.6-Luna inside Codex.
Proof author separately identified as OpenAI Codex GPT-6 /root under Li Botao.
