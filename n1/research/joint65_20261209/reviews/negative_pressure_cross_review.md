# Independent cross-review of the negative-mass Wilson pressure theorem

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro,
`/root/overlap_proof`; a distinct instance from both authors.
Date: 9 December 2026, Asia/Shanghai.
Base input: `ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d`.

**Decision:** accept the original-normalization pressure theorem on
\(m>-1\), \(\beta\ge0\), original even \(N_t\ge2\), and every spatial
\(L\ge3\). The proof supplies a new negative-mass physical domain for the
existing vacuum-pressure estimate. It supplies no additional milestone
credit and no uniform complete normalized-source bound.

## Frozen reviewed files

All paths in this table are relative to the parent research directory.

| File | SHA-256 |
|---|---|
| `wilson/negative_mass_pressure.md` | `9593ad86894cb18986348539f3032e7b1693255d29218fa6cd5bab41da35ba85` |
| `wilson/check_negative_mass_pressure.py` | `96cc6d614ec05288799537b514e7b08854d0cf38f2c1e682fb6e1a225950d57d` |
| `wilson/negative_mass_pressure_checks.json` | `8f97acb8fc3381f7be5abe4eceedf5be3ce1debaf7618e8df9fd6b6e91c420f8` |
| `wilson/spatial_pressure_constant.md` | `c8a38b886a170f84bfc4b3da62f192bc43f5ebd3cc0d5523a8149bcea80c4da2` |

The reviewer read the complete main proof, the sharper coincident-source
bond proof, and the relevant original source-transfer construction.
The latter's full local copy was independently hashed to Git blob
`75324f1cb1179284b54652d2eb2dc8f16e2087a5`, SHA-256
`2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3`.

## Analytic checks

1. **Signed spatial weights and the physical denominator.** Real weights
   in \([-1,1]\) preserve the complete charge relations and the spatial
   contraction bound. Consequently
   \[
   (m+1)1\le M^{-1}\le(m+7)1,
   \qquad \kappa=\frac1{2(m+4)}<\frac16.
   \]
   The original one-slice density remains positive, and the exact
   coincident two-field source map gives the complete bond bound
   \(12/(m+1)\). Nonnegative, spatially varying temporal plaquette
   couplings still give positive convolution operators. The original
   invariant vector proves that the resulting physical transfer is
   nonzero, including at zero cut coupling. The proof therefore uses the
   same strictly positive ordinary thermal partition throughout; it does
   not require pointwise positivity of the many-time Pfaffian.

2. **Every affected plaquette has a valid spatial representation.** For a
   cut perpendicular to \(j\), an affected \((j,\mu)\) plaquette admits
   two axes outside that plane. The complete interpolation is homogeneous
   in either such axis, its temporal fermion hoppings are intact, and its
   temporal spin structure is antiperiodic. In that representation the
   plaquette is a spatial multiplication operator of norm at most two.
   Source-transfer equations (19)--(24) bound its expectation in the same
   normalized integral. Equation (20) permits every positive transfer
   period; odd auxiliary spatial lengths introduce no extra assumption.

3. **Orientation and seams.** The full charge-preserving proper spin
   rotation has determinant one. Permuting twelve-coordinate site blocks
   gives positive Berezin sign; reversing a coordinate by
   \(x\mapsto R-1-x\) preserves the standard antiperiodic wrap. Moving a
   seam by a site sign also has Jacobian \((-1)^{12}=1\). Link inversion
   preserves normalized Haar measure, and the canonical scalar depends
   only on the unchanged total number of sites. No parity trace or extra
   Pfaffian sign enters the rotated representation.

4. **Cutting and reclosure.** Each affected plaquette contains two
   selected links. Thus its distinct count is \(3N_tn_{\rm cut}\), and
   \[
   |\partial_s\log Z(s)|
   \le\left[\frac{12}{m+1}+6\beta\right]N_tn_{\rm cut}.
   \]
   At the open endpoint, every discarded link has Haar integral one.
   Retained plaquettes, including all corners, lie in their own slab.
   Each slab retains the onsite coefficient \(m+4\), complete field,
   temporal law and orientation. Fresh closing links have independent
   normalized Haar measure and are absent at that same endpoint.
   Deletion and reclosure are two separate positive interpolations.
   Every factor is periodic again before the next direction is cut, so
   no unavailable open direction is used as a periodic time axis.

5. **Constants and limits.** Three cut-and-reclose stages cost
   \[
   \frac{6}{L}\left[\frac{12}{m+1}+6\beta\right]
   =\frac{72/(m+1)+36\beta}{L}.
   \]
   Changing the three original spatial seams has parameter length two,
   hence adds \(72/((m+1)L)\). This proves
   \[
   |p_{N_t,L}-p_{N_t}|
   \le\frac{144/(m+1)+36\beta}{L}.
   \]
   Common multiples give the Cauchy bound for every integer spatial
   size at least three. Positive transfer power sums and the largest
   eigenvalue on one fixed side-four cube give the stated finite temporal
   limit. Uniformity of the displayed spatial error then gives the joint
   limit at fixed bare parameters. No temporal rate or moving-coupling
   bulk-density convergence is assumed.

## Independent replay and scope

The reviewer independently ran, with exit status zero:

```sh
python3 -I -B n1/research/joint65_20261209/wilson/check_negative_mass_pressure.py
```

All **393,860 exact assertions** passed, including the odd spatial
\(9\)-to-\(3\) case, complete corner incidences, both separate open
endpoints, signed seam contractions, full spin-charge identities and
three immutable source-file hashes. These finite checks verify the
specified identities and geometry. The interacting pressure conclusion
uses the analytic transfer argument reviewed above.

The physical mass-window coefficient is exactly
\(373248/2591+36\beta\). The moving family gives the boundary error
\((373248/2591+144\log N)/N\), with no assertion about convergence of
the varying bulk density. The prescribed accumulated scalar, common
tuned trajectory, and complete ordinary-gluino/current estimates remain
open. The existing C18 partial grade remains unchanged.
