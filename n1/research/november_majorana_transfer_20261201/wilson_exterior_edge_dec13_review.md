# Independent technical review: Wilson exterior edge

Issue #270, Wilson--Majorana C14/C18 at the B08 interface.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

The adaptive-row, odd-list, spin-comparison, and spectral-weight arguments are accepted conditionally on the three Wilson inputs. The norming-functional construction does handle arbitrary adaptive row ranks without a dimension-dependent constant: at each link it selects a dual unit functional at the current maximizing value, and the polynomial degree remains bounded link by link.

The phrase “Both estimates” immediately after (1) and (2) refers to those two displayed bounds. For any measurable gauge coefficient $q$ with $|q|\le1$, multiplication decreases their left integrands pointwise:

$$
\sup_r|qJ(r)|=|q|\sup_r|J(r)|\le\sup_r|J(r)|.
$$

The denominator remains $Z_\eta$, so (1) and (2) remain valid. The later exceptional-event comparison (3) explicitly assumes a polynomial $J$ and is not being applied to $qJ$. Thus the arbitrary-measurable coefficient statement is valid for (1)–(2), while (3) has the stated polynomial restriction.

## Immutable pins

Input main: `2d52866867a67410928b43a1cee60bc93e99553d`.

Reviewed proof commit: `c68eab48b803799c70382522d9c06c698604b898`.

Parent: `92c32109dbac53cd9f26ae89375b65ba4d71eb1f`.

Reviewed tree: `69b13e276cd4211f3c599b37b53735183b28ccd1`.

The target commit adds only the exterior-edge proof and checker. `git diff --check` against the parent and input main is clean.

$$
\begin{array}{c|c}
\text{object}&\text{blob}\\ \hline
\texttt{wilson\_exterior\_edge\_dec13.md}&\texttt{f3d78af4382a42ef9dcbe48d0dbc83b989024a2d}\\
\texttt{check\_wilson\_exterior\_edge\_dec13.py}&\texttt{d61f68ea35c88deeff1c9156551cf0768d7cc511}
\end{array}
$$

## Prior Wilson input pins

$$
\begin{array}{c|c|c}
\text{input}&\text{proof blob}&\text{checker blob}\\ \hline
\texttt{wilson\_angular\_moment\_dec13.md}&\texttt{8c61d191f92e930d7d02bc487107a062a5aeb294}&\texttt{55d37ae032a155ee881165f2b88b2dcca1ab5dd5}\\
\texttt{wilson\_covariant\_edge\_dec13.md}&\texttt{be16e92015dd5c80f91023adca936f9ce0fb6647}&\texttt{8f1b6d8c4b2359642d0c5683601472ce347a3806}\\
\texttt{wilson\_shifted\_winding\_dec13.md}&\texttt{c8815192cf1f7bee3da09a3f96e0fa79f205287f}&\texttt{d0bbc3f6d0a37a2b6bbd03ce0fc57680ed1c0c8f}
\end{array}
$$

The angular proof is commit `eff60933194d9f215e877e6e050a39ab2c395ea3`. Its original checker blob was `0c260787ad9770ccc68ef4b3d8a24bf48fe14dfa`; the corrected Pauli-frame checker is commit `94ad4963` with blob `55d37ae032a155ee881165f2b88b2dcca1ab5dd5`. Both return 15,820 assertions. The covariant-edge input is commit `3a968abefd65e6506df0d61e4e39910dbf1708f1`.

## Checker replay

The pinned checker was extracted from the reviewed commit and run with isolated Python. It returned:

    Wilson exterior edge: 122262 exact assertions

The prior input checkers returned:

    Wilson angular moment: 15820 exact assertions passed
    Wilson covariant edge: 84039 exact assertions passed
    Wilson shifted winding: 96722 exact assertions

The current checks cover the Wick interpolation, arbitrary odd-list sizes in finite tests, cyclic seam distances, normalization factors, and the two-weight spectral inequality. The pointwise coefficient extension in (1)–(2) is immediate from the displayed supremum inequality; (3) remains a polynomial-array assertion.

## Adaptive norming-functionals and ranks

For a finite-dimensional array of all ordered $2h$-row coefficients, the pointwise supremum over unit rows is a norm or a seminorm after quotienting its common kernel. At a nonzero value, a dual unit functional attaining the norm exists by Hahn--Banach. Holding the exterior and the link origin fixed turns this functional applied to the array into a scalar quaternion polynomial of degree at most four in that link. The scalar angular estimate therefore applies, and the norm dominates the scalar modulus at every other link value.

