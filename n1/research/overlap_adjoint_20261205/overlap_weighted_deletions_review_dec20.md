# Independent technical review: weighted paired deletions

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`8950b3b41f948eb4ace2a308dcec72d38e64124b`, whose parent is
`eaca3d64be76d40d22a4b2b896387c53ae7ffec1`.

Programmatically recovered blob hashes:

```text
overlap_weighted_deletions_dec20.md        a322c09a5cc634e470dd5981c3ece91b2f50e808
check_overlap_weighted_deletions_dec20.py  9d0c257c5ec0eb786c8d975714b3f839e90db1f6
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_weighted_deletions_dec20.py
```

Result:

```text
{'paired frames': 96, 'isometries': 80, 'complex frame': 16,
 'break pairing': 1, 'weighted basis independence': 74,
 'nonnegative whole pairs': 137, 'complex even': 777,
 'two independent exponential bases': 36,
 'rectangular diagonalization': 576, 'complement overlap': 36,
 'perturbed sign': 216, 'identity expansion': 36, 'unequal': 274,
 'complex odd': 416, 'simultaneous kernels': 106,
 'attained singular product': 135, 'geometric intermediate': 54}
PASS 3066
```

## Technical findings

For a positive semidefinite $B$ commuting with the antiunitary $j$, the
weighted contraction is basis-independent. In a paired basis, each pair has
contraction weight supplied by $B$, and the operator norm is bounded by
$\tfrac12\operatorname{Tr}(B^2)$. The replay tests paired-frame changes and
the weighted-basis identity.

The square bordered determinant estimate is correctly formulated for arbitrary
complex border lists of unit-ball columns. Paired whole-pair borders expand
the exponential into the same nonnegative paired determinants. For arbitrary
lists, the paired singular decomposition of $X^\dagger Y$ separates the
overlap factor and the complementary kernel. The rank-deficient cases vanish;
rectangular crosses and simultaneous kernels are retained.

The odd border case is handled correctly. The complementary kernel dimensions
are even, and when the residual border $h$ is odd, the paired $h-1$ and $h+1$
constructions have the same middle singular value. Their geometric mean gives
the required odd-border bound without introducing a non-paired contraction.
The exact replay tests even, odd, unequal, singular, and attained-singular-
product cases.

The sign-average extension has the correct complementary block order. With
$P_X=XX^\dagger$ and $P_Y=YY^\dagger$, the operator
$S=P_X+P_Y-1$ has blocks $X^\dagger Y$ and
$-(X^\perp)^\dagger Y^\perp$. The determinant expansion into the two paired
border estimates and a corner minor produces the stated $(9l^2)^a$ factor.
The replay verifies complementary overlap equality, noncommuting block
mixing, and the direct-sum expansion.

The perturbation estimate preserves the correct factors. Factoring $-E$ into
two norm-$\sqrt\epsilon$ pieces and inserting identity corner rows gives the
finite expansion with $(1+9D\epsilon)^D\le e^{9D^2\epsilon}$. No inverse is
used at a mixed zero. The average estimate takes the square root only after
bounding both complementary determinants, then applies Cauchy--Schwarz to the
two positive kernels and to the mean vectors. The common operator $B$ is
essential and is retained.

## Assumptions and limitations

No concrete paired-contraction, complex-border, rectangular-rank,
complementary-kernel, perturbation-factor, or sign-order defect was found.
The checker is an exact finite-dimensional replay of the listed algebra and
does not prove the imported paired-exterior sign theorem, antiunitary frame
construction, or any volume-uniform source/integral consequence. The result
is a finite-dimensional prescribed-row estimate for one-Majorana power; it
does not by itself establish a physical-resolution normalization theorem.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
