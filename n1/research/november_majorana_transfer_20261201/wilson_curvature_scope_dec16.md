# Issue #270 Wilson--Majorana curvature scope review

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson--Majorana route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 `/root/scope`. Review date: 16 December 2026.

## Verdict

Accepted conditionally at the stated finite-cutoff, pure-gauge, signed-pressure, and restricted-source scopes. The ten proof/checker pairs establish exact finite algebra and conditional Wilson estimates on a narrower bare-mass interval. They do not close B08, C14, C18, D01, or E07.

The narrower interval is a necessary localization only for an endpoint signal satisfying the fixed normalized floor in the displayed endpoint implication. Nonzero signals below that floor are not excluded. The interval is not a physical mass floor, does not determine the retained sign, and does not construct a common interacting critical trajectory. The pressure and transfer statements retain their hypotheses and do not supply the missing continuum source hierarchy.

No grade, score, milestone, or ledger change is proposed. No checkout edit or publication was made.

## Immutable revision pins

| Object | Pin |
|---|---|
| Repository / branch | `AI-attempts-on-constructing-SUSY-gauge-theory` / `work/270-wilson-local-curvature` |
| Reviewed head | `42ba27ef4fbc870f70ed1be6380ec48a934a606f` |
| Reviewed head tree | `952e49c4e35a4ee207239cee7128c1e8fb714e7a` |
| Reviewed parent | `a706dc1a9f913c3dfb75e46af2b881d56ff0883d` |
| Input main | `663477021a165941173251130af3282fbbb93757` |
| Input-main tree | `30497a304a520c2f676bada9f954cf9141f4586e` |
| Diff | 10 proof manuscripts and 10 checkers added |

`git diff --check 663477021a165941173251130af3282fbbb93757 42ba27ef4fbc870f70ed1be6380ec48a934a606f` produced no output. No checkout file was modified by this review; concurrent review artifacts now present in the shared checkout are outside this report.

## Proof and checker pins

The first hash on each side is the Git blob SHA-1; the second is the raw-file SHA-256. All paths are relative to the repository.

