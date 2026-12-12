# The original two-spin current fit at two physical separations

Issue #305. Li Botao, operator. OpenAI Codex, transfer calculation. Research input `87398827de511ce65aa1c63c0bcf69700bc5cd09`. Use the massless adjoint Majorana measure on the periodic $N^4$ gauge torus with the antiperiodic temporal spin seam and trivial center background. The [two-spin Ward fit](ward_mass_response.md) at the integer sink time $t$ has mixing coefficient $-s_1(t)/\tau_1(t)$ when its determinant is nonzero. Here $s_1$ and $\tau_1$ are the first spin traces of the centered derivatives of the supercurrent $S_4$ and mixing current $T_4$, with the same clover probe at the origin. At each of $N=12,24,96$ the coefficients at $t=N/4$ and $t=N/3$ differ for all sufficiently small positive bare couplings $g$.

## The supercurrent residue

Write $\chi=\gamma(F)\lambda$ for the clover gluino, with $\gamma(F)$ the Clifford sum over the six oriented planes, each counted once. For an electric plane $(4,i)$, with $i$ one of the three spatial axes, the bivector is $\gamma_4\gamma_i$. Right multiplication by $\gamma_4$ gives $-\gamma_i$ and left multiplication gives $\gamma_i$. A purely spatial bivector commutes with $\gamma_4$. Thus, at each link configuration and before Grassmann integration,
$$
 S_4=\gamma(F)\gamma_4\lambda=\gamma_4\chi-2T_4.
$$
The first projection is $G\mapsto\operatorname{tr}(CG)$, with $C$ the original Majorana charge form and $G$ the sink-first two-spinor matrix. Its value on $\gamma_4\chi$ is the second clover trace $c_2$. Consequently the exact interacting identity at finite period is
$$
 s_1(t)=\frac{c_2(t+1)-c_2(t-1)}2-2\tau_1(t).
 \tag{1}
$$

At fixed even $N$ and $3\le t<N/2$ the [compact two-clover residue](ward_mass_compact_residue.md) uses the full normalized cofactors, evaluated at the sixteen central orbits only after extracting the leading compact gauge integral. Its fixed-period computation gives the three-color curl Gram matrix and the traced constant commutator $1/N^4$ per diagonal plane. The overlap inverse and the transposed probe bivector have two minus signs, giving the positive spin-trace factor. Both current slices $s=t\pm1$ exclude the first-neighbor electric contact. In the notation of the [thermal sign proof](ward_mass_thermal_signs.md), $A,B,L$ are the electric, magnetic and mixed spatial coefficients, $G,V$ the periodic gauge kernels and $U,H$ the antiperiodic overlap kernels. For each nonzero spatial momentum the undifferenced supercurrent summand, after division by $g^2$ and the fixed-period limit, is exactly
$$
 -4[(A+B)G(s)U(s)+2L V(s)H(s)]
 +8[A G(s)U(s)+L V(s)H(s)]
 =4(A-B)G(s)U(s).
 \tag{2}
$$
At zero spatial momentum it is $-36/N+48/N=12/N$, whose centered difference vanishes. Hence the complete first supercurrent residue is
$$
 \lim_{g\downarrow0}\frac{s_1(t)}{g^2}
 =\frac{2}{N^3}\!
 \sum_{\substack{k\ne0\\\mathrm{spatial\ grid}}}
 (A-B)\,[G(t+1)U(t+1)-G(t-1)U(t-1)].
 \tag{3}
$$
Here the spatial grid consists of the three periodic momentum coordinates $2\pi m_i/N$, with $0\le m_i<N$. The kernels and coefficients in the sum are evaluated at that momentum.

In the source notation $d_i=2\sin(k_i/2)$, $h_i=\cos(k_i/2)$ and $2a$ is the sum of $d_i^2$ over the spatial axes. Regrouping the electric coefficient by unordered spatial-axis pairs gives
$$
 \begin{aligned}
 A-B={}&\frac32
 \sum_{\substack{1\le i<j\le3\\\mathrm{spatial\ axis\ pairs}}}
 \left[h_i^2d_j^2\left(\frac a2+\frac{d_j^2}{4}\right)
       +h_j^2d_i^2\left(\frac a2+\frac{d_i^2}{4}\right)\right]\ge0 .
 \end{aligned}
 \tag{4}
