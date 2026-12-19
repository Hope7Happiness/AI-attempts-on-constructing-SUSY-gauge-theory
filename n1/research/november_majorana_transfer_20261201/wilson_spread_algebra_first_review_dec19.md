# Independent review: ordered Wilson algebra and kinetic-product replacement

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `3fbca63c0a461e3d1216c99c52888ad0240889f8`
Reviewed file: `n1/research/november_majorana_transfer_20261201/wilson_spread_algebra_dec19.md`

## First objection and disposition

Sections 1--3 give a coherent fixed-word graded induction and the stated unbounded-operator/ALT passage, subject to the cited local square bounds. Section 4 contains a material algebraic gap in the product replacement as written. The single-factor error is defined by

$$
 E(W)=L^{-1}WL-L\mathcal P(W)L^{-1},
$$

but the target in (5) is

$$
 L^{-1}X_1\cdots X_jL
 -L\mathcal P(X_1)\cdots\mathcal P(X_j)L^{-1}.
$$

The two similarity orientations do not multiply compatibly: the product of the individual approximate transforms is

$$
 (L\mathcal P(X_1)L^{-1})\cdots(L\mathcal P(X_j)L^{-1}),
$$

which is not $L\mathcal P(X_1)\cdots\mathcal P(X_j)L^{-1}$ unless the intermediate $L^{-2}$ factors are included or $\mathcal P$ is explicitly defined as a shifted-product map. The claimed telescope therefore does not follow from (4) without an additional shifted-product identity and corresponding error estimate. With that repair, the preceding local estimates can support (5); without it, (5) is unproved.

## Graded induction and nonlocal sharp operation

For fixed lengths, the induction on the number of summed odd factors is valid. Graded commutators retain the correct sign, and disjoint uncentered pieces supercommute. In the anticommutator estimate,

$$
 \|XY\sigma^{1/2}\|_2^2
 \le \|Y\sigma^{1/2}\|_2
       \|(X^\dagger X+XX^\dagger)Y\sigma^{1/2}\|_2,
$$

the profile convolution satisfies $\sum_x|f(x)f(x+z)|\le1$. The remaining neighborhood counts are polynomial in fixed walk lengths and are absorbed by the exponential tail after finitely many induction steps.

The sharp operation is correctly distinguished from the formal adjoint. Expanding the full adjoint of a similarity only on the right preserves the common similarity and avoids assuming locality of a Fock square root. The new walk length $j$ contributes a polynomial factor in $(1+l+j)$ times the inherited exponential coefficient, so fixed local pieces retain exponential summability. This argument applies to a fixed number of factors and fixed derivative/path complexity.

## ALT and unbounded closure

For $p\ge1$, the Araki--Lieb--Thirring step

$$
 \|\sigma^{1/(2p)}X\|_{2p}^{2p}
 \le \operatorname{Tr}\sigma(XX^\dagger)^p
$$

has the correct orientation. At fixed cutoff it is an ordinary finite-matrix inequality. Passing to closures requires the stated kinetic finite-moment/domain input: truncations of the output modulus, convergence on the smooth domain, and Schatten duality. This is acceptable as a conditional unbounded-operator argument, but it is not supplied by the algebra note alone.

## Low/high harmonic estimates

The low-band argument is internally consistent for a fixed product: fixed Casimir degree, bounded shift bands, adjacent Bessel ratios, and the normalization by a fixed power of $\beta$ give a residual $O(\beta^{-r-1})$ after choosing the expansion order $r$ large enough. The high-shell estimate combines the all-period tail with the polynomial factor

$$
 C\beta^{C'}(1+u/\beta)^{C'(1+\log\beta)},
$$

and the square-root shell decay. This can absorb every fixed inverse power of $\beta$ after the threshold $u\gtrsim\sqrt\beta\log\beta$.

The constants depend on the fixed number of factors, shifts and scaled faces. The phrase “choose $M,D$ and then $r$” must be read with the target $A$ and product length fixed; no uniform all-order estimate follows.

## Signs, shifted products, and exact kinetic reference

The scalar difference and adjoint estimates are correctly imported from the stated kinetic-transport and odd-spectrum references, including input/output cuts and the square-root ratio. The local expansions retain formal adjoints and finite harmonic propagation. The unresolved point is solely their assembly into the displayed multi-factor target: either replace the target by

$$
 \prod_{i=1}^j(L\mathcal P(X_i)L^{-1})
$$

or define a shifted product $\mathcal P_L(X_1,\ldots,X_j)$ satisfying

$$
 L\mathcal P_L(X_1,\ldots,X_j)L^{-1}
 =\prod_{i=1}^j(L\mathcal P(X_i)L^{-1}),
$$

and prove the corresponding telescoping bound. The current text does neither.

## Scope

The graded induction and local sharp/harmonic estimates apply to a fixed number of arbitrary unit-profile sums and fixed local word complexity, with the imported mixed-moment, all-period, and kinetic-transport bounds. Equation (5), and hence any conclusion relying on the multi-factor kinetic replacement, remains conditional on the shifted-product repair. No continuum/current scaling or C14/C18/D02 closure follows from the present text alone.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
