# Physical Wilson equation and ordinary rows with spatial gauge cylinders

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.
Continued on main **8c02cde62997d0fd06d35b9dffd71227f2a44377**.
D02–D04 and D10. Use [reflected products (1)–(8)](wilson_forest_reflected_dec19.md)
at **7fa83dcc0381dd13faf117398264a18f22726c4d** and the
[Wilson equation prescription (3)–(6)](wilson_equation_distributions_dec07.md),
blob **3e30c28545f76b2563ca8681e35fe39fafca7275**.

## 1. The tests

Write $a=(36\cdot3^j)^{-1}$ for the physical spacing,
$L=3^r$ for the side of the centered thermal box and $N=L/a$,
$j,r$ nonnegative integers. Take $\beta=4\log N$, $g^2=4/\beta$
and **arbitrary** real $m\in J\Subset(-1,\infty)$, including
any moving sequence in the Wilson mass cap. The temporal spin
is antiperiodic, spatial spin and gauge links periodic. Retain
the complete negative Majorana exponent, charge divisor and
physical thermal denominator. We use the following physical
orders of limits:

* $j\to\infty$ at each fixed sufficiently large $L$, then
  $r\to\infty$.
* Also, $j,r\to\infty$ together with $L/\log N\to0$.
  This includes $r=\lfloor(\log_3 j)/2\rfloor$ for $j\ge1$.
  The simultaneous prescription $r=j$ of equation distributions
  (7) is outside this second statement.

Use the following ordered list with each anchor summed over
the spacetime sites and with smooth joint test $\Phi$ of all
physical anchors, supported in $[-R,R]^{4(k+l+h)}$. Take the
box large enough to contain this support and the specified
paths with a fixed positive margin.

1. Take $k$ equations $D_W(m)\lambda$ with factor $a^{3/2}$
   each, then $l$ ordinary gluinos $\lambda$ with factor
   $a^{5/2}$ each. Use the contact subtraction in (4) of
   equation distributions, including the exact equation–equation
   polynomial **before** insertion. Each row is evaluated at
   its anchor. Its spin and color covector is any fixed
   complex polynomial in the spatial links and their conjugates
   in a fixed lattice radius on that anchor's time slice,
   translated with the anchor. This includes all constant
   coordinate rows and invariant contractions with unscaled
   spatial clovers. Degrees and coefficients are fixed.
2. Take $h$ bounded gauge cylinders, each with factor $a^4$.
   Each cylinder is a bounded Borel function of finitely many
   closed spatial polygon products at its anchor, invariant
   under site gauge changes. Use axis-parallel polygons with
   physical vertex offsets on $(36\cdot3^s)^{-1}\mathbb Z^3$
   for a fixed $s$ and $j\ge s$. A specified joint function
   at one anchor counts as one cylinder. Intersections, inverse
   steps and repetitions within the cylinder are allowed.
   Write $\mathcal H_i$ for the integral of cylinder $i$ with
   one independent probability Haar matrix for each distinct
   positive spatial edge of that physical grid. Inverse steps
   use its inverse. Further subdivision preserves this integral
   since the product of independent probability Haar matrices
   is Haar and different old edges use disjoint sets.

No $a^{-2}$ physical curvature factor or $1/g$ is attached
to a row polynomial. The powers above are the original single
gluino and equation powers. Denote the ordered, subtracted,
integrated physical reading by $I_{k,l,h}(\Phi)$.

