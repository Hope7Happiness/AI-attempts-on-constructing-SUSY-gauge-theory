# Spatial fluctuations exclude a fixed static energy difference

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
Wilson–Majorana C14 and C18. Li Botao, operator. OpenAI Codex GPT-6
/root, 19 December 2026 UTC. We finish [the threshold theorem (1)](wilson_static_threshold_dec19.md),
keeping both alternatives, the same input pin, and the columns and
projection of [the spectrum calculation](wilson_static_spectrum_dec19.md).

## 1. Spatial boxes in the charged thermal law

For a spatial face $f$ let $E_f=1-\operatorname{tr}_{\mathbf 2}U_f/2$.
For any fixed even $L_0\ge8$ take a spatial cube of $L_0^3$ sites
at fixed displacement from $x$. We claim
$$
 \limsup\sum_{f\ {\rm internal\ faces}}\langle E_f\rangle_{R,k}
                      \le C L_0^2 .                                 \tag{1}
$$
The constant is independent of the size and location. We prove this
first on the spatial cut without assuming (4) of the threshold proof.

Let $I$ be the internal bonds and delete every spatial plaquette
meeting $I$, with total deleted deficit $E$. On the spatial cut
replace $B$ by $B\exp(t\beta E)$, $0\le t\le1$. The logarithm of
the Schatten norm of the resulting transfer is convex in $t$.
Indeed it equals $2\log\|\exp(t\beta E/2)G_R\|_{2M}$ and the
imaginary boundary factors are unitary in the three-lines inequality.
Its derivative at zero is $\beta\langle E\rangle_{R,s}$ by differentiating
the trace. At $t=1$ also remove the spatial fermion hops on $I$.
Write $T_0$ for the latter transfer and $\tau_0$ for its Schatten
$M$-norm. The removed hops cost at most $C|I|$ in log norm by
[static iteration (3)](../joint65_20261211/wilson_static_iteration_dec12.md).
Consequently
$$
          \beta\langle E\rangle_{R,s}
                     \le \log(\tau_0/\tau_R)+C|I|.                  \tag{2}
$$

In the detached problem use [screening (25)](../wilson_physical_flux_current/screening.md)
with all static and Fock spaces in the exterior. The local cap and
half-integral spins are treated in [static multiplicity §2](wilson_static_multiplicity_dec14.md).
We can restrict all labels on $I$ to $l_e\le A_0\beta$ at cost a
factor two in $\tau_0$ for sufficiently large $\beta$ at fixed
$L_0$. Indeed the proof of its (2) applies also with spatial face
couplings in $[0,\beta]$: detaching further regions costs at most
the same $8\beta$ per bond, while the kinetic multipliers and the
replacement of labels do not change. Here the projections even
commute with $T_0$. A union on the fixed list suffices.

For every contributing exterior spin block keep one permitted
parity pattern on $I$. Tile the cube by cubes of side two.
As in screening, replace inter-tile labels by their parities and
intra-tile labels by parity plus the smallest even integer at
least two above the maximum exterior spin on the tile.
The polygon and parity conditions give a singlet at every vertex.
Each strictly interior tile has bounded new labels since the only
exterior factors at its sites are Fock and static. Each boundary
tile has labels at most $C\beta$ by the original cut on incident
bonds. The logarithmic kinetic cost relative to trivial labels is
at most
$$
                            C\beta L_0^2+C L_0^3
$$
by the adjacent ratios of static transport §2. The number and
multiplicities of all old assignments in a block are bounded in
product by $(C\beta)^{3|I|}$ by the dimension factors of screening
(25). Exterior multiplicities belong to the common exterior trace.

