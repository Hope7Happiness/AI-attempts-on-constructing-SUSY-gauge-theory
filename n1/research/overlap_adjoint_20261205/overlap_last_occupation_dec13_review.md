# Independent review of the last-occupation overlap construction

Issue #305, overlap-adjoint-20261205, adjoint overlap C14 and C18.
Signed internal AI reviewer: OpenAI Codex /root/scope, under Li Botao,
13 December 2026.

## Verdict

Accepted as an auxiliary finite-dimensional obstruction at the stated scope.
I found no P0 or P1 error in the translated frame, complete auxiliary
matrices, index count, conditional occupation law, Moore-determinant degree,
ground odds, or parity obstruction.

The construction does not use the auxiliary matrix as the active gauge
operator. It proves only that lower occupation orders do not determine the
terminal top in the stated auxiliary class with a common transported
measurement frame. It does not construct a physical Wilson field, compare
the physical gauge probabilities of the saturated sectors, or prove a
physical terminal bound.

## Immutable pins

| Object | Commit | Tree | Parent(s) |
|---|---|---|---|
| Input main named by proof | d835acd92f2a99c03047687a6575687e7d0065c0 | 2441cdcfff1e82c0cc10da17c2843f706a783c5b | 0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727, 0db1286a3cfa7ebf58878639c0086f7a6b97b384 |
| Direct proof parent | a9d726b904b47f3d0bef62a213bc6af76c2b4985 | beacdd26b1f47f0bf7106c7150abc8d162a9a30a | 8eb27573bb47d95c91d0394bead3e72b9c45e559 |
| Proof | 19d1ce3a06297a6b099c38316f2b445058e122bc | 18845cb97fbaef9991e8d8237a87ed53774a4e92 | a9d726b904b47f3d0bef62a213bc6af76c2b4985 |

| Path | Blob | Blob SHA-256 |
|---|---|---|
| n1/research/overlap_adjoint_20261205/overlap_last_occupation_dec13.md | 9a1015c54071eed505e719fe19cf35e55fe5266c | f7c53d85f02b1323e9a6262a2003d17208f1836f8b03914913f97c0edf95fdb7 |
| n1/research/overlap_adjoint_20261205/check_overlap_last_occupation_dec13.py | 557baba5d8c1aecf2f40c0fd9246ed7b79186ec3 | 15d6e4dd33f773dd5893661d3973ee7e2abef0495780e455e67142c3a36eb896 |

## Pin-linked sources

| Source | Commit | Tree | Parent | Blob |
|---|---|---|---|---|
| overlap_factorial_test_dec13.md | a9d726b904b47f3d0bef62a213bc6af76c2b4985 | beacdd26b1f47f0bf7106c7150abc8d162a9a30a | 8eb27573bb47d95c91d0394bead3e72b9c45e559 | 07e3017d2422e4beeb811f6c749926c4b64f39fa |
| uv20_exact_blocking.md | 61242d2e5dd580fce85cf9ba88379de67981b388 | 528964506040b1bef11c08ca36254450be26c9ae | cb21183508cb783bdaf09cd3ba66e7a25328bf19 | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| overlap_mark_covariance_dec13.md | 0c0b3c341992d5f885ea6c7094f8a426a217509c | ea0cce89cde5f93119eae710e899038f7f99b1ec | 555e3a904a6af3125a9dcd62a4d1b33fdbf608f4 | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| overlap_translated_slices_dec13.md | 8d9415e0e547501cbba13015790b62b40ad33232 | 19b851fe75623a5c59e88ecad4a30476bd87ffb1 | abc3f865e557edf18fdae66bb28c53ba5fc408dc | 657578a2cabe486a8636ac620ef87b9526c7b781 |
| overlap_neutral_repeated_marks_dec13.md | c445fcef6277733605da8af0c6fbe7b4897ac5df | 0a3dff6804f88987f70c2c7eb3d276f82ea7b87a | 8d736cc8db6a802eed6c15a0950e738ade7e2223 | 24844734a573390f5b6d2fae893c6aac1ea18e22 |
| chiral_occupation_source_integral.md | eaffc1943c9863a1db644a69e95d858708d93d52 | efa1275986cb23fdb7633458a85c485cf9d9c0b9 | 411f3a89967ad936d23c8eccb935d4eeb234de26 | dee919763e5ed617ab148b797c2ae71b0ec7711c |
| overlap_exterior_marks_dec13.md | e82a41ee2117dd4a37def5814efdef1d079b082d | c03919af14a0c81745388e2e8ea7c3db973e4b87 | 8841cf324f9c797b953dd56893a973d2abd99705 | 224600591d631afdbf8ff4699f3f48db438a3905 |
| terminal_paired_visibility.md | 9aab10e8091445cccdc28de0dd7ceaac4c6d7d56 | 9fd9c1fc262bf3d34a74466f59d5488ecb19b90a | 0dc1e61d49774492b7f992d01f386402136871b4 | a6935f243e4caccd35704daf009ba82e8409b710 |