| Proof manuscript | Git blob SHA-1 | SHA-256 | Checker | Git blob SHA-1 | SHA-256 |
|---|---|---|---|---|---|
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_endpoint_dec16.md` | `62db9fa0358ff2794fe5726518dd16e89c8d5eca` | `cba1166ad1c5b7e29d165c30206822db3b25b546ab6b0e5a6e76bd0184b8b5d5` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_endpoint_dec16.py` | `76a111dfe19d2e33a606408630da2ef394d74946` | `13e589522807db8a92753d7e217516e16edc977ec63e8d27dd35cf7f99ac7ded` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_moments_dec16.md` | `ec5eb99a596247421947407c622f763b7bdd33bd` | `5caf43a42dc89eb1d084c130ec15eac5e23584ddadafc97c8e9ff9b55308ab74` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_moments_dec16.py` | `312eff750e0c2a9f3d99da569654456976da7ee2` | `e1caad564753c54eda6d2f9707f61cb9dd856003ba06e88d23c1c59629e1d2b2` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_penalty_dec16.md` | `0149a5a228fe3bacfc55431c344ca658182f1994` | `539e3425d9a8e9c157d9b7eaedd9348c7bc7ad0c42f7093a135cbe65476095c5` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_penalty_dec16.py` | `6768f6f9fddb7d61d7103e1386ef73a281d77914` | `bc3870685c1fdfe2ee617fb2947d8718462cc85334726469bd5b0729249bfe25` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_pressure_dec16.md` | `7a066d92a54dba62e36dcca71d6b849922dc3715` | `e07074a0ea314f61beadc42662f0029784016130ee1819a6bd2c7d7d7317e698` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_pressure_dec16.py` | `1d90f97f04b28c9721aeb8a05d2c6fa7d940c7a9` | `396c8ffebae245dce39dc93bf396ecb8bbd6925c49b3d324231935a58f2d4d3a` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_products_dec16.md` | `be703b1e86630894579f864860e28ca66d066f99` | `3bdd102f44153dc2000f1fc0829e36f266e4b1de16e4d2ed28f2ebe075b25ac2` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_products_dec16.py` | `7de615f5253c3a77fe3941049109652411ef3b0d` | `b9ae98995c963425ee50844cb4661a6a3d6cf72656afa7c6cb885789790b956b` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_sign_dec16.md` | `b9f9684dd23ea435779f8152d675fe1320702ab3` | `b0197ee3471251268322e6fee92d38b9a3a471b97f374bf2f8598203d9f14d1f` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_sign_dec16.py` | `ee70ab8cc00e5b2b487d546b7d18cc7dd5e3f092` | `8b480dad7dd788797314233d642fce635c4c0291125cedc8e0e86af185d53581` |
| `n1/research/november_majorana_transfer_20261201/wilson_curvature_transfer_dec16.md` | `0c2f0a95bdbad4add0bd7bc2590b94cad53e838c` | `291866e877795414ada61850e89ddab25ad7b99fe552d7d57bf1c90c5cf5977c` | `n1/research/november_majorana_transfer_20261201/check_wilson_curvature_transfer_dec16.py` | `e3410c70af74123e31ac11ebd5c976f78d86447b` | `dbd0db85239a15ee20d4df4922818e6eb96479085d42f5f7d4caadaea272f05c` |
| `n1/research/november_majorana_transfer_20261201/wilson_lower_height_dec16.md` | `54b218aff244349d132f813600bd207c6e2c00be` | `2a729bba3fcd72c2e5b80f33ee7c6e7037a7c1e0e29d8bd3944ad13c893c63ad` | `n1/research/november_majorana_transfer_20261201/check_wilson_lower_height_dec16.py` | `b676aabbaa6e325aa8de1f2815f37a246c171a2a` | `1ad45b367cb2b4ff540aaf56d7dfb75e50a392a632a20c6313a7c7beaf3ce586` |
| `n1/research/november_majorana_transfer_20261201/wilson_surface_rank_dec16.md` | `c1ac4411e67c6926a6c7e2b9f428e47261451198` | `b397b6007fb67e96818966366e627380e0658ee1e7133a5fd3ce2e4b1a1bcabf` | `n1/research/november_majorana_transfer_20261201/check_wilson_surface_rank_dec16.py` | `0b9aa7c3e2c7f5ef26d1e0d3c0a5a8c5bb6b7144` | `789d4380f0c2883229e15e049e02ca95635b8f8dee962b05238c105b05fe5758` |
| `n1/research/november_majorana_transfer_20261201/wilson_tree_roots_dec16.md` | `9e89e8725704d20df0374de2f17a311ef8a93257` | `9e7fe32291e71d5eb175a2c3bdad78ba21c0daefb604f7b32bd8faee80d1ab92` | `n1/research/november_majorana_transfer_20261201/check_wilson_tree_roots_dec16.py` | `023345cb86c4256daf68a353973fc042361cde7c` | `b90fd623c84c8517e683971d0c0f69034248b6817783f19b8a7602ecc11a4f02` |

## Checker replay

Each submitted checker was run directly with `python3 -I -B` from the reviewed head.

| Checker | Exact checks |
|---|---:|
| curvature endpoint | 17,783 |
| curvature moments | 15,418 |
| curvature penalty | 60,362 |
| curvature pressure | 19,739 |
| curvature products | 27,823 |
| curvature sign | 84,409 |
| curvature transfer | 17,987 |
| lower height | 6,797 |
| surface rank | 34,328 |
| tree roots | 431,181 |
| **Total** | **715,827** |

All ten replays passed.

## Exact finite and conditional content

1. `wilson_curvature_moments_dec16.md` controls local exponential moments of signed Wilson commutator lists under the pure positive gauge law. It is explicitly a pre-Majorana-comparison estimate. It gives conditional sparse-list suppression when the displayed $\beta u^2s^4/\ell$ and $\beta u^2H/\ell$ scales diverge; it is not a full signed interacting source theorem.

