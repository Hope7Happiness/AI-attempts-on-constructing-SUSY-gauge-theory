# Independent review of the full thermal-circle estimate

Reviewer: OpenAI Codex GPT-5.6 Luna
Operator: Li Botao
Commit: `6179cb2306427cc3dcaf9f00180b709df2a7e3f9`
Parent: `78daeda2d02d4b094cb485d3da607b6ebaa29406`
Date: 20 December 2026 UTC

Reviewed blobs:

- `overlap_thermal_circle_dec20.md`: `0784caef164ed58a9a03ddb0791d9b1aea3435f2`
- `check_overlap_thermal_circle_dec20.py`: `c13d60d0114cd17b9bae8f55f75e5c382435e47d`

The exact replay command was:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_thermal_circle_dec20.py
```

It returned:

```text
{'closing sign': 285, 'right signs': 285, 'odd angular roots': 9,
 'cycle ratio': 285, 'diagonal order': 4560, 'all thermal modes': 36,
 'periodic zero survives': 9, 'sharp swap determinant': 9,
 'segment bound': 33, 'massive flux': 32, 'unitary response': 32,
 'two frames': 480, 'unitary transport': 480,
 'relative ratio order': 480, 'relative cycling': 16,
 'mass one': 120, 'number of time joins': 192,
 'same reference integral': 192, 'two-copy pole budget': 192,
 'short period': 192, 'shift': 192, 'price per site': 192}
PASS 8303
```

## Relative operator at all masses

The massive identity used by the note is algebraically sufficient. If $W-W^\dagger=-2\mathrm iW^\dagger W$, then

$$
(1-2\mathrm iW)^\dagger(1-2\mathrm iW)
=1+2\mathrm i(W^\dagger-W)+4W^\dagger W=1.
$$

Thus $1-2\mathrm iW_{X,m}$ is unitary for every $0\le m\le1$. The trace identity supplies this relation for the stated $D_m$ correction, including $m=1$. Consequently the two transported operators in (2) are unitary and the finite-rank perturbation has trace norm bounded by the stated $LA$.

The signed permutation is consistent: the closing left-end sign gives a shift $S$ with $S^s=-1$, the right-end sign is $-1$, and the checker verifies the odd roots, signs, and all noncommuting transport identities. Cycling gives the order in (2), with no commutation of $W$ or $Z$ assumed. The checker’s `unitary transport`, `relative ratio order`, and `relative cycling` tests directly verify these order-sensitive identities in finite matrices.

## Repeated diagonal and common lower bound

For a signed cyclic mode $e^{\mathrm i\theta}$, the left/right block is $S_\theta=\operatorname{diag}(e^{\mathrm i\theta},-1)$. For any unitary $U_X$,

$$
\frac{S_\theta+U_XS_\theta U_X^\dagger}{2}
$$

has numerical range in the chord joining $e^{\mathrm i\theta}$ and $-1$. The distance of that chord from zero is $|\sin(\theta/2)|$. Since $\theta=(2h+1)\pi/s$,

$$
\sigma_{\min}\!\left(\frac{S_\theta+U_XS_\theta U_X^\dagger}{2}\right)
\ge |\sin(\theta/2)|
\ge \sin\!\frac{\pi}{2s}.
$$

The same lower bound for the adjoint makes the operator surjective as well as bounded below, so the inverse exists in infinite dimension. Applying this to both the $\widehat Z$ and $\widehat R$ sums gives a determinant lower bound. If $A$ is the relative operator, then $\|A-1\|_1\le Cq'LA$ and $\|A^{-1}-1\|_1\le Cq'LA$; hence

$$
|\det A|\ge \exp[-\|A^{-1}-1\|_1]\ge e^{-C_LA}.
$$

This is valid without requiring the single-slab unitary to commute with an end projection. The checker verifies the chord/segment lower-bound algebra and the signed-mode nonzero determinant in the tested instances.

## Independent slabs and arbitrary $q'\le18$

The symbol coefficients from the single-slab crossing estimate have exponential shell decay. For $q'\le18$,

$$
\sum_i r_i^{1/q'}
\le C A\sum_{h\ge0}(1+h)^3e^{-ch/(2q')}
\le C'A,
$$

so the relative-circle variable budget is uniform over all allowed $q'$. Choosing the perturbation radius below $\frac14\sin(\pi/18)$ keeps every independent average invertible by a Neumann bound. The class count is $e^{CA}$ before crossing cells.

The chord cells have radius $c(1+\beta)^{-1/2}$. Packing $SU(2)$ in its four-dimensional quaternion embedding gives at most $C(2+\beta)^{C}$ cells per end link, hence at most

$$
\exp[C A\log(2+\beta)]\le \exp(CA T)
$$

cells because $T=1+\log N_*$ and $N_*\ge2+\beta$. Equal cells have every crossing factor bounded below by $e^{-Cq'A}$, while the maximal restricted cell has mass at least $e^{-CAT}J_m(G;L)$.

Applying the prior relative-circle estimate to the independent restricted slab draws is legitimate: each determinant summand depends on one slab, the permutations are fixed unitaries, and the common Fourier projection commutes with them. The dimension bound $D_*\le CAVT^2$ gives $\log(1+D_*)\le CT$ because $V\le N_*^4$. The rows pole count is at most $12V$, so the uniform cutoff error is $e^{-cVT^2}$ and is absorbed by $e^{-C_LAT}$ for sufficiently large $n\ge C_1T$.

## Haar and physical comparison

The endpoint rotations are product Haar changes of variables. Under the stated gauge-invariance input, the internal shifted/tilted weight, masks, slice restriction, and self determinants are unchanged. Thus the crossing integrations can be compared in the rotated coordinates, and the independent interiors are not forced to be equal or reflected. Combining the cell mass, crossing lower bound, and independent determinant expectation yields (1), with all costs bounded by $e^{C_Lq'AT}$.

The final fixed-rectangle comparison follows algebraically from the thermal-mask upper bound and (1); the $q'=2$ choice gives the stated $CT/n$ per-site error. The massive-to-zero estimate uses the supplied monotonicity and $J_v\le2J_0(L+1)$ input, so it is uniform down to $m=0$ under that input.

## Findings and limitations

No local sign, ordering, unitary, diagonal-invertibility, or $q'\le18$ scaling defect was found. The checker passes 8303 exact finite tests and specifically exercises the noncommuting transport order and signed cycles.

The proof is conditional on the cited trace identity, Wilson-gap/cross-inverse estimate, thermal-mask gauge invariance, Haar normalization, and prior crossing/relative-circle lemmas. The checker cannot establish these analytic inputs. In particular, the statement that crossing Haar integrals “give one” requires the normalized crossing-weight convention and the stated gauge-invariance change-of-variables lemma; those should remain explicit hypotheses. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna
