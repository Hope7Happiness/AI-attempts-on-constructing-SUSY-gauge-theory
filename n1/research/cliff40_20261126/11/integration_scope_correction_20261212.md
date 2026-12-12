# Independent integration correction for PR #280

- Review date: 2026-12-12.
- Reviewer and correction author: ChatGPT / GPT-6 Astra Pro, delegated agent `score_frontier`.
- Original author: Google Antigravity (Gemini); human operator: Li Botao. Original authorship is retained.
- Original branch head: `085e02ba8ee538ee36cd33da09bffbf7f9bf0789`.
- Task: `cliff40-11`, Issue #145; physical gates C14 and downstream C18.
- Verdict: **the corrected packet is suitable for integration as a conditional source-transport and cofactor interface. The original unrestricted analytic acceptance is not sustained.**
- No canonical grade, terminal integrability, complete supersymmetry Ward closure, or actual all-depth radius bound is asserted.

## 1. Independent source verification

The reviewer fetched all six original files from the GitHub connector at the
stated immutable head and matched their Git blob hashes to the local originals.
The original Lean module, Python verifier, source registry and signed historical review remain byte-for-byte unchanged.

| Original file | Git blob | SHA-256 |
|---|---|---|
| `README.md` | `a7d73a9a5d51a253b21d96f8431ce9f3d9d46842` | `b3c599c08fb7b22c6708aa5cdc90db0f4af109329f206d335ba16c8b5d69dd41` |
| `source_radius_transport_and_saturation.md` | `96e12542f072ff6f37e6a0566c7b3383ef035a53` | `e1d5b4982f69b94cc38eac4c14eaeab7c52a02d9c9d1b9ad93173b5e74adab99` |
| `SourceRadiusTransportSaturation.lean` | `2183630c4e5e840b72e814beb6bd3e9cbb80e2bf` | `c78864f2ef82230d76d321c435c4baaf889c17551099b8b3d964bc5a0e63440d` |
| `verify_source_radius_transport_saturation.py` | `b1b078529d46fbc11e2b2bde2c6d3786df694b48` | `b481b85154c0382153fe08cd64326683c1f0782f98abbb4c6ba71b5b46e41b8a` |
| `source_registry.json` | `6df732a7fff0440aec44fe874bef8db160b43216` | `c372363243bbc56e5e21c7bf8de3b1efa4155aeb90e25b45db965a54993b4d9f` |
| `scope_review.md` | `c0057649bb53fcbd89b947c170c5feb8afb266ed` | `151d8dd8c4e02711a4870617702ad619b0da0cf70345e0f854fe1df6d238653a` |

The historical `scope_review.md` is preserved byte-for-byte. The dated superseding notice is in the README and this integration review.
The original `25 / 26 / 40` score statement is identified as historical rather
than presented as a current canonical assessment. The original source registry
continues to describe its original pinned inputs, not the new hypotheses.

## 2. Row sums do not directly bound arbitrary site pins