2. `wilson_curvature_products_dec16.md` and `wilson_curvature_penalty_dec16.md` preserve the original Wilson--Majorana integral, negative exponent, charge divisor, all real spin seams, source factors and growing rectangles. The products and penalty first require $\beta u^2\le C_*$, $\beta u^2H/\ell\to\infty$, $L^4=o(\beta^{441/220})$, degree/overlap caps, and the stated path and surface constraints. The later transfer adds the separate condition $\rho L^4=o(\beta)$. These are not unrestricted bounded-polynomial estimates on arbitrary growing link sets.

3. `wilson_curvature_pressure_dec16.md` gives a two-sided signed pressure comparison to the positive-mass reference, with positive finite-cutoff partition functions and moment bounds under the pressure hypotheses. The lower comparison is conditional on the positive reference law, cell reflection, and the displayed mass regime. It does not identify the physical critical mass or supply a common continuum normalization.

4. `wilson_curvature_sign_dec16.md` proves the reflected-cell sign on the stated below-inverse-square-root scale, retaining the Wilson matrix, thermal seam and index input. Its inequality controls a signed remainder; it explicitly does not control the sum of absolute chords by the same form. Sign control on this restricted domain is not a cutoff-uniform negative-mass floor.

5. `wilson_curvature_transfer_dec16.md` transports the products through larger cells and opposite mass under the fixed overlap, degree, path, and $\rho L^4=o(\beta)$ conditions. The proof itself states that restoration of the unmodified observable still requires ordered cycle and path summation.

6. `wilson_lower_height_dec16.md` gives a pure-law regularized log comparison at spectral height $\beta^{-1}$ for $\beta^{-5/9}\le u\le1/2592$. No signed integral is evaluated at that step; the manuscript explicitly leaves a lower bound on the unregularized interacting negative-mass integral open.

7. `wilson_surface_rank_dec16.md` pays the enlarged curvature expansion at surface cost and retains finite source and transport factors. It does not apply to an arbitrary bounded polynomial of all links in a growing cube.

8. `wilson_tree_roots_dec16.md` enlarges the open chart, averages the tree root, and preserves the reflected sign estimate under its dyadic divisibility and scale hypotheses. The tree manipulation is a pure comparison; it does not modify the Wilson matrix or Pfaffian and does not produce the interacting continuum trajectory.

9. `wilson_curvature_endpoint_dec16.md` gives the main necessary localization. For fixed $K$ and sufficiently large $\beta$, with $\ell=1+\log \beta$, it proves the endpoint estimate on

$$
K\beta^{-5/9}\sqrt{\ell}\le u\le \frac1{2592}.
$$

For the physical endpoint comparison take $3\mid N$, set $t=N/3$, $\beta=4\log N$, and

$$
F_N=\max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
              \frac{N^{10}|P_t|}{Z_N^2g^4}\right).
$$

On the cap $|m|\le1/2592$, if the fixed normalized floor $F_N\ge\kappa>0$ holds eventually, then eventually

$$
-K\beta^{-5/9}\sqrt{\ell}<m
\le -\alpha_*g^2+C_\kappa g^{2+1/100}.
$$

Thus the result forces a negative small-mass interval only for that fixed-floor signal. It does not prove a positive physical floor, the retained sign, or existence of a common trajectory. The manuscript further states that the upper bound on $|m|$ exceeds $g^2=4/\beta$ by an unbounded factor.

## Ordering and conditional-input ledger

The local-moment proof is under the pure gauge law before the signed Majorana comparison. The product, penalty, transfer, surface, and tree arguments are then applied in the declared order: fixed overlap and degree caps, ordered folds and root choices, conditional subband/count estimates, and finite-period restoration. The pressure lower bound uses the positive-mass reference measure and its reflected-cell event; it is not an unconditional negative-mass normalization theorem. The endpoint statement is an implication from the explicit fixed-floor maximum $F_N\ge\kappa$, not an existence statement for a signal or a trajectory. Endpoint §3 does perform the unshifted-coefficient restoration after the transfer inputs, under its ordered path identities and restricted row/cube hypotheses. Separately, the transfer supplier records ordered cycle and path summation as required when applying its larger-cell estimate to the fully unmodified observable.

