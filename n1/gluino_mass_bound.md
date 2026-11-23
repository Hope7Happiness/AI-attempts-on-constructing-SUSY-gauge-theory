# A gauge-fluctuation bound with a gluino mass vanishing in physical units

Take a periodic fine lattice with $N$ sites along every axis, $N$ divisible by three, and write $V=N^4$. Fix the physical coarse links to $\pi U=\exp(gv)$, where $\pi$ multiplies three fine links per coarse edge, $g>0$ is the bare coupling and every coarse link logarithm $v_e$ has Pauli color norm at most $R$. Use the fundamental admissibility threshold of the [conditional gauge integral](vacuum_gauge_integral.md). Weight the fine gauge field by the matched action and the **full adjoint gluino** of scalar mass $0<m\le1$ in fine lattice units, with the positive orientation and common [massive heat subtractions](fermion_refinement.md). Let $u$ be the free fine link logarithms in the rooted tree gauge. Their real dimension is $d=(80/9)V$.

There are constants $g_0(R)>0$ and $C_R$ independent of $N$, $m$ and the choice of these coarse links, such that for $0<g\le g_0(R)$,

$$
\boxed{\displaystyle
\frac{\langle\|u\|_2^2\rangle_{g,m;\,\pi U=\exp(gv)}}{d}
\le C_R g^2\left[1+\left(g^4+\frac1V\right)|\log m|\right].}
$$

The same bound, after changing $C_R$, applies to the mean fundamental plaquette energy
$\frac{1}{6V}\sum_{\substack{p\\\text{fine plaquettes}}}\langle 2-\operatorname{tr}_{\mathbf2}U(p)\rangle$. This observable also obeys the bound on every coarse gauge orbit admitting a representative as above.

## 1. Counting low Dirac modes on the trial integration domain

For the lower partition bound integrate only over the product cube in which every free fine log coordinate has absolute value at most $g$. The fixed last links on the coarse edges have logarithms $gv_e$. On this cube every fine link is within $C_Rg$ of the identity. For $g$ sufficiently small all fine plaquettes are admissible. In the flat polar identification of Craig's reconstructed color bundle, the spatial connection coefficients have supremum norm at most $C_Rg$. Indeed the reconstruction equals the flat connection at the identity and has bounded derivatives in the finitely many input links of each coordinate neighborhood. The same bound holds for the zeroth-order operator $\not D-\not\partial$ on this cube. Here $\not\partial$ is the flat periodic Dirac operator in the adjoint color space. [Craig, Appendix A](https://arxiv.org/html/2610.09093v1#A1)

Order the singular values of $\not D$ and $\not\partial$ increasingly, counting zero modes and complex multiplicities. The min–max principle and the triangle inequality for their common $H^1$ domain give $s_j(\not D)\ge s_j(\not\partial)-C_R g$. A flat momentum $p=(2\pi/N)n$, $n\in\mathbb Z^4$, contributes twelve spin-color states of singular value $|p|$. At most $C_R(1+Vg^4)$ states have $|p|\le2C_Rg$, by counting integer points in the enclosing cube. Every higher singular value satisfies $s_j(\not D)\ge s_j(\not\partial)/2$. For $H(t)=\operatorname{Tr}\exp(-t\not D^\dagger\not D)$ this proves

$$
H(t)\le C_R(1+Vg^4)+
 12\sum_{\substack{n\in\mathbb Z^4\setminus\{0\}\\\text{flat Fourier modes}}}
 e^{-\pi^2t|n|^2/N^2}
\le C_R(1+Vg^4)+CVt^{-2}.
$$

For the last inequality put $s=\pi^2t/N^2$. The four-dimensional integer shell of maximum coordinate magnitude $j\ge1$ has $(2j+1)^4-(2j-1)^4=64j^3+16j\le80j^3$ points. For $s\le1$, integration of $(1+x)^3e^{-sx^2}$ over each interval $[j-1,j]$ bounds $j^3e^{-sj^2}$ from above. Rescaling $x$ by $1/\sqrt{s}$ gives a bound of $80(2+5\sqrt\pi/4)s^{-2}$ for the sum of nonzero flat modes. For $s\ge1$, $e^{-sj^2}\le6/(s^3j^6)$ and the sum of $j^{-3}$ is at most $1+\int_1^\infty x^{-3}\,\mathrm dx=3/2$. Thus the nonzero flat-mode sum is bounded by $720s^{-2}$ for every $s>0$.

The massive heat trace is $e^{-m^2t}H(t)$ by anti-Hermiticity. The absolute value of the subtracted short-time integral is bounded by $CV$ everywhere on the admissible domain for $0\le m\le1$. The long-time integral enters the log weight with negative sign. On the trial cube integrate the preceding bound against $e^{-m^2t}\,\mathrm dt/t$ for $t\ge1$. The $t^{-2}$ term costs at most $CV/2$, and the constant term costs at most $C_R(1+Vg^4)(1+2|\log m|)$. Hence

$$
\begin{aligned}
\log\mathcal W(\not D+m)&\le CV &&\text{throughout the admissible domain},\\
\log\mathcal W(\not D+m)&\ge-C_R V-C_R(1+Vg^4)|\log m|
 &&\text{on the trial cube}.
\end{aligned}
$$

