# One Wilson step in the Schatten norm before the physical time trace

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
C18, E07 and D03. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. The rectangular half

Keep [one Wilson step §§1–3](wilson_adjacent_polynomial_dec21.md)
at **b8f14dc898c73b9f4e04be77892b9c2a38876fa3**,
including the negative Majorana exponent, charge division, periodic
gauge and spatial spin, antiperiodic time, $N^4$, $m\in J$ for
a real compact $J\subset(-1,\infty)$ and $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval.
Write $\tau=Z_1^{1/N}$ for the physical transfer norm and use
the [spatial lift](wilson_thermal_lift_dec20.md) at
**a07b01aab1667d8b1ae3e366500b565050f3fda5**,
$$
     G_R=W K^{1/2}P_{{\rm G},R},\qquad G=G_1,\qquad
          T=G^\dagger G,\qquad W^\dagger W=B .
$$
Here $R$ has a fixed number of adjoints and fundamental pairs
at bounded separation. The neutral kinetic space is the input.
Use $\|\cdot\|_p$ for the Schatten norm, $\|\cdot\|$ for operator
norm. Thus $\|G\|_{2N}=\sqrt\tau$ and
$\|G_R\|_{2N}\le C\sqrt\tau$ by [critical products §1](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.

Take $A$ from one Wilson step §1, with charge at most one
and degree $d$, mapping neutral to $R$. For all sufficiently
small fixed $\theta>0$, take $r=\lfloor\theta\beta\rfloor$
and $d\le\eta\beta$ with $\eta>0$ sufficiently small after
$\theta$. There is an ordered differential polynomial $P$
in just the bonds used by each word, with at most $d$ linear
multiplications and $d+2r$ invariant derivatives divided by
$\beta$, of charge at most $C^{1+d+r}$, such that
$$
 \boxed{\displaystyle
 \|G_R (K^{1/2} A K^{-1/2}-K^{-1/2}P K^{1/2})\|_{2N}
                              \le C\sqrt\tau\,e^{-c\beta}.}         \tag{1}
$$
Here $c>0$ may depend on $\theta$ and the upper bound for
$\eta$. In particular (1) applies before any other time
insertions. It is homogeneous in the charge.

## 2. The electric tail with growing local spin

In [static multiplicity (2)](wilson_static_multiplicity_dec14.md)
at **ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7**, one can
allow a total doubled spin of at most $C_0\beta$ at each
site, with constants depending only on $C_0,J$. For such
a tensor $S$, let $Q_{e,u}$ project onto doubled spin at
least $u$ on bond $e$. Then
$$
             \|G_S Q_{e,u}\|_{2N}
                \le C e^{-c_0 u}\|G_S\|_{2N},
                          \qquad u\ge A_0\beta .                  \tag{2}
$$
We check the dependence in [screening (24)–(29)](../wilson_physical_flux_current/screening.md)
at **b94a1c81f6fa372c762f1f9b66c21eb205e77c36**. Detach the
tile interior as in (25) there. Every static factor belongs
to the exterior multiplicity, so the dimension bound on the
internal singlet multiplicity stays
$\prod_{e\ {\rm internal}}(l_e+1)^2$. At interior vertices
the exterior spin $q_v$ is at most $2+C_0\beta/2$. At boundary
vertices it still obeys $2q_v\le\sum_{e\ni v\ {\rm internal}}l_e$
on contributing assignments. The new tile label obtained by
rounding $2+\max q_v$ up to an even integer and adding the old
parity is at most $C'\beta+6l$, with $l$ the largest incident
internal boundary label or zero if none. The singlet test is
unchanged.

For the original cost $u_l=\log(I_1(\beta)/I_{l+1}(\beta))$
the adjacent ratios there give
$$
      u_{\lfloor C'\beta+6l\rfloor}\le C''(\beta+u_l).
$$
For $l\le C'''\beta$ use the upper bound
$u_j\le j\log(1+2(j+1)/\beta)$ and for larger $l$ also use
$u_l\ge c l\log(1+l/\beta)$. Each boundary label is charged
on at most two tiles of bounded size. Thus the constant
term and boundary coefficient in screening (26) are still
$C\beta$ per internal bond and $C$ times the boundary
energy. Deletion of hops and plaquettes is independent of the
tensor. The small-boundary search and convergent assignment
sum in (26)–(29) now have the same uniform constants.
On one bond above $A_0\beta$ use $u_l\ge c l$ and take
the square root in (29). The lift has the same singular
values by $W^\dagger W=B$. This proves (2).

## 3. Interpolation through the whole retained interval

Use $A_0$ of (2), enlarging it above one. Set $D=A_0+4$.
At **integer** $n=\beta z$ translate the Fourier integral of
$I_n$ by $\mathrm i v$, $v=\operatorname{arsinh}z$. Both vertical
sides cancel by periodicity, also with $\cos t$ for $I_n'$.
After canceling the common central exponential put
$$
 \begin{aligned}
 f_z(t)&=\sqrt{1+z^2}\,(\cos t-1)+{\rm i}z(t-\sin t),\\
 R_\beta(z)&=
     \frac{\int_{-\pi}^{\pi}\cos(t+{\rm i}v)\exp(\beta f_z(t))\,dt}
          {\int_{-\pi}^{\pi}\exp(\beta f_z(t))\,dt}.
 \end{aligned}                                                       \tag{3}
$$
Use this quotient also at noninteger $\beta z$. Equality
with the unshifted quotient is required only on the integer
samples, where $R_\beta(n/\beta)=I_n'/I_n$.

On a fixed complex neighborhood of $[-D,D]$ take the branches
real on that interval. There $\operatorname{Re} f_z(t)\le-c t^2$
on $[-\pi,\pi]$, by shrinking the neighborhood. Indeed the
real $z$ bound uses $1-\cos t\ge2t^2/\pi^2$ and
$(t-\sin t)/t^2$ is bounded. After multiplication by
$\sqrt\beta$ the denominator is
$$
     \sqrt{2\pi/\sqrt{1+z^2}}+O_D(\beta^{-1/2})
$$
uniformly. Substitute $t=s/\sqrt\beta$, use
$C_D(|s|^3/\sqrt\beta+s^4/\beta)$ for the exponent difference
from the Gaussian and integrate on the straight interpolation
with common bound $e^{-c s^2}$. The omitted Gaussian tail
is exponentially small. The scaled numerator is bounded by
the same majorant times a constant. Consequently (3) is
bounded and holomorphic there for all large $\beta$.
It is even by $t\mapsto-t$.

Choose $R>1$ close enough to one that
$D(w+w^{-1})/2$ for $R^{-1}\le |w|\le R$ stays in that
neighborhood. In this paragraph $R$ denotes only the outer
radius. The Laurent coefficients at $\pm j$ agree by inversion,
are zero for odd $j$ and have modulus at most $C R^{-j}$
for $j\ge0$ by the circle integral. Thus
$$
     R_\beta(z)=
         \sum_{k\ge0\ {\rm Chebyshev\ orders}}
                   b_k T_{2k}(z/D),\qquad |b_k|\le C R^{-2k}
                             \quad(-D\le z\le D).                  \tag{4}
$$
Here $T_j(\cos t)=\cos(jt)$, and
$T_{j+1}(x)=2xT_j(x)-T_{j-1}(x)$. The coefficient sum of
$T_{2k}(z/D)$ is at most $3^{2k}$ since $D\ge1$.
Each such polynomial uses only powers of $z^2$.

For a quaternion coordinate $X$ use the original generators
$-{\rm i}\sigma_i/2$, left derivatives $D_e^i$ and positive
Casimir $\mathcal C=-\sum_{i\ {\rm adjoint\ metric}}(D_e^i)^2$.
Replace the Taylor series in one Wilson step (5) by (4) with
$z^2=(4\mathcal C+1)/\beta^2$. Keep the other terms
$$
           -X/\beta+
          (4/\beta)\sum_{i\ {\rm adjoint\ metric}}(D_e^i X)D_e^i
$$
at order zero. Indeed on each shift $l\to l\pm1$, for
$n=l+1$, the exact ratio is $I_n'/I_n\mp n/\beta$.
This is one Wilson step (3) and includes the lower shift.
Use the ordered product and truncate its **total** Chebyshev
order at $r$. It is equivariant by the Casimir and commutator
formula in that proof. The recurrence above, the expansion of
each Casimir, and $\binom{r+d}d\le2^{r+d}$ give the stated charge
and derivative count for $P$.

## 4. Output shells in the half norm

Denote the difference in parentheses in (1) by $H$.
For one word let $u$ be the maximum of $l_e+1$ on its
used bonds **in the output**, with maximum one for the
empty word. Work first on finite harmonics. Along any
specified sequence of the $d$ shifts the intermediate labels
differ by at most $d$ from the output labels. The corresponding
entry compressions have norm at most one and distinct initial
label tuples have orthogonal outputs for that sequence.
The full half conjugation at the ends costs at most
$[C(1+(u+d)/\beta)]^d$ by the adjacent ratios.
For $u\le(A_0+1)\beta$ and $d\le\beta$ all arguments lie
in (4). The Chebyshev factors have magnitude at most one,
and after multiplying each order $k$ by $R^k$ with the
radius of (4) the absolute sum per factor stays bounded.
The omitted terms and $2^d$ shift lists therefore give a
norm bound $C^{d+1}R^{-r}$ on this whole output region.
For $u>(A_0+1)\beta$ the true ratios and the polynomial
part have on shell $u$ the common norm bound
$$
                  [C(1+u/\beta)]^{C(d+r+1)} .                      \tag{5}
$$
For that bound use the coefficient sums of the recurrence
and the shift ratios. These claims use the adjoint on
the restricted output to bound the operator on all inputs.

The output shell is contained in the union of at most
$d$ one-bond tails at $u-1$. All their projections commute.
Partition the union disjointly, and use (2) and the Schatten
ideal inequality on each part. A word before final color
contraction can first be projected on the output invariants,
as the shell projections commute with that projection.
In units of $C\sqrt\tau$ the cost is bounded by
$$
            C^{d+1}R^{-r}
         + C d\sum_{u>(A_0+1)\beta\ {\rm shells}}
                       e^{-c_0(u-1)}[C(1+u/\beta)]^{C(d+r+1)}.
$$
Take $\theta,\eta$ small enough that half the exponential
in the summand absorbs the polynomial, using boundedness
of $\log(C(1+x))/x$ on $x>A_0+1$. Take $\eta$ smaller
still for the first term. This proves (1) by summation,
including Schatten convergence from the harmonic core.
The proof used only the fixed static tensor in (1).

## 5. Ordered derivatives at a free end

For an ordered list of $p\le\beta$ angular derivatives
on arbitrary bonds, repetitions allowed, we also have
$$
 \boxed{\displaystyle
 \|(D_1/\beta)\cdots(D_p/\beta)G\|_{2N}
                              \le C^{p+1}\sqrt\tau .}               \tag{6}
$$
When the derivatives act just on $K^{1/2}$, keep all their
adjoint indices, forming the rectangular map of [adjacent
path §2](wilson_adjacent_path_dec21.md)
at **f546769d9d5ecb7589122fd53d845cd98e22abf1**.
It preserves the label tuple and commutes through the kinetic
kernel. It maps into the Gauss sector with $p$ more adjoints
and has norm at most $(C u/\beta)^p$ on the maximum
shell $u$, by contracting the derivative indices in order.
The sector norm for $G_S$ is at most $C^{p+1}\sqrt\tau$
by critical products (1) with no odd sites. Its cap is
$2p\le2\beta$. Up to $(A_0+1)\beta$ take the common operator
bound directly. Above it use (2) on at most $p$ used bonds
as in §4, enlarging $A_0$ to absorb $(C u/\beta)^p$
into half the exponential. Taking individual components
is contractive. When some derivatives act on $W$, the
logarithmic derivative of $\sqrt{vw}$ divided by $\beta$
is a bounded sum of fixed-degree scalar entries on incident
faces and the one auxiliary kernel. The Fock factor is
independent of the central links. At each product-rule step
the hits on previously introduced local entries have total
cost $C p/\beta$, with constant cost for a fresh logarithmic
derivative or continuing to the column. This proves (6)
as in adjacent path §2.

[Finite checks](check_wilson_adjacent_schatten_dec21.py).
The approximation is across one step. It gives no error
bound uniform in an unbounded number of successive moves.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
