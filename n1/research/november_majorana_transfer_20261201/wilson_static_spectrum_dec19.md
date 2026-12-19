# Transfer energies and the spatial Wilson Hessian with a static adjoint

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
Wilson–Majorana C14 and C18. Li Botao, operator. OpenAI Codex GPT-6
/root, 19 December 2026 UTC. This continues [the threshold calculation](wilson_static_threshold_dec19.md)
with its input pin, both alternatives and original thermal weights.

## 1. Separating the contributions of large labels

For every fixed region about $x$, the preceding estimates (4),(11)
bound the kinetic norms of the local derivatives $p=hD$ and forces
$b=hD\log v$ by $C_{\rm region}\sqrt h$. On the spatial cut the
same is true for $b$. One cannot infer
$\|p^2\|_{R,k}=o(\sqrt h)$ from those estimates. For example a
scalar of size one with probability $h$ has both norms equal
to $\sqrt h$.

Use products of polynomial link entries, $p$ and $b$ on any fixed
finite set, of fixed degree. Include group inverses by conjugate
entries. The scalar components can act on any one component of the
input triplet if present, always leaving the Fock and common static
indices unchanged. We consider words with at least one marked
factor $p$ or $b$, divided by $\sqrt h$. Use kinetic columns
$$
            \left(\sqrt{w_j}\,A\psi_j/\sqrt h\right)_{j\ {\rm states}} .
$$
Here $A$ denotes the word before division. For products with open
indices take ordinary finite direct sums. One may take all entries
before imposing equivariance. The column norms are bounded at
fixed support. Indeed moving one marked factor to the right costs
commutators of order $h$ times bounded-degree words:
$[p,f]=h Df$ for a fixed multiplier, while $[p_i,p_j]$ on one
bond is $h$ times a fixed linear combination of the generators $p$.
On any fixed set of bonds restrict first to labels $\le A_0\beta$.
Every remaining $p$ is then bounded through the finitely many band
changes. The complementary norms, even after polynomial losses,
tend to zero by the exponential tails in the preceding §2.

Take a common subsequence on which all these inner products converge,
using the countably many coordinate words on the infinite spatial
lattice. Retain the limits of all finite linear combinations, identify
zero-norm vectors, and complete in the resulting Hilbert norm. Below
$[A]$ denotes the resulting vector, including the division by $\sqrt h$.
Concretely a generating string uses integer bond displacements,
link entries and conjugates, the three derivatives and the forces.
At member $n$ of the sequence evaluate it with the given
$h_n,v_n,\psi_j$ once its support fits, taking zero before that.
For fixed coefficients $z$ the squared norm is the limit of the
finite Gram forms $z^\dagger G_n z$, positive semidefinite by
construction. No identification of the growing Fock or spectator
spaces is needed. An open triplet uses three separate components.
We also take limits of inner products involving the bounded entry
multipliers $\min(r,s)$ on equivariant columns, separately for
each fixed output with threshold (3), namely $s=q^{-1}$ for the
charge change and $s=1$ for transport of the extra triplet. This
uses the same diagonal subsequence. The equivariant word spaces
are countably generated: at each finite support and degree take
a basis of the equivariant polynomials in the prescribed color
slots. All estimates below hold for any such subsequence.