For equation $i$ and ordinary row $j'$ at the same site
contract their **two covectors** with $C^{-1}$, in that order.
Call the scalar polynomial $c_{ij'}$. For a polynomial on
spatial links write $\overline c$ here for the mean of $c$
on gauge transforms of the identity links, integrating the
site rotations independently with normalized Haar. This
notation is an average, without complex conjugation. It equals
$c(1)$ for an invariant polynomial. For each permutation $\pi$
of the $k$ ordinary labels when $k=l$, write $\Phi_\pi$ for
the diagonal restriction setting ordinary anchor $\pi(i)$
equal to equation anchor $i$. For either limit above we prove
$$
 \boxed{\displaystyle
 \lim I_{k,l,h}(\Phi)=
 \begin{cases}
 (-1)^{k(k-1)/2}
 \displaystyle\left(\prod_{i=1}^h\mathcal H_i\right)
 \sum_{\substack{\pi\in S_k\\\mathrm{permutations}}}
   \operatorname{sgn}(\pi)
    \left(\prod_{i=1}^k\overline c_{i\pi(i)}\right)
       \int\Phi_\pi ,& k=l,\\[1mm]
 0,& k\ne l .
 \end{cases}}                                                       \tag{1}
$$
The integral uses ordinary four-dimensional volume in each
of the $k+h$ remaining variables. For the fixed-box limit the
test has the stated compact interior support. In particular
the two-row ordered contact on bare coordinates is $+C^{-1}$.
The proof supplies uniform distribution bounds for every
ordinary surplus and for the actual moving signed mass.

## 2. Reduction on the signed law

In the original left-tag notation use
$$
 e^{\xi^T D_W C^{-1}\xi/2} Z(\eta,\xi;U)
                =e^{-\xi^T C^{-1}\eta} Z(\eta;U).
$$
The equality is polynomial through all zeros before gauge
integration. For $k>l$ the coefficient vanishes. Otherwise
sum over injections $i\mapsto j_i$ of the equations into the
ordinary list. Move $j_1,\ldots,j_k$ to the front of that
list, retaining the remaining $p=l-k$ labels in order.
Multiply the permutation sign by $(-1)^{k(k-1)/2}$ from
interlacing the paired slots. This is the ordered-word sign:
each adjacent equation–ordinary pair has positive contact.
There are at most $l!/(l-k)!$ assignments. In each term
each pair identifies the sites, gives $c_{ij_i}$ and costs
$a^{3/2+5/2}=a^4$. The unpaired slots retain their **full**
ordinary complementary minor at those links. Pair scalars
and cylinders have no fermion variables. Odd $p$ vanishes.

We give the uniform bounds for one such assignment. Constants
absorb the fixed row data, $J$, orders and support, and the
product of the cylinder sup norms. Count at most $2R/a+2$
fine locations per variable per axis. For an explicit test
seminorm take the largest sup norm after applying
$(1-\Delta_{\mathbf x})^2$ in any subset of the **ordinary**
spatial variables, including the empty subset. Here
$\Delta_{\mathbf x}$ is the ordinary sum of second derivatives
in those three physical coordinates. Call this seminorm
$\mathcal S_R(\Phi)$.

Fix the paired and gauge anchors, and all remaining times.
Periodize in the $p$ independent ordinary spatial variables
on a cube of side $2R+4$ after extending by zero. The sum of
absolute Fourier coefficients is at most
$$
 \mathcal S_R(\Phi)
 \left(\sum_{\substack{\nu\in\mathbb Z^3\\\mathrm{Fourier\ modes}}}
    \left(1+\frac{4\pi^2|\nu|^2}{(2R+4)^2}\right)^{-2}\right)^p .
$$
This follows by integration by parts with normalized Fourier
coefficients, since the three-dimensional series converges.
Restrict each sampled coordinate back to $[-R,R]^3$.
Each Fourier term now uses one row per unpaired label with
spatial counting norm at most $C_R a^{-3/2}$ at every link
array. The multiplier includes its phase and its row polynomial.

By [joint odd blocks §1](wilson_joint_odd_blocks_dec14.md),
blob **cc6dac600abbedcea6c5fbd9a239033720b0cbf2**, or spatial
source §§1–2, a joint slice insertion of these $p_t$ rows has
relative operator norm at most $(C_R a^{-3/2})^{p_t}$.
Indeed expand each row into an annihilation and a creation
part and move the lists into the prescribed order as Grassmann
variables with their signs. Each resulting ordered product of
linear canonical operators has norm bounded by the product of
one-particle norms times $(1+m)^{-p_t/2}$. The coefficient
functions depend only on the slice gauge array. The estimate
holds before Gauss compression, also for dependent or coincident
rows. For odd groups the coherent trace uses the cyclic ordering
sign and the original spin seam, both of modulus one. Gauge
scalars, including several at one time, cost their sup norms.
There is one Gauss restriction between distinct occupied times.
Schatten Hölder on all thermal powers now gives
$$
 \begin{aligned}
 |I_{k,l,h}(\Phi)|&\le C_R\mathcal S_R(\Phi),\\
 a^{5/2} a^{-3/2}(2R/a+2)&\le 2R+2 .
 \end{aligned}                                                       \tag{2}
$$
There are $p$ factors of the second kind, and each of the
$k+h$ four-dimensional sums costs at most $(2R+2)^4$.
In particular identifying **two times** among the remaining
$k+h+p$ independent anchors costs an additional $C_R a$ by
counting. This bound has no time-separation assumption and
holds also at $r=j$.

## 3. Gauge averaging at an isolated time

Discard the time equalities just estimated, at cost
$C_R a\mathcal S_R(\Phi)$. At each remaining time the
scalar weight $c$ can be averaged under independent site
gauge rotations. An unpaired row may likewise be averaged
with the adjoint rotation acting on its field slot.
This is an exact change of variables in the full signed
integral. In particular the rotations also change incident
temporal links, which remain integrated, and have determinant
one on all twelve Grassmann coordinates at a site. Equivalently
both sides of the relative multiplication are projected
onto Gauss invariants. Different times have independent
gauge rotations. No independence of the gauge histories
has been used.

The averaged scalar is invariant. The averaged row covector
transforms contragrediently to the gluino at the anchor.
In a fixed spatial cube enclosing its support the latter
covector is zero when all links are identity: it would
otherwise be fixed by every constant adjoint rotation,
and the triplet has no such vector. For a scalar the value
there is $\overline c$. At arbitrary links the norm of the
averaged row or the absolute scalar difference from
$\overline c$ is bounded by
$$
                   C\sum_{\substack{f\\\mathrm{cube\ faces}}}
                               \sqrt{2E_f},\qquad
        E_f=1-\tfrac12\operatorname{tr}_{\mathbf2}U_f .             \tag{3}
$$
To see this choose a vertex gauge eliminating the increasing
coordinate tree. Each other bond then reads a closed tree
path. Commute the single extra step across the at most
fixed number of subsequent coordinate steps to obtain the
tree path to its endpoint. Each interchange costs at most
$\|1-U_f\|=\sqrt{2E_f}$ by unitary multiplication. Telescoping
the fixed polynomials, also after averaging their coefficients,
gives (3). All row norms are preserved under the chosen rotation.

Write $T'$ and $\rho'=(T')^N/Z_1$ as in reflected products.
By [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md),
blob **8440d56b7047d69a404e39a63de49972ff562650**,
$\mathbb E_{\rm slice} e^{c\beta E_f}\le C$ in that spatial
probability, uniformly in the mass. Hence the $L^q$ norm of
(3) is bounded by $C\sqrt{q/\beta}$ for all real $q\ge2$,
by maximizing $x^{q/2} e^{-c\beta x}$ on $x\ge0$.
For a spatially summed row divide its relative operator by
$a^{-3/2}$ as already counted in (2). The resulting pointwise
operator norm is at most a constant times
$$
 \left(a^3\sum_{\substack{\mathbf x\\\mathrm{sampled\ spatial\ sites}}}
           \left|\text{averaged row at }\mathbf x\right|^2
       \right)^{1/2}.
$$
Minkowski at $q/2$ gives the same $C_R\sqrt{q/\beta}$ bound
in $L^q$. The averaged relative operators are gauge equivariant
and preserve the invariant space, as do their adjoints. The
two moduli are bounded by the respective scalar functions in
each gauge fiber.

For such a normalized row or a scalar difference write $M$ for
its relative operator. With subscript $q$ denoting a Schatten norm,
the positive trace inequality of
[two-sided time (6)–(9)](../joint65_20261211/wilson_two_sided_time_dec12_second.md)
gives
$$
 \|M(\rho')^{1/q}\|_q
 \le(\operatorname{Tr}\rho' |M|^q)^{1/q}
 \le C_R\min(1,\sqrt{q/\beta}),\qquad q\ge2.                         \tag{4}
$$
The first inequality is Araki–Lieb–Thirring with exponent $q/2$
on $(\rho')^{1/q}M^\dagger M(\rho')^{1/q}$.
For the last bound keep the pointwise supremum as a second
estimate. No higher power of a noncommuting operator inequality
is taken. In this application the scalar bounds commute with
the moduli.

Choose one unpaired row when $p>0$. For $p=0$, telescope the
paired scalars to $\overline c$ and choose the difference
in each term. At that time take the shorter of $N/2$ and
the gap to the next occupied time on the right in the trace,
denoting it by $d$. Use $q=N/d$ in (4), leaving every
remaining density power nonnegative. Hölder gives the extra
factor $C_R\sqrt{N/(\beta d)}$ on the estimate of (2).
When there is just one time take $d=N/2$. Otherwise
$d^{-1/2}$ is bounded by $(2/N)^{1/2}$ plus the sum of the
inverse square roots of the shorter cyclic distances to the
other times. For one fixed time, at most two positions have
any such integer distance. The $a$-weighted sum over the
at most $2R/a+2$ distinct time positions of another label
is bounded by $C_R\sqrt a$, since
$\sum_{j'=1}^{M_0}1/\sqrt{j'}\le2\sqrt{M_0}$
for the ordered distances without multiplicity. Thus
$$
 \boxed{\displaystyle
 |\text{unpaired contribution or paired replacement error}|
 \le C_R\mathcal S_R(\Phi)
                    \left(a+\min(1,\sqrt{L/\beta})\right).}          \tag{5}
$$
The minimum uses (2) as well. For constant bare covectors an
unpaired row has identically zero site average, and there is
no scalar replacement error. The time equality cost alone
suffices then.

## 4. The spatial gauge cylinders and the limits

Keep $p=0$ after the scalar replacements. For the cylinders
take $b=3^{j-s}$, $n=36\cdot3^{r+s}$ in reflected products.
A cylinder sits on a translate of this grid. Its mean is the
specified $\mathcal H_i$, including the original joints and
repeated edges. A bounded centered complex cylinder is a sum
of at most two Hermitian tests times constants bounded by
twice its original norm. For both limits under consideration
$n=O_s(1+\log N)$ and $b\ge A\beta\log N$ eventually. Therefore
the right side of reflected (1) at $q=0$, $u=1$ is at most
$N^{-1/4}$ for all sufficiently large $N$.

Telescope the cylinders one at a time. For the centered one
let $d$ be the smaller of $N/2$ and both gaps to its neighboring
times, taking $N/2$ alone if only one time is used. Reflected
(8) bounds the cost of its insertion by $C N^{-d/(4N)}$.
With distinct times the exponential at this minimum is
bounded by $N^{-1/8}$ plus the sum over all other times
of that exponential at their cyclic distances. Holding the
tested time fixed, the $a$-weighted sum for each other time
is bounded by
$$
        2a\sum_{\substack{j'\ge1\\\mathrm{time\ distances}}}
                    e^{-j'\log N/(4N)}
             ={2a\over e^{\log N/(4N)}-1}
             \le{8L\over\log N}.
$$
All other sums are over the physical support. After this
replacement the cell quadrature of $\Phi_\pi$ has error
$C_R a\|\nabla\Phi\|_\infty$ as in equation distributions (9).
Consequently the difference from the right side of (1)
in the balanced case is bounded by
$$
   C_R(\mathcal S_R(\Phi)+\|\nabla\Phi\|_\infty)
      \left(a+\sqrt{L/\beta}+N^{-1/8}+{L\over\log N}\right).        \tag{6}
$$
The same constants work across boxes containing the support
and paths. This proves (1), first on the fixed physical box,
then on all compact supports since the resulting integrals
and cylinder means agree once the box is large enough.
The second stated limit follows directly. Bare unpaired
readings vanish also on the original simultaneous sequence
$r=j$ by (5) with the zero site average. That observation
does not extend (6) to the same sequence.

The limit on this family consists of mixed contacts and Haar
averages. It gives no separated interaction witness. A temporal
segment in a Wilson cylinder, an unrestricted transported
four-dimensional mean, and the engineering factors for the
renormalized current all require estimates beyond (2)–(6).
This proof supplies neither a Ward root nor the complete
local hierarchy.

[Exact tests](check_wilson_forest_distributions_dec19.py)
cover the injection signs, singlet projection, time gaps,
contact powers and the two box prescriptions.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