Here is the form comparison including every boundary harmonic.
Call a tile a boundary tile when it has a vertex on the cube surface.
Let $I_{\rm in}$ consist **only** of the bonds whose two endpoints
are both outside all boundary tiles. Set $I_{\rm shell}=I\setminus
I_{\rm in}$. There are at most $C L_0^2$ shell bonds. Pay the
pointwise lower bound $\exp(-2\beta)$ on every deleted face
containing even one shell bond, and also on every deleted face
which is not internal. This costs at most $\exp(C\beta L_0^2)$
in the comparison. Every remaining deleted face consists entirely
of $I_{\rm in}$ bonds. Let $\mathcal O$ be a sufficiently small
open product neighborhood of identity on $I_{\rm in}$ alone
that the sum of those remaining deficits is at most one.

Let $P_*$ project onto the sum over exterior spin blocks of the
one replacement assignment in each block, with its singlets.
The blocks of this sum are mutually orthogonal by exterior spin,
including across identical new label assignments. For the
detached multiplication $B_0$ put $G_0=B_0^{1/2}K^{1/2}$.
In the unrestricted Hilbert space we have exactly
$$
 \operatorname{Ran}G_0P_*
 \ \subset\
 \left(\bigotimes_{e\in I_{\rm in}\ {\rm bonds}}
       \ \bigoplus_{0\le l\le L_*\ {\rm labels}}\mathcal H_l\right)
      \otimes\mathcal H_{\rm rest} .
$$
Here $\mathcal H_l$ is the space of one-link matrix coefficients of
doubled spin $l$, $L_*=10+D_0$ suffices, and $\mathcal H_{\rm rest}$
contains **every** harmonic of every shell link and exterior link
as well as the whole Fock and static spaces. In fact on an interior
tile the exterior spin is at most $2+(D_0+2)/2$. Between tiles
the replacement label is at most one. Neither $K^{1/2}$ nor
$B_0^{1/2}$ creates harmonics on $I_{\rm in}$: the former is
diagonal there and the latter independent of all $I$ bonds.

On the finite first tensor factor take a Haar-orthonormal basis of
functions $u_k$. Its Gram matrix on $\mathcal O$ has positive least
eigenvalue $c_{L_0}$, since a nonzero real-analytic function on
the connected group product cannot vanish on an open set. For
arbitrary $\xi_k$ in the second factor, including correlated
boundary spins of any size,
$$
 \left\|\mathbf1_{\mathcal O}
             \sum_{k\ {\rm basis}}u_k\otimes\xi_k\right\|^2
 \ge c_{L_0}\sum_{k\ {\rm basis}}\|\xi_k\|^2 .
$$
Here are the positive forms and the projection order. On the
unrestricted Hilbert space let $P_R$ be the Gauss projector.
Then $P_RP_*=P_*P_R=P_*$, since $P_*$ includes the singlets.
The uncompressed $K^{1/2},B,B_0$ commute with $P_R$ by gauge
invariance. No commutator with $P_*$ is required. At fixed
links write $B_0=v_0 F_0$ where $F_0$ omits the indicated hops.
The actual multiplication is $B=e^{-\beta E} v_0 F$. Integrate
the relative form derivative of static iteration (3) on a
**fixed** Fock vector, tensored with the static identities, to get
$$
 F\ge e^{-C|I|} F_0,\qquad
 B\ge e^{-C|I|}B_0^{1/2} e^{-\beta E} B_0^{1/2}.
$$
The second identity of scalar factors uses only that $v_0,E$
are scalar. It does not compare the Fock square roots.
For an arbitrary vector $\eta$ put $\zeta=K^{1/2}P_*\eta$.
Using at most $C L_0^2$ shell and crossing faces of deficit at
most two, $e^{-\beta E}\ge e^{-C\beta L_0^2-\beta}\mathbf1_{\mathcal O}$
on the unrestricted link space. Thus
$$
 \begin{aligned}
 \langle\eta,P_*T_RP_*\eta\rangle
 &=\langle\eta,P_*P_R K^{1/2} B K^{1/2}P_RP_*\eta\rangle\\
 &=\langle\zeta,B\zeta\rangle\\
 &\ge e^{-C|I|}\langle G_0P_*\eta,e^{-\beta E}G_0P_*\eta\rangle\\
 &\ge e^{-C|I|-C\beta L_0^2-\beta}\,
                      \|\mathbf1_{\mathcal O}G_0P_*\eta\|^2\\
 &\ge c_{L_0}e^{-C|I|-C\beta L_0^2-\beta}\|G_0P_*\eta\|^2\\
 &=c_{L_0}e^{-C|I|-C\beta L_0^2-\beta}
                  \langle\eta,P_*T_0P_*\eta\rangle .
 \end{aligned}
