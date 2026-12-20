# Transfer spectrum of the transported Wilson face in the neutral trace

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

## 1. The two linear columns

Keep $S=1$, $Z_1$, $P$, $R$, $v$, $w_j$, $r$ and $h$ of
[the trial (1)–(5)](wilson_neutral_trial_dec20.md) at
**7bedb350a02c4e340403facd30f26049ed8b832c**. In particular the
original $N^4$ signed Wilson–Majorana law has negative exponent,
the original charge divisor, periodic gauge and spatial spin,
antiperiodic time spin, $m\in J\Subset(-1,\infty)$ real and
$\beta/\log N$ in a compact positive interval. Use the same fixed
real unit singlet $v$ and $n=\lfloor\beta^{1/250}\rfloor$.
The tensor product of all outgoing path transports is denoted by
$\mathcal U$, so $P=\mathcal U v$. For a real three-vector $y$ at
the root the new slot at $x$ gives the real vector
$-{\rm i}(y\cdot J_x)v$ in the fixed real frame of
[singlet insertion §1](wilson_neutral_coulomb_dec20.md).

For a spatial face $f$ write $x_f=\boldsymbol q_f/\sqrt h$
in the quaternion convention of trial §2. Transport its vector
from its base to $o$ by an adjoint rotation $O_f$ along the
reverse of the coordinate detour in trial §1. For a bond $e$
transport its three left derivative directions to $o$ by $O_e$
along fixed coordinate paths. In a box of side $O(n)$ these
paths have lengths $O(n)$ and stay in a box of that order.
Use real lists $b_x(f)$ on faces and $g_x(e)$ on bonds,
one per new slot. Define a spatial column and a kinetic column
in their respective paired bases by
$$
 \begin{aligned}
 Z(b)&=-{\rm i}\mathcal U\sum_{\substack{x,f\\\rm slots,\ faces}}
                  b_x(f)((O_f x_f)\cdot J_x)v,\\
 X(g)&=-{\rm i}\mathcal U\sum_{\substack{x,e,i\\
                \rm slots,\ bonds,\ generator\ frame}}
      g_x(e)((O_e\mathbf e_i)\cdot J_x)v\,d_{e,i}.
 \end{aligned}
$$
Here $\mathbf e_i$ is the $i$th unit vector in the adjoint frame
and $d_{e,i}=\sqrt h D_{e,i}$ acts only to the right. These are
equivariant by the singlet law and rotation of the generator
frame at the start of $e$. The letter $Z$ with face argument
denotes a column, as distinct from the partition $Z_1$.
On entries of either column take the norm with weights $w_j$.

Use spatial curl $C$ on each list, with signs of the ordered
positive face in trial §1. For a face list in the above box, set
$z(r)=r/(1-r+r^2)$. We first prove
$$
 \boxed{\displaystyle
     \|Z(b)-z(r)Z((1+CC^\dagger)b)\|
                              \le C_1 n^2 h^{1/8}\|b\|_1 .}          \tag{1}
$$
The entry multiplier is bounded on the entire positive axis.
Here $\|b\|_1$ sums absolute coefficients including slots.

## 2. The bounded ratio equations

Write $a=(1-r)/(1+r)$ and $t=\sqrt r/(1+r)$. In column norm,
$$
 \begin{aligned}
 a Z(b)&=-2t X(C^\dagger b)+O(n^2 h^{1/8}\|b\|_1),\\
 a X(g)&=-\tfrac12 t Z(Cg)+O(n^2 h^{1/8}\|g\|_1).
 \end{aligned}                                                       \tag{2}
$$
To justify local replacements on the kinetic cut, first let
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ be a face deficit.
By [growing products §1](wilson_neutral_products_dec20.md),
$\langle E_f\rangle_{1,k}=O(\sqrt h)$.
Indeed the one-factor adjacent bound and finite bands on these
four links give $\|(W(E_f)-E_f)\|_{1,k}=O(\sqrt h)$ by the
second scaled electric moment and exponential tail of
[all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md).
Use the diagonal entry identity for $W(E_f)$ and
$\langle E_f\rangle_{1,s}=O(h)$.
Next $\|\sqrt{E_f}\,d_{e,i}\|_{1,k}^2=O(h^{1/4})$ uniformly.
Commute the left skew derivative in the square past $E_f$.
The derivative of the deficit is $O(\sqrt h)$ after scaling.
The other term is bounded by
$\langle E_f^2\rangle_{1,k}^{1/2}\|d_{e,i}^2\|_{1,k}$
using $0\le E_f\le2$ and the fourth electric moment.
Consequently in a product before one right derivative each
elementary face chord costs $O(h^{1/8})$ on the kinetic cut.
Two paths of length $O(n)$ with the same ends in this box differ
by at most $C_1 n^2$ face interchanges, by sorting their steps
in the lift and cancelling backtracks.

