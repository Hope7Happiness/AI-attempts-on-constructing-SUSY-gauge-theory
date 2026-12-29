# A contraction on the actual centered gluino words at every rank

## 1. Statement and inputs

Work on the original massless adjoint SU(2) half-overlap at finite
cutoff and period. The links are periodic. The spin structure is
antiperiodic on **all four** axes, with zero vacuum angle and trivial
imposed center. Use the
[spin transfer](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md),
the [supported gauge weight](../overlap_adjoint_20261205/gauge_weight.md),
the [original orientation](../overlap_adjoint_20261205/measure_and_chiral.md)
and the [two field equations](../overlap_adjoint_20261205/overlap_field_equations_dec26.md)
§1. Retain all twelve spin and color coordinates at each site. Here $n$
counts the fermion coordinates and $D$ denotes the half-overlap itself.
At each link configuration on the supported neighborhood we use

$$
C^T=-C,\quad C^*C=1,\quad CD=D^T C,\qquad
DD^*+(1-D)(1-D)^*=1. \tag{1}
$$

Indeed $2D-1=\Gamma\,\mathrm{sign}(H_W)$ is unitary. No lower bound
on $D$ or $1-D$ is required. Below $(\cdot)^*$ denotes Hilbert adjoint,
and transposes in Berezin identities have **no** conjugation.

Let $\mathscr E=\Lambda\mathbb C^n$ be the space of polynomials in the
centered field $\psi$ with increasing monomials orthonormal. Write
$e_i$ for left exterior multiplication by $\psi_i$ and $a_i=e_i^*$ for
left deletion. A word is a vector, so repeated letters and all finite
rank exterior relations have already been imposed. All identities apply
to arbitrary inhomogeneous sums by linearity. Put

$$
 \ell=e-C^{-1}a,\qquad
 L=D e+(1-D)C^{-1}a=C^{-1}a+D\ell,\qquad B=-C\ell. \tag{2}
$$

For any set $S$ of equation slots, use **commuting** antifield
variables $p_i$ for $i\in S$. On polynomials in these variables
with coefficients in $\mathscr E$, use the norm with
$\|p^\alpha\|^2=\alpha!$ and orthogonal monomials. Define

$$
 q=\sum_{i\in S} L_i\partial_{p_i},\qquad
 q^*=\sum_{i\in S}L_i^* p_i,\qquad
 M=\sum_{i\in S}L_i L_i^*,\qquad N=\sum_{i\in S}p_i\partial_{p_i}.
$$

**Result.** The actual quantum Schwinger–Dyson differential $q$
has a contracting homotopy $h$ on the complement of
$\Pi_S=\prod_{i\in S}(1-L_iL_i^*)$ in antifield degree zero, extended
by zero in positive degrees for the projection. In degree $r$,

$$
 qh+hq=1-\Pi_S,\qquad h^2=0,\qquad
 \|h\|\le\frac1{\sqrt{\max(1,r)}}.\tag{3}
$$

In particular every positive-degree cycle has a primitive with this bound,
uniform in $S$, the cutoff, the volume, the gauge field on support and the
rank. The degree-zero obstruction has dimension $2^{n-|S|}$ and is
measured by [actual marked words](measurements.md). For the whole set
of equations the obstruction is exactly the single **undivided**
Berezin value. The projection and homotopy also have
[uniform bounds for every fixed list of link derivatives](marks.md).

The differential includes the quantum deletion. Its image does not form
a multiplicative ideal. This assertion concerns the fermion equations in
the regulated source complex, with the auxiliary contact already folded.
The classical Koszul–Tate differential obtained by discarding the deletion
can have quite different homology at zero modes.

## 2. Original weighted equations and the operator for a bare insertion

Use the integrals in field order. Denote by $T$ the normalized auxiliary
Berezin operation

$$
 (TE)(\lambda)=\frac1{\operatorname{Pf}(-C)}
  \int d\chi\,e^{-\chi^TC\chi/2}E(\lambda+\chi).
$$

This is the contact prescription of
[Occupied words (2),(3)](../overlap_adjoint_20261205/overlap_occupied_words_dec24.md),
with the [annihilation erratum](../overlap_adjoint_20261205/overlap_occupied_words_erratum_dec28.md).
It is a degree-triangular isomorphism with identity diagonal, since each
nonconstant contraction removes at least two letters. It intertwines
the left deletions with $\partial_\lambda^L$, and commutes with link
derivatives on coefficients. Integrating a left $\chi$ derivative gives
$T((C\chi)_i E)=T(a_i E)$, where the left side denotes the same
auxiliary integration with the displayed insertion. Thus

$$
 T(\ell_i E)=\lambda_i\,TE.
$$

This holds also with every earlier and later insertion retained. In
particular, for the original oriented linear functional

$$
 \omega_D(E)=\int d\lambda\,e^{A} TE,\qquad
 A=\tfrac12\lambda^TCD\lambda,
$$

one has the **polynomial** identity

$$
 e^{A} T L_i E=\sum_j (C^{-1})_{ij}\partial^L_{\lambda_j}
                     (e^{A}TE),\qquad
 \omega_D(L_i E)=0. \tag{4}
