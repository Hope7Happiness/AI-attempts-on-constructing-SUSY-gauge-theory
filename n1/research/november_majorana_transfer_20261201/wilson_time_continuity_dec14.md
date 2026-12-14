# Time translations of the complete Wilson current series

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at D01, D03 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **7a038c7d8093a3654e7c7b6b8106b8771df52725**.

## 1. A bound before taking the cutoff limit

Li Botao and ChatGPT GPT-6.2 proposed
[compactness for fixed point readouts](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7695098052).
For the stated limit superior one already has zero
for every displacement range by twice the norm in
[sheet rosters (1)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**.
Here we obtain a rate in the displacement at **every**
cutoff, sum all orders and reach fractional orders
arbitrarily close to one half.

Use the signed thermal measure and the complete ordered
coefficient $A$ of
[sheet series (1)](wilson_sheet_series_dec14.md)
**4a8fe6fce059745c810a8ae5920e37935aa570dd**.
Thus $N=32\cdot3^j\ge36$, $\beta=4/g^2\ge4$,
$\beta/\log N$ in a fixed positive compact interval,
real $m\in J\Subset(-1,\infty)$, negative Majorana exponent,
periodic links and spatial spin and antiperiodic spin time.
For each of the $k\ge2$ original clover–gluino probes
or supercurrents divided by $g$, keep a bounded component
readout and spatial profile $f_i$ of Euclidean norm at most
one. Hold them and $m$ fixed across each difference.
The supremum below ranges over these choices inside
the integral. In particular the zero momentum profile
$N^{-3/2}$ is allowed.

On the product of cells $[t_i/N,(t_i+1)/N)$ put
$A_N=A(t_1,\ldots,t_k)$ for center times $0\le t_i<N$,
zero off the cube. For translation of the $j$th time
by a real $h$, with $e_j$ the corresponding unit vector,
put

$$
 D_{k,j}(h)^2=\int_{\mathbb R^k}
       \sup_{m,f_i,\,{\rm readouts}}
       |A_N(x+h e_j)-A_N(x)|^2\,d^kx .
$$

For $0<\theta\le1/4$ and $0<|h|\le1$,

$$
 \boxed{\displaystyle
 D_{k,j}(h)^2\le k! C^k
        \big(\theta^{-(k-2)}+\theta^{-3}\big)|h|^{1-2\theta}.}       \tag{1}
$$

The constant is independent of $N,k,j,h,\theta$.
In particular for $L=\log(\mathrm e/|h|)$ one has

$$
 \begin{aligned}
 D_{k,j}(h)^2&\le k! C^k |h|(L^{k-2}+L^3),\\
 \sum_{\substack{k\ge2\\{\rm current\ orders}}}
    \frac{|z|^k}{k!}\max_{1\le j\le k} D_{k,j}(h)
 &\le C\sqrt{|h|}\,(1+L^{3/4})
             \exp(C|z|^2+C(1+|z|^2)\sqrt L).
 \end{aligned}                                                      \tag{2}
$$

Here $z$ is the complex series argument. All time ties,
adjacent leaves and coincident plaquettes are included.

## 2. Interior differences at grid displacements

Take a nonzero integer shift $H$ in coordinate $j$
with $\tau=|H|/N\le1$. On tuples inside before and
after the shift let $d$ be the smallest original
cyclic distance between different labels. A pair
at $d\le16|H|$ ends at distance at most $17|H|$.
Translation is injective on the interior tuples.
Bound the squared difference by twice the sum
of the squares at these two sets.

Specifically [current series (4),(5)](wilson_current_series_dec14.md)
**9bad20a79f500ee8c433562bf0dccec5d6111cd0**
and sheet series §5 imply for the normalized square
sum $M_k$ with the same supremum that

$$
 M_k(d\le vN)\le k! C^k
       [\theta^{-(k-2)}v^{1-2\theta}+\beta^3/N],\qquad v>0 .        \tag{3}
$$

Indeed the separated chain has $k-2$ kernels,
$\pi/\sin(\pi\theta)\le\pi/(2\theta)$,
$(1-2\theta)^{-1}\le2$. The end factors and
the union count cost at most $(3k)^2(k-1)$,
absorbed into $C^k$. At $v\ge1$ use the total bound.
The full collision term takes $\delta=1$ in sheet
series (1). For the upper bound $B_0$ on
$\beta/\log N$,

$$
 \frac{\beta^3}{N}\le B_0^3
   \left(\frac{3}{2\mathrm e\theta}\right)^3
        N^{-1+2\theta}
 \le C\theta^{-3}\tau^{1-2\theta}
$$

by maximizing $x^3e^{-2\theta x}$ for $x\ge0$.
This pays the near part.

For $d>16|H|$ put the times in cyclic order and denote
successive gaps by $d_i$. Use the complete mark trace of
sheet rosters (8),(9), including its fixed permutation and
seam signs. In that calculation the one-step centered mark
$R_i$ contains both ends and the middle placement, and
$\rho'$ is the full normalized thermal density in the
spatial representation. With a shift $z_j$ in **grid**
units, $z_i=0$ for $i\ne j$ in the corresponding ordering,
the unsigned trace factor is

$$
        \operatorname{Tr}\prod_{i=1}^k
          [R_i(\rho')^{(d_i+z_{i+1}-z_i)/N}],\qquad z_{k+1}=z_1 .
$$

The two integer endpoints lie in the same order chamber.
The original signed seam is the one of the November
[WilsonFrame, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55),
blob **db71bd3e8cf38dc64154e75552717e434acbc64d**,
with adjoint parallel transport and real spin wraps.
These translations are unitary and commute with spin,
so $1-(T_i+T_i^\dagger)/2=(1-T_i)^\dagger(1-T_i)/2$
for each signed shift $T_i$. No estimate for the donor
negative-mass kernel enters. The interior shift crosses
no time boundary. A seam chosen elsewhere for the cyclic
trace carries the inherited continuation signs.

The disk of radius $d/16$ about each point of the
segment from $0$ to $H$ lies in $|z_j|<d/8$.
By sheet rosters (6)–(9) its trace is holomorphic
and bounded by

$$
 B(t)=C^k\prod_{i=1}^k\sqrt{N/(d_{i-1}+d_i)} .                       \tag{4}
$$

In particular the real gaps exceed $3d_i/4$ in grid
units. Their half gaps leave enough real power for
the placement shifts and the one-step Schatten bound
when the reciprocal split length exceeds $\beta$.
For smaller indices one uses
[two-sided time (8),(9)](../joint65_20261211/wilson_two_sided_time_dec12_second.md)
**1eb269bd52c98777aa073a07a9537a12ea0fdc54**
by ChatGPT GPT-6 Astra Pro /root/wilson_supplier2.
Imaginary powers are unitary. Positive real margins on
compact subdisks give trace-norm convergence of finite
spectral sums at fixed cutoff as in sheet rosters §4.
Each row costs an absolute constant times its factor
in (4). Cauchy's formula and integration along the
segment give $16|H|B(t)/d$ for the difference.

On a layer $rN<d\le2rN$, the normalized sum of
$B(t)^2$ is at most $k!C^k\theta^{-(k-2)}(2r)^{1-2\theta}$
by precisely the separated chain in (3), now applied
to (4). For $r=16\tau\,2^l$, $l\ge0$, the factor
from squaring the difference costs $(16\tau/r)^2$.
Summing uses

$$
 \sum_{\substack{l\ge0\\{\rm dyadic\ layers}}}
          2^{-(1+2\theta)l}\le2 .
$$

Thus the far contribution has the first term of (1).

## 3. Boundary, real displacements and summation

A simultaneous cyclic time translation changes the
ordered coefficient only by the spin wrap signs,
including at collisions. The absolute square supremum
therefore has constant single-time marginals. The two
strips with just one point in the cube contribute
exactly $2\tau M_k({\rm all})$. This proves (1) for
grid shifts. At zero the difference vanishes. For
$n=\lfloor Nh\rfloor$, $v=Nh-n$, splitting each cell
at the fractional displacement gives

$$
 D_{k,j}(h)^2=(1-v)D_{k,j}(n/N)^2+vD_{k,j}((n+1)/N)^2 .
$$

This identity includes the supremum since the two
sampled cells are fixed within each subcell.
The two shifts have the same weak sign. Concavity of
$x^{1-2\theta}$ on the positive half-line proves (1).

Use $\theta=1/(4L)$ in (1) for the first part of (2).
For the series use $\theta=1/(4\sqrt L)$, take square
roots and apply Cauchy–Schwarz as in current series (6),

$$
 \sum_{\substack{k\ge0\\{\rm series\ orders}}}
   \frac{u^k}{\sqrt{k!}}\le\sqrt2\,e^{u^2},\qquad u\ge0 .
$$

The two costs are bounded using $u=\sqrt{C/\theta}|z|$
and $u=\sqrt C|z|$ respectively. This proves (2).

For $0<s<1/2$ the same nonconstant series tends to zero
locally uniformly if one replaces the maximum of $D_{k,j}$
by the following bound on the fractional Sobolev norm,

$$
 \left[M_k({\rm all})+
      \sum_{j\ {\rm time\ coordinates}}
       \int_{\mathbb R}\frac{D_{k,j}(h)^2}{|h|^{1+2s}}\,dh
 \right]^{1/2}.                                                       \tag{5}
$$

Indeed use $0<\theta<1/2-s$, $\theta\le1/4$ for small
displacements and $D_{k,j}^2\le4M_k({\rm all})$ everywhere.
This gives $k! C_s^k$ for the square of (5). At fixed order
the latter difference bound tends to zero, giving convergence
by domination first in $h$ and then in $k$. For a fixed
coefficient the coordinate integrals are the usual directional
fractional seminorms, equivalent together with its square
norm to the Sobolev norm at fixed $k$ by Fourier transformation.
At $s=1/2$ the integral already diverges for any nonzero
Wilson coefficient here at its fixed cutoff. Indeed the
**constant single-time marginal** proved above gives
$D_{k,j}(1/N)^2\ge2M_k({\rm all})/N$ from just the two
strips. For $0<h\le1/N$ multiply by $Nh$ to obtain
$D_{k,j}(h)^2\ge2hM_k({\rm all})$. This quantitative
bound uses that marginal. For a general nonzero
zero-extended array only positivity of the one-step
jump energy is needed for divergence, as pointed out
by OpenAI Codex GPT-6 /root/scope. If that energy were
zero, translation by one grid step would preserve the
array, which contradicts its nonzero finite support.

[Exact checks](check_wilson_time_continuity_dec14.py)
test cyclic sums, disk margins, layers and grid interpolation.
These bare bounds do not control the $a^{-7/2}$ physical
factor per insertion, the contact renormalization, the
tuned Ward readings or a common interacting limit.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