For the first line of (2) use
$a Z(b)=-t[W(Z(b))-V(Z(b))]$ entrywise, with kinetic entries
on the right. Apply growing products (1) to the multiplication
$\sqrt h Z(b)$ and divide by $\sqrt h$. Its strings have length
$O(n)$, its coefficient budget $O(\|b\|_1)$ and it has real
components. The resulting error is
$O(n^2\sqrt h(1+\log\beta)^2\|b\|_1)$. The principal term before
$-t$ is four times the contraction of the derivatives of
$\sqrt h Z(b)$ with the scaled right derivatives. Hits on
$\mathcal U,O_f$ leave the imaginary face coordinate bounded
by the chord, with at most $O(n)$ hits per term. A hit on
the quaternion at one of the four edges gives at identity
the signed unit generator coordinate divided by two, by
$U_e=\exp(-{\rm i}\theta\sigma_i/2)$. At general links use
the prefix rotation to the face base and an error bounded
by the face chord, by differentiating the ordered product.
Change the transport of this generator to $O_e$ by the preceding
path comparison. This gives $2X(C^\dagger b)$ including all
incidence signs, proving the first line.

For the second line use
$$
 \frac{W(X(g))-r V(X(g))}{1+r}
   =t\big[B^{-1/2}X(g)B^{1/2}-B^{1/2}X(g)B^{-1/2}\big]
$$
in the paired bases. On the left both conjugates can be
replaced by $X(g)$ at cost $O(n^2\sqrt h(1+\log\beta)^2\|g\|_1)$
by the telescoping estimate before the last line of growing
products (1), applied to each coefficient before $d_{e,i}$.
The right side is the same contraction with the derivative
replaced by the magnetic force $\alpha_{e,i}$ plus
$O(\sqrt h\|g\|_1)$ from the relative Fock derivative there.
Here $\alpha$ is the scaled derivative of the log spatial
Wilson weight. Differentiation of the half trace gives minus
one half the incident signed sum of the $x_f$ transported to
the bond start. Replacing these transports followed by $O_e$
by $O_f$ costs $O(n^2\sqrt h)$ per entry by the spatial mixed
moments as in trial §2. This proves (2).
Eliminate $X$ and use $a^2+t^2\ge1/4$ and
$t^2/(a^2+t^2)=z(r)$ to obtain (1).

## 3. Limiting spectral measure

For a finite face list $b$ define $\widehat b(q)$ by Fourier
transform in position, with phase $e^{-{\rm i}q\cdot y}$ at
base $y$, and keep the face orientation and slot labels.
Write $C(q)$ for the corresponding curl, exterior multiplication
by the vector with entries $e^{{\rm i}q_i}-1$. Put
$u=\sum_{i\ {\rm spatial\ axes}}|e^{{\rm i}q_i}-1|^2$,
$D=\sqrt{u(u+4)}$ and
$$
 \rho(u)=\frac{2+u-D}{2},\qquad
 \mathcal B(b;q)=
 \sum_{i\ {\rm generator\ frame}}
 \left\|\sum_{x\ {\rm slots}}
       (C(q)^\dagger\widehat b_x(q))\otimes J_x^i v\right\|^2 .
$$
The norm uses the bond metric and the spin inner product. At
$u=0$ use zero for the quotients of curl products by $D$.
For fixed finite $b$ and every continuous function $F_1$ on
$[0,1]$ the spatial entries obey
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}
 \sum_{i,j\ {\rm states}} w_j F_1(\min(r,1)) |Z(b)_{ij}|^2
   =\int_{[-\pi,\pi]^3} F_1(\rho(u))\frac{\mathcal B(b;q)}{D}
                                             \frac{d^3q}{(2\pi)^3}.} \tag{3}
$$

First, even for the growing support of §1,
$$
 \|Z(b)\|^2 =
 \int_{[-\pi,\pi]^3}\frac{\mathcal B(b;q)}{D}\frac{d^3q}{(2\pi)^3}
                      +O(h^{1/50}\|b\|_1^2).                        \tag{4}
