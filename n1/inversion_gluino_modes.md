# Three small gluino quartets on rough gauge configurations

Use the massless periodic $SU(2)$ probability $\mu_N$, fine spacing $a=\ell/N$, volume $V=N^4$, and $g^2=K/\log N$ on the fixed torus of side $\ell$. Let $r_i$ be the increasing positive singular energies of the unshifted physical adjoint Dirac operator times $\ell$, counted once per quartet on fields of positive weight. Inversion $\iota$ sends a vertex $i$ to $-i$. For a positive edge $e=(i,\mu)$ write $\bar e=(-i-\hat\mu,\mu)$, so $(\iota U)_e=U_{\bar e}^{-1}$ on fundamental links.

For $0<t\le1$ let $\mathcal R_N(t)$ be the set of fields which in some vertex gauge are within $t/N$, on every link in operator norm, of links $W$ satisfying $\iota W=W$ and $\max_e\|1-W_e\|\le g$. There are constants $c,C>0$ such that the following holds. Let $\mathcal E_N(t)$ require $\mathcal R_N(t)$, $r_3<t$, a maximum plaquette deviation at most $Cg$, and at least $cV$ elementary plaquettes $p$ with $\|1-U(p)\|\ge cg$. For every sequence $0<t_N\le1$,

$$
 \lim_{\substack{N\to\infty\\N\in3\mathbb N}}
 \frac{\log\mu_N(\mathcal E_N(t_N))}{V\log(N/t_N)}
 =-\frac92 .
$$