Left action of a fixed $p$, $b$ or polynomial in the links extends
boundedly by the same label cut. The $p$ are skew-adjoint, the
$b$ self-adjoint, and these limit actions commute with each other
and the link multiplications, by the commutators above. Matrix
coefficients still multiply in order. Write $\Pi$ for orthogonal
projection onto the common kernel of all these left $p,b$ actions,
componentwise. Its orthogonal complement is exactly the closed span
of columns with at least two marked factors. Indeed it is the closed
span of the ranges of $p$ and $b$, and commuting one mark to the left
costs a vanishing norm. For equivariant outputs the same description
holds with equivariant columns. On a finite set sum $b_i^2-p_i^2$
over its bonds and the adjoint metric to obtain a bounded positive
gauge-invariant operator. Polynomials on its spectral interval
approximate the exponential with negative time parameter. Sending
the magnitude of that parameter to infinity and then exhausting
the lattice gives $\Pi$ strongly. Subtracting from the identity
gives the asserted two-mark approximation with equivariance preserved.
Indeed, with $L_I=\sum_{e\in I\ {\rm bonds}}(b_e\cdot b_e-p_e\cdot p_e)$
on the limiting space and spectral resolution $E_{L_I}$, for any $u$,
$$
 \|(e^{-tL_I}-\mathbf1_{\{0\}}(L_I))u\|^2
       =\int_{(0,\|L_I\|]}e^{-2t z}\,d\langle u,E_{L_I}(z)u\rangle
       \longrightarrow0 .
$$
The zero projections decrease and their ranges intersect in the
common kernel by the sum of squares. Their applied vectors are
Cauchy since squared distances are differences of squared norms.
At fixed $I,t$ use polynomials with constant term one for the
exponential. The difference from one applied to a one-mark word
has a second mark on every term. No spectral gap at zero or
cutoff-uniform choice of $t$ enters here.

For any finite list of link directions let $C$ be a polynomial tensor
of coefficients acting on the static triplet as appropriate to the
output. The directions comprise a bond and an orthonormal adjoint
basis label. Write $Cp,Cb$ for the specified linear combinations,
with the coefficients on the left. Define
$$
                     X(C)=\Pi[Cp],\qquad Y(C)=\Pi[Cb].              \tag{1}
$$
For instance $Cp$ can be the contraction of $p_e$ with the transported
triplet, or the transport of all three components of $p_e$ back to
$x$. The projections in (1) discard no term from the initial
thermal measure. We use them to deduce a necessary condition on the
original measure in [the spatial test](wilson_static_limit_dec19.md).

## 2. Conjugation on the kinetic cut

