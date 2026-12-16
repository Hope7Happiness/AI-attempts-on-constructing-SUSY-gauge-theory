# Wilson singular values down to a logarithmic factor of the gauge scale

16 December 2026. Human operator Li Botao. Derivation and checks
by OpenAI Codex GPT-6 `/root/wilson`.
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
`november-majorana-source-pressure-20261201`, Wilson–Majorana C14
and C18 at B08. Input [#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
head `8f2aedb329ce6c829ef812f7db3e3de8fb8064ac` on main
`26b129885a391399e506eb9781f6badb5f4d6e26`. All November and December
lemmas cited below are read at these inputs.

## 1. Statement

Use the Wilson thermal side of
[smoothed transport §§1–5](../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md).
Thus $V=N^4$ for either parity, $\beta=4/g^2$ with $\beta/\log N$
in a compact positive interval, periodic gauge links and spatial spin,
antiperiodic temporal spin and the original negative exponent. Use
$A=\mathrm{chir}\,D_W(m)$ Hermitian for $m$ in a fixed compact
subinterval of $(-1,\infty)$, and subscript $\mathrm f$ at identity
links. The operator conventions use the unitary shifts and Hermitian
spin matrices commuting with them in
[WilsonFrame, inc and diff_skew, lines 20–70](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L70).
Use the pure gauge probability $\mathbb P_{\rm g}$, with no hypothesis
on a Pfaffian sign. Put

$$
 \ell=1+\log\beta,\qquad q=\ell/\sqrt\beta,\qquad T=1/q .
$$

For fixed $B>0$, except on one set of probability at most
$\exp(-B V\ell^3/\beta)$, simultaneously in all these masses, $t\ge0$,
$0\le |s|\le1$ and every site-diagonal spin contraction $J$
with color identity, for all sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 \#\{\sigma_i(D_W(m))\le t\}&\le C_B V(t^4+q^4),\\
 V^{-1}|\operatorname{Tr}J[(A-is)^{-1}-(A_{\rm f}-is)^{-1}]|
        &\le C_B(\beta^{-1}+q^4/u)
       \qquad(\sigma_{\min}(A-is)\ge u>0).
 \end{aligned}}                                                     \tag{1}
$$

Count all complex slots, including exact zeros.
At $t\le q$ the previous count was $C_B V\beta^{-8/5}$.
Here it is $C_B V\ell^4/\beta^2$. The proof keeps the
$\beta^{-1}$ in the trace estimate free of logarithmic factors.
The large deviation allowance changes and must be checked when
changing measure.

## 2. A cubic remainder on one open gap

We first control fundamental rectangles with sides up to $D T$ for
any fixed $D$. The proof uses
[joint strips (1)–(4)](../joint65_20261211/joint_strip_law_dec12.md)
and the feature substitution in
[wide rectangles §§2–3](../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md).
We give the changes since the bound $d^3l\le D\beta$ in that result
does not permit two sides of order $T$.

Fix an open time gap in temporal gauge with one omitted seam.
For a transverse run of length $d\le D T$, let $X_i,Y_i$ be the
link quaternions on its two sides, $\Delta_i=X_i-Y_i$,
$M_i=(X_i+Y_i)/2$, and $f$ a signed real component of the ordered
product. Write $L=\sum_i|\Delta_i|$, and $H$ for the maximum of
the chords $|X_I-Y_I|$ over prefixes and suffixes $I$ of the run,
where a subscript interval denotes an ordered product. Then

$$
 |f(X)-f(Y)-Df(M)\Delta|\le C L H^2\quad(L\le1),
 \qquad |f(X)-f(Y)-Df(M)\Delta|\le2L\quad\text{always}.             \tag{2}
$$

For the first inequality expand the two products about $X$, using
$Y=X-\Delta$ and $M=X-\Delta/2$. For a word with exactly $k$
insertions of $\Delta$ in their original order, the coefficient of
the difference is $(-1)^{k-1}(1-k/2^{k-1})$ for $k\ge1$.
It vanishes for $k=1,2$. Fix $k\ge3$ and the middle $k-2$
insertion sites. The sum over the first site is the linear insertion
on a prefix. For any prefix ending at $j$ this sum is

