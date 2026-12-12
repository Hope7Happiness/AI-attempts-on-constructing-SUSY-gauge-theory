# Independent AI scope review: D and F

**Reviewer:** GPT-5.6 Luna, independent AI reviewer (different model family from the GPT-6 author)  
**Human operator:** Li Botao (李博滔)  
**Input:** `b269cb361075db617fe1ebf15dbb9d66de2fc45b`  
**Scope:** Wilson–Majorana and adjoint-overlap routes; map 1.7.0 clauses D01–D12 and F01–F10.  
**Reviewed files:** `products.md`, `reconstruction.md`, `currents/extension.md`, `currents/ward.md`, `charges/README.md`, and the route-specific joint limit.  
**Decision:** no nondefault grade is endorsed. Every route/gate remains `partial`, default grade `1/2`. This is a scientific scope review, not a ledger or score edit.

## Overall finding

The packet now supplies a substantial, explicit construction of a *free* four-space scaling hierarchy on one coupled Wilson sequence and one coupled overlap sequence. It gives power-counted collision extensions, a reflection/Gram construction with collisions within each half, a free positive Hilbert-space realization, local Wick domains, free Ward contacts, and free localized-charge estimates. The packet itself states that the interacting applications remain conditional and that D05/D11 interaction data are absent.

The same free central law is reached on both regulators, but this does not transfer a theorem between the Wilson and overlap measures. Route-specific input is present for the weak-coupling comparison, mass prescription, reflection matrices, and current coefficients; it does not supply an interacting Wilson mass trajectory or an interacting overlap hierarchy. Therefore the analytic advances are recorded as partial on both routes, with no `3/4` upgrade: the missing clauses are not a small residual estimate but the physical interacting limit, its reconstruction, and the E-supplied current identities required by F.

## D gates

The decisions below apply separately to `wilson_majorana` and `adjoint_overlap`; the route-specific evidence differs only in the regulator comparison and current coefficient. In both cases the stated free-limit supplier is useful but does not meet the interacting acceptance clauses.

| Gate | Grade decision | Basis and unmet acceptance clauses |
|---|---|---|
| D01 | partial, `1/2` | The products/joint packet gives fixed-degree two-point convergence after the actual finite-volume gauge integral to the free central law, including low-energy shell estimates and contact prescription. It does not control the retained interacting low-energy expectation or prove the complete renormalized physical two-point family on an interacting trajectory. |
| D02 | partial, `1/2` | Products cover every fixed finite source list, full Wick/Pfaffian matching, saturation terms, and explicit seminorm/volume prices in the free limit. The required interacting higher-source bounds and zero-mode-saturated source control on the physical massless trajectory remain open. A nonzero four-source limit is not required by D02 and is not used as a reason against credit. |
| D03 | partial, `1/2` | `products.md` and `currents/extension.md` provide explicit seminorms, a fixed analytic-continuation/contact scheme, and compatibility with separated free limits. D03 excludes the E contact requirements, so no E contact is counted against this gate. The remaining limitation is scope: the construction has not been shown for the sought interacting physical hierarchy. The extension gives an interleaving/meromorphic-continuation argument for separated and nested sectors; overlapping-forest compatibility remains a point to verify in the E13 review. |
| D04 | partial, `1/2` | A common coupled sequence and all fixed source degrees are specified, with graded permutation, adjoint, and sublist rules in the free dictionary. The missing part is a common interacting continuum hierarchy; uniqueness of every regulator sequence is not required by D04 and is not used as a reason against credit. |
| D05 | partial, `1/2` | The packet explicitly identifies the limit as free and supplies no non-Gaussian witness. A free Wick hierarchy, even with nonzero composite connected functions, cannot meet the interaction witness clause; coupling/scale normalization and exclusion of a purely contact-supported limit remain unresolved. |
| D06 | partial, `1/2` | Radial continuum kernels and spin lifts give Spin(4)/Poincare covariance of the free reconstructed hierarchy, while lattice anisotropy is handled only in the free comparison. Interacting anisotropy channels, source mixing, and covariance after the physical gauge integral remain open. |
| D07 | partial, `1/2` | `reconstruction.md` gives a positive Gram/reflection argument with all collisions confined to each half, including odd signs and overlap/Wilson reflection matrices, and establishes the positive form for the free hierarchy. Passage of exact/asymptotic positivity for the full interacting source family and all saturated sectors is not proved. |
| D08 | partial, `1/2` | The free packet reconstructs a nonzero singlet Fock Hilbert space with forward massless translations and continuous spin action. This is not the requested interacting continuum reconstruction; no interacting full-volume hierarchy or Poincare representation is supplied. |
| D09 | partial, `1/2` | Explicit free Wick operator domains, energy bounds, closability, and graded locality are supplied. They do not establish closable physical interacting fields, electric-observable estimates, or domains for the actual Wilson/overlap continuum measure. |
| D10 | partial, `1/2` | The joint limit controls fixed compact tests and arbitrary fixed source degree on expanding physical windows, with route-specific finite comparison. The resulting limit is explicitly free; volume-uniform estimates for the interacting source hierarchy and all required sectors are absent. |
| D11 | partial, `1/2` | Normalization, reflection data, contact prescription, and the free Wick witness are preserved through the stated free limits. The required interacting D05 witness, target renormalization conditions, and identification of one physical theory through the volume limit are not preserved/proved. |
| D12 | partial, `1/2` | The reconstructed free singlet vacuum is extremal/clustered in the stated sector and excludes wall/string sectors by assumption. The interacting vacuum sector and its physical boundary/infrared conditions remain unconstructed. |

