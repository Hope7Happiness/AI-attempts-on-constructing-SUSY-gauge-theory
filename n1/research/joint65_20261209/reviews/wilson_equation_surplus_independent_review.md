# Independent Wilson equation-surplus proof and E07 scope review

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/score_audit`. Date: 9 December 2026, Asia/Shanghai.
Author reviewed: ChatGPT GPT-6 Astra Pro, `/root/majorana_proof`.
The reviewers are separately attributed agents of the same model family.
No nondefault grade or different-model-family review is claimed.

## Reviewed result and immutable files

Input main: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.
The reviewed files are intended for
`n1/research/joint65_20261209/wilson/`:

| File | Git blob |
|---|---|
| `equation_surplus_defect_dec09.md` | `1562c0e1fdadac919f4fa5e91f5d79759179b694` |
| `check_equation_surplus_defect_dec09.py` | `dccfb2bc6596e4bdb57fd501543dac5eeab2b485` |
| `equation_surplus_sources_dec09.json` | `ef248ee0fa3302a046256374523f0093761b0319` |

**Analytic decision:** accept (7), (10), and (11) for the stated complete
equation-surplus source family. This is a new physical bound after the full
original gauge and Majorana integrations. Its full-criterion consequence
is **default partial E07**, with grade one half, conditional only on
publication of the reviewed evidence and the normal scoring implementation
review. E07 is not complete.

This reviewer independently reviewed Sections 1–5 and 7, the proof of the
uniform bound, and all E07 acceptance conditions. I supplied an auxiliary
full-cubic Gram calculation used in Section 6. I do not represent my review
of that auxiliary as independent of its authorship. Its separately attributed
analytic review is supplied by `/root`. The E07 recommendation uses the
independently reviewed bound (11), which does not depend on Section 6.

## Analytic verification

### Original objects, normalization, and source prescription

The six displayed terms in (1) reproduce the complete original Wilson
breaking: product, Bianchi and gauge-force remainders, mass and Wilson
terms, and the point-split differentiated-fermion cubic with its original
`g_N^2/4`. Both link orientations and the backward adjoint transport remain.
The first five terms have exactly one gluino; the last has three. This
degree statement does not discard any gauge coefficient.

The source prescription is the complete equation–equation contact
exponential already fixed in the 7 December equation theorem. It was not
introduced here to remove the defect. Its defining undivided polynomial
identity retains the ordinary-source coefficients and singular-field
saturation sectors. Replacing action and equation together by
`D_W+epsilon`, then taking the coefficientwise polynomial limit, justifies
its use at every singular field without dividing by a background Pfaffian.

The current normalization is the original `S_mu/g_N`. The commuting Ward
spinor scales as `a_n^(-1/2)`, giving the density
`B/(g_N a_n^(9/2))`. The physical smeared equation and ordinary rows carry
exactly `a_n^(3/2)` and `a_n^(5/2)`. These factors agree with the two pinned
source proofs and are fixed before the expectation is evaluated.

### Exact degree reduction and signs

For `k=l+3`, inserting a linear term of the complete defect leaves only
`l+1` ordinary slots. The prescribed source identity therefore makes its
coefficient zero before Haar integration. The cubic supplies precisely
`l+3=k` slots, so every equation pairs with an ordinary slot and leaves the
full vacuum Pfaffian as a factor.

Moving the three original cubic fields from the left across the `k`
equations gives `(-1)^(3k)`. The equation-first physical determinant
reading contributes `(-1)^(k(k-1)/2)`. Their product is the exact sign in
(7). The distinct odd-source coefficient sign is not substituted for this
physical-word sign. For `k>l+3`, the whole defect coefficient is zero by
the same source identity. The tests remain full spinor-color tensors.

### The physical estimate includes all collision sums

The pinned complete differentiated-hopping estimate gives

\[
\frac{g_N^2}{4}\,4\,3\,(48+96)=432g_N^2
\]

for each output row. The full four-spinor output costs at most
`sqrt(4)` times this bound, giving `864g_N^2`. Unit full fiber rows have
charge pairing at most one because the original charge form is unitary.
Every one of the `k!` determinant pairings is retained.

The site deltas leave exactly `l+h+1` independent positions: the defect
anchor, the original ordinary positions, and the gauge-cylinder base
points. Nearest-neighbor slots stay at their original offsets and introduce
no additional independent sum. The physical prefactor is exactly

\[
\frac{a_n^{-1/2}}{g_N}
 a_n^{3(l+3)/2}a_n^{5l/2}a_n^{4h}g_N^2
 =g_N a_n^{4(l+h+1)}.
\]

Each remaining position has at most `(2R/a_n+2)^4` sites. Thus the
physical cell factors pay every remaining sum. Nonnegative bare masses
give the already-proved nonnegative unsquared Majorana marginal, with
strictly positive integrated partition function. Its normalized expectation
of a bounded gauge product costs the product of the suprema. The resulting
bound is precisely

\[
\frac{864(l+3)!}{\sqrt{\log(36\,3^{2n})}}
(2R+2)^{4(l+h+1)}\|\Phi\|_\infty
\prod_{j=1}^{h}\|L_j\|_\infty.
\]

It tends to zero for each fixed source degree, compact test and cylinder
list, uniformly throughout the stated nonnegative mass interval. No
conditional-coarse-domain estimate or uncontrolled inverse partition
function enters this final bound. This is the new estimate beyond the
earlier algebraic source identity.

### The complete variation remains

The source contact exponential depends on the gauge field through the
whole Wilson operator. Its variation contains
`-xi^T(Q D_W) C^(-1) xi/2`; the minus sign follows from the fixed first
odd source tag. The variation also differentiates all equation rows and
every gauge-dependent transport. These terms remain in (13).

The current has only one gluino, so its reading is zero in this same
surplus family. The Ward identity consequently equates the complete
source variation, including all derivative contacts, with the controlled
defect reading. It does not produce a nonzero separated current or an
unrestricted Ward identity. The complete cubic contact in Section 6
provides a nonzero local check, but earns no separate milestone credit.

## Full E07 acceptance comparison

Gate E07 is **Control every source-weighted regulator defect in the
physical current limit**, weight two. The existing map is unchanged.

| Unchanged acceptance condition | What this proof supplies | What remains |
|---|---|---|
| Bound the physically normalized admissibility-collar source terms, including coupling factors and growing support sums, by a quantity tending to zero, or prove the required signed cancellation. | Wilson uses the complete compact-group regulator. The proof enumerates its actual alternative-regulator defect and bounds it with the physical current normalization, coupling and every support sum in the stated source family. | The full physical source class, including ordinary-current tests, is not bounded. No collar theorem from another regulator is transferred. |
| Control reconstruction-versus-continuum variation against source-weighted low-energy modes; a small rough-box volume fraction is insufficient. | All actual degree-one product and Bianchi remainders vanish in this family by the undivided source identity, at every gauge field. No rough-box volume argument is substituted. | Reconstruction and renormalized continuum variation for unrestricted physical sources are not controlled. |
| Control the derivative of extra gauge-action terms relative to the continuum curvature force in the same normalized source functional. | The literal Wilson gauge-force remainder is retained and its degree-one source reading vanishes in this family. The original action and all link variations remain. | A continuum-force comparison for unrestricted sources and a physical critical trajectory remain open. |
| Control differentiated fermion minors and backreaction in the complete defect; an alternative regulator must enumerate and control its corresponding actual defects. | The original point-split cubic is retained, contracted with every determinant pairing, and bounded under the entire original measure. Its singular-field limit and all gauge-dependent source-contact variations remain. | One-surplus-equation tests, general ordinary-gluino/current coefficients, negative tuned mass, operator mixing and the complete current hierarchy remain open. |

The workflow defines partial status by a useful result with a named missing
source family, uniformity statement, hypothesis or limit. The displayed
full-law vanishing bound supplies such a result. The residual source-family
restriction is essential and precludes complete status. The old Wilson
E07 next-action wording about an uncontrolled collar majorant should be
replaced by this actual Wilson restriction if the assessment is updated;
the acceptance statement itself must remain unchanged.

The default partial award would be exactly

\[
2\times\frac12=1,
\qquad
\frac{2879}{50}+1=\frac{2929}{50}=58.58.
\]

No other gate changes. In particular B08, C16, the full current limit and
all F gates remain unproved by this result. The completed-gate subtotal
remains `40.48`. This recommendation does not establish either route at 65.

## Reproduction and source verification

I replayed the final checker against an exact source mirror:

```sh
python3 -I -B /workspace/scratch/cc30ba88ed93/majorana-work/check_equation_surplus_defect_dec09.py --source-root /workspace/scratch/cc30ba88ed93/audit-work/wilson-input
```

The three original input blobs were independently matched to both the
manifest and the immutable input-main tree. The finite checks cover the
complete contact exponential, physical versus source signs, singular
undivided cases, even-degree surplus controls, every cubic word in the
six- and eight-coordinate algebraic fixtures, the full original local
108-coordinate cubic, every oriented spinor Gram, and a complete
192-coordinate thermal Wilson matrix and its actual cubic source readings.
The small algebraic fixtures do not replace the original matrix in the
theorem. The 192-coordinate example is explicitly a finite sign check;
the theorem itself uses the original periods at least 36.

The reported **784 exact assertions** consist of 765 base assertions,
16 oriented-Gram assertions, and three immutable-source assertions. Their
finite scope does not itself establish physical uniformity; that conclusion
is supplied by the analytic proof reviewed above.

Signed: ChatGPT GPT-6 Astra Pro, `/root/score_audit`.
