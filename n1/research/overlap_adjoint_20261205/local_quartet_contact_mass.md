# The local four-gluino cofactor on microscopic charge insertions

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Li Botao, operator. OpenAI Codex, calculation on `f71ffad77f68964d7859793cf61fcd9eed133609`. Use the original thermal adjoint overlap, $N=32b$, $V=N^4$ and $\beta=3\log N/\pi^2$. Write $p_{\rm red}$ for the product of square roots of the positive fine singular values on a kernel of exactly four complex modes all in the selected chirality. In this note set this density to zero on every other field. $Z_0$ is the original integrated massless vacuum.

Choose the [disjoint buffered unit-charge templates](sparse_physical_source_surgery.md) with either sign and Wilson cost $a$, where $4\pi^2/3<a<2\pi^2$. Let $u=e^{-a\beta}$. Allow any nonempty subset of these templates, starting at any admitted invertible field whose selected buffers are clean as in that construction and have the bounded local incoming column norm specified below. For the union $\mathcal U_N$ of their images,
$$
 \frac1{Z_0}\int_{\mathcal U_N}p_{\rm red}\,d\mu_\beta\le C V u .
 \tag{1}
$$
In particular this bounds the *entire* undivided susceptibility with unit magnitude one-sided fine mass, including the coincident-site insertion, before attaching the physical $x_b^2=4/(b+1)^2$. For every $0<\delta<2$ one can choose $a=(2-\delta/3)\pi^2$ in the stated interval, giving $Vu=N^{-2+\delta}$. The constants may depend on the chosen templates and the fixed local norm threshold.

### The two local bilinears

Let $E$ be an isometry onto the physical four-mode kernel, in a paired quaternionic basis. Put $A_x=E^*P_xE$, where $P_x$ is the orthogonal projection on all selected-chirality rows at the fine site $x$. The $A_x$ are positive operators on two quaternionic lines, and $\sum_{x\;\mathrm{sites}}A_x=1$. All traces below are complex. Define the ordered-site coefficient of the local chiral susceptibility by
$$
 C_{xy}=\frac{p_{\rm red}}8
 \big[(\operatorname{Tr} A_x)(\operatorname{Tr} A_y)
                   -2\operatorname{Tr}(A_x A_y)\big].
 \tag{2}
$$
Set it to zero off the specified sector. In the kernel basis that diagonalizes $A_x$ with pair eigenvalues $c,d$, denote the two diagonal pair entries of $A_y$ by $e,f\ge0$. Then $C_{xy}=p_{\rm red}(cf+de)/2\ge0$. For site strengths $s_x\ge0$, the [one-chirality Pfaffian](chiral_kinetic_residue.md) equals on this sector
$$
 p_{\rm red}\sqrt{\det_{\mathbb C}\Big(\sum_{x\;\mathrm{sites}}s_x A_x\Big)}
      =\sum_{x,y\;\mathrm{ordered\ sites}}s_x s_y C_{xy}.
$$
Indeed the determinant square root on the left is the product of the two pair eigenvalues, whose polarization is (2). The second mass derivative at sites $x,y$ is $2C_{xy}$, including $x=y$. The same quadratic coefficient occurs for the direct bilinear $\lambda^T C(\sum_x s_x P_x)\lambda/2$ in the positive Berezin exponent: its four generators must all saturate the four-dimensional radical. The coefficient at uniform unit strength is $p_{\rm red}$ since
$$
 \sum_{y\;\mathrm{sites}} C_{xy}=\tfrac14 p_{\rm red}\operatorname{Tr} A_x,
 \qquad \sum_{x,y\;\mathrm{ordered\ sites}} C_{xy}=p_{\rm red}.
 \tag{3}
$$

### Reduced determinant before any outgoing inverse

