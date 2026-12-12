# The inverse moment on one prescribed spatial cell and one fine time slice

Issue #305, C14, adjoint overlap, input main `411f3a89`. Li Botao, operator. Fix a fine time slice and one spatial terminal cell of side $b$ on $N=32b$, $b=3^j$. Let $R$ denote its twelve coisometric spin–color rows. Each site in that cell on the chosen slice has weight $b^{-3/2}$ times adjoint transport. Use either the original four-dimensional parent paths restricted to the slice or the increasing-coordinate hierarchical paths using only spatial links of this slice. The former are exactly the single-fine-layer rows of the [physical source comparison](coherent_time_slice_sources.md). The latter permit gauge dependence entirely within the slice.

On invertible fields write $K=D^{-1}-1$ for the centered overlap propagator and $p$ for the vacuum Pfaffian. For every sufficiently fine fixed cutoff and every finite gauge coupling parameter $\beta\ge0$, under the **unrestricted** normalized massless vacuum $\mathbb P_0$,
$$
 \mathbb E_0\,\|RKR^*\|^6=+\infty,
 \qquad
 \mathbb E_0\left[\left(\frac{[x^2]F_{U,R}(x)}{p}\right)^3\right]
   =+\infty.                                                           \tag{1}
$$
Here $[x^2]$ extracts the quadratic coefficient of the original centered Pfaffian polynomial with projection $R^*R$. It contains four fermion rows. Multiplying the ratio by any positive physical strength squared at this fixed cutoff preserves the divergence. Every prescribed pair of opposite chiral quaternionic lines in this cell has a normalized four-row coefficient with tail bounded below by $c_{N,\beta}t^{-3}$. On the smooth helical neighborhood producing this divergence, all the positive mixed coefficients from any fixed number of unit-strength single-time rows have cutoff-uniform first moments in its original vacuum units.

### Detection on the prescribed slice

Use the [static helical family](thermal_resonance_source_moments.md). The eight-dimensional low spectral projection at its flat center is $P_0$ and consists of one spatially constant time Fourier mode in each charged color, with all four spins. The temporal holonomy cancels the thermal sign exactly. On a unit vector in this space, restriction to any one time preserves $1/N$ of the squared norm. Within the specified spatial cell the transported values in each charge are identical. The two charges are orthogonal at the root, also for paths going to another time. Accordingly the least and greatest singular values of $R_0|_{P_0}$ both equal
$$
 \frac1{\sqrt N}\left(\frac bN\right)^{3/2}
 =\frac{32^{-3/2}}{\sqrt N}.                                          \tag{2}
$$
Here $R_0$ is the actual row at the flat center. The number of rows and the terminal grid are fixed when the fine cutoff varies.

On the smooth helical holonomy ball with deviations $\alpha$ and amplitude $\varepsilon$, its eight-mode projection $P$ satisfies $\|P-P_0\|\le C(|\alpha|+\varepsilon)$ by the isolated-cluster resolvent bound. All these central fields preserve time translation and each charged color. Hence the ranges of both projections lie in the same two charged Fourier sectors as at the flat center: the multiplicities on each invariant sector cannot change along the gapped interpolation. Restriction to the specified fine time has norm $1/\sqrt N$ on their joint range. For either row prescription the transport difference per path is bounded by $C(|\alpha|+\varepsilon)$ since at most $4b$ smooth links change by $C(|\alpha|+\varepsilon)/N$ each. Cauchy–Schwarz with the cell weights therefore bounds the difference of the two spatial row maps by $C(|\alpha|+\varepsilon)$ after restriction to this time. For unit $v$ in the range of $P$, compare $Rv$ with $R_0P_0v$ and use (2). First choose the holonomy radius and then nonzero $\varepsilon$ sufficiently small for
$$
 \sqrt N\,\|Rv\|\ge\tfrac12\,32^{-3/2}.
$$
The [helical splitting and boundary winding](thermal_resonance_source_moments.md) hold with these choices.

