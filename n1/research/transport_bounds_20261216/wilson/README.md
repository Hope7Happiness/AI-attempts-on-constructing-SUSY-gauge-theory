# Full Wilson source bounds up to the moving one-loop edge

16 December 2026. Human operator Li Botao. Proof and checks by OpenAI
Codex GPT-6 `/root/wilson`. [Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
`november-majorana-source-pressure-20261201`, Wilson–Majorana C14,
C18 and B08. All relative source links refer to main
`26b129885a391399e506eb9781f6badb5f4d6e26`.
We address the absolute-to-signed comparison, the full physical
mean polynomial and the simultaneous cost of many separated rows
in a specified negative mass interval. This interval excludes the
required physical Ward signal at fixed positive separation.

## 1. Results on the original measure

Use [the dual Gaussian estimate](../../chiral_flow_20261216/wilson/dual.md),
[its first estimate §§1,5](../../chiral_flow_20261216/wilson/README.md)
and [moving exclusion §§1–3](../../november_majorana_transfer_20261201/wilson_moving_exclusion_dec15.md).
Thus the original gauge integral is $d\mu_{\rm g}=e^{-S_W/g^2}dU$
with periodic fundamental links on the $N^4$ torus and product
probability Haar. Let $\beta=4/g^2$ with $\beta/\log N$ in a fixed
compact positive interval. Work at any of the sixteen real spin
signs $\eta$, including thermal time and periodic space. Keep
$p_\eta=\operatorname{Pf}(-C D_W^\eta(m))/\operatorname{Pf}(C)$,
$Z_\eta=\int p_\eta d\mu_{\rm g}$, the negative exponent, all
twelve components per site and the original source ordering. Use

$$
 \alpha_*=2G_0+4I_W,\quad
 \epsilon=g^{2/17},\quad c'=\alpha_*-C_*\epsilon,\quad
 h_0=c'g^2,\quad d=\epsilon g^2,\quad b=m+h_0-d .
$$

Here $C_*$ is the fixed box-loss constant of the dual estimate.
The entire interval below includes both endpoints,

$$
          -\alpha_*g^2+(C_*+1)g^{2+2/17}\le m\le0.                 \tag{1}
$$

For large $N$ put $\delta_N=N^4\exp(-c\epsilon^7/g^4)$ with
sufficiently small fixed $c>0$ and $A_N=(1+\delta_N)/(1-\delta_N)$.
Constants denoted $C_i$ below are independent of the rows, their
number, the spin signs, $N$ and the mass in (1).

For any matrix $F$ of possibly link-dependent source rows, use the
ordered Berezin polynomial $P_m$ on these rows. Its empty
coefficient is $p_\eta$, and
$\|P_m\|_t^2=\sum_I t^{|I|}|P_{m,I}|^2$ over all subsets for $t\ge0$.
Let $s_i(F)$ be its row matrix singular values, including zeros when
needed. The following estimate allows the number of sources to grow,

$$
 \boxed{\displaystyle
 \frac1{Z_\eta}\int\sup_{F,t}
 \frac{\|P_m\|_t}{
    \prod_i(1+4t^2s_i(F)^4/(b+d)^2)^{1/4}}\,d\mu_{\rm g}
 \le A_N .}                                                         \tag{2}
$$

The supremum can be taken pointwise over all finite matrices on the
original columns. In particular $1\le Z_{\rm abs}/Z_\eta\le A_N$
with $Z_{\rm abs}=\int |p_\eta|d\mu_{\rm g}$. The new estimate uses
the fourth powers of the singular values, permitting many small
physical rows even when the sum of their squared norms grows.
There is no positivity assumption at the unshifted field.

For $2h$ rows $r_i$, $0\le\tau\le1$, let $D$ be the minimum over
pairings of the sum of the **Euclidean** torus distances between
their respective supports, in lattice sites. A support distance is
the minimum over its two sets. Put $d_\tau=d+(1-\tau)b$.
Writing $J_{2h}$ for their ordered coefficient, we also obtain

$$
 \boxed{\displaystyle
 \frac1{Z_\eta}\int\sup_{h,r_i,\tau}
  \frac{e^{\tau b D}|J_{2h}|}{
   (C_1/d_\tau)^h
   \prod_{i=1}^{2h}
        \min(\|r_i\|_2,\,g\sum_x\|r_i(x)\|_2)}
       \,d\mu_{\rm g}\le A_N .}                                     \tag{3}
$$

Omit zero rows from the supremum since any such list vanishes.
For point rows the cost per pair is $C_1g^2/d_\tau$, bounded
independently of the cutoff when $b\ge c_1g^2$ and $\tau<1$ are
fixed in this sense, and at most $C_1/\epsilon$ throughout (1).
There is no factorial cost, even at full saturation. All suprema
can use countable dense sets for each support choice, ordering and
size. Both bounds allow any gauge spectator of modulus at most one.
Section 5 treats exact gauge histories, all contacts and fixed radii.

## 2. Shifted fields and arbitrary Euclidean weights

Use the box partition of the dual estimate, $\rho=\epsilon^{-2}$,
$R=\lfloor K_0\sqrt\epsilon/g\rfloor$. On the event $\Omega_S$ of
exactly the indicated failed boxes let $P_S$ project on their
$n_S$ sites and $D_S=D_W^\eta(0)+h_0P_S$. Denote by $p_{\eta,S}$
the shifted multiplier at $m$. For the good event $G=\Omega_\varnothing$
we use the following inputs,

$$
 \begin{split}
 p_{\eta,S}&>0\quad\text{on }\Omega_S,\\
 K+h_0P_S+2\rho D_S^\dagger D_S
    &\ge(h_0-2\rho h_0^2)1,\qquad K=\operatorname{Re}D_W^\eta(0),\\
 \sum_{S\ne\varnothing}
 e^{A_0 g^2\epsilon^{-2}n_S}
 \int_{\Omega_S}p_{\eta,S}d\mu_{\rm g}
 &\le\delta_N\int_G p_\eta d\mu_{\rm g}.                            \tag{4}
 \end{split}
$$

The last estimate is for any required fixed $A_0$, for all sufficiently
large $N$. To spell out the changes to moving exclusion (4), the
box failure probability in the dual proof is at most
$e^{-c_2\epsilon^5 n_B}$ for a box with $n_B$ sites. Its log
saving dominates every fixed multiple of $g^2\epsilon^{-2}n_B$
since $g^2\epsilon^{-7}=\epsilon^{10}$. The shift guarantees the
form in (4) for every assignment inside covered boxes when the
exterior boxes pass. The log variation $C_2\epsilon^{-2}$ per
chord is below $\epsilon^{-3}$ as required. The union bound for
passage and the sum of subsets use
$\epsilon^5R^4\ge\epsilon^7/(16g^4)$, with
$\epsilon^7/g^4$ dominating $\log N$. These are precisely the
inputs for the conditional integral comparison in that §3.
At $b=0$ its inverse estimate still has the unused $d/4$ reserve,
and positivity follows by increasing $m$ as there. No step of (4)
uses a nonzero winding exponent. Taking the determinant cost for
removing the shift there gives
$Z_\eta\ge(1-\delta_N)\int_G p_\eta d\mu_{\rm g}>0$.

Here we improve the tilt geometry and local cost. The donor
[WilsonFrame, inc, lap_factor, diff_skew and spin_star, lines 20–70](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L70)
uses unitary shifts commuting with spin, Hermitian Clifford
generators and the kinetic identity
$2K=\sum_\mu(1-T_\mu)^*(1-T_\mu)$.
For the adjoint shifts with the indicated seam signs these hold
by orthogonality and action on separate indices. The zero-mass
operator is the donor's $1+H_0$. Its two oriented hopping terms per
axis are $-(1-\gamma_\mu)T_\mu/2$ and
$-(1+\gamma_\mu)T_\mu^*/2$. Nothing about an overlap determinant
is used.

Let $\psi$ be any real 1-Lipschitz function on the continuous flat
torus of side $N$ with Euclidean distance. Average its periodic
lift against a smooth nonnegative probability density supported
in the radius $g^{-1}$ ball, rescaled from a fixed unit ball
density, to get $\psi_0$. Then
$\|\psi_0-\psi\|_\infty\le g^{-1}$, $|\nabla\psi_0|\le1$ and
$\|\nabla^2\psi_0\|_\infty\le C_3g$. The last bound follows by
differencing a directional derivative of the convolution kernel
against translates of $\psi$, using the derivative's $L^1$ norm.
Set $\phi=\tau b\psi_0$ on sites and
$T=e^\phi(D_S+m)e^{-\phi}=D_S+m+E$.

We have $\|E\|\le4(e^{\tau b}-1)\le C_4g^2$ by the two
orthogonal projections on each axis. More precisely, for unit $v$,

$$
 \left\|Ev+\tau b\sum_\mu\gamma_\mu(\partial_\mu\psi_0)v\right\|
  \le C_5 b\left(g+b+\langle v,Kv\rangle^{1/2}\right).             \tag{5}
$$

Indeed the forward and reverse hopping multipliers minus one
are $\mp\tau b\partial_\mu\psi_0+O(bg+b^2)$ by Taylor's bound.
Replacing both shifts on $v$ by identity in these linear terms
costs at most $C_6 b\langle v,Kv\rangle^{1/2}$ by the kinetic
identity. The difference of the two spin projections gives
$-\gamma_\mu$. The norm of the leading multiplication is at
most $\tau b$ since the square of the Hermitian Clifford sum is
$|\nabla\psi_0|^2$ pointwise.

If $\|Tv\|\le d_\tau/2$ then $\|D_Sv\|\le C_7g^2$ and
$\langle v,Kv\rangle\le C_7g^2$ by the real part. Consequently

$$
 \begin{split}
 \operatorname{Re}\langle v,Tv\rangle
 &\ge h_0+m-2\rho h_0^2-2\rho\|D_S v\|^2-\tau b-C_8 bg\\
 &\ge d_\tau-C_9(\rho g^4+g^3)>d_\tau/2 ,
 \end{split}
$$

since $(\rho g^4+g^3)/d=\epsilon^{14}+\epsilon^{15/2}$.
This contradiction proves $\|T^{-1}\|\le2/d_\tau$.

For $H=K+g^2 1$ there is also the bound

$$
             \|H^{1/2} T^{-1} H^{1/2}\|\le C_{10}g^2/d_\tau .        \tag{6}
$$

Indeed write $B=D_S+g^2 1$, $L=T-B$. The real part of
$H^{-1/2}BH^{-1/2}$ is at least one, giving
$\|H^{1/2} B^{-1} H^{1/2}\|\le1$ and both single-sided norms
at most $1/g$. Use
$T^{-1}=B^{-1}-B^{-1}LB^{-1}+B^{-1}LT^{-1}LB^{-1}$.
The weighted norm is at most $1+C_{11}+2 C_{11}^2g^2/d_\tau$
since $\|L\|\le C_{11}g^2$. This proves (6) because
$d_\tau\le h_0\le \alpha_*g^2$. The local
[return estimate §3](../../november_majorana_transfer_20261201/wilson_residual_inverse_dec13.md)
gives $\operatorname{Tr}P_S H^{-1}P_S\le C_{12} n_S$ and
$\|H^{-1/2}P_x\|\le C_{12}$ for each site. It integrates
$C n_S(N^{-4}+(1+s)^{-2})$ against $e^{-sg^2}$,
using $N^4g^4\to\infty$.

## 3. A common determinant for all ranks and all tilts

Introduce the complex scalar $z$ only to remove the shift. Set
$M_z=D_S+m-zh_0P_S$ and
$\Delta(z)=\det M_z/\det M_0$. Let $P_m(z)$ denote the undivided
source polynomial at $M_z$, so $P_m(1)=P_m$.
The two matrix choices below are $L_0=1$ and $L_0=H^{1/2}$.
For $A=L_0T^{-1}L_0$ and $R_0=L_0^{-1}P_S L_0^{-1}$ put
$U=1-zh_0 A R_0$. Then

$$
 \det U=\Delta(z),\qquad
 L_0 e^\phi M_z^{-1} e^{-\phi} L_0=U^{-1} A                         \tag{7}
$$

where the inverse exists. This follows by factorization since
$P_S$ commutes with the tilt. For $L_0=H^{1/2}$, (6) and the
return estimate give, on $|z|\le2$,

$$
 \|U-1\|_{\rm tr}\le C_{13} g^2 \epsilon^{-1} n_S=:M .
$$

For $L_0=1$ the same conclusion follows from the two factors
$T^{-1}H^{1/2}$ and $H^{-1/2}P_S$ with the first bounded by
$C_{10}g/d_\tau$ in norm and the second by $C\sqrt{n_S}$ in
Hilbert–Schmidt norm. In this case use the rank $12n_S$
for the trace norm, so a common bound is instead
$M=C_{14}g\epsilon^{-1} n_S$.
Both bounds are absorbed by (4) **with the following change**.
In the last line of (4) replace $g^2\epsilon^{-2}$ by
$g\epsilon^{-1}$. Indeed
$g\epsilon^{-1}/\epsilon^5=\epsilon^{5/2}\to0$,
and this changes only the last subset summation. All determinant
comparisons there still cost $C g^2\epsilon^{-2}n_S$.
In what follows use the larger $M$ for both choices.

As in [exterior restoration §§2–3](../../november_majorana_transfer_20261201/wilson_defect_exterior_dec13.md),
$|\Delta|\le e^M$, while
$\|\bigwedge^j U^{-1}\|\le e^M/|\Delta|=:Q$ for every $j$.
The product of the largest $j$ inverse singular values equals
the product of the other $12N^4-j$ largest direct singular values
divided by $|\Delta|$. Those direct values are at most one plus
the corresponding singular values of $U-1$.
The crucial point is that $Q$ occurs only once, including for
$L_0=H^{1/2}$, independently of $j$.

For (2) take zero tilt and $L_0=1$. Write
$W=F M_z^{-1} C^{-1} F^T$ at $\Delta\ne0$. The skew normal form
of $W$ consists of $2$ by $2$ blocks with paired singular values.
Its exterior polynomial in the tags has squared norm the product
of $1+t^2 s_i(W)^2$ once per pair, since unitary tag changes
act unitarily on each exterior degree. Thus

$$
 \|P_m(z)\|_t^2= p_{\eta,S}^2|\Delta|\det(1+t^2 W^* W)^{1/2}.
$$

This identity can also be seen by choosing a unit singular vector
$v$ and its orthogonal partner $\overline{Wv}/\|Wv\|$ in tag
coordinates. The skew form couples those vectors only to each
other by the singular equation. Iterate on the complement.
For each exterior degree $j$, put $a_i$ equal to the products
of $j$ distinct singular values of $F$, adding zeros to match
the column exterior dimension. In a singular value decomposition
of the two outside factors in $\bigwedge^j W$, the middle matrix
$B_j$ has norm at most $Q(2/(b+d))^j$ by (7) and unitarity
of $C$. Its squared row and column norms are bounded by the square
of this number. Therefore

$$
 \begin{aligned}
 \|\bigwedge^j W\|_{\rm HS}^2
 &=\sum_{i,k}a_i^2a_k^2|(B_j)_{ik}|^2\\
 &\le\tfrac12\sum_{i,k}(a_i^4+a_k^4)|(B_j)_{ik}|^2
 \le Q^2 (2/(b+d))^{2j}\sum_i a_i^4 .
 \end{aligned}
$$

Sum with weights $t^{2j}$ to bound $\det(1+t^2W^*W)$ by
$Q^2\prod_i(1+4t^2s_i(F)^4/(b+d)^2)$.
The factor $|\Delta|Q=e^M$ cancels the entire denominator.
By continuity of all undivided coefficients this gives the
bound at $z=1$ even at a kernel, with prefactor
$p_{\eta,S}e^{M/2}$. Summing (4) with the stated change gives
(2). For **only nonempty** coefficients the identical argument
may restrict the determinant expansion to degrees $j\ge2$
after squaring the squared norm of the nonempty part. Indeed
for $X=\det(1+t^2W^*W)$ the paired singular values give
$2(\sqrt X-1)\ge t^2\operatorname{Tr} W^*W$ by expanding their
single-copy product. Hence $(\sqrt X-1)^2=X-1-2(\sqrt X-1)$
is bounded by the sum from degree two onward. Thus (2) also holds with
the empty coefficient removed and the denominator replaced by

$$
          \left[\prod_i(1+4t^2s_i(F)^4/(b+d)^2)-1-\sum_i 4t^2s_i(F)^4/(b+d)^2\right]^{1/4}.     \tag{8}
$$

Use zero for the quotient when both sides vanish.

## 4. Euclidean matching for the full exterior algebra

For a skew $2h$ by $2h$ matrix of contractions $W$, denote by
$I$ a choice of $h$ rows and by $I^c$ its complementary list.
The identity with $\operatorname{sgn}(I,I^c)$ the sign of
concatenating the two increasing lists is

$$
 \operatorname{Pf}W=
 2^{-h}(-1)^{h(h-1)/2}
 \sum_{|I|=h}\operatorname{sgn}(I,I^c)\det W_{I,I^c}.
$$

In the permutation expansion of one determinant, interleaving
its two lists costs $h(h-1)/2$ transpositions. Each pairing
occurs $2^h$ times by choosing its first endpoints. Reversing
any pair changes both signs. The absolute sum of the displayed
prefactors is $\binom{2h}h/2^h\le2^h$.

Fix a split with supports $X_i$ on the first list and $Y_j$ on
the second. Relabel the second list so the diagonal minimizes
$\sum_i c_{ii}$ where $c_{ij}=\mathrm{dist}(X_i,Y_j)$. Choose
real numbers $v_j$ with $v_i-v_j\le c_{ij}-c_{ii}$.
Indeed, in the graph with arc $j\to i$ of this cost no directed
cycle is negative by minimality. Shortest distances from a new
origin with zero arcs to every vertex satisfy all inequalities.
The real 1-Lipschitz function

$$
                  \psi(x)=\min_j(\mathrm{dist}(x,Y_j)+v_j)
$$

on the continuous torus satisfies
$\inf_{X_i}\psi\ge c_{ii}+v_i$, $\sup_{Y_j}\psi\le v_j$.
The diagonal total is at least $D$. Apply §2. Weight the first
rows by $e^{-\phi}$ and the second columns by $e^\phi$ to
extract $e^{-\tau bD+2h b/g}$ from their product of norms.
This holds for site sums as well as Euclidean norms.
The charge inverse commutes with both weights.

For $L_0=H^{1/2}$ place $H^{-1/2}$ on each outside row or
column of the weighted determinant in (7). Before the scalar
weight cost each norm is bounded by

$$
           \min(g^{-1}\|r_i\|_2, C_{12}\sum_x\|r_i(x)\|_2)
$$

by the one-site return bound, including on the transposed side
since $C^{-1}$ acts unitarily at each site. Taking the norm
of the exterior product costs at most the product of those
norms. Using (6) for the middle exterior power yields

$$
 |\det W_{I,I^c}|
 \le Q e^{-\tau bD+2h b/g}(C_{15}/d_\tau)^h
                      \prod_i\min(\|r_i\|_2,g\sum_x\|r_i(x)\|_2).
$$

Sum the balanced splits and absorb $2^h e^{2h b/g}$ into
$C_1^h$. Let $f(z)$ be the undivided coefficient at $M_z$,
and write $B$ for the right side of the resulting Pfaffian
bound without $Q$. Then
$|\Delta(z) f(z)|\le e^{3M/2} p_{\eta,S} B$
on the disk by the shifted vacuum factor
$p_{\eta,S}|\Delta|^{1/2}$ and continuity. Since $\Delta(0)=1$,
[polynomial division (2)](../../november_majorana_transfer_20261201/wilson_defect_exterior_dec13.md)
with one divisor gives $|f(1)|\le e^{9M/2}p_{\eta,S} B$.
Explicitly the disk mean of $\log|\Delta|$ is nonnegative,
so the mean of its negative part is at most $M$. On circles
approaching radius two from below the maximum Poisson kernel
at one tends to three, giving the extra $3M$ in the log.
This uses no inverse of an unshifted singular field. Summing
by (4) proves (3). The same argument when $h=0$ follows
directly from the vacuum bound.

## 5. Physical blocks, contacts and growing rank

Use the [complete history (1)–(6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/41ca9f2222ed41fe1427d6cc2cf5f1f88b30477a/n1/research/stage45_interface_20261124/sources/complete_history_transport.md)
and [physical rows (21)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f8a66b7bac4860f046683220c4a23f2fb3bf5db2/n1/research/cliff40_20261126/15/b08_numerator_conditioning/sources/reflected_mass_full_sources.md).
In particular the normalized positive gauge kernels and forest
averages may be integrated on top of $d\mu_{\rm g}$ since (2) and
(3) already allow a supremum at fixed fine field. Disintegration
followed by taking variation of the retained marginal can only
decrease the bounds. This gives an integrated estimate, with
no division by a conditional signed density.

Let the original spacing be $a$, physical period $\ell=Na$,
and take any available levels $j$ of complete ternary blocks with
$R_j=3^j a$. The mean map for the entire level is
$F_j=\sqrt a\,R_j^{-2}Q_{j-1}\cdots Q_0$ on the full
$12(\ell/R_j)^4$ output slots, using the history's one-step
coisometries. Thus each row has norm $\sqrt a/R_j^2$.
For any stack $F$ of these levels, counted once each, or any
selection of their slots, put $R_{\min}=\min_j R_j$. Then

$$
 \begin{aligned}
  \left(\sum_i s_i(F)^4\right)^{1/2}
     &=\|F^*F\|_{\rm HS}
       \le\sum_j\|F_j^*F_j\|_{\rm HS}
       \le\sqrt{12}\,a\ell^2\sum_j R_j^{-6}
       \le\frac{\sqrt{12}\,a\ell^2}{(1-3^{-6}) R_{\min}^6}.
 \end{aligned}
$$

Partial row selection decreases the positive Gram. Put
$Y=48 t^2 a^2\ell^4/[(1-3^{-6})^2 R_{\min}^{12}(b+d)^2]$.
The full normalized gauge integral of the mean polynomial norm
is at most $A_N e^{Y/4}$ by (2). For the nonempty norm it is
at most $A_N(e^Y-1-Y)^{1/4}$ by (8) and the bound of each
elementary symmetric sum by the divided power of the sum.
At fixed $t$ this vanishes uniformly on (1) when
$a\ell^2/(d R_{\min}^6)\to0$. For instance at fixed physical period
and $R_{\min}\ge N^{-\gamma}$, any $0<\gamma<1/6$ suffices
since $d^{-1}=O((\log N)^{18/17})$.
This is a simultaneous estimate on every block of all such
levels. It concerns the physical mean part. The contact part
has its own radius cost.

For fixed coefficient radii $\rho_i$ use the sum of absolute
coefficients weighted by $\prod_{i\in I}\rho_i$.
In (3) set $\tau=0$, and for each mean row put
$w_i=\rho_i\sqrt{C_1a/(b+d)}/R_{j(i)}^2$.
The normalized integral of the nonempty mean part in this sum
is at most

$$
       A_N\left[\tfrac12\prod_i(1+w_i)+
                  \tfrac12\prod_i(1-w_i)-1\right]
       \le A_N\left[\cosh(\sum_i w_i)-1\right].
$$

This uses all even subsets, with no decrease of the radii.
In the complete history, the formal Gaussian noise has diagonal
covariance $c_{3^j} C^{-1}$ for $c_{3^j}=(1-3^{-j})/2$.
For $j<k$ its covariance is
$c_{3^j}3^{-(k-j)/2} C^{-1}(Q_{k-1}\cdots Q_j)^T$
as in the cited (6). The charges act on the proper retained levels.
Multiply the mean polynomial by the exact contact exponential
of that history. By submultiplicativity of the weighted coefficient
sum this adds a factor bounded by

$$
          \exp\!\left[
               \frac12\sum_{i<l}\rho_i\rho_l
               R_{j(i)}^{-3/2}R_{j(l)}^{-3/2}
                            3^{-|j(i)-j(l)|/2}\right].
$$

Indeed the skew quadratic exponential contains each unordered pair
once, every one-step map is a contraction, and $c_{3^j}\le1/2$.
This factor bounds also the absolute integral estimate when the
contact matrices depend on the gauge history.
For finitely many rows with physical sizes bounded below, at
fixed period the difference from the contact exponential times
the **original** empty coefficient tends to zero in normalized
gauge $L^1$ at rate $O(a/d)$. No such uniform assertion about
the contact cost for shrinking $R_{\min}$ follows here.

The fixed-size mean-source conclusion extends from the narrow
negative tube of the cited (22) to (1), yet it proves decoupling.

## 6. The boundary of the interval and local composite insertions

The numerator weight in (3) can be increased to
$\exp(\tau(b+d/2)D)$ after increasing $C_1$ by a fixed factor.
Indeed in (5) and its proof use $b+d/2$ in the tilt, still bounded
by $\alpha_*g^2$. The available gap becomes
$d_\tau-\tau d/2\ge d_\tau/2$. Thus $C_9(\rho g^4+g^3)$ is
negligible relative to this gap as well. In the matching proof
the smoothing cost is now $\exp(2h(b+d/2)/g)$, again bounded by
a fixed base to the power $h$. The same conclusion for (3)
follows with the original denominator scales $d_\tau$ by
doubling the inverse constants. This refinement is not used
for the sharp prefactor in (2).

For $3\mid N$, $\beta=4\log N$ and $t=N/3$ use the two original
physical Ward readings and their differences of
[curvature endpoint §4](../../november_majorana_transfer_20261201/wilson_curvature_endpoint_dec16.md).
Each single-history term uses two gluino rows at time separation
at least $t-2$, with clovers bounded by compactness. Including all
spatial sites, placements, spin sums, weights and inverse powers
of $g$, the sum of their absolute prefactors is bounded by a
fixed power of $N$ since $g^{-2}=\log N$.
With $\tau=1$ the preceding bound gives for a fixed $p$

$$
 \max\!\left(\frac{N^9|\widehat\delta_t|}{Z_N^2 g^4},
             \frac{N^{10}|P_t|}{Z_N^2 g^4}\right)
       \le N^p e^{-2(b+d/2)(t-2)}\longrightarrow0
$$

uniformly in (1), including $b=0$. Each product has two
independent integrations. The exponent dominates $\log N$
since $Nd/\log N\to\infty$.

The [point estimate (9)](point.md) by OpenAI Codex GPT-6
`/root/wilson_review` removes the remaining power loss per site in
(3), possibly increasing the fixed $C_*$. Here is a consequence
using its stated exponent $\tau b$. Include in the original
integral an exponential $e^V$ of a sum of Grassmann monomials
$V=\sum_\alpha v_\alpha(U)\prod_{j=1}^{2h_\alpha}\lambda(r_{\alpha j})$
in a prescribed order. Here $V$ denotes only the insertion,
the sums are finite, and the point rows have norm at most one.
Allow also scalar terms. Define the budget

$$
                  B=\sup_U\sum_\alpha C_2^{h_\alpha}|v_\alpha(U)|
$$

with $C_2$ of (9), and denote the resulting partition by $Z_\eta(V)$.
All signs in $V$ may be complex. At fixed gauge field expand
$e^V$ before integration. For each term use the common scalar
supremum in (9) at $\tau=0$ and each of the actual ordered point
rows, without contracting them separately. Thus

$$
 \left|\frac{Z_\eta(V)}{Z_\eta}-1\right|
        \le A_N(e^B-1).
$$

In particular there is a cutoff-independent zero-free ball
$B\le\log(5/4)$ for large $N$ since $A_N\le2$.
Additional prescribed point rows, $2h$ in number, and bounded
gauge spectators have absolute undivided coefficients integrated
against $d\mu_{\rm g}$ and divided by $|Z_\eta(V)|$ at cost at
most $2 A_N e^B C_2^h$ throughout this ball. To see the effect
on separation, suppose each inserted monomial is supported on one
site, with gauge coefficients otherwise arbitrary. Any matching
of the enlarged list induces one of the external list at no
larger total length. Join the internal endpoints at each site in
pairs at cost zero, then contract the resulting paths and discard
cycles. The triangle inequality applies to every such path.
Therefore the last cost also carries $e^{-\tau bD}$ for point
external rows. This includes local mass and local four-gluino
insertions with bounded **total** budget. It gives no fixed
nonzero radius for an unscaled mass at every site as $N$ grows.

Control at a mass supporting the required separated signal,
the critical composite normalization and the full blocking
norm remain open. This is restricted C14 and C18 evidence.

Run `python3 -I -B check.py` in this directory.
The 18,512 checks address finite algebra, optimization, source
saturation and parameter arithmetic. They do not perform the
interacting integral.

Signed by OpenAI Codex GPT-6 `/root/wilson`, under Li Botao.