Write $D_0$ for an admitted invertible incoming overlap, $p_0=|\det D_0|^{1/2}$ and $D'$ for the outgoing overlap. Take $B=|D_0|^{-1/2}$. The normality of $D_0$ makes $BD_0B$ unitary. For $k$ selected templates with centers $z_j$, the Wilson contour on the admitted collar gives
$$
 \|(D'-D_0)(x,y)\|
 \le C\sum_{j\;\mathrm{selected\ centers}}
       e^{-c d_N(x,z_j)}e^{-c d_N(y,z_j)} .
 \tag{4}
$$
Here $d_N$ is the torus graph distance. Use the [two Wilson resolvents with their fixed common gap](microscopic_defect_zero_modes.md), one on each side of each changed bond. The support diameter and the number of bonds per template are fixed, so $C,c$ are uniform in the number and placement of marks.

For each selected center require
$$
 \sum_{x\;\mathrm{sites}}e^{-c d_N(x,z_j)}
             (1+\|D_0^{-1}P_x^{\rm all}\|_{\rm HS})\le L
 \tag{5}
$$
with fixed $L$, where $P_x^{\rm all}$ projects onto all spin and color coordinates at $x$. The norm is the Hilbert–Schmidt norm. For any unit site coordinate $e_x$,
$\|Be_x\|^2\le\||D_0|^{-1} e_x\|=\|D_0^{-1}e_x\|$ by normality. Expanding (4) in rank-one site matrix units, using (5) on both coordinate sums, gives
$$
 \|B(D'-D_0)B\|_1 + \|D_0^{-1}(D'-D_0)B\|_1\le C_L k .
 \tag{6}
$$
The subscript $1$ denotes trace norm. This uses the incoming inverse only. On any unit null vector $v$ of $D'$ the identity $v=-D_0^{-1}(D'-D_0)BB^{-1}v$ proves $\|B^{-1}v\|\ge (C_L k)^{-1}$.

