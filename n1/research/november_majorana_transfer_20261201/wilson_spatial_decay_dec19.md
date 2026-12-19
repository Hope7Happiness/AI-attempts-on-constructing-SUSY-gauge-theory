# Wilson propagation at the difference from the one-loop displacement

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**8ee87dd7b868d244ba638e31a1dd2d58d59bf86b**.

Use [spatial phase §1](wilson_spatial_phase_dec19.md) and
[spatial cuts §§1–5](wilson_spatial_cuts_dec19.md)
at **856a0d6d0c3e1dd2801ebaa9b70f6d522a7edba0**.
Keep the same true links, conditional labels, real seams,
$J,H_m,Z_4,\beta,g,\ell$ and any sufficiently large integer
period $N$. Fix $\epsilon>0$, $0<\sigma<1/20$. Here
$$
 m=-u,\qquad (\alpha_*+\epsilon)g^2\le u\le\beta^{-9/10},\qquad
              s=u-\alpha_* g^2>0,\qquad \theta=(1-3\sigma)s .
                                                                    \tag{1}
$$
Thus $s/u\ge\epsilon/(\alpha_*+\epsilon)$ and $s\ge4\epsilon/\beta$.
Use the spatial phase construction at its smaller margin
$\sigma\epsilon/2$, so its perturbed kinetic estimate yields
$$
             K\le\rho H_0^2+
               (\alpha_*+\sigma\epsilon/4)g^2 1+C Q .              \tag{2}
$$
The auxiliary $Q$ uses the **same label field** in all factors.
Its spin seam conjugations are always included.

## 1. A local inverse row

Let $A\ge 300/\sigma$ be fixed,
$S=\lceil A\ell/s\rceil$, $R_1=\lceil\beta^{8/5}\rceil$.
Use $d(x,y)$ for maximum shortest cyclic coordinate distance.
At $x$ let $\Pi$ project onto the sites of distance at most
$S$ from $x$. Call the row good when **no** cell whose fixed
enlargement meets the radius-$(S+3)$ cube has any active
pair. Make this decision on the labels alone. In particular
$Q$ vanishes on both slots meeting this cube.

For a unit column $z$ in $\Pi$ put $v=\|H_{-u}z\|$.
By the real part and (2),
$$
 u-v\le\langle z,Kz\rangle\le\rho(u+v)^2+
                                   (\alpha_*+\sigma\epsilon/4)g^2 .
$$
If $v<s$, then $\rho(u+v)^2\le4\rho u^2=o(s)$ uniformly,
giving $v\ge(1-\sigma)s$. The same lower bound is immediate
if $v\ge s$. Use the full square compressed to the cube,
$$
                 T=\Pi(H_{-u}^2+t^2 1)\Pi\big|_{\Pi}.
$$
For $t\ge0$ the row of
$$
         \Pi T^{-1}\Pi (H_{-u}-\mathrm i t) J^{-1}                  \tag{3}
$$
at $x$ is a left inverse of $B^\eta(t)$ on columns in $\Pi$.
We use the original basis in this calculation. A fixed unitary
congruence carries (3) by inverse congruence. In particular no
Dirac boundary condition has been imposed on $H_{-u}$.

To control the exterior error take a signed coordinate tilt
of magnitude $\omega=(1-2\sigma)s$ in this cube. Compute
the tilted square before compressing. In the common lift
write the tilted $H_{-u}$ as $H_{-u}+C_1+C_2$, with $C_1$
Hermitian and $C_2$ anti-Hermitian. Then
$$
              \|C_1\|\le\cosh\omega-1,\qquad
              \|C_2\|\le\sinh\omega .
$$
Indeed the sum and difference of the two signed hopping
terms in that axis have norm one, since they are chirality
times the two complementary Wilson spin projections times
unitary opposite shifts, with a common or opposite sign.
The Hermitian and anti-Hermitian statements follow since
the two hops in $H_{-u}$ are adjoints. One can multiply the
two directed shifts globally by $e^{\pm\omega}$ before
compressing. The result within the cube and its two-step
paths agrees with conjugation by the real exponential of
the lifted coordinate. Thus for unit $z$ in $\Pi$,
$$
 \begin{aligned}
 \operatorname{Re}\langle z,T_\omega z\rangle
 &=\|(H_{-u}+C_1)z\|^2-\|C_2 z\|^2+t^2\\
 &\ge ((1-\sigma)s-\cosh\omega+1)^2-\sinh^2\omega+t^2\\
 &\ge c_\sigma s^2+t^2 .
 \end{aligned}                                                       \tag{4}
