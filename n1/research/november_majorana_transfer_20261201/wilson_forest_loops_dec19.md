# Signed Wilson rectangles with an arbitrary moving mass

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.
The [kinetic calculation](wilson_forest_kinetic_dec19.md)
is at **86e5396aae6502d04d61d794ef939fd1f0fce400**.
Main **8c02cde62997d0fd06d35b9dffd71227f2a44377** adds a
separate overlap calculation.

## 1. A lower estimate without commuting the color matrices

Use the physical thermal spin, $N^4$ periodic gauge torus,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval
and every real $m\in J\Subset(-1,\infty)$. Keep the negative
Majorana exponent, charge division, full Fock space and each
temporal Haar integral. As in kinetic §2, take a simple spatial path
$P$ of length $L$, its matrix $U(P)$ in fixed doubled spin $s\ge1$
and $d=s+1$. Append $U(P)/\sqrt d$ in the two static slots at
the ends by the isometry $A$. Denote the new sector by $R$.
With $T'=B^{1/2}KB^{1/2}$ on invariants in the indicated sector,
use [static pairs §§1–2](wilson_static_pairs_dec19.md), replacing
the one spatial bond by the path:
$$
 W_s(t)=Z_1^{-1}\operatorname{Tr}
           ((T'_1)^{N-t} A^\dagger(T'_R)^t A),\qquad 0\le t\le N.
$$
The time sides are the two static transports. Their contraction
with the matrices gives the normalized character of the loop
in the **original signed integral**. In particular $W_s(0)=1$.
Using $T=K^{1/2}BK^{1/2}$ on the neutral sector and the kinetic
state $\rho=T^N/Z_1$, the change of basis in static pairs gives
$$
 W_s(1)=\langle M_P\rangle_k,\qquad
 M_P=W(A)^\dagger W(A),\qquad W(A)=K^{1/2}AK^{-1/2}.
$$
Indeed the internal rotations in the path cancel before projecting
at its ends, and $A$ commutes through $B$. We claim
$$
             \boxed{W_s(t)\ge W_s(1)^t\ge e^{-C_s t L/\beta}}
                 \qquad(1\le t\le N).                               \tag{1}
$$

First, for $q$ nonempty contiguous disjoint bond intervals $I$
of $P$ with total length $l$, cutting also at any prescribed joints,
$$
             \left\langle\prod_{\substack{I\\\mathrm{intervals}}}
                                  M_I^2\right\rangle_k
                   \le C_s^q e^{C_s l/\beta}.                        \tag{2}
$$
Repeat kinetic §3 simultaneously on all intervals. With $k$
commutators there are at most $q+k$ uninterrupted intervals,
$d^{8q+8k}$ endpoint choices and $d^{2k}$ extra entries.
At most two segments meet at a site, including single commutator
bonds. The same doubled-copy bound of kinetic (6) applies at
fixed incidence, and the sum is at most
$C_s^q(1+C_s/\beta)^l$. All products here are on distinct
bond spaces, with the smooth-vector justification of kinetic §3.

Now write $V(A)=K^{-1/2}AK^{1/2}$. Since $V(A)^\dagger W(A)=1$
on the harmonic core and then on smooth vectors,
$$
  1\le W_s(1)\,\langle V(A)^\dagger V(A)\rangle_k .
$$
For a matrix entry $X$, $V(X)=W(\bar X)^\dagger$.
In the reverse square each bond therefore contributes
$W(\bar X)W(\bar Y)^\dagger$. Move the second factor to
the left with its commutator. The term with no commutators
is exactly $M_P$ after summation. Here the conjugate
representation is unitarily equivalent to the original one
by the invariant antisymmetric form on the fundamental and
its symmetric powers. The complete sum over both end indices
is unchanged by these two unitary changes of basis.

For $k\ge1$ commutators fix both lines' indices at their ends
and the original endpoints. The cost is at most $d^{4k+4}$.
After resummation one has $W(F)^\dagger E W(H)$ where $F,H$
have one entry per intact interval and $E$ is the product of
the $k$ commutators. By kinetic (4), Cauchy–Schwarz and
$D_e\le C_s M_e$, the absolute thermal reading is at most
$(C_s/\beta)^k$ times the geometric mean of the two positive
readings with $F$ or $H$ on both sides of the product of $M_e$.
Each selected squared entry on an intact interval is bounded
in form by $d M_I$. Thus each such positive reading is at most
$$
 d^{k+1}\left\langle
     \prod_{\substack{I\\\mathrm{intact}}} M_I
     \prod_{\substack{e\\\mathrm{commutators}}} M_e
      \right\rangle_k
 \le C_s^{2k+1} e^{C_s L/\beta}
