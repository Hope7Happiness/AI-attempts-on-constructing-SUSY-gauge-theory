# Independent scope review of separated products in Xu Appendix C.1

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the 24 modules.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I previously reviewed
[C1](formal_units_review_dec27.md)
**48cee4a8b4c238b6df3cc74f73a039287d0cafa5** and
[C3](formal_box_review_dec27.md)
**0e27c23b0bc82cf944251f88b1a783065f40d562**.

**C2 ACCEPT** in the conditional $SU(2)$ deduction.
Proof input **57829a674f89e696ec7419e7c3365954d7c9876a**,
tree **5ed52a696ac2c75bca208f026a68fd8a3c66bb4d**,
parent **26f3084bacb71e7a377c69210fb1138c6135ee1e**.
I checked the frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope §4](README.md) at the input
**8d959256648921a457a07a47a1c44c6a22231888**.
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 1706–1766, SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [EnergyDomain](XuGap/EnergyDomain.lean) | a6db13ce2b00c39f2769d5c46939426a825f25f1 | 8 |
| [TimeDilation](XuGap/TimeDilation.lean) | 01efd1d635eb584b04aeae508521b62289bd9eae | 8 |
| [EnergyBlocks](XuGap/EnergyBlocks.lean) | f5aebf7317dabe80d08cf930976dd01a81baf30b | 5 |
| [TimeWindow](XuGap/TimeWindow.lean) | a4808c450cf5ce64ad85f0db09a73993a67a27e4 | 6 |
| [TimeFrequency](XuGap/TimeFrequency.lean) | fde97ad5569ba67714ff44a59ae610ecd27730f2 | 9 |
| [TimeShell](XuGap/TimeShell.lean) | ca7e9c4f666ea5bbe17581ac9596d4e16e64ec76 | 14 |
| [TimeShift](XuGap/TimeShift.lean) | 96c2ced9dbeaa386724c3f65cc25de750b6a3587 | 9 |
| [TimeRegularization](XuGap/TimeRegularization.lean) | eaf55a48baae470e5c0a6fa0c0dcb8d3ca4c2805 | 6 |
| [SmoothApproximation](XuGap/SmoothApproximation.lean) | d4d3cfa09a61373a539ecda83a4c2422476dc986 | 6 |
| [TimeApproximation](XuGap/TimeApproximation.lean) | c07ca7c1ea8993e325d916d078889ebccc31b19a | 5 |
| [TimeWaves](XuGap/TimeWaves.lean) | 47e20d504f6eca7de53c2c7ba5757570155428c0 | 6 |
| [EnergyEndpoint](XuGap/EnergyEndpoint.lean) | 98cc4e653433b3ee149c75315279ba3873d7495b | 3 |
| [EnergyGrowth](XuGap/EnergyGrowth.lean) | 6963b1667a8f76881826bb9c7568c9aee8dbd16a | 11 |
| [TimeTail](XuGap/TimeTail.lean) | 2f5fed8514b0422edf33cba4379957f2cafeae4e | 5 |
| [LocalSmear](XuGap/LocalSmear.lean) | a30ec88bfd632761855c7d33890e4ca024705f00 | 7 |
| [TimeWord](XuGap/TimeWord.lean) | 0cb5122dc73d0c4c7de5337aed4f8598378e9994 | 9 |
| [BandDecay](XuGap/BandDecay.lean) | 68ae967d7f3aad8fbaf17b32b8026d6f45161e5a | 7 |
| [HighFactor](XuGap/HighFactor.lean) | a1a6c0892db4530546191f3dc7154e9588f92bc4 | 2 |
| [TimeTelescope](XuGap/TimeTelescope.lean) | 19c70694a76d36c5a02384449af4a8a5989273cd | 6 |
| [EnergyCompression](XuGap/EnergyCompression.lean) | 6c26db96b022a3ca4a9bc0a0a95a732526d397f1 | 6 |
| [SeparatedBound](XuGap/SeparatedBound.lean) | 222846316b87a6ed1b7bbd8e7688866fde06aa0e | 3 |
| [TimeProduct](XuGap/TimeProduct.lean) | 31173ba22547f96466076758868cb45c815fad1a | 6 |
| [EqualTime](XuGap/EqualTime.lean) | 8633e1e75934e427259f3be37bd09ff3ddbdd21c | 3 |
| [CompactProduct](XuGap/CompactProduct.lean) | e1a13174343052c74a666dc95d3ef294f3a5472b | 4 |
| [Entry point](XuGap.lean) | ac8a5ac3f3e36b1f9872eb1a5e310e143c038e53 | imports |

## 1. Each intermediate energy

In the spectral interpretation of EnergyPieces use $I_j=[j,j+1)$
for interval $j$ and $p_r(u)=\sup_{j\ge0}(1+j)^r\|P_{I_j}u\|$
for smooth vector $u$. The pieces are assumed separating with
all these seminorms finite. TimeField.resolve identifies the
action of each **single** time smear at each output interval
with the strong sum over the input intervals. No word estimate
or equal-time limit occurs in this assumption.

For polynomial growth order $m$ take $r+m+2$ time derivatives
in [UnitBlocks](XuGap/UnitBlocks.lean)
**920f6372b851c2c5e7df643fe6cdbf3c3a3c6749**. For output $j$
and input $k$ the weighted bound uses
$$
 \frac{(1+j)^r(1+j+k)^m}
      {(1+|j-k|)^{r+m+2}(1+k)^{r+m+2}}
 \le \frac{2^{r+m}}{(1+k)^2}.