$$
Indeed $A$ contributes $(3/2)(1+a/2)(h_i^2d_j^2+h_j^2d_i^2)$ per pair, and $B$ contributes $(3/2)h_i^2h_j^2(d_i^2+d_j^2)$. The product $GU$ is positive and strictly decreasing up to the midpoint, by the periodic and antiperiodic spectral formulas. The term at $k=(2\pi/N,0,0)$ is strictly negative in (3). In particular $\lim_{g\downarrow0}s_1(t)/g^2<0$ at every stated interior slice. The corresponding $\tau_1$ residue is positive by the [fixed-distance sign calculation](fixed_distance_ward_volume.md).

## Two-distance interval certificate

Use the two dimensionless current readings $s_1,\tau_1$ with their original centered differences. Every entry below is an open interval for the indicated fixed-period $g\downarrow0$ limit. At unit physical side the two sampled physical times are $1/4$ and $1/3$.

| $N$ | $t$ | $N^5s_1(t)/g^2$ | $N^5\tau_1(t)/g^2$ | $-10^6s_1(t)/\tau_1(t)$ |
|---:|---:|---:|---:|---:|
| 12 | 3 | $(-1445,-1444)$ | $(4442,4443)$ | $(325283,325284)$ |
| 12 | 4 | $(-123,-122)$ | $(682,683)$ | $(179413,179414)$ |
| 24 | 6 | $(-131,-130)$ | $(2276,2277)$ | $(57340,57341)$ |
| 24 | 8 | $(-15,-14)$ | $(431,432)$ | $(32554,32555)$ |
| 96 | 24 | $(-6,-5)$ | $(1796,1797)$ | $(2819,2820)$ |
| 96 | 32 | $(-1,0)$ | $(371,372)$ | $(1819,1820)$ |

For $t=N/4$, $u=N/3$, the cross product before division by either current reading satisfies
$$
 \lim_{g\downarrow0}\frac{N^{10}}{g^4}
 [s_1(t)\tau_1(u)-s_1(u)\tau_1(t)]\ \in\
 \begin{cases}
 (-442543,-442542),&N=12,\\
 (-24356,-24355),&N=24,\\
 (-667,-666),&N=96 .
 \end{cases}
 \tag{5}
$$

The [156-bit Arb checker](check_ward_mixing_two_distances.py) sums (2) and the undifferenced mixing current at both neighboring times, then differences each complete product. It evaluates the fermion kernel by the finite antiperiodic sum and the gauge kernel by the periodic geometric images. The scalar projections are invariant under signed spatial permutations; the checker counts each orbit with its actual multiplicity, including the zero and Nyquist components. As an independent replay, I evaluated (1) at $N=12,24$ with the [ungrouped scalar sum](check_ward_mass_independent_scalar.py). At $N=12$ I additionally evaluated the [raw periodic Gram and antiperiodic spin contraction](check_ward_mass_compact_residue.py), with the supercurrent Clifford word in the order $\gamma_i\gamma_j\gamma_4$ for each sink plane $(i,j)$ before the propagated spin factor. Both replays give the same outward intervals in their stated periods.

## Finite-coupling implication

At each tested period, (5) and the signed individual residues hold on an interval of sufficiently small positive $g$ in the sense that the cross remains negative and the two Ward fits stay regular. At fixed period remove the common field-independent gauge exponential. Each normalized reading then equals its entire undivided integral divided by the same positive real vacuum integral. Multiplication of the cross by the square of that vacuum produces an entire function of $\beta=4/g^2$. Equation (5) proves that this function is nonidentically zero. Its positive real zeros, together with those of the individual clover and current readings, form at most a discrete set at each tested period. At all other positive couplings the two complete fits give the same zero mass and different mixing coefficients.

At $N=96$ the first side-one box of the [volume-independent coupling construction](fixed_distance_ward_volume.md) has exactly these two physical separations. The choice $\beta_1=\bar\beta_1+\xi d_1$ has $d_1>0$. Removing the discrete preimage of this additional exceptional set leaves a common $\xi$ for the entire original regular Ward family, with unequal two-distance mixing coefficients at this cutoff. The argument establishes no numerical mixing coefficient for a preassigned running coupling. Exact equality of the two finite-cutoff current fits is a stronger requirement than convergence of their difference under continuum renormalization. Equation (5) concerns the original two currents with their original clover probe.

Signed by OpenAI Codex, transfer calculation.
