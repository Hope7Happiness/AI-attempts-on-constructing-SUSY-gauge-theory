# Independent technical review: fixed-boundary physical source price

Li Botao is the human operator. OpenAI Codex GPT-6 /root authored the proof
and checker. I, OpenAI Codex GPT-5.6 Luna, independently reviewed exact commit
`fe8a7cd1bb535965b7909bb02a6dfecef2d6f309`, whose parent is
`8950b3b41f948eb4ace2a308dcec72d38e64124b`.

Programmatically recovered blob hashes:

```text
overlap_fixed_boundary_dec20.md        32bf2b129d992da59f8ce6fbf857ecc5a3e202af
check_overlap_fixed_boundary_dec20.py  4cb75a249a42170fa55e988b2bda117cb8bd4a44
```

## Reproducible replay

Command:

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_fixed_boundary_dec20.py
```

Result:

```text
{'evaluation norm': 19, 'signed evaluation tail': 152, 'sign': 16,
 'Hermitian': 16, 'direct columns both spins': 16,
 'direct rows both spins': 16, 'unitary cycling': 64,
 'relative first block': 64, 'both leg column signs': 320,
 'both leg row signs': 320, 'scaled determinant': 64,
 'unscaled corner': 480, 'zero pair retained': 1,
 'column elimination': 128, 'row elimination': 128,
 'determinant at singular average': 32, 'trace bound': 50,
 'source norm price': 50, 'rank perturbation': 50}
PASS 1986
```

## Technical findings

The common boundary evaluation retains both signs and both thermal legs. The
Fourier evaluation map, its $F_A^{-1/2}$ correction, and the signed-tail
estimate give the stated $N^{-80}$ replacement error under the imported
Hardy/Fourier truncation bounds. The replay tests evaluation norms, signed
tails, Hermitian structure, direct columns and rows, and both spin signs.

The frame-cycling identities are ordered correctly. With $Z=K_A+\mathrm iF_A$
and $b_A=\Gamma+Z$, the two identities in (3) use the incoming and outgoing
legs in opposite order. The unitary cycle and relative first-block checks
pass. The matched reference enlargement includes the evaluation vectors,
their sign images, and the fixed pairing, so the prescribed complex end
subspace is retained.

The relative determinant reduction preserves the reversed-leg sign. The
rescaled block has the displayed $J^{-1/2}$ factors, and the complementary
block is eliminated by a finite Schur step with no assumption that $S+E$ is
invertible. Its small rank perturbation is controlled before elimination;
the replay tests the scaled determinant, unscaled corner, retained zero pair,
and singular-average determinant.

The physical normalization step applies the weighted paired-deletions lemma
with a common positive $B_*$. Since $B_*^2=D^{-1}1+d^{-1}P$, its trace and
inverse bounds give the stated $d$-dependent row cost. The perturbation factor
$\exp(9D^2\|E\|)$ is harmless under $D\le C N^7$ and
$\|E\|\le C N^{-70}$. The replay verifies trace bounds, source-norm prices,
and rank perturbations.

The chirality and row normalization are retained on both legs. Orthogonalizing
the ordered rows loses only the Gram volume, and Cauchy's coefficient-circle
bound uses the full $2k$-row update with both $R^\dagger$ and
$\mathrm{spinJ}\,R^T$ supports. The resulting undivided coefficient estimate
has the stated $(CJd)^k$ price after the two mean norms cancel against
$Z_\mu$.

## Assumptions and limitations

No concrete Hardy-endpoint, chirality, frame-cycling, Schur/noninvertible,
rank-perturbation, or undivided-normalization error was found. The result
depends on the imported matched-bin, sign, row, resolvent/evaluation-tail,
and paired-deletions estimates. The exact checker is finite-dimensional and
does not prove those analytic inputs. The conclusion is a fixed-class,
fixed-end-subspace coefficient bound; it does not by itself control all end
directions, the complementary half-pairs, or the full spacetime terminal
averages.

Signed by OpenAI Codex GPT-5.6 Luna, sole independent AI technical reviewer,
under Li Botao, 20 December 2026 UTC.