$$
 \sum_{i=1}^j X_{[1,i)}\Delta_i X_{(i,j]}
  = X_{[1,j]}-Y_{[1,j]}
    +\sum_{i=1}^j(X_{[1,i)}-Y_{[1,i)})\Delta_i X_{(i,j]} .
$$

Its norm is at most $(1+L)H$. Expanding from the other end gives
the same bound on the independent last-site sum over a suffix.
The absolute middle sum costs $L^{k-2}/(k-2)!$, by expanding
the corresponding power of the scalar sum. Summation gives (2).
The unconditional bound follows by telescoping the products and
using $|M_i|\le1$.

Set $h=100\sqrt{\ell/\beta}$. Radially project each ambient quaternion
onto the closed ball of radius $1+h$ by the map $R$ and set
$g(z)=(\nabla f)(R(z_1),\ldots,R(z_d))$. Then
$|g_i|\le C$ and $\|Dg\|_{\rm HS}\le C d$ almost everywhere,
since $(1+h)^d\le e^{100D/\sqrt\ell}$ and $R$ is nonexpansive.
With independent normal $z_i$ of means $M_i$ and covariance
$(4\beta)^{-1}1$,

$$
 \left|\mathbb E g_i(z)-(\nabla_i f)(M)\right|
              \le C d \beta^{-100}.
$$

Indeed the expected projection error on each component is at most
$C \beta^{-100}$ by the Gaussian tail beyond distance $h$.
Each partial gradient is multilinear in the other coordinates,
so independence permits replacing each projected variable by
its expectation, then telescoping. This avoids a first-order
loss from projecting at the unit sphere.

Use $S_\pm(z)=z\pm t g(z)/(2\beta)$ with $|t|d/\beta\le c$.
The contraction, Jacobian and paired Gaussian calculation of wide
rectangles §2 applies with the above constants. Explicitly the
ratio of the paired feature integral to the unchanged Gaussian
kernel is

$$
 \mathbb E\sqrt{\det DS_+\det DS_-}
             \exp(tg(z)\cdot\Delta-t^2|g(z)|^2/(2\beta)).
$$

The log Jacobian term is bounded below by $-C t^2d^2/\beta^2$
by the trace expansion of $\log(1-(tDg/(2\beta))^2)$.
The maps are bi-Lipschitz by the contraction inverse equation,
with positive Jacobians almost everywhere. Jensen therefore
bounds the log of the ratio below by

$$
 t(f(X)-f(Y))-|t|\,E-C t^2d/\beta,\qquad
 E=|f(X)-f(Y)-Df(M)\Delta|+C d^2 \beta^{-100}.                      \tag{3}
$$

The error $E$ may be maximized over the eight signed components.
Products of these positive ratios over disjoint gap-bond lists
have expectation at most $\exp(C N^3\ell)$ under the pure law.
Indeed the substitutions with the square root Jacobians act by
unitaries on the Gaussian features, and the Schatten comparison
and single Gauss projection of joint strips §§1–2 are unchanged.
Crucially, we keep $-|t|E$ inside the exponent.

## 3. Rectangles and the retained error

All translation averages below are over the whole torus. Take
$1\le d,l\le D T$. For a rectangle denote its fundamental chord by
$a_{d,l}(y)=|1-U_{d\times l}(y)|$. With the allowance of §1
there is, simultaneously for $1\le b\le\ell^2$, a decomposition
into nonnegative terms

$$
 a_{d,l}\le a_1+a_2,\qquad
 a_1\le C\sqrt{b dl/\beta},\qquad
 V^{-1}\sum_y a_2(y)^2\le C_B \left[
  (dl/\beta)e^{-c b}+(dl)^2\ell^3/\beta^2\right].                 \tag{4}
$$

First, (4) of joint strips gives, simultaneously for each $j\le DT$,

