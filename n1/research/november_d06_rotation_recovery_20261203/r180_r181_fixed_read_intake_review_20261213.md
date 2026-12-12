# R180–R181 bounded fixed-read intake: separate analytic review

13 December 2026, GPT-6.2 (internal AI reviewer), human operator Li Botao for the integration; original author Renko6626 / native ChatGPT Astra as attributed in [PR303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303). D06 / Issue #300, original signed Wilson–Majorana. Input main `3e219cd4244fdb40c252ff0aa2697d4fa638cf06`; upstream exact head `b114db28ad688ff252a0eaf2b310e389b8ea0dd3`. Coordination notice: [Issue #300](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/300#issuecomment-7659411261). No ownership transfer.

Selected four original blobs, unchanged:

- [tested_lie_bracket180.md](tested_lie_bracket180.md): `ba10dada42cbd9bb7c9a640849d6b9254357cd44`.
- [check_tested_bracket180.py](check_tested_bracket180.py): `02419b9d2327eab4cb9bc3dff0be60838e355cc0`.
- [signed_finite_read_bracket181.md](signed_finite_read_bracket181.md): `c679174659a7072badb24b43867fada1c0314eb4`.
- [check_face_words181.py](check_face_words181.py): `d36e3da095f55922578ca574ba2d8dc891c3a856`.

Upstream independent reviews: [R180](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b114db28ad688ff252a0eaf2b310e389b8ea0dd3/n1/research/november_d06_rotation_recovery_20261203/independent_review180.md) (`d90b868186573f6850e8da4cfe9601689a076b12`), [R181](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/b114db28ad688ff252a0eaf2b310e389b8ea0dd3/n1/research/november_d06_rotation_recovery_20261203/independent_review181.md) (`cae6f0a4a8c0268f170f9e69cece1bfe6033b6a3`). Inputs R178/R179 are already on main. The #528 original signed finite-read theorem and two-interval extension supply the uniform fixed-roster limit, not the physical growing-read limit.

## Analytic findings

The R180 true bracket-induced velocity includes both original hopping directions. The three-link weak coefficient table has two components with force pairing 0 and -8, hence a nonzero pairing. The leading finite-volume coefficient after inserting the exact free resolvent is rational in rho, and its large-rho test is nonzero: this proves nonidentity at generic positive rho, not a lower bound on a prescribed rho or mass trajectory. For the four-hop closed roster of Tr H^(2n), the Clifford trace on ordered slots i,j,k,l is 4(1-a-b-ab), a=(-1)^(i-k), b=(-1)^(j-l); negative slots count 2 binom(n,4)+binom(n+2,4)+binom(n+1,4). Subtracting twice this count from binom(2n,4) gives n(n-1)(2n^2-4n-3)/6. This is nonzero for every integer n>=2. With both oriented links and the AP seam kept, the plaquette coefficient is therefore nonconstant. The first rational-band coefficient can vanish for ell=1, but its next term has n=2 and is nonzero generically. Nothing in the argument determines a signed average or a uniform small-v lower bound.

For R181, the root of a closed nonwinding word stays fixed in each swap identity old=transported_face*new. Iterating yields an ordered product of actual based faces, including reversed orientations. The insertion trace against a single adjoint generator has zero constant term, so its exact telescope provides one extra actual chord beyond the two bracket factors. The scalar closed adjoint reader has the exact real-orthogonal identity Tr R-3=-||R-I||_HS^2/2. Thus the two centered scalar leading terms have degree two each; the marked trace has degree three. True signed means are expanded before applying #528, not replaced by a different measure. Simultaneous reversal of the centered Gaussian comparison annihilates the leading degree-seven term, also for coincident roots. All higher terms carry negative half-powers of beta and bounded finite-roster expectations. The result is strictly little-o(beta^-7/2) with fixed polynomial degrees and at most two bounded time intervals. It does not contradict the pointwise R180 obstruction. No uniform rate or physical growing sum is implied.

## Checks actually executed

Independent integer/rational JavaScript reconstructions, not byte-exact executions of the upstream Python scripts: the three-link stencil reproduced the exact two vectors and dot -8; 1,234,480 Clifford words for n=2,...,25 and 96 integer count/coefficient assertions; 279 rational SU(2) closed-word fixtures with 5,997 rooted oriented swaps and 837 closure/product/orthogonal trace assertions. The tests preserve the ordered word; they are finite diagnostics only. Upstream scripts retained verbatim for replay. Local git DNS failure prevented a fresh full repository build, original Python replay and Lean validation. No physical Haar integration.

## Scope

Accept the two bounded results for research intake, not a canonical gate award. Other R180/R181 geometry, full first moment, summable leading-coefficient estimates, and Lean modules remain at the upstream head. No new grade, projections, acceptance changes or source removal. Unpaid: signed summable remainder, genuine shrinking rational read, physical strict all-AP heat, tuned Ward denominator/sign and D10. The same fixed-read result is not independently credited again. 