The same detection holds on the [period-three centers with rough plaquettes at limiting mean energy](thermal_resonance_rough_energy.md). Indeed the additional diagonal angles have period three in time. On each charged color its cluster now lies in the single eigenspace of the three-step time shift containing its flat Fourier mode, by spectral continuation. This eigenspace has three temporal Fourier aliases. Cauchy–Schwarz on these aliases bounds fixed-time restriction by $\sqrt{3/N}$. The eight-mode projection changes by at most $C|h|$ under the modulation there, with $h\to0$. The row transport changes by at most $C|h|$: each straight elementary segment of length three has zero added angle, so only the innermost path, of length at most eight, can contribute. This works on either the four-dimensional tree or the spatial tree. Decreasing the smooth parameters once and taking large enough $N$ gives the preceding lower bound with $1/2$ replaced by $1/4$. On both families, for fixed cutoff compactness of the holonomy ball and continuity preserve a strictly positive lower bound $c/\sqrt N$ inside a sufficiently small full-dimensional transverse tube. This step uses all link coordinates; the transverse radius may depend on the cutoff.

### Divergence after integrating the gauge histories

Use the original four-dimensional holonomy winding and its common transverse neighborhood. For every sufficiently small $u>0$, the part of the tube with $u/4<s<u$, where $s$ is the smallest singular value of $D$, has original vacuum probability at least $c_{N,\beta}u^6$. Four singular slots there equal $s$ and the fifth is at least $g/N$ for fixed $g>0$. These are the [full-Haar shell and fifth-gap estimates](thermal_resonance_source_moments.md). They remain valid on the smaller transverse tube just chosen because winding and positivity hold on every fiber in it.

Let $P_s$ be the orthogonal projection on those four slots. The centered inverse commutes with $P_s$ by normality, and
$$
 \|K P_s\|=\frac{\sqrt{1-s^2}}s,qquad
 \|K(1-P_s)\|\le N/g .
$$
For the four-dimensional domain of $RP_s$, the inverse of $R$ on its range has norm at most $\sqrt N/c$ by detection. Applying this inverse and its adjoint on the two sides of the low compression gives
$$
 \|RKR^*\|\ge\|R K P_sR^*\|-\|R K(1-P_s)R^*\|
 \ge\frac{c^2}{N}\frac{\sqrt{1-s^2}}s-\frac Ng .
$$
At fixed $N$ this is at least $c_N/s$ for all sufficiently small $s$. Sum the contributions from disjoint original vacuum shells $u=4^{-j}$ to obtain the first divergence in (1). On the running sequence it persists even after restricting the integral to the specified rough-plaquette and mean-energy event.

On invertible fields the [quadratic response formula](terminal_quadratic_response.md) for the chirality-preserving coisometry $R$ reads
$$
 \frac{[x^2]F_{U,R}(x)}p=\tfrac14\|RKR^*\|_{\rm HS}^2 .
$$
It proves the second divergence. In a fixed chiral root frame the quadratic coefficient is a finite sum of nonnegative two-pair coefficients. At zero fine mass the centered compression reverses chirality, so only opposite-chirality pairs enter.

### Every prescribed opposite-chirality pair

In the root spin frame each chirality is quaternionic three-space: its two complex spin components form one quaternion per real adjoint color. A unit quaternionic column $h$ denotes the two complex rows in its line. For a positive line $h$ and a negative line $k$ the normalized coefficient of the product of their two independent strengths on $p>0$ equals
$$
 |h^*(R K R^*)_{+-} k|^2 .
$$
Indeed the skew compression to these lines has zero diagonal and off-diagonal quaternionic entries $q,-\bar q$, where $q=h^*(RKR^*)_{+-}k$. The complex matrix $Q$ of $q$ obeys $QQ^*=|q|^2 1_2$. The determinant at strengths $u,v$ is $(1+uv|q|^2)^2$. Its normalized Pfaffian takes value one at the origin and equals $1+uv|q|^2$.

On the shell the four small slots give one quaternionic line in each chirality. Their chiral block after compression is $a e f^*$ for unit quaternionic columns $e,f$ and real $a\ge c^2\sqrt{1-s^2}/(Ns)$. On the fine lines $K$ is a quaternion of modulus $\sqrt{1-s^2}/s$, and the images of each unit vector under $R$ have norm at least $c/\sqrt N$. Absorb the unit quaternion into one column. The complementary part has norm at most $N/g$. A constant gauge transformation induces the same real color rotation $G\in SO(3)$ on both root frames. Each path product, even when it visits other times, transforms by the rotations at its endpoints. Gauge covariance of $K$ therefore conjugates the compressed matrix by the root rotations. The modulus of the projected low contribution is $a|h^*Ge|\,|k^*Gf|$.