$$
 V^{-1}\sum_y a_{j,1}(y)^2
       \mathbf 1_{\{a_{j,1}(y)^2\ge j h^2\}}
 \le C_B j^2\ell^3/\beta^2 .
$$

Indeed take log allowance $(B+3)V\ell^3/\beta$, multiply the
bound for the normalized sum by $j/\beta$, and use
$N^3\ell=o(V\ell^3/\beta)$ and the tail $e^{-\beta h^2/8}$.
These chords include the length-one gap products on every
subinterval of a transverse run, independently of the seam.
For prefixes choose the dyadic intervals of lengths $2^k\le d$
aligned at the left boundary and wholly contained in the run.
Use the reflected collection for suffixes. Every relevant
interval is the union of at most one of each length, and chords
are subadditive under concatenation. Hence

$$
 H\le C h\sqrt{d}+H_2,\qquad
 V^{-1}\sum_y H_2^2\le C_B d^2\ell^3/\beta^2 .
$$

Here the small pieces sum by a geometric series. For the
remaining ones, weighted Cauchy–Schwarz bounds each squared
sum by $C$ times the sum of squares over the whole collection
with weights $(d/2^k)^{1/2}$. Indeed
$\sum_{2^k\le d}(2^k/d)^{1/2}\le C$.
There are at most $2d/2^k$ intervals at level $k$, so the average
uses $\sum_{2^k\le d}(d/2^k)^{1/2}(2d/2^k)2^{2k}\le C d^2$.
Also $L\le d h+L_2$, with
$V^{-1}\sum_y L_2^2\le C_B d^2\ell^3/\beta^2$ by Cauchy–Schwarz
on the single links beyond $h$.

For $L>1$ we have $L\le2L_2$ eventually. For $L\le1$ use
$H\le2$ and the first bound of (2). In (3) we can thus take
a gauge invariant upper bound on the error,

$$
 E\le E' = C\left(d^2 h^3+H_2+L_2\right).              \tag{5}
$$

In fact $LH^2$ is bounded by the product of the two good
bounds, the second squared, plus $4L_2+C H_2$ using
$H^2\le C d h^2+C H_2$ and $L\le1$.
The $\beta^{-100}$ term fits the first summand of (5).
Both remainders can be taken to depend only on the chords.
For the $l$ consecutive gaps write $E'_{\rm sum}$ for the sum
of (5). Its first part is at most $C_D\sqrt{dl/\beta}$ since
$d^3l\ell^3\le D^4\beta^2$. Its remainder has mean square at
most $C_B (dl)^2\ell^3/\beta^2$ by Cauchy–Schwarz.

For completeness, control the positive excess

$$
 X(y)=\frac{\beta}{dl}\left(a_{d,l}(y)-2 E'_{\rm sum}(y)\right)_+^2 .
$$

For a collection $S$ of rectangles avoiding the omitted seam with
disjoint gap-bond lists, and $0<h_i\le4\beta/(dl)$, the event
$X(i)\ge h_i$ for all $i\in S$ requires one of eight signed
coordinates of the endpoint difference on each run to be at
least $E'_{\rm sum}(i)+\tfrac12\sqrt{dlh_i/\beta}$.
Repeat the tilt $c'\sqrt{\beta h_i/(dl)}$ on each of its $l$
gaps, in the same coordinate, using (3). The signed differences
telescope. The tilt times $d/\beta$ is at most $2c'/l$.
For fixed sufficiently small $c'$ the log lower bound per
rectangle is $(c'/2-C(c')^2)h_i$. Markov's inequality with
the product expectation after (3) bounds the joint probability by

$$
       \exp(CN^3\ell+|S|\log 8-c''\sum_{i\in S}h_i).
$$

This argument uses the explicit (5) even outside the averaged
strip event, where only its translation estimate can fail.

