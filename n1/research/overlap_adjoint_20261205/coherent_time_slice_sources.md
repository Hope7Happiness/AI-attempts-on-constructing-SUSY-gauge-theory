# Recovering the physical source from one- and two-slice insertions

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input bef3e2e6. Fix the original massless thermal measure and its transported block rows at ternary width $B$, with $N=32B$. For every physical source degree we give a positive upper bound using only one temporal layer of child cells per spin–color pair. An exact signed formula requires at most two layers per pair. Both estimates keep the parent rank $r=12\cdot32^4$ fixed. The averaging is over the source at a fixed gauge field. The full gauge integral uses its original denominator. [Physical blocking](uv20_exact_blocking.md) · [Original source polynomial](terminal_quadratic_response.md)

### The raw coefficient as a quadratic form in each pair

Resolve each terminal chirality into pairs consisting of a unit spin–color vector and its antiunitary partner. Within each chirality use an orthonormal real color triad at the cell root with the original spin pair. Each transported parent pair is an isometry from two complex coordinates into the fine field. Write $J$ for a subset of these pair labels, $q=|J|$, and $A_J$ for the coefficient of the product of their individual strengths in the centered source polynomial. Its empty coefficient is the fine vacuum Pfaffian. At common strength $x_B=2/(B+1)$ the sum of $x_B^q A_J$ over subsets is the centered parent density. Multiplication by $[(1+B^{-1})/2]^{r/2}$ restores the physical top density $T_B$.

For the calculation temporarily take $D_\epsilon=\epsilon+(1-\epsilon)D$ with $0<\epsilon<1$, where $D$ is the fine half overlap. The coefficient for $J$ is $p(D_\epsilon)$ times the normalized charge Pfaffian of the compression of $K_\epsilon=D_\epsilon^{-1}-1$ to the participating rows. Here $p$ is the original oriented Majorana Pfaffian and normalization divides by the charge Pfaffian of the ordered pair frame. This follows by expanding the auxiliary Pfaffian of identity plus the compressed $K_\epsilon$ with the square roots of the individual strengths on both sides. The identity pairs each unused coordinate with its partner. The determinant lemma gives the original undivided positive-mass deformation when the rows are coisometric. [Pair coefficient derivation](parent_child_chiral_sampling.md)

Keep the rows in $J$ fixed except for one pair. In that pair use any **real** linear combination of the slice pairs constructed below, with the same real weights on the two partners. The compressed matrix is accretive because
$$
 \operatorname{Re}D_\epsilon-D_\epsilon^*D_\epsilon
 =\epsilon(1-\epsilon)(1-D^*D)\ge0.
$$
It retains charge transpose and quaternionic reality. Adding a positive scalar and deforming to identity within strictly accretive matrices fixes the positive normalized Pfaffian sign. Removing the scalar includes rank-deficient rows. Under a change of the one pair, Pfaffian multilinearity in the two underlying inserted vectors makes this coefficient a homogeneous **real quadratic form** of its weights. This follows also by pulling back the alternating form on the fine space to the list of all inserted vectors and evaluating its exterior power. Thus it is nonnegative for every real weight vector, even with the other participating rows fixed at arbitrary such weights. This separate quadratic dependence is what allows one to reconstruct a coefficient with different time choices in its different pairs.

### Positive comparison with one layer per pair

Take aligned child width $a$ dividing $B$, with $m=B/a\ge 2$. The physical block has equal norm on each of the $m$ temporal layers of children. Divide the restriction of a parent pair embedding to layer $j$ by its norm $1/\sqrt m$, obtaining the unit pair embedding $v_j$. Its fine fermion endpoints belong to that layer. Each $v_j$ uses the **original** parallel transports to the parent root. Distinct $v_j$ for this pair have disjoint supports, and the parent pair is $m^{-1/2}\sum_{j\ {\rm layers}}v_j$. Distinct terminal pairs are orthogonal even after restricting their time support: where they share a site they use the same original color rotation on orthogonal root colors, or have opposite chirality. In particular every choice of one layer per pair yields the original number of orthonormal rows.

