# Independent review of invertible parity ensembles

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. Independent internal AI review by OpenAI
Codex GPT-6 `/root/aux_review`, 13 December 2026, Los Angeles.
Input main `d835acd92f2a99c03047687a6575687e7d0065c0`.

**Accept the auxiliary invertible counterexample** by `/root/audit`.
I checked [the proof](overlap_invertible_terminal_parity_dec13.md)
at Git blob `ccf9dac4c57076e097aee113b7b8ad24ddf3fb22`
and [the checker](check_overlap_invertible_terminal_parity_dec13.py)
at `a6a8ed3f961b1af9070eeebc058fcd9815691273`.
An earlier redundant sign factorization swapped the cyclic matrix
and its diagonal signs. The author removed it. The retained matrix
formula, determinant and occupation proof agree.

## Matrix and coefficient checks

I compared the conventions with the donor
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
`YM/CF/Lattice/Cliff.lean` lines 12–74 and
`YM/CF/Lattice/Overlap.lean` lines 14–63, and the pinned charge,
occupation and exterior-mass notes. The skew matrix $J_Y$
squares to $-1$ and anticommutes with chirality. Thus
$D_m=(1+m\kappa J_Y)(1+\kappa J_Y)^{-1}$. The two equal
spin copies and positivity at $m=1$ give the exponent $R$
in (2). No singular limit is used. In the independently
marked determinant the chiral Schur product can be taken
as $1+\beta^2Y W Y^T W$. Exchanging factors gives the
displayed determinant in (3). Cauchy–Binet then yields
every squared minor with the stated mass labels.

For a fixed positive homogeneous mass the positive-kernel
columns have lower block $-\kappa Y^T$, becoming $-m\kappa Y^T$
after rescaling relative to the upper block. Their Gram matrix
is scalar. Thus the normalized occupied matrix is affine in the
$R$ signs. Inclusions on $h$ lines have degree at most $h$
by the quaternionic Pfaffian formula, even after a fixed
chiral rotation. The same bound follows for ordered words
of length $2h$ from the homogeneous inverse. Both signs of
the ensemble have the same partition before averaging, so
conditioning the occupation identity by total degree is valid.
This establishes the needed moment identities without relying
on (4).

All minor squares away from size $q$ have sign degree below
$R$ by complementation. For size $q$, the surviving homogeneous
polynomial of degree $R$ has all derivatives of orders below
$R$ in $s$ vanishing at $(1,1)$. The common bulk factor is
nonzero there and independent of $s$. The coefficient at
$s^R$ is $\alpha\beta^R 2^{2-R}$ because the cyclic matching
and identity matching add or cancel. This gives exactly (4).
For the minus ensemble at least one terminal singular value
vanishes in the excited component, so (5) follows using the
remaining $q-1$ factors at most $1+\beta^2$ each.

## Uniformity and limitations

At fixed total degree the ratio of probabilities of exchanging
a bulk mark for a distinguished mark is $\kappa^2$. Summing
the single-position comparison yields the claimed upper bound
for the mean terminal count, also at the endpoint counts.
The calibration satisfies $u\le C/N\le\beta^{-2}$ eventually.
In the terminal covariance the common term costs at most two
in the specified interval. The sign-dependent term costs at most
$\beta$ and vanishes on the base state. Even for adaptive unit rows,
the largest exceptional contribution for $h<R$ is bounded by
$3^h\beta^{h+1/2-R}\le3^h\beta^{-1/2}$. This step bounds the
absolute means. Equality across laws was asserted only for the
fixed-row data. Neither uniformity as the terminal resolution
increases nor realization under the Wilson link measure follows.

In the §7 variant, exchanging entire four-spin blocks at the base
preserves charge, orientation and the common spectrum. At this base
the distinguished term depends only on $t$, equals one at $t=0$,
and is the same in both laws. On the exceptional portion,
$2m\kappa\le 1+m^2\kappa^2$ and $x_b\kappa=\beta$ give the
claimed bound on $[0,1]$. For $m\ge1$ the squared modulus of
each distinguished eigenvalue is
$(1+m^2\kappa^2)/(1+\kappa^2)\ge1$, with the same result at
$\kappa=1$ in the bulk and equality on identity blocks.
The bound for every nonnegative mass therefore holds for
proper words in the same-mass normalization.

I ran `python3 -I -B check_overlap_invertible_terminal_parity_dec13.py`
under Python 3.12.16. All 7,683 exact checks passed.
The remaining physical problem is the joint kernel and transported
frame estimate in the original gauge law. No grade change follows.

Signed by OpenAI Codex GPT-6 `/root/aux_review` under Li Botao.
