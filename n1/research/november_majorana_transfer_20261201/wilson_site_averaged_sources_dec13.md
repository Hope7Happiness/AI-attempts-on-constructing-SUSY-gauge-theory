# A free comparison for all independent site singlets of growing Wilson sources

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. The site average

Keep [growing singlets (1)–(2)](wilson_growing_singlets_dec13.md)
**b8c2cbc05b11903ab7269a2a1c563fd91a9b234d**. In particular $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact
positive interval, $q=(\log\beta)/\sqrt\beta$,
$-cg^2<m\le1/2592$ and $0<c<c'<2G_0+4I_W$ fixed.
Use the periodic gauge and spatial spin fields,
antiperiodic time spin and full signed Wilson–Majorana
integral $Z_B$ with the negative exponent, charge
divisor, original odd tags and Haar weight
$d\mu_\beta=e^{-S_W/g^2}dU$. Use the same complex
spin sources times the color identity,
$B=B_0+B_1$, $CB_i$ skew for charge $C$.
Keep the undivided vacuum $P_m(B;U)$, original
partition $Z_m=Z_m(0)$ and
$\ell(B)=\operatorname{Tr}(D_{\rm f}^{-1}B)/2$
at the identity-link matrix $D_{\rm f}$.

Write $b_x=\|B_1(x)\|_{\rm op}$, $L=\sum_{x\ {\rm sites}} b_x$,
$J_2=\sum_{x\ {\rm sites}} b_x^2$. Take external
weights $T(x)=\sqrt{e_x}\,1$ on each site with
$e_x\ge0$ deterministic and $M=12\sum_{x\ {\rm sites}} e_x$.
Take $V q^2\|B_0\|_{\rm op}\le R$ and either range
of growing singlets (1), so in particular
$J_2+\sum_{x\ {\rm sites}} e_x^2\le R+1$, reducing
its $\epsilon$ to at most one if necessary.

On exterior polynomials in all $12V$ external
tags define $\mathcal P$ by averaging the replacements
$\eta(x)\mapsto\operatorname{Ad}(g_x)\eta(x)$
over independent site Haar probabilities on $SU(2)$.
This contraction for the Hilbert coefficient norm
$\|\cdot\|_1$ retains all degrees invariant under
those rotations. Define the full free polynomial

$$
 \mathcal F_{\rm f}
       =e^{-\ell(B_1)} Z_{B_1}(T\eta;1)/P_m(0;1).
$$

For every fixed scaled-face spectator $S$ as in
growing singlets, with no restriction on placements,

$$
 \boxed{\begin{aligned}
 &\frac1{Z_m}\int |S|\,
   \left\|\mathcal P\left[
       e^{-\ell(B)}Z_B(T\eta;U)
        -e^{-\ell(B_0)}P_m(B_0;U)\mathcal F_{\rm f}
                  \right]\right\|_1d\mu_\beta\\
 &\hspace{35mm}\le C_{R,S}\left(q\sqrt{L+M}
                  +\frac{\sqrt{J_2+\sum_{x\ {\rm sites}}e_x^2}}
                          {\beta^{1/4}}\right).
 \end{aligned}}                                                       \tag{1}
$$

For $M=0$ there is no projection to perform.
In particular (1) compares the entire local
mass response with its free Pfaffian, even at
a zero of that Pfaffian. For either allowed range of $M$ and
a gauge-invariant scalar spectator $S$, one has

$$
 \begin{aligned}
 &\frac1{Z_m}\left\|
   \int S e^{-\ell(B)} Z_B(T\eta;U)d\mu_\beta
   -\left(\int S e^{-\ell(B_0)}P_m(B_0;U)d\mu_\beta\right)
                          \mathcal P\mathcal F_{\rm f}\right\|_1\\
 &\hspace{35mm}\le C_{R,S}\left(q\sqrt{L+M}
                  +\frac{\sqrt{J_2+\sum_{x\ {\rm sites}}e_x^2}}
                           {\beta^{1/4}}\right).
 \end{aligned}                                                       \tag{2}
$$

Indeed the first integral in (2) already lies in the
range of $\mathcal P$ by changing the gauge and
gluino variables together. The adjoint rotations
are real orthogonal of determinant one, the spin
seam commutes with them and $T$ is scalar at each
site. Apply triangle inequality in (1). One may
apply any fixed rectangular contraction to the tags
afterwards on both sides inside the norm of (2).
The projection acts on the full tags before that
substitution. A spectator carrying free color indices
does not admit this step without rotating those
indices as well.

## 2. One derivative at a free matrix on disjoint cells

Let $F$ be the ordered transport of growing singlets
with $F(x,y)=U(x,y)D_{\rm f}^{-1}(x,y)$, where $U(x,y)$
is adjoint transport from $y$ to $x$ along ordered
shortest coordinate runs. Put