Only the deterministic Dirac interpolation uses inversion. The original matched action and its original Haar probability are used in both integration bounds. [Craig, Appendix A.1–A.2](https://arxiv.org/html/2610.09093v1#A1) · [Witten, §2.3](https://arxiv.org/html/2611.05051v1#S2.SS3) · [Inversion defect of the gauge action](plaquette_rotations.md#3-simultaneous-inversion-and-the-exact-group-of-signed-coordinate-permutations)

## 1. An index on each chirality

On a trivial periodic adjoint bundle suppose the coefficients of a smooth connection obey $A_\mu(-x)=-A_\mu(x)$ in a global frame. On spin-color functions set $(R\psi)(x)=\psi(-x)$ with spin components held fixed in the constant frame. Then $R\not D R^{-1}=-\not D$, and $R$ commutes with chirality. Restrict the Dirac operator from even spinors of positive chirality with one square-integrable derivative to odd square-integrable spinors of negative chirality. Its Fredholm index, the kernel dimension minus the cokernel dimension, is six over $\mathbb C$. The interchanged chirality pair has the same index. Indeed at $A=0$ each nonzero cosine Fourier component is taken isomorphically to its sine component by the nonzero momentum Clifford matrix. The constants supply $2\cdot3=6$ kernel dimensions and the odd target has zero cokernel. Multiplication by the smooth odd potential is compact from the first Sobolev domain into $L^2$ on the compact torus by Rellich compactness. It preserves the indicated mapping of parities. Index invariance under compact perturbations proves both statements. In particular there are at least six zero modes of each chirality at any such connection.

For exactly invariant links $W$ with $\max_e\|1-W_e\|\le g$, use the global flat copying column with rows $\phi_i\mathbf1$ and identify Craig's reconstructed bundle by projecting that column and orthonormalizing its Gram matrix. The full contour and Gram matrices are uniformly separated from their singular sets when $g$ is sufficiently small, by the finite path formulas at the identity. Inversion permutes the rows, negates the coordinate, and reverses the oriented edges in each averaged path. The weights are even and every coordinate order occurs. Hence the identification intertwines inversion with $R$, and the pulled-back connection has the odd coefficients above. These coefficients can grow in physical units as $N$ increases. The index argument applies individually at every $N$.

In this same flat polar frame, changing every link by at most $v/N$ changes the Dirac operator in **cell units** by bounded multiplication of norm at most $C v/N$. Each cell uses boundedly many links and the finite reconstruction maps, including a cell derivative, are uniformly Lipschitz near the identity. Thus any positive-weight field in $\mathcal R_N(t)$ has $r_3\le Ct$ by testing on the exact kernel of the invariant links. The real adjoint charge structure doubles each chiral singular value and the opposite chirality doubles it again. [Craig's path and Gram formulas](https://arxiv.org/html/2610.09093v1#A1.SS2) · [Cell Lipschitz estimate](massless_partition_bound.md#2-a-holomorphic-site-pfaffian-on-radial-lines-of-link-logarithms)

## 2. Haar upper bound for the gauge orbit

Let $f_v$ be the number of vertices fixed by inversion and $f_e$ the number of positive edges with $e=\bar e$. The pairs $(f_v,f_e)$ are $(1,4)$ for odd $N$ and $(16,0)$ for even $N$. The equations are $2i=0$ and $2i=-\hat\mu$ modulo $N$. If a gauge rotation $k$ puts $U$ within $t/N$ of invariant links, then

$$
 \|U_e-h_i U_{\bar e}^{-1}h_{i+\hat\mu}^{-1}\|\le 2t/N,
 \qquad h_i=k_i^{-1}k_{-i},\quad h_{-i}=h_i^{-1}.
$$

The $h_i$ are one at the fixed vertices. A mesh of size $t/N$ for the $(V-f_v)/2$ independent rotations has at most $(CN/t)^{3(V-f_v)/2}$ choices. Extending the mesh by inverses adds at most $2t/N$ to the edge error. For any fixed mesh choice, condition on one link of each of the $(4V-f_e)/2$ distinct edge pairs. Its independent partner must lie in a Haar ball of measure at most $(Ct/N)^3$. Dropping all conditions on the $f_e$ remaining edges and taking the union gives the raw Haar upper bound

$$
 e^{CV}(t/N)^{(9V+3f_v-3f_e)/2}.
$$

The nonnegative gauge action, the upper Majorana bound $e^{CV}$ and the original lower partition bound give

$$
 \mu_N(\mathcal R_N(t))
 \le e^{C_KV}g^{-9V-3}(N/g)^{60}
           (t/N)^{(9V+3f_v-3f_e)/2}.
$$

[Massless normalization](sector_normalization.md)

## 3. A trial integral with ordinary plaquette energy

Choose an inversion-invariant spanning forest whose roots are all the fixed vertices. Every other vertex and its partner choose reflected parent edges strictly decreasing graph distance to the fixed set. An edge fixed by reflection has endpoints at equal distance and hence belongs outside the forest. Each vertex has a unique path to a root. The forest has $V-f_v$ edges. Outside it there are $m=(3V+f_v-f_e)/2$ distinct pairs and $f_e$ single edges. One may prescribe the links on this forest arbitrarily when integrating a gauge-invariant function. Successive vertex Haar rotations along each tree set its links to the prescribed values, and the remaining variables undergo independent left and right Haar translations.

Take the seed with constant link logarithms $H_e=\tau T_\mu$ along axes $\mu=1,2,3$ and zero along the fourth, for the anti-Hermitian Pauli generators $T_\mu=-\mathrm i\sigma_\mu/2$ and $\tau=c_0t/N$. Prescribe the forest links at this seed. On each free pair use Pauli log coordinates

$$
 \log U_e=H_e+u_e,\qquad
 \log U_{\bar e}=H_{\bar e}-u_e+v_e .
$$

Each of the three real components of $u_e$ runs over $[-c_1g,c_1g]$ and each of $v_e$ over $[-c_0t/N,c_0t/N]$. On each single free edge use $H_e+v_e$. The linear coordinate Jacobian on each pair is one. The exponential Haar charts have Jacobians bounded below by a fixed positive constant. The invariant comparison field has logarithms $u_e,-u_e$ on the pairs and zero on the forest and single edges. Choose $c_1$ so its links are within $g$ of one. Choose $c_0$ so the trial distance is less than $t/N$ and the cell Dirac perturbation in §1 is less than $t/(2N)$. Every positive-weight field in the cube then has $r_3<t$. All plaquette deviations in the cube are at most $Cg$, so the matched upper action bound gives $S_g/g^2\le CV$ and admissibility holds at large $N$. [Plaquette comparison](plaquette_coercivity.md)

An angular subset of this cube of measure bounded below supplies the lower plaquette requirement. First sample its coordinates independently and uniformly, prior to Haar and action weighting. Let $u$ be the link array with the paired entries $u_e,-u_e$ and zeros elsewhere. Write $\mathrm du$ for its oriented plaquette curl, with the site counting norm and Euclidean Pauli metric. Each edge borders six plaquettes. If two distinct paired edges share a square, they point along the same axis on opposite sides of that square and their curl incidences have opposite signs. Their parameter amplitudes also have opposite signs. Consequently every paired unit color variation has a curl column of squared norm at least twelve. Independence, zero means and the variance $c_1^2g^2/3$ per Pauli component now give

$$
 \mathbb E_{\mathrm{cube}}\|\mathrm du\|_2^2\ge c Vg^2,
 \qquad \sup_{\mathrm{cube}}\|\mathrm du\|_2^2\le C Vg^2 .
$$

Consequently a fixed positive fraction of the cube has $\|\mathrm du\|_2^2\ge c'Vg^2$. Project its points radially from the seed to their cube faces. The normalized volume of cones over the selected face directions is at least that fraction, and the curl norm increases on projection. On each selected radius with radial parameter $1/2\le z\le1$, the plaquette matrix minus one differs from the linear curl of $zu$, in the fundamental matrix frame, by at most $C(g^2+t/N)$ per plaquette. This follows by expanding its four exponentials to first order, since the seed and the $v_e$ each have norm at most $Ct/N$. The Pauli norm and fundamental matrix norm are related by fixed constants. The total error is at most $C\sqrt V(g^2+t/N)$ in the counting norm, smaller than half the curl lower bound for large $N$. Since each plaquette deviation is bounded by $Cg$, at least $cV$ plaquettes have deviation at least $cg$ throughout these radial intervals.

It remains to integrate the massless fermion. At the seed its normalized positive site Pfaffian is at least $e^{-CV}\tau^6$. In the vacuum Schur computation the twelve constant singular values are bounded below by $c\tau$ since their linear spin-color matrix has determinant $16$ and the Schur error is at most $C(1+N)\tau^2$. The complementary determinant costs at most $e^{CV}$ in the inverse lower bound. This estimate only needs $N\tau$ sufficiently small, as ensured by the choice of $c_0$. Along every complex cube radius $|z|\le3$ the link logs have supremum norm at most $C(g+t/N)$. The site Pfaffian is holomorphic there and its modulus is at most $e^{CV}$. The one-variable interpolation inequality $\int_{1/2}^1|f(z)|\,\mathrm dz\ge 2^{-21}|f(0)|^{10}(\sup_{|z|\le3}|f(z)|)^{-9}$ therefore gives a real radial integral of at least $e^{-CV}(t/N)^{60}$. The real Pfaffian is nonnegative and the remaining gapped heat factor is at least $e^{-CV}$. [Seed matrix and the interpolation inequality, §§1–3](massless_partition_bound.md) · [Witten's real-adjoint weight](https://arxiv.org/html/2611.05051v1#S2.SS2)

The real cube dimension is $3(3V+f_v)$. Its normalized radial density on $[1/2,1]$ is at least $2^{-3(3V+f_v)}$, independently of the face direction. Restrict to the positive fraction of good directions just proved. Incorporating the cube widths, Haar Jacobians, gapped factor, gauge exponential and $Z_0(g)\le(Bg)^{9V-9}$ yields

$$
 \mu_N(\mathcal E_N(t))
 \ge e^{-C_K V}g^{3m-(9V-9)}
          (t/N)^{3(m+f_e)+60}.
$$

Both integration bounds have exponent $9V/2$ plus a bounded constant on $t/N$. Their remaining logarithmic errors are bounded by $C_K V(1+|\log g|)+C\log N$. Since $\log(N/t)\ge\log N$ and $|\log g|/\log N\to0$, they give the stated limit even for arbitrarily fast decreasing $t_N$. [Exact forest, curl and orbit-count checks](inversion_gluino_modes.py)

## 4. Comparison with all flat orbits

Let $\mathcal U_N$ be the union of the $\epsilon/N$ link tubes around flat orbits, in all vertex gauges. There every plaquette deviation is at most $4\epsilon/N$ by the unitary four-link telescope. The events $\mathcal E_N(t)$ lie outside $\mathcal U_N$ for large $N$. More precisely, for fixed $0<t<t_0$ from the flat theorem, and $j=1,2,3$,

$$
 \limsup_{N\to\infty}
 \frac{\log \mu_N(\mathcal U_N\mid r_j<t)}{V\log N}\le-\frac92 .
$$

The flat numerator is at most $e^{C_KV}(Ng)^{-9V}t^{4j^2+2j}$. Its conditioning denominator is at least $\mu_N(\mathcal E_N(t))$ since $r_j\le r_3$. For $t_N=tN^{-\alpha}$ with $0\le\alpha<1$ the same reasoning gives upper limit $-9(1-\alpha)/2$. Thus even within the small-energy event the flat-tube contribution to its probability vanishes. The overlaps of the inversion-index modes on rough links with the physical source rows are a separate quantity. [Flat probabilities and physical rows](flat_gluino_spectrum.md)