At a maximum of the norm, the same functional gives the small-link lower integral. The coefficient argument costs $g^{11}$ uniformly and does not depend on the array dimension or on the rank $h$, even when $h=6N^4$. Thus adaptive row choices after observing the links are covered by the pointwise norm, and the odd-list family with a support restriction is a fixed finite-dimensional seminorm.

This validates the adaptive-rank part of the proof for polynomial coordinate-minor arrays. It also leaves (1)–(2) valid after an arbitrary measurable factor of modulus at most one, because those two bounds contain the pointwise supremum and retain the denominator $Z_\eta$. The polynomial hypothesis is needed only for the exceptional-event estimate (3), which is applied to the original polynomial array and its polynomial differences.

## Contractions and the odd-list estimate

On the common good event, with $b=m+cg^2>0$ and

$$
D=\frac1{(c'-c)g^2},
$$

the Hermitian part of every spin-signed Wilson matrix is at least $(b+D^{-1})1$. A site weight $e^\phi$ whose neighboring differences are bounded by $a=\log(1+b)$ changes the Wilson matrix by at most $b$. Hence the conjugated inverse has norm at most $D$, and the charge matrix does not change that norm. Combes--Thomas conjugation gives

$$
\|G_\eta\|\le D,
\qquad
\|\mathbf 1_XG_\eta\mathbf 1_Y\|\le De^{-as}
$$

for axis-separated supports.

For two odd lists of lengths $l$ and $2h-l$, scaling both cross blocks of the skew contraction to zero leaves a block diagonal matrix with two odd diagonal blocks, so its Pfaffian vanishes. The interpolation can be written as a convex combination of the original contraction and its conjugation by the sign $+1$ on one support and $-1$ on the other, so its operator norm stays at most $D$. The derivative has $l(2h-l)$ cross terms, each bounded by $De^{-as}$ times a Pfaffian of size $2h-2$ bounded by $D^{h-1}$. This gives

$$
2l(2h-l)D^he^{-as}
$$

after the good-event and spin-comparison losses. The finite interpolation checker confirms the odd-block vanishing, derivative count, and Pfaffian norm estimate.

## Spin comparison

For rows supported in a product of cyclic intervals of diameter at most $s$, seams can be placed outside the support. The seam change is supported on two endpoint layers, and two resolvent insertions give a compressed contraction difference bounded by

$$
8D^2e^{-a(N-s-2)}.
$$

Interpolating the compressed contractions gives the factor $\binom{2h}{2}D^{h-1}$, while changing the vacuum Pfaffian gives the $192N^3e^{-aN}$ term on the good event. Removing the exceptional event and normalizing costs at most two when $\varepsilon\le1/8$. The resulting estimate

$$
D^h\left(1536N^3e^{-aN}+16\binom{2h}{2}De^{-a(N-s-2)}\right)
$$

has the correct dependence on $h$, $D$, and the seam distance. The checker tests the cyclic endpoint placement and all displayed constant inequalities.

Equation (3) is the unnormalized exceptional-event estimate for the absolute polynomial array. Using positivity on the good event and the spin comparison then gives (1), (2), and (5) with the original $Z_\eta$ normalization. No replacement denominator is introduced.

## Spectral weight

The two-sheet current form in the physical law is a positive two-weight spectral integral for the adjoint row $R(z)^\dagger$. For a unit list $z$ of the eight electric/magnetic components, each row has norm at most $C/g$. Applying the odd-list estimate to the two temporal centers gives, for $4\le t\le N/2$,

$$
0\le z^*M(t)z\le Cg^{-2}De^{-at}.
$$

For $r=e^{-E}$ and $|E|\le L$, the midpoint multiplier obeys

$$
\frac{r^{\lfloor N/2\rfloor}}{1+r^N}
\ge\frac12e^{-\lceil N/2\rceil L}.
$$

Therefore the full eight-output spectral measure satisfies

$$
\sup_{\|z\|=1}\mu_{R(z)^\dagger}([-L,L])
\le2Cg^{-2}D
\exp\!\left[-\lfloor N/2\rfloor a+\lceil N/2\rceil L\right].
$$

When $m/g^2\to0$ and $L=dg^2$ with $0<d<c$, the exponent is negative with a fixed margin because $a/g^2\to c$. This is a spectral-weight exclusion, not a support gap. It does not apply at masses with $m/g^2\le-1/320$.

## Separate physical status

The proof supplies the unnormalized estimate (3) for every absolute polynomial coordinate-minor law, and the normalized bounds (1), (2), and (5) with the original $Z_\eta$ denominator. Its low-energy spectral-weight conclusion is narrower: it is for the physical law and the adjoint current row $R(z)^\dagger$ described above. It does not establish a lower bound for the full interacting Ward denominator, a critical Ward root, a signed source numerator, or a continuum theorem. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
