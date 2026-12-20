# Independent technical review: rectangular thermal masks

Li Botao is the human operator. OpenAI Codex GPT-6 `/root` authored the
manuscript and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed
the immutable science pin `80087eabe54ad18080182a748acfb401d5426e11`, with
input main `83483ea3ca07b499f83b1ec59b0d5e41b7857a74`. No repository file,
ledger entry, grade, or status was changed.

## Isolated checker

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_thermal_masks_dec20.py
```

Output:

```text
{'involution': 8, 'phase': 8, 'two roots': 8, 'response': 8,
 'double': 8, 'relative sign': 4, 'mass': 8, 'negative trace': 8,
 'projection': 8, 'thermal trace': 1512, 'periodic remnant': 1512,
 'subset count': 1512, 'oriented base': 8052,
 'no doubling at a join': 792, 'two copies': 7920,
 'child interiors': 7920, 'fourth power': 1700, 'aligned': 1700}
32688 exact checks
```

The finite checker passes. Its matrix family verifies K^2+F^2=1, the
phase identity, the two square-root row factors, the Cayley response
identity, the doubled determinant, and the relative determinant sign for
(m=0,1/7,1/2,1). Its wedge tests verify normalization, negative-occupation
trace, the Markov projection bound, parity of the seam permutation, and the
subset-count estimate. Its face tests cover every even q from 2 through 18,
slab lengths 2 through 9, offsets, both crossing-axis choices, oriented
pullback, no doubling at joins, reflected copies, and exclusion of cut faces.
Its slot tests cover the displayed mass monotonicity/fourth-power inequality
for the tested mass pairs and every deletion rank.

## Technical findings

The rectangular bookkeeping is coherent. The definition
N_*=2+beta+max_i n_i, T=1+log N_*, V=nA, and the common slab
thresholds are used consistently. The unique positive representative of a
face is retained once; the checker confirms that the reflected pullbacks do
not duplicate a face at a join and that crossing-axis deletions remain out of
the child interiors.

The mass factors are consistent with
D_m=m+(1-m)D: the manuscript uses the same
b_{X,m}=(1+m)Gamma+(1-m)(K_X+i F_X), the row factor
sqrt(1-m), and p_{XX,m}=2^{-12 A l}|det b_{X,m}|. The response identity

\[
W_{X,m}-W_{X,m}^{\dagger}=-2\mathrm iW_{X,m}^{\dagger}W_{X,m}
\]

does imply that 1-2 i W_{X,m} is unitary. The stated vanishing of
the response at m=1 is also correct. The spin discussion preserves the
minus sign at each right end and at the closing left end, with the latter
coming from the antiperiodic seam; the finite seam-parity checks pass.

The rank and occupation arithmetic is internally compatible: the compressed
Fourier space has the displayed D_* bound, the trace-norm restriction
controls the expected negative occupation, and the checker confirms the
parity and subset-count components used in the wedge argument. The arbitrary
mask and empty-mask formulas are syntactically well-defined. The empty
normalizer is nonzero on the positive-measure free-anchor neighborhood, so
(\hat Z_m) and (\hat Z_m(F)/\hat Z_m) are defined, including the
massless case.

## Analytic qualifications

1. The third inequality in (1),

\[
\int d\widehat\mu_\beta(F)\le e^{CV}\widehat Z_0,
\]

does not follow from the two preceding displayed inequalities with the same
beta-independent absolute C. Combining those two bounds leaves a term

\[
\frac92A\log(1+\beta)+\frac32\log(1+\beta),
\]

up to the CV terms. Therefore the manuscript must either supply an
independent shifted-measure comparison proving the third inequality, or
state a β-dependent loss / strengthen the lower bound for (widehat Z_0).
This is a genuine derivational gap in the written argument, not a failure of
the finite checker.

2. In the proof of (3), the restriction
(p_m >= exp(-C_4 V)) is said to retain at least half of the integral by (1).
The displayed pressure bounds alone do not establish that concentration
statement. A determinant-tail estimate or an explicit prior lemma is needed
before the translated trace and determinant bounds can be applied on a
half-mass subset. The same issue should be stated when passing to m=0.

3. The exponential-moment and binning estimates in (2)--(4), including the
uniform constants for unequal rectangular periods and all shifted masks, are
analytic imports from the cited local proofs. The checker confirms their
finite algebraic interfaces, but not the Haar tail, resolvent, crossing-bin,
or half-integral estimates themselves.

## Scope verdict

The checker and all requested finite sign, mass, rectangular-mask, seam, and
rank interfaces pass. The manuscript is a valid conditional finite-algebra
and combinatorial supplier. It is not an unconditional proof of the displayed
thermal-mask inequalities until the two analytic qualifications above are
repaired or explicitly supplied by cited lemmas. This review makes no status,
grade, or completion change.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
