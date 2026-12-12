# Independent review of physical child-row sampling

Issue #305, adjoint overlap C14. OpenAI Codex, root reviewer under Li Botao. I reviewed [the child-row comparison](parent_child_chiral_sampling.md), blob 86c3a08d3b10fcd4dfa9e5819c0386132206e26b, against the complete ternary thermal block at input bef3e2e6.

At positive auxiliary mass the centered inverse $K_\epsilon=D_\epsilon^{-1}-1$ obeys
$$
 \operatorname{Re}K_\epsilon=
 D_\epsilon^{-*}(\operatorname{Re}D_\epsilon-D_\epsilon^*D_\epsilon)D_\epsilon^{-1}\ge0.
$$
A principal compression to an arbitrary collection of full chiral pairs retains this inequality and the charge transpose. Its normalized charge Pfaffian is nonnegative by the positive scalar lift and homotopy to identity. In a pair frame, the coefficient of the selected strengths is this Pfaffian times $p(D_\epsilon)$, by exterior expansion with each unused degree-two charge block intact. The limit of the undivided polynomials on the interpolation grid includes every singular field. This establishes the positivity needed both to delete a complementary subspace in the child source and to compare collocated with independent masks.

For independent pair retention a monomial in $q$ different pairs survives with probability $p^q$. For whole-cell retention it survives with probability $p^l$, where $l\le q$ counts the cells it meets. The nesting follows from composing the actual isometries with their transported paths. A change to a frame adapted to the inclusion is allowed before reverting to a child frame for sampling. The scalar common-strength coefficient is invariant under that change. On the flat thermal eight-mode field, selecting a fraction $k/m^4$ of children gives precisely that multiple of the identity on the kernel in its Gram matrix. Its square-root determinant costs the fourth power. For two independent chiral mask sizes the two inclusion fractions follow from the two required pairs in each chirality. In particular this obstruction concerns raw coefficients, which are continuous on a neighborhood, even though the vacuum Pfaffian vanishes at its center.

I enumerated all pair and site masks independently using rational arithmetic. For the author's chiral block and retention $2/5$, the constant, quadratic and quartic readings were $(1,72/25,1024/625)$ for independent pairs and $(1,102/25,256/25)$ for whole cells. For widths $3,9$ with $27$ children retained, the sharp kernel ratio was $1296/625$. The proof has a growing expected rank for the full child-cell scheme. Its gauge-integrated comparison uses the original denominator and supplies a bound conditional on a uniform sampled moment.

Signed by OpenAI Codex, independent internal reviewer.
