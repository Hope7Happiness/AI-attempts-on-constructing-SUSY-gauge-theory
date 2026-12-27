# Four missing plus columns on the periodic magnetic torus

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6.
Input main **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1**.
This is a local estimate for the nonvanishing question in
[Sector (1)](gap_sector_dec27.md), beyond D08, D09 and F05.
The physical ensemble is unchanged. The auxiliary geometry is P of
[Vacuum energy §1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md),
with periodic spin and the single magnetic flux $b_{12}=1$.

## 1. Smooth connection and lattice lifts

Use coordinates divided by the side, so the auxiliary torus has side one.
Take the flat adjoint bundle with holonomies
$\operatorname{diag}(1,-1,-1)$ and $\operatorname{diag}(-1,1,-1)$
on the first and second circles and identity on the others. In a ball of
radius $2R<1/4$ strictly inside the coordinate cube use the clutching
construction of [Thermal charge one](../overlap_adjoint_20261205/thermal_charge_one.md),
in its anti-Hermitian connection notation. Take one orientation of the unit
quaternion $g$ of the displacement, radius $r$ and scale $\rho>0$.
The two potentials in the inner and outer frames are
$$
 \frac{r^2}{r^2+\rho^2}g^{-1}dg,\qquad
       -\frac{\rho^2}{r^2+\rho^2}(dg)g^{-1}.
$$
Cut off the outer potential as there between $R$ and $2R$, outside the
clutching annulus. Extend by the flat connection. The new bundle has the
same obstruction to lifting on the two-tori. The local change in adjoint
Dirac index has absolute value four. Indeed the index density outside the
ball is zero and the difference is the integral for the clutched sphere.
The adjoint roots are $0,2z,-2z$ for fundamental roots $z,-z$, giving
degree-four character $4z^2=-4c_2$. The flat starting bundle has index zero.
The opposite-duality curvature in the new connection has sup norm at most
$C_R\rho^2$ by the radial calculation in Thermal charge one.

For a uniform coercivity estimate take an open rectangle in coordinates
three and four missing the projection of the ball, times the first two
circles. Let $s>0$ be its volume. Each color is antiperiodic on at least
one of these circles. If $\nabla$ is the covariant derivative and $v$
a spinor, Fourier expansion gives $\pi\|v\|_{2,\rm cyl}\le\|\nabla v\|_2$.
The scalar Poincaré inequality for $|v|$ and
$|d|v||\le|\nabla v|$ give
$$
 \sqrt{s}\int |v|\le(3/2\pi)\|\nabla v\|_2,\qquad
 \|v\|_2\le\frac{1+3/\sqrt{s}}{2\pi}\|\nabla v\|_2 .
$$
For the Weyl spin seeing the small component the square of the Dirac
operator in norm is at least
$\|\nabla v\|_2^2-C'_R\rho^2\|v\|_2^2$. Choose $\rho$ once so this is
at least $\|\nabla v\|_2^2/2$. Reflect coordinate three if necessary.
Thus for this fixed connection precisely four orthonormal complex zero
columns can be chosen and they are all in plus spin.

For side $n$ in lattice sites sample parallel transport on the edges.
In the exterior use the fixed covering frames of P. The new transition in
the annulus lifts to the displayed $SU(2)$ transition, so choose either
chart at every interior vertex in their overlap, using that transition
on changes of chart. For edges shorter than a Lebesgue number use a common
chart, converting at the two vertices. Repeat the construction on the
cover by the constant conjugations of P. Their commutator is central.
On a small plaquette the vertex changes telescope in a common lift.
This gives actual links of P with plaquette chords at most $C n^{-2}$,
including through the seams. No fundamental periodic lift of the magnetic
bundle on the torus was used.

## 2. The varying terminal projection

Let $U$ differ from these links by at most $n^{-4}$ per link in chord.
All estimates below are uniform on this set and for every depth $N\ge1$.
Use the original fixed ratio $L$, the smooth comparison of accumulated width
$M=L^N$ in [Bands (1)–(5)](../overlap_adjoint_20261205/overlap_occupied_bands_dec24.md),
and write $H=P_M(U)$ for its occupied projection. Here the terminal
repair is inactive. With the stationary displacement
$C_0=(1-H)G_0H$ of
[Stationary (1)](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md)
let $F$ be the orthogonal projection onto $(1+C_0)\operatorname{ran}H$.
In particular $F$ respects quaternionic pairing. The criterion for the
terminal weak chart will be checked in the pair estimate.
For a matrix let the absolute bound mean the larger maximum of its
absolute row and column sums. In these bounds,
$$
 \|C_0\|\le C_L n^{-2},\qquad
 \|F-H\|\le C_L n^{-2}.
 \tag{1}
$$
Indeed the stationary rows have a common exponential bound, start at
one curvature and have at most two curvatures. A full-period label of
Stationary §3 can have a bounded value of its Lie coordinate $k(U)$
without being small. Its recorded radius is $n$, so all terms with
such a label together cost at most $C_L e^{-c_L n}$ at a smaller rate.
Every other curvature costs at most $C n^{-2}$. On the filled space
the new Gram matrix is $1+C_0^*C_0$. Insert its Neumann inverse between
$(1+C_0)H$ and its adjoint. This also gives (1) with a fixed positive
exponential rate depending on $L$.

