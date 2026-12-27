# One symmetric counterterm for three numerical stress divergences

**Theorem in four dimensions.** Put $p_1+p_2+p_3=0$. Assume the residuals $A_i$ have vector index at $i$, symmetric pairs elsewhere, joint exchange symmetry, proper signed axis covariance, $d_jA_i=d_iA_j$, zero constant term at $p_i=0$, and a linear coefficient symmetric in the momentum and vector indices. Hold one other momentum fixed when testing these two moments. Once the constant term vanishes, the choice of that momentum is immaterial. Here $d_i$ contracts with $p_i$. Over the real or complex numbers we prove that $A_i=d_iK$ for one exchange-symmetric tensor polynomial of degree one less. We assume homogeneous degree $n\le5$. Inversion leaves only $1,3,5$.

Temporarily keep all momenta independent. For each slot over its own polynomial ring let $S_i,V_i$ denote free symmetric pairs and vectors with generator degrees 1 and 0 respectively. Set
$$
 M_i=\ker d_i,\quad L_i=\operatorname{im}d_i,\quad D_i=V_i/L_i.
$$
Juxtaposition denotes external tensor product over the coefficient field. A vector is in $L_i$ exactly when the two rigid moments vanish. Indeed the linear term lifts by symmetry, and at $p_i$-degree $h\ge2$ lift $f$ to
$$
 \frac{\partial_a f_b+\partial_b f_a}{h-1}
 -\frac{\partial_a\partial_b(p_i\cdot f)}{h(h-1)}
$$
by Euler's identity. Thus $D_i$ consists of a copy of $E$ in degree zero and $\Lambda^2 E$ in degree one, for the four-dimensional axis space $E$. A member of $M_i$ has momentum degree at least two, since a transverse linear coefficient would be symmetric in the first two indices and antisymmetric in the first and third. The braid relation for those two transpositions forces that coefficient to vanish.

Write $H_j$ for Koszul homology on the components of $s=p_1+p_2+p_3$. Its chains are $\Lambda^j E$ times the coefficient module, with differential $\sum_a s^a\iota_a$ and exterior generator degree one. Thus $H_0$ sets $s=0$. With any one free slot, positive homology vanishes. Change that momentum to $s$, then $\sum_a e_a\wedge\partial_{s^a}$ has anticommutator with the differential equal to polynomial degree in $s$ plus exterior degree.

At $s=0$ first solve legs 1 and 2 successively by the displayed formula and its linear case, subtracting all divergences at each step. Compatibility makes the second residual transverse in leg 1 and its lift preserves this since $p_1,p_2$ are independent. Average these primitives with their leg-1,2 exchanges and over proper signed axes. The last residual belongs to $H_0(M_1 M_2 V_3)$ by independence, so already vanishes for $n<4$. Modulo $d_3$ of $H_0(M_1 M_2 S_3)$ its class lies in $H_0(M_1M_2D_3)$ by right exactness. The first two primitives have rigidly vanishing third-leg divergence moments as every symmetric primitive does. The third rigid test pair therefore says its image in $H_0(S_1S_2D_3)$ vanishes.

This kernel identifies naturally with $H_4(D_1D_2D_3)$ in internal degree $n+2$. Indeed the connecting maps for $L_i\subset V_i$ and $M_i\subset S_i$ give
$$
 H_4(D_1D_2D_3)\simeq H_3(L_1D_2D_3)\simeq H_2(M_1D_2D_3)
 \simeq H_1(M_1L_2D_3)\hookrightarrow H_0(M_1M_2D_3).
$$
Free middle slots give each isomorphism and the final injection with image the kernel of passage to $H_0(M_1S_2D_3)$. The latter injects into $H_0(S_1S_2D_3)$ since $H_1(L_1S_2D_3)=0$. Exchanging slots 1 and 2 has ordinary sign. Connecting maps on different slots anticommute since, upon lifting a cycle to both middle modules, its differential splits as $a+b$ in the two respective submodules and the two orders give $\partial a=-\partial b$. Exchanging the two pairs of maps therefore costs $(-1)^4=1$.

For $n=5$ the degree-seven fourth chains invariant under this exchange form
$$
       \Lambda^4 E\otimes\operatorname{Sym}^2(\Lambda^2 E)
                              \otimes\Lambda^2 E .
$$
The determinant factor is trivial on proper signed axes. Regard the other factors as three edges, one distinguished. Flipping any two axes forces all four vertex degrees to have the same parity. The six edge ends therefore give degree pattern $(2,2,2,0)$ or $(3,1,1,1)$ up to reordering. The graph is a triangle or a star. For a triangle swap the ends of the distinguished edge, then flip one axis to restore determinant one. The swap negates the product and the flip preserves it. For a star swap the two nondistinguished leaves, then flip one axis. Now the swap preserves the product and the flip negates it. Each basis monomial thus has a negative stabilizer. The invariant kernel vanishes. Lift the last residual preserving both earlier legs, add the primitives and average over all legs and the proper signed permutations. If the residual triple itself is $SO(4)$-covariant, average the common primitive over $SO(4)$ as well. Indeed $d_i(gK)=g(d_iK)$ for the simultaneous action on slots and momenta. With only proper signed covariance the continuous average would solve the equations for the averaged data. This proves the common degree bound without any rank calculation.

## Application and limits

This resolves the numerical three-leg compatibility step in a construction of a joint stress prescription. For labels of top four the last term of [Symmetric (1)–(2)](../overlap_joint_stress_symmetric_dec27.md) has at most four further derivatives and one distinguished derivative. Its [discussion of a single distinguished insertion](../overlap_joint_stress_symmetric_dec27.md) explains the exchange issue. In applying the lemma one must first derive the compatible residuals and both rigid moments in one system of products. The lemma alone does not derive these hypotheses or identify a bare lattice product.

Input for [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, joint stress and supercurrent contacts, E15.2/E16.2. The input is the file linked above, lines 69–91 and 245–262, at commit fd51be19139e4eccc88401304d7f292a406dc87c, Git blob 96c925efc533d89c3d398527d501033624f470b0. The polynomial proof is independent of the analytic estimates. No assessment change is proposed.

Guo Shaoyang (guoshaoyang-pku), AI-assisted research and proof checking with GPT-6.3 Astra, 27 December 2026. Independent review remains open.
