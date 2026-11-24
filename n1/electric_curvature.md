# Electric curvature and the gluino spectrum in the massless measure

Take the original admissible links on the physical four-torus of side $\ell$, with $N\in3\mathbb N$ sites per axis, spacing $a=\ell/N$, $V=N^4$ and $g^2=K/\log N$ for fixed $K>0$. Write $A$ for Craig's unshifted reconstructed connection, $F$ for its curvature, and $S_g$ for the matched unit-coupling action. All probabilities below use the normalized compact measure at exactly zero adjoint Majorana mass. Norms are physical and use the Euclidean and Pauli metrics. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §§2.2–2.3](https://arxiv.org/html/2611.05051v1#S2.SS2) · [Original measure and normalization](sector_normalization.md)

## 1. Two measurements made by varying one horizontal link

For every $D>0$, some $c,C>0$ depending on $K,D$ and the fixed regulator give, simultaneously with probability at least $1-e^{-DV}$ for sufficiently large $N$,
$$
c Vg^2\le \|F_{41}\|_2^2,\qquad
c Vg^2\le a^2\|\mathrm d_A^*F\|_2^2,\qquad S_g\le C Vg^2 .
$$
Here $4,1$ are the fourth and first axes of the lattice frame, and $\mathrm d_A^*$ is the metric adjoint of the exterior covariant derivative. Deterministically,
$$
\|F\|_2^2+a^2\|\nabla_A F\|_2^2+a^4\|\nabla_A^2F\|_2^2\le C S_g,\qquad
\|F\|_\infty\le C a^{-2}.
$$
The deterministic bounds follow by scaling the cell estimates and applying plaquette coercivity. [Craig's local curvature bounds in cell units](charge_one_background.md#6-the-same-concentration-on-admissible-lattices-of-bounded-matched-action) · [Coercivity](plaquette_coercivity.md)

In cell units take the infinitesimal link logarithm $u_1(i)=i^4T$ on the covering lattice, with $T$ a Pauli generator, $i^4$ the fourth vertex coordinate, and the other link components zero. Its difference from the symmetric affine potential of curvature $F_{41}=T$ is the forward gradient of $i^1i^4 T/2$. Gauge covariance at a flat field kills that difference in the curvature derivative. Affine reproduction therefore gives $\delta F_{41}=T$ in the measurement cell. Only finitely many links enter there. At least one first-axis link gives a nonzero derivative of $F_{41}$ by itself. In the flat color frame this derivative is a scalar times the color identity by constant $SU(2)$ equivariance. [Affine reproduction, §2](plaquette_coercivity.md)

Vary only that link. In the polar identification with the flat bundle on the cover the infinitesimal potential $\delta A$ is smooth and compactly supported, since the projector in each cell uses finitely many nearby edges. Its curvature variation is $\mathrm d\,\delta A$. Integration by parts on the cover gives
$$
0<\|\delta F\|_2^2
=\langle\delta A,\mathrm d^*\delta F\rangle .
$$
Thus a component of $\delta(\mathrm d_A^*F)=\mathrm d^*\delta F$ is nonzero as well. For each of the two measurements choose a smooth nonnegative test inside a cell where its scalar link derivative has one strict sign. Integrating in the local polar frame against this test gives a three-color derivative at the identity with all three singular values positive. A translated choice of cell interior is possible by continuity. Enlarge the fixed box to contain both tests and their reconstruction paths.

Here are the probability factors. In the fourth-axis tree select $n\ge c_*V$ disjoint translates of this box with distinguished first-axis links away from both end layers. For the two successive vertical plaquettes $E_{t-1},E_t$ about each such link use the Haar coordinates $X=E_{t-1}$ and $R=E_{t-1}E_t$. At fixed $R$ and other coordinates only that distinguished link varies. The product comparison law has conditional density at most $C/g^3$ relative to Haar on each such link and the physical density relative to the product law is at most $e^{C_KV}$. In each box use a local vertex tree omitting the link. When all its plaquette deviations are below a sufficiently small fixed $\delta$, every local tree-gauge link lies in a $C_{\rm box}\delta$ logarithm ball. Uniform continuity of the measurement derivative there gives an inverse Lipschitz bound in the varied link. Hence the Haar volume for a cell norm at most $rg$ and this local plaquette condition is at most $C(rg)^3$, for either measurement. The local condition enters only the event being estimated. [Tree coordinates, comparison density and inverse Lipschitz argument, §3](plaquette_distribution.md)

On $S_g\le C_{K,D}Vg^2$ at most $n/4$ selected boxes violate the local plaquette condition for large $N$. If the squared total norm of either measurement in cell units is at most $n(rg)^2/4$, at most $n/4$ selected cells have norm above $rg$. Thus the probability of these two restrictions is bounded by
$$
e^{C_KV}2^n(Cr^3)^{n/2}.
$$
Choose $r>0$ sufficiently small for the desired rate. The action exponential moment $\langle e^{S_g/(2g^2)}\rangle\le e^{C_KV}$ bounds the discarded action event. Use rate $D+2$ for each event and sum. A curvature two-form has scale-independent integrated squared norm in four dimensions. One physical derivative contributes the factor $a^{-2}$ to its squared norm. [Action moment, §2](sector_mass_matching.md)

## 2. Distance from connections with bounded electric curvature

In any smooth isometric gauge-bundle identification write $\alpha=A-A_0$ for the difference from a smooth comparison connection. Since $F-F_{A_0}=\mathrm d_A\alpha-\alpha\wedge\alpha$, pairing the $41$ component with $F_{41}$ gives
$$
\tfrac12\|F_{41}\|_2^2
\le \tfrac12\|(F_{A_0})_{41}\|_2^2
  +C a^{-1}\sqrt{S_g}\,\|\alpha\|_2+C a^{-2}\|\alpha\|_2^2 .
$$
Indeed integration by parts moves the derivatives in $\nabla_{A,4}\alpha_1-\nabla_{A,1}\alpha_4$ onto $F_{41}$. The remaining commutator is bounded by $C\|F_{41}\|_\infty\|\alpha\|_2^2$. This uses derivatives of the measured field only.

On the event in §1 choose $c_1>0$ with $c_1^2<c/2$. Every $A_0$ satisfying $\|(F_{A_0})_{41}\|_2\le c_1\sqrt Vg$ then obeys
$$
\|A-A_0\|_2\ge c_2 a\sqrt Vg=c_2\ell Ng .
$$
Indeed division by $Vg^2$ leaves $c/4\le C(x+x^2)$ with $x=\|\alpha\|_2/(a\sqrt Vg)$. This holds simultaneously in all smooth gauges. It includes the entire class $(F_{A_0})_{41}=0$, and hence every gauge transform of a static magnetic connection.

For fixed $M\ge0$ and physical radius $R>0$ let $E_N$ be the event that some such identification and some $A_0$ have $\|(F_{A_0})_{41}\|_2\le M$ and $\|A-A_0\|_2<R$. Strict distance gives a measurable event. A nearby reconstructed connection can be identified by the polar isometry with the old bundle and the same $A_0$ transported across it, so this event is relatively open. There is a $c_K>0$ such that
$$
-9\le\liminf_{N\to\infty}\frac{\log\mathbb P_{g,0}(E_N)}{V\log N}
\le\limsup_{N\to\infty}\frac{\log\mathbb P_{g,0}(E_N)}{V\log N}
\le-c_K .
$$
In fact admissibility and the upper plaquette bound give $S_g\le CV$ deterministically. The first inequality in this section gives $\|F_{41}\|_2^2\le C_{M,R,\ell}N^3$ on $E_N$. If at least $n/4$ of the boxes violate the fixed plaquette condition then $S_g\ge c'V$ by coercivity and disjointness. The action moment bounds this probability by $\exp(C_K V-c'V/(2g^2))$. Otherwise in the counting argument of §1 take $rg=C'_{M,R,\ell}N^{-1/2}$, choosing $C'_{M,R,\ell}$ large enough that $n(rg)^2/4\ge C_{M,R,\ell}N^3$. Since $\log r/\log N\to-1/2$, the box probability is at most $e^{-c''V\log N}$. For the lower limit, take one smooth gapped static magnetic connection. Its rooted sampled-link neighborhood of width $c_R a$ lies inside the prescribed $L^2$ ball for sufficiently small $c_R>0$ and has log probability divided by $V\log N$ tending to $-9$. [Neighborhood and its probability, §4](temporal_supercurrent.md)