$$
The last step uses
$(1-\sigma)^2-(1-2\sigma)^2=2\sigma-3\sigma^2>0$
and $s\to0$. By Cauchy–Schwarz the tilted inverse has norm
at most $(c_\sigma s^2+t^2)^{-1}$. Choose the axis and
sign giving the maximum separation of the row and the
entry under consideration. Equation (3) costs at most
$$
             C_\sigma\beta^2(1+t)^{-1}e^{-\omega d(x,y)}             \tag{5}
$$
at $x,y$, using the one-step support of its last factor.

Use (3) in polynomial form at $0\le t\le\beta^{20}$.
On $T/(1+t)^2$ use $(1-p_n(\sqrt y))/y$, with $p_n$
the polynomial of [plane phase §5](wilson_plane_phase_dec19.md),
lower endpoint $c/\beta$ and upper endpoint a fixed norm
bound on the square root, then divide by $(1+t)^2$.
It is a polynomial since $p_n$ is even and $p_n(0)=1$.
The lower endpoint is valid on good compatible fields by
the local gap above. Choose $n=\lceil C_{\epsilon,\sigma,A}
\beta\ell\rceil$ for error at most
$\beta^{-10A}/(1+t)^2$ in $T^{-1}$ by the Chebyshev quotient.
On the entire spectral interval including zero its supremum
before the scaling is at most $C n^2$, by Markov's derivative
inequality in $y$. The row has range at most $S+1$, regardless
of $n$, by the compressions.

## 2. One inverse on all fields

For $0\le t\le\beta^{20}$ define $Q_*(t)$ by the preceding
row at every good $x$ and by the global dilation row of
[spatial cuts (1)](wilson_spatial_cuts_dec19.md) otherwise.
Let $D_*(t)=1-Q_*(t) B^\eta(t)$ using this new matrix.
For larger $t$ keep the old large-$t$ rule everywhere.
The decision per row is the same in all spin seams.
Use the following support calculation also on **bad rows**.
The $R=\lceil\beta^2\rceil$ of spatial cuts §3 was a
convenient outer cube for charging the cut cost. Here we
record the smaller radius $R_1$ for both row types. In
particular take the bad-row polynomial of spatial cuts §2
with global index $n_{\rm g}=\lceil C_\epsilon\beta\log\beta\rceil$
chosen for residual at most $\beta^{-101}$. Its precise
definition in a dilation variable $z$ is
$$
 \frac{1}{1+t}\frac{1}{z}\left[
 1-\frac{T_{n_{\rm g}}\big((\Lambda^2+c^2/\beta^2-2z^2)/
                                  (\Lambda^2-c^2/\beta^2)\big)}
         {T_{n_{\rm g}}\big((\Lambda^2+c^2/\beta^2)/
                                  (\Lambda^2-c^2/\beta^2)\big)}
                         \right].
$$
The numerator after subtraction vanishes at $z=0$.
Consequently the global row has degree at most $2n_{\rm g}-1$
in the dilation of $B^\eta(t)/(1+t)$, and the residual
has at most $2n_{\rm g}$ stencil factors. Each factor moves
at most $C L_a$ sites since it uses either a nearest-neighbor
Wilson link or one projection joining two entries in a
single enlarged $B$. All labels determining that entry
are within $C L_a$ of its start, by locality of the
whole projection basis. Starting with the first site,
induction on the number of factors puts every reached
site and every link used in these words within
$C(2n_{\rm g}+1)L_a$. Adding the label test deciding
which row to use requires only $C(S+L_a)$ more radius.
The good-row polynomial uses just the compressed cube
and its fixed stencil extension. Thus on both row types
the ratio of a common sufficient radius to $R_1$ is at most
$$
 \frac{C(2n_{\rm g}+1)L_a+C(S+L_a)}{\beta^{8/5}}
 \le C_{\epsilon,\sigma,A}
          (\beta^{-1/10}\ell+\beta^{-3/5}\ell)\longrightarrow0 .
