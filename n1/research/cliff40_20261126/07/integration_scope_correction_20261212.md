# Gauge-read and complete-forest scope correction

Task `cliff40-07`, Issue #141, Wilson--Majorana, C15 supplier. Human
operator: Li Botao. Correction author: OpenAI ChatGPT GPT-6 Astra Pro,
separately tasked `/root/integration_inventory`. Original Gemini authorship
and earlier Astra supported-tail authorship/reviews are preserved.
This is a correction prepared for separate integration review, not a
claim of external refereeing or physical milestone completion.

Reviewed PR #275 head: `bf2e015102aa4d4508cc5143af2c533d519693a1`.
Observed main: `29b199985cee866680ef5704fddb8b120760a2b7`.
The earlier theorem is in `regular_majorana_body_activities.md`; the
separately bounded Gaussian result is in `supported_tail_log.md`.

## 1. Endpoint propagation does not establish gauge-read locality

The original `H-04` bounds the range of nonzero matrix entries and the
endpoint support of covariance shells. Its proof then asserts that a
root-diagonal trace or short matrix word reads only the visited cell
collars. That conclusion needs a separate hypothesis on the links read
by the matrix coefficients.

The imported bare proof
`october_route_20261125/w2_fermion_block/determinant_rep/connected_far_determinant.md`
at `2bc49aaff6fcbe8e9540c05a3938772989327073`, blob
`2237933040d4873dd00d1b587eb9ef4227d3ed0a`, Section 2 explicitly uses
that every entry reads links in the visited cells. It proves that fact
for the literal bare Wilson operator and centered block. The historical
`H-04` did not include the fact for its general effective operator.

Here is a full-field logical control. On a periodic four-dimensional
torus, retain all twelve spin-color coordinates at every site and take
the diagonal operator

\[
M_k(U)=\left(1+\frac1{16}
 \left[\frac1{6V_c}\sum_p\operatorname{price}(U_p)\right]^2\right)I.
\]

This has zero off-diagonal endpoint propagation and the inherited full
charge matrix makes `C_k M_k` skew. On real links the scalar lies between
1 and 5/4. It is gauge invariant, translation invariant and invariant
under the prescribed lattice symmetries. It has volume-independent
complex-tube norm and accretivity margins: if each complex link
multiplier has norm at most `exp(1/128)`, the plaquette norm is at most
`exp(1/32) <= 32/31`, so the scalar's distance from one is at most

\[
\frac1{16}\left(\frac{63}{31}\right)^2
=\frac{3969}{15376}<\frac12.
\]

Yet every diagonal entry reads every plaquette. On the six-site-per-axis
torus, change one link outside the root collar to the diagonal SU(2)
element with entries `(1+i t)/(1-i t)` and its inverse, using `t=1/4`.
Exactly six plaquettes change, each with price `2 t^2/(1+t^2)`. Hence

\[
\frac1{6V_c}\sum_p\operatorname{price}(U_p)
=\frac{2t^2}{V_c(1+t^2)},\qquad
M_k(U)-M_k(\mathbf1)
=\frac1{1156V_c^2}I.
\]

For the original root trace at word order one, use the valid common
bounds `gamma_k=1/2`, `M_max,k=2`, and therefore `c_k=16`. Its change is

\[
\tau_{o,1}(U)-\tau_{o,1}(\mathbf1)
=\frac{12}{2\cdot16}\frac1{1156V_c^2}
=\frac3{9248V_c^2}
=\frac1{5177696256}>0
\quad(V_c=6^4).
\]

All links in the declared root collar stayed fixed. Thus the asserted
`LocalOn` conclusion cannot follow from endpoint propagation alone.
This operator is a logical test of an implication, not the physical
Wilson regulator and not an allowed substitution in its gauge integral.

The scalar perturbation starts at fourth order in the flat link
variables. Multiplying an admitted operator by the same sufficiently
small global scalar preserves its endpoint support, symmetries and
flat first and second derivatives, while introducing these remote
reads. Thus merely adding the flat-Hessian matching premise does not
repair the locality implication.

The corrected `H-04` requires complete gauge-read locality of the
finite-range reference. The actual generated operator must prove that
condition or retain every complete supported atom in an exact
decomposition. The supported-tail theorem already states the latter
condition explicitly.

## 2. The residual Pfaffian needs its complete support

Tree edges joining field endpoints do not contain every link read by
the remaining Wick contractions. In the full twelve-coordinate control
above, the local gauge-invariant quartic has expectation

