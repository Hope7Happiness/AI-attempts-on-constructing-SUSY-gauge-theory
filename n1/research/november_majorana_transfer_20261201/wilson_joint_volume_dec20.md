# Wilson distributions on the original joint continuum and volume sequence

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14, C18,
D02–D04 and D10. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **5ec17423dfd5d7266368b0d05151777d0621b012**.
Use [forest distributions §§1–3](wilson_forest_distributions_dec19.md),
blob **40dbc1325f396fbcd2f19b3bebd1fe44aa4cfc2e**, and
[disjoint transports (1)–(5)](wilson_sparse_slice_dec20.md)
at **9c10e5a09da5c0e42a15ec4e77438edf765efdc0**.

## 1. Joint limit

Keep exactly the physical prescription there. The spacing is
$a=(36\cdot3^j)^{-1}$, the side $L=3^r$, $N=L/a$,
$\beta=4\log N=4/g^2$, $m\in J\Subset(-1,\infty)$ real.
Use all links, each temporal Haar integration, periodic spatial
spin, antiperiodic temporal spin, the negative exponent, original
charge divisor and the signed thermal denominator $Z_1$.
We allow arbitrary moving masses in this interval.

For $I_{k,l,h}(\Phi)$ of forest distributions §1 keep the ordered
$k$ Wilson equations $D_W(m)\lambda$, $l$ ordinary gluinos
$\lambda$ and $h$ spatial cylinders, with factors $a^{3/2}$,
$a^{5/2}$ and $a^4$, respectively. Use the same equation–equation
subtraction, the same fixed-radius spatial link polynomial
covectors, and the smooth joint compactly supported test
$\Phi$ in $[-R,R]^{4(k+l+h)}$. We allow two extensions.

* Closed spatial axis-parallel polygons may have arbitrary fixed
  real vertex offsets. On each axis round equal offsets identically
  to nearest mesh positions relative to the anchor, fixing one
  tie rule. Keep the bounded gauge-invariant Borel test of their
  ordered products fixed.
* Each polynomial covector can also be multiplied by such a bounded
  invariant cylinder at its own anchor. Use finite sums by linearity.
  Count the cylinder on a field as part of that field, with no
  additional factor of $a^4$.