$$
This bounds the actual range and the required support
independently of the larger bookkeeping cube. The upper
estimate $C R^4\ell$ for expanding a hit in §4 below
continues to hold for this smaller record. There is no
matrix inversion in the scalar factors.

For a step from $x$ to $y$ take any $0\le l\le d(x,y)$.
On a good row in the first height range,
$$
 \begin{aligned}
       e^{\theta l}|Q_*(t)_{xy}|&\le C_\sigma\beta^2/(1+t),\\
       e^{\theta l}|D_*(t)_{xy}|&\le\beta^{-100}.
 \end{aligned}                                                       \tag{6}
$$
The indices here include the fixed fiber coordinates.
For $Q_*$ use (5) and the approximation error, since
$s(S+2)\le A\ell+3s$. Inside $\Pi$ the residual costs
only the approximation error times $C(1+t)^2$.
Outside $\Pi$ it is zero beyond $S+2$, and on the
remaining boundary it costs at most
$C_\sigma\beta^2 e^{-\omega(S-1)}+C\beta^{-10A}$
by (5) and the original one-step stencil there.
The spare factor $e^{-\sigma s S}\le e^{-\sigma A\ell}$
proves (6). In particular the untilted row bounds
hold on every field by the global estimates on bad rows.
For $t>\beta^{20}$ the same weighting preserves the
bounds $1/t,C/t$ up to a fixed factor, since
$s C L_a=o(1)$ and $Q_*$ is onsite.

## 3. Assigning distance only once

For a sequence of steps with specified sites and short lifted
displacements, choose a signed coordinate. Start its lifted
value at $p_0=0$ and denote the successive values by $p_i$.
Suppose $p_k\ge b$ for some $0\le b\le N$. Let
$$
 b_i=\min(b,\max(0,p_1,\ldots,p_i)),\qquad
              l_i=b_i-b_{i-1},\qquad b_0=0 .                        \tag{7}
$$
These lengths are nonnegative, sum to $b$, and do not exceed
the step distances. They are also used for steps joining
the two slots of a projection pair, of range $C L_a$,
which cost at most $e^{C s L_a}\le2$ each in this weight.
For winding take $b=N$ on a winding coordinate. For two
specified site ends take $b$ to be their maximum cyclic
distance and choose the sign according to the final lift
in such a coordinate. Both choices include arbitrary
backtracking and repeated visits. The $b_0$ here is the
initial running maximum only.

For every small cell $B$ consider those steps whose test
of goodness in §1 includes $B$. Their starting sites
project into a coordinate interval of length at most
$C(S+L_a)$. For $l_i>0$ the interval
$(b_{i-1},b_i]$ lies within $[p_{i-1},p_i]$, hence
projects within $R_1$ of that interval of starts, after
using the same coordinate origin. The intervals are
disjoint inside $(0,b]$, and their projections modulo $N$
have disjoint interiors even at $b=N$. Consequently
$$
     \sum_{\substack{i:B\ \mathrm{in\ test}\\\mathrm{steps}}}
               \theta l_i\le C s R_1\le C\beta^{7/10}.              \tag{8}
$$
This controls the **sum of the distances** charged to
one exceptional rank even if many steps start on that
cell. No bound on the number of visits was used.

## 4. Integrated prices

Use spatial cuts (2) with the new inverse entries, prices
as on the right of (6) and $1/t,C/t$ above $\beta^{20}$.
For any fixed number of selected paths as in §3 one may
multiply their inverse and residual entries by
$e^{\theta l_i}$ without changing those prices. All
unselected entries keep their ordinary prices. The two
explicit factors per pair still cost $\beta^{-100}$ each.
The factors belonging to the same pair need not have the
same two endpoint indices. As there, the estimate is
applied to the **whole product**, preserving every common
label. We verify the changes.

* For each record include all closed cells used to decide
  goodness, as well as the former polynomial support.
  At fixed labels the choice of row is fixed. All true-link
  degrees are polynomial in $\beta$ and the unweighted
  suprema after division remain polynomial on all fields
  by the global and compressed Markov bounds. Including
  the scalar weight in (7) costs at most $C\beta^{7/10}$
  in log at a hit. Thus one may use $R=\lceil\beta^2\rceil$
  as in spatial cuts and $C R^4\ell$ per hit, which
  already dominates this extra cost. No indicator depending
  on a discontinuous spectral basis has to be expanded
  in the true links.