We detail the conjugation at all labels, including those of order
$\beta$. For a multiplier $f$ of fixed degree on a finite set let
$n=l+1$ on one bond and $n'=n+d$ on output, with bounded signed
band change $d$. The adjacent Bessel bounds of
[the signed electric flux calculation (8)](../wilson_signed_electric_flux/README.md)
give, uniformly for $n\le A_0\beta+O(1)$,
$$
 \frac12\log\frac{I_n(\beta)}{I_{n'}(\beta)}
 =\frac d2\operatorname{arsinh}(hn)+O(h)
 =\frac{\operatorname{arsinh}(hn)}{hn}
                       \frac{h(n'^2-n^2)}4+O(h).                   \tag{2}
$$
Indeed the adjacent log ratio lies between
$\operatorname{arsinh}((n+1/2)h)$ and
$\operatorname{arsinh}((n+1)h)$, and the derivative of
$\operatorname{arsinh}$ is at most one. The logarithm in (2)
is that of $V$ on this band. For $W$ reverse its sign.

On the input the operator $-4p_e\cdot p_e+h^2$ has eigenvalue
$(hn)^2$. The commutator $[-p_e\cdot p_e,f]/h$ gives the multiplier
$h(n'^2-n^2)/4$ on the block of $f$ and equals
$$
                -2(D_e f)\cdot p_e-h(D_e\cdot D_e f).
$$
Use the sum of (2) over the bonds and exponentiate. This proves the
following polynomial approximation for either change of centering,
also for $K^\alpha A K^{-\alpha}$ at any fixed real $\alpha$.

1. On the bounded label interval approximate
   $\operatorname{arsinh}(\sqrt z)/\sqrt z$ by polynomials in $z$
   with constant term one. This follows by approximating its
   continuous divided difference at zero. Replace the exponential
   by its Taylor polynomial through at least degree one. With the
   degrees sufficiently large the multiplier error is at most
   $C h+\epsilon\max_e hn_e$ on the interval, since the exponent
   is bounded by a constant times $\max_e hn_e+h$. Here $\epsilon>0$
   is arbitrary.
2. Apply the indicated commutators and input Casimirs to the original
   word. They preserve its band widths. For $A$ of positive marked
   degree the norm error after division by $\sqrt h$ is at most
   $C_A\epsilon+o(1)$. To see this directly, for a fixed band change
   different input tuples have orthogonal outputs. The unscaled
   blocks of $A$ are bounded on the cut. Apply (4) of the threshold
   proof to the input maximum of $hn_e$ and sum the finite bands.
   The fixed polynomials and the actual ratios on the complement
   grow at most polynomially in the labels by the adjacent bounds.
   The tails there vanish for each fixed approximation.
3. Modulo terms with a factor $h$, each commutator step differentiates
   one coefficient and inserts one $p$. The Casimir commutes with
   every $p$ on its own bond. A derivative can consume one $b$,
   so the marked degree never decreases. The terms containing $h$
   have vanishing norm after division. In particular the conjugations
   preserve the closed two-mark space in this approximation. The
   spans of the $V(A)$ are dense in the full equivariant space and
   in the two-mark space when restricted to that degree. Indeed
   approximate $W(A)$ as above, then apply $V$. On each retained
   output band the new ratio is uniformly bounded, with the same
   fixed band set for every approximation. The error estimate in
   step 2 still holds and $V(W(A))=A$. All commutators and Casimirs
   respect gauge covariance.

Explicitly, take a word $A$ with fixed band set $\mathcal D$
and its polynomial approximant $A_m$ for $W(A)$ before dropping
the $h$ terms. Its block with shift $\delta\in\mathcal D$ is a
scalar multiplier of that block of $A$. Input Casimirs multiply
on the right and commutators multiply by the corresponding
difference of Casimirs. Thus $\mathcal D$ stays fixed even as
the approximating degrees grow. At input maximum label $u$ the
low blocks of $V(A_m)-A$ are bounded by
$C_A(h+\epsilon_m h(1+u))$, $\epsilon_m\to0$, by (2) and the
bounded reciprocal ratio. The high blocks are bounded by
$C_{A,m}(1+hu)^{k_m}$ with finite $k_m$ by the recurrence.
The squared error after division by $\sqrt h$ is at most
$$
 C_A h\big[1+\epsilon_m^2\,\mathbb E_{R,k}(1+u)^2\big]
 +\frac{C_{A,m}}{h}
    \sum_{\substack{u>A_0/h\\{\rm maximum\ labels}}}
                   (1+hu)^{2k_m}e^{-cu}.
$$
The constants include the finite band count. The first term has
upper limit at most $C_A'\epsilon_m^2$ by threshold (4). The
second tends to zero first at fixed $m$. Each term of $A_m$
with an explicit $h$ that was dropped in counting marks has
vanishing rescaled $V$ norm: at fixed $m$ use the low block bound
$C_{A,m}h$ and the same tail estimate on its own fixed bands.
For $V(A)$ itself use the same approximation with reversed
exponent and no outer $V$.

Here is the order of limits for density. All approximation is
strong on individual columns. Fix one equivariant output and
denote the closed two-mark span in the limiting space by
$\mathcal L_2$. For each fixed two-mark word $A$ and fixed $m$,
remove the terms with explicit $h$ from $A_m$ above, giving an
equivariant finite two-mark polynomial $A_m^{(0)}$. Use the
ordered commutator expansion before simplifying any slots. Each
leading derivative of a marked $b$ is accompanied by a new $p$,
so there are still at least two marks. If desired project the
coefficients to the equivariant part by compact group averaging,
which preserves the marks. The error bound just proved reads
$$
 \limsup_{n\to\infty}
 \left\|\frac{(V(A_m^{(0)})-A)\Psi_n}{\sqrt{h_n}}\right\|
                  \le C_A'\epsilon_m ,
 \qquad \Psi_n=(\sqrt{w_j}\psi_j)_{j\ {\rm states}}
$$
on the fixed Gram subsequence. In this formula the column
notation includes application to every member of the family.
The same type of estimate approximates a fixed $V(A)$ or $W(A)$
by ordinary two-mark words. Therefore those columns belong to
$\mathcal L_2$: the approximants are Cauchy there by taking
the upper limit in the triangle inequality for each two fixed
approximants. Pairings with a clipped multiplier converge as
well, by its contraction bound on the original arrays.

Explicitly for any $u\in\mathcal L_2$ and integer $k\ge1$ choose
a finite combination $[A^{(k)}]$ of two-mark words at distance
below $2^{-k}$ from $u$. If $u$ is obtained by removing $\Pi$
from a one-mark word, one can make this choice by first fixing
a finite bond set, next a finite time, last a polynomial for the
exponential in §1, each error below $2^{-k}/3$. For this fixed
combination choose the degrees for the inverse approximation
term by term so the sum of the bounds $C_A'\epsilon_m$ times
the absolute coefficients is below $2^{-k}$. Call the resulting
finite two-mark combination $D_k$. Then
$$
 \begin{aligned}
 \limsup_n\left\|\frac{(V(D_k)-A^{(k)})\Psi_n}{\sqrt{h_n}}\right\|
        &\le 2^{-k},\\
 \|[V(D_k)]-u\|&\le 2^{1-k}.
 \end{aligned}
$$
For a single diagonal of representatives choose $n_k>n_{k-1}$
after these choices so that the first error is below $2^{1-k}$
for all $n\ge n_k$, all supports chosen so far fit, and the
finite Gram and clipped pairings through $k$ of these combinations
and the first $k$ test columns differ from their limits by less
than $2^{-k}$. Use the $k$th choices on $n_k\le n<n_{k+1}$.
Existence follows from the fixed-degree tails and the just proved
convergence, even if the constants grow with $k$. Equivalently
one can work throughout in the completed space with the second
bound. Thus the $[V(D)]$ with two marks are dense there. The
same proof with one mark gives density in the full space. No
uniform approximation of the unit ball by a single finite
support or polynomial degree is used.

For precise notation in the remaining formulas, use $H$ for the
real symmetric part of the spatial coefficient array
$$
                   H_{ij}^{\rm raw}=-4D_j b_i                         \tag{3}
$$
in the bond and generator frame. The frame metric is the counting
metric on positive bonds times the adjoint metric. Its inverse is
used in acting on the direction slot of $C$, written $HC$.
The antisymmetric part comes only from the same-bond Lie bracket
and is a linear combination of $b$ there. Its product with $p$
vanishes after $\Pi$. The symmetric $H$ has bounded operator norm
and nearest-plaquette range, uniformly in all links. By the linear
term of (2) we obtain
$$
 \begin{array}{ll}
 \Pi[V(Cp)]=X(C), &\Pi[W(Cp)]=X(C),\\
 \Pi[V(Cb)]=Y(C)+X(HC)/2,&
 \Pi[W(Cb)]=Y(C)-X(HC)/2 .
 \end{array}                                                         \tag{4}
$$
In particular differentiating the coefficient $C$ contributes two
marks in the second line. These identities use arbitrary bounded
regions before taking the limit.

## 3. One full transfer step

In the limiting equivariant kinetic space the bounded form defined by
the multiplier $\min(r,s)$ is a positive self-adjoint contraction,
denoted here by $r$, with $0\le r\le s$. For each fixed word replace
each ordered derivative $p$ in $A$ by $p-b$ and leave each multiplication
unchanged. Denote the resulting ordered word by $A(p-b)$.
We claim
$$
                          r[V(A)]=[W(A(p-b))].                       \tag{5}
$$
At finite cutoff use (2) of the threshold calculation. In spatial
entries the difference
$$
  H_+(A)-H_-(A(p-b))
      =B^{-1/2}\big[B A-A(p-b)B\big]B^{-1/2}
$$
has thermal norm $O_A(h)$ before division. In fact $p-b=vpv^{-1}$,
so the bracket is $v[F,A]$. On a spatial eigenvector the right
$B^{-1/2}$ gives $Y_j/\sqrt{\lambda_j}$. Every differentiated $F$
has at least one factor $h$ and bounded relative derivatives at
fixed order, by the joint coherent insertion of
[mixed moments §2](../joint65_20261211/wilson_mixed_moments_dec12.md).
For clarity, the unscaled remaining derivatives $p$ on $Y_j$
have bounded thermal squares with weight $B$. Apply the identity
(6) of mixed moments to a fixed real linear combination of $p$.
The top square of order $n$ is bounded by the kinetic moment of
order $2n$ plus a constant times the sum of the lower squares:
the iterated commutators of the full transfer are
$K^{1/2}(p^k B)K^{1/2}$, with relative matrix norm bounded at
each fixed order because $p\log v=b$ is bounded. The kinetic
moment is bounded by the label tail. Induction, polarization
and the Lie brackets for permuting derivatives prove the asserted
mixed bounds. The same calculation applies to the adjoint error
in the output sector. It takes place before projection at any
intermediate color.

Multiplication by $\sqrt r$ in the finite entry identity now gives
(5) with a vanishing error after division. Indeed (3) of the
threshold calculation controls $r>t>s$ to arbitrary fixed power
by the adjoint bounds. More explicitly, if $D$ denotes the displayed
spatial difference before rescaling, then
$$
 \frac1h\|\sqrt r\, D\|^2
       \le C_A t h + C_A t h (s/t)^M .
$$
For the adjoint bound reverse the word, use $p^\dagger=-p$
and commute the derivatives to the right with the same relative
estimates on $F$. For $V(A)$ the squared tail norm of
$r V(A)/\sqrt h$ is at most
$C_A t^2(s/t)^M/h$ by the kinetic adjoint bound. This vanishes
because $M/\log\beta\to\infty$. On the remaining entries clipping $r$ at
$s$ costs at most $t-s$ times the bounded kinetic norm for $V(A)$.
Send $t$ down to $s$. This proves (5) by pairing with every column.
For $u\in\mathcal L_2$ take the $D_k$ from §2. At fixed $k$ the
right side of (5) with $D_k$ belongs to $\mathcal L_2$, since
replacing $p$ by $p-b$ retains two marks in every ordered word.
Consequently
$$
 \operatorname{dist}(ru,\mathcal L_2)
 \le \|r(u-[V(D_k)])\|\le s\,2^{1-k}\longrightarrow0 .
$$
Self-adjointness makes the orthogonal complement invariant too. Thus the compression in (1) commutes
with $r$ in each equivariant space.

Equations (4)–(5) imply
$$
 \begin{aligned}
 r X(C)&=X(C)-Y(C)+X(HC)/2,\\
 r\big(Y(C)+X(HC)/2\big)&=Y(C)-X(HC)/2,\\
 (1-r)^2X(C)&=r X(HC),\\
                  rY(C)&=(1-r^2)X(C)/2 .                            \tag{6}
 \end{aligned}
$$
These are transfer equations in the original time step. In particular
for a charge change, $s=q^{-1}<1$ implies
$$
     \operatorname{Re}\langle X(C),Y(C)\rangle
                    \ge \frac{1-s^2}{2s}\|X(C)\|^2 .                \tag{7}
$$
The kernel of $r$ contributes no $X(C)$ by the third line.
The first line also gives, for either output,
$\|Y(C)\|\le\|X(C)\|+\|X(HC)\|/2$.

## 4. Polynomial growth in distance

Take $e$ at distance $d$ and fix an ordinary path transport $P$
from $x$ to the initial vertex of $e$. In this section derivatives
in $Cp$ act on the input vector only. Differentiating a fixed path
instead would change the column by $O_P(\sqrt h)$. Write $F_e$
for the limit norm of the whole projected array $\Pi[p_e]$ with
all input color components and all three derivatives, summed in
squares. Matrix multiplication by a link function of supremum norm
one is contractive and commutes with $\Pi$. By (4) of the threshold
proof $F_e$ grows at most exponentially. We show
$$
                        F_e\le C(1+d)^5 .                            \tag{8}
$$

First consider the excess. Use $X_{\rm dot},Y_{\rm dot}$ for (1)
with the dot coefficient of the path, and likewise for the cross
coefficient. Then
$$
 \begin{aligned}
 F_e^2&=\|X_{\rm dot}\|^2+\|X_{\rm cross}\|^2,\\
 \left|\operatorname{Re}\langle X_{\rm dot},Y_{\rm dot}\rangle
       -\operatorname{Re}\langle X_{\rm cross},Y_{\rm cross}\rangle
 \right|&\le C .                                                     \tag{9}
 \end{aligned}
$$
The constant here is independent of the fixed path, after the limit.
Before applying $\Pi$ the first assertion uses the divergence
identity of the one-step bound (2) with the ordinary path.
The commutator error after division in squares is bounded by
$C\|p_e\|_{R,k}$, tending to zero. Terms differentiating $P$
also vanish. For the second assertion repeat the three inner
products preceding threshold (8), now on the kinetic cut with Haar
weight only. Integration by parts leaves the mean of
$$
     - (D_i b_j)_{i,j}^{\rm sym}
                  +\tfrac12\operatorname{div}_e b_e\,1
$$
paired with the transported triplet, where the divergence is the
trace in the specified adjoint frame. This gives the absolute
constant in (9). No path derivative survives.

To verify both identities after projection, on the complementary
space use the commuting left actions in §1. For each input
component the first-mark vectors $[p_i],[b_j]$ obey
$p_i[b_j]=b_j[p_i]$, $p_i[p_j]=p_j[p_i]$, and
$b_i[b_j]=b_j[b_i]$, including directions on other bonds.
In the joint spectral representation, off the common zero set,
these vectors are the corresponding scalar symbols times the
same vector. This follows by dividing by any one nonzero symbol
on a measurable partition, or first bounding its inverse and
exhausting. For the three directions at $e$ the symbols are
$\mathrm i$ times a real vector for $p_e$ and a real vector for $b_e$.
The dot and cross squares add to the full derivative square there.
The difference of the two real pairings is zero: the matrix
multiplying $i$ in that difference is real symmetric. These
equalities persist after the unitary $P$ acts on the common vector.
Subtracting the complementary contribution proves (9).
In the deficit case $X,Y$ use all three transported outputs via
$P^\dagger$. Then $\|X\|=F_e$ and
$|\operatorname{Re}\langle X,Y\rangle|\le C$ by the same Haar
calculation with half the divergence, with the sign from skew
adjunction. Thus (7) already proves (8) in that case.

For the excess we choose a path with a polynomial transverse bound.
Take a simple symmetric walk of length $n$ starting at $x$ and denote
the transport of its first $j$ steps by $P_j$. Write $d(P_j)$ for
the deficit of static transport (9), distinct from the spatial
distance $d$. Dividing that inequality by six and averaging gives
$\mathbb E d(P_j)\le C j h$. Its nonnegative errors give
$$
 \mathbb E\|(W(P_{j+1})-P_{j+1}P_j^\dagger W(P_j))\|_{R,k}^2
       \le C(j+1)h .
$$
Telescope with ordinary unitary suffixes and use Cauchy–Schwarz.
The expected squared error of $W(P_n)-P_n$ is at most
$C(n+1)^3 h$. By the last term of static transport (9), for
each specified outgoing direction at the endpoint, the expected
square of the low-label $hH_e P_n$ is at most $C(n+1)^3 h$ as
well. Here $H_e$ is the coupled Casimir change in static transport,
distinct from (3). For fixed $n$ the complementary contribution
for the ordinary path is $o(h)$ since each label changes by at
most $2n$.

Choose $n$ between $4(1+d)^2$ and $4(1+d)^2+2$ with the endpoint
parity. The walk reaches the required vertex with probability at
least $c(n+1)^{-3/2}$. Indeed choose the first two axis counts
within $\sqrt n/8$ of $n/3$ with the required respective parities.
There are at least $c n$ choices for large $n$, each with multinomial
probability at least $c/n$ by Stirling's inequalities. On each
axis the required displacement has magnitude at most $\sqrt n$
and correct parity, giving conditional probability at least
$c/\sqrt n$ on that axis by the binomial formula. Bounded $n$
uses a single permitted path. The torus is large enough for this
fixed walk. After division by $h$ and passage to the limit there
is therefore a path with
$$
        \|X_{\rm cross}\|\le C(n+1)^{9/4}\le C'(1+d)^5 .
$$
Here $p_e\times P_n$ is bounded by $hH_eP_n/2$ and an $O(h)$ term
as in threshold (5).

For this path the cross version of (6) gives
$\|Y_{\rm cross}\|\le C\sum_{e'\in\mathcal N(e)\ {\rm bonds}} F_{e'}$,
since $H$ has bounded range and entries. Combine (7) and (9):
$$
 F_e^2\le C(1+d)^{10}
       +C(1+d)^5\sum_{e'\in\mathcal N(e)\ {\rm bonds}}F_{e'} .
$$
For $F_e/(1+d)^5$ this bounds its square by a constant times
one plus the maximum neighboring quotient. Iterating $k$ times
bounds the quotient by a fixed constant times the $2^{-k}$ power
of the maximum of one and those quotients through distance $d+2k$.
The initial exponential bound makes that power tend to one.
This proves (8).

## 5. Removing a low spectral interval

Use only the charge-changing output from now on.
The bounded real symmetric $H$ of (3) acts for each configuration
on square-summable spatial bond vectors on the infinite lattice,
with norm bounded by a fixed $L$ by its row and column sums.
For finite-support $C$, $H^j C$ uses at most $C_0(j+1)^3$ bonds
and has supremum in spatial Euclidean norm at most $C_0 L^j$.
By (8) we have
$$
                \|X(H^j C)\|\le C_1(1+j)^8 L^j .
$$
The third equation in (6) thus shows that the spectral measure
of $X(C)$ for $r$ is supported where
$$
                 \frac{(1-s)^2}{s}\le\frac{(1-r)^2}r\le L .
$$
Indeed the multiplier to power $j$ gives $X(H^j C)$ and the displayed
bound precludes any mass above $L$. At zero $X(C)$ vanishes.
For a polynomial $P_j$ of degree $j$ this gives
$$
 X(P_j(H)C)=P_j((1-r)^2/r) X(C).
$$
The first line of (6) treats $Y$ by the same identity for $C$ and
$HC$. Take a real nonnegative smooth function $f$ with compact
support in
$$
                  0<z<\min(1,(1-s)^2/s).
$$
Let $P_j$ be its Chebyshev partial sums on $[-L,L]$, enlarging $L$
to at least 12. Their error tends to zero faster than every inverse
power, by repeated integration by parts for the smooth periodic
function $f(L\cos\theta)$. We have proved
$$
           \lim_{j\to\infty}\|Y(P_j(H)C)\|=0 .                       \tag{10}
$$
The polynomial growth in (8) was needed to identify the support
without an assumption of translation invariance of a charged state.
The [last step](wilson_static_limit_dec19.md) tests (10) by actual
gauge variations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