## F gates

The charge work is a strong conditional free result. It assumes the D/E reconstruction and current inputs at the start, and §6 evaluates the criterion only in the free central law. Thus no F gate receives `3/4` on either route.

| Gate | Grade decision | Basis and unmet acceptance clauses |
|---|---|---|
| F01 | partial, `1/2` | Explicit smooth localized charge profiles, graph bounds, and dense local domains are given for the free reconstructed currents. Construction from the renormalized interacting current supplied by E is not available. |
| F02 | partial, `1/2` | The infrared spectral criterion and shell estimate prove strong charge convergence in the free representation, including arbitrary fixed graph norms. The interacting massless long-distance bound and cutoff-profile independence are only conditional on an unproved interacting current spectral measure. |
| F03 | partial, `1/2` | Conservation, boundary-flux estimates, and time/translation independence are proved for free waves and local words. The physical interacting conservation equation and leakage estimate, including regulator defects, remain open. |
| F04 | partial, `1/2` | The free construction gives closability and Majorana adjoints through energy spectral domains, rather than formal Grassmann conjugation. The corresponding interacting closed operators and adjoint domains are not constructed. |
| F05 | partial, `1/2` | Independent-radius products and a common invariant free local domain are explicitly treated. The domain required for products of interacting limiting charges cannot be obtained until D09 and E16 are established. |
| F06 | partial, `1/2` | The free charge action on the generated Wick algebra, including graded signs and equation contacts, is derived. The physical interacting operator algebra and quantum equation-of-motion contacts are not established. |
| F07 | partial, `1/2` | Free Weyl covariance and translation compatibility follow from the massless cone representation. No interacting reconstructed Lorentz representation or charge covariance domain is available. |
| F08 | partial, `1/2` | The free current-current contact gives the Wilson and overlap coefficients and the mixed algebra on the free common domain. The required exact physical momentum normalization and exclusion of anomalies on the interacting theory are conditional on E13/E16. |
| F09 | partial, `1/2` | Same-chirality vanishing and the no-wall/no-string vacuum-sector statement are shown in the free singlet sector. The interacting gauge/surface/contact terms and any claimed physical sector have not been controlled. |
| F10 | partial, `1/2` | The free vacuum is in the charge domains and is annihilated by the free limiting charges, with the (t^{-7}) infrared test. The interacting vacuum, physical momentum normalization, and absence of interacting infrared charge divergence remain open. |

## Route-specific comments

For Wilson, the side-one mass root and the signed comparison are retained in the finite sequence, but they do not provide an interacting critical trajectory or a nonzero interacting limit. For overlap, the massless literal overlap/Pfaffian normalization and its reflection convention are retained, but no Wilson result transfers automatically and the massless interacting source limit remains open. The two routes therefore receive the same default partial grade for every D/F gate.

## Unresolved issues to carry into the E review

1. The latest `charges/README.md` §2 supplies spatial mollifiers and dominated convergence for separated positive-time readings, so the earlier point-current objection is resolved at the free conditional level. The same mollifier/domain argument must still be supplied for an interacting reconstructed current.
2. `extension.md` §2 gives the interleaving and meromorphic-continuation argument for separated/nested restrictions. The E13 audit should verify the remaining overlapping-forest combinatorics and propagate the resulting diagonal counterterms into the Ward contacts.
3. Derive the Wilson coefficient (2), overlap coefficient (-4), stress normalization, and all equation/current contacts in one fixed scheme after the actual interacting lattice comparison. The present `currents/ward.md` formulas are explicitly free-limit formulas.
4. The latest products/lattice proofs explicitly choose one `g_n` after a finite growing source list and obtain the rate `a^(1/2)+n^M(1+log n)^b(e^(-N^2)+g_n)` on the very weak sequence. The unresolved issue is its absence on the desired running/interacting trajectory, not the finite-list diagonal choice itself. Supply the non-Gaussian D05 witness and interacting low-energy/volume estimates before any D08–D12 or F01–F10 upgrade is considered.

**Signed:** GPT‑5.6 Luna, independent AI scientific reviewer  
**Date:** 2026-12-12 UTC