$$
The outer $\mathcal U$ cancels exactly in the Gram product.
For each pair, the rotations to $o$ differ from the translated
trees after a common rotation by $O(n R_0)$ interchanges,
$R_0=\lfloor\beta^{1/4}\rfloor$. A common rotation preserves
the contraction since $v$ is a singlet. As in trial §2 the
entry cost is $O(n R_0\sqrt h+n/R_0)$ by Cauchy–Schwarz and
the single-face bounds, treating the exceptional translations
separately. Use growing products (3) for the original tree
average. The periodic-grid to integral error per entry is
$O((1+n)/N)$ by the cell comparison in
[slice covariance §2](wilson_slice_covariance_dec14.md).
Indeed the symbol is bounded with first derivatives at most
$C_1(1+n+1/|q|)$ including its phase. This proves (4) since
the first Gram block is $C(q)C(q)^\dagger/D$.

To prove (3) first use a continuous multiplier of $z(r)$.
The spatial list operator $CC^\dagger$ on the infinite lattice has
spectrum in $[0,12]$. For finite $b$ approximate
$(1+CC^\dagger)^{-1} b$ by polynomials in $CC^\dagger$ applied to
$b$, uniformly on this interval. For each fixed approximant $b'$
the list is finite. By (1) the column $z(r)Z(b)$ differs from
$Z(b')$ by at most $\|Z(b-(1+CC^\dagger)b')\|+o(1)$.
By (4) its upper limit is bounded by a constant times
$\|b-(1+CC^\dagger)b'\|_2$. This tends to zero since the
main Gram operator has norm at most one before the bounded
slot contraction. Apply the argument successively for any fixed
power of $z$, using $\|z\|_\infty\le1$, and polarize (4).
On the range sensed by $C(q)^\dagger$ the inverse multiplier
is $(1+u)^{-1}$. Polynomial approximation on $[0,1]$ proves
the corresponding continuous multiplier assertion.

The function $z$ on $[0,1]$ is increasing onto $[0,1]$ with
continuous inverse, and $z(\rho(u))=(1+u)^{-1}$. On $r>1$
this inverse at $z(r)$ gives $1/r$. By
[singlet insertion (5),(6)](wilson_neutral_coulomb_dec20.md)
the part $r>\exp(C_0 h^{1/24000})$ is negligible in (3) since
$\|Z(b)\|_{\rm op}\le C_1 h^{-1/2}\|b\|_1$.
On the remaining $r>1$ use uniform continuity at one.
This selects the root $\rho(u)$ and proves (3).

## 4. A bound down to small transfer energies

For the growing coefficients $c=(c_x)$ of trial (2) one has
$$
 \boxed{\displaystyle
    \sum_{\substack{i,j\ {\rm states}\\|\log r|\le s}}
               w_j |Z(c)_{ij}|^2
                       \le C_1(s^2+n^{-1}),\qquad 0\le s\le1 .}    \tag{5}
$$
Write $M=CC^\dagger$. For an integer $1\le k\le n$ take
$$
 b=\tfrac1{12}\sum_{\substack{0\le j<k\\\rm geometric\ series}}
           (1-M/12)^j c,\qquad
 c-Mb=(1-M/12)^k c.
$$
These lists are supported in a box of side $O(n)$,
$\|b\|_1\le C_1kn^{3/2}$ and $\|c-Mb\|_1\le C_1 n^{3/2}$
by the contraction and the bounded squared norm of $c$.
The transforms of $c_x$ belong to the curl range and have
norm at most $C_1/\sqrt u$ as in trial §1. Use (4) and the
Gram multiplier $u/D$ on this range. The corresponding integrals
are bounded by
$$
 \begin{aligned}
 \|Z(c-Mb)\|^2
    &\le C_1\int_0^{\sqrt3\pi} y e^{-c_1 k y^2}\,dy
                        + C_1 h^{1/50}n^3\le C_2/k,\\
 \|Z(b)\|^2
    &\le C_1\int_0^{\sqrt3\pi} y\min(k^2,y^{-4})\,dy
                        + C_1 h^{1/50}k^2 n^3\le C_2 k .
 \end{aligned}
$$
Here $y=|q|$, $c_1>0$ and $4y^2/\pi^2\le u\le y^2$.
The second integral splits at $y=k^{-1/2}$.
Also $h^{1/50}n^4\le1$. On the band of (5),
$z^{-1}-1=2\cosh(\log r)-2\le C_1 s^2$ and $z^{-1}$ is bounded.
Hence (1) gives
$$
 \|\mathbf1_{\{|\log r|\le s\}}Z(c)\|^2
          \le C_1(k^{-1}+s^4 k+h^{1/4} n^7 k^2).
$$
The last term is at most $C_1/n$. Take
$k=\min(n,\lceil s^{-2}\rceil)$, using $k=n$ at zero.
This proves (5) for the signed trace with the original spectral weights.

[Exact checks](check_wilson_neutral_faces_dec20.py) test the two
incidence signs, the bounded multiplier, both reciprocal roots,
the filter and all error powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