$$
 \begin{aligned}
       K_{\rm f}&=D_{\rm f}^{-1}C^{-1},&
       K_{\rm tr}&=\tfrac12[F C^{-1}-(F C^{-1})^T],\\
       W(x)&=\sqrt{b_x+e_x}\,1,&
       D_2&=\left(\sum_{x\ {\rm sites}}(b_x+e_x)^2\right)^{1/2}.
 \end{aligned}
$$

Thus $D_2^2\le 2(J_2+\sum_{x\ {\rm sites}}e_x^2)$.
Use [centered minors (1)–(5)](wilson_centered_minors_dec13.md)
**16d1d9ce0d89d7eeba86d892b923a13f3e83f508** with $CB_1=V_1 J V_1^T$
by factorizing the spin skew matrix separately in
each color, identically for all colors at a site.
Order the pairs accordingly. For $Q=[V_1,T]$ and
any skew $K$ on physical slots write

$$
        f(K)=\mathcal P\Phi(Q^T K Q).
$$

Then $f(K_{\rm f})=\mathcal P\mathcal F_{\rm f}$
by centered minors (2), and
$f(K_{\rm tr})=\mathcal P\Phi(H_{\rm tr})$
in growing singlets.
For $O$ any direct sum of site adjoint rotations,
$f(OKO^T)=f(K)$. Indeed these rotations intertwine
through $V_1$ and $T$ with the same rotations on
the internal and external colors. On internal
columns they preserve $J$ and have determinant
one, preserving the top coefficient and the trace
centering. External rotations disappear under
$\mathcal P$.

By [growing sources (3)](wilson_growing_sources_dec13.md)
**7011019b62bf853c49965894522b4186cbbb1238** both kernels have
$\|W K W\|_{\rm HS}\le C D_2$. The same holds
after site rotations and deletion of any set
of whole blocks. On segments between these
matrices within the skew subspace, the first
and second directional derivatives of $f$ along
a skew $E$ have norms bounded by
$C_R\|W E W\|_{\rm HS}$ and
$C_R\|W E W\|_{\rm HS}^2$ respectively. Indeed
$\|Q^T E Q\|_{\rm HS}\le\|W E W\|_{\rm HS}$ by
$QQ^\dagger\le W^2$. Use Cauchy on the complex
unit circle in the normalized direction of
$Q^T E Q$ with centered minors (4), with the
zero direction immediate.

Partition the sites into cells and let $K_0$
be $K_{\rm f}$ with all blocks between distinct
cells deleted. It is fixed by rotations constant
on each cell. Hence for the derivative at $K_0$,

$$
 \begin{aligned}
 f'(K_0)[E]&=f'(K_0)[\bar E],\\
 \bar E(x,y)&=
 \begin{cases}
  \tfrac13\operatorname{tr}_{\rm col} E(x,y)\otimes 1_{\rm col}
                          &x,y\text{ in one cell},\\
  0                       &\text{otherwise}.
 \end{cases}
 \end{aligned}                                                       \tag{3}
$$

Average the derivative identity over independent
cell rotations. The average of a single vector is
zero by rotations through $\pi$ about coordinate
axes. In the same cell these rotations remove
off-diagonal color entries and quarter turns
equalize the three diagonals. This works spin
entry by spin entry, also for complex blocks.

## 3. Comparing paths within each cell

Take $d=\lfloor\beta^{1/4}\rfloor$. Partition
each periodic axis into intervals with lengths
between $d$ and $2d$, using lengths $d$ and adding
the final remainder to the last interval. Use
the product cells and average the whole partition
over one uniform periodic translation. For two
sites with $r=1+\operatorname{dist}(x,y)$ in
periodic graph distance the chance of distinct
cells is at most $\min(1,C r/d)$. Indeed in each
axis the fraction of cut edges is at most $1/d$.
Use a union bound over any shortest fixed path.

Within each cell rotate colors to its lower corner
by ordered adjoint transport to that corner. Denote
this field-dependent site rotation by $O$. Put

$$
             E=O K_{\rm tr} O^T-K_0,\qquad E'=K_{\rm f}-K_0.
$$

For $x,y$ in one cell the color factor of each
transported block after rotation differs from
the identity by a loop chord. Both directions in
$K_{\rm tr}$ have the same free matrix factor
$K_{\rm f}(x,y)$ by skewness, with the second
transport transposed. The free factor retains
the antiperiodic time sign. Each loop compares
the two paths from the corner to an endpoint,
one via the other endpoint. The discrepancy uses
at most $C r d$ elementary faces. Indeed append
the at most $r$ steps joining the endpoints to
the first corner path, sort those steps through
at most $8d$ steps of the corner path and cancel
collinear inverses. The two corner paths use
the same axis order, and the join uses the same
shortest displacement in a common lift since
$2d<N/2$. This also works for the reverse join.

