# Local Wilson fermion occupations in every bounded static sector

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e**.

Use [flatness (1),(4)](wilson_cube_flatness_dec20.md) and
[the path estimate (1)](wilson_cube_paths_dec20.md) at
**812acebb084eda8bf90a4a36812a89b25d2085db**, with their
signed thermal law, Gauss projectors, periodic spatial spin,
side and time period $N$, mass $m\in J\Subset(-1,\infty)$,
logarithmic coupling bounds and static tensor $S$. Keep
$h=1/\beta$, $\delta=h(1+\log\beta)+\epsilon_N^2$ and
$\epsilon_N=0$ for a maximizing list at prescribed parities.
The local spin cap is fixed.

## 1. The two cuts in a prescribed tree

Write $R=\lfloor\delta^{-1/48}\rfloor$. Thus $R$ tends to
infinity, $R\le\beta^{1/48}$ and $u=(h+\epsilon_N)^{1/2}
\le C R^{-12}$. In any cube of radius $D R$ in maximum
coordinate distance with fixed integer $D\ge4$, take a tree
with paths from its center in fixed coordinate order. Rotate
to its tree frame, using the path products to the center.
Outside the cube use the identity. Use this on the spatial
and kinetic diagonal probability measures, rotating the
canonical fermions and all spectator indices with the links.
Denote the resulting states by $\omega_s,\omega_k$.
No translation average is taken.