$$
by (2) and Cauchy–Schwarz. This step covers half-integral spins
without a long-distance static upper estimate. Summing the
nonempty commutator sets gives
$$
 \begin{aligned}
 \left|\langle V(A)^\dagger V(A)\rangle_k-W_s(1)\right|
 &\le C_s e^{C_s L/\beta}\big[(1+C_s/\beta)^L-1\big]\\
 &\le e^{C'_s L/\beta}-1
 \end{aligned}
$$
for an enlarged constant, by the binomial bound and convexity
of the exponential. If $W_s(1)\le1$ the reverse reading is at
most $e^{C'_s L/\beta}$, proving the second inequality of (1)
for $t=1$. The other case is immediate. In the spatial
eigenbases $W_s(t)$ is the moment of the ratio of output to
input eigenvalue with probabilities $w_j|A_{ij}|^2$ as in
static pairs (2). Jensen gives (1). No scalar product formula
for a chain of one-bond Bessel multipliers was used.

## 2. Packing the kinetic insertions

Take a straight path with $A_s\beta\le L\le N-1$. On every line
of that direction use $\lfloor N/(L+1)\rfloor$ paths of length
$L$, starting at the multiples of $L+1$ from zero with no wrap.
Let $\mathcal P$ denote the resulting list. Use the same list
on the $h=\lfloor N/2\rfloor$ transitions starting at even times
$0,\ldots,2h-2$, and set $r=N-2h$. The number of marks is
$$
          D=h|\mathcal P|\ge N^4/(12(L+1)).
$$
All marked rectangles are bond-disjoint. Each mark is the
character divided by $d$ of its time-one rectangle.

Let $Q(z)$ be the original signed integral of the product
of one plus $z$ times the mark at every position, divided by
$Z_1$. Use real $z>0$. In kinetic centering,
$$
 Y=\prod_{\substack{P\in\mathcal P\\\mathrm{paths}}}(1+zM_P),
 \qquad
 Q(z)=Z_1^{-1}\operatorname{Tr}\big[T^r(TYT)^h\big].                 \tag{3}
$$
Indeed before imposing Gauss invariance the modified transition
$K^{1/2}Y K^{1/2}$ has the ordinary factors on the unused bonds.
On the bonds of each $P$ the factor is
$$
 K_P+\frac z d\sum_{\substack{i,j\\\mathrm{matrix\ entries}}}
           U(P)_{ij}^\dagger K_P U(P)_{ij}
$$
with $K_P$ their tensor convolution. This is positive trace class.
Its kernel inserts the normalized contraction between the path
at the first and second slices. Integrating the relative
gauge rotation on the second slice puts its two endpoint
matrices on the temporal sides of this contraction and gives
exactly the two temporal links of the rectangle. The same
rotation acts on all the other bonds and the Fock variables.
The product is invariant under simultaneous site rotations
on both slices, hence commutes with Gauss projection. This
is the [temporal Haar rule](../wilson_physical_flux_current/ward_compression.md)
of static pairs §1. Alternating the marked and unmarked
convolutions with the unchanged $B$ gives (3) by cyclicity,
including the extra $T$ for odd $N$.

In particular $TYT$ denotes the bounded positive operator
$K^{1/2}B(K^{1/2}Y K^{1/2})BK^{1/2}$ on invariants.
The factors of $Y$ strongly commute on distinct bond spaces.
The form identity on the smooth kinetic eigenvectors follows
as in kinetic §3, or by cutting off each $M_P$ from above and
taking increasing form limits. For a normalized kinetic
eigenvector $\psi_j$ at eigenvalue $\lambda_j$, Jensen for
the power $h$ gives
$$
 Q(z)\ge\sum_{\substack{j\\\mathrm{states}}}
  {\lambda_j^N\over Z_1}\langle\psi_j,Y\psi_j\rangle^h .
$$
Apply log concavity to the mixture and each vector separately.
By spatial translation invariance and (2),
$$
 \frac{\log Q(z)}D\ge\langle\log(1+zM_P)\rangle_k
 \ge z W_s(1)-\tfrac12 z^2 C_s e^{C_s L/\beta}.                     \tag{4}
$$
The scalar remainder holds for all nonnegative arguments.
This gives positivity for the repeated insertion (3), even
at negative mass.

For the other direction use [graph densities (3)](wilson_graph_density_dec12.md),
blob **66b8900755fb43a4064e431083dc75be2421767d**.
A product on $k$ rectangles has $2k$ straight long segments
and $2k$ short sides, all of doubled spin $s$, and costs at
most $d^{3k}$ after expanding the traces. Thus in $Z_4$ units
the absolute value is bounded by
$$
 d^{3k}\exp\left\{2k C_J\beta^{-221/220}(L+1)
      +(2k/N)\log d-c_2 k L s/(2\beta)\right\}
 \le (C_s e^{-c_s L/\beta})^k .
$$
This is the modulus after integration with the physical signs.
The $k=0$ bound is the spin comparison. Using
[the seam bound (1)](wilson_signed_pressure_dec12.md),
blob **893f67f7d8ca929e450324d9ac63a467876355fd**,
$$
 \begin{aligned}
 Q(z)&\le (Z_4/Z_1)(1+C_s z e^{-c_s L/\beta})^D,\\
 \langle\log(1+z M_P)\rangle_k
 &\le {72N^3\over (1+m)D}+\log(1+C_s z e^{-c_s L/\beta}).
 \end{aligned}                                                       \tag{5}
$$
In particular the cost of changing spin enters **once**.

## 3. Range in physical units

Divide (4)–(5) by $z$ and optimize the sum of the terms
$C_J L/(Nz)$ and $C_s z e^{C_s L/\beta}$. Together with (1),
$$
 \boxed{\displaystyle e^{-C_s L/\beta}\le W_s(1)
 \le C_s e^{-c_s L/\beta}+C_s\sqrt{L/N}\,e^{C_s L/\beta}.}           \tag{6}
$$
For example take $c_0>0$ with $(C_s+c_s)c_0<1/4$ for the
constants on the right. Then for
$A_s\beta\le L\le c_0\beta\log N$ the second term is bounded
by $C'_s e^{-c_s L/\beta}$ since $\sqrt L=O(\log N)$.
In the entire range through $N-1$, use
$z=e^{c_s L/(2\beta)}$ in (5). In the spectral probability
of $M_P$ under the physical kinetic state,
$$
 \boxed{\displaystyle
 \left\langle{\bf1}_{[e^{-c_s L/(4\beta)},\infty)}(M_P)\right\rangle_k
 \le C_s\left(\frac{\beta}{N}+
          \frac{\beta}{L}e^{-c_s L/(2\beta)}\right).}                \tag{7}
$$
Indeed on this event the log is at least $c_sL/(4\beta)$.
A small spectral probability alone does not control the mean
on these longer paths.

For even $s$, each endpoint representation embeds into
$s/2$ scalar-plus-triplet factors at its own site. As in
[static pairs §4](wilson_static_pairs_dec19.md), repeated
adjoint comparison at fixed cap yields
$\log(\tau_R/\tau_1)\le\epsilon_N$ for $\epsilon_N\ge0$
tending to zero uniformly, with no dependence on separation.
Log convexity of the moments in §1 and $AA^\dagger\le1$ give
$$
 W_s(t)\le W_s(1)^{(N-t)/(N-1)}
                \exp\!\left(\frac{N(t-1)}{N-1}\epsilon_N\right).
$$
Thus for every fixed $C_0$, for all sufficiently large $N$,
$$
 \boxed{W_s(t)\le C'_s e^{-c_s L/(2\beta)},\quad
 A_s\beta\le L\le c_0\beta\log N,\quad
 1\le t\le C_0 L/\beta,\quad s\ \mathrm{even}.}                      \tag{8}
$$
In particular this includes the adjoint. No bound uniform in
$t=N/3$ follows from (8). The change of spin estimates in (5)
use only the vacuum seam. Equations (6)–(8) do not give a
fixed-degree estimate for all spacetime gluino means in thermal
units, a regular tuned mass, or the physical current products.

[Exact checks](check_wilson_forest_loops_dec19.py) test path
packing, the kinetic insertion in both centerings, the two
square orders and the noncommuting trace inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