Use $\nu=|P_m(0;U)|d\mu_\beta/Z_m$ on the whole
space. For any such loop with rotation $U_\circ$,
[block exponential (3)](wilson_block_exponential_dec13.md)
**1ddc914dcef8b7f5bf3539853895dfb0b58d6347** and domination by its
measure $\nu_*$ give

$$
    \left(\int\|U_\circ-1\|_{\rm HS}^4d\nu\right)^{1/4}
                      \le C r d/\sqrt\beta .
$$

Each interchange costs one face chord by
orthogonality. Also
$\operatorname{tr}(U_\circ-1)=-\|U_\circ-1\|_{\rm HS}^2/2$
by real orthogonality. For sites within a cell
we therefore have

$$
 \begin{aligned}
 \int\|E(x,y)\|_{\rm HS}^2d\nu
       &\le C r^{-6}(r d)^2/\beta,\\
 \int\|\bar E(x,y)\|_{\rm HS}^2d\nu
       &\le C r^{-6}(r d)^4/\beta^2 .
 \end{aligned}                                                       \tag{4}
$$

Here the free block bound is $C r^{-3}$ by block
exponential §3. For distinct cells $\bar E$ vanishes,
and $E,E'$ have the free decay bound. Inside each
cell $E'=0$, hence $\bar E'=0$ everywhere.

## 4. The remainder including all crossings

Write $[\,\cdot\,]$ for the translation average
of the partition. For every displacement the
sum of weight products
$(b_x+e_x)(b_y+e_y)$ is at most $D_2^2$ by Cauchy.
At radius $r$ there are at most $C r^3$ displacements.
Summing (4) through $1+8d$ gives

$$
 \begin{aligned}
 \int \|W\bar E W\|_{\rm HS}^2d\nu
             &\le C D_2^2 d^6/\beta^2,\\
 \int [\|W E W\|_{\rm HS}^2+\|W E' W\|_{\rm HS}^2]d\nu
             &\le C D_2^2
                  \left(\frac{d^2(1+\log d)}{\beta}+\frac1d\right).
 \end{aligned}                                                       \tag{5}
$$

Indeed the first radial sum is bounded by
$C d^4\sum_{1\le r\le 1+8d,\ {\rm shells}} r/\beta^2$,
the second within cells uses the harmonic sum
times $d^2/\beta$, and the crossings cost at most
$C\sum_{r\ge1,\ {\rm shells}}r^{-3}\min(1,r/d)\le C'/d$.
The first line is uniform in the translation.

Taylor expansion at $K_0$, (3), and the derivative
bounds give pointwise

$$
 \|f(K_{\rm tr})-f(K_{\rm f})\|_1
 \le C_R\left(\|W\bar E W\|_{\rm HS}+
           \|W E W\|_{\rm HS}^2+\|W E' W\|_{\rm HS}^2\right).
$$

The left side is independent of the partition.
Both squared terms have deterministic bound
$C D_2^2$ and their **crossing** portions use
only the deterministic decay bound and the
translation average. To include spectators
inside the integral, the first term uses Cauchy
and (5). For the second term within cells use
Cauchy on each block before the shell sum. The
fourth moment estimate in §3 gives the same
bound as the first line of (4) for the square
of the block with any scalar multiplier of bounded
second moment against $\nu$. The crossing costs
are unchanged up to a constant.

Thus [scaled spectators (2)](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf** gives

$$
 \int |S|\|f(K_{\rm tr})-f(K_{\rm f})\|_1d\nu
 \le C_{R,S} D_2
   \left(\frac{d^3}{\beta}+\frac{d^2(1+\log d)}{\beta}+\frac1d\right)
 \le C'_{R,S} D_2\beta^{-1/4}.                                       \tag{6}
$$

To use the exact bulk vacuum on $G\cap\mathcal A$
of growing singlets, its §3 gives
$|e^{-\ell(B_0)}P_m(B_0;U)|\le C_R|P_m(0;U)|$.
On the complement use the pointwise bound
$C_R D_2$ for the difference of the two polynomials
from the first derivative estimate and the full
kernel norms. Growing sources §4, applied only to
the bulk insertion and including order zero, bounds
the integral of $|S|\,|e^{-\ell(B_0)}P_m(B_0;U)|$
there in original partition units by
$C_{R,S}\beta^{C_S} V e^{-\kappa/g^4+C V\|B_0\|_{\rm op}}$.
This is at most $C'_{R,S}\beta^{-1/4}$ since
$V\|B_0\|_{\rm op}\le R/q^2$. This proves (6) with
the bulk weight as well. Apply $\mathcal P$ to
growing singlets (2) and use triangle inequality
to prove (1).

[Exact checks](check_wilson_site_averaged_sources_dec13.py)
test independent rotations, the derivative at a
cell-diagonal free matrix, seam lifts, the crossing
probability and the two radial costs. The result
retains a free **thermal lattice** response. No
physical scaling limit is asserted.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