For any four unit columns some rotation gives both factors positive. In fact $\int |h^*Ge|^2\,dG=1/3$ by normalized Haar orthogonality of the real adjoint matrix entries. Its zero set has empty interior since this is a nonzero real-analytic function on connected $SO(3)$. The same applies to the other factor. By continuity and compactness of the four unit spheres, finitely many rotations suffice: for some $\delta>0$ every quadruple has product at least $\delta$ at one of these rotations. Include the identity in the finite list, of length $m$. At sufficiently small $s$ the bounded high part then leaves $|q|\ge c_N/s$ at one rotation.

Let $\mathcal T$ be the preceding full-dimensional helical tube and take the union of its $m$ rotated images. Integrating this witness over the shell in $\mathcal T$, gauge invariance of $\mathbb P_0$ and the sum over rotations give, for each prescribed $h,k$,
$$
 \mathbb P_0\{u/4<s<u,\ |q|\ge c_N/u,\ U\ \text{in the union}\}
 \ge m^{-1} c_{N,\beta} u^6 .
$$
Choosing $u$ to be a sufficiently small constant times $t^{-1/2}$ gives the lower tail $c'_{N,\beta}t^{-3}$ for $|q|^2$. Disjoint shells each contribute a positive constant to its third moment. Each shell contributes at least $c''_{N,\beta}u^4$ to its first integral in $Z_0$ units. These lower estimates apply to both the smooth and the rough winding patches.

### Actual first moments at unit slice strength