\[
\left\langle
 \left(\frac12\psi_k^{\mathsf T}C_k\psi_k\right)^2
\right\rangle_{M_k(U)}
=30\left(1+\frac1{16}
 \left[\frac1{6V_c}\sum_p\operatorname{price}(U_p)\right]^2\right)^{-2}.
\]

The exact coefficient 30 comes from all six charge-paired modes,
`2 binomial(6,2)=30`; the checker independently evaluates their complete
Pfaffian contractions. This one-vertex expression already reads the
remote link. Locality of a vertex does not imply locality of its
contracted coefficient. For an actual local operator, its inverse also
requires complete supported expansion and summability before its read
support can be assigned to a finite polymer.

The imported `connected_majorana_log.md`, at the same immutable base,
blob `af77280d8d0ade43317527efff910db81137d688`, explicitly states after
equations (3)--(5) that its pointwise bounds assert neither gauge
regularity nor gauge locality. It proves the complete forest/Pfaffian
field-source algebra and a pointwise rooted bound. The corrected
`H-04` consequently records the complete supported residual-Pfaffian
and forest estimate as an additional conditional supplier. This packet
does not prove that supplier. It cannot be inferred from the finite
checker or from the fact that the forest interpolation matrix is
positive semidefinite.

## 3. Per-vertex bounds do not bound the full interaction

The same imported theorem uses the complete rooted sum in equations
(4)--(5), not a bound on each vertex separately. Arbitrarily many
identical source-only quadratic vertices can have the same per-vertex
bound while their summed coefficient grows with their multiplicity.
With all six charge pairs retained, the weighted norm of that complete
source quadratic is six times its coefficient times
`r_src,k^2`; repeating the label multiplies this norm by the exact
number of repeats. The corrected input therefore requires the full
summed norm, including every vertex label and all source degrees, with
the prescribed placement of the gauge supremum.

Joint evenness permits odd external degree paired with odd internal
degree. These vertices occur in the complete shifted interaction and
must also obey the input norm. Only the fully contracted output has
even external degree. The correction retains these vertices explicitly.

## 4. Flat subtraction doubles the far-word price

The old far-word definition subtracts the flat trace in each of its
two orientations. Each trace before subtraction has bound
`d_B rho_k^m`. Therefore

\[
|Z_{n,\ell,\mathbf a}(U)|\le2d_B\rho_k^m,
\qquad
\left|\frac{Z_{n,\ell,\mathbf a}(U)
 +Z^{\leftarrow}_{n,\ell,\mathbf a}(U)}{4m}\right|
\le\frac{d_B}{m}\rho_k^m.
\]

The historical display used the unsubtracted `d_B/(2m)` price. The
corrected display and imported far jet/activity constants include the
factor two before any weak-coupling threshold is chosen. No assumption
that the two real-background traces cancel is made.

## 5. Executed verification and exact boundary

```sh
python3 -I -B n1/research/cliff40_20261126/07/check_gauge_read_scope_20261212.py
python3 -I -B n1/research/cliff40_20261126/07/verify_supported_tail_log.py --json
python3 -I -B n1/research/cliff40_20261126/07/verify_regular_majorana_body_activities.py --output /workspace/scratch/d72e07c96892/integration_inventory/pr275_regular_replay.json
```

The new exact negative control passed 16021 checks, including the
complete gauge-plaquette roster, full twelve-coordinate charge/inverse,
Pfaffian scaling, remote root response, full invariant quartic,
replicated-source norm and flat-subtraction control. Its SHA-256 is
`b8727e5793cbab564d5c22f32b911744741f5b807f71a7a5f4313d7b0ddecbaf`.
The existing supported-tail checker passed 4257. The earlier regular
checker passed 3807 in the inspected directory; its total includes
file-count-dependent ASCII hygiene checks, so the difference from its
older receipt is not an additional scientific result. No fresh Lean
compiler replay is claimed in this review environment.

The supported Gaussian tail identity and its explicit atom-domain
prices remain bounded conditional results. The corrected earlier
theorem no longer purports to derive the complete gauge-supported
interacting cumulant from endpoint bounds alone. The missing actual
operator admission, residual-Pfaffian support summability, full gauge
integration and repeated-scale closure remain explicit suppliers.
All original fields and source sectors remain present. No acceptance
criterion, ledger entry, grade or score is changed.
