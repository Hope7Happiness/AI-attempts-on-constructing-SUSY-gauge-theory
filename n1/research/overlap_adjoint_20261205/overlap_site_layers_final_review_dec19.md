# Independent final review: twist, layers, and Haar fibers

## Revision and scope

The repository checkout and pinned revision are exactly
`d5ef01e8ec741d0c686754a5885ff92d15aa243b` (`git rev-parse HEAD`),
commit “Pin the expanded layer comparison in the Haar integral”. Reviewed:

- `n1/research/overlap_adjoint_20261205/overlap_site_twist_dec19.md`
- `n1/research/overlap_adjoint_20261205/overlap_site_layers_dec19.md`
- `n1/research/overlap_adjoint_20261205/overlap_site_fibers_dec19.md`

The layers note pins the flat input at
`fec3b2487b50b2ce03e25a7a839530db626e286b`; the twist note contains the
expanded product estimates used below. No repository file was modified. No
executable checker is supplied for these analytic estimates, so this is an
independent proof audit rather than a finite replay.

## Resolution of the four prior objections

### Uniform Fourier and product bounds

The revised twist note now gives the missing product lemma. It differentiates
the contour resolvent by the recurrence

`M_l=(2/d) sum_{j=1}^l binom(l,j) M_{l-j}`, with `||partial_p^l L_z|| <= M_l`,

and combines it with the `A_j (|k|+|p|)^(-1-j)` derivative bounds for `J`.
The fourth-derivative integral is bounded by `C |k|^(-4)`, and the nonzero
temporal aliases are bounded by

`4 C (eta N |k|)^(-4) sum_{s>=1} s^(-4)`.

The inserted spin matrices are explicitly handled by
`||A Y B||_1 <= ||A|| ||Y||_1 ||B||`.
This repairs the earlier gap concerning products of resolvents with `J`.
The `k=0` block is separately controlled by exponentially weighted time block
rows and columns. Twist factors have unit modulus, so the constants are
uniform in the holonomy angle, including the resonant limiting angle.

### Volume-independent trace-log majorant

Layers §2 now displays the summation over time origins and the Hilbert–Schmidt
estimate. For a fixed visit pattern it gives

`sum_{j_1,...,j_k} |Tr(V_{j_1}G_1 ... V_{j_k}G_k)|`
`<= 12 N^3 K^(2k) (sum_j e_j)^k`.

For two near visits, cyclic Cauchy–Schwarz gives

`|Tr(V_{j_i} A V_{j_l} B)| <= K^(2k) h_{j_i} h_{j_l} product_{u != i,l} e_{j_u}`,

so the near contribution is `C^k k^2 H_*^2 c^(k-2)`, with no residual
spatial-volume factor. The additional `8^k` hop count, `2^(k-1)` ordered
composition count, and contour/logarithm factor are explicitly included.
This resolves the prior missing majorant, subject only to the stated imported
free trace-norm estimates.

### Degenerate color eigenspaces

The degree-one argument now treats repeated eigenvalues directly. With
`Pi_theta` the eigenspace projection, the color contribution is
`tr_color(Pi_theta Z Pi_theta)`, which is invariant under a unitary basis
change inside the degenerate eigenspace. The proof no longer differentiates a
potentially singular eigenvector frame. The remaining scalar phase derivative
is taken with the comparison inverse held fixed, and the frame term is a
trace-zero commutator. This resolves the repeated-twist objection.

### Rank perturbation scale

The revised layers §4 explicitly proves the needed norm:

`||D_R-D_R#|| <= pi/(2N)+1/N`, and `tau=32/(N c_b) <= 96/N`.

Under the additional projection condition,
`tau ||P_R(X)-P_R|| <= 96 c/N`.
Together with the `C N` comparison inverse, the determinant-lemma and
Neumann estimates now have the required scale. This resolves the fourth
prior objection.

## Haar fiber and original-law audit

The fiber construction is correct at the stated level. A spatial spanning
tree on time zero plus all temporal bonds except the seam has `N V-1` edges
and is a full-lattice spanning tree. Gauge fixing it to the identity leaves
one seam transport `V_x=Y_x R`, with `Y_{x_0}=1`, and Haar measure factors as
`dR product_{x != x_0} dY_x`.

Principal logarithms of the remaining links are conjugated by the common
frame without changing their norms, so the set `A` is invariant. The selected
layer satisfies `h_l+h_{l+1} <= 16 H_*/(eta N)`, and the `S`-map preserves
Haar measure and all `e_j,h_j`. Only the exceptional temporal step changes
plaquettes. Since

`|log(w_beta(R',X')/w_beta(R,X))| <= C(1+beta)(h_l^2+h_{l+1}^2)`,

the assumption `beta <= B N^2` gives a cutoff-independent bound. The map
`R'=S R` is suitable for averaging over a fixed positive-Haar ball `B` about
the identity, where all eigenphases of `-Ad R'` stay at least `pi/2` from the
resonant phase.

The vacuum comparison at identity is also repaired: one-visit traces are
unchanged by color conjugation, while terms with one changed near visit have
an adjacent propagator at macroscopic seam distance and are controlled by the
flat trace-norm bound. Terms with two near visits use the displayed
Hilbert–Schmidt estimate. On `B`, the restored physical inverse has bounded
time blocks; the rank-12, `O(N^(-1))` replacement then gives
`p(D_{R'}(X')) >= C^(-1) p(D_1(X'))`.

After multiplying by the gauge density and changing variables in `S`, this
proves the stated restricted original-law estimate
`integral_A F T_b dmu_beta <= C integral_A F p dmu_beta`.

The final coefficient estimate correctly uses the pointwise source bound and
`integral_A p <= Z_0`, without dividing by a vacuum on singular histories.

## Remaining scope limitation

The theorem controls only the restricted set `A`. The fibers note explicitly
leaves `A^c` uncontrolled and does not claim a cutoff-independent lower bound
for its probability. Therefore the result is a valid restricted
original-law/Haar-fiber estimate, not by itself a full integral comparison over
all gauge histories. Any later global C14/C18 claim must supply a separate
estimate for `A^c`.

## Verdict

**Verified at the revised conditional scope.** The four prior proof-completeness
objections have been addressed in the text. The Fourier/product estimates,
near-seam Hilbert–Schmidt majorant, repeated-eigenspace Haar-map argument, and
rank perturbation scale are now explicit and internally consistent. The Haar
fiber theorem and original-law estimate follow on `A`, with the uncontrolled
complement remaining an explicit and material scope boundary.

Signed,

OpenAI GPT-5.6 Luna
`/root/luna_verification`
Li Botao
19 December 2026 UTC
