# 4x4 Euclidean Clifford, Majorana Reflection, Wilson Projectors, and Ginsparg-Wilson Z_4 Algebra

**Input and scope.** This note accompanies [`CliffordMajoranaGW.lean`](CliffordMajoranaGW.lean)
and kernel-checks the exact $4 \times 4$ Euclidean spinor, charge-conjugation,
time-reflection, Wilson spin-projector, Ginsparg-Wilson, and discrete $\mathbb{Z}_4$
chiral identities over Gaussian integers $\mathbb{Z}[i]$ (`GaussInt`) used across
Workstreams 1, 4, and 5:
- the $4 \times 4$ Hermitian Euclidean gamma basis $\gamma_0 = \sigma_3 \otimes I_2$,
  $\gamma_k = \sigma_1 \otimes \sigma_k$ ($k = 1, 2, 3$), chirality
  $\gamma_5 = \gamma_0 \gamma_1 \gamma_2 \gamma_3 = -(\sigma_2 \otimes I_2)$, charge conjugation $C$, and
  fundamental Majorana reflection $R_0 = -C \gamma_0$
  ([`n1/research/openai_november_reproduction_20261201/finite_interfaces/original_graded_clover_reflection.md` lines 37-42](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/finite_interfaces/original_graded_clover_reflection.md#L37-L42)
  and [`n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_original_graded_clover_reflection.py` lines 9-19](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/91029a50c1e261704ebd449d13e6248931695687/n1/research/openai_november_reproduction_20261201/finite_interfaces/verify_original_graded_clover_reflection.py#L9-L19));
- opposing Wilson forward/backward spin projectors $(I_4 \mp \gamma_\mu)$ (`r = 1`);
- general $4 \times 4$ overlap-to-Ginsparg-Wilson equivalence, Luscher's lattice
  chirality involution $\hat\gamma_5^2 = I_4$, exact $\mathbb{Z}_4$ sign negation of
  the bare Majorana mass form, asymmetric $(J^T, \hat J)$ split-bilinear /
  Weyl-projected Luscher $\mathbb{Z}_4$ intertwining, and exact symmetry $M^T = +M$
  of the unsplit single-Majorana Luscher chiral variation matrix
  $M = (C D)\gamma_5(2 I_4 - a D)$ (so $\lambda^T M \lambda = 0$ on Grassmann spinors).

All 17 public theorems are kernel-checked in Lean 4.19.0 (`6caaee842e94`, no
Mathlib dependency) with `--trust=0`. Finite $4 \times 4$ spinor and matrix
identities do not by themselves establish positive-slab Schatten bounds,
spacetime lattice locality of the overlap square root $(H_W^2)^{-1/2}$, or
interacting continuum supersymmetry restoration.

## Kernel-checked results

1. **Euclidean Clifford and $\gamma_5$ algebra (`gamma_hermitian_and_traceless`, `clifford_anticommutator`, `gamma5_properties`).**
   Over $\mathrm{Mat}_4(\mathbb{Z}[i])$, each $\gamma_\mu$ ($\mu \in \{0,1,2,3\}$)
   is Hermitian ($\gamma_\mu^* = \gamma_\mu$) and traceless, with
   $\{\gamma_\mu, \gamma_\nu\} = 2\,\delta_{\mu\nu} I_4$. The chirality product
   $\gamma_5 = \gamma_0 \gamma_1 \gamma_2 \gamma_3 = -(\sigma_2 \otimes I_2)$ (`gamma5 i0 i2 = +i`)
   satisfies $\gamma_5^* = \gamma_5$, $\operatorname{tr}\gamma_5 = 0$,
   $\gamma_5^2 = I_4$, and $\{\gamma_5, \gamma_\mu\} = 0$.

2. **Majorana charge conjugation and full spacetime-color-spinor skew-symmetry (`cMat_algebraic_properties`, `charge_conjugation_transpose_identities`, `majorana_tensor_block_skew`).**
   - For $C = i \gamma_2$ (`cMat`, real entries in $\{0, \pm 1\}$), $C^T = -C$,
     $C^* = -C$, $C^2 = -I_4$ ($C^{-1} = -C$), and $C^T C = C^* C = I_4$.
   - Under $C \gamma_\mu C^{-1} = -\gamma_\mu^T$:
     - the scalar mass matrix $C$ and pseudoscalar mass matrix $C \gamma_5$ are
       spin-skew-symmetric ($C^T = -C$, $(C \gamma_5)^T = -C \gamma_5$);
     - $C \gamma_\mu$ and all $12$ off-diagonal clover blades $C \gamma_\mu \gamma_\nu$
       ($\mu \ne \nu$) are spin-symmetric ($(C \gamma_\mu)^T = +C \gamma_\mu$,
       $(C \gamma_\mu \gamma_\nu)^T = +C \gamma_\mu \gamma_\nu$), while
       $C_+ = C \gamma_5$ (`cPlus`) satisfies $C_+^T = -C_+$, $C_+^2 = I_4$,
       $C_+ \gamma_\mu C_+^{-1} = +\gamma_\mu^T$, and $(C_+ \gamma_\mu)^T = -C_+ \gamma_\mu$;
     - `majorana_tensor_block_skew` proves that tensoring a spin-symmetric block
       ($C \gamma_\mu$ or $C \gamma_\mu \gamma_\nu$) with an antisymmetric
       spacetime-color kernel $A_{qp} = -A_{pq}$ (covariant finite difference
       $\nabla_\mu$ or real $\mathfrak{so}(3)$ adjoint clover curvature $F_{\mu\nu}^{\mathrm{ad}}$)
       and adding a spin-skew-symmetric block ($C$ or $C \gamma_5$) tensored with a
       symmetric kernel $W_{qp} = W_{pq}$ (site mass or Wilson Laplacian) yields a
       strictly skew-symmetric full Majorana operator $K^T = -K$.

3. **Majorana reflection $R_0 = -C \gamma_0$ and opposing Wilson projectors (`majorana_reflection_identities`, `wilson_opposing_spin_projectors`).**
   - With $s_0 = -1$ and $s_1 = s_2 = s_3 = +1$, both $R_0 = -\mathrm{cMat}\,\gamma_0$
     ($R_0^2 = I_4$, $R_0^T = R_0^* = R_0$) and $R_{0,\mathrm{unit}} = -\gamma_2 \gamma_0$
     satisfy all $4$ single-gamma, $12$ distinct-pair clover-blade, and temporal-$\Gamma_0$
     reflection identities of `original_graded_clover_reflection.md`:
     $$s_\mu \overline{\gamma_\mu} R_0 = R_0 \gamma_\mu, \qquad
       s_\mu s_\nu \overline{\gamma_\mu \gamma_\nu} R_0 = R_0 \gamma_\mu \gamma_\nu \quad (\mu \ne \nu), \qquad
       \overline{\gamma_0} R_0 = -R_0 \gamma_0.$$
   - For every axis $\mu$, $(I_4 - \gamma_\mu)(I_4 + \gamma_\mu) = 0$,
     $(I_4 + \gamma_\mu)(I_4 - \gamma_\mu) = 0$,
     $(I_4 \pm \gamma_\mu)^2 = 2(I_4 \pm \gamma_\mu)$, and
     $(I_4 - \gamma_\mu) + (I_4 + \gamma_\mu) = 2 I_4$.

4. **Ginsparg-Wilson relation, Luscher $\hat\gamma_5$, $\mathbb{Z}_4$ Majorana mass forbidding, and Luscher chiral symmetry (`gw_overlap_defect_identity`, `gw_overlap_unitary_iff`, `gw_chiral_anticommutator_iff`, `luscher_hat_gamma5_sq`, `jChiral_z4_matrix_identities`, `bilinear4_transform`, `z4_forbids_majorana_mass`, `luscher_z4_gw_kinetic_invariance`, `luscher_majorana_variation_symmetric`).**
   - For every $D \in \mathrm{Mat}_4(\mathbb{Z}[i])$ and $a \in \mathbb{Z}$,
     $(I_4 - a D)^*(I_4 - a D) - I_4 = -a(D + D^* - a D^* D)$, so for $a \ne 0$,
     $$(I_4 - a D)^*(I_4 - a D) = I_4 \iff D + D^* = a D^* D.$$
   - Under $\gamma_5$-Hermiticity $\gamma_5 D \gamma_5 = D^*$,
     $D + D^* = a D^* D \iff \gamma_5 D + D \gamma_5 = a D \gamma_5 D$, and
     Luscher's $\hat\gamma_5 = \gamma_5(I_4 - a D)$ satisfies $\hat\gamma_5^2 = I_4$.
   - The discrete $\mathbb{Z}_4$ chiral R-symmetry generator $J = i \gamma_5$
     (`jChiral`) obeys $J^2 = -I_4$, $J^4 = I_4$,
     $J^T C J = -C$, $J^T(C \gamma_5)J = -(C \gamma_5)$, and
     $J^T(C \gamma_\mu)J = +(C \gamma_\mu)$. For all spinors $x, y$,
     $(J x)^T C (J y) = -(x^T C y)$, forcing any $\mathbb{Z}_4$-invariant integer
     Majorana mass $m$ to satisfy $m = 0$.
   - For any Ginsparg-Wilson $D$ ($\gamma_5 D + D \gamma_5 = a D \gamma_5 D$):
     1. **Asymmetric split-bilinear / Weyl-projected $(J^T, \hat J)$ intertwining (`luscher_z4_gw_kinetic_invariance`):**
        with $\hat J = i \hat\gamma_5 = i\gamma_5(I_4 - a D)$, $J^T (C D) \hat J = C D$.
     2. **Single unsplit Majorana Grassmann Luscher variation (`luscher_majorana_variation_symmetric`):**
        when $(C D)^T = -(C D)$, the Luscher chiral variation $\delta\lambda = \gamma_5(2 I_4 - a D)\lambda$
        yields $M := (C D)\gamma_5(2 I_4 - a D)$ obeying $M^T = +M$
        ($M - M^T = 2 C(D\gamma_5 + \gamma_5 D - a D\gamma_5 D) = 0$), so the Grassmann
        Majorana variation $\lambda^T M \lambda$ vanishes identically.

## Reproduction

```sh
cd lean
lean -t 0 CliffordMajoranaGW.lean
```

Every audited theorem reports `[propext]`, `[propext, Quot.sound]`, or `[propext, Classical.choice, Quot.sound]`.
