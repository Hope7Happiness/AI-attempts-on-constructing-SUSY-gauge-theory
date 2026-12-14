# A second-order color cancellation for separated Wilson singlets

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Local invariant products

Keep [scaled spectators §1](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**.
Take $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval, periodic links
and spatial spin, antiperiodic time spin, and
$-cg^2<m\le 1/2592$ for fixed
$0<c<c'<2G_0+4I_W$. Keep the negative exponent,
charge division by $\operatorname{Pf}(C)$, the
signed Wilson–Majorana vacuum $P_m$, its full
integral $Z_m$ against $d\mu_\beta$ and
$q=(\log\beta)/\sqrt\beta$.

Let $O$ be the product of a fixed number of local
gauge-invariant polynomials of bounded lattice
diameter, degree and coefficients in canonical
gluinos and **unscaled** links and their conjugates.
In addition include $k$ site bilinears with bounded
spin coefficients and color contracted by identity.
Include them in the symbol $O$. The constant below
is independent of $k\ge0$. Allow all spatial and
temporal placements including repetitions.
Write $P_m[O]$ for the undivided insertion at fixed
links, and $\langle O\rangle_{\rm free}$ for setting
the links to identity and using the [ordered Wick rule
on the thermal lattice](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**. Then

$$
 \boxed{\displaystyle
 \frac1{Z_m}\int|P_m[O]-P_m\langle O\rangle_{\rm free}|\,d\mu_\beta
     \le C^{k+1}(1+k)^{k/2+C} q^2 .}                                 \tag{1}
$$

Here and below generic constants in inequalities
are separate from the charge matrix. The bound is
summable against $L^k/k!$ for every fixed $L$.
One may multiply the difference by any gauge
spectator of modulus at most one. In particular
no normalization by a signed conditional measure
appears in (1).

## 2. A color trace with two different endpoints

Use $A=\mathrm{chir}\, D_W(m)$ and
$G_{\rm f}=A_{\rm f}^{-1}$ at identity links.
Write $K(z,y)=Q_y(z)\chi_y(z)G_{\rm f}(z,y)$
for the [geometric transport §§2–3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**,
$L_0=AK-1$, $X=A^{-1}-K$. The cutoff $\chi$
is one through radius $T=\sqrt\beta$ and zero
from $2T$ onward. Use $G\cap\mathcal A$ of scaled
spectators §3, the empty bad set intersected with
the geometric estimates. Write $\nu=|P_m|d\mu_\beta/Z_m$,
and in this section denote integrals on that
intersection by $\mathbb E$. Thus
$\mathbb E1\le2$ and the fixed-face mean square
chord is at most $C/\beta$ by scaled spectators (2),
also on the full $\nu$.

For $x,y$ put $r=1+\operatorname{dist}(x,y)$ in
periodic graph distance. Let $U_{yx}$ be the adjoint
transport from $x$ to $y$ along a deterministic
path of length at most $p r$, $p\ge1$.
Use the color trace $\operatorname{tr}_{\rm col}$,
leaving the spin block intact. We claim

$$
 \begin{aligned}
 \mathbb E\|X(x,y)\|^2 &\le C q^2,\\
 \mathbb E\|\operatorname{tr}_{\rm col}
                  [U_{yx}X(x,y)]\|
        &\le C(1+p^2 r^2)q^2 .                                       \tag{2}
 \end{aligned}
$$

All fixed block norms can use Hilbert–Schmidt
norms. For the first line use
[source sheets (7)–(10)](wilson_source_sheets_dec13.md)
**4f54bd96ef6f37a739c350ed0a904193f0ba70ca** at dimension zero with the
weights one on the two sites and zero elsewhere.
Their total squared autocorrelation mass is bounded
by $24^2$ since there are at most 24 slots. The
right spin factor $\mathrm{chir}\,C^{-1}$ in that
estimate is unitary and site diagonal.

For the second line use the completed identity of
[inverse moments §3](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**,

$$
             X=-K^\dagger L_0+ L_0^\dagger A^{-1} L_0 .
$$

The trace norm of the second term is at most
$C V q^2$ on the intersection. Indeed expand in
the eigenstates $u_i$ of $A$ of eigenvalue $\lambda_i$
and sum $\|L_0^\dagger u_i\|^2/|\lambda_i|$ as
in that proof. For nonnegative masses on $G$
the kinetic count through $t$ is also bounded by
$CVt^2$ using the gap as in scaled spectators (3).

We detail the use of translations in this section.
For any nonnegative block quantity at a fixed
displacement with spatial and temporal average at
most $D$ on the intersection, extend it by zero
outside the event that this **average** is at most
$D$, setting inverse expressions zero on singular
fields. Whenever the quantity translates with the
arguments, invariance of $\nu$ bounds $\mathbb E$
of the quantity at the specified pair by $2D$.
The event defining the boxes need not be invariant.
The time seam has only signs on the shifted spin
blocks, removed by their norms. For a matrix with
trace norm at most $CVq^2$, the sum of norms of
the blocks at any fixed displacement is bounded
by a fixed multiple of this trace norm. Indeed
use block polar duals times the displacement
permutation as a trace test. Thus the second term
costs $Cq^2$ even before the color contraction.

It remains to estimate $K^\dagger L_0$. At a
summation site $z$ write $a=1+\operatorname{dist}(z,x)$,
$b=1+\operatorname{dist}(z,y)$. The Wilson stencil
has eight neighboring shifts. For a neighbor $z'$
write $P(z,z')$ for the actual adjoint hop and
put

$$
                  D=P(z,z')Q_y(z')-Q_y(z).
$$

The free inverse identity cancels the onsite and
unchanged-hop parts since $Q_y(y)\chi_y(y)=1$.
The cutoff differences cost at most

$$
 \frac C{T}
   \sum_{\substack{z\ {\rm sites}\\ a\le 2T,\ T-1\le b\le2T+1}}
                     a^{-3} b^{-3}
                     \le C/T^3 ,
$$

using the free block decay in geometric §3,
$\sum_{a\le2T}a^{-3}\le C T$ over sites and
the exact seam sign on each hop. All remaining
terms are bounded by a fixed multiple of

$$
  \sum_{\substack{z\ {\rm sites}\\ a\le2T,\ b\le 3T}}
       a^{-3} b^{-3}
       \left|\operatorname{tr}\left[
                         U_{yx} Q_x(z)^T D\right]\right| .            \tag{3}
$$

The spin matrices and scalar cutoffs have already
been bounded here. The color matrices are real.
Geometric (5) at threshold one and (6), followed
by the translation argument, give

$$
      \mathbb E\|D\|^2\le C q^2,\qquad
      \mathbb E|\operatorname{tr}[Q_y(z)^T D]|
                           \le C(b^2+b^4 q^2)/\beta .                \tag{4}
$$

Indeed $b^2\le 9\beta$ in (3). For the difference
between the two first factors in the traces,

$$
 \left(\mathbb E\|Q_x(z)U_{yx}^T-Q_y(z)\|^2\right)^{1/2}
                  \le C(b^2+p^2 r^2)/\sqrt\beta .                   \tag{5}
$$

To see this, each path contributing to $Q_x(z)$
has length at most $C a$. The repeated point
masses add no links and the remaining widths sum
geometrically through the final distance. Likewise
the other length is at most $C b$. The two paths
to $z$ from $y$ differ by a loop of length at most
$C(b+p r)$ by the triangle inequality. If this
length is less than $N$, commute axis steps and
cancel backtracks, using at most the squared
length in faces. Take the triangle inequality
in mean square, using the single-face estimate and
unitary transport. The adjoint chord costs at most
twice the fundamental chord in operator norm.
If the length reaches $N$ the trivial bound is
covered by (5), since $\beta\le C\log N$.
Average over the two path choices.

Subtract the second trace of (4) inside (3).
The difference costs (5) times $C q$ by
Cauchy–Schwarz. On the summation range,

$$
 \begin{aligned}
 \sum_{z\ {\rm sites}}a^{-3}b^{-3}&\le C,\\
 \sum_{\substack{z\ {\rm sites}\\a,b\le 3T}}
                    a^{-3}b^{-1}&\le C(1+\log T),\\
 \sum_{\substack{z\ {\rm sites}\\a,b\le3T}} a^{-3}b
                    &\le C T^2 .
 \end{aligned}
$$

Use Cauchy–Schwarz in the first, Hölder with
powers $4/3,4$ in the second, direct shell counting
in the third. Therefore (3) in expectation costs
at most

$$
 C\left[\frac{1+\log T+T^2 q^2}{\beta}
     +\frac q{\sqrt\beta}(1+\log T+p^2 r^2)\right]
                           \le C'(1+p^2r^2)q^2 .
$$

This proves (2).

## 3. A common gauge for the finitely many sites

Include all endpoints of links and all gluino sites
in the list of distinct sites of size $n\le C+k$.
An empty list is immediate. Join the sites by
a tree of minimum total graph distance in the
complete distance graph. For each edge use a
deterministically chosen shortest lattice path.
First fix the site colors by transport along the
tree to one base. This is an ordinary gauge rotation
at the listed sites, extended by identity elsewhere.
The spin seam is unchanged. The paths need not be
edge-disjoint on the underlying lattice.

Between any two listed sites $x,y$ each tree
edge on their route has length at most their
graph distance. Otherwise replace a longest edge
by the direct pair to decrease total length.
The common part to the base cancels, so the
relative gauge transport has length at most $n r$.
Denote the transformed covariance
$D_W(m)^{-1} C^{-1}$ by $M$ and its flat
counterpart by $M_{\rm f}$. In this frame, for
each spin block,

$$
 \begin{aligned}
 \mathbb E\|(M-M_{\rm f})(x,y)\|^2
                          &\le C(1+n)^4 q^2,\\
 \mathbb E\|\operatorname{tr}_{\rm col}
                (M-M_{\rm f})(x,y)\|&\le C(1+n)^4 r^2 q^2 .
 \end{aligned}                                                       \tag{6}
$$

In fact $M$ before rotation is $(X+K)\mathrm{chir}\, C^{-1}$.
The $X$ contribution is (2). For $K$, compare each
path to the tree route exactly as in (5), with
length at most $C(1+n)r$. Multiply by $C r^{-3}$
for the free block. For its color trace use
$\operatorname{tr}(U-1)=-\|U-1\|_{\rm HS}^2/2$
on a real orthogonal matrix $U$ **before**
averaging paths. This costs $C(1+n)^4 r/\beta$.
The cutoff error for $r>T$ is at most $C T^{-3}$.
These estimates prove (6). Each explicit unscaled
fundamental link in $O$ now differs from identity
in root mean square by at most $C(1+n)^2/\sqrt\beta$
by the same loop calculation at unit distance.
Its trace error in mean absolute value costs at
most $C(1+n)^4/\beta$ by the same trace identity
for a fundamental $SU(2)$ matrix, whose trace is
real. This holds for conjugate entries too.

## 4. The linear coefficient of a distant block

On $G$ the ordered Wick polynomial in the links
and the skew covariance gives $P_m[O]/P_m$.
Its evaluation at identity links and $M_{\rm f}$
is the free value. The number of gluino slots is
at most $2k+C_0$ for a fixed $C_0$. On the
line segment between the two sets of entries all
entries have bounded modulus, by [residual inverse
(1)–(2)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
and accretivity above its upper endpoint. The
value, all first and all second coordinate derivatives
of this polynomial are bounded by

$$
                         C^{k+1}(1+k)^{k/2+C} .                      \tag{7}
$$

Indeed the squared modulus of each Pfaffian is
the modulus of a determinant, whose rows cost
at most $C\sqrt{1+k}$ each by Hadamard. A derivative
of a skew entry removes two slots with sign, summed
over their occurrences. Each site bilinear costs
at most a fixed number of terms. Derivatives of
the fixed-degree link polynomials obey the same
bound. Use independent skew entries, or separate
skew slots with repeated site and spin coordinates
evaluated at the same values. One may treat link
and conjugate entries as separate variables.
Odd total degree gives zero. Throughout this
argument fixed polynomial factors in $1+k$ can
be absorbed by increasing the final exponent $C$.

The Taylor remainder of order two is bounded
in mean absolute value by (7) times $q^2$ by
Cauchy–Schwarz and the square bounds in §3.
At the flat point a linear coefficient on each
color block is a multiple of the trace. Indeed
the polynomial is invariant under simultaneous
constant color rotations and the evaluation point
is fixed. One may average the original coefficient
tensors under site rotations first, giving this
invariance also for formal variables. The fundamental,
its conjugate and the adjoint are irreducible, so
averaging a block keeps only its scalar part. For
a skew variation impose the transposed variation
at the reversed slots too. Thus the explicit link
terms have the required bound. For the covariance
a further suppression is needed because (6) includes
$r^2$.

The linear coefficient on a covariance block at
$x,y$ is bounded by (7) times $r^{-3}$, enlarging
$C$. For $r$ bounded by a constant times $n+1$
the extra cost is only polynomial in $1+k$.
Otherwise cut a longest edge on the tree route
from $x$ to $y$. Its length is at least
$(r-1)/(n-1)$ for $x\ne y$. Every pair crossing
the two parts has at least that distance, by
minimality of the tree. Choose the preceding
constant large enough that the cut splits no
original local polynomial. Set every covariance
between the two parts to zero, leaving all
within-part free blocks and identity links.
This new evaluation point is invariant under
**independent** rotations in the two parts.
So is the polynomial as a function of transformed
blocks, since each original factor belongs to
one part. A single cross-block variation now
averages to zero under rotations in one part
alone, since the adjoint has no invariant vector.
Consequently its derivative is zero there. Restore
the free cross blocks along a straight segment.
Each has norm at most $C(1+n)^3 r^{-3}$, and
(7) bounds the second derivatives all along this
segment. Summing over the polynomial number of
entries proves the additional factor. This step
allows odd invariant factors and uses no pairing
assumption within either part.

Multiplying the improved coefficient by the
second line of (6) and summing proves (1) on
$G\cap\mathcal A$. For $G\setminus\mathcal A$
use (7) for both values and
$\nu(G\setminus\mathcal A)\le C e^{-c_1 Vq^2}$
as in scaled spectators §4. On $G^c$ apply the
[local row restoration (1)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**
to the ordered site rows, including the empty
list for the free comparison term. The normalized
cost per monomial before the free factor is at
most $C^{k+1} V e^{-\kappa/g^4}$ there. Above
the residual endpoint $G^c$ is empty.
An overfull monomial vanishes by Grassmann
antisymmetry in both calculations. This proves
(1) on all fields.

[Exact checks](check_wilson_singlet_errors_dec13.py)
test the trace subtraction, tree cut, independent
rotations, repeated slots and the need to retain
the distant derivative factor. The estimate concerns
lattice singlets with the specified unscaled links.
It supplies neither a sum with unit weight over all
sites nor the physical critical trajectory.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
