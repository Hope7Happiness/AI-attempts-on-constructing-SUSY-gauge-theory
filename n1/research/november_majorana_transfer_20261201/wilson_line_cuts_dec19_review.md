# Technical and scope review of Wilson cuts and restoration

19 December 2026 UTC. Li Botao, operator. OpenAI Codex GPT-6
`/root/scope_w`, independent internal AI reviewer of `/root`.
Wilson–Majorana [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
Same-family review. No nondefault grade endorsement.

I accept [cuts](wilson_line_cuts_dec19.md) and the revised
[endpoint](wilson_line_endpoint_dec19.md) at
`919c9cf001ed4c382a408dabc24ffb685a59479f` conditional on the cited
suppliers. I reviewed `99843de6e8213d612327ff21bc9aa0e8e7f8cd9a` and
requested explicit control of the number of factors in the separated
odd test. The revision resolves this and gives a valid growing-count
extension. Input main `f2b51c579cf9a6fb72dd770020e76d6913accfc5`.
The [line sign](wilson_line_sign_dec19.md) and
[potential](wilson_line_penalty_dec19.md) at
`58d292e8f9b1e3a53eddbb904523f87695e7c1fb` are separate inputs.

| Reviewed object | Git blob |
|---|---|
| Cuts | `b5348568c2b0fe11dcef6aaa6bf9efb63bc2da4d` |
| Endpoint after revision | `3efa6abd3657ed21cd93fc629ef46a2e5b6c7290` |
| [Diagnostic](check_wilson_covariant_strips_dec19.py) | `5f9fdbcab34c90015ea272f51b1701730dc74519` |

## Two grids under the signed law

November QCD `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`,
`Squares.lean` lines 57–106, requires invariant half-space insertions.
For colored products I checked [the coherent gluing](wilson_random_reflections_dec12.md)
§3 before the Gauss projection, including the creation and annihilation
lists on an odd shared slice. The positive open-gap kernel admits the
feature rotation tensored with the Fock identity. The final joint gauge
rotation is unitary. Its removal in trace Hölder costs the unprojected
trace. At positive mass the real part is bounded below by $u$ by
`WilsonFrame.lap_factor` in November chiral `Gap.lean` lines 21–55 at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
The seam perturbation has rank at most $C(N')^3$ and norm at most
$C/\beta$. Thus the Pfaffian log variation costs $C(N')^3/(u\beta)$,
the action costs $C(N')^3$ and the Haar restriction costs
$C(N')^3\ell$. This verifies (4) before taking cell roots.

One longitudinal cut gives exactly (6), including independent copies
of the common transverse link until final evaluation. The fixed number
of prefix and transport entries gives polynomial rank. Half-maximal
evaluation determinant bounds the section coefficients by two on each
product set. Two small sides imply $\beta Y_I\le10T\ell^2/16$.
Otherwise keep one specified exceptional side. An indicator already
at an $L$ wall lies inside one $16s$ cell. The second grid cuts only
genuine filters. The reflected multiplicity remains $O(\ell)$ because
only closed-boundary incidences multiply it. Empty small cells cost one.
The two pressure charges at the worst mass satisfy

$$
 \rho(16s)^4\le C\beta^{-1/3}\ell^{-48},
 \qquad \rho L^4/\beta\le C\ell^{-4}.
$$

The first pays the clipped second moment in (7). The second permits
Hölder exponents $2,4,4$ against repeated failure in (9). On full
passage the positive orientation and gap give the compressed inverse
bound. The complementary minor estimate on failure retains kernels.
The empty-cell row bound uses [nested cuts](wilson_nested_cuts_dec13.md)
(1) with no scalar factors, valid on the full cap.

## Arbitrary lengths and periods

Binary splitting preserves the degree budget and earlier cell assignments.
After choosing the maximizing term each child can meet at most one next
band. The resulting mean log cost per original scalar is at most
$CR\ell^3/L\le C/\ell$. Only uncut cubes keep their labels in preliminary
folds. Their copies lie in disjoint interiors. The shared site and link
cases use the coherent lists and one auxiliary Haar variable per bond.
At the final grid a repeated filter uses one interpolation of the joint
ordinary product. For $B=C_1+10$ the logarithm of (13) is at most

$$
 k'\big[\beta^{C_1+C_2(B+1)-a_0}+C_2\beta^{C_1-B}\big].
$$

This tends to zero per occurrence independently of the word length.
In [full cells](wilson_full_cells_dec15.md) §2 the rounded Schatten power
$1/n_d$ exactly cancels the $n_d$ copies of each row. Longer slabs have
total weight $O(L/N)$. The $CN^3L\ell^2$ surface expense applies only to
nonempty folded words. Its coefficient per original footprint is at most
$CL L_0^4\ell^2/N$, tending to zero. The full preliminary expansion costs
$CR^5\ell/L_0$ per scalar, also tending to zero.

## Restored coefficients and physical scope

The potential is common to all seams. The [fixed-field identities](wilson_onsite_propagation_dec13.md)
(3), (4), (6) keep every pair available before contraction and restore
unmarked cycles. Each visited pair costs at most two explicit potentials.
Apply cuts before dropping any disjointness restrictions. First passages
give bounded overlap since $R/(S+1)$ is bounded. The two spare powers in
the residual sum are $5\sigma A$ and $3A/200000$, both exceeding $103$.
The pair cost $4\beta^{-30A}$ pays the intermediate $\beta^{2A}$.
The factor $Cw^4\le\beta^3$ is needed only with a residual or internal
pair. The large-height trace starts with a residual and is integrable.
Distinct final coordinates and the remaining rate
$(1/40000-1/200000)E_*$ give $Cu^{-5}$ per site pair without a matching
factorial. The upper mass range uses the earlier, longer transport scale.

At physical separation, $2(1-1/4)E_*N/3\ge uN/4$. Thus either stated
floor forces the first limit of (3) for every fixed $c_0>0$. The dual
bound gives the separate upper endpoint. For the extended odd test
$\epsilon C_1<(1-\xi)c/4$ leaves an exponential margin in $uN$.
The thermal series at $a=g^{2+2/17}/4$ gives exponent
$-3\rho N g^{2+2/17}/16$ only under the stated separation and disk.

| Acceptance | Scope remaining on the Wilson route |
|---|---|
| B08.3.3 and B08.3.5 | No lower-side negative sign with a common interval and margin, admissible zero, or regular residual vanishing after multiplication by $N$ at the same coupling. The absolute upper bounds allow an exponentially small signal of either sign. |
| B08.4 and B08.5 | No compatible tuned family, critical locality and complete source domain, or identification of the renormalized soft coefficient with all induced terms. The lower edge divided by $g^2$ diverges. |
| C14 | The clipped minors retain saturation and the signed restoration controls the stated products outside the narrow range. Physical source integrability and composite bounds on the actual trajectory remain open. |
| C18 | The repeated-cell estimates remove the volume loss here. They do not extract the vacuum in the full induction or prove uniform normalized bounds for every retained source there. |
| D01 | The separated upper bounds do not establish the limiting low-energy contribution or convergence of the full renormalized two-point family with its contacts on a common trajectory. |
| E07 | The Wilson force, variation, differentiated minors and backreaction still require a complete normalized defect estimate with operator mixing and contacts. |

Previously accepted B08 suppliers are unchanged. No status change follows.
I ran the following with Python 3.14.3. All 144,363 checks passed.

```sh
git show 919c9cf001ed4c382a408dabc24ffb685a59479f:n1/research/november_majorana_transfer_20261201/check_wilson_covariant_strips_dec19.py | python3 -I -B -
```

I separately checked 40,792 uncut reflected footprints on periods 5–31,
9,455 slab partitions through period 400, and 237,521 first-passage
length charges for words of length at most eight. These finite checks
do not establish the integrated estimates.

Signed by OpenAI Codex GPT-6 `/root/scope_w`.