* On compatible labels only **bad** rows can violate the
  weighted bound. For each such entry the excess is at
  most $e^{\theta l_i}$. Its deciding list contains a
  cell with $h_B^+\ge1$. Majorize this excess by the
  product over its entire list of $\exp(\theta l_i h_B^+)$.
  Combining (8) on the fixed number of selected paths
  and the explicit slots in spatial cuts (3) gives
  $$
         \exp\left(\beta^{3/4}
           \sum_{\substack{B\\\mathrm{distinct\ recorded\ cells}}}
                                                          h_B^+\right)
                                                                    \tag{9}
  $$
  eventually. All occurrences using such a cell record
  it whole. After a cut, any contributing unhit occurrences
  on that cell are in one half, with no increase of the
  aggregate coefficient. Its reflected copy is strictly
  in the other interior. A subsequent deletion or expansion
  of any recorded factor only lowers that coefficient.
  This proves (9) by induction even though the reflected
  word need no longer form a path. The multiplicity of
  distinct cell supports is bounded as in spatial cuts §4.
* The estimates (4), (6), (9) and (10) of spatial phase
  remain valid for the additional majorant coefficient
  $a\ell$ replaced by any fixed multiple of $\beta^{3/4}$.
  Indeed the only restriction there is that its fixed
  multiples are $o(\beta/\ell^8)$ in the integer sums in
  (4), including the Hölder translations in §6. At an
  irregular terminal cell one can bound $h_B^+$ by
  $C L_a^4$ by taking its minimum with this deterministic
  upper bound on **all** ranks and marked counts, including
  reflections. This retains the kinetic majorant and tail.
  The log bound on any repeated array containing a longer
  interval is now at most $C N^4\beta$ by (9).
  Thus the surface term of spatial cuts (4) becomes
  $C N^3 L\beta$. After its preliminary folds the new
  cost per occurrence is $C L L_0^4\beta/N=o(1)$.
  All other costs are unchanged.

This proves the weighted product estimate for all integer
periods. It applies also with no selected paths. In particular
for an arbitrary number of open paths one may instead give
every step its actual distance times $1/R_1$ in the exponent,
increasing the ordinary prices by at most $e$ per step,
without (9).

## 5. Absolute numerical sums

At fixed links and compatible labels,
$$
                 (B^\eta(t))^{-1}
           =\sum_{\substack{k\ge0\\\mathrm{Neumann\ series}}}
                                    D_*(t)^k Q_*(t) .                \tag{10}
$$
For $0\le t\le\beta^{20}$ each entry row has at most
$C R_1^4\le \beta^8$ choices. The unweighted residual
sum is below $\beta^{-90}$. For $t>\beta^{20}$ it is
at most $C\beta^8/t<1/2$. This proves absolute convergence
at fixed cutoff. The rowwise construction need not be
skew. When reversing a Wick contraction use skewness
of the **exact inverse first**, then (10) in the chosen
orientation.

After applying the integrated product bound with fixed
$\delta=1$ in spatial cuts (2), the same sums of numerical
prices, including the factors $e^\delta$ and any of the
weights in §4, satisfy
$$
\begin{array}{c|cc}
 & 0\le t\le\beta^{20} & t>\beta^{20}\\ \hline
 \text{summed residual row} &\beta^{-90}& C\beta^8/t\\
 \text{summed full inverse row}
                       & \beta^{11}/(1+t)& C/t\\
 \text{fixed-end full inverse}
                       & C_\sigma\beta^2/(1+t)& C/t .
\end{array}                                                         \tag{11}
$$
These are upper bounds. In the second range a trace
with at least one residual costs at most $C\beta^8/t^2$
per start. The geometric sums are independent of the
chosen coordinate and of the charges (7) since every
integrated price used in summation is independent of
those choices. The common factor extracted from a path
is $e^{-\theta b}$. The choices in (7) are deterministic
once the sites and lifts are given, and cause no extra
counting of orderings.

The [exact tests](check_wilson_spatial_decay_dec19.py) include odd
and even periods, repeated crossings and backtracking,
the tilt margin and the strict scale comparisons.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
