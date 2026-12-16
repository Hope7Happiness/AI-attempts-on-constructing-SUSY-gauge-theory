# Issue #305 overlap-site scope review

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint-overlap route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 15 December 2026.

## Verdict

Accepted conditionally at the stated finite-cutoff and product-measure scope. The ten manuscripts give exact finite-resolution Berezin/minor identities, occupation and distinct-site estimates, contact-order criteria, physical-distance Gram bounds, sparse-tuple estimates, and conditional terminal-density bounds. They do not establish the interacting continuum hypotheses required by C14/C18, D01/D02, or E11.

No grade, score, milestone, or ledger change follows. No publication or checkout edit was made.

## Immutable revision pins

| Object | Pin |
|---|---|
| Repository / branch | `AI-attempts-on-constructing-SUSY-gauge-theory` / `work/305-overlap-site-occupations` |
| Reviewed head | `a3f799922c2febc2237eba55f0756630b7ef52d7` |
| Reviewed head tree | `b1939dfa5926ce9e23de4d426693db1aa2a15856` |
| Reviewed parent | `43012b9ba869d49e1ad0ce8d0fa6927db3850178` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` |
| Input-main tree | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |
| Head-minus-input tree change | ten proof manuscripts and ten checkers |

`git diff --check 8609bef29759ff6a5b72832e53b27aed12bca160 a3f799922c2febc2237eba55f0756630b7ef52d7` produced no output. The reviewed checkout was clean before and after the review.

## Subject and checker pins

The first hash is the Git blob SHA-1; the second is the raw-file SHA-256.

| Proof manuscript | Git blob SHA-1 | SHA-256 | Checker | Git blob SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` | `check_overlap_centered_minors_dec15.py` | `ddbe30be4110361b755af59c4aacbbf12af0aa65` | `61e145b92698d729490e98d4049f916f8772d9c8f8fc742e2d776dfafe1b0ae2` |
| `overlap_contact_order_dec15.md` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` | `check_overlap_contact_order_dec15.py` | `1dda78a95e1ec77a07ab0a16351f8a15d891193d` | `2dfcb848987fc261da0773cb2ba6d21fed3540395bab43a49ad2a7fa4a45fbe7` |
| `overlap_distinct_sites_dec15.md` | `b32234ecea10049d93de219db08070f7c940e07b` | `b666763567ae1520d2789d0489d743fa324bfc8a98bb1e1e1b11a2e8af84c9b1` | `check_overlap_distinct_sites_dec15.py` | `5b3fb963cc9e6c3df11b396e0afd509c20c47e6c` | `8fd586fc21c887a1c0b6e8272cf4395ba7fc32d4b3002af6aa518ae71efe8d0f` |
| `overlap_kernel_growth_dec15.md` | `68bddb9489827195e8f46fbf63d85431f64b3c26` | `54d4a140e4a52fa214df523fa4dd31221042b14863e2710258b8c24e67119294` | `check_overlap_kernel_growth_dec15.py` | `951a93dba03d6dddee5481f2f895c2eecfb3ffac` | `331541d9884cd0f775bd05963f4fad1638771f02e15c2c81f9b819c7c4266344` |
| `overlap_site_occupation_dec15.md` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` | `check_overlap_site_occupation_dec15.py` | `efef38cefa67369d971e35374ad159876ff2a4e3` | `8289d388a08f9f4082fcb11e72169f236b9edab18af84785c388457c0d27df8d` |
| `overlap_terminal_contacts_dec15.md` | `fca362c4bd76354f0482db6aa7894ef064163a3f` | `b66ba7f872b38548ec5fdf13e3b3099ac71c17b1ee516e96bac24c4535e860c3` | `check_overlap_terminal_contacts_dec15.py` | `e3f233f0f0efc72fde300e9444a605f817bf8c57` | `da1cafaf43f56f442335156851a10e99c55091d974e23e4f938bb1b055c61e4d` |
| `overlap_terminal_density_dec15.md` | `fafee3b0563f4cc059273569fcb7985f89157ce3` | `2e205b81583abb7c4e867d4898a4ceb0f51b372f2a315afc3c427082df70ea30` | `check_overlap_terminal_density_dec15.py` | `e3e218ae47b8f899924d3d6f8dfd906fb65441b0` | `172fb0e65548026546debf5efa6e376da0eee7fe699b7de7a2279d340a6722ac` |
| `overlap_terminal_distances_dec15.md` | `139cce8ec0e65a66606bf5243763abcfa37a5f0c` | `2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7` | `check_overlap_terminal_distances_dec15.py` | `2a8ee4f22e9a04df8b57b4490d90f0c0d3e14da4` | `925c1855699ef92e7db02417673133830b5ef5afa3994203547666c7a71b996d` |
| `overlap_terminal_spread_dec15.md` | `30c311c0cd65da4f14ddc1c7d890f736d5a92380` | `a7af4ffe9dde00b73c691de9cc572025fbbfb5766ba0c9703837f6534b25d8c3` | `check_overlap_terminal_spread_dec15.py` | `f09aa1603b0b6aa743a764b84628f39592c86501` | `8e4c1c59ca5ca0a3a43eaa9eab32d79b929514a9c6afc57d44e85a374d6d2595` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` | `check_overlap_tree_moments_dec15.py` | `982ae03ad2f831269455e4b11f8e20d239071b65` | `ab7f17e1793ddcdc93596b15039d41a4e35fc05d03b939c34b437aa358a4e5e7` |

## Checker replay

Each committed checker was run with `python3 -I -B` from the reviewed worktree.

| Checker | Exact checks |
|---|---:|
| centered minors | 1,177 |
| contact order | 17,554 |
| distinct sites | 24,025 |
| kernel growth | 14,428 |
| site occupation | 19,703 |
| terminal contacts | 1,382 |
| terminal density | 2,239 |
| terminal distances | 8,033 |
| terminal spread | 2,077 |
| tree moments | 2,577 |

All ten replayed successfully.

## Exact finite-resolution content

1. `overlap_centered_minors_dec15.md` proves the mixed-chirality fixed-field Berezin coefficient as one complex minor of the full complement kernel, including accidental rank loss, zero-mode saturation, and the transported-line expansion. Its positive fine-list majorant is finite-cutoff algebra; it does not provide an interacting bound on the expanded positive sum.

2. `overlap_site_occupation_dec15.md` gives a field-uniform single-site occupation bound. `overlap_distinct_sites_dec15.md` then gives, for ordered degree $d$,

$$
\Pr(X_i\ne X_j\text{ for all }i<j\mid U)
\ge \left(\frac{4194304}{4782969}\right)^d
>\left(\frac78\right)^d .
$$

This excludes concentration on exact site coincidences only. It does not exclude mass in $N^{-1}$-scale physical neighborhoods of the diagonals.

3. `overlap_contact_order_dec15.md` proves the positive-measure equivalence between a uniform $C^m$ contact subtraction and bounded $m$-th shortest-pair moments, under the stated separated convergence. The lattice proof still needs the corresponding interacting moment bound.

4. `overlap_kernel_growth_dec15.md` derives necessary growth and physical-spread consequences from the ordered Fourier tests. A separated test bound gives a finite-cutoff growth restriction, but no full interacting continuum limit follows.

5. `overlap_terminal_distances_dec15.md` bounds every physical Gram determinant by the shortest-distance weight $\Psi_n$, and, in the paired-plane estimate, by $\delta^4$. The exponent $8$ is sharp for the general paired-plane construction: the eighth power is attained, while an exponent $s>8$ cannot hold uniformly.

6. `overlap_terminal_spread_dec15.md` supplies sparse-tuple deletion and shrinking-neighborhood estimates conditional on bounded $\Psi_n$ moments and a vanishing contact tail. `overlap_tree_moments_dec15.md` supplies a fixed-terminal-resolution sufficient condition using bounded tree moments. Neither supplies those interacting bounds along the required cutoff sequence.

7. `overlap_terminal_contacts_dec15.md` transfers the contact criterion to every terminal degree and gives the corresponding positive finite-cutoff majorant. Its interacting estimates at increasing terminal resolution remain open.

8. `overlap_terminal_density_dec15.md` proves, conditional on separated convergence and contact control, that the terminal reading is bounded by the separated density. For a separated limit $c\,dX$, its displayed bound is $c\,32^{-4n}$ for one selected terminal line set; no factorial belongs to that fixed-set bound. This is conditional and does not prove $c$, convergence, or nonzero normalization.

## Gate scope

| Gate | Accepted contribution of this branch | Still unproved |
|---|---|---|
| C14 | Exact finite source sectors, mixed minors, site occupation, distinct-site loss, and conditional contact/terminal bounds | Uniform interacting physical-resolution infrared/source integrability, including $\Psi_n$ or $w_N$ moments and the complete normalized source family |
| C18 | Finite vacuum/source algebra and conditional terminal-density upper bound | Vacuum extraction, common-history normalization, and uniform physical source ratios after gauge and fermion integration |
| D01 | Necessary physical-spread and contact criteria | Interacting two-point cutoff convergence with a nonzero physical pair normalization |
| D02 | Exact collision control and sparse-tuple necessary/sufficient criteria | Higher-source test-space bounds, tightness, and cutoff convergence in the required physical limits |
| E11 | Finite chiral factorization, order-eight contact criterion, and positive finite-resolution majorants | Full separated continuum supersymmetry Ward identities for arbitrary physical insertions and both chiralities |

The baseline gate descriptions are pinned by `n1/research/overlap_adjoint_20261205/overlap_baseline_review.md`, Git blob `c5f665f32e4f47686fbbd2cf44f560d81ef6f66a`, SHA-256 `dc6233203856cfe503b42908388eecbdfd0516e72a7f1182b53c65271ffa213e`. Its recorded statuses remain C14 partial, C18 partial, D01 open, D02 open, and E11 open.

## Xu comparison

The pinned primary source is `SYM_mass_gap.tex`, SHA-256 `0755fd7d4cfc07484c29821b153694d159a92097907ee6274a5e2828dc1f21bc`, local Git hash-object `2a30f8dea1140a81376cf0c5eaae7e7b7c48499a`.

Xu lines 86–108 and 259–285 use separated chiral-bilinear factorization in a pure supersymmetric vacuum. Lines 716–741 and 912–923 explicitly separate continuum/vacuum assumptions and use noncompact separation. The present finite thermal-torus estimates establish neither factorization in the required interacting continuum nor vacuum selection.

Xu lines 320–336 and 354–375 require the local excited-state operator identity

$$
\Phi_0-\xi\mathbf 1=qY .
$$

The ten manuscripts supply no operator $Y$, no local operator prescription, and no identity between excited states. Odd untwisted coefficients vanish; even moments cannot distinguish opposite phases from an equal mixture. Thus the Xu comparison does not upgrade the finite overlap bounds to E11 or to a nonzero selected condensate.

## Final scope statement

The branch is a valid finite/product-measure supplier and sharpens the obstruction map. It does not close any gate, establish an interacting continuum limit, establish vacuum factorization or selection, or prove Xu's local operator identity.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
