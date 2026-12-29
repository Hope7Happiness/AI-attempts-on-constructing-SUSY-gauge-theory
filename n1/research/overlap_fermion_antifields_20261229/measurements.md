# Which spectator measurements detect the remaining class?

Use [the centered complex](centered.md) at a fixed admissible link field.
All values below are undivided field-order insertions. The distinction
between a centered product and the action of bare multipliers matters
even for two letters.

## 1. Orthogonal coordinates from the original law

Write $\langle v,E\rangle=\omega_D(E)$, with the inner product antilinear
on the left. The normalization is $\|v\|=1$. Indeed in
[Occupied words §1, (3)](../overlap_adjoint_20261205/overlap_occupied_words_dec24.md)
the increasing centered monomial coefficients, after multiplication
by the phases $\mathrm i^k$ on whole words of length $k$, are precisely
the coordinates of the normalized occupied ket against the reversed
adjoint words. These are an orthonormal basis by the CAR and
$X_i\Omega_+=0$ as [corrected here](../overlap_adjoint_20261205/overlap_occupied_words_erratum_dec28.md).
The claim includes the degrees made compulsory by index. The empty-word
component alone can be zero.

Equation (4) of the centered proof gives $L_i^* v=0$ for every $i$.
For $I=(i_1<\cdots<i_k)$ put

$$
 v_I=L_{i_k}\cdots L_{i_1}v,\qquad
 A_I(E)=\omega_D(L_{i_1}^*\cdots L_{i_k}^* E).
$$

The $v_I$ are orthonormal by (6), and their count is the whole dimension.
The projection onto the joint kernel of occupations with labels in $S$
keeps precisely $I\subseteq R=S^c$. In particular

$$
 \operatorname{dist}(E,\operatorname{im}q)^2
 =\|\Pi_S E\|^2=\sum_{I\subseteq R}|A_I(E)|^2. \tag{1}
$$

The distance here is in degree zero. This is a test of the *same*
equations and the same configuration. Each $L_i^*$ is the indicated
adjoint on the finite list of centered source coefficients, with both
an insertion and an ordered deletion. Thus all entries in (1) are
available as linear combinations of physical measurements.

## 2. An equivalent list using ordinary bare spectators

An alternative list uses no differentiated spectator. For the same $I$
define $M_I(E)=\omega_D(B_{i_1}\cdots B_{i_k}E)$. These are the original
bare $(-C\lambda)$ insertions ahead of $TE$. Put

$$
 Z=C(1-2D^*),\qquad
 \tau_R=\sum_{i<j,\ i,j\in R} Z_{ji}\,u_i\wedge u_j
$$

in an exterior space on the spectator indices $R$ with basis $u_i$.
Package either list as $\mathbf M=\sum_I M_I u_I$ and similarly
$\mathbf A$. Then

$$
 \boxed{\quad \mathbf M=\exp(\tau_R)\wedge\mathbf A,\qquad
       \mathbf A=\exp(-\tau_R)\wedge\mathbf M .\quad} \tag{2}
$$

Indeed $\{B_i,L_j^*\}=Z_{ij}$ by (2) of the centered proof, since
$K^*=C(1-D^*)$ for $K=(1-D)C^{-1}$. The $2n$ linear operators
$L,L^*$ are a basis of the $2n$ creation and deletion rows by the CAR.
Consequently

$$
 B_i=L_i^*+\sum_j Z_{ij} L_j,\qquad Z^T=-Z,\qquad ZZ^*=1.
$$

Skewness follows from $\{B_i,B_j\}=0$, and unitarity from (1) of the
centered proof. Move each $L$ left until it hits $\omega_D$, where it
vanishes. Each paired ordered pair $i,j$ (earlier $i$, later $j$)
contributes $Z_{ji}$, with the sign of moving $j$ across the intervening
letters. The unpaired ordered indices give $A$. This accounts for every
matching exactly once. Expansion of the exterior exponential has the
same signs and the factorial cancels the order of the pairs. In particular
$M_{ij}=A_{ij}+Z_{ji}A_\varnothing$. Reversing that scalar sign in (2)
would already spoil recovery from the two-letter measurement.