On one disjoint collection of size $n$, expand the product of
$1+(e^{aX}-1)\mathbf1_{\{X\ge b\}}$ with $0<a<c''/2$.
In each selected factor sum the bounds
$e^{a(k+1)}\mathbf1_{\{X\ge k\}}$ for integer
$k\ge\lfloor b\rfloor$. The geometric sum and the subset
expansion give a log moment at most
$C N^3\ell+C n e^{-c b}$. The seam-avoiding rectangles
split into at most $2dl$ disjoint collections by the $l$ residues
of time starts and greedy interval coloring on each transverse
circle, where at most $2d-2$ other starts overlap. Apply Hölder
over these collections, padding by empties, and average over
omitted seams by Jensen. Each rectangle is retained a fraction
$1-l/N\ge1/2$ of the time. Thus

$$
 \log\mathbb E_{\rm g}\exp\left(
 \frac a{4dl}\sum_y X(y)\mathbf1_{\{X(y)\ge b\}}\right)
 \le C N^3\ell+C V e^{-c b}/(dl).
$$

Markov with the same log allowance as before controls the
mean square of the large excess by the right side of (4).
Combining with (5) gives (4). Taking a union over integer $b$
(round down for intermediate values), the polynomial number
in $\beta$ of lengths and finitely many orientations
fits the stated probability. Reversing runs or changing base
preserves chords up to translation.

## 4. Average at every dyadic length

Use adjoint color transport $P(x,y)$ from $y$ to $x$ along ordered
coordinate runs with centered displacements. Flat spin signs stay
in the free kernel. Put $r=1+\operatorname{dist}(x,y)$ in graph
distance. Work at $r\le 3T$ with the constant $D$ of §3 sufficiently
large and fixed, so all the following paths have a local lift on
the periodic torus. For $k\ge1$ choose independent sites
$z_i=x+a_i$, $i=1,\ldots,k$, with $a_i$ uniform in the integer
cube $[-2^i,2^i]^4$. Write $Q_y^k(x)$ for the average of

$$
 P(x,z_1)P(z_1,z_2)\cdots P(z_{k-1},z_k)P(z_k,y).
$$

Take $Q_y^0(x)=P(x,y)$. Interpolate linearly in $r$ between
$Q_y^k(x)$ at $r=2^k$ and $Q_y^{k+1}(x)$ at $r=2^{k+1}$
to get $Q_y(x)$, using the two averages at the same $x$.
We have $Q_y(y)=1$ and $\|Q_y(x)\|\le1$. Extend arbitrarily
by contractions farther away.

