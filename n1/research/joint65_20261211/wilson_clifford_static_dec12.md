# Static adjoint sources in the complete Wilson Fock space

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4**.

## 1. An adjoint at any site, including on top of other charges

Take the [physical Wilson transfer](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
on a periodic spatial box of side $N\ge8$. Keep the periodic gauge
variables, the ordinary antiperiodic fermion trace with integer period
$M\ge3$, $\beta=4/g^2\ge4$, real $m>-1$, the full negative Majorana
exponent with the original division by $\operatorname{Pf}(C)$.
Let $R$ be any finite tensor product of static representations,
with the trivial product denoted by $1$. Write $\mathcal H_R$ for
the invariant subspace with this product as extra site factors,
using exactly the [temporal-link rule](../wilson_physical_flux_current/ward_compression.md).
We use nonzero input spaces. With $B$ the spatial Wilson weight times
the canonical Fock density and $K$ the positive temporal gauge
convolution, put

$$
 G_R=B^{1/2}K^{1/2},\qquad T_R=G_R^\dagger G_R,\qquad
 Z_R=\operatorname{Tr}_{\mathcal H_R}T_R^M .
$$

Both factors act trivially on the static indices before restriction.
The neutral $Z_1$ is the actual signed partition. For a site $x$
use $R'$ for $R$ with one more adjoint at $x$. For positive compact
operators write $\lambda_i$ in nonincreasing order with multiplicity.
Use the scalar comparison bound

$$
 C(m)=32\max\{7+m,(1+m)^{-1}\}.
$$

We prove

$$
 \boxed{\displaystyle
 \lambda_i(T_{R'})\ge C(m)^{-1}\lambda_i(T_R)
              \quad\text{for every }i.}                              \tag{1}
$$

Consequently for **any** number $p$ of adjoints, allowing repeated
sites and arbitrary separations,

$$
  \left(\frac{Z_{R\otimes\mathrm{Ad}^{\otimes p}}}{Z_R}\right)^{1/M}
        \ge C(m)^{-p}.                                                \tag{2}
$$

The sites of the tensor copies are understood as specified. The
bound also holds for the ratio of operator norms. For a single
added adjoint the new contribution is present already in the
opposite fermion parity. Complementary occupations are all retained.

For the proof use one of the two canonical spin components at $x$.
Write $c_i$ for its three annihilation operators in an orthonormal
real color frame. On the full Fock space $\xi_i=c_i+c_i^\dagger$
is a self-adjoint unitary by the canonical anticommutation relations.
For the corresponding orthonormal basis $e_i$ of the added triplet define

$$
                 L\psi=3^{-1/2}\sum_{i\ \mathrm{colors}}
                                     \xi_i\psi\otimes e_i .
$$

This is an isometry and a site intertwiner since the adjoint is real
orthogonal. It reverses fermion parity, commutes with kinetic
convolution on the unconstrained spaces and carries $\mathcal H_R$
into $\mathcal H_{R'}$. The factor $3^{-1/2}$ makes the three-component
map isometric. No Berezin row or Wilson weight is rescaled.

For a pointwise check of constants, [the full source Gram matrix
(1)–(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
uses a positive matrix $S$ on the linear span of all canonical
annihilation and creation operators. Its triangular factors have
norms at most $1+3=4$ and so do their inverses. The middle factor
and its inverse have norm at most $\max\{7+m,(1+m)^{-1}\}$.
The square-root similarities of $B$ act by $S^{1/2}$ or $S^{-1/2}$
on this span. A row of Euclidean norm $h$ has operator norm at most
$h$ by its scalar anticommutator with its adjoint. In particular

$$
 \|B^{\pm1/2}\xi_i B^{\mp1/2}\|\le\sqrt{C(m)},\qquad
 \|B^{\pm1/2}L B^{\mp1/2}\|\le\sqrt{C(m)}.
$$

In the second expression use the direct sum in the output color.
The scalar magnetic factor cancels. The lower comparison follows
by applying the bounded left inverse $B^{1/2} L^\dagger B^{-1/2}$.
Thus

$$
 G_{R'} L=(B^{1/2} L B^{-1/2})G_R,\qquad
 C(m)^{-1}T_R\le L^\dagger T_{R'}L\le C(m) T_R .                         \tag{3}
$$

Apply the variational principle to the isometric image of each
leading spectral subspace. This gives (1), including the
parity-restricted version, then (2) by iteration. The upper
inequality in (3) bounds the compression only.

For $0\le d\le M$ consider the ordered charged interval in the
original trace,
$$
 W(d)=\frac1{Z_R}\operatorname{Tr}_{\mathcal H_R}
                   (T_R^{M-d} L^\dagger T_{R'}^d L).
$$
Then
$$
 \boxed{ W(0)=1,\qquad
  C(m)^{-d}\le W(d)\le
          \min\left\{\left(\frac{\|T_{R'}\|_M}{\|T_R\|_M}\right)^d,
          C(m)\left(\frac{\|T_{R'}\|_M}{\|T_R\|_M}\right)^{d-1}\right\}
                \quad(1\le d\le M).}                                \tag{4}
$$

Indeed in the two energy bases this is the mean of
$(\lambda_j(T_{R'})/\lambda_i(T_R))^d$ with weights
$\lambda_i(T_R)^M|\langle j,L i\rangle|^2/Z_R$. At fixed cutoff
the transfers are injective and these weights sum to one. The
mean at $d=1$ is at least $C(m)^{-1}$ by (3). Apply Jensen.
The first upper bound uses Schatten Hölder directly. For the second
use (3) to factor $T_{R'}^{1/2}L=Y T_R^{1/2}$ with
$\|Y\|\le\sqrt{C(m)}$. Define $Y$ on the range by this equality
and extend by continuity. Use Hölder on the remaining powers
$d-1,M-d+1$.

The maps in (4) are specified at kinetic cuts. The adjoint runs
between the two cuts by the original Haar projections. For
$1\le d<M$, to read the fermionic ends, [the ordered source formula (8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md)
in canonical units places an annihilation on the left of its
slice factor and a creation on the right. Thus at a cut between
two factors the two contributions to $\xi_i$ use the annihilation
on the right-hand slice or the creation on the left-hand slice,
moving through the kinetic square roots on the unprojected space.
Keep the static indices at that cut. When the ends use the same
slice the product with annihilation on the left and creation on
the right is the joint row $c_i B c_j^\dagger$, with the stated
order. Counting physical charged Haar gaps from left to right
in $L^\dagger T_{R'}^d L$ gives $d-1$, plus one if the left
end creates and one if the right end annihilates. This uses the
unprojected convolution between the two neighboring spatial
factors before restriction by the intertwiners.

At coincident cuts $W(0)$ is the isometry identity. At $d=M$
there is no neutral factor. Keep the single ordered cut matrix
$L L^\dagger$ in the charged trace, with entries $\xi_i\xi_j/3$.
In placing terms on adjacent slices, move creators to the left
at this cut, in particular retaining
$c_i c_j^\dagger=\delta_{ij}1-c_j^\dagger c_i$. This uses no
multiplicative rule for a coincident Berezin source. No continuum
normalization or mass gap for a propagating gluino follows.

## 2. Every bounded static cluster

Take the list and cluster conditions of
[the static comparison (1)](wilson_static_frames_dec12.md).
Namely the number of legs, their spins and cluster diameters are
bounded and the sum of doubled spins in each cluster is even.
For $m$ in a fixed compact interval $J\subset(-1,\infty)$ and
$M\ge3$ including $M=\infty$ we improve the **lower** bound to

$$
                     \boxed{\|T_R\|_M\ge c_J\|T_1\|_M .}             \tag{5}
$$

Here the constant also depends on the fixed charge data. The
assertion is for spatial boxes large enough to accommodate a
bounded number of distinct auxiliary sites, depending only on
those data. This removes the factor $\beta^{-2s}$ in that
direction, where $s$ was the total spin. A genuine irreducible
spin greater than one cannot be treated by merely tensoring (1)
and discarding unwanted summands.

In each cluster transport the legs to the base by fixed spatial
paths. Select one irreducible summand of integer spin $j$ in their
tensor product there. Use a disjoint set of $n$ nearby sites
for this cluster with $2n\ge j$, $n\ge1$. They can be chosen by
taking unused sites in a fixed enlarged ball. Transport their
Fock color actions to the base by the same type of paths. At
the common base let $\mathcal F_n$ denote this finite Fock space.
It contains every integer spin from zero through $2n$. Indeed
each site's two triplets have exterior algebras containing both
spin zero and spin one, and their tensor powers fill the indicated
interval. There are no higher spins.

For every irreducible input copy of spin $q$ in $\mathcal F_n$,
the tensor product of spin $|q-j|$ with spin $j$ contains spin $q$.
Choose an isometric intertwiner on that copy to
$\mathcal F_n\otimes V_j$ using one such output copy of spin
$|q-j|$, and extend by zero on the other inputs. Here $V_j$
is the spin-$j$ space. These maps may be chosen of definite
parity by choosing copies of definite parity. Insert the
selected summand isometrically in the actual cluster output.
Undo all the transports and multiply the maps over clusters in
a fixed order. This gives finitely many maps $f_i$ on the entire
gauge and fermion space, with
$$
               \sum_{i\ \mathrm{maps}}f_i^\dagger f_i=1 .            \tag{6}
$$

Each map takes the neutral physical space to the required charged
space. Composition of the local identities gives (6) directly
in reverse order. The local Fock matrix units are finite
polynomials of bounded coefficient sum in the canonical operators,
by using the local empty projection and creation and annihilation
strings. This realizes the embeddings in the full graded algebra.
The gauge coefficients are polynomials of bounded degrees in
the finitely many path links. Indeed a spin is a symmetric power
of the fundamental, the local exterior action is finite and
inversion on the group takes the adjoint. The bounds are uniform
if different paths intersect.

By §1 and (6),
$$
 \begin{aligned}
 1&=\sum_{i\ \mathrm{maps}}
     (B^{1/2} f_i^\dagger B^{-1/2})(B^{1/2}f_i B^{-1/2}),\\
 \|B^{1/2} f_i^\dagger B^{-1/2}\|+\|B^{1/2} f_i B^{-1/2}\|&\le C_J .
 \end{aligned}                                                       \tag{7}
$$
Let $P_L$ restrict each of the path links to doubled spin at
most $L=\lceil A\beta\rceil$ and be identity on the rest.
The [finite-band argument (7)](wilson_static_frames_dec12.md)
applies entry by entry, since the Fock matrices commute with the
kinetic convolution. It gives
$\|K^{-1/2}f_i K^{1/2}P_L\|\le C_A$
as an operator between the two sectors. Apply (7) to $G_1P_L$.
For each term use
$$
       B^{1/2} f_i B^{-1/2} G_1P_L
          =G_R(K^{-1/2} f_i K^{1/2}P_L).
$$
Taking the Schatten $2M$-norm gives
$\|G_1P_L\|_{2M}\le C_{J,A}\|G_R\|_{2M}$.
On the omitted labels use [the transfer tail (3)](wilson_static_frames_dec12.md)
in the neutral sector to bound
$\|G_1(1-P_L)\|_{2M}\le\tfrac12\|G_1\|_{2M}$ by choosing a
fixed sufficiently large $A$. Combining these inequalities and
squaring proves (5).


## 3. The subspace left in the reverse comparison

Take $R$ to be one adjoint at $x$. Denote the three Hermitian
spin-one generators in the charged color space by $J_{\rm A}^k$,
with components $-i\epsilon_{kij}$ in its orthonormal real basis
and $\epsilon_{123}=1$. Let $J_{\rm F}^k(y)$ be their second
quantizations on both Fock triplets at a site $y$. At $y=x$ use
the four maps to the neutral space
$$
 A_{\alpha,-}v=\sum_{i\ \mathrm{colors}} c_{\alpha,i} v_i,
 \qquad A_{\alpha,+}v=\sum_{i\ \mathrm{colors}} c_{\alpha,i}^\dagger v_i ,
$$
where the two spin components are indexed by $\alpha$ and $v_i$
are the adjoint components of the input. They obey the exact
matrix identity
$$
 \sum_{\alpha,\pm\ \mathrm{rows}}A_{\alpha,\pm}^\dagger A_{\alpha,\pm}
          =2\,1-\sum_{k\ \mathrm{generators}}J_{\rm A}^k J_{\rm F}^k(x).
                                                                         \tag{8}
$$
Indeed the components at $i,j$ on the left are
$2\delta_{ij}+\sum_{\alpha\ \mathrm{spin}}(c_{\alpha,i}^\dagger c_{\alpha,j}
-c_{\alpha,j}^\dagger c_{\alpha,i})$. Contracting the two alternating
tensors on the right gives exactly this expression. For Fock
spin $q$ the scalar product on the right has eigenvalue
$[l(l+1)-2-q(q+1)]/2$ at total spin $l$. The kernel is precisely
$q=2,l=3$. Every other eigenvalue of (8) is at least one.

Let $\Pi$ project onto this total-spin-three space, including
all copies. In the kinetic thermal probability one has
$$
 \boxed{\displaystyle
     \frac{\operatorname{Tr}[(1-\Pi)T_R^M]}{Z_R}
              \le C_J\frac{\|T_1\|_M}{\|T_R\|_M}.}                    \tag{9}
$$
In fact for each of the four maps $A$, the same commutation
as in (3) gives $G_1 A=(B^{1/2} A B^{-1/2})G_R$.
We need a bound on $G_R A^\dagger A$, which follows by
putting the adjoint on the opposite side,
$$
 G_R A^\dagger A=(B^{1/2} A^\dagger B^{-1/2})G_1 A .
$$
By §1 the first factor is bounded. On the left of (8) take
the inverse on the orthogonal complement of the kernel and zero
on the kernel. This operator has norm at most one and preserves
the constraint. Sum the four identities and right multiply by
this inverse. It follows that
$\|G_R(1-\Pi)\|_{2M}\le C_J\|G_1\|_{2M}$. For any physical
projection $P$ we have
$$
 \frac{\operatorname{Tr}(P T_R^M)}{Z_R}
   \le\frac{\|T_R^{1/2}P T_R^{1/2}\|_M}{\|T_R\|_M}
   =\frac{\|G_RP\|_{2M}^2}{\|T_R\|_M}
$$
by Hölder and equality of the nonzero spectra. This proves (9).
In particular an upper bound for the ratio in (5) for this $R$
is equivalent to one for
$\|G_R\Pi\|_{2M}^2/\|T_1\|_M$ by the triangle inequality.
The statement holds also at $M=\infty$ for this norm comparison.

## 4. The corresponding spatial statement on every fixed region

Choose any set of $n$ distinct sites with paths of length at most
$d$ to $x$. Transport the site color actions to $x$ along those
paths. In the common frame let $\Pi_n$ be the projection onto
total spin $2n+1$ of the static triplet and these Fock spaces.
It is a gauge-equivariant multiplication. Put
$T'_R=G_RG_R^\dagger$ for the spatial-centered transfer. For
$m\in J$, some $C_{J,d,n}<\infty$ and $\delta_J>0$ independent
of volume, coupling and period,
$$
 \boxed{\displaystyle
   \frac{\operatorname{Tr}[(1-\Pi_n)(T'_R)^M]}{Z_R}
       \le C_{J,d,n}\left(\frac{\|T_1\|_M}{\|T_R\|_M}\right)^{\delta_J}.}
                                                                         \tag{10}
$$

Use $A$ as in (8) for each site, transporting its color to $x$
before contraction. Their sum of squares equals $2n\,1$ minus
the scalar product of the static spin with the total transported
Fock spin, by (8). The maximum possible scalar product at spin
$q$ is $q$. It follows that the sum dominates $1-\Pi_n$.
For each such $A$ we estimate
$$
 \frac{\operatorname{Tr}(A^\dagger A (T'_R)^M)}{Z_R}
       \le\frac{\|A G_R\|_{2M}^2}{\|T_R\|_M},                         \tag{11}
$$
by the same positive insertion and Hölder as for (9). Here
the trace on the left uses multiplication **after** the spatial
square root. This is why (9) alone would not give (10).

The map $B^{-1/2} A B^{1/2}$ is a linear combination of
annihilators and creators with link-dependent rows. For each
integer $s\ge1$ it admits an equivariant polynomial approximation
$A_s$ with the following bounds, for constants $c,C>0$ depending
on $J$ and prefactors allowed to depend on $d$,
$$
 \begin{aligned}
  \| A-B^{1/2}A_s B^{-1/2}\|&\le C_d e^{-cs},\\
  \text{sum of absolute polynomial coefficients of }A_s
           &\le C_d e^{Cs},\\
  \text{degree in fundamental links}&\le C(d+s).
 \end{aligned}                                                       \tag{12}
$$

We give details to ensure the degree is linear in $s$.
In the Gram formula write $H=M_{\rm row}^{-1}$ for the one-body
matrix in (6) of the [source metric](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
($M_{\rm row}$ is its $M$, distinct from the time period).
Then $H$ is nearest neighbor and
$$
 H^{-1}=(m+4)^{-1}\sum_{k\ge0\ \mathrm{series}}
                           [1-H/(m+4)]^k .
$$
The $k$th power has norm at most $(3/(m+4))^k$. The pairing
matrix is nearest neighbor with norm at most three. By (3) of
the same source, $S$ and $S^{-1}$ have bounded norm. For some
fixed $b$ larger than both norm bounds put $X=1-S/b$. Then
$\|X\|\le1-b^{-2}$. In the ordinary binomial series for
$b^{\pm1/2}(1-X)^{\pm1/2}$ drop outer powers higher than $s$.
This gives operator error $C e^{-cs}$, since each binomial
coefficient has modulus at most one. Either sign is allowed,
and the adjoint versions have the same estimates.

In the retained outer products insert the displayed series for
$H^{-1}$ and its transpose. In **each product** drop terms for
which the sum of the inner powers exceeds $D s$. Indeed taking
a fixed $z>1$ with $3z/(4+\min J)<1$, the sum of term norms
weighted by $z$ to that sum is bounded by $C_0^s$ up to a
constant, by multiplying the geometric majorants. Take $D$ so
that $C_0 z^{-D}<1$. This proves the same exponential error for
a total degree $O_J(d+s)$. Each nearest-neighbor stencil factor
has bounded sum of absolute row coefficients, including the
spin entries and the bounded-degree adjoint link expansion.
There are at most exponentially many choices of term type and
compositions of at most $Ds$ into at most $C s$ parts.
Multiplying the row bounds proves the coefficient assertion.
The full expansion respects site actions termwise in its
stencil factors. All used links are within distance $C(d+s)$
of $x$. The linear-row anticommutator bound, also after conjugation
back by $B^{1/2}$ using §1, proves the first line of (12).
This reasoning does not apply an inverse of the many-time
signed matrix.

Let $P_L$ now cut all these bonds at $L=\lceil A_0\beta\rceil$
in the charged sector. For $s\le\beta$,
$$
 \|K^{-1/2} A_s K^{1/2} P_L\|\le C_{d,A_0}e^{C_{A_0}s}.              \tag{13}
$$
Indeed a fundamental link entry changes just one doubled label
by one in absolute value. On labels through $L+C(d+s)$ its
conjugation by the half convolution has bounded norm by
$\lambda_l/\lambda_{l+1}\le1+2(l+2)/\beta$ for the one-link
eigenvalues of [the static estimate (7)](wilson_static_frames_dec12.md).
For a uniform growth rate independent of $d$, assume first
$\beta\ge1+d$. Factor a monomial into its fundamental entries
and insert the successive enlarged cutoffs. The ratios
telescope, each factor has two output bands, and the Fock
entry commutes with $K$. Sum with (12). Enlarging prefactors
will handle bounded $\beta$ in (10).

Write $Q=\|T_R\|_M/\|T_1\|_M$, so by [the static result
(1)](wilson_static_frames_dec12.md) and (1) here
$C(m)^{-1}\le Q\le C_J\beta^2$. Split $A G_R$ on the right
by $P_L$ and its complement. On the low part (12) costs
$C_d e^{-cs}\|G_R\|_{2M}$ and the approximated map is exactly
$G_1(K^{-1/2} A_s K^{1/2} P_L)$. The high part costs
$C_d(1+s)^3 e^{-c'\beta}\|G_R\|_{2M}$ by the
[charged estimate (3)](wilson_static_frames_dec12.md) and
a union bound on the bonds for sufficiently large fixed $A_0$.
In particular
$$
 \frac{\|A G_R\|_{2M}}{\|G_R\|_{2M}}
    \le C_d\left(e^{-cs}+e^{C_{A_0}s} Q^{-1/2}
                             +(1+s)^3e^{-c'\beta}\right).             \tag{14}
$$
For large $Q$ take $s=\lfloor\log Q/[4(1+C_{A_0})]\rfloor$.
Eventually $1\le s\le\beta$ by the polynomial bound. Equations
(11) and (14) give (10) with a positive exponent. Bounded $Q$
uses probability at most one. All the arguments allow other
sites in the chosen set to lie on the paths.

Thus any divergent one-adjoint norm ratio forces maximal
transported Fock spin on every prescribed fixed finite region
in the charged spatial state, in addition to (9) at the kinetic
cut. Ruling out that behavior uniformly in the signed interval
remains necessary for this approach. A neutral state estimate
alone would concern a different trace.

[Exact checks](check_wilson_clifford_static_dec12.py) exercise
the Fock maps, missing channel, spectral inequalities, transported
colors and stencil counts.
