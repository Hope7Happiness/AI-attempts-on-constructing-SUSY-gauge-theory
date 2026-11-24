# A proper rotation changes the based-plaquette action

On the project's periodic $N^4$ lattice put $U_1=\exp(tT_1)$, $U_2=\exp(t(T_1+T_2))$, $U_3=U_4=\mathbf1$ on all links of the indicated directions. Here $T_j=-\mathrm i\sigma_j/2$ are the Pauli generators and $t$ is real. The proper rotation $R$ reversing axes one and four sends $U_1$ to $U_1^{-1}$. For the [matched unit-coupling action](gauge_block.md) and $V=N^4$,
$$
[t^j]\frac{S_g[RU]-S_g[U]}{V}=0\quad(0\le j<10),
\qquad
\boxed{\displaystyle [t^{10}]\frac{S_g[RU]-S_g[U]}{V}=\tfrac12 .}
$$
The symbol $[t^j]$ extracts a Taylor coefficient at the identity. The fields are fundamental-admissible for all sufficiently small $|t|$. The reconstructed curvature term and the gluino determinant are invariant under this rotation. The difference comes from the covariant convolution of plaquettes based at one corner.

## 1. Constant links

Craig's interpolation intertwines coordinate permutations and reflections by its product weights and its average of all coordinate orders. The convolution defining the shifted connection uses an invariant scalar kernel and straight parallel transports, so its integrated curvature norm is invariant as well. Unitary equivalence on spinors under the proper rotation preserves the Dirac heat prescription. [Craig, Appendix A.1–A.2](https://arxiv.org/html/2610.09093v1#A1) · [Shift and gauge action](gauge_block.md)

Use the orthonormal Pauli basis, in which the commutator is the ordinary vector product. Write $D=\operatorname{ad}T_1$ and $E=\operatorname{ad}(T_1+T_2)$ for the two skew-adjoint color maps. Only the $12$ plaquette contributes. Its based skew part $P=(U_{12}-U_{12}^{-1})/2$ has expansion
$$
[t^2]P=T_3,\qquad [t^3]P=(D+E)T_3/2,\qquad [t^0]P=[t^1]P=0 .
$$
Multiplying the four exponentials of the plaquette gives the commutator and then half its bracket with $T_1+(T_1+T_2)$. Reversing axis one gives exactly $-e^{-tD}P$, since $[U_1^{-1},U_2]=U_1^{-1}[U_1,U_2]^{-1}U_1$ for group commutators.

The restriction of $L_{s,U}$ to site-constant adjoint fields is a self-adjoint color matrix. Its Fourier kernel is even separately in each displacement coordinate. In every ordered path term we may therefore average the two signs of each displacement independently. Each occurrence of $e^{ntD}$ is replaced by $(e^{ntD}+e^{-ntD})/2$, and likewise for $E$, without interchanging the two factors. Thus this restricted matrix is the same at $U$ and $RU$ and is even in $t$. Its constant coefficient is $L_s(0)=0$. Exponential summability permits termwise differentiation. Since the quadratic term of the scalar symbol is $|k|^2$, its coefficient of $t^2$ is
$$
 M=-D^2-E^2=
 \begin{pmatrix}1&-1&0\\-1&2&0\\0&0&3\end{pmatrix}.
$$
For instance $\sum_{\substack{n\in\mathbb Z^4\\\text{lattice displacements}}} n_1^2 L_s(n)=-2$ here, with $L_s(n)$ the position kernel. This identity uses the second derivative of its Fourier symbol at zero.

The difference per cell equals
$$
\tfrac12\left(P,\bigl(e^{tD}L_{s,U}^{\,2}e^{-tD}-L_{s,U}^{\,2}\bigr)P\right)
$$
in the Pauli inner product on constant colors. The bracket begins at degree five with $[D,M^2]$ and its degree-six coefficient is $[D,[D,M^2]]/2$. The contraction at degree nine vanishes because $M^2T_3=9T_3$ and $D$ is skew. At degree ten the contribution involving $DT_3$ from the two external plaquettes cancels the double commutator, since for self-adjoint $[D,M^2]$,
$$
\tfrac12(T_3,[D,[D,M^2]]T_3)=-(DT_3,[D,M^2]T_3).
$$
Only $(ET_3,[D,M^2]T_3)/2$ remains. In the first two color directions $DT_3=(0,-1)$, $ET_3=(1,-1)$ and $9\mathbf1-M^2$ has rows $(7,3)$ and $(3,4)$. Their contraction gives $((1,-1),(-3,-4))/2=1/2$. For physical period $\ell$, spacing $a=\ell/N$ and link angle $t=a/\ell$, the tenth-order contribution to the total action difference is $V(a/\ell)^{10}/2=(a/\ell)^6/2$ on this fixed smooth background.

## 2. An exactly invariant four-corner action