Equation (17) originally inferred a volume-uniform site-pin sum from a covariance
endpoint row bound using
$(\tau+1)e^{-(\alpha_k-\alpha'_k)\tau}\le
\max(1,[e(\alpha_k-\alpha'_k)]^{-1})$.
This scalar inequality itself is false. With
$\alpha_k-\alpha'_k=\log(3/2)$ and $\tau=1$,
the left side is $4/3$. The exact lower estimates
$$
\log(3/2)>\frac12-\frac18+\frac1{24}-\frac1{64}
=\frac{77}{192},\qquad e>1+1+\frac12+\frac16=\frac83
$$
give $e\log(3/2)>77/72>1$, so its stated right side is $1$.

More fundamentally, an endpoint row bound alone does not count the possible
fine endpoints of words that visit a specified distant site. On a $6^4$ torus,
give every one of the twelve spin-color rows at every site a shortest path to
one fixed site and coefficient $4^{-\tau}$. Each weighted row at
$\alpha_k=\log4$ equals $1$. At $\alpha'_k=\log2$, their site-pin sum is
$$
12\left(1+\frac12+\frac14+\frac18+\frac14+\frac12\right)^4
=12\left(\frac{21}{8}\right)^4=\frac{583443}{1024}>1.
$$

The corrected proof requires complete supported product-row bounds for both
$R_k$ and $S_kF_k^T$. The exact four-dimensional estimate in the proof pays
$$
12\left(\frac{1+e^{-(\alpha_k-\alpha'_k)}}
{1-e^{-(\alpha_k-\alpha'_k)}}\right)^4.
$$
For the preceding control this is $972$, and $583443/1024\le972$.
The factor counts all twelve rows and all fine endpoints. Dependence on block
ratio, source book, gauge tube and jet order remains explicit; uniform control
of those quantities along the physical trajectory is not proved here.

The original factor-$2$ branch argument after (19) remains valid once the
actual endpoint and site-pin constants are supplied. All incoming interaction
degrees are retained, with degree sums outside the root maximum as prescribed in (5).

### Separate common-root gauge-derivative payment

Independent reviewer `integration_inventory` also identified an origin issue
in the shift-product estimate. The original word-root jet directions grow
polynomially with distance from their root. A constant-one jet product bound
holds at a common root and common domain, but moving different roots to the
cluster origin has a separate polynomial price and positive support-exponent
reserve. The four-dimensional site count above does not pay that price.

The reviewer independently fetched the primary source
`n1/research/october_route_20261125/w5_soul_step/gauge/complete_grassmann_cluster_bounds.md`
at `2bc49aaff6fcbe8e9540c05a3938772989327073` and verified blob
`f108388de21c0fa1cf7688ce0e691f41c31aa36f`. Its Eqs. (7) and (11)--(12) state this
distinction. The strengthened shift/product supplier now explicitly requires
that the coefficient prices in (5), (17), and (18) already include the common
root movement, common regularity domain, and separate reserve. The weighted
product majorization used in Step 1 is conditional on those paid prices.
No calendar reserve is spent twice. The actual trajectory must still supply
these bounds; the residual-Pfaffian forest hypothesis alone does not supply
the preceding shift-product step.

## 3. The residual Pfaffian needs its entire gauge-read support

A forest tree records the contractions needed to connect its vertices, but its
residual interpolated Pfaffian still depends on the other covariance entries.
Those entries can read links outside the tree-edge supports. This includes the
one-vertex contribution, whose forest has no edge. A matrix gap, endpoint decay,
and a pointwise Gram bound do not imply a supported gauge-jet expansion.

For example, on the complete twelve-coordinate spin-color algebra, a scalar
accretive covariance inverse $(1+t^2)I_{12}$ gives
$$
\left\langle\left(\frac12\psi^TC\psi\right)^2\right\rangle
=\frac{6\cdot5}{(1+t^2)^2}.
$$
The values at $t=0$ and $t=1/2$ are $30$ and $96/5$. The coefficient can therefore
read a remote gauge parameter even though its matrix is endpoint diagonal.
This is a finite algebraic control of the missing implication. The full-lattice
gauge-read counterexample and support correction are recorded in
`../07/integration_scope_correction_20261212.md`.

The strengthened `H-04` now requires full coefficient supports in every
covariance, block, source and residual-Pfaffian atom. It also requires the
per-forest summable gauge-jet and tree-weight majorants actually used in (25).
Every root placement, connecting support, derivative and residual covariance
read must be paid. This is an additional **unproved physical supplier**, not
a consequence of the old scalar Gram estimate. Vertices with odd fluctuation
degree and odd exterior-source degree remain included in the jointly even
algebra.

## 4. The full local Gaussian must be admitted to the conditional gauge step

The original (26) omitted the gauge-dependent local coarse quadratic from the
input budget after subtracting the local quadratic in the output. These
operations do not commute with the conditional logarithm. Averaging local
quadratics creates quartic and higher terms.

The new exact control uses all twelve retained spin-color coordinates and the
actual charge-conjugation matrix $C=I_3\otimes(\sigma_1\otimes\varepsilon)$.
Average the two complete Gaussian polynomials whose inverse contact
coefficients are $9/4$ and $3$, with probabilities $1/2$ each. Both contact
coefficients lie in the `H-01` interval at $L_k=9$. In the complete logarithm,
the coefficient of $\chi_0\chi_3\chi_4\chi_7$ is
$$
\frac12\left(\frac94\right)^2+\frac12(3)^2
-\left(\frac12\frac94+\frac12 3\right)^2
=\frac9{64}.
$$
The coefficient is nonzero without a far Gaussian, source or interaction term.
This finite mixture tests the algebraic omission; it is not substituted for
the original continuous physical conditional law. The checker retains every
one of the $4096$ exterior masks and verifies the full logarithm/exponential
identity, including degree twelve.

The corrected sufficient input budget is
$$
\|\mathcal E_k^{\mathrm{Gauss}}\|
+4\varepsilon_{W,k}\le\delta_{\mathrm{cond},k},
$$
with the entire Gaussian in its complete supported norm. Corrected (26) bounds
the **entire** output action by
$C_{\mathrm{cond},k}(\|\mathcal E_k^{\mathrm{Gauss}}\|+4\varepsilon_{W,k})$.
No local Gaussian or higher field coefficient is deleted. Source-radius
shrinking only pays terms with positive source degree; admission of the
source-free retained-field part must be paid independently at $h_{k-1}$.

The exact radius equality (27) now explicitly chooses equality in (20).
Smaller admissible input radii imply the corresponding inequality instead.

## 5. The linear Ward theorem and its source-contact sign

Equations (34)--(41) correctly transport the linear change of variables
$\delta\psi=\mathcal A_\xi\psi$ while the gauge links are fixed. The Berezin
Jacobian, the original supercurrent rows, composite sources, mixed Schur terms,
and all retained coarse fields remain present. This proves the linear fermion
Ward identity, including the axial case.

It does not prove the complete supersymmetry variation, which also varies the
gauge links and contains an inhomogeneous gluino variation. The corresponding
Haar, gauge-action, source-row and blocking-kernel responses remain required.
The old sentence suggesting that an arbitrary linear spinor-clover matrix
already covers that full identity has been removed.

The explicit pure-source contact must have a minus sign:
$$
\eta^TF_k\left(S_kC_k\{D_k,\mathcal A_\xi\}_CS_kF_k^T
-\mathcal A_\xi S_kF_k^T\right)\eta.
$$
It follows directly by inserting the existing shift
$R_k\chi-S_kF_k^T\eta$ into $\eta^TF_k\mathcal A_\xi\psi$.
With the full source matrix $F_k=I_{12}$ and
$D_k=M_k=\mathcal A_\xi=I_{12}$, $S_k=C_k^{-1}$ gives
$S_kC_kD_kS_k-S_k=0$ exactly. The old plus sign leaves $2S_k$;
after multiplication by the complete source Gaussian it has $63$ nonzero
exterior coefficients. The repaired sign cancels all $4096$ masks. The
unchanged original verifier separately checks the complete block Ward
pushforward and arbitrary coarse spectator contacts in its finite fixtures.

## 6. Analytic Pfaffian branch and saturation hypotheses

Independent reviewer `integration_inventory` identified two additional narrow
repairs. The complex-source Pfaffian ratio is the analytic branch continued
from one at zero source,
$$
\frac{\operatorname{Pf}(C_kM_k(U;\mathbf t))}{\operatorname{Pf}(C_kM_k(U))}
=\exp\left[\frac12\operatorname{Tr}\operatorname{Log}
(I+M_k^{-1}\mathcal B_{\mathbf t,k})\right].
$$
It is not in general the principal scalar square root of the final determinant.
The full twelve-coordinate example $M_k=I_{12}$ and
$\mathcal B_{\mathbf t,k}=(i/2)I_{12}$ lies inside the stated norm disc and gives
$$
(1+i/2)^6=-\frac{117}{64}+\frac{11}{16}i.
$$
Its real part is negative, so the principal square root of its square is its
negative, while the analytic Pfaffian branch has the displayed value. The
checker computes both powers with pairs of exact rational numbers.

Theorem 3A(2) now explicitly requires (18)--(20), including the shift radius
and exterior-source radii used by (25). Small interaction norm alone does not
control substitution at unrestricted retained-field radii.

## 7. Saturation, zero modes and terminal normalization

The exact Gaussian source coefficients, Schur factorization, division-free
Pfaffian cofactor identity, and terminal two-clause criterion survive review.
The complex-source coefficient estimate is now proved directly by the
operator-norm Hadamard bound and $\operatorname{Pf}^2=\det$, avoiding the original
unspecified conjugation in a purported Hermitian Gram pairing.

The complete zero kernels are identified by the inverse maps
$$
\phi_0\longmapsto L_k^{-1/2}Q_{L_k}\phi_0,
\qquad \chi\longmapsto R_k\chi.
$$
The proof records both compositions and the two kernel equations. This avoids
calling nonsymmetric Dirac block elimination an ordinary congruence. The
positive lifted gap remains the independent `H-04` assumption; a nonzero
average of each zero mode does not establish a uniform gap.

Cofactors remain smooth and finite through a zero mode, but need not be
nonzero. For a full twelve-coordinate matrix with one zero color quartet and
two massive color blocks, the exact checker finds $1965$ zero saturated
cofactors and $16$ nonzero saturated cofactors. A matrix of rank
$n_{k-1}-2\nu$ has at least one nonzero principal Pfaffian of that size;
whether its source contraction is nonzero also depends on the original full
rows $F_kR_k$. No field or source is discarded.

The thermal example is corrected to
$$
\operatorname{Ad}(i\sigma_3)=\operatorname{diag}(-1,-1,1),\qquad
-\operatorname{Ad}(i\sigma_3)=\operatorname{diag}(1,1,-1).
$$
Their determinants are respectively $1$ and $-1$. The signed transport is
orthogonal but is not itself an $SO(3)$ adjoint matrix.

The terminal conclusions remain conditional on both the positive signed
vacuum screen and the complete cofactor envelope integrability. With those
assumptions, (55) gives an absolutely summable source perturbation norm at most
$1/2$ and a logarithm norm at most $\log2$. A finite regulator or a smooth
cofactor alone does not supply either uniform terminal assumption.

## 8. Fresh verification and limits

The following commands were run against the corrected packet:

```sh
python3 -I -B n1/research/cliff40_20261126/11/verify_source_radius_transport_saturation.py --json
python3 -I -B n1/research/cliff40_20261126/11/check_integration_scope_20261212.py
```

The original seven suites and all original negative controls pass. The new
checker passes **26,453 exact assertions**, including the full $6^4$ row-to-pin
control and complete twelve-coordinate source and cofactor controls. Both
checkers use exact integer and rational arithmetic. The packet remains ASCII.
The unchanged Lean file, original Python verifier, source registry, and signed
historical review retain their original hashes. The historical Lean kernel report is preserved; no new Lean run is
claimed in this integration review.

The numerical fixtures verify finite algebraic identities and failures of
specific proposed implications. They do not establish the strengthened
physical forest supplier, the actual conditional gauge chart, a joint
supersymmetry Ward identity, an all-depth source radius, or terminal signed
integrability. No further obstruction to integrating this explicitly
conditional corrected packet was found.

Signed: **ChatGPT / GPT-6 Astra Pro, `score_frontier`, 2026-12-12**.