This uses the squared determinant on the same reconstructed connection as the massless theory. [Witten, §4](https://arxiv.org/html/2611.05051v1#S4)

## 2. Normalized dynamical gauge averages

On the trial cube the unit-coupling action satisfies $S_g\le C_R Vg^2$. On the entire fiber the [tree-gauge estimate](vacuum_gauge_integral.md) gives $S_g\ge c\|u\|_2^2-C_R Vg^2$. The conditional Haar measure is a product measure on the free group variables, and each coordinate Jacobian has fixed positive lower and upper bounds on the chart. Denote the full massive conditional integral by $Z_m(g;U_c)$, with the coarse links $U_c$ held fixed. Cube integration below and Gaussian integration above give constants $b_R,B_R>0$ such that

$$
Z_m(g;U_c)\ge(b_Rg)^d e^{-C_R(1+Vg^4)|\log m|},
\qquad Z_m(\sqrt2 g;U_c)\le(B_R g)^d .
$$

In the second integral the same $U_c=\exp(gv)$ and the same mass are used. Only the coefficient of the gauge action changes. Jensen's inequality gives $\langle S_g\rangle/(2g^2)\le\log Z_m(\sqrt2g;U_c)-\log Z_m(g;U_c)$. Substitution of the global lower bound on $S_g$ proves the boxed estimate.

For $T_i=-\mathrm i\sigma_i/2$ a logarithm $w$ has $\|1-\exp w\|\le |w|/2$ in fundamental operator norm. The four-link telescope, followed by Cauchy–Schwarz, gives $\|1-U(p)\|^2\le\sum_{\substack{e\subset\partial p\\\text{boundary edge occurrences}}}|\log U_e|^2$. Each fine edge occurs in six plaquette boundaries. Since $2-\operatorname{tr}_{\mathbf2}U(p)=\|1-U(p)\|^2$, the plaquette average is bounded by $(\langle\|u\|_2^2\rangle+g^2\|v\|_2^2)/V$. Also $\|v\|_2^2\le4R^2V/81$. Coarse gauge rotations extend to site rotations of the fine lattice and preserve the integrand. This proves the orbit statement.

## 3. Removing the conditioning on the coarse gauge field

Integrate all $4V$ fine links with Haar probability measure and the same massive gluino weight. Write $Z_m(g)$ for this full partition function. Then the unit-coupling gauge action per site satisfies

$$
\boxed{\displaystyle
\frac{\langle S_g\rangle_{g,m}}{V}
\le C g^2\left[1+|\log g|+
 \left(g^4+\frac1V\right)|\log m|\right].}
$$

For the lower bound restrict each of the $12V$ real fine link log coordinates to absolute value at most $g$. At sufficiently small $g$ this product cube lies inside the fundamental-admissible domain. The connection and the gauge curvature maps obey the same local derivative bounds as on the previous trial cube, now about the trivial field with all fine links free. In particular $S_g\le C Vg^2$ there. The spectral counting proof in §1 uses only that all fine links are in this cube. Together with the Haar Jacobian bound it gives

$$
Z_m(g)\ge (b g)^{12V}\exp[-C V-C(1+Vg^4)|\log m|].
$$

For the upper bound, $S_g\ge0$, the massive weight is at most $e^{CV}$ on the whole admissible domain, and the Haar volume is at most one. Hence $Z_m(\sqrt2 g)\le e^{CV}$. The same Jensen inequality now integrates over every admissible gauge field, in every component, with no condition on a coarse representative. This proves the second boxed bound.

The ratio of the same partition functions equals the exponential moment $\langle e^{S_g/(2g^2)}\rangle_{g,m}$. Markov's inequality therefore also gives, for every $r>0$ and some fixed $C$,

$$
\mathbb P_{g,m}\!\left\{\frac{S_g}{V}>
 2g^2\!\left(C[1+|\log g|+(g^4+V^{-1})|\log m|]+r\right)\right\}
\le e^{-Vr}.
$$

In particular, split $S_g$ into the positive cell energies given by the integral of $|F_{\nabla'}|^2/2$ on each unit cell and the term $|L_{s,U}P|^2/2$ on the plaquette components based at its site. Here $\nabla'$ is the connection in the matched gauge action, $P$ its adjoint plaquette variable and $L_{s,U}$ its covariant lattice kernel. Translation invariance identifies the expectation of their sum on any specified fine cell with $\langle S_g\rangle_{g,m}/V$. This is an unconditional local, gauge-invariant observable in fine lattice units. [Definition of the compact gauge action](gauge_block.md)

## 4. A simultaneous physical scaling

Fix the physical period $\ell>0$, take fine spacing $a_{\rm f}=\ell/N$ and choose $m=N^{-2}$. The physical gluino mass is then $m/a_{\rm f}=1/(\ell N)$. For any fixed $K>0$, if $0<g^2\le K/\log N$, the bound for each of the two conditional observables in §§1–2 is at most

$$
C_R\left(\frac{K}{\log N}
+\frac{2K^3}{(\log N)^2}+\frac{2K}{N^4}\right)
\longrightarrow0 .
$$

For the unconditional matched cell energy in §3 the additional term is $Cg^2|\log g|$, which also tends to zero. The physical volume is held fixed in this limit. At exactly zero mass a separate integration argument gives a uniform bound for the same cell energy and for fluctuations at the coarse vacuum. Controlling rescaled local correlations across successive physical spacings and the four supersymmetry Ward identities for their limit remains open. [Strictly massless bound](massless_partition_bound.md) · [Finite-size massless coefficient](vacuum_gauge_integral.md) · [Fourier counting and physical scaling checks](vacuum_gauge_integral.py)