It follows that a source is exact for the selected equations precisely
when **all** its complementary bare moments vanish. This is also
immediate by integrating first over the $(-C\lambda)$ coordinates in $S$
in (4), but (1),(2) give the norm and conditioning of the test.

### Exact cost of removing the bare contractions

Let $\sigma_\alpha$ be one singular value per nonzero skew pair of the
compression $Z_{RR}$. Both directions of (2) have the same operator norm

$$
 \prod_\alpha\frac{\sqrt{4+\sigma_\alpha^2}+\sigma_\alpha}{2}
 \ \le\ \left(\frac{1+\sqrt5}{2}\right)^{\lfloor |R|/2\rfloor}. \tag{3}
$$

For completeness let $T$ be the skew coefficient matrix of $\tau_R$
and use the antilinear map $x\mapsto T\bar x$. Its square is $-TT^*$.
On an eigenspace of $TT^*$ of eigenvalue $\sigma^2>0$ it is $\sigma$
times an antiunitary of square $-1$, since
$\|T\bar x\|^2=\langle x,TT^*x\rangle$. A unit vector and its normalized
image are orthogonal by skewness and span an invariant plane. Iterating on
the orthogonal complement gives the unitary skew decomposition. In the
induced orthonormal exterior basis, each plane contributes the identity
on the two one-letter states and a triangular shear of size $\sigma$
on the vacuum and the pair. The larger singular value of this shear or
its inverse is $(\sqrt{4+\sigma^2}+\sigma)/2$. The plane factors are
even and give a tensor product. Every $\sigma$ is at most one.
For $R$ the whole space all $\sigma$ equal one, so the exponential
cost is sharp on the full measurement list. Orthogonal measurements (1)
avoid this cost exactly.

## 3. Literal centered multiplication has a different radical

For centered multiplication with no cross correction, define

$$
 \mathcal N_D=\{E:\omega_D(FE)=0\ \text{for every centered }F\}.
$$

This ideal is exactly

$$
 \boxed{\ \mathcal N_D=
   \big\langle f\psi:\ f(1-D)=0\big\rangle_{\Lambda},\qquad
   \dim(\mathscr E/\mathcal N_D)=2^{\operatorname{rank}(1-D)}.\ } \tag{4}
$$

For a row $f$, write $e(f)=\sum_i f_i e_i$. The identity
$e=L+(1-D)\ell=L-K B$ shows $e(f)=fL$ on the displayed row kernel.
Move this factor to the front of the centered product with its exterior
sign and use (4) of the centered proof. This proves inclusion of the
whole generated ideal, whose quotient has the indicated dimension.

To prove equality, select $b=\operatorname{rank}K$ rows of $-K$ forming
a basis of its row space and use all increasing subwords of the
corresponding $e_i$ as tests. Expand each $e_i$ in $L,L^*$.
Moving the $L$ terms left as above shows that the degree $k$ part of
the measurement in the coordinates $A_I$ is precisely the wedge of
those $k$ rows of $-K$. All other contributions have lower degree.
For each $k$ these wedges are independent. Thus the $2^b$ tests are
independent, which proves the dimension and equality. No inverse of a
small singular value was used in the proof.

The distinction can be seen at the two algebraic endpoints. At $D=0$
the empty Pfaffian value vanishes in positive dimension, but the centered
pairing is nondegenerate. At $D=1$ all nonconstant centered monomials
are invisible to literal centered multiplication. At either endpoint the
bare moments still detect the entire list in (2). These are endpoint
checks on the algebra. No assumption is made that the entire physical
operator equals either endpoint. On the actual lattice (4) is pointwise
in the links and refers to all field-order coefficients, including open
indices. Restricting to gauge singlets or passing to a continuum null
space requires its own argument.