For the adjoint hop $O(x,x')$ from a neighbor $x'$ and any
fixed displacement $x-y$ through $r\le2T+2$, put
$B_y(x)=O(x,x')Q_y(x')-Q_y(x)$.
We claim that at any $1\le b\le\ell^2$, for $k_r=1+\log r$,

$$
 \begin{aligned}
 \|B_y(x)\|_{\rm HS}&\le b_1+b_2,\qquad
 b_1\le C k_r\sqrt{b/\beta},\\
 V^{-1}\sum_y b_2^2&\le C_B\left[k_r^2e^{-cb}/\beta+
                                     r^2\ell^3/\beta^2\right],\\
 V^{-1}\sum_y|\operatorname{tr}_{\rm color}
                    Q_y(x)^*B_y(x)|
    &\le C_B k_r^2 (r/\beta+r^3\ell^3/\beta^2).
 \end{aligned}                                                       \tag{6}
$$

The path comparisons are as follows. A triangle of three ordered
paths on sites of pairwise distance at most $Cw$ is bounded in
adjoint norm by a bounded sum of fundamental chords on rectangles
of sides at most $C'w$. Indeed merge the ordered lists of runs
by exchanging unlike coordinate runs, then combine collinear
ones. Each exchange costs one such rectangle, with adjoint
norm bounded by a constant times its fundamental chord.
For a fixed choice of offsets every such rectangle is at a
fixed translation of $y$.

At fixed $k$, reindex the averages at $x,x'$ by the same
intermediate sites. First change the starting endpoint,
holding all distributions fixed. The discrepancy uses only
the first path and the appended hop, so costs bounded-size
rectangles, including the direct $k=0$ case where $r$ is
bounded. Next change the distributions one at a time.
At level $i$ their difference has total variation at most
$C/2^i$ by counting the two outer slices. Since it sums to
zero, subtract the path omitting $z_i$. Now the comparison
is localized to the triangle on $z_{i-1},z_i,z_{i+1}$,
using the endpoint when needed. Its sides are at most
$C 2^i$, including the last step since $r\le C 2^k$.
Finally the change of interpolation coefficients has total
variation at most $C/r$, also across a dyadic boundary.
Subtract a common path and compare successive values of $k$
by adding the last intermediate site. This is a bounded
number of triangles at size $C r$.

Thus $B_y(x)$ is a sum of signed averages of differences
$U-U'$ of orthogonal paths, with total absolute weight
$\le C/w$ at each dyadic $1\le w\le C r$. Each difference
uses boundedly many rectangles of sides at most $Cw$.
For the good pieces of (4) the cost per level is at most
$C\sqrt{b/\beta}$. For the other pieces the root mean
square per level is at most
$C_B(e^{-cb/2}/\sqrt\beta+w\ell^{3/2}/\beta)$ by the
triangle inequality in the translation average. Summing
proves the first two lines of (6).

For the third line, at $b=1$ any such pair satisfies

$$
 \left(V^{-1}\sum_y\|U-U'\|_{\rm HS}^2\right)^{1/2}
 \le C_B(w/\sqrt\beta+w^2\ell^{3/2}/\beta).
$$

For any orthogonal path $V'$ in $Q_y(x)$, the same estimate
holds for $V'-U'$ at scale $r$, with an extra factor $C k_r$,
by collapsing each path to the direct ordered one with at most
$C k_r$ triangles. Since the matrices are real orthogonal,

$$
 |\operatorname{tr}[(V')^*(U-U')]|
 \le \tfrac12\|U-U'\|_{\rm HS}^2+
        \|V'-U'\|_{\rm HS}\|U-U'\|_{\rm HS}.
$$

Use Cauchy–Schwarz in the translation variable, average the
paths independently and sum with weights $C/w$. Each level
costs at most $C_B k_r r(\beta^{-1/2}+r\ell^{3/2}/\beta)^2$.
This proves the trace bound in (6). Using a color trace
separately on each path before differencing would lose a
power of the path length.

## 5. Projected residual and the full trace

With $G_{{\rm f},s}=(A_{\rm f}-is)^{-1}$ use the uniform bound
$\|G_{{\rm f},s}(x,y)\|\le C r^{-3}$ from
[projected residual (4)](../joint65_20261211/joint_projected_residual_dec12.md).
The thermal grid excludes a zero for this free operator.
Use the piecewise linear cutoff $\chi(r)$ equal to one through
$T$ and zero from $2T$ onward. Set

$$
 K_s(x,y)=Q_y(x)\chi(r)G_{{\rm f},s}(x,y),\qquad
 L_s=(A-is)K_s-1.
$$

For every orthogonal projection $\Pi$ of rank at most $Vv^4$,
$q\le v\le4$, the estimates are

$$
 \begin{aligned}
 V^{-1/2}\|\Pi K_s\|_{\rm HS}&\le C v,\\
 V^{-1/2}\|\Pi L_s\|_{\rm HS}
    &\le C_B\left[\frac{v(1+\log(4/v))}{\sqrt\beta}
                                      +\frac{\ell^2}{\beta}\right],\\
 V^{-1}|\operatorname{Tr}J K_{-s}^* L_s|&\le C_B/\beta .
 \end{aligned}                                                       \tag{7}
$$

For $K_s$ each dyadic shell $R\le r<2R$ costs
$C\min(v^2R,1/R)$ in the first line by the row and column
sums and the full Hilbert–Schmidt norm respectively.
Summing gives $C v$. In $L_s$ the cutoff difference is
bounded blockwise by $C T^{-4}$ on $T-1\le r\le2T+1$.
This costs $C T^{-2}=C\ell^2/\beta$ in the second line
and $C T^{-3}\le C/\beta$ in the third.

All remaining terms of $L_s$ are neighbor contributions
of size at most $C r^{-3}\|B_y(x)\|_{\rm HS}$ since the
diagonal terms commute with color and $Q_y(y)=1$.
For $vR<1$ choose $b=1+C_0\log(1/(vR))$, with $C_0$
large enough for $e^{-cb/2}\le(vR)^2$, admissible since
$v\ge q$. The first part of (6) gives row and column
sums bounded by $C R k_{2R}\sqrt{b/\beta}$, hence costs
$C v^2 R k_{2R}\sqrt{b/\beta}$ after projection and division
by $\sqrt V$. The other part costs by its full norm at most

$$
 C_B\left[
     \frac{k_{2R}e^{-cb/2}}{R\sqrt\beta}
        +\frac{\ell^{3/2}}{\beta}\right].
$$

When $vR\ge1$ take $b=1$ and use the full norm for both
parts. These bounds may be split at the matrix level by
dividing each block proportionally to its nonnegative
upper bounds. For the last term keep this split **before**
projection. The blocks on different shells are disjoint,
so its full squared norm divided by $V$ sums to at most
$C_B\ell^4/\beta^2$ over the $O(\ell)$ shells. For the other
terms the sum divided by $\beta^{-1/2}$ is bounded by

$$
 C_B\left[
 \sum_{R<1/v}v^2 R k_{2R}\sqrt{1+\log(1/(vR))}
 +\sum_{R\ge1/v} k_{2R}/R\right]
 \le C'_B v(1+\log(4/v)).
$$

Indeed moving $j$ dyadic steps from $1/v$ costs $2^{-j}$
times at most $C(1+j)^{3/2}$ in the scaled sums. This
proves the second line. For the trace in (7) the spin
and color factors separate because $J$ acts only on spin
at each site. Both kernels now have the same base $y$.
The third line of (6) gives total cost at most

$$
 C_B\sum_{R\le 3T} k_{2R}^2
        \left[\frac1{R\beta}+\frac{R\ell^3}{\beta^2}\right]
 \le C'_B\left[\frac1\beta+\frac{T\ell^5}{\beta^2}\right]
 \le C''_B/\beta
$$

over dyadic shells, proving (7).

Take $s=0$ and use the spectral projection of $A$ through
modulus $t$, of rank $Vv^4$. If $v\ge q$, (7) and
$A K_0=1+L_0$ give

$$
 v^2\le Ctv+C_B v(1+\log(4/v))/\sqrt\beta+C_B\ell^2/\beta
       \le C'_B v(t+q).
$$

If $v<q$ the count already fits. This proves the first line
of (1). For $G_s=(A-is)^{-1}$ use

$$
        G_s=K_s-K_{-s}^*L_s+L_{-s}^*G_s L_s .
$$

This follows by expanding $K_s=G_s(1+L_s)$ and
$K_{-s}^*=(1+L_{-s}^*)G_s$. The diagonal of $K_s$ is free.
Through modulus $q$ in $A$, the rank bound and the second
line of (7) give cost at most $C_B q^4/u$ for the last
term in the normalized trace by Cauchy–Schwarz. On each
dyadic band $v<|\lambda|\le2v$ starting at $q$, the same
argument with $\|G_s\|\le1/v$ on the band costs at most

$$
 C_B\left[\frac{v(1+\log(4/v))^2}{\beta}
                      +\frac{\ell^4}{v\beta^2}\right]
$$

through $v\le1$. In applying (7) take a constant multiple
of $v$ for the rank, or the full norm once that multiple
exceeds four. The sum is at most
$C_B(\beta^{-1}+\ell^4/(q\beta^2))\le C'_B/\beta$.
The remaining spectrum above one costs at most $C_B/\beta$
by the full norm. This proves (1).

Run `python3 -I -B check_wilson.py` for 101,129 finite rational checks
of noncommuting products, dyadic paths, color traces and powers
in [the diagnostic script](check_wilson.py). The probability and
operator bounds are analytical. They control no mixed
physical Ward sign by themselves.

Signed by OpenAI Codex GPT-6 `/root/wilson` under Li Botao.