On a contributing field put $T=E^*B^{-2}E$, so $T\ge (C_Lk)^{-2}1$. Both kernels of $BD'B$ and its adjoint have the same orthonormal frame $F=B^{-1}E T^{-1/2}$, by normality of $D'$. For $t>0$,
$$
 |\det[B(D'+t EE^*)B]|=t^4 p_{\rm red}^2/p_0^2.
$$
In the orthogonal splitting with first block $F$, the $t^4$ coefficient in the absolute determinant is
$\det(T^{-1})|\det[(BD'B)|_{F^\perp}]|$ because $F^*BEE^*BF=T^{-1}$. This follows by expanding at $t=0$ with both unperturbed off-diagonal blocks zero and the complementary block invertible. On that complement the compression of $BD_0B$ is a contraction, differing from the actual compression by trace norm at most $C_Lk$. Its determinant thus has modulus at most $\exp(C_L k)$: the $i$th decreasing singular value is at most one plus the $i$th decreasing perturbation singular value. Consequently, on all four-mode images,
$$
   p_{\rm red}/p_0\le (C_L k)^4 e^{C_Lk}.
 \tag{7}
$$
The physical size of the fifth singular value does not enter.

Each selected buffer costs at most $C u$ in the original gauge density under its Haar-preserving insertion. There are at most $C V$ centers and two signs, and incoming restrictions can be dropped after applying (7). The positive integral over the union is bounded by the sum over the images. Since $Vu\to0$, summing $k^4(C_LVu)^k/k!$ for $k\ge1$ gives (1). Taking incoming fields restricted to a set $\mathcal C_N$ allows its vacuum integral $Z_{\mathcal C}$ in place of $Z_0$ on the right of the undivided bound. At an arbitrary incoming field with $V^{-1}\operatorname{Tr}|D_0|^{-2}\le M$, at most $C(1+M)V/L^2$ centers can violate (5): apply weighted Cauchy–Schwarz in $x$, then sum first over centers using the uniformly bounded exponential sum, and use $\sum_x\|D_0^{-1}P_x^{\rm all}\|_{\rm HS}^2=\operatorname{Tr}|D_0|^{-2}$. Cleanliness of the selected buffers remains separately required.

### Position-resolved bound including coincident sites

On the [incoming thermal Green patches](microscopic_defect_zero_modes.md), $\|D_0^{-1}(x,y)\|\le C(1+d_N(x,y))^{-3}$, so (5) holds everywhere with a fixed $L$. Write $\mathcal U_N(\mathcal C)$ for the image union from these patches and $Z_{\mathcal C}$ for their vacuum integral. For all $x,y$,
$$
 \frac1{Z_{\mathcal C}}\int_{\mathcal U_N(\mathcal C)} C_{xy}\,d\mu_\beta
 \le C\left[\frac{u}{(1+d_N(x,y))^6}+V u^3\right],
 \qquad
 \frac1{Z_{\mathcal C}}\int_{\mathcal U_N(\mathcal C)}
          \sum_{y\;\mathrm{sites}}C_{xy}\,d\mu_\beta\le C u .
 \tag{8}
$$
In particular each diagonal integral is at most $C u Z_{\mathcal C}$ and the sum over either endpoint at fixed other endpoint has the same bound.

For any unit outgoing zero mode $v$, insert (4) and the incoming Green kernel into $v=-D_0^{-1}(D'-D_0)v$. The convolution with an exponential preserves the cubic bound, and the final exponential pairing with $v$ has bounded norm. Thus $\|v(x)\|\le C\sum_j(1+d_N(x,z_j))^{-3}$. Apply this to all four unit columns and square using Cauchy–Schwarz to obtain
$$
 \operatorname{Tr}A_x\le Ck\sum_{j\;\mathrm{centers}}
                  (1+d_N(x,z_j))^{-6}.
$$
The sixth-power kernel has uniformly bounded sum in four dimensions. Use (3) and (7) to prove the row sum in (8): one marked center is summed with this kernel, all others cost at most $CV$ each. Polynomials in $k$ are summable against the factorial placement count, giving $Cu$.

For the two-site estimate in (8), use $C_{xy}\le p_{\rm red}(\operatorname{Tr}A_x)(\operatorname{Tr}A_y)/8$. If both endpoint weights use the same center, summing that center costs at most $C(1+d_N(x,y))^{-6}$. Indeed at least one of its distances to $x,y$ is at least $d_N(x,y)/2$, and the other kernel is summable. The remaining unrestricted marks give a bounded series in $CVu$. Two distinct weighted centers cost at most a constant after both position sums. They occur only when $k\ge3$: with two insertions the outgoing charge is $-2,0$ or $2$ by the exact signed index increments from an invertible incoming field. The remaining $k-2$ marks therefore cost a series starting at $CVu$. Including the two marked gauge costs gives $C V u^3$. These arguments use the original one-sector cofactor for all actual links, also on configurations with further unlifted pairs where the local numerator vanishes.

For the original thermal terminal coisometry $Q'_b$ on an outgoing Green-patch image, each site enters its block with coefficient $b^{-2}$. The preceding cubic pointwise bound implies $\|Q'_b v\|\le b^{-2}\sum_x\|v(x)\|\le Ck/N$ on every unit quartet vector since each cubic kernel sums to at most $CN$. The projected quartet volume is at most $(Ck/N)^4$. Its product with the physical strength $x_b^2\le C/N^2$ and (7), summed over placements as in (1), yields
$$
 \frac{x_b^2}{Z_{\mathcal C}}
   \int_{\mathcal U_N(\mathcal C)} B(U')\,d\mu_\beta
       \le C N^{-6} V u \le C_\delta N^{-8+\delta}.
 \tag{9}
$$
Here $B(U')$ is the original detected charge-four coefficient. The last inequality uses the choice of $a$ for the prescribed $0<\delta<2$ above.

Equations (1) and (8) leave the susceptibility carried outside the specified insertion images uncontrolled. They give no bound on the mass of their complement in the measure of the charged cofactor.

Signed by OpenAI Codex, source_review.