$$
[BandColumns](XuGap/BandColumns.lean)
**90b2538905eb1dc088b027a9eb8c3fa7a31b0221** bounds the
sum of the last inverse squares by two via telescoping.
Pass to the strong limit and then the supremum over $j$.
Thus TimeField.energy loses $m+2$ input powers. Composition
takes place on the whole smooth domain. Restricting to the
first $n$ intervals costs at most $2p_2$ on output and
$(1+n)^r$ for the input in seminorm $p_r$.

## 2. Signs and spatial separation

The phase for output energy $x$ and input energy $y$ is
$e^{it(x-y)}$. IntervalGroup supplies contractive simple waves
with norm convergence at each time. TimeWaves first expands
the two finite sums, so only scalar transforms at differences
of interval energies occur. The integrable majorant is the
absolute test times the norm of the fixed block.
Dominated convergence proves spectral_zero, including the
interval endpoints. This argument needs no two-energy measure
of bounded variation.

For the frequency bump $\chi$ of timeCut and scale $K>0$,
the increment is $\chi(z/(2K))-\chi(z/K)$ at transfer $z$.
It vanishes for $|z|\le K$ and $|z|\ge4K$. Splitting at
zero is smooth. For $K\ge n$,
$$
 \begin{aligned}
 j<n,\ k\ge0 &\Longrightarrow x-y\le j+1\le K,\\
 k<n,\ j\ge0 &\Longrightarrow x-y\ge-(k+1)\ge-K .
 \end{aligned}
$$
The positive part at the far left therefore gives zero on
every read interval for arbitrary input. The negative part
at the far right gives zero in every output interval on the
restricted input, hence zero by separation of the pieces.

For a kernel $f$ of the dyadic expansion, let $b$ be the
fixed compact window equal to one near zero. At derivative
order $l$, dilation costs $K^{l+1}$. Outside the inner radius
of $b$ trade $d+l+1$ additional time weights against this cost.
For $K\ge1$ the resulting estimate has the form
$$
 K^d p_r\big(A((1-b)Kf(K\,\cdot))u\big)
 \le C_{r,d,f,b}\,p_{r+m+2}(u).
$$
RapidCost chooses the input order before $d$. A neighboring
polynomial factor of degree $p$ is absorbed by taking $d+p$.
WindowCost.mul repeats this argument in the given order
for every factor. Thus both windowing the original word
and restoring the exchanged word have rapidly decreasing
errors.

The proof telescopes the product at $2K$ against the product
at $K$, leaving the prefix at $2K$ and suffix at $K$. Only
the changing slot needs the signed decomposition. Graded
exchange is applied solely to windowed smears and contributes
one minus per odd-odd crossing. The product of these signs
has norm one. The positive part passes left across the
prefix and the negative part right across the suffix.
Restoration gives the endpoint zeros above. This proves
BandDecay for the difference with either sign of the large
transfer, avoiding a separate search for a lowering slot.
Induction includes the empty word and every finite ordered
list of distinct sites. Identical field species can occupy
different sites.

## 3. Uniformity and the compact limit

For external energy $L\ge0$ take $n=\lfloor L\rfloor+1$.
This includes an atom exactly at integral $L$. Take
$N=\lfloor\log_2(n+1)\rfloor+1$, so $n\le2^N\le2(1+n)$.
PolynomialCost bounds the first compression. BandDecay at
$d=1$ then gives a summable bound on successive differences.
For the compressed word $W_K$ and its limit $U$,
$$
 \|W_{2^{N+k}}-U\|\le M(1+n)^r 2^{-k},
 \qquad \|U\|\le M(1+n)^r .
$$
For fixed word and common window the constants precede the
choice of unit system and external energy. Every further
left contraction $P$ satisfies $\|PU\|\le2^r M(1+L)^r$.
One takes the physical $P_L$ on the left and includes
$P_L$ on the right through EnergyInput in a realization.

TimeAverageOf specifies the mass, common generators and
translated block identity for each single regularized field.
The time shift by $t$ costs $2C(1+j+k)^{m+1}|t|$ by
TimeShift. With either smear fixed, apply the block estimate
to the difference and use the first absolute moment of the
other smear. The same summation as in §1 now uses $r+m+3$
derivatives of the fixed test. SmoothApprox.mul propagates
convergence through the entire product before compression.

For fixed compact smears, inner_identify identifies the
regularized dyadic limit with the compressed product of the
original smears. For fixed dyadic cutoff, outer_product
removes the compact averages. Both dyadic tails have bounds
uniform in the compact regularization index. First choose the
dyadic scale to control the two tails, then remove the compact
averages at that scale. The compact smears in CompactProduct
have mass one, radii and first moments decreasing by $2^{-j}$
at index $j$. The compressed products converge in operator
norm at each fixed unit system and cutoff, independently of
the admissible choice of bumps. The proof does not assert
a common mollifier convergence rate across all unit systems.

## 4. Verification and remaining inputs

I checked every changed Lean blob, the import graph, the
nine package revisions in the [manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the
[verifier](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51** restrictions.
All 154 theorem reports matched the declarations and
successful build log. Only `propext`, `Classical.choice` and `Quot.sound`
were reported. The clean Lean replay is separate.

As finite controls I used five fermion modes of energies
$1,2,3,6,11$. On each occupation vector, use the creation
or annihilation in each distinct selected mode giving a
nonzero word. All 41,760 signed moves on 10,432 ordered
word and input pairs agreed. Dropping the signs changed
17,920 moves. Inserting the external energy projection
between factors killed 4,518 nonzero words at the smallest
integral upper endpoint strictly above both external energies.
I also checked 24,192 integer block inequalities and 65,536
first-shell bounds.

The argument requires single-field smears on a common
smooth domain, interval resolutions, spectral translation
data, and spacelike graded locality in a common reduced
window for both original and regularized families. The
physical realization and its use in the composed theorem
remain with A1, A2 and H1. No lattice grade or mass-gap
decision.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 15:19:26 UTC.