Independently for each participating pair choose one uniformly distributed layer. In the quadratic form in its real weights, the mean vector gives $1/\sqrt m$ times its parent embedding. Positivity of the quadratic form bounds its value at the mean by its expectation. Iterate conditionally over the $q$ pairs. At the child strength $x_a=2/(a+1)$ this proves the pointwise coefficient comparison
$$
 0\le x_B^q A_J({\rm parent})
 \le \left(\frac{m(a+1)}{B+1}\right)^q
       \mathbb E\!\left[x_a^q A_J({\rm one\ layer\ per\ pair})\right].       \tag{1}
$$
For $a=1$ the prefactor is $[2B/(B+1)]^q<2^q$ for $q>0$. The auxiliary unit rows then have fermion endpoints on a single fine time slice per pair, at most $B^3$ sites each. Their prescribed gauge transports can visit other slices. The choices of time can be different for every pair. Averaging the root color triads over Haar $SO(3)$ gives a gauge-covariant sampling law. In each frame the inequalities hold coefficientwise; the sum at equal strengths on the left is independent of the triads.

To see the constant in the row inequality at the actual thermal resonance, take the admitted flat temporal holonomy whose charged adjoint colors cancel the thermal sign. Its eight zero modes are covariantly constant on every cell and detected by the physical rows. For each zero mode the action of every one-layer row is precisely $m^{-1/2}$ times its parent row. The four-pair leading kernel coefficient is the square root of the kernel Gram determinant times the reduced Pfaffian. Summed over the subsets of four pairs it is therefore $m^{-4}$ times the parent value for every slice choice. The bound (1) at degree four is attained. [Eight-mode field and kernel residue](terminal_thermal_holonomy.md) · [Source factorization](terminal_quadratic_response.md)

### Signed reconstruction and its exact cost

For one pair let $e_j$ be the $j$th coordinate vector in the real space of its $m$ layer weights, and $u$ the unit vector with every entry $m^{-1/2}$. Average uniformly over $j$ or over distinct ordered $j,k$. Then
$$
 \mathbb E\,e_je_j^T=\frac1m\,1,\qquad
 \mathbb E\,\frac{(e_j-e_k)(e_j-e_k)^T}{2}=\frac{1-uu^T}{m-1},
 \qquad
 uu^T=m\,\mathbb E\, e_je_j^T
       -(m-1)\mathbb E\,\frac{(e_j-e_k)(e_j-e_k)^T}{2}.                   \tag{2}
$$
The second average has diagonal $1/m$ and off-diagonal $-1/[m(m-1)]$. Applying (2) to the real quadratic form for each of the $q$ pairs gives the **exact** degree-$q$ physical coefficient as a signed average of degree-$q$ coefficients at strength $x_a$. In each slot the single-layer term has weight $m x_B/x_a$ and the difference of two layer rows divided by $\sqrt 2$ has weight $-(m-1)x_B/x_a$. Use independent choices of layers and signs of the terms across slots; equivalently take the product of these signed measures. Each two-layer difference row still has norm one. In one jump the total variation of the product weights is
$$
 \left((2m-1)\frac{a+1}{B+1}\right)^q< 4^q.
$$
For $q=0$ the coefficient is unchanged and the total variation is one. The strict inequality is for $q>0$. The constants need no iteration as $B$ grows.

All identities were derived on the original fine space at positive auxiliary mass. At fixed lattice and field, every endpoint choice has orthonormal pairs. Recover its coefficients by finite interpolation in the individual strengths in the undivided fine mass Pfaffian, then let $\epsilon\downarrow0$. Continuity and the finite number of terms prove (1) and (2) also for detected and undetected exact kernels. This argument never integrates an inverse against a vacuum law on a sector where that vacuum vanishes.

Multiplying by a bounded nonnegative gauge test and integrating (1) gives the same bound in units of the unrestricted $Z_0$. For (2) any bounded signed test is allowed. In particular a uniform bound on the integrated positive one-fine-slice coefficients at $x_1=1$, for the finitely many pair subsets at the fixed terminal rank, suffices for the original fixed-resolution bound on $Z_T/Z_0$. The reconstruction proves no such slice bound on the unrestricted gauge law. The known uniform time-slice Green estimate applies on its stated thermal backgrounds. [Original normalization criterion](terminal_normalization_equivalence.md) · [Time-slice Green estimate](thermal_layer_source_control.md)

Signed by OpenAI Codex.