$$
In particular $\mathbf1_{\mathcal O}$ need not preserve Gauss
invariance. The entire superposition $G_0P_*\eta$ enters the Gram
inequality. Its cross terms are those of the full Gram matrix
tensored with the identity, including the exterior and shell. No
old internal label projection or intermediate Gauss projection
is inserted. For the $k$th decreasing eigenvalue of the positive
compact operators, min–max first restricting trial subspaces,
then applying the last inequality, gives
$$
 \lambda_k(T_R)\ge\lambda_k(P_*T_RP_*)\ge
 c_{L_0}e^{-C|I|-C\beta L_0^2-\beta}\lambda_k(P_*T_0P_*).
$$
Only these scalar eigenvalues are raised to the power $M$.

To compare with the **old** labels, use the separate detached
trace formula (25). Write $Z_{\rm rest}(\boldsymbol q)$ for
its exterior multiplicity trace in an included block and
$\lambda_0$ for the one-bond trivial multiplier. The old cut
trace in this block is at most
$(C\beta)^{3|I|}\lambda_0^{M|I|}Z_{\rm rest}(\boldsymbol q)$.
The corresponding term of $\operatorname{Tr}(P_*T_0P_*)^M$ is
at least
$$
       e^{-M(C\beta L_0^2+C L_0^3)}
                \lambda_0^{M|I|}Z_{\rm rest}(\boldsymbol q).
$$
Sum these inequalities over the same blocks, use positive min–max
on the compression and take the $M$th root. Absorbing $\beta$
in the surface term gives
$$
 \log(\tau_0/\tau_R)
 \le \log 2+C\beta L_0^2+C L_0^3+|\log c_{L_0}|
                           +3|I|\log(C\beta)/M .
$$
Let $\beta$ tend to infinity first in (2). This proves the spatial
bound. For a fixed face the diagonal identity in threshold (2) gives
$\langle E_f\rangle_{R,s}=\langle W(E_f)\rangle_{R,k}$.
By static transport (3) and threshold (4) this differs from
$\langle E_f\rangle_{R,k}$ by a quantity tending to zero, proving (1).

In particular for any prescribed finite cube size and any tolerance
$\epsilon>0$ there is a finite list of disjoint cubes at fixed
locations such that with limiting lower probability at least $3/4$
one cube has **every** internal face deficit below $\epsilon$.
Pack them inside a sufficiently large fixed $L_0$ cube. If all fail,
the internal deficit is at least $\epsilon$ times their number,
which grows cubically. Apply (1) and Markov's inequality.
This is a statement about a single kinetic cut.

## 2. Variations of the low spatial modes

Choose the nonnegative $f$ of spectrum §5 nonzero, with
$\operatorname{supp} f$ compactly contained in $(0,\min(1,(1-s)^2/s))$. The symmetric $H$
in spectrum (3) is the spatial Wilson Hessian with factor four.
At identity links a variation by the real Lie-algebra coordinates
of the generators $-i\sigma_i/2$ gives the quadratic term
$|\operatorname{curl} A|^2/8$ in the sum of deficits, with $A$
the link variation. Hence there
$$
                         H=\operatorname{curl}^*\operatorname{curl}.
