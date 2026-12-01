# November Chiral SU(5), Adjoint SU(2) Majorana, and Massive-QCD Ray Algebra

**Input and scope.** This note accompanies [`NovemberAnomalyBridge.lean`](NovemberAnomalyBridge.lean)
and kernel-checks the finite representation, exterior-square trace, perturbative
gauge-anomaly, one-loop beta-coefficient, and six-flavor mass-ray identities
bridging the two November 2026 archives to $\mathcal{N}=1$ $\mathrm{SU}(2)$
Wilson-Majorana supersymmetric Yang-Mills:
- general-$n$ exterior-square $\Lambda^2(\mathbb{Z}^n)$ and three-generation
  chiral $\mathrm{SU}(5)$ ($\mathbf{10} \oplus \overline{\mathbf{5}}$) trace and
  anomaly identities (`YM/CF/Matter/Indices.lean:11-50` and
  `YM/CF/Matter/Anomaly.lean:54-111` at
  [`OpenAI-chiral-20261115` `986dd35e`](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0),
  reproduced in [`n1/research/openai_november_reproduction_20261201/chiral/MAJORANA_SOURCE_BRIDGE.md` Section 1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/chiral/MAJORANA_SOURCE_BRIDGE.md));
- real $\mathrm{SU}(2)$ adjoint Lie representation on traceless $2 \times 2$
  matrices, quadratic Killing factor $4$, cubic and polarized three-generator
  anomaly cancellation, and one-Majorana = one-Weyl beta slope $b_0 = 6$ versus
  the unrooted Dirac-doubled $14/3$ ([`n1/research/openai_november_reproduction_20261201/chiral/MAJORANA_SOURCE_BRIDGE.md` Section 1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/chiral/MAJORANA_SOURCE_BRIDGE.md));
- massive-QCD six-flavor splitting ray $r = (-5,-3,-1,1,3,5)$ linear and cubic
  sea-mass cancellations, quadratic invariant $\sum_i r_i^2 = 70$, and exact
  degree-$6$ polynomial evenness (`proof/YM/Massive/Kindred/Studio.lean:89-92`
  and `proof/YM/Massive/Aperture/Mass.lean:71-77` at
  [`OpenAI-QCD-20261104` `53f81ca`](https://github.com/yang-mills-group/OpenAI-QCD-20261104/tree/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7),
  reproduced in [`n1/research/openai_november_reproduction_20261201/qcd/MASS_BRIDGE.md`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/qcd/MASS_BRIDGE.md)).

All 28 public theorems are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no
Mathlib dependency) with `--trust=0`. Perturbative Lie-trace cancellation does
not by itself fix a finite-lattice Pfaffian sign, eliminate global $\mathbb{Z}_2$
topological sectors, or prove ultraviolet running along an interacting RG
trajectory; likewise, the exact polynomial evenness of the six-flavor QCD ray is
formalized precisely to exhibit why single-gluino $\mathrm{SU}(2)$ SYM requires
its own signed Ward mass shooting rather than trace-neutral sea-mass cancellation.

## Kernel-checked results

1. **General-$n$ Kronecker-Flip projector traces (`tr2_kron`, `tr2_kron_flip`, `kron_mul`, `tr2Minus_current_linear`, `tr2Minus_current_sq`, `tr2Minus_current_cube`).**
   For arbitrary dimension $n \in \mathbb{N}$ and arbitrary noncommuting matrices
   $A, B, C, D, X \in \mathrm{Mat}_n(\mathbb{Z})$, with $J = X \otimes I_n + I_n \otimes X$
   and $2\,\operatorname{tr}(P_- M) = \operatorname{tr}(M) - \operatorname{tr}(M\,\mathrm{Flip})$:
   - $\operatorname{tr}(A \otimes B) = \operatorname{tr}(A)\operatorname{tr}(B)$,
     $\operatorname{tr}((A \otimes B)\mathrm{Flip}) = \operatorname{tr}(A B)$, and
     $(A \otimes B)(C \otimes D) = (A C) \otimes (B D)$;
   - $\operatorname{tr}((I - \mathrm{Flip}) J) = 2(n - 1)\operatorname{tr} X$;
   - $\operatorname{tr}((I - \mathrm{Flip}) J^2) = 2\bigl((n - 2)\operatorname{tr}(X^2) + (\operatorname{tr} X)^2\bigr)$;
   - $\operatorname{tr}((I - \mathrm{Flip}) J^3) = 2\bigl((n - 4)\operatorname{tr}(X^3) + 3(\operatorname{tr} X)\operatorname{tr}(X^2)\bigr)$.

2. **Exact $\binom{n}{2}$-dimensional exterior-square representation `dwedge` (`wedgeList_five_length`, `qMat_inner`, `qMat_span`, `current_intertwines_dwedge`, `dwedge_commutator`, `trWedge_dwedge_linear`, `trWedge_dwedge_sq`, `trWedge_dwedge_cube`).**
   On the duplicate-free basis `wedgeList n` of strictly ordered pairs $(i, j)$
   with $0 \le i < j < n$ (dimension $10$ at $n = 5$), the antisymmetric
   embedding $Q_{(i,j),(a,b)} = \delta_{ia}\delta_{jb} - \delta_{ib}\delta_{ja}$
   satisfies $Q^T Q = 2 I$, $Q Q^T = I - \mathrm{Flip}$, and $J Q = Q\,\mathrm{dwedge}(X)$
   for all $n$ and all noncommuting $X \in \mathrm{Mat}_n(\mathbb{Z})$. Consequently:
   - $\mathrm{dwedge}([X, Y]) = [\mathrm{dwedge}(X), \mathrm{dwedge}(Y)]$;
   - $\operatorname{tr}_{\Lambda^2}(\mathrm{dwedge}(X)) = (n - 1)\operatorname{tr} X$;
   - $\operatorname{tr}_{\Lambda^2}(\mathrm{dwedge}(X)^2) = (n - 2)\operatorname{tr}(X^2) + (\operatorname{tr} X)^2$;
   - $\operatorname{tr}_{\Lambda^2}(\mathrm{dwedge}(X)^3) = (n - 4)\operatorname{tr}(X^3) + 3(\operatorname{tr} X)\operatorname{tr}(X^2)$.