Use the canonical column $\Psi$ of annihilators $c$ followed
by creators $(c^\dagger)^T$. To distinguish the spectator $S$
write $S_0$ for the free one-body conjugation by $F_0=F(1)$
and $S(U)$ for that by $F(U)$, as in
[canonical source metric (1)–(5)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
Use [free modes (4)–(6)](../joint65_20261211/wilson_fock_limit_dec12.md).
In the free basis the eigenrows of $S_0$ above one are
annihilation rows, the adjoints have reciprocal eigenvalues.
At eigenvalue one use the ordinary annihilators for the
zero-energy block. For a single coordinate row $e$ at distance
at most $(D-2)R$ from the root and fixed real $s$ split
$$
                    e S_0^s\Psi=b+(b')^\dagger
$$
into these annihilation and creation parts. Uniformly in every
such coordinate, for $\omega=\omega_s$ or $\omega_k$,
$$
 \boxed{\displaystyle
     \omega(b^\dagger b)+\omega((b')^\dagger b')\le C_{D,J,s} R^{-2}.} \tag{1}
$$
The same bound holds in the free thermal state.
This includes an operator at the position of a specified
spectator. The proof uses a transfer comparison for a single
open color and does not use the spatially averaged energy deficit.

## 2. A one-step row inequality

Let $f$ be a row of norm at most a fixed constant, supported
inside radius $(D-1)R$, in the spin, creation/annihilation
and site slots. Apply $f$ separately in each of the three
colors to form the column of three operators $A(f)$ in the
tree frame. For $i=s,k$ let $n_i(f)$ sum the three squared
readings $\omega_i(A_j(f)^\dagger A_j(f))$ in the supplied
adjoint metric. The same definitions make sense for arbitrary
deterministic rows on the torus. We prove
$$
 \boxed{\displaystyle
      n_s(f S_0^{1/2})-C R^{-4}\le n_k(f)
                        \le n_s(f S_0^{-1/2})+C R^{-4}.}            \tag{2}
$$
Here $S_0$ acts identically on the three colors.
All $n_i$ are continuous quadratic forms bounded by
$3\|f\|^2$ from the canonical anticommutation relations.

In the original frame $A(f)$ is the sum of the individual
site rows transported along the tree to the root. This is an
equivariant map to the sector $S+x$ adding one adjoint at the
root $x$. Its squared norms on the two cuts are exactly
$n_s(f),n_k(f)$. The operator norm is bounded independently
of the support since each component has its row norm unchanged
by the orthogonal site matrices. The path lengths are at most
$3DR\le u^{-1/2}$ eventually. Since $K$ is trivial on Fock
space, the path estimate and Cauchy–Schwarz on the supported
coefficients give
$$
       \|W(A)-A\|_{S,k}+\|V(A)-A\|_{S,k}
           \le C R^{3/2} R u\le C R^{-9}.                           \tag{3}
$$
Indeed multiplying a transformed link entry by a canonical
coordinate on the left costs at most one. The adjoint in the
second line of [static transport (1)](wilson_static_transport_dec19.md)
has norm $\|V(A)^\dagger\|_{S+x,k}\le C R^{3/2}$ by
$V(A)^\dagger=W(A^\dagger)$ and (2) of the path proof
applied in $S+x$. For a contracted extra index, sum its three
components by Cauchy–Schwarz. The squared norm bound for
the scalar link entries uses the full output on the unchanged
spectator space before the contraction. This use needs only
a bounded ratio with enlarged cap, also when $S+x$ is not
maximizing.

On the spatial cut the relative conjugations are just
$F^{\pm1/2} A F^{\mp1/2}$. In the chosen frame, for every fixed
real $t$ and such a row,
$$
 \omega_s\big(\|f[S(U)^t-S_0^t]\|^2\big)^{1/2}\le C_t R^{-4}          \tag{4}
$$
with any one input color understood. Here $U$ is in the tree
frame and the expectation of the row norm uses the scalar
marginal. To check this, in the cube of side $2DR$ equation (1)
of flatness gives
$$
           \omega_s(E(Q))\le C_D(R^3\delta+\delta^{1/4})
                                             \le C_D R^{-12}.
$$
Each framed internal link is obtained by sorting at most
$C_D R$ steps of its tree loop. The swaps stay in the coordinate
box for a tree in fixed coordinate order: moving the one added
step to its slot crosses only the later coordinate runs, and
reverse steps in the same slot cancel. Even allowing $C_D R^2$
swaps, every resulting chord is bounded by
$C_D R^2\sqrt{E(Q)}$. Thus the maximum internal link chord has
root mean square at most $C_D R^{-4}$.

For completeness, the three triangular factors of the conjugation
matrix involve the finite stencils $P,B_m$ and the inverse of
$B_m$, where $B_m\ge(1+m)1$ by
[transport §2](wilson_static_transport_dec19.md). These factors,
their inverses and $S(U)^{\pm1}$ are uniformly bounded. Compare
with a field equal to the given framed links inside the cube and
identity on every remaining bond. Its operator norm difference
in the stencils from free is at most $C$ times the maximum
internal chord, by bounded incidence. The identity for the
difference of inverses gives the same for $S(U)$. The Cauchy
integral on a fixed contour about the common compact positive
spectrum avoiding the nonpositive axis gives it for every
fixed power $t$.

The change outside the cube costs $C_t e^{-c_t R}$ on $f$.
Indeed conjugate the stencils by the exponential of a small
constant times distance from the support of $f$, with either
sign. The operator norm change is at most $C$ times that
constant by unit range, and the same holds for inverses by a
Neumann series. Hence the conjugated resolvents on the contour
are uniformly bounded. In the difference of powers, expand
the resolvent difference and then each changed factor in
$S(U)$, using the inverse identity for $B_m^{-1}$ as well.
Each term contains one stencil difference at distance at
least $R-1$ from the row, with the entire preceding product
bounded in the conjugated norm. This proves the exponential
bound. On the kinetic cut (4) of flatness gives a root
mean square chord at most $C R^{-6}$ for each internal
plaquette. The sorting bound then gives at most $C_D R^{-4}$
in root mean square for each framed internal link. To obtain
(4) for a deterministic row there too, use the same resolvent
expansion from the given field to the free one. In each term
the factor just before the stencil difference has row
components at site $y$ bounded by
$$
 C\sum_{x\ {\rm sites}} |f(x)|e^{-c\,{\rm dist}(x,y)}
$$
by applying the exponential conjugation to single-site rows.
This deterministic bound has squared counting norm at most
$C'\|f\|^2$ by the summable kernel. Multiply by the finitely
many neighboring chord differences at $y$, use the individual
mean squares and the uniform norm bounds on all remaining
factors. The exterior terms retain exponential decay. This
proves the same row estimate on the kinetic cut.

Insert (3) and spatial (4) into the two inequalities of static
transport (1). The opposite-cut norm of the spatial adjoint
is bounded by the same uniform conjugation bounds for the
row. The ratio $\tau_{S+x}/\tau_S$ is at most $e^{\epsilon_N}$
in general, and at most $3^{1/N}$ at a maximizing list by
fusion. For nonnegative $a,b$ use
$a^{1-1/N}b^{1/N}\le a+b/N$.
The resulting errors in squared norms are at most
$C(R^{-4}+\epsilon_N+R^3/N)$, giving (2).
This argument uses the exact spinor field normalization
of the coherent map with no extra hopping factor.

## 3. Suppression of the occupied annihilation rows

We work at the actual $N,m$. The free symbol $S_0(k)$ is
[free modes (4)](../joint65_20261211/wilson_fock_limit_dec12.md)
on the periodic three-dimensional grid, with eigenvalues
$e^{\pm E_m(k)}$, and
$$
       E_m(k)\le a\quad\Longrightarrow\quad |k|\le C_J a
                     \quad(0<a\le1)
$$
by its (5). Put $a=R^{-2/3}$ and take a fixed smooth scalar
function $\chi$ equal to zero on $(-\infty,1]$ and one on
$[2,\infty)$, between zero and one. For $j\ge0$ integral or
half-integral let
$$
        f_j=e S_0^{s-j}\chi((S_0-1)/a)
$$
with the input color suppressed. The band omitted from the
annihilation part has squared row norm at most
$C(a+1/N)^3\le C'R^{-2}$, including any zero block. Indeed
the Fourier transform of the site row has squared norm
$1/N^3$ at each momentum and the grid count is bounded
by $C(1+Na)^3$.

The rows $f_j$ have bounded norm and their norm outside
distance $R$ of the selected site is at most $C R^{-7}$
uniformly in $j$. Here is a derivative proof. On the positive
spectral interval the scalar function
$\lambda^{s-j}\chi((\lambda-1)/a)$ extends with a fixed smooth
compact upper cutoff. Its derivatives of order $q$ are bounded
by $C_{q,s}a^{-q}$ since $j^k e^{-caj}\le C_k a^{-k}$ on
the nonzero range of the cutoff, for each $k\ge0$.
Fourier inversion of this scalar function and $q+2$ integrations
by parts bound the integral of its Fourier modulus weighted
by $(1+|t|)^q$ by $C_{q,s}a^{-q-2}$. For the matrix exponential
$e^{itS_0(k)}$, differentiation in a momentum component inserts
$it\,\partial S_0$ between two unitary exponential factors
integrated over the unit interval. Repetition through order
$q$ gives a bound $C_q(1+|t|)^q$ since the free symbol and
these derivatives are bounded uniformly in $m\in J$.
Hence the matrix function has momentum derivatives through
order $q$ bounded by $C_{q,s}a^{-q-2}$. By integration by
parts its spatial Fourier coefficients at displacement $y$
have norm at most $C_{q,s}a^{-q-2}(1+|y|)^{-q}$.
Sampling the periodic grid sums these coefficients over
congruent displacements by absolute convergence. With $q=36$
the absolute tail is bounded by
$C R^{3-36}a^{-38}=C R^{-23/3}$. This proves the required
norm bound, including the periodic images.

Truncate $f_{j+1/2}$ to the support in §2. The error in each
term of (2) is at most $C R^{-7}$ by the row bound just proved
and the uniform norm of the fixed half powers. Thus for integer
$j\ge0$,
$$
 n_s(f_j)\le n_k(f_{j+1/2})+C R^{-4}
                 \le n_s(f_{j+1})+2C R^{-4}.
$$
Sum up to $j=R-1$. Since $\|f_R\|\le C e^{-c a R}$ this
gives $n_s(f_0)\le C R^{-3}$. The same proof starting at
$1/2$ and the upper bound of (2) at $f_0$ give
$n_k(f_0)\le C R^{-3}$. The omitted band now costs
$C R^{-2}$ in each squared reading. For the creation part
take the adjoint first, replacing the coordinate by its
canonical adjoint and $s$ by $-s$. This proves (1).
In the free thermal state occupations outside the omitted
band are at most $e^{-cNa}$ by the eigenrow formula, with the
same small-band bound.

The [exact tests](check_wilson_cube_occupation_dec20.py) check
the two centering inequalities, reciprocal rows, the low-band
count and the error powers. The spatially uniform result uses
the analytic iteration and allows the zero-energy block.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