$$

On the original variables one can also read (4) by applying the
[centered vector field](../overlap_np_signed_bridge_20261228/np-E12-actual-gauge-CE-centered-KT-firstjet-pure-BF-Q1-dec28.md)
$C^{-1}\partial_\lambda-DC^{-1}\partial_\chi$ before the $\chi$
integral. The two exponent derivatives give $D(\lambda+\chi)$, and
the two test derivatives give $(1-D)C^{-1}a$. The same ordered contact
is obtained by either route. In a product the second term of (2)
must act on all eligible slots. For $E$ homogeneous and $K=(1-D)C^{-1}$,

$$
 L_i(EF)=(L_iE)F+(-1)^{|E|}E\sum_j K_{ij} a_j F. \tag{5}
$$

Consequently a marked equation followed by another source gives an
explicit cross deletion. Even when $S$ is the whole set and
$\omega_D(E)=0$, setting $E$ to zero inside arbitrary products would
discard data.

No gauge weight occurs in this change of basis. Integrate the remaining
density with the original single Haar measure and the original scalar
weight at the end. In particular neither its zeros nor the zeros of a
configuration Pfaffian require a special chart. Other independent
source noise, if present, stays separate from $T$.

## 3. Positivity used for the contraction

By the creation and deletion relations,
$\{\ell_i,\ell_j\}=0$ and $\{L_i,\ell_j\}=(C^{-1})_{ij}$.
The transpose identity in (1) implies $DC^{-1}=C^{-1}D^T$, which is
skew. Direct multiplication of the coefficient rows in (2) now gives

$$
 \{L_i,L_j\}=0,\quad\{L_i,L_j^*\}=\delta_{ij},\quad
 \{L_i,B_j\}=\delta_{ij},\quad \{B_i,B_j\}=0. \tag{6}
$$

In fact $D K^T+K D^T=0$, whereas
$D D^*+K K^*=1$. This last identity uses the massless half
normalization. Positivity here is solely the exterior Hilbert norm.
No conditional probability with density $\operatorname{Pf}(CD)$
enters.

In particular $q^2=(q^*)^2=0$. In $q q^*$ differentiating the newly
created $p$ yields $M$ and the remaining terms combine with $q^*q$
to yield $N$ by (6). Each $L_i L_i^*$ is an orthogonal projection and
they commute. The Laplacian

$$
 \Delta=q q^*+q^* q=M+N
$$

commutes with $q,q^*$ and has integer spectrum. Its only kernel is
the stated degree-zero range. Each slot halves the dimension of the
joint zero space of the previous slots. Indeed $L_i$ gives a unitary
from its unoccupied space to its occupied space with inverse $L_i^*$,
and both preserve all the other occupation projections. This proves
the dimension formula, including the empty set.

Use $G$ equal to $\Delta^{-1}$ on positive eigenspaces and zero on
the kernel, and put $h=q^*G$. Every statement here holds on the
algebraic polynomial sum. No domain assertion on unbounded bosonic
creators is needed. Commutation proves the two homotopy identities
and $\Pi_S h=h\Pi_S=0$. Finally

$$
 \|h v\|^2=\langle Gv,q q^*Gv\rangle
 \le\langle Gv,\Delta Gv\rangle=\langle v,Gv\rangle,
$$

which gives (3). In degree zero the stronger equality
$\|hE\|^2=\langle E,G E\rangle$ holds, since $q$ kills degree zero.
The primitive is the least-norm one for $E-\Pi_S E$ by orthogonality
to $\ker q$ on the next degree.

## 4. Exact source dependence

For degree $r$, the inverse used in $h$ can equivalently be taken
**after** applying $q^*$,

$$
 h_r=(M+r+1)^{-1}q^*|_r. \tag{7}
$$

There is no small denominator in (7). For any fixed $s=|S|$ the inverse
is a polynomial in $M$ of degree at most $s$, by interpolation on
$0,\ldots,s$. The univariate polynomial can have large coefficients,
so the uniform norm proof uses the spectrum above. Its finite degree
shows that a primitive of a coefficient of field degree at most $d$
has degree at most $d+2s+1$. Only the selected rows of $D$, their
conjugates and the fixed spin form are used. Gauge rotations act
unitarily on all three spaces when $S$ contains complete color
multiplets and the antifields transform with the equations. Then
$q,q^*,G,h,\Pi_S$ are equivariant. This applies at configurations with
stabilizers. One may also transport the selected subspace with the
frame.

For the full set, a degree-zero source $E$ with $\omega_D(E)=0$ has
a representation $E=\sum_i L_i E_i$ with
$\sum_i\|E_i\|^2\le\|E\|^2$. Indeed (4) says the nonzero functional
annihilates the image, and its codimension is one. Nonvanishing follows
already by evaluating on $T^{-1}(\lambda_1\cdots\lambda_n)$ with the
oriented top coefficient. The representation is valid through zero
ranks and does not imply that the representatives $E_i$ are local in
physical units when $S$ grows with the lattice.
