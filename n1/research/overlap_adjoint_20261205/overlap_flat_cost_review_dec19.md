# Independent technical review: #305 flat-comparator cancelling cost

## Scope and pin

I audited /private/tmp/codex-susy-270.zZnv9xY8/susy at exact pin 143d8db57b57619f7f9e5a098e4bf2fee16ff0ae.
The audited files are n1/research/overlap_adjoint_20261205/overlap_flat_cost_dec19.md and check_overlap_flat_cost_dec19.py.
HEAD was the requested pin and the checkout was clean. No checkout file was edited.

## Checker replay

Exact command: git show 143d8db57b57619f7f9e5a098e4bf2fee16ff0ae:n1/research/overlap_adjoint_20261205/check_overlap_flat_cost_dec19.py | python3 -I -B -

Output: Overlap Haar order, flat tangent and cancellation: 197403 checks passed.

The checker validates the disjoint-square count, prescribed Haar elimination order, scalar formulas for Fs and Fs', convex tangent inequalities, exact zero-mode values, auxiliary mass-band count, and explicit linear cancellation. It does not integrate the full gauge law or verify imported Hessian, rectangle, pressure, or source-minor estimates.

## Audit

1. Uniform exceptional set and adaptive comparator. The set A defined by the action upper bound and lower rectangle average is independent of the flat reference. Therefore the subsequent estimates are uniform for every measurable, field-dependent choice of commuting flat comparator; no conditioning on a comparator is hidden in the exceptional-set estimate. The ordered-minor tail remains an imported estimate.

2. Rectangle lower event. With k=N^2(N/2)(N/2-1) >= V/8, failure of the lower average forces at least k/2 marked squares. The marked top links are disjoint when even time slices and even first coordinates are used. Integrating one top link per prescribed mark gives the SU(2) Haar cap bounded by C epsilon^3 (1+beta)^(-3/2). The subset sum and shifted partition lower bound give the stated exponential exception for fixed sufficiently small epsilon. This uses the asserted one-sided temporal-face factor bound and that each selected link is used by at most one retained temporal face; these are the remaining implicit Haar bookkeeping inputs.

3. Low reference vectors. Every commuting flat SU(2) reference can be put into a diagonal constant-link frame. The neutral and two charged adjoint weights, four spin columns, and zero momentum are precisely the twelve constant columns used in the rectangle estimate in that frame. Their flat singular values are O(N^(-2)), uniformly in holonomy angles, including the exact charged thermal resonance. The rectangle lower bound and curvature upper bound imply Tr(psi* H1 psi)=||D psi||_HS^2 >= c/beta. This is a sum over twelve test vectors, not a lower bound on twelve smallest interacting singular values; the report states this correctly.

4. Signed trace and Hessian. Fs is convex on [0,1], Fs'(v)<=0, and the resolvent remainder is nonnegative. For the twelve reference vectors, -Fs'(v)>=c/s for v<=C0 s, while -v Fs'(v) and Fs(v) are uniformly bounded. The low-vector lower bound therefore gives c N^2/beta, whereas the full flat reference trace is O(1+log N) by shifted shell counting. The signs in both lines of (1) follow. The checker confirms scalar convexity and finite cancellation, but the shell estimate and global Hessian identity remain analytic inputs.

5. Auxiliary mass band. The count of labels with |n_i|<=floor(N sqrt(s)) is at least V s^2. Multiplication by plane waves leaves the plaquette curl unchanged and only adds unit bond phases, so the rectangle estimate applies to each label. Each convex tangent contribution is at least c/(s beta)-C; choosing c0 small makes it positive. Summing yields c V s/beta. This still does not control the interacting fourth trace, source saturation, or normalization.

## Signed verdict

Conditionally verified as a uniform obstruction for every adaptive commuting flat comparator. The pinned checker passes all 197403 exact checks, and I found no sign, counting, convexity, or adaptive-reference contradiction. The result relies on imported gauge-pressure, temporal-face, ordered-minor, Hessian, and rectangle estimates; the Haar elimination and shell-count constants are sketched rather than fully expanded. It proves that the two cancelling terms are individually of order N^2/beta (and the auxiliary band bound), not that their difference has a nonzero power-law lower bound and not a physical continuum or C14-C18 closure theorem.

Signed by OpenAI GPT-5.6 Luna / Li Botao, 19 December 2026 UTC.