3. **Three-generation chiral $\mathrm{SU}(5)$ anomaly cancellation and $43/3$ slope (`antiFund_traces`, `su5_three_gen_anomaly_traces`, `su5_three_gen_polarized_cubic_zero`, `su5_three_gen_dynkin_and_beta`).**
   For the complex-linear anti-fundamental generator $\mathrm{antiFund}(X) = -X^T$,
   $\operatorname{tr}(-X^T) = -\operatorname{tr} X$, $\operatorname{tr}((-X^T)^2) = \operatorname{tr}(X^2)$,
   and $\operatorname{tr}((-X^T)^3) = -\operatorname{tr}(X^3)$. For **every**
   traceless $5 \times 5$ integer matrix $X$ ($\operatorname{tr} X = 0$, without
   assuming diagonalizability), three generations of $\mathbf{10} \oplus \overline{\mathbf{5}}$
   satisfy:
   $$3\bigl(\operatorname{tr}\mathrm{dwedge}(X) + \operatorname{tr}(-X^T)\bigr) = 0, \quad
     3\bigl(\operatorname{tr}\mathrm{dwedge}(X)^2 + \operatorname{tr}((-X^T)^2)\bigr) = 12\operatorname{tr}(X^2), \quad
     3\bigl(\operatorname{tr}\mathrm{dwedge}(X)^3 + \operatorname{tr}((-X^T)^3)\bigr) = 0,$$
   the polarized three-generator cubic tensor vanishes for arbitrary traceless
   $X, Y, Z \in \mathrm{Mat}_5(\mathbb{Z})$, the total Weyl Dynkin index (with
   $T(\mathbf{5}) = 1/2$, $T(\mathbf{10}) = 3/2$) is $T = 3(3/2 + 1/2) = 6$, and
   $b_0 = \frac{11}{3}\cdot 5 - \frac{2}{3}\cdot 6 = \frac{55}{3} - 4 = \frac{43}{3}$.

4. **Real $\mathrm{SU}(2)$ adjoint representation and one-Majorana beta count (`mat2_commutator_traceless`, `adMat3_represents_commutator`, `adMat3_lie_hom`, `su2_ad_killing_trace`, `su2_ad_cubic_zero`, `su2_ad_polarized_cubic_zero`, `su2_majorana_vs_dirac_beta`).**
   In the Chevalley basis $(e_+, e_-, h)$ of traceless $2 \times 2$ matrices
   `Sl2`, `adMat3 X` represents $\operatorname{ad}(X)(Y) = X Y - Y X$ as an exact
   $3 \times 3$ Lie homomorphism satisfying:
   $$\operatorname{tr}_{\mathrm{ad}}(\operatorname{ad} X\,\operatorname{ad} Y) = 4\operatorname{tr}_{\mathbf{2}}(X Y), \qquad
     \operatorname{tr}_{\mathrm{ad}}((\operatorname{ad} X)^3) = 0, \qquad
     \sum_{\sigma \in S_3} \operatorname{tr}_{\mathrm{ad}}(\operatorname{ad} X_{\sigma(1)} \operatorname{ad} X_{\sigma(2)} \operatorname{ad} X_{\sigma(3)}) = 0.$$
   With $T(\mathbf{2}) = 1/2$, $T(\mathrm{ad}) = 4 \cdot \frac{1}{2} = 2 = C_A$,
   so one Majorana gluino contributes one Weyl weight:
   $b_0 = \frac{11}{3}\cdot 2 - \frac{2}{3}\cdot 2 = \frac{22}{3} - \frac{4}{3} = 6$,
   strictly unequal to the unrooted Dirac-doubled $\frac{22}{3} - \frac{8}{3} = \frac{14}{3}$.

5. **Massive-QCD six-flavor ray evenness (`qcdRay6_nodup_and_len`, `qcdRay6_moment_identities`, `qcdRay6_even_polynomial`).**
   For `qcdRay6 = [-5, -3, -1, 1, 3, 5]`:
   - all $6$ entries are distinct, $\sum_i r_i = 0$, $\sum_i r_i^2 = 70$, and $\sum_i r_i^3 = 0$;
   - for all $d, z \in \mathbb{Z}$,
     $$\prod_{r \in \mathrm{qcdRay6}} (d + z r) = \prod_{r \in \mathrm{qcdRay6}} (d - z r)
       = d^6 - 35\,d^4 z^2 + 259\,d^2 z^4 - 225\,z^6,$$
     confirming identical vanishing of all odd $z$-powers and the second-derivative
     coefficient $2 \cdot (-35) = -70$ at $z = 0$.

## Reproduction

```sh
cd lean
lean -t 0 NovemberAnomalyBridge.lean
```

Every audited theorem reports no axioms or `[propext, Quot.sound]`.