For any fixed smooth separated profiles $f,h$, the absolute contribution to the bare two-gluino force pairing from $E_N$ is at most $e^{-c'_K V\log N}$ for sufficiently large $N$. The Bianchi product rule removes the derivative of $F$ from that pairing, and the fixed physical volume bound on the two curvature tests is $C_{f,h,\ell}a^{-4}$. On the full-probability invertible set the physical inverse has norm $a/s$ for least cell singular value $s$. Thus Cauchy–Schwarz gives the bound
$$
C_{f,h,\ell}a^{-3}\,\mathbb P_{g,0}(E_N)^{1/2}
                       \langle s^{-2}\rangle_{g,0}^{1/2},
\qquad \langle s^{-2}\rangle_{g,0}\le e^{C_K V}.
$$
It applies as well after averaging the origin of the profiles. [Two-source formula and negative moment, §§3–4](separated_gluino_spectrum.md)

## 3. Spectral weight of the physical curvature spinor

Let $W$ send each constant external spinor $\eta$ to the adjoint spinor $\gamma(F)\eta$, with the project's Clifford action $\gamma(F^i)=[\gamma^\rho,\gamma^\sigma]F^i_{\rho\sigma}/4$ on each Pauli color $i$. Write $J=\mathrm i\not D_A$ for the physical self-adjoint gluino operator and $\mathbf1_I$ for spectral projection onto an interval $I$. On the event in §1 there are constants $0<b<B$ and $c',C'>0$, independent of $N$, for which
$$
c'Vg^2\mathbf1\ \le\
 W^\dagger\mathbf1_{[b,B]}(a|J|)W\
 \le C'Vg^2\mathbf1 .
$$
The order is the Hermitian matrix order on the four external spin components.

For any unit $\eta$, the Bianchi identity gives
$$
\not D_A W\eta=\gamma^\nu(\nabla_A^\mu F_{\mu\nu})\eta,\qquad
\|\not D_A W\eta\|_2^2=\|\mathrm d_A^*F\|_2^2 .
$$
The second identity holds because each real Pauli component of the divergence is a real one-form, whose Hermitian Clifford square is its squared length times the identity. Also $\|W\eta\|_2^2\le C\|F\|_2^2$ and $\|J^2W\eta\|_2^2\le C\|\nabla_A^2F\|_2^2$ by differentiating the divergence. For the spectral variable $x=a|\lambda|$, the measure of each Borel set $I$ is $\|\mathbf1_I(a|J|)W\eta\|_2^2$. Its moments of orders zero, two and four are respectively bounded above by $C_0Vg^2$, below by $cVg^2$, and above by $C_4Vg^2$. Choose $b^2\le c/(4C_0)$ and $B^2\ge4C_4/c$ with $B>b$. Below $b$ and above $B$ the second moment costs at most $cVg^2/4$ on each side, using $x^2\le b^2$ and $x^2\le x^4/B^2$, respectively. The mass in $[b,B]$ is at least $cVg^2/(2B^2)$. All choices are uniform in $\eta$.

For constant profiles the portion of the physical gauge-force insertion selected by this band is exactly $-W^\dagger\mathbf1_{[b,B]}(a|J|)W$ on each invertible field, by $\not D_A^\dagger=-\not D_A$ and spectral commutation. Its expectation is negative definite of order $Vg^2$ in every spin polarization. Positivity, the preceding high-probability lower bound and $\langle S_g\rangle\le C_KVg^2$ give the two sides. [Bare force and full contact, §8](supercurrent_channels.md) · [Local subtraction for smooth spectral cutoffs](supercurrent_contact_subtraction.md)