For $M>1$ the transported free involution of Bands §3 squares to one
up to $C n^{-2}$ in the absolute bound with a fixed exponential rate
by the path-swap estimate. The inverse square root series then shows
that $H$ differs by $C n^{-2}$ from the transported free projection.
The perturbation of the sampled transports contributes at most
$C n^{-4}$, by the first path moment. In particular (1) and the
bounds on $H$ require no differentiability of the perturbation.
The constant for $H$ is independent of $L$.

Write $P_\pm$ for the spin projections of
[Words §1](../overlap_adjoint_20261205/overlap_occupied_words_dec24.md).
For this paragraph consider the auxiliary matrix
$$
    P_+F+P_-(1-F).
    \tag{2}
$$
It equals $\tfrac12(1+\Gamma(2F-1))$, with chirality $\Gamma$.
It is normal and its squared absolute value commutes with $\Gamma$.
Its free symbol has singular value
$(1+v_M\cdot v_M)^{-1/2}\ge c|p|$ on the centered real cube by Bands,
with $p$ the momentum. At zero its value is zero and the first derivative
is $\mathrm i\gamma_\mu/2$ because $M\theta_M=1$ in the smooth comparison.
Hence on smooth sections $v$, sampled by $J_n v(o)=n^{-2}v(o/n)$
in the site frames, the matrix in (2), denoted here by $D_F$, satisfies
$$
 \left\|D_FJ_n v-\frac1{2n}J_n(\gamma^\mu\nabla_\mu v)\right\|_2
              \le C_{L,v} n^{-2}.
 \tag{3}
$$
For its adjoint the continuum operator is replaced by its adjoint.
Indeed a transported sample has constant term $v$ and a first derivative
along the displacement divided by $n$, with error bounded by the square
of the path length times $C_v n^{-2}$ before the sampling factor.
The exponential tails outside a fixed chart and (1) satisfy the same
bound. This argument includes sequences of widths tending to infinity.

For a fixed smooth cutoff $\chi$ inside a trivializing chart, extend
$\chi u$ by zero in the local frame to the integer lattice. Denote the
unscaled coordinate forward differences there by $\nabla_{\rm lat}$.
The symbol bound, Plancherel and the first path moment imply
$$
 \|\nabla_{\rm lat}(\chi u)\|_2
      \le C\big(\|D_Fu\|_2+n^{-1}\|u\|_2\big).
 \tag{4}
$$
In detail, commute the cutoff through $D_F$ at cost $C/n$, replace
transport by the identity at cost $C/n$ in the chart, and apply the
free estimate. A fixed margin beyond the cutoff pays the tails.
For $n$ sufficiently large after $L$ the term in (1) is bounded by
$n^{-1}$ with constant one. The constant in (4) can be fixed
independently of the depth, $L$ and the subsequent letter weight.

## 3. Exactly four small directions

Every sequence of unit columns $u$ with $\|D_Fu\|_2\le C/n$
has a strongly convergent subsequence of the extensions of $n^2u$
in $L^2$ in the charts. Indeed (4) bounds the physical first derivatives
of the multilinear interpolations in $L^2$ and their distance to the
step functions by $C/n$, as in
[Singular values (2)](../overlap_adjoint_20261205/smooth_thermal_singular_values.md).
The finite atlas and smooth transitions preserve inner products in the
limit. If $n\|D_Fu\|_2\to0$, testing on smooth samples by the adjoint
of (3) puts the limit in the continuum kernel.

On minus spin the minimum singular value is therefore at least $c/n$.
Also the fifth singular value counting both spins is at least $c/n$.
Otherwise five orthogonal unit columns would have orthonormal limits
in dimension four. The constants can be chosen from the fixed continuum
spectral bound, independently of $L$ after a delay depending on $L$,
by the same argument using weak lower semicontinuity on (3).
For plus spin (3) applied to the four zero sections gives a
four-dimensional test space with norm ratio at most $C_L/n^2$.
A singular value in $(0,1)$ occurs in both spin blocks. Indeed if
$P_+FP_+u=c^2u$ on plus spin, $0<c<1$, then $P_-Fu$ has norm
$c\sqrt{1-c^2}\|u\|$ and satisfies
$P_-(1-F)P_-Fu=c^2P_-Fu$ by $F^2=F$. These are the two diagonal
blocks of $D_FD_F^*$. Consequently for all sufficiently large $n$
the four singular values below $c/n$ are **exactly zero** in plus.
Writing $E$ for their space and $P_E$ for its orthogonal projection,
$$
 E=\operatorname{ran}P_+\cap\ker F,\quad
 \operatorname{ran}P_-\cap\operatorname{ran}F=0,\quad
 P_+:\operatorname{ran}F\longrightarrow\operatorname{ran}P_+\ominus E
     \ \text{is bijective}.
 \tag{5}
$$
This proof needs no comparison of topological charges between a coarse
field and its microscopic conditional histories.

## 4. Bounds on each site and on the reduced inverse

