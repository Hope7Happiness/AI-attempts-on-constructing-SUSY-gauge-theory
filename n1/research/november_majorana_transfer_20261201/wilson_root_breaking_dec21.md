# A Wilson breaking with arbitrary numbers of transported ordinary and equation rows

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana E07, C14
at C18 and D02. Operator Li Botao. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **035f63a16d01120ddf89b6474b41fbacd49fc285**.

## 1. Physical reading

Use [the signed physical product §§1–2](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**. Take one full
$B$, followed by $k$ equations and $l$ ordinary rows, at every
mass $|m|\le1/2592$, with the original joint equation subtraction.
Keep the negative Majorana exponent, charge divisor, periodic
gauge and spatial spin, antiperiodic time and $Z_1$.
Keep $a=(36\cdot3^j)^{-1}$, $N=3^s/a$, $\beta=4\log N=4/g^2$,
a fixed compact support with a margin, and both orders of limits
specified there. The site factors are $a^{-1/2}/g$ for $B$,
$a^{3/2}$ for each equation and $a^{5/2}$ for each ordinary row.

On each time slice select a deterministic map taking a spatial
site $y$ to a spatial root on that slice. At $y$ use the same
adjoint transport from $y$ to that root for **every** equation
and ordinary field, followed by bounded deterministic spin-color
covectors. The paths are spatial and may have arbitrary length,
turns, shared bonds and windings. The covectors can depend on
their own sites. In addition allow scalar gauge-invariant
multipliers on individual slices, with product of norm bounds
at most one, fixed independently of the field positions.
Their own fixed list of gauge anchors and $a^4$ sums is also
allowed. Gauge-invariant scalar factors on the row slice can
multiply individual rows if common contact factors are retained
at their identified sites. For fields with the same root
the three color labels may for example be contracted with
the original alternating tensor by a fixed finite sum.

Write $M$ for the maximum number of sampled sites in one
root preimage, at least one, so $M\le C_R a^{-3}$ on a
support box of radius $R$. Use a smooth joint test $\Phi$.
For $\mathcal S(\Phi)$ take the maximum of the suprema after
applying $(1-\Delta_{\mathbf y})^2$ in any subset of the original
spatial arguments, including the empty subset, where $\Delta$
is the three-dimensional Laplacian. All constants below can
depend on the fixed data, orders and $R$, uniformly in $m,N$.

In contact (3) of the signed product let $q$ count equations
assigned to slots of $B$ and put $p=l-k+q$ for the number of
unpaired ordinary labels. Sum the corresponding terms into
$\mathcal B_q(\Phi)$. Terms with $k+l$ even or $k>l+3$ vanish.
For odd $k+l$ the following are upper bounds on the norms,
up to $C\mathcal S(\Phi)$. An impossible assignment is omitted.

| $q$ | $p$ | Bound |
|---|---|---|
| 0 | 1 | $0$ |
| 0 | odd, at least 3 | $a^{p/2-1} M/g$ |
| 1 | 0 | $0$ |
| 1 | even, at least 2 | $a^{p/2+1} M/g$ |
| 2 | 1 | $g a$ |
| 2 | odd, at least 3 | $g a^{(p+1)/2}\sqrt M$ |
| 3 | even, including 0 | $g a^{p/2}$ |

In particular
$$
        |\mathcal B(\Phi)|\le
              C\mathcal S(\Phi)\left(g+a^{1/2} M/g\right).           \tag{1}
$$
All orders here refer to fixed $k,l$. No Taylor terms have
been removed. All bare rows have $M=1$ and the estimate tends
to zero there. It also tends to zero for $M=o(g a^{-1/2})$.
For $k>l$ only $q=2,3$ or the zero $q=1,p=0$ can occur,
so the table gives decay for **arbitrary** $M$. The table
controls the original signed integral after spatial smearing.

## 2. Rotations and sums on one slice

Each of the $k-q$ ordinary contacts identifies its two sites
and removes both transports because they are the same orthogonal
matrix commuting with spin. Each costs $O(1)$ with its shared
sum. Any scalar factor at the contact is invariant. After
fixing these anchors, the $q$ selected equation positions
are at the defect site or its nearest neighbors.
An assignment in the determinant can be kept in covariant
form by first matching the equation to a specified field
**slot**, then summing the internal color coordinates of the
breaking. The Wilson force, ordered shifts and differentiated
hops are equivariant, and $B$ has no open color. Equivalently
take the coefficient multilinear in the selected replacements
of the slots in this invariant tensor. Thus the only external
colors are those of the $q$ equations and $p$ ordinary labels
at their roots. A Haar rotation at any one spacetime root
with exactly one label annihilates the reading, since the
adjoint has no invariant vector. This uses independent site
rotations of the full thermal integral. No assumption on
the sign of its fine density is needed.

To sum positions first fix the times. Expand the original
test in spatial Fourier modes after zero extension and
periodization on side $2R+4$ in each argument. Its absolute
coefficient sum is at most a constant times $\mathcal S(\Phi)$
since
$$
 \sum_{\substack{n\in\mathbb Z^3\\{\rm spatial\ Fourier\ modes}}}
       (1+4\pi^2|n|^2/(2R+4)^2)^{-2}<\infty .
$$
Restrict each sampled position to the support box. Subsequent
identifications, including neighbor offsets, preserve the
product form and modulus bound of each Fourier term. Signs
from chronological order depend only on the times, with
the order at ties retained.

At one time use the substitution and single compression
[joint odd blocks (3)–(5)](wilson_joint_odd_blocks_dec14.md)
at **9876df4961a507eebdad50d4691c632cf7ab93f6**.
A row summed over $m_z$ sampled sites belonging to root $z$
has substituted norm at most $C\sqrt{m_z}$ by the canonical
anticommutation relations, pointwise in the spatial links.
Thus $d$ labels with one free common root give a bound
$$
              C\sum_{z\ {\rm roots}}m_z^{d/2}
                   \le C a^{-3} M^{d/2-1},\qquad d\ge2.            \tag{2}
$$
For $d$ labels at a root already fixed by a defect partner
the bound is $C M^{d/2}$. These estimates allow products with
all other fixed rows on this slice before vacuum compression.
For a specified equality pattern of roots, sum over unequal
roots by ordinary triangle inequalities or exclude fixed
others when summing one group.

For one free group of odd size $d\ge3$ we can replace (2) by
$$
                         C a^{-3/2} M^{(d-1)/2}.                    \tag{3}
$$
In fact for a root $z$ let $O_z$ be the substituted ordered
product of its $d$ summed rows. In the anticommutator with
$O_w^\dagger$ the uncontracted terms cancel by oddness.
Move one list through the other one pair at a time and keep
all remaining products in order. Each cross anticommutator
has norm bounded by
$$
           C\sum_{\substack{y\mapsto z,\ y'\mapsto w\\{\rm sampled\ sites}}}
                       e^{-c\,{\rm dist}(y,y')}
$$
by the inverse spatial Gram bound of joint odd blocks §3.
Here $\mathrm{dist}$ is periodic spatial graph distance.
The other $2d-2$ summed rows cost at most $C M^{d-1}$.
Sum over $z,w$ in any subset of roots. The exponential double
sum costs $C a^{-3}$ by the bounded torus row sum. Positivity
of the anticommutator of the sum with its adjoint proves (3).
The exterior substitution permits bringing these slots
together with their order sign even when other slots are at
this same time. The bounds pass to the signed expectation
by (1) of the signed product. In applying it the finite
set of temporal representation entries from $B$ is expanded
at its fixed anchor, independently of the positions being
summed in (2)–(3).


## 3. Counting the remaining times

Let $f$ count the groups of ordinary labels whose spacetime
root was not pinned by one of the $q$ partners. Each such group
has at least two members and at most $C a^{-1}$ possible times.
Fix the time of the breaking first. At any fixed admissible
choice of times the estimates in §2 are uniform in the Fourier
coefficients after summation. Thus the factor from each free
group of size $d$ is $C a^{-4}M^{d/2-1}$ by (2), or
$C a^{-5/2} M^{(d-1)/2}$ if selected for (3). The pinned groups
cost $C M^{d/2}$, where $d$ counts ordinary labels alone.
The breaking with its own sum costs $C a^{-9/2}/g$, with
an additional $g^2$ for its cubic. These are precisely the
costs of [the signed product §3](wilson_critical_products_dec21.md).
Each assigned equation gives $a^{3/2}$, each unpaired
ordinary label $a^{5/2}$.

For $q=0$ the odd $p$ forces at least one odd group. For $p=1$
the answer is zero. For $p\ge3$ use (3) on one odd group, last
in the root sum. All other groups are then fixed while that sum
is taken and can subsequently be estimated by (2). The result
before summing over the finitely many partitions is bounded by
$$
 \frac{C\mathcal S(\Phi)}g
 a^{-9/2+5p/2-4f+3/2}M^{p/2-f+1/2}
 \le \frac{C'\mathcal S(\Phi)}g a^{p/2-1}M .
$$
Indeed $f\le(p-1)/2$, and each decrease of one in $f$
introduces $a^4 M\le C_R a$.

For $q\ge1$ use (2) throughout. The result is bounded by
$$
 C\mathcal S(\Phi)\,g^{2\mathbf1_{q\ge2}-1}
          a^{-9/2+3q/2+5p/2-4f}M^{p/2-f}.                           \tag{4}
$$
For $q=1$ a group is required at the single pinned root, so
$p=0$ gives zero and otherwise $f\le p/2-1$ by parity.
For $q=2$ one has $f\le(p-1)/2$, for $q=3$ one has
$f\le p/2$. These give the table except for $q=2,p=1$.

## 4. Two partners and one remaining ordinary field

The three external colors must be at a common spacetime root.
Write $x$ for the breaking site and $z=x+\sigma\hat\mu$ for
its neighbor, with $\sigma=\pm1$. The two orders of the link
derivative in (19) of [the Ward calculation](../stage30_20261124/wilson/ward/current_and_ward.md)
give equal quadratic forms after reordering, since $C(XD_W)$
is skew. One can do this before (3) of the signed product.
The ordered cubic therefore has two slots at $x$, one at $z$.
For $P_{\mu,\pm}=(1\pm\gamma_\mu)/2$ the block from $z$ to $x$
in the differentiated $D_W$ is
$$
             -\sigma\,\operatorname{ad}(T_i)
                        P_{\mu,-\sigma} T_\mu^\sigma .              \tag{5}
$$
Here $i$ labels the generator at $x$, $T_\mu^{-1}=T_\mu^\dagger$
and $T_\mu$ includes the spin seam. For the incoming bond use
$X\operatorname{Ad}(U)^{-1}=-\operatorname{Ad}(U)^{-1}
\operatorname{ad}(T_j)$, followed by the incoming rotation of
the derivative generator to $x$. This gives the plus sign in
(5) for $\sigma=-1$. The prefactor of this ordered cubic is
$g^2/2$, including the two orders.

For a temporal bond both partners must be at $x$. Any choice
including $z$ leaves a singleton time among the three external
colors. Thus only the last slot in (5) remains. Write
$D_{\rm spatial}$ for $m+4$ minus the three pairs of spatial
projected hops of (2) of the Ward calculation. At $x$ use
$$
 P_{0,-\sigma}T_0^\sigma\lambda
       =P_{0,-\sigma}(D_{\rm spatial}\lambda-D_W\lambda).            \tag{6}
$$
This follows by multiplying the two temporal terms by the
orthogonal projectors. If $h\lambda$ is the remaining ordinary
row, (13) of that calculation in the original order gives
$$
 I((P_{0,-\sigma}T_0^\sigma\lambda)_x,h\lambda)
 = I((P_{0,-\sigma}D_{\rm spatial}\lambda)_x,h\lambda)
             -(P_{0,-\sigma} C^{-1}h^T)_x I(\emptyset).             \tag{7}
$$
The signs of the partner determinant are still outside both
terms. In particular the second term subtracts the contact
at the site $x$. The coefficient $h$ can depend on all the
spatial links of its slice. The identity uses the undivided
integral at fixed links, also at zero vacuum Pfaffian.

Now fix the common time and a spatial Fourier mode as in §2.
For fixed partner choices and offsets the remaining row of a
spatial bond or of the first term in (7) is a bounded linear
stencil within one step of $x$. Its coefficients and the forced
partner transports are functions of the same spatial links.
For each root $w$ let $n_w$ count allowed $x$ at which both
partners have root $w$, and $m_w$ count allowed ordinary sites
with that root. The sets counted by $n_w$ are disjoint over $w$.
The norm of the substituted sum of stencils is at most
$C\sqrt{n_w}$, since each shifted site occurs with bounded
multiplicity. The ordinary sum costs $C\sqrt{m_w}$. These
bounds hold before their common compression. Hence their
spatial cost is at most
$$
 C\sum_{w\ {\rm roots}}\sqrt{n_w m_w}
 \le C\left(\sum_{w\ {\rm roots}}n_w\right)^{1/2}
      \left(\sum_{w\ {\rm roots}}m_w\right)^{1/2}
 \le C' a^{-3}.
$$
The site contact in (7) has the same bound by counting $x$.
There is just one time sum. The resulting physical cost is
$$
                 C\mathcal S(\Phi)\,g\,a^{-1/2+3+5/2-4}
                    = C\mathcal S(\Phi)\,g\,a .
$$
This finishes the table. For $q=2,p\ge3$, use
$\sqrt M\le C_R a^{-3/2}$ in (1). The estimate does not
assume a solution of a critical Ward tuning condition.
It allows large preimages for equation surplus. For general
$k\le l$ it leaves a loss when the root collects a macroscopic
spatial region.

[Finite checks](check_wilson_root_breaking_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