## Full-criterion scope

| Criterion | New accepted content | Remaining obstruction |
|---|---|---|
| B08 | Necessary localization of a Wilson endpoint signal satisfying the explicit fixed floor $F_N\ge\kappa$ to a narrower negative bare-mass interval; finite conditional signed-pressure and sign suppliers | Gauge-invariant renormalization condition, additive tuning, physical mass floor, retained sign, actual critical trajectory, critical locality/source identification |
| C14 | Conditional local commutator moments, complete finite signed products, pressure comparisons, and restricted source/transport bounds | Physical-resolution normalized source/composite estimates on a domain containing the interacting critical trajectory; absolute-to-signed ratio or a valid same-measure replacement; unrestricted source sectors |
| C18 | Conditional two-sided pressure and finite source-ratio comparisons under the positive reference and fixed transfer hypotheses | Common-history normalization and uniform normalized source ratios through the actual induction; continuum vacuum normalization |
| D01 | Separated odd-test suppression and endpoint necessary conditions; finite physical row/transport bounds on the admitted lists | Full renormalized gauge-invariant two-point convergence after the actual gauge integral, including low-energy contribution and the common cutoff trajectory |
| E07 | Wilson operator-form, restricted-product, and physical-current-product bounds on the admitted source lists, with thermal seam and physical weights retained | No new full cubic Ward-defect estimate; full physically normalized collar/reconstruction defect, extra gauge-action derivatives, differentiated fermion minors and backreaction for unrestricted sources; cutoff-uniform signed cancellation or absolute bound |

The criterion source pins are `n1/milestones/catalog.md`, Git blob `42b393f4b5fd00460bb51d9b16105a9c35e172d3`, SHA-256 `a4347f037c318e5bab0886e88b5d230e882525087dea8c05440823c3e4122f3c`; and `n1/milestones/README.md`, Git blob `fd45c915bb00805599e6e213352fe8d36f08a63b`, SHA-256 `275ee0c86b1356ab8128a340cb1ebb74f7af31d50d5c5d26cbe88975c8579e05`. The catalog records Wilson B08 open, C14 partial, C18 partial, D01 partial, and E07 partial at this assessment basis.

The current route description defines completion as a common nontrivial interacting four-dimensional theory with a complete physical source hierarchy, positive spacetime reconstruction, all four supercharges and their algebra on a common dense domain, and a supersymmetric vacuum. The finite pressure, pure-gauge moment, or restricted-source results do not provide that continuum construction.

## Xu comparison

The pinned primary source is `SYM_mass_gap.tex`, SHA-256 `0755fd7d4cfc07484c29821b153694d159a92097907ee6274a5e2828dc1f21bc`, local Git hash-object `2a30f8dea1140a81376cf0c5eaae7e7b7c48499a`.

Xu lines 64–73 state the continuum and vacuum setting as an assumption for the conditional theorem. Lines 86–108 and 259–285 use separated chiral-bilinear factorization and pure-vacuum clustering. Lines 718–741 and 756 distinguish taking the continuum theory and vacuum representation as given from constructing them.

Xu lines 359–368 and 872–873 require the local operator relation

$$
\Phi_0-\xi\mathbf 1=qY .
$$

That relation is required between excited states; it is not supplied by the Wilson curvature bounds. Therefore the Xu result is a conditional theorem downstream of continuum/vacuum/operator hypotheses, not a construction of the interacting continuum theory and not a closure of B08, C14, C18, D01, or E07.

## Final scope statement

The branch is a valid finite and conditional Wilson--Majorana supplier. Its strongest new statement is a narrower necessary mass interval for an endpoint signal above the explicit fixed normalized floor, together with conditional signed pressure and curvature bounds. The open physical floor, retained sign, common critical trajectory, full normalized source hierarchy, two-point continuum limit, and source-weighted Ward-defect limit remain open.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