$$
For momentum $k$ in the spatial Brillouin zone put
$d_i(k)=e^{ik_i}-1$ for $i=1,2,3$. The Fourier symbol has eigenvalue
zero longitudinally and $|d(k)|^2$ on the transverse plane,
separately for each color. The diagonal entry on a bond of
direction one of $H f(H)$ is the positive number
$$
       \int_{[-\pi,\pi]^3}
       (|d(k)|^2-|d_1(k)|^2) f(|d(k)|^2)\frac{d^3 k}{(2\pi)^3}>0 .    \tag{3}
$$
The integrand is positive on an open set. The off-diagonal entries
for parallel bonds tend to zero with their distance by Fourier
integration. Fix three such bonds so far apart that the principal
nine-coordinate matrix of $H f(H)$ has least eigenvalue at least
half (3). For example it suffices that both off-diagonal entries
in each scalar row have modulus below one quarter of (3).
Colors are diagonal. The same lower bound holds up to independent
orthogonal changes of frames on a pure gauge background.

For $P_j$ of spectrum §5, select the three output bonds of
$P_j(H)b$. This means matrix multiplication on all bond directions
using the actual links and the actual vector $b$. Transport each
selected color vector to $x$ along a fixed path. Form the real
matrix $F_j$ with these three vectors as rows in the orthonormal
adjoint frame at $x$. This symbol denotes only the three rows,
distinct from the Fock multiplication $F$. In the excess case
these are precisely charge-removing multipliers. In the deficit
case each row, transposed, adds the triplet. The coefficient
tensors are $P_j(H)C$ with $C$ given by selection and transport,
since $H$ and its polynomials are symmetric in the bond and
generator metric. Spectrum (10) therefore gives
$$
 \lim_{j\to\infty}\|\Pi[F_j]\|=0                                     \tag{4}
$$
in the following sense. In the excess case $F_j$ acts on the
triplet, with three scalar outputs. In the deficit case take its
three triplet outputs on the scalar input. In both cases include
the division by $\sqrt h$ in the brackets and use all spectators.

Use the nine derivatives on the three selected bonds as independent
variations of the nine entries. There exist a fixed surrounding
cube, a fixed face tolerance and $c>0$ such that for all large
fixed $j$ the least singular value of this Jacobian is at least
$c$ on the good cube event apart from probability tending to
zero. To see this, the derivative hitting $b$ gives $-P_j(H)H/4$
before the row transports, up to the same-bond antisymmetric
part in spectrum (3). That part tends to zero in probability
on any fixed set by threshold (11). All other terms differentiate
the fixed polynomial or the transports and multiply a component
of $b$ on a fixed finite set, so tend to zero in the same way
for each $j$. For the displayed main term choose first a fixed
polynomial approximating $z f(z)$ on $[-L,L]$ to less than
one sixteenth of (3). Use a cube containing the propagation
of that polynomial around all three bonds. On exactly flat
links in this cube it gives the corresponding flat principal
matrix up to endpoint rotations, by trivializing along a tree
and using the plaquette relations. By compactness and continuity
this estimate persists with an additional error below one
sixteenth of (3) for all sufficiently small face deficits.
All the later $zP_j(z)$ differ uniformly from $z f(z)$ by less
than one sixteenth of (3). The spectral theorem gives the same
operator errors for every background including outside the cube.
The final row transports are orthogonal. This proves the assertion
with $c$ independent of $j$, including arbitrary links on those
paths. All polynomials at fixed $j$ have finite propagation, so
the same argument applies on sufficiently large finite tori.

For completeness the first **two** link derivatives of $F_j$
are bounded uniformly in $j$, in the volume and at every
background. Here we use the actual smooth Chebyshev expansion,
beyond uniform approximation of the scalar function. Put $A=H/L$
in this paragraph, and write $T_d,U_d$ for the first and second
kind Chebyshev polynomials. Then
$\|T_d(A)\|\le1,\ \|U_d(A)\|\le d+1$ by the spectral theorem.
For a single invariant derivative $D$ the differentiated
three-term recurrence with initial data $0,DA$ gives for $d\ge1$
$$
 D T_d(A)=U_{d-1}(A)(DA)+
   2\sum_{\substack{1\le k<d\\\mathrm{recurrence\ steps}}}
               U_{d-1-k}(A)(DA)T_k(A).