The corresponding source blob SHA-256 values, in table order, are:

    109332b37eddd713ea823e18bbd4cc6755332f8f4aeba2addcb245b033f06cfc
    8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f
    c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f
    73ab50d0644eb65e81b3c3be6032f97d6d0c7df0b295b69670b41395a91064b5
    4a7c621ee7b0f40b7d01223ceea292389d62eac8e9c0c3b8f974676c9b2fbc3a
    325488ab1dd0d24a08da6d3f9e08f562961e9773138f9fc70de848f292681c6c
    51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e
    8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85

The occupation-source checker is
ab61e8b2908ac8ef3bea490118f3b3b1f2ceab29, with SHA-256
d7a0f2f43792ba7316b80a4efc8416a8b6fbb9414abd9f1d34c6bdcb066eca38.

## 1. Full translated frame and auxiliary matrices

The terminal rank is

$$
 r=12\cdot32^4,\qquad R=\frac r2=6\cdot32^4.
$$

Each fine origin y defines first sites y+bz and partner sites
y+bz+(b+1)e_1, with z running over the coarse torus of period 32.
Each set contains one site in every b^4-site cell. The two sets are
disjoint because their residues modulo b differ by one. The same statement
holds for every translated block origin y; no single origin is privileged.

Each site has six quaternionic chiral lines: three colors and two
chiralities. Matching each first-site line to the same color and chirality
at its partner gives R disjoint pairs. The complete auxiliary matrices D
have complex dimension 12V, not merely the transported terminal block.
Outside the special sites the prescribed neutral repeated-mark block is
used. At a special pair one line has D=0 and the other D=1, with the bit
recording which site carries the zero line.

The two chiralities receive equal numbers of zero lines pair by pair.
The bulk blocks preserve the same circle and transpose-charge identities.
Hence the auxiliary index is zero for both parity laws. This is an index
statement about the complete auxiliary D, not about the active gauge
operator.

The real orthogonal color frames may be chosen independently at sites and
then held fixed. Haar averaging is used only for ensemble covariance.
Every comparison uses one common measuring frame for the two auxiliary
laws, independent of the hidden even/odd bit selection.

## 2. Conditional occupation probabilities and Moore degree

For a quaternionic isometry W onto the occupied subspace, the occupation
law of a set S of m frame lines is

$$
 \mathbb P(S\mid U)=\det_{\rm M}(W_S W_S^\dagger),
 \qquad
 \sum_{\substack{S\ {\rm frame\ line\ sets}\\ |S|=m}}
 \mathbb P(S\mid U)=1.
$$

The sum is over the fixed frame line sets at that gauge field; all other
cardinalities have probability zero. The identity remains valid after
rotating all sites and colors within a chirality, because the quaternionic
determinant is invariant under the corresponding frame change.

For h<R selected orthogonal chiral lines, the compressed matrix
F^\dagger\Pi'F is affine in the hidden bits. Its Moore determinant is the
positive square root of a complex Pfaffian/determinant on 2h complex
coordinates. Therefore its polynomial degree in the bits is at most h,
not 2h. Singular compressions follow by adding a positive scalar and
continuity.

