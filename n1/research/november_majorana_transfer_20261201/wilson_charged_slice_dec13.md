# Ordered local fields inside the separated Wilson signal

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

## 1. Two arbitrary measured columns

Use [charged tails §§1–4](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**
and [charged fermions (1)–(5)](wilson_charged_fermions_dec13.md)
**a4fcdda233a77c6d923fda73f188f38baf9b7250**.
Take two nonzero allowed potential columns $\Psi_1,\Psi_2$
with common spectators and common original parameters.
In particular they may come from different polarizations
or energy intervals. Keep $V_s=N^3$, $\beta=4/g^2$ in
the logarithmic regime, $|m|\le1/2592$, periodic links
and spatial spin, antiperiodic fermion time, original
signed partition $Z_N$, full row profiles, clovers and
Gauss constraints. Use $B=vF$ with the spatial Wilson
weight $v$ and full Fock density $F$, $K$ the original
temporal gauge convolution, $G=B^{1/2}K^{1/2}=UT^{1/2}$,
$T=G^\dagger G$, $T'=GG^\dagger$. Norms and scalar
products of columns include every spectator, with
$\langle X,Y\rangle_2=\operatorname{Tr}X^\dagger Y$.

We extend [the thermal ordered slice (1)–(11)](../joint65_20261211/wilson_slice_limit_dec12.md)
**f3c7dcc0c2942c6a53b9fbcdb10d286c8c4a0ea5**
to **matrix elements** between these columns.
Use its finite ordered words $W$ on fixed spatial
patches with transports to their respective bases.
Take $x$ the scaled imaginary face coordinate in
$U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$,
$x_f=\sqrt\beta\,\boldsymbol q_f$, and
$d$ a left link derivative for $-i\sigma_j/2$ divided
by $\sqrt\beta$. Set $p=d+(d\log v)/2$ before transport.
Put rotations on the left. Also use canonical creation
and annihilation rows at any patch sites. Distinct
patches have mutual periodic distance tending to infinity.
Keep all coincidences within a patch.

Let $C$ denote the real spatial curl, $X=C^\dagger C$,
$H=[X(X+4)]^{1/2}$ in the Euclidean bond and face
metrics on the infinite spatial lattice. Let $W_{\rm f}$
be the scalar obtained by pairing the bosonic rows in
their given order within each patch, for matching colors,
with matrix

$$
 \begin{array}{c|cc}
       &x&p\\ \hline
 x & C H^{-1}C^\dagger & -C/4\\
 p & C^\dagger/4 & -H/16 .
 \end{array}                                                         \tag{1}
$$

The inverse is on the nonzero spectrum with the whole
product bounded. Multiply by the free thermal Fock
expectation of the remaining rows at the same $N,m$
with identity transports and original permutation signs.
Use zero for an unpaired row. Then

$$
 \boxed{\displaystyle
 \left|\langle\Psi_1,B^{1/2}W B^{-1/2}\Psi_2\rangle_2
        -W_{\rm f}\langle\Psi_1,\Psi_2\rangle_2\right|
       \le o(1)\|\Psi_1\|_2\|\Psi_2\|_2 .}                         \tag{2}
$$

In particular the error is relative to the geometric mean
of the two diagonal signals. We never divide by the mixed
reading. The uniformity is for fixed words and the column
classes with the fixed bounds of charged tails.

## 2. The kinetic term on a nonstationary column

Start with one such $\Psi$. Write $\Xi=U^\dagger\Psi$,
and $\Xi^{[r]}=T^r\Xi(T')^{-r}$ as in charged tails.
Use the functional and its quadratic reading

$$
 \Phi_\Psi(W)=
   \frac{\langle\Psi,B^{1/2}WB^{-1/2}\Psi\rangle_2}{\|\Psi\|_2^2},
 \quad W^\sharp=B^{-1}W^\dagger B,\qquad
 \mathcal I_\Psi(W)=\Phi_\Psi(W^\sharp W).
$$

Differentiation is on the original gauge variables,
without intermediate Gauss projections. A thermal
trace identity for the highest derivative needs a
replacement because the left state need not commute
with $T'$. We give that replacement.

Let $\lambda_j$ be the positive eigenvalue at spectator
index $j$ in the potential basis. For that column set
$\xi_j=\lambda_j^{-1/2}\Xi^{[-1/2]}_j$ and
$Y_j=B^{-1/2}\Psi_j$. Then

$$
 \xi_j=T^{-1/2}\Xi_j,\qquad
 T\xi_j=\lambda_j^{1/2}\Xi^{[1/2]}_j,\qquad
 K^{1/2}\xi_j=Y_j .                                                   \tag{3}
$$

The last identity follows from $G=UT^{1/2}$. Use one
real linear combination of a fixed number of left or
right scaled skew derivatives, again denoted $d$.
For any positive integer $n$ take the two outer terms
of [mixed moments (6)](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**
applied to left and right multiplication by $d$ on $T$.
Their sum on $\xi_j$, with factor $(-1)^n$, is

$$
 \frac{(-1)^n}2\langle\xi_j,(d^{2n}T+T d^{2n})\xi_j\rangle
   =\operatorname{Re}\langle d^n\Xi^{[-1/2]}_j,
                                d^n\Xi^{[1/2]}_j\rangle .            \tag{4}
$$

Both shifted columns have norms bounded by $C\|\Psi\|_2$,
and the local spin tails of charged tails (1) give the
same bound for each fixed derivative power on them.
Indeed the generators preserve all link spins and their
norms in a tuple are at most a constant times the sum
of the involved $(l_e+1)/\sqrt\beta$. Derivatives here
act before any projection back to singlets. Thus the
absolute sum over $j$ in (4) is at most $C_n\|\Psi\|_2^2$.
At fixed cutoff each vector in (3) is smooth: the shifts
allow another positive transfer power on the left by the
fixed-power estimate in charged tails §2. The convolution
has factorial decay and spatial multipliers are smooth.
One may first sum over finitely many spectators and then
use the bounds below, which are independent of this sum.

For a fixed finite list of spatial faces containing
the incident faces of the differentiated bonds put
$M^2=1+\beta\sum_{f\ {\rm listed\ faces}} E_f$,
where $E_f=1-q_{0,f}$. Write
$I_i=\mathcal I_\Psi(M^{n-i}d^i)$.
The local spatial tails bound $I_0$ uniformly.
The coefficient bounds of mixed moments (3) and Haar
integration by parts give, for $0<i<n$,

$$
 I_i\le\sqrt{I_{i-1}I_{i+1}}+C_n\sqrt{I_{i-1}I_i},
 \qquad I_i\le\epsilon I_n+C_{n,\epsilon}I_0 .
$$

The second inequality follows by Young's inequality
and induction as in mixed moments (5). The left side
of the polynomial identity for $T$ gives $I_n$ after
summation and division by $\|\Psi\|_2^2$, since
$K^{1/2}$ commutes with $d$. The remaining terms
differentiate $B$ exactly $2(n-i)$ times between two
$d^iY_j$ and cost $C_n I_i$ by the same coefficient
bounds. Thus (4) gives $I_n\le C_n+C_n\sum_{\substack{0\le i<n\\\rm derivative\ orders}} I_i\le C_n'+I_n/2$.
Polarizing, the commutator of two scaled derivatives
costs at most a single scaled derivative times
$\beta^{-1/2}$. This proves mixed moments (2), (7)–(10)
on $\Phi_\Psi$ for all the specified products.
In detail, move derivatives to the right by Leibniz,
use the bounded canonical half similarities on each
row, and sum each walk with the geometric coefficient
bound there. A fixed number of hits adds only a fixed
polynomial in the path length. Closure under $\sharp$
therefore holds with all intermediate colors present.

## 3. The exact limiting angular contribution

We need equality in the limit for $n=1$ in (4).
For one bond direction use the scalar kinetic operator

$$
        J=\frac1{4\beta V_s}
                \sum_{e\ {\rm bonds\ in\ the\ direction}}l_e(l_e+2).
$$

On each shifted kinetic column,

$$
         \|(J-3/8)\Xi^{[\pm1/2]}\|_2\le o(1)\|\Psi\|_2 .             \tag{5}
$$

Indeed (5) of [kinetic cut](wilson_kinetic_cut_dec13.md)
controls the centered sum of the logarithmic multipliers
in that direction in all fixed moments after division
by $V_s$, as extended in charged tails §4. The last
pointwise bound of that section compares each logarithm
with $l_e(l_e+2)/(2\beta)$. By the local eighth moment
its difference has root mean square at most
$C/\sqrt\beta$. Triangle inequality over all bonds proves
(5). For a fixed bond, sum (4) with $n=1$ over the three
generator components and all spectators. By simultaneous
spatial translations it equals its average over this
direction. The full Casimir and (5) therefore give

$$
 \frac{\operatorname{Re}
   \langle\Xi^{[-1/2]},J\Xi^{[1/2]}\rangle_2}{\|\Psi\|_2^2}
     =\frac38+o(1),                                                   \tag{6}
$$

since $\langle\Xi^{[-1/2]},\Xi^{[1/2]}\rangle_2=\|\Psi\|_2^2$
entrywise. No narrowing of the interval or replacement
of the off-diagonal state by an energy-diagonal one is
necessary.

## 4. Saturating the spatial inequality

We check the hypotheses needed to carry over the thermal
calculation of (1). The local second moments of transported
$x$ are the entries of $C H^{-1} C^\dagger$ per color,
by charged tails §4, real polarization, invariance under
the gauge rotation at the base and temporal momentum
integration in thermal ordered slice (4).
For the unrotated $\alpha=d\log v$, integrating by parts
as in its (5) gives

$$
 \mathcal I_\Psi(p)
  =\frac{\operatorname{Re}
     \langle d\Xi^{[-1/2]},d\Xi^{[1/2]}\rangle_2}{\|\Psi\|_2^2}
                   +\tfrac14\Phi_\Psi(\alpha^2)+o(1).
$$

The coefficient term from (4) is
$\Phi_\Psi(B^{-1}(d^2B))/2$. Differentiating
$p=d+\alpha/2$ cancels the $d\alpha$ term and leaves
the displayed square plus half the expectation of
$\alpha F^{-1}(dF)+F^{-1}(d^2F)$, which tends to zero
by the relative derivative bounds. After transport,
summed squares are unchanged and
$\mathcal I_\Psi(p^\sharp+p)=O(\beta^{-1})$.
Inside every fixed word the local tree comparison of
thermal ordered slice §2 applies by the mixed bounds
above. Thus $[p,x]$ tends to the corresponding curl
entry divided by two, $\alpha$ equals the corresponding
entry of $-C^\dagger x/2$ up to vanishing error, and
commutators with other $p$ or canonical rows tend to
zero. Derivatives of transport factors are included.

Write $\operatorname{tr}_s$ for the infinite lattice
trace per spatial site, summing the bond directions.
For a real polynomial $q$ put $Z_q=q(X)C^\dagger x$,
in one common color frame. Use (6) in the expansion
of the squared norm as in thermal ordered slice (7)–(8).
The kinetic part contributes $9/8$ at a site,
$\operatorname{tr}_s(XH^{-1})=3/2$, and
$H^2=X^2+4X$. Thus

$$
 \lim_{N\to\infty}
 \sum_{e,j\ {\rm outgoing\ bonds,\ colors}}
     \mathcal I_\Psi(p_{e,j}+(Z_q)_{e,j}/4)
   =\frac3{16}\operatorname{tr}_s[(H-q(X)X)^2 H^{-1}].              \tag{7}
$$

The cross term uses $-[p,Z_q]/4$ in the limit, giving
$-3\operatorname{tr}_s(q(X)X)/8$. Approximate
$\sqrt{x(x+4)}/(x+1/n)$ uniformly on $[0,12]$ by
polynomials $q_n$ to error $1/n$. The right side of
(7) tends to zero by dominated convergence, taking
the physical limit first for each polynomial.

For completeness the rest of thermal ordered slice
(9)–(11) uses only this vanishing, the adjoint estimate,
and bounds on fixed words. With $A_q=p+Z_q/4$ one
can discard $A_{q_n}$ on the far right and $-p+Z_{q_n}/4$
on the far left in the iterated limit by Cauchy.
This replaces a first $p$ by half the commutator
of $A_{q_n}$ with the remaining word, and a first
$Z_{q_n}$ by twice that commutator. Its values on
$x,p$ are $C^\dagger/2,-q_n(X)X/8$. To recover $x$
use the polynomial approximation to $C(H+1/b)^{-1}$
in (11) there on the left of $Z_{q_n}$, first at fixed
$b$, then $b\to\infty$. The squared replacement error
vanishes by the same face covariance since the multiplier
on the curl range tends to one and remains bounded in
the iterated limit. This gives (1) in both orders.
For the remaining canonical rows, apply charged fermions
(1) in the translated tree frame after averaging common-site
gauge rotations. The simultaneous flat conjugation cancels
in the free thermal trace. Fixed transports cost vanishing
error by the chord bound there. Across separated patches
the free contractions vanish by the uniform momentum cutoff
argument of thermal ordered slice §6. This completes the
diagonal calculation.

## 5. Mixed columns

Normalize the two original columns separately and combine
them with a relative phase from $1,i,-1,-i$. If on a
subsequence the norm of the sum stays bounded below,
its normalized state obeys the same estimates. Indeed
(3) of charged tails follows by triangle inequality for
the sum, and the same holds on both shifts. Their norms
are bounded above, and bounded below by the scalar product identity
following (6) and Cauchy. All combinations retain
simultaneous translation and gauge invariance. Hence
the partition bounds for the local tails, kinetic
concentration and Fock energy apply as written.
If the sum tends to zero in norm, its **unnormalized**
diagonal reading tends to zero by Cauchy with the two
individual bounded word norms of §2. These alternatives
on further subsequences suffice for every sequence.
Complex polarization proves (2).

[Exact checks](check_wilson_charged_slice_dec13.py)
test the two distinct shifted columns, unrestricted
commutators, off-diagonal kinetic identity and ordered
contractions. Equation (2) concerns a fixed number
of fields in lattice units. It neither bounds the
continuum-renormalized hierarchy nor fixes the relative
intensities of the two original Ward sheets.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
