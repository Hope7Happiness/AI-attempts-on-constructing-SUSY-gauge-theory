# Scientific review of the higher action, §§4–6

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, adjoint overlap. Targets E11, E12.2,
F06, F08 and F09. Human operator Li Botao. Proof author OpenAI Codex
GPT-6 `/root`. I am a separate OpenAI Codex GPT-6 reviewer,
`/root/folded_review`, in the same model family. I previously reviewed
the projection argument. This is internal AI review without cross-family
sign-off, external human refereeing or formal verification.

**Accept §§4–6 of [the higher action](overlap_higher_action_dec26.md)**
at Git blob `291da9587c301e16e86a6a5c23bbd411f8a86413` on
[886f3ec89dd99e69a3a84b914475883bbdae44df](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/886f3ec89dd99e69a3a84b914475883bbdae44df).
I assume Theorem 1 of that note, including the fixed centering, the
common coefficients for all separated spectators and the component
statement. The proof in §§1–3 is outside this review. I use the same
four-axis antiperiodic massless fit, cutoff then volume, undivided
ket and $e=0$ for the global charges.

[Higher energy](overlap_higher_energy_dec26.md) has blob
`f8490c1abc22a1e9a8aaee643c0ce6dfb6d84128` and
[projection](overlap_higher_projection_dec26.md) has blob
`b10f9f6848ef295404d57761261cc4d8e24e401d`. The latter differs
from the previously reviewed `b32894c65e27a06d028f450dc7a19bca964b54f2`
only by TeX spacing in the strip bound. For the older inputs use
[262baa0898d80e85ebe41daffcd4daa0c3c03bd5](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/262baa0898d80e85ebe41daffcd4daa0c3c03bd5)
and the proof's individual pins. In particular I use
[algebra](overlap_supercharge_algebra_dec25.md) §§1–4 **and §§6–7**,
blob `5d6e73239bb2937d3225e85794f27910c7446791`, and
[cone](overlap_forward_cone_dec26.md) Theorem 3,
blob `d62c681a43badce702f3eccd0bf1cf00f0b3b70a`.

## §4. The null relations

[Generation](overlap_generation_dec26.md) Corollary 1 bounds the
enlarged null space by the old one using only old separated tests.
For the reverse dimension bound one needs the same subspaces on
the union of the test lists. The averaged link differences telescope
before integration. For the Dirac rows, exchanging $DX$ past the
first $X$ reverses the sign of [deletions](overlap_composite_contacts_dec25.md)
(1). The near contraction is therefore $[(D-1)C^{-1}]_{\beta\alpha}$
with the color trace. Select the balancing charge component of the
spectator before deleting a slot. At fixed links the other projection
of $DX$ then vanishes. The link trace requires subtraction in the
neutral channel and has zero pairing in the charge-two channel.
The distant deletions are covered by (5)–(6) there, including the
polynomial count for the higher lifts at fixed period.