At any one anchor subdivide all polygons there at the finitely
many coordinate levels of their vertices on each axis. Each
distinct positive edge is assigned independent probability Haar,
using the inverse on a reverse traversal. Write $\mathcal H_i$
for this average for standalone cylinder $i$. As in forest
distributions, $c_{ij'}$ pairs the **polynomial** covectors
of equation $i$ and ordinary row $j'$ with $C^{-1}$ in that order.
Write $\overline c_{ij'}$ for its mean on site gauge transforms
of the identity links. Write $\mathcal H_{ij'}$ for the Haar
average of the **product** of the two attached cylinders on
their common subdivision at the identified anchor, using one
for an absent factor. The Haar averages are unchanged by any
further subdivision. This follows by multiplying independent
Haar variables on the disjoint pieces of each old edge. In
particular retracings and coincidences within a contact are kept.

For $j\to\infty$ take any $r=r(j)$ such that $a\beta\to0$
and the centered box contains the support and paths with a
fixed positive margin and $L\ge4R+4$. This includes the
**original $r=j$** simultaneous limit, all polynomial volume
growth in $1/a$, and fixed sufficiently large $L$ followed by
$L\to\infty$. For $k=l$ let $\Phi_\pi$ set ordinary anchor
$\pi(i)$ equal to equation anchor $i$. We prove
$$
 \boxed{\displaystyle
 \lim I_{k,l,h}(\Phi)=
 \begin{cases}
 (-1)^{k(k-1)/2}
 \left(\prod_{i=1}^h\mathcal H_i\right)
 \displaystyle\sum_{\substack{\pi\in S_k\\\mathrm{permutations}}}
 \operatorname{sgn}(\pi)
 \left(\prod_{i=1}^k\overline c_{i\pi(i)}\mathcal H_{i\pi(i)}\right)
                \int\Phi_\pi,&k=l,\\[1mm]
 0,&k\ne l .
 \end{cases}}                                                        \tag{1}
$$
The integral uses physical four-volume in every remaining variable.
In particular bare ordered mixed contacts are $+C^{-1}$.

For a test seminorm use $\|\nabla\Phi\|_\infty$ plus the maximum
over all partial one-to-one equation–ordinary identifications
(including none) and subsets of the surviving anchors of the
sup norm of the restricted test after applying $(1-\Delta_{\mathbf x})^2$
once in each selected spatial argument. Here $\Delta_{\mathbf x}$
is the sum of the three second derivatives in physical space.
Call this $\mathcal S(\Phi)$. Each diagonal derivative is taken
**after** restriction, so it differentiates both original
variables of the pair. By the chain rule this is a continuous
smooth-test seminorm at fixed support. The error in (1) is at most
$$
 \boxed{\displaystyle
 C_R\mathcal S(\Phi)
 \left(a+\beta^{-1/2}+(\beta/N)^{1/4}+e^{-c/(a\beta)}\right).}        \tag{2}
$$
Constants may depend on $J$, the fixed orders, paths, polynomial
data, and sup bounds of all cylinder tests. The estimate before
passing to the limit is uniform for large $j$ and all such boxes.
If no cylinders occur, drop the last two terms and the hypothesis
$a\beta\to0$.

## 2. A spatially averaged cylinder at one end of a trace

Use the positive spatial transfer $T'$ and probability
$\rho'=(T')^N/Z_1$ on the Gauss space. Write $\rho$ for its
one-slice gauge marginal. Let $F$ be a standalone or paired
cylinder, and $\mathcal H$ its indicated Haar average. Let $F_x$
be its translate to spatial site $x$. For $|f(x)|\le a^3$
on $ax\in[-R,R]^3$, zero otherwise, put
$$
 M=\sum_{\substack{x\\\mathrm{spatial\ sites}}}
                  f(x)(F_x-\mathcal H).
$$
This gauge-invariant multiplication commutes with the Gauss
projection. We have
$$
 \begin{aligned}
 \|M\|&\le C_R,\\
 \|(\rho')^{1/2}M\|_2^2
    &=\mathbb E_\rho|M|^2
      \le C_R\left(a^2+\sqrt{\beta/N}+e^{-c/(a\beta)}\right).
 \end{aligned}                                                       \tag{3}
$$
Subscript $2$ on an operator denotes the Hilbert–Schmidt norm.
For equal lengths on the old grids use disjoint transports (5),
$\|f\|_2^2\le C_R a^3$, $\|f\|_1\le C_R$, $b\le C/a$,
$b\ge c_0/a$ in counting norms and length units.

For general offsets, within each combined list the rounding
eventually preserves all strict coordinate orders as well as
equalities. Each nonempty distinct edge then has length between
$b$ and $B$, the minimum and maximum lengths,
$c_0/a\le b\le B\le C/a$. The empty list has zero centered
reading. For the finite lists the same proof works directly.
Use $2B$ in place of $2b$ in the displacement count, and retain
$b$ in the negative exponent of disjoint transports (2), since
the absorption there holds for each length separately. The
truncation fraction in (3) of that proof now has its first term
multiplied by $B/b$, a fixed upper bound being sufficient.
For two nonintersecting lists at different anchors there is no
need to subdivide at the other list's coordinates. Their bonds
are disjoint as originally listed. For shared bonds the absolute
summation still costs $C_R B a^3$. This proves (3).

## 3. Ordered rows and ties

Use the exact identity with the original left tags
$$
 e^{\xi^T D_W C^{-1}\xi/2} Z(\eta,\xi;U)
               =e^{-\xi^T C^{-1}\eta} Z(\eta;U)
$$
of [equation distributions (3)–(6)](wilson_equation_distributions_dec07.md).
Apply it at fixed links, so that the polynomial covectors and
their additional gauge factors are scalar coefficients for the
Grassmann integration. For $k>l$ the result vanishes. For
$k\le l$ use all injections $i\mapsto j_i$ of equations into
ordinary labels. Retain the sign of moving $j_1,\ldots,j_k$
to the front in that order, keeping the rest ordered, times
$(-1)^{k(k-1)/2}$. Each contact identifies a site and contributes
$a^4 c_{ij_i}$ times its attached product. The remaining $p=l-k$
ordinary rows use the full complementary minor, including at
singular links. Odd $p$ vanishes.

At fixed remaining times Fourier expand the restricted test
in **all** surviving spatial variables on a cube of side
$2R+4$, extending by zero and then periodically. Restrict the
lattice sums back to $[-R,R]^3$. The sum of absolute coefficients
is at most
$$
 \mathcal S(\Phi)
 \left(\sum_{\substack{\nu\in\mathbb Z^3\\\mathrm{Fourier\ modes}}}
 \left(1+\frac{4\pi^2|\nu|^2}{(2R+4)^2}\right)^{-2}
 \right)^{k+p+h},
$$
by integration by parts. For each Fourier term use the separate
spatial phases, giving the weights of (3) for scalar anchors
after reserving one $a$ for their time sum.

For each remaining ordinary label likewise reserve $a$ and
use $a^{3/2}$ in its spatial sum. Its one-particle counting
norm is bounded uniformly at every spatial link configuration,
since $a^3(2R/a+2)^3\le(2R+2)^3$ for $a\le1$. The bounded
cylinders preserve this estimate. At coincident times use
one coherent insertion with the original order and signs,
as in [joint odd blocks §1](wilson_joint_odd_blocks_dec14.md)
and forest distributions §2. Its norm is bounded by the product
of the one-particle bounds with a fixed factor per row since
$B_m\ge(1+m)1$. Scalar factors use their sup norm. Thus the
absolute contribution of tuples with any time tie among the
$k+p+h$ anchors is at most $C_R a\mathcal S(\Phi)$ by
Schatten Hölder on the thermal powers and the missing free
time sum. This retains the prescribed coincident insertion
before estimating it. A paired anchor already counts as one
independent variable.

## 4. Use the unoccupied part of the time circle only once

For distinct times perform independent site rotations at each
occupied slice, transforming all incident temporal links as
well. The attached cylinders are invariant. By forest distributions
(3)–(4), each unpaired normalized spatial row $M$ now satisfies
$$
            \|M\|\le C_R,\qquad
            \|(\rho')^{1/2}M\|_2\le C_R\beta^{-1/2}.                 \tag{4}
$$
In detail the averaged polynomial covector vanishes on identity
links by the absence of an invariant adjoint vector. The local
tree estimate gives its norm bounded by a fixed sum of face
chords $\sqrt{2E_f}$. The expected square of each chord is
at most $C/\beta$ by [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md).
The squared operator norm in the fiber is bounded by the
$a^3$-weighted sum of the squared covectors times a fixed
constant, also for its adjoint. This proves (4). The same
bound holds for the spatial scalar error on replacing the
averaged $c_{ij_i}$ by $\overline c_{ij_i}$ while keeping both
cylinders, using the triangle inequality in the slice square
norm. No factorization in the slice probability is used.

Consequently each **scalar** anchor is a constant times identity
plus an operator of bounded norm with left square norm at most
$$
            C_R\left(\beta^{-1/2}+a+(\beta/N)^{1/4}
                                 +e^{-c/(a\beta)}\right)             \tag{5}
$$
by (3)–(4), decreasing $c$ if needed. Its constant is the sum
of its spatial weights times $\mathcal H_i$ or
$\overline c_{ij_i}\mathcal H_{ij_i}$. For a scalar without
a cylinder only the first term in (5) is needed. An unpaired
row has constant zero.

Choose the cyclic order starting just after the gap outside
the time support, with the original continuation and order
signs. This gap has length at least $N-2R/a\ge N/2$.
Subtract the product of the constants in this order by
telescoping from the start. In each term all preceding
insertions are identities times scalars. Their thermal
powers combine with the outside gap. If the first remaining
difference is $M$ and the combined gap is $d$, write
$$
          (\rho')^{d/N} M
              =(\rho')^{d/N-1/2}\big((\rho')^{1/2}M\big).
$$
Use exponent two on the parenthesis and reciprocal exponents
on all other density powers, with exponent infinity on bounded
operators and zero powers. The reciprocal sum is
$1/2+(d/N-1/2)+(N-d)/N=1$. Every term is bounded by (5)
times a fixed constant, regardless of how close the later
insertions are. When the first ordinary surplus is reached
its zero constant terminates the expansion. The original
signs therefore have no effect on the surviving scalar
product except for the injection signs.

Sum the absolute Fourier coefficients and the remaining time
weights $a$ over at most $2R/a+2$ positions per variable.
Restore time ties in the scalar quadrature at cost $C_R a$
times the test sup norm. The cell quadrature error for
$\Phi_\pi$ is bounded by $C_R a\|\nabla\Phi\|_\infty$.
This proves (1)–(2). For no surviving anchors the identity
holds directly. At $r=j$ specifically,
$$
              N=36\cdot 3^{2j},\qquad
              a\beta=\frac{4(\log36+2j\log3)}{36\cdot3^j}
                      \longrightarrow0 .
$$

The cylinder variance is used after spatial testing. There
is no claim of pointwise independence of extended loops on
nearby time slices. Temporal paths, engineering powers of
curvature and general renormalized composite rows require
additional estimates. The limiting mixed contacts and Haar
averages here give no separated interaction witness.

[Exact checks](check_wilson_joint_volume_dec20.py) address
mesh ordering, common-edge contacts, the exterior gap,
time ties and the ordered thermal calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