For the integer-lattice Fourier transform, Cauchy–Schwarz with weights
$|\hat p|,|\hat p|^{-1}$ gives
$$
 \|\chi u\|_\infty\le
 \left(\int_{[-\pi,\pi]^4}\frac{d^4p}{(2\pi)^4|\hat p|^2}\right)^{1/2}
           \|\nabla_{\rm lat}(\chi u)\|_2,\qquad
       \hat p_\mu=2\sin(p_\mu/2).
$$
The integral is finite. A finite family of cutoffs equal to one on
smaller charts covering the torus, (4) and the lower bound on $E^\perp$
give
$$
       \|u\|_\infty\le C\|D_Fu\|_2\qquad (u\perp E).
 \tag{6}
$$
For each normalized continuum zero section $v$ take
$u=(1-P_E)J_n v$. By (3), $\|u\|_2\le C_L/n$ and
$\|u\|_\infty\le C_L n^{-2}$ by (6). For the four samples the Gram
matrix after projection tends to one, by convergence of the Riemann
sums. Its inverse square root gives an orthonormal paired frame
$E_n$ of $E$ such that for the frame $v$ of the four continuum sections
$$
     \|E_n-J_n v\|_2\longrightarrow0,\qquad
     \sup_o\|E_n(o)\|\le C_L n^{-2}.
 \tag{7}
$$
The second estimate does not require convergence in the sup norm of the
rescaled frame.

Let $X$ be the minus component of the inverse in (5), extended by zero
on $E$ and on minus spin. For every unit coordinate $e$,
$$
                      \|Xe\|_2+\|X^*e\|_2\le C .
 \tag{8}
$$
For $u$ a plus column orthogonal to $E$, the pairing of mixed singular
blocks gives
$\|u\|_2^2+\|Xu\|_2^2=\||D_F|^{-1}u\|_2^2$.
On minus the same formula with $X^*$ holds, with unit singular values
allowed. Here the inverse on $E$ is defined as zero. By normality (6)
bounds $|D_F|^{-1}$ from $\ell^2$ to $\ell^\infty$. Duality gives (8).
The constant in (8) can be chosen before the letter weight $h$.

## 5. Four factors for the missing columns

Take the plus wedge on the complement of $E$ in (5), denoted by
$\Omega_{+\ominus E}$ in the paired orientation of Words. Let $A(U)$ be
the determinant of the plus projection of $(1+C_0)$ from the paired
occupied basis of $H$ to this complement in paired frames. The matrix
is invertible and quaternionic. Its determinant is positive by polar
decomposition, since the unitary part is symplectic. All singular
values are at least $c/n$, by (5) and
$\|(1+C_0)u\|^2=\|u\|^2+\|C_0u\|^2$ on occupied columns. Thus with
$T=\bigwedge(1+X)$,
$$
 \begin{aligned}
 A(U)&\ge(c/n)^{6n^4-4},\\
 \bigwedge(1+C_0)\Psi_H&= A(U)T\Omega_{+\ominus E},\qquad
 \langle\Omega_+|T=\langle\Omega_+|.
 \end{aligned}                                                        \tag{9}
$$
For any ordered list $W$ of $k$ coordinate slots from the excitation algebra of
[Startup (1)](../overlap_adjoint_20261205/overlap_occupied_startup_dec24.md)
a creation on a column projected by $1-H$ and a removal on a column
projected by $H$ conjugate under $T^{-1}(\cdot)T$ by $1-X$ and $1+X^*$
respectively. Their new norms are bounded by a constant $C_*$ by (8)
and the common absolute bound on $H$. An $E$ component of a creation
has norm at most $C_L n^{-2}$ by (7), since $P_E X=0$.
In a matrix element from $\Omega_{+\ominus E}$ to $\Omega_+$,
the count of creations in $E$ minus removals there must equal four.
Expand the creations into their $E$ components and complements,
leaving removals together. Even if there are removals, fewer than
four such creations cannot contribute. Hence
$$
 \frac{\big|\langle\Omega_+,W\bigwedge(1+C_0)\Psi_H\rangle\big|}{A(U)}
    =\big|\langle\Omega_+,T^{-1}WT\Omega_{+\ominus E}\rangle\big|
    \le C_L n^{-8}(2+2C_*)^k .
 \tag{10}
$$
For general columns multiply the bound by the product of their
$\ell^1$ norms. Indeed sum the choices of subsets with at least four elements
and keep the small bound on just four, using $C_*$ for the others.
Take $h>2+2C_*$ in the original choice of constants. The factor
$n^{-8}$ is available on **every** error in the excitation norm. It
cancels the full pair of root counts. Smallness of the unreduced
determinant does not enter its relative error.

For precisely four slots only the term with four creations in $E$
survives. Each projected creation on a column $u$ then uses
$E_n^*(1-H)u$. The difference from $E_n^*u$ has operator norm
at most $C_L n^{-2}$ by (1) and $F E_n=0$. In particular its
$\ell^2$ norm over the incident site coordinate for each fixed zero
column is at most $C_L n^{-2}$. This last statement will be used
after summation over roots.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
