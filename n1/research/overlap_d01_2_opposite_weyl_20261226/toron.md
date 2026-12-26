# An unbounded two-cell reading even with all four antiperiodic signs

Issue [908](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/908). Source pin **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**. Use the actual [fit and normalization](README.md) at any fixed admitted $n$. This tests a potential pointwise shortcut in [the low-window bound](physical_rows.md). It gives no obstruction to integrated decay.

In all four directions take constant commuting fundamental links
$$
 U_\mu=\exp(i\phi\sigma_3/(2n)),\qquad \phi=\pi-\eta,\qquad
                       t=\eta/n,\qquad 0<\eta\ll1.
$$
Every plaquette is the identity, with strictly positive [collar weight](../overlap_adjoint_20261205/gauge_weight.md). In a complex orthonormal color basis label the adjoint charges $j=0,\pm1$ by eigenvalues $\exp(ij\phi/n)$ on the forward transporter. A forward hop transports the field at $v+\hat\mu$ to $v$. The four AP Fourier momenta have components $(2l_\mu+1)\pi/n$. For each charged $j$ the choice $p_\mu=-j\pi/n$ therefore gives the effective momentum $-jt$ in every direction.

Use the [literal half symbol](../overlap_adjoint_20261205/overlap_division_bonds_dec24.md) with
$$
 k=-1+4(1-\cos t),\quad \omega^2=k^2+4\sin^2t,\quad
 c^2=\frac{\omega+k}{2\omega},\quad s_c=\sqrt{1-c^2},\quad
 G=\tfrac12\sum_\mu\gamma_\mu.
$$
On these two modes $K_j=ijG\,s_c/c$, with
$$
               \frac{s_c}{c}=\frac{2\sin t}{\omega+k}
                 =\frac{\omega-k}{2\sin t}\sim\frac1t,
           \qquad c/a\sim\eta/d .
$$
Here $G$ is Hermitian, unitary and exchanges the Weyl spaces. At $\eta=0$ these modes furnish eight complex zero coordinates. No others vanish since $\omega+k=0$ requires zero effective momentum modulo $2\pi$ in every direction. In particular a corner with a $\pi$ component has $k>0$. At fixed $n$ all other heights stay away from zero in a small neighborhood. For $0<\eta$ sufficiently small, the field is invertible. Any positive window $a\delta$ contains this isolated cluster for small enough $\eta$.

## A gauge-invariant test with disjoint support of the rows

Use $h=n/32$, a power of three, and $u_h=ah=d/32$. Take the actual signed descending means $Q_h$ in two cells with lower corners $x=0$ and $z=(n/2,0,0,0)$. Multiply each by $\sqrt a\,u_h^2$. A fixed rescaling depending on $d$ puts them in both unit budgets of [AP measured §1](../overlap_adjoint_20261205/overlap_ap_measured_dec25.md). For the formula below keep the displayed factors. In the chosen lifts the two cells have no internal seam. Applied to the normalized plane wave, the mean gives at the root $X$
$$
     (h/n)^2 e^{ip\cdot X}r_h(-jt),\qquad
       r_h(q)=h^{-4}\prod_{\mu=1}^4\sum_{\ell=0}^{h-1}e^{iq\ell}.
$$
Indeed the commuting link factors supply exactly the missing shift at each digit.

Keep the two color indices open in the **divided** invertible two-row source on this cluster, a matrix $M_{xz}$ transforming by the two endpoint adjoints. Contract to a scalar
$$
       \operatorname{Tr}_{\rm ad}\big(J(P_x) M_{xz} T^\dagger\big),
       \qquad J(P)=\operatorname{ad}_{(P-P^\dagger)/4}.
$$
Here $P_x$ is the **fundamental** once-winding product along direction one, $T$ is the adjoint product from $x$ to $z$ mapping color at $z$ to $x$, and $\operatorname{ad}$ is the commutator. These are bounded spectators built from the grid products. $J(P_x)$ has eigenvalue $ij\sin(\phi/2)$ on charge $j$. Choose opposite unit spin covectors with matrix element of $G C^{-1}$ of modulus one, possible by unitarity and chirality. This scalar is a fixed finite sum of allowed row readings with bounded coefficients.

The second transport is transposed in the original real color basis. After passing to the charge basis, this is the adjoint of that transport. The two means thus supply $|r_h(t)|^2$ and the phase $e^{ip\cdot(x-z)}$. Including $T^\dagger$ the phase is $e^{ij\eta/2}$. The two factors of $ij$ from $J$ and $K$ make the charged contributions add. The magnitude is
$$
    2a\,u_h^4(h/n)^4 |r_h(t)|^2
              \sin(\phi/2)\cos(\eta/2)\,\frac{s_c}{c}.
$$
This grows as $2u_h^4(h/n)^4 d/\eta$. The identity contact and the shared noise vanish between these chiralities.

For each sufficiently small positive $\eta$, enclose the charged cluster strictly inside a spectral interval in the chosen window, avoiding all other heights. Its projector and the contracted divided coefficient are continuous on an open neighborhood of this field by the finite resolvent formula. The height may split there. The absolute sum over heights dominates the modulus of the interval reading. The vacuum density is positive on a smaller open neighborhood. Consequently even the **essential** supremum of the divided variation under the original vacuum is infinite at fixed cutoff, for every $\delta>0$. No lower bound uniform in $\eta$ on the sizes of these neighborhoods has been proved.

Finally $p_0$ has a factor $c^4$ from precisely two positive quartets on this family. The undivided two-row term tends to zero as $O(c^3)$ at fixed $n$. At zero use the original eight-coordinate kernel top and the complementary reduced polynomial, as in [mixed saturation §1](../overlap_adjoint_20261205/overlap_mixed_saturation_dec25.md). The failure concerns a deterministic inverse bound. It does not give a divergent expectation or license discarding higher saturated coefficients.