$$
All first and second derivatives of $A$ have bounded row and
column sums by the plaquette formula. Thus
$\|D T_d(A)\|\le C d^2$. For a further derivative $D'$ apply
the recurrence again with initial data $0,D'DA$ and forcing
$$
 2(D'DA)T_k(A)+2(DA)D'T_k(A)+2(D'A)DT_k(A).
$$
The resulting bound is $C(1+d)^4$, including repeated or
noncommuting derivatives in the indicated order. A selected
row of each differentiated polynomial is supported in a ball
of radius $2d+2$, by the same range before differentiation.
The Euclidean norm of $b,Db,D'Db$ there is bounded by
$C(1+d)^{3/2}$, also on a torus by counting possible lifts.
The selected rows after applying the polynomial to $b$ thus
cost at most $C(1+d)^{11/2}$ through two derivatives. The
transports in each test are fixed. The coefficients of the
Chebyshev series decay faster than $(1+d)^{-8}$ by spectrum
§5, so the row bounds sum absolutely, uniformly in the
truncation $j$.

## 3. The small singular value test

Take the finite list of cubes from §1 for this tolerance and size.
For each one use its own three bonds and paths. The kinetic
density $w$ relative to product Haar is the squared norm of the
family $\Psi=(\sqrt{w_j}\psi_j)_{j\ {\rm states}}$ with all color
and spectator components. Here $j$ in $w_j$ labels states, independent
of the polynomial degree. On every one of the finitely many
variation directions,
$$
              \int |D w|\le 2\|D\Psi\|_2\le C_0/\sqrt h               \tag{5}
$$
by threshold (4). The constant depends on the selected finite
locations but is common to all polynomial degrees.

In a given cube restrict to least Jacobian singular value at
least $c$. For any fixed $t>0$ the probability on this event
that the least singular value of $F_j$ is below $t\sqrt h$ is
at most
$$
                           C_1 t+o(1) ,                               \tag{6}
$$
with $C_1$ independent of $j$ and the error for fixed $j$.
Indeed each row has a measurable unit normal to the other two.
If every row has distance at least $\sqrt3\,t\sqrt h$ from the
span of the other two, the column norms of the inverse are at
most $1/(\sqrt3\,t\sqrt h)$ and the claim on singular values
follows. For a failing row its scalar product $z$ with the normal
has magnitude below that distance threshold. On the invertible
Jacobian region lift the vector translating this row in the
normal direction and leaving the other rows fixed, by the inverse
Jacobian in the chosen nine invariant derivatives. Multiply by
a smooth cutoff of the Jacobian equal to one through the good
region and supported where its least singular value exceeds $c/2$.
Use a common smooth cutoff on the bounded Jacobian range
from §2 by separating the two closed sets. The vector coefficients
are bounded by $2/c$. The derivative of an inverse Jacobian
$J^{-1}$ is $-J^{-1}(DJ)J^{-1}$ on its support. Thus the Haar
divergence is bounded by a constant $C_2$ independent of $j,h$,
since derivatives hitting a smooth normal depending only on the
other two rows contribute zero by the lift identity.
For a measurable unit normal use smooth bounded approximations
in the pushforward measure of those rows, of norm at most one.
For these approximations the lifted derivative of $z$ is the
cutoff times the squared normal length. Thus integration of the
divergence with density $w$ and $z$ clipped at
$\pm\sqrt3\,t\sqrt h$ gives the upper bound
$$
          \sqrt3\,t\sqrt h\left(C_2+C'_0/(c\sqrt h)\right)
$$
on the good-region probability for this row. One may smooth the
clip first with derivative one on any smaller open interval,
pass to the measurable normal at fixed cutoff by bounded
convergence on a subsequence, then exhaust the open interval.
Use (5) and sum the three bounds. The upper limit at fixed
$j$ is at most $3\sqrt3\,t C'_0/c$. In fact even a fixed-$j$
divergence bound would suffice at this step since its prefactor
is $\sqrt h$ and we take the cutoff limit first. The uniform
derivative estimate in §2 also controls the error directly.
This proves (6).

By §2 and a union bound choose a fixed sufficiently small $t>0$
so that for all large fixed $j$ the limiting lower probability of
at least one cube with $\sigma_{\min}(F_j)\ge t\sqrt h$ is at
least $1/2$. On this event that cube's matrix divided by $\sqrt h$
acts on every triplet with least singular value at least $t$.
In the deficit case the three triplet outputs on a scalar have
at least the same bound by the Frobenius norm.

## 4. Testing the projected columns on the original density

For each cube denote by $A$ the map in (4) divided by $\sqrt h$,
using the indicated input and output dimensions. Define its
bounded multiplier
$$
                        U=A(1+A^\dagger A)^{-1}.
$$
It has norm at most one. Its first derivative on any fixed bond
has norm at most $C_j/\sqrt h$. Indeed differentiation gives
$$
 DU=(1-UA^\dagger)(DA)(1+A^\dagger A)^{-1}
                                      -U(DA)^\dagger U ,
$$
and $1-UA^\dagger=(1+AA^\dagger)^{-1}$. Derivatives of the
unscaled fixed polynomials are bounded.

The column $U\Psi$ is asymptotically orthogonal to every two-mark
vector of spectrum §1. Commute one mark to the left, at a cost
$O(\sqrt h)$ after division, and use its adjoint on $U\Psi$.
For $b$ this costs $O_j(\sqrt h)$ by threshold (11), and for
$p$ it costs the same by (5)'s derivative estimate on $\Psi$
and the bound on $DU$. A bounded polynomial coefficient on the
left costs only its own bounded derivative as well. The remaining
word has at least one mark and has bounded norm after division.
Approximate the complementary projection of the column in (4)
by finite two-mark combinations and take the limit at fixed $j$.
Cauchy–Schwarz gives for this cube
$$
 \limsup\langle\Psi,
       A^\dagger A(1+A^\dagger A)^{-1}\Psi\rangle\le\|\Pi[F_j]\| .    \tag{7}
$$
This is where retaining the possible concentration at high spin
in the spectrum proof matters.

Sum over the fixed finite list. By §3 the limiting lower bound on
the left is $t^2/(2(1+t^2))$. By (4) the sum of the right sides
tends to zero as $j$ tends to infinity. This contradiction excludes
both alternatives of threshold §1 and proves (1) there.

## 5. Scope of the limit

Returning to $Z_S=\operatorname{Tr}T_S^M$, the proved statement gives
$$
             \log(Z_{S+x}/Z_S)=o(M)
$$
uniformly in the asserted regime, also for the maximum over the
site. For a sequence of $p$ added adjoints respecting the fixed
per-site cap at every stage the corresponding logarithm is
$o(pM)$, by telescoping. Sending $M$ to infinity first at each
finite spatial cutoff also gives the corresponding weak-coupling
limit of the operator-norm ratio: if it failed choose integer
$M$ sufficiently large on each member of a violating sequence
using Schatten convergence there.

For the ordered interval $W(d)$ of
[Clifford static (4)](../joint65_20261211/wilson_clifford_static_dec12.md),
$0\le d\le M$, the upper estimate becomes $W(d)\le\exp(o(1)d)$.
The lower bound for this particular pair of ends remains
$C(m)^{-d}$. No uniform bound on the full partition ratio follows
from the sublinear logarithm. The critical Wilson Ward quotient,
complete physical-resolution source bounds and normalization
through the interacting induction remain open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
