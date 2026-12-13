# Local Wilson inverse bounds at the free time exponent

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles. Input main
**46949282b1886f485cb50bfdb0db12561ae2159f**.

## 1. Ranges and powers

Use the full Wilson matrix of
[the site-potential proof (1)–(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c586bac8966f82d21b9365d599356f3cf5d40e4a/n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
on any large integer torus of side $N$, with periodic
gauge links, arbitrary real spin seams $\eta$ and
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Fix $a>0$, $0<\alpha<1/2$ and $0<\sigma<1/20$.
Use

$$
 a\beta^{-\alpha}\le u=|m|\le1/2592,\qquad
 E_*=|\log(1+m)|,\qquad \nu=1/2-\alpha .
$$

We use $u$ equal to the actual displacement throughout
the site-potential construction. In particular
$u/2\le E_*\le2u$. The goal is an estimate with rate
$(1-\sigma)E_*$ in a chosen coordinate direction.
The good-field condition for that estimate is local.

Fix $A\ge\max(10^8,1000/\sigma)$. In the cited construction
of $q_x$ use $K=\lceil 50A/\nu\rceil$ and the displayed
$d_0$ there with this $K$. Keep $b=u/512$, $M=16$,
and in the construction of $Q$ use

$$
 n=\left\lceil16 A M b^{-1}\log\beta\right\rceil,\quad
 R=2n+8,\quad S=\left\lceil A\log\beta/E_*\right\rceil,\quad
 w=\lceil1/u\rceil .
$$

Thus $w\le S<R$, $R/S$ is bounded, and $R/N\to0$
uniformly. The constants can depend on the fixed
parameters. A cube is good if its faces satisfy
$E_f\le\beta^{-1+\nu}$ in the fundamental deficit.
With $W=H_m+\mathrm i(q+t1)$,
$B^\eta(t)=JW$, $G=(B^\eta(t))^{-1}$, the site proof
gives the following for $0\le t\le\beta^2$,

$$
 \begin{aligned}
 0\le q_x &\le\beta^{-40A}
                 &&\text{on a good radius-four cube at }x,\\
 \|G\|&\le512/[u(1+t)],\\
 \|1-Q B^\eta(t)\|&\le2\beta^{-32A},&
             \|G-Q\|&\le\beta^{-30A}.
 \end{aligned}                                                       \tag{1}
$$

Indeed $d_0\le C\beta^{2\alpha}$, the one-face factor
is at most $(C\beta^{-\nu})^K$ on this event and the
Chebyshev denominator is at least $\beta^{32A}/2$.
Skewness, fixed hopping range of the contractions and
the representation of each normalized step by matrix
polynomials are unchanged.

Use the maximum of the four shortest cyclic coordinate
distances for $d(x,y)$ and its minimum over the respective
sites for $d(X,Y)$ between nonempty sets. Put $Q_S(x,y)=Q(x,y)$
when $d(x,y)\le S$ and zero otherwise, and let
$D=1-Q_S B^\eta(t)$. We prove the following for any two
sets $X,Y$ each in a cube of radius $w$. Write $1_X,1_Y$
for site restrictions and take $x_0\in X$. When
$d(X,Y)\le S$,

$$
 \boxed{\displaystyle
 \|1_X Q_S 1_Y\|
 \le\begin{cases}
      C u^{-1}e^{-E_* d(X,Y)/40000}&\text{on all fields},\\
      C_\sigma u^{-1}e^{-(1-2\sigma)E_* d(X,Y)}
                  &\text{on a good cube of radius }3R\text{ at }x_0 .
     \end{cases}}                                                    \tag{2}
$$

A single site block of $D$ vanishes at distance greater
than $S+1$. For $d(x,y)\le S+1$ it satisfies

$$
 \boxed{\displaystyle
 \|D(x,y)\|\le
 \begin{cases}
       \beta^{-A/50000}&\text{on all fields},\\
       \beta^{-(1-3\sigma)A}
                  &\text{on a good cube of radius }3R\text{ at }x .
 \end{cases}}                                                        \tag{3}
$$

For $t>\beta^2$ take $Q_S=(\mathrm i t)^{-1}J^{-1}$
and $D=-(H_m+\mathrm i q)/(\mathrm i t)$ as before.
No good cube is needed on this last interval.

## 2. The bound on every field

Conjugate $W^\dagger$ by multiplication by
$\exp(\theta d(x,X))$ at the variable site $x$, where
$\theta=u/10000$. Each of its eight neighbor terms
has norm at most one because it uses a spin projector,
a unitary shift and chirality. The difference in operator
norm is at most $8(e^\theta-1)\le 9\theta$ on this
mass interval. Since $9\cdot512/10000<1/2$, (1) and
a geometric series give for any column $f$ supported
in $X$ and $v=(W^\dagger)^{-1}f$

$$
           \|e^{\theta d(\cdot,X)}v\|
                    \le\frac{1024}{u(1+t)}\|f\| .                   \tag{4}
$$

As $G^\dagger=J(W^\dagger)^{-1}$ this also bounds the
$X,Y$ block of $G$ by $C u^{-1}e^{-E_*d(X,Y)/20000}$.
This step uses the actual noncommuting $q$.

## 3. Weighted quadratic form inside the good cube

Let $\Pi$ be restriction to the cube of radius $R$
at $x_0$, regarded as an orthogonal projection. For
columns there use their zero extensions on the torus.
Assume the radius-$3R$ cube good. All faces needed by
the quadratic forms below have represented chord bounded
by $e=2\sqrt{2\beta^{-1+\nu}}$, with $e/u\to0$ uniformly.
Use the unitary shifts, $L_i$ and $X_i$ of the
[November calculation, Gap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
as expanded in §2 of the site proof. On these columns

$$
 \begin{aligned}
 H_m^2&=m^2 1+2(1+m)\sum_{i\ \mathrm{axes}} L_i
     +\sum_{i<j\ \mathrm{axis\ pairs}}(X_i^\dagger X_j+X_j^\dagger X_i),\\
 X_i^\dagger X_j+X_j^\dagger X_i&\ge-5e\,1 .
 \end{aligned}
$$

One lower bound is $H_m^2\ge m^2 1-30 u e\,1$.
For $m>0$ use $\operatorname{Re} D_W(m)\ge m1$.
For $m=-u$ use the exact identity

$$
 H_{-u}^2=u H_{-1}^2+(1-u)H_0^2-u(1-u)1
$$

and $H_{-1}^2\ge(1-30e)1$ here, where $H_0$ denotes
$H_m$ at $m=0$. Combine this lower bound with weight
$1-u$ and the full mixed-pair bound with weight $u$.
It follows that

$$
         H_m^2\ge (m^2-60ue)1+u\sum_{j\ \mathrm{axes}}L_j.          \tag{5}
$$

Choose axis $i$ and either sign of
$\theta=(1-\sigma)E_*$. For a matrix restricted to the
cube, subscript $\theta$ means conjugation by multiplication
by $e^{\theta x_i}$ in the common short coordinate chart.
Every term of $H_m^2$ moves by at most one in axis $i$.
The Hermitian real part of its tilted compression equals
the original compression plus $\cosh\theta-1$ times the
compression of all terms moving in $i$. The latter sum is

$$
 \begin{aligned}
 &-2(1+m)(1-L_i)
 +\sum_{j\ne i\ \mathrm{axes}}
           (X_i^\dagger X_j+X_j^\dagger X_i-2L_j)\\
 &\hspace{12mm}\ge -2(1+m)1-2\sum_{j\ne i\ \mathrm{axes}}L_j-15e\,1 .
 \end{aligned}
$$

Indeed the part of $X_i$ with no hop in $i$ is the
identity. The original seams change none of this
decomposition. Use
$2(1+m)(\cosh E_*-1)=m^2$ and convexity of $\sinh$
on the positive axis to obtain

$$
   2(1+m)(\cosh\theta-1)\le(1-\sigma)^2m^2,\qquad
                   \cosh\theta-1\le u^2 .
$$

Leave $(\sigma/2)H_m^2$ aside and apply (5) to the
remaining part. The coefficient of each $L_j$ is at
least $(1-\sigma/2)u-2u^2>0$. The remaining multiple
of the identity, before adding $t^2$, is bounded below by
$(3\sigma/2-\sigma^2)u^2-60ue-15eu^2\ge(\sigma/2)u^2$
eventually. Thus for every $z$ supported in the cube

$$
 \boxed{\displaystyle
 \operatorname{Re}\langle z,(\Pi(H_m^2+t^2 1)\Pi)_\theta z\rangle
 \ge\frac{\sigma}{2}\left(\|H_m z\|^2+(u^2+t^2)\|z\|^2\right).}       \tag{6}
$$

The square is taken on the full lattice before compression.
In particular no artificial Wilson boundary condition
has been imposed.

## 4. Separating the boundary error

If $d(X,Y)\le 2S$, both sets are inside $\Pi$
eventually. Use $v,f$ from (4), $\|f\|\le1$, and
$T=\Pi(H_m^2+t^2 1)\Pi$ on the retained sites. Then

$$
 T\Pi v=\Pi(H_m+\mathrm i t)f
       +\mathrm i\Pi(H_m+\mathrm i t)qv-\Pi H_m^2(1-\Pi)v.          \tag{7}
$$

The last two terms together have norm at most
$\beta^{-20A}$ eventually. For the second term use
$q\le\beta^{-40A}$ on the radius-$(R+1)$ cube and
(4). For the last one the distance from $X$ to the
exterior is at least $R-2w$. Thus (4) gives a factor
$\exp[-u(R-2w)/10000]$ with
$uR/10000\ge (32\cdot16\cdot512/10000)A\log\beta$.
By the untilted bound (5) these two terms after
inversion of $T$ cost at most $\beta^{-18A}$.

For the first term take
$z=(T_\theta)^{-1}(\Pi(H_m+\mathrm i t)\Pi)_\theta f'$,
where $f'$ is the tilted $f$. By (6),

$$
 \frac{\sigma}2(\|H_m z\|^2+(u^2+t^2)\|z\|^2)
  \le \|f'\|\big(\|H_m z\|+(t+C u)\|z\|\big).
$$

Indeed the adjoint applies the opposite tilt and the
two affected hops change by at most $2(e^{|\theta|}-1)$
in norm. Cauchy–Schwarz gives
$\|z\|\le C_\sigma\|f'\|/(u+t)$. Select the axis and
sign of maximum coordinate separation between one
site in each set. In the exponent all pairs of sites
retain at least $|\theta|(d(X,Y)-4w)$, since each set
has diameter at most $2w$. The resulting estimate is

$$
 \|1_X G 1_Y\|\le
       \frac{C_\sigma}{u} e^{-(1-\sigma)E_* d(X,Y)}
                           +\beta^{-18A}.                            \tag{8}
$$

Here $E_* w$ is bounded. The rate in (8) uses the
free threshold for either sign of $m$. In particular
the negative mass case keeps the exact $\cosh$ term
in (6).

For $d(X,Y)\le S$ pass from $G$ to $Q$ by (1).
Removing the entries of distance greater than $S$
costs at most $C w^4$ times the largest removed site
block by the Euclidean row and column sum bound.
These removed distances are at most $S+4w\le2S$.
For individual entries use (4), or (8) under the good
condition with the same $\Pi$ and the source site
in $X$ in (7). In the first case the extra factor
$C w^4$ is absorbed by $e^{-E_* S/40000}$, and in
the second case by $e^{-\sigma E_* S}$. This proves (2).

At distance at most $S-1$ the residual $D$ coincides
with $1-Q B^\eta(t)$. At distance $S$ or $S+1$
it is a sum over at most nine sites of restricted
steps of distance at least $S-1$, times blocks of
$B^\eta(t)$ of norm at most $C(1+t)$. Use (2)
and $t\le\beta^2$. The fixed slack
$A(1/40000-1/50000)>4$ and $\sigma A>4$ absorb
the polynomial losses. This proves (3). In
particular $\sum_{j\ge0\ \mathrm{Neumann\ series}}D^j Q_S$
converges absolutely in the maximum row sum norm
and gives the exact $G$ since $S^4\le\beta^2$
eventually. For $t>\beta^2$ use the separate
range-one formula instead.

## 5. Representation by polynomial entries

Each $Q_S$ entry with fixed sites keeps its unique
short seam sign. The same is true of $D$ since
its contributing displacements in each coordinate
are at most $S+1$ and its constituting polynomials
have hopping length at most $R+1<N/2$. Thus there
is a common path expansion across all real seams.

For $t\le\beta^2$ a block element of $1_X Q_S1_Y$
on the two test columns of (2) of norm at most one
is a sum of at most $C w^8$ site and fiber entries
of $Q$ with coefficients at most one. Each $Q$
entry after division by $2/b+n/M$ is an allowed
matrix polynomial of degree at most $R$ on a
fixed-range contraction by §3 of the site proof.
A site entry of $D$ is a sum of a constant and
a bounded number of such terms multiplied by one
entry of $B^\eta(t)$, a fixed-radius polynomial
bounded by $16(1+t)$. In each case the absolute
coefficient sum after scaling these constituent
factors to unit bounds is at most a fixed power
of $\beta$. These expansions may be deferred until
a plane could meet the radius-$3R$ cube. Equation
(2) applies to the **whole** scalar before this
expansion. The cube covers the recorded smaller
supports using the actual hopping ranges one for
the dilation and two for its squared contraction.

[Exact checks](check_wilson_local_decay_dec13.py)
test the mixed-pair decomposition under the tilt,
the localized equation (7), both signs and the
slack in the decay estimates. Bounds on the
original signed source still require gluing and
restoration of the potential.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