Consider the whole neighborhood in which every link differs by at most $\delta_0/N$ from the original flat thermal resonance, in its specified frame, for a sufficiently small fixed $\delta_0>0$. Perturbed links can depend on all four coordinates. Let $R$ comprise any fixed number $r'$ of orthonormal spin–color rows, respecting chirality and the antiunitary, each supported on a prescribed fine time. The spatial profiles and transports may vary freely; different pairs may use different slices. For the [centered positive polynomial](parent_child_chiral_sampling.md) and the original [compensated same-field density $G_3$](compensated_physical_mass.md), throughout this neighborhood
$$
 F_{U,R}(1)\le C_{r'}G_3(U).                                           \tag{3}
$$
Unit strength is the fine-layer value of the source comparison.

Write $D_0^+$ for the flat inverse with its eight null coordinates set to zero, and $E_t$ for restriction to all sites at one time. Uniformly over lattice times,
$$
 \|E_tD_0^+ E_v^*\|\le C,\qquad
 \|E_tD_0^+\|+\|D_0^+E_t^*\|\le C\sqrt N,\qquad \|D_0^+\|\le CN.       \tag{4}
$$
In spatial Fourier and color variables the charged covariant time frequencies are integral multiples of $2\pi/N$, and the neutral frequencies are half-integral multiples. Shifting the charged grid contributes only a constant phase to any two-time block. Away from the deleted zero the flat half-overlap inverse differs from $-2i\gamma^\mu q_\mu/|q|^2$ by a bounded matrix on the centered Brillouin cube, by Taylor expansion at the simple zero of the exact flat symbol and compactness away from zero. The spatial numerator in its temporal sum has bounded absolute average: at $a=|\mathbf q|>0$, the sum of $a/(a^2+q_4^2)$ divided by $N$ is bounded by its integral times a fixed constant plus $C/(Na)$, with $Na\ge2\pi$. At $a=0$ this numerator vanishes. For the temporal numerator pair opposite frequencies. Apart from a bounded end term the sum uses $\sin(j\theta)/j$ multiplied by the increasing weights $j^2/[j^2+(Na/(2\pi))^2]\le1$, with integral or half-integral $j>0$. The partial sums with the $1/j$ weight for integer $j$ are uniformly bounded: cut at the inverse distance of $\theta$ to $2\pi\mathbb Z$, use $|\sin(j\theta)|\le j\,\mathrm{dist}(\theta,2\pi\mathbb Z)$ before the cut, and use the geometric sum and partial summation after it. At distance zero the sine sum vanishes. Half-integral frequencies reduce to odd harmonics by subtracting the even modes from the full sum. Partial summation against the increasing weights proves the first bound in (4). For the one-ended bounds, Parseval gives the temporal average of the squared inverse multiplier. The nonzero temporal frequencies cost at most $CN$ by the reciprocal-square series, while a temporal zero with nonzero spatial momentum costs at most $1/(Na^2)\le CN$. The last bound follows from the complementary gap.

Decompose $D$ into four blocks on the flat null space and its orthogonal complement. The sign resolvent gives $\|D-D_0\|\le C\delta_0/N$. Write $J=D_{22}^{-1}$ extended by zero on the flat kernel. Resolvent subtraction and (4) imply
$$
 \|RJR^*\|\le C_{r'},\qquad \|RJ\|+\|JR^*\|\le C_{r'}\sqrt N .
$$
For the one-ended estimates factor $D_0^+$ next to the row and bound the remaining geometric inverse. For the two-ended difference use $J-D_0^+=-D_0^+(D_{22}-(D_0)_{22})J$ on the complement. The two one-ended norms cost $\sqrt N$ each, around a perturbation costing $C\delta_0/N$. The fixed row collection combines the estimates of its corresponding slices. Also $\|RP_0\|\le C_{r'}/\sqrt N$. Thus both low endpoints in the inverse Schur formula have norm at most $C_{r'}/\sqrt N$: their corrections are $RJ D_{21}$ and its right-side counterpart, and the off-diagonal fine blocks cost $C\delta_0/N$. The Schur matrix $S=D_{11}-D_{12}JD_{21}$ has size eight. The triangular factors and their inverses have uniformly bounded norm, and $\|S\|\le C\delta_0/N$ lies below the complementary gap. Each ordered singular value of $S$ is therefore at least a fixed multiple of the corresponding first eight singular values of $D$.

At an invertible field the compressed $K$ is the sum of the bounded matrix $RJR^*-1$ and $S^{-1}$ between these two small endpoints. By singular-value min–max its first and fifth descending singular values are at most $C_{r'}[1+1/(N\sigma_1(D))]$ and $C_{r'}[1+1/(N\sigma_5(D))]$ respectively whenever present, and those past the eighth are at most $C_{r'}$. In the centered product $F_{U,R}(1)/p$ each quartet contributes $1+\omega^2$ for one representative frequency $\omega$. The exact fine factor $p/G_3$ contributes at most $C\min(1,N^2\sigma^2)$ for each of the first two fine quartets of singular value $\sigma$; its remaining factors are at most one since the compensated scalar $g(\sigma^2)$ obeys $g(\sigma^2)\ge\sigma^2$ and $g(\sigma^2)\ge c/N^2$. This proves (3). Fewer terminal frequencies simply omit factors. Include null modes by continuity in $D$ with the row held fixed: invertible fields are dense on a slightly enlarged connected product of link balls because the determinant is real analytic and is nonzero at a small temporal shift. The estimate holds on the invertible set for every permitted coisometry, so the row choice need not itself be continuous.

The smooth helical family with the [marked noncommuting widths](thermal_resonance_noncommuting_fibers.md) fits this neighborhood after decreasing its radius, amplitude and width constants. On each full four-angle fiber, $\int G_3\,d\mu_\beta\le C\int p\,d\mu_\beta$: on the fixed outer annulus the gap is at least $c/N$ and the four-dimensional counting estimate gives $p\ge c'G_3$, while the marked log-Hessian estimate assigns the annulus a fixed fraction of the compensated mass. Both proofs apply with the period-three amplitude set to zero. Keep the full holonomy ball when shrinking transverse widths for the winding argument. Integrating (3) bounds every actual mixed positive coefficient at unit strength uniformly in its fiber vacuum units by coefficient positivity; a bounded gauge test costs its supremum norm. On the union of the fixed rotations each rotated integral is bounded by $C_{r'}$ times the vacuum mass of its tube, and the unrotated tube belongs to the union. The upper bound in units of the union's own vacuum mass is at most $m C_{r'}$. Thus the same smooth-centered domain supports the first-moment bound and every prescribed-pair divergence. The unrestricted normalized first source integral remains open.

Signed by OpenAI Codex, independent calculation `source_review`.