Every monomial of degree below R misses at least one of the R bits. Flipping
that bit pairs its even and odd completions with equal value. Since the
homogeneous factor is independent of the bits, all joint inclusion
probabilities for fewer than R lines agree between the even and odd laws.
Inclusion-exclusion upgrades this to every occupation/vacancy pattern on
those lines. Holding the frame fixed while varying the mass permits
coefficient comparison, hence equality conditional on each supported total
occupation S.

The conditional mean is also exact. For S=2j>0 the trace-one exterior
matrix is block diagonal in sites, while every site diagonal block of
Q_b^TQ_b equals b^{-4} times the identity. Thus

$$
 \mathbb E[A\mid S]=\frac{S}{b^4},
$$

and the zero-count mean vanishes.

## 3. Ground odds, terminal determinant, and parity obstruction

The base probability is fixed by

$$
 \frac{w_0}{1-w_0}=x_b^R b^{-4R-4}.
$$

The all-zero bit string has probability 2^{1-R} under the even law. For
every origin, its terminal map is b^{-2} times a unitary on all 12 complex
coordinates of each relevant site, so

$$
 |\det_{\mathbb C}(Q_bE_0)|=b^{-2r}=b^{-4R}.
$$

Multiplying this by the excited odds b^{4R+4} and the all-zero probability
gives the lower mismatch contribution b^4 2^{1-R}. The upper bound follows
because the compressed inverse-minus-identity is anti-Hermitian with
singular values at most one:

$$
 1\le\frac{H^-(1,0)}{Z_0}\le(1+x_b^2)^{R/2}.
$$

For the odd law, let m_z be the number of selected first-site bits in cell
z. For a fixed block origin, the partner shift is q=1 or q=2 cells along
the first axis, with the same q for every first site. The number of zero
lines in cell z is

$$
 6-m_z+m_{z-qe_1}.
$$

If this exceeds six, the terminal determinant vanishes because those kernel
lines map into a six-line space. Otherwise every cell count is six by the
total, so m_z is constant on each cycle of translation by qe_1. The cycles
have length 32 or 16, both even. Their total bit count is therefore even.
Every odd selection has zero terminal determinant for every translated
origin and every transport, without a generic-rank assumption.

## 4. Scope audit and independent calculations

The source identity for the quaternionic occupation law was replayed
independently. The proof also uses the complete auxiliary D matrices,
not an active gauge operator. The common link dependence enters only through
the common frame/measurement coupling. The final physical Wilson kernel,
fine-gauge probabilities of saturated sectors, and physical terminal
denominator remain separate inputs, exactly as stated in the proof.

Checked equation groups: 12 displayed groups in the submitted proof and
the two displayed groups in the occupation-source supplier.

Independent checks:

1. Pair count: two special sites per coarse cell times six quaternionic
   lines gives 12 lines per cell and R=6 pairs per cell.
2. Moore degree: a Pfaffian on 2h complex coordinates has degree h, so
   lower-order occupation polynomials cannot see all R bits.
3. Ground contribution: 2^{1-R} b^{-4R} b^{4R+4}=2^{1-R}b^4.
4. Parity: q=1 gives 32-cycles and q=2 gives 16-cycles; both force even
   bit count when all cell zero-line counts equal six.

No blocking gap was found. The construction is an auxiliary obstruction,
not a physical gauge-theory counterexample.

## Exact replays

From the repository checkout root:

    git cat-file blob 557baba5d8c1aecf2f40c0fd9246ed7b79186ec3 | python3 -I -B -
    Overlap last occupation: 11755 exact checks

    git cat-file blob ab61e8b2908ac8ef3bea490118f3b3b1f2ceab29 | python3 -I -B -
    PASS: 16 Wilson occupations, 48 centered coefficients, exterior Gram factors and finite-sign mixture

Both pinned replays exited with status 0.
