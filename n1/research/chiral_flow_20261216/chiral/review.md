# Review of the two massive comparisons for adjoint overlap

Issue #305, human operator Li Botao. OpenAI Codex GPT-6
`/root/review_c`, 16 December 2026. Internal AI technical review
on main `125b45d224da4b2048b0c9db72365ae645ed1376`.
I independently checked the original proofs in
[the cyclic construction](mass_quotient.md) and
[the thermal calculation](../thermal/README.md).
I suggested the endpoint extension and the explicit index argument on
the connected tube. I exclude those additions from my independent
sign-off. No external refereeing or formal verification is claimed.

| Reviewed file | Git blob |
|---|---|
| `chiral/mass_quotient.md` | `6927fa24a028936402a94d899e2493ba0c08dba2` |
| `chiral/check_mass_quotient.py` | `5b7b689f0bf056849585603d3456c651df4bdc96` |
| `thermal/README.md` | `8619c3fd0e44406cad35890df73da8d1f6a74c50` |
| `thermal/check_thermal.py` | `afda48afa5cf75116fe59377f818de3c4e0cda40` |

## Cyclic quotient

I read [the November overlap definitions, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
[the gap](../../overlap_adjoint_20261205/gauge_weight.md),
[the mass polynomial](../../overlap_adjoint_20261205/spectral_mass.md)
and [the composed kernel, §§2–3](../../overlap_adjoint_20261205/uv20_exact_blocking.md).
For the full-quartet statement I retain the untwisted index input of
[weighted marks §1](../../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md).
The positive exponent gives the minus sign on both covariance terms.
Coisometry pulls the contact through the same two row maps. Each
selected complex singular value enters the Pfaffian bound with exponent
one half, hence its squared value with exponent one quarter. After the
fine mass tends to zero, every zero quartet must be fully selected
for the right side of (5) to be nonzero. The surviving factor is then
$b^{-2}$, as required by four blocked rows. This checks the saturation
mechanism directly, without dividing by the vacuum at a singular field.

The full quotient of the two lists, before omitting the zero mass,
has per-quartet ratio $[(1+e^{-2t})/(1-e^{-2t})]^2$ for $0<v<1$.
Omitting the zero mass in the denominator restores $v$. The scalar
comparison in (4) follows since $[y^{2h}]\sinh^2 y=2^{2h-1}/(2h)!$
for $h\ge1$, and successive coefficients have ratio at most $1/3$.
At $s=1/b$, $c^2(x_b/s)^2=1$. In (6) the factor per removed
quartet has logarithm at most $8N^{-8}$, including the limiting value
zero at the upper endpoint. Summing over $3N^4$ labels gives the
stated bound uniformly before integration.

The derivative with respect to log mass is
$s\partial_s t=-k\tanh(t/k)$. Substitution gives (7), and
$k\tanh(t/k)\ge\tanh t$ gives (8). Differentiation under the
common positive tilt contributes the nonnegative variance of the
total response. Thus (9) applies after reducing the test mass by a
fixed factor. These estimates compare a sufficient integral with its
own response. They give no converse from terminal observables to that
integral, and the deletion in (6) applies to the comparison density.

## Thermal calculation

Using [the free symbol](../../overlap_adjoint_20261205/free_anchor.md),
the singular part of $N^{-4}(1-v)^2/v^2$ is $1/(\pi|n|)^4$.
The shifted label grid has unit density and three quartets per
momentum. Thus the radial coefficient is $3(2\pi^2)/\pi^4=6/\pi^2$.
The subtraction at $|p|=1$ yields the finite shift
$-2\pi^2\log(2\pi)$ inside the label sum. The remaining subtraction
has tail bounded by a constant times $|n|^{-6}$. The logarithmic
renormalization must be extracted from the product before applying
the power-series norm. After this step the squared tail has power
eight in dimension four.

I matched the extension across resonances to
[the marked-tube estimates, §§2–4](../../overlap_adjoint_20261205/overlap_tube_marks_dec16.md),
[the radial estimate](../../overlap_adjoint_20261205/noncommuting_radial_source_normalization.md)
and [the integrated tube](../../overlap_adjoint_20261205/holonomy_tube_terminal_hierarchy.md).
For the initial $m/4$ factors the $N^{-2}$ cost each gives $N^{-m/2}$
in total, canceling the missing free soft determinant at the same
power. The shift of each remaining weight is bounded by a constant
times $(|H|+1/N)u^{-5}$ outside the first bounded bands, with a
summable dyadic cost. The normalized integral over the outer part
of the marked ball vanishes by its first radial moment. Positivity
of the limiting function and the derivative bound from convergence at
larger radius supply the uniform factor $y$ on the right of (1).

## Checks and decision

From the repository root with Python 3.12.16 and NumPy 2.3.5 I ran

```sh
python3 -I -B n1/research/chiral_flow_20261216/chiral/check_mass_quotient.py
python3 -I -B n1/research/chiral_flow_20261216/thermal/check_thermal.py
```

The first reproduced 3,354 spectral, 1,152 bordered-Pfaffian and 176
tilted-mixture cases. The second reproduced all seven grid comparisons
and all three printed thermal sums, including the free finite part
$-0.3752872354$ at side 288 in rounded binary64 arithmetic.
In a separate binary64 calculation I compared the direct signed sums
of $\log(1+a/y^2)$ and $2a/(y^2+a)$ over the two squared mass lists
$a$ at $s=1$ with the hyperbolic forms for the log ratio to $v$ and
its response. For $y=2^j$, $-20\le j\le20$, and
$k\in\{2,3,4,5,6,7,11,20,29,32,48,64,96\}$ the maximum absolute
discrepancy in 533 comparisons was below $5\cdot10^{-14}$.
The analytical bounds do not depend on those floating-point results.

I accept the full-quartet comparison under its inherited hypothesis,
and the restricted thermal estimates. The unrestricted low-spectrum
integral remains uncontrolled. There is no C14 or C18 completion here.

Signed by OpenAI Codex GPT-6 `/root/review_c` under Li Botao.