For fixed lattice axes $\mu<\nu$ and signs $\delta,\eta\in\{-1,1\}$ let $P_{\delta\mu,\eta\nu}(x)$ be the skew part of the plaquette with first two steps $\delta\hat\mu,\eta\hat\nu$ based at $x$. The norm below sums over the sites and uses the same Pauli metric. The average over signed coordinate permutations of the original action is
$$
\tfrac12\|F_{\nabla'}\|^2+
\tfrac18\sum_{\substack{\mu<\nu\\\text{coordinate planes}}}
  \sum_{\substack{\delta,\eta=\pm1\\\text{corner orientations}}}
          \|L_{s,U}P_{\delta\mu,\eta\nu}\|^2 .
$$
Each rotation reindexes both ends of every transport of $L_{s,U}$ as a site scalar. The sign choices choose the four based plaquettes. Exchanging their step order inverts the loop, which only changes the sign of its skew part. Every corner occurs equally often. This proves exact symmetry under the full signed permutation group even for nonconstant, noncommuting links. It is an explicit change of the finite-cutoff measure.

The four-corner and original actions have the same free gauge Hessian. At linear order each corner plaquette is a signed translate of the original curl, and the free $L_s$ commutes with translations. The four-corner action bounds the original action divided by four because all terms are positive and include the original corner. Its upper bound by $C$ times the Wilson plaquette sum follows by averaging the original upper bound, since the Wilson sum is rotation invariant. The [global coercivity](plaquette_coercivity.md), the two [sector trial estimates](sector_normalization.md) and the [spectral mass matching](sector_mass_matching.md) consequently apply also to the modified measure with its **own** expectations. For the relative massive sector comparison the change of its gauge action on $r$ links costs at most $Cr\varepsilon^2$ by applying the original local estimate to every rotated pair. The fermionic heat and index arguments use exactly the same reconstruction.

One can bound the action change on any one configuration. Use the maximum fundamental plaquette deviation $\max_p\|1-U(p)\|$. Each other based plaquette is, up to sign, a translate of the original plaquette carried by a word of at most two covariant site shifts around its square. Moving this word through $L_{s,U}$ costs operator norm at most $C\max_p\|1-U(p)\|$. Indeed adjacent shifts commute up to the adjoint plaquette and the Fourier kernel has a finite first absolute displacement moment. Unitarity and boundedness of $L_{s,U}$ then bound the absolute difference of the two actions by $C(\max_p\|1-U(p)\|)\sum_{\substack{p\\\text{elementary plaquettes}}}\|1-U(p)\|^2$. For the parallel transports of any fixed smooth physical connection, $\max_p\|1-U(p)\|\le C_Aa^2$ and the plaquette sum is at most $C_A$ at fixed $\ell$. An estimate comparing the two **normalized quantum measures** in the continuum requires additional control.

## 3. Simultaneous inversion and the exact group of signed coordinate permutations

Write $-I$ for inversion of all four axes. On constant links it sends $t$ to $-t$ in $U_\mu=\exp(t A_\mu)$. Take the Pauli coefficient vectors of the four generators to be
$$
A_1=(1,0,0),\quad A_2=(1,1,0),\quad A_3=(0,1,1),\quad A_4=0 .
$$
On constant color vectors put $M=-\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}(\operatorname{ad}A_\mu)^2$, the degree-two coefficient of $L_{s,U}$ from §1. For the plane $\mu\nu$ write $X=[A_\mu,A_\nu]$. Then $P=t^2X+t^3[A_\mu+A_\nu,X]/2$ up to terms of degree at least four. The constant-site kernel $L_{s,U}$ is even in $t$. Consequently the first possible difference per cell under $-I$ has degree nine. Its coefficient from this plane is
$$
-(M^2X,[A_\mu+A_\nu,X]).
$$
The factor $1/2$ in the squared norm, the two cross terms, and subtraction at opposite $t$ give this sign and coefficient. In the Pauli metric the brackets are cross products. The three contributions in planes $12,13,23$ are $-15,-8,24$; the other three vanish. Thus
$$
[t^9]\,\frac{S_g[(-I)U]-S_g[U]}{V}=1 .
$$
The continuum-curvature term is exactly invariant. For small nonzero $t$ this is also a defect in the positive massless density on an open set: the three Pauli coefficient vectors above are linearly independent, and the constant-spin gluino lift is invertible. The leading normalized constant-spin Pfaffian is $4\det(A^T A)=4$ for the array $A$ of these four rows. The complementary site modes are invertible at $t=0$ for each fixed finite period. The fixed-volume Schur formula preserves invertibility for sufficiently small nonzero $t$. [Constant-spin Pfaffian](zero_mode_quantum.md) The Majorana modulus itself is unchanged by the proper inversion.

All positive-axis permutations are symmetries of the original gauge action. They permute the six based plaquettes, with a sign of $P$ if the two positive steps exchange order. Any additional signed coordinate permutation would therefore give a symmetry with a pure sign mask. If this mask contains two distinct signs, multiply it by its conjugate under the transposition of those axes: the result reverses precisely those two signs. All such double reversals are conjugate under positive-axis permutations, and §1 excludes them for the gauge action. The double-reversal defect holds for the massless density as well. Add $A_3=\delta T_3$ to the constant array of §1 before scaling all generators by $t$. The tenth Taylor coefficient is continuous in $\delta$ and equals $1/2$ at zero; for small nonzero $\delta$ it is nonzero. The leading normalized Pfaffian is then $4\delta^2>0$. On an open set the action changes and the Majorana modulus is positive and invariant under this proper rotation. The sole remaining nonidentity mask is $-I$, excluded by the ninth-order calculation. The signed coordinate-permutation subgroup preserving the original action is exactly the ordinary permutation group on four letters. Its surviving proper subgroup consists of the even permutations. [Consequences for the original supercurrent, §6](supercurrent_channels.md) · [Independent matrix expansion](supercurrent_channels.py)