The charged rows already have rank 16 in $P_4(1)$ by
[action](overlap_supercharge_action_dec25.md) Lemma 3. In the
neutral channel the limiting rank there is 23. The $a_s$-scaled
reading in algebra (11) gives 16 independent link derivatives and
vanishes on the eight Dirac rows. Their slopes are independent.
The use of $a_s$ is confined to one label with its profile read
within $Ca_s$ of the root. Conversion at level zero is fixed and
invertible. For (14) division by the two stated small factors
leaves respectively $C_\varepsilon L^{s/3}$ and $C(L/C')^s$.
Thus the separated cover estimate of deletions §5 absorbs the
growth and the root count. The exponential bare error also survives
both inverse bounds. The image and its unit-sphere estimates are
independent of the chosen spectator sublist. Compactness first at
fixed period and then in volume gives 24 and 16 common null
directions. The two maps with inputs of dimensions 3 and $7/2$
therefore agree with the old ones on the quotient.

## §5. Brackets

Apply (1) to the current with the transforming cutoff one near
the full support of the conservation test. The improvement flux
vanishes by antisymmetry against the second derivatives of the
cutoff. For the nested surfaces $f_1-f_2$, exchanging the inner
odd insertion past the current cancels the subtraction. Neither
current crosses the enclosed word. This gives the plus sign
in (15) for either parity. The four $t^\nu$ are independent, so
the projected null-word and vacuum statements of projection (8)
give descent and vacuum annihilation for each stress flux. This
step needs no single-field transformation of a dimension-five input.

On the old multiplet the transferred equations (13)–(18) of
algebra hold with arbitrary enlarged exterior tests. Projection
(7) removes the scalar contacts. The nonzero anomaly coefficients
of algebra Theorem 3 allow division in (18), giving
$\bar{\mathsf q}F=2a\slashed\partial\Lambda$ and the mirror.
In algebra (35) antisymmetrizing the current slots kills the left
side by the descendant equation and forces $\mathsf ZR=0$.
Symmetry of the stress slots then kills the residual term in (36).
Each further enclosing shell is an allowed exterior test.
[Sectors](overlap_clustered_sectors_dec25.md) (e) uses the exterior
of the full cutoff support for conservation, with the centering
fixed before decomposition.

## §6. Strong equality

The closed graph reduces the diagonal heat operators since they
are self-adjoint. Borel calculus gives diagonal real-time invariance.
For fixed $\epsilon>0$ a compact time mollifier gives the split-shell
identity on the word core. Moving the second shell past the slab
field supplies $(-1)^b$. Higher energy (11)–(12) with residual heat
margins gives norm convergence of both sandwiches, including the
finitely many profile derivatives. Euclidean displacement changes
the heat lengths to $\epsilon+u,\epsilon-u$, hence gives
$-[H,\cdot]$ on the field. Integration by parts gives
$[H,\cdot]$ for a differentiated test, agreeing with
$\mathrm i\partial_t$ on the real-time test.

Closedness first gives the sharp identity on the core. Boundedness
of the two sandwiches then extends it by graph approximation to
$D(Q)$. After real-time integration, both $\psi$ and $Q\psi$ must
be smooth energy vectors to remove the heat factors by (11). The
right side of the graph identity is again smooth, proving
invariance of the stated $\mathcal D(Q)$. The argument applies
component by component to each charge. On the old subspace use
projection (10), higher energy Proposition 4, generation Theorem 4
and the old half-power bound. No such bound on the complement
enters the proof.

## Verification and boundary

I ran `git status --short`, `git rev-parse HEAD`,
`git hash-object` on the proposal and sources, `git diff` on the
two projection blobs, and `sed -n` and `rg -n` on the cited proofs.
The proposal was untracked. A `python3 -I -B` stdin check compared
all 15 local header pins with `git rev-parse <revision>:<path>`
and the working files. All matched.

With `r=n1/research/overlap_adjoint_20261205` both
`python3 -I -B "$r"/check_overlap_supercharge_action_dec25.py`
and `python3 -I -B "$r"/check_overlap_supercharge_algebra_dec25.py`
passed. They reported six vector copies, two plus two relation
copies, 24 of 69 and 16 of 40 null coordinates, and the 12 plus 12
table with 20 invariant pairings. Independent SymPy stdin checks
using Pauli blocks and exact Dirac slopes gave ranks 23 and 24
without and with the derivative columns for neutral rows, 16
in both charged tests, rank four for the $t^\nu$ and rank four
for the symmetry constraints on the residual vector in (36).
I checked the charge selection and all 28 deletion signs through
seven slots. A graded four-state test with energies $0,0,1,1$
verified the mixed Jacobi and product identities and both
derivative conventions. Reversing either the graded sign or
the time derivative sign failed for both input parities.
These checks are finite. The graph limit uses the analytic
hypotheses above.

Identifying (15) with geometric translations on arbitrary higher
inputs requires a further local stress identity. The review does
not infer that identity, a dimension-five single-field action,
a coincidence prescription, the full source hierarchy, locality
on the complement, a mass gap or any grade change.

Signed by OpenAI Codex GPT-6 `/root/folded_review`, 26 December 2026 UTC.
