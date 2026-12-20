# Spatial Wilson terminal densities at several times with the thermal divisor

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **01602283ec553cf90ba41e1f79f72ce05f74328b**.

Use [the path estimate (6)](wilson_thermal_path_dec20.md) at
**2bcde819154a86d15390a706eab59620652c1d04** and
[the spatial representation (1)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**. Keep the same
original negative Majorana exponent, charge divisor, $N^4$ torus,
periodic gauge and spatial spin, antiperiodic time,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval,
and real $m\in J\Subset(-1,\infty)$. Write $\langle\,\rangle$
for the original normalized signed integral divided by $Z_1$.

## 1. A gap in time

At any distinct times insert bounded spatial multiplications
and products of original Majorana rows, ordered at each time.
Use a single coherent insertion for everything at the same time.
The ordinary scalar factors have modulus at most one. A row
at that time has Euclidean norm at most one and may depend on
the links of that slice. Include all ordering and seam signs.
Write $p$ for the total number of rows. Select a marked time
with one length-$L$ straight spatial path as in path §1.
Let $a$ be the smaller of the two neighboring cyclic time gaps
in fine units, taking $a=N/2$ for a single marked time. Require
$a\le N/2$, which holds automatically for multiple marked times.

On the selected slice let all row coefficients be independent of
the path bonds. Allow a single scalar test of the unselected
links and $U(P)$, including any other scalar factors on the
slice. Compare it with the same test integrated in its $U(P)$
argument against probability Haar. Write $\Delta$ for the
difference of normalized joint coefficients. Then
$$
 \boxed{\displaystyle
   |\Delta|\le 4 C_J^p\, \delta_L^{a/N},\qquad
   \delta_L=\min\left(1,C\left[\frac{\beta^{31/32}}N
                                             +e^{-cL/\beta}\right]\right).}
                                                                         \tag{1}
$$
No restriction on the dependence at other times enters (1).

In the enlarged Hilbert space of path §2 use $T'=GG^\dagger$.
A slice operator is the product of the scalar and the joint
matrix in spatial representation (1). Between consecutive
insertions separated by $d$ there is $(T')^d$ by cyclically
pairing $W,W^\dagger$ on intervening slices. Every such power
has Schatten $N/d$ norm $Z_1^{d/N}$. Thus one has the trivial
bound $C_J^p$ on every undifferenced coefficient. For any
orthogonal projection $P$ on the full enlarged space and real
$0<a\le N/2$,
$$
 \frac{\|P (T')^a\|_{N/a}}{Z_1^{a/N}}
      =\frac{\|(T')^a P\|_{N/a}}{Z_1^{a/N}}
      \le \big(\operatorname{Tr}\rho_s P\big)^{a/N}.                 \tag{2}
$$
Indeed diagonalize $P(T')^{2a}P$ on the range of $P$.
Apply scalar Jensen at exponent $N/(2a)\ge1$ in each
eigenvector and sum to get the upper bound
$\operatorname{Tr}P(T')^N$ on the norm to power $N/a$.

As in path §5, first subtract a fixed left translate of the
test. The difference operator $H$ has the decomposition
$P H+(1-P)H P$ with $P={\bf1}_{\{|D_X|\ge L/2\}}$.
Use (2) on the neighboring power on the side carrying $P$,
splitting off exactly $a$ of that power. Use Schatten Hölder
on all factors with their original total time $N$ and operator
norm on the remaining insertions. The factor of four is the
two terms and the norm of a difference. Integrate the left
translate and use path (6), bounding the probability by one
for $L<\beta$. This proves (1). For a product of several
path tests on the same slice their common multiplier can
be tested as a whole, replacing one path at a time.

## 2. Simultaneous spatial terminal edges

Take $N=nb$, $b=3^j$, $n\ge2$. From the
[terminal grid](wilson_forest_graph_dec19.md) keep all
$3n^4$ spatial edge products $W_e$ at the $n$ terminal times.
Integrate out every temporal link. Permit at each terminal
time one scalar of modulus at most one and any of the rows
of §1, now all depending only on the unselected spatial
links there. Denote their complete ordered product by
$\mathcal O$. Define the measure of the retained products by
$$
             \int f(W)H_{\mathcal O}(W)\,dW
                        =\langle f(W)\mathcal O\rangle ,
$$
with product Haar $dW$. This is a signed or complex measure.
Solving one fine link per edge gives a continuous density by
dominated convergence at each fixed cutoff, since the
spectators are independent of those links.

For each edge take the doubled spin $k_e$, and for integer
$r\ge0$ define the weighted coefficient sum
$$
 \mathcal A_r =
 \sum_{\substack{k\ne0\\{\rm lists}}}
 \ \sum_{\substack{i,j\\{\rm matrix\ entries}}}
 \prod_{e\ {\rm edges}}(1+k_e)^{1+r}
 \left|\left\langle\mathcal O
      \prod_{e\ {\rm edges}}\overline{D_{k_e}(W_e)_{i_e j_e}}
                                 \right\rangle\right|.
$$
The $D_k$ are unitary irreducibles of dimension $k+1$.
For each fixed $r$ and sufficiently large $N$,
$$
 \boxed{\displaystyle
 \|H_{\mathcal O}-\langle\mathcal O\rangle\|_\infty
 \le\mathcal A_r
 \le 2 C_J^p
       \exp\{C_r n^4\log(2+\beta)\}\,\delta_b^{1/(2n)}.}             \tag{3}
$$
The exponential with $n^4$ can be replaced by
$\exp\{C_r n^3\log(2+\beta)\}$ **per active time**, with
a separate power of the small factor for each such time,
as quantified below.

For a nonzero list let $s$ be the number of times carrying
a nontrivial label. Choose one nontrivial edge at each such
time. Subtracting its Haar mean leaves the same insertion
by irreducibility. Use the proof of (1) at each of these
$s$ times, integrating independent translates. Each of the
two adjacent gaps has length $b$, also when the intervening
terminal slice carries only identity. Reserve $b/2$ on
both sides of each time, with no overlap. For each term
one side bears a high projection and the other is estimated
without it. This costs at most
$$
                         C_J^p(4\delta_b^{1/(2n)})^s .              \tag{4}
$$
For a single active time one may reserve the whole $b$ on
either side, leaving zero unused power if necessary.
Even with neighboring active times one always has the
individual bound $4 C_J^p\delta_b^{1/n}$ by (1).

For the other bound put $d(k)=k\log(1+k/\beta)$ and use
the cutoff $h_N$ of [static forest (1)](wilson_static_forest_dec20.md)
at **e605e17ed70e48b96070dbd8d7f6aad2931402ae**.
In particular $h_N\le\beta$ eventually. For our coefficient
the bound is
$$
              C_J^p\exp\left(-c b
                 \sum_{\substack{e\ {\rm edges}\\ k_e\ge h_N}}
                                                     d(k_e)\right).
                                                                         \tag{5}
$$
To verify the extension to the spectators, keep its spatial
change of variables on high edges only. Each kinetic half
has the neutral projection and the norm bound
[electric (7)](wilson_static_electric_dec20.md).
The fixed exterior factors and the row coefficients do not
change. The matrix of the rows on the enlarged output remains
at real $Y$ with cost $C_J$ per row. For a shift $u_e$ on
each selected fine bond the scalar part of $W$ costs in its
squared modulus relative to real links at most
$$
             \exp\left(C_J\beta\sum_{e\ {\rm bonds}}
                                     u_e^2 e^{4|u_e|}\right).
$$
For arbitrary $u_e$ use the second derivative proof of
spatial representation (5) with $e^{4\max |u_e|}$ on each
face, charging a maximizing incident bond there. On the
remaining real weight the $Y$ integral gives exactly $B$.
This also works for the conjugate half. Real changes preserve
Haar, and the equality continues holomorphically on the
selected variables by the kernel convergence of path §3.
Thus the per-bond upper log cost including the coherent
resolution and dimension expansion is at most
$$
   -ku+2\log(1+k)+C(1+\beta\epsilon_N^2)
                         +C\beta u^2 e^{C u}
$$
for $u\ge0$, with the vanishing $\epsilon_N$ of electric (7).
All other halves are unmarked. Apply the optimization in
static forest §4, $u=\kappa\log(1+k/\beta)$ with fixed small
$\kappa>0$, increasing the constant in $h_N$ if necessary.
There are exactly $b$ shifted bonds per selected edge.
This gives (5), with the original $2N$ half norms cancelling
$Z_1$ and no source summation.

Take geometric means of (5) with the individual bound below
(4), or with (4) itself. For each edge the sum of the
inversion dimension, entry count and derivative weight
including half of (5)'s decay is at most
$$
 \sum_{\substack{k\ge0\\{\rm doubled\ spins}}}
     (1+k)^{3+r}e^{-cb d(k){\bf1}_{\{k\ge h_N\}}/2}
                                  \le C_r(2+\beta)^{4+r}.
$$
For $k>\beta$ use $d(k)\ge k\log 2$. The individual bound
now proves (3) by absolute Peter–Weyl inversion. In (4) at
most $3n^3$ labels per active time need summation. This gives
the alternative
$$
 \boxed{\displaystyle
    \mathcal A_r\le C_J^p
       \left[(1+2 e^{C_r n^3\log(2+\beta)}
                                \delta_b^{1/(4n)})^n-1\right].}      \tag{6}
$$
Each ordered derivative of total order at most $r$ on the
product group, along generators of fundamental norm at most
one, is majorized by $\mathcal A_r$ for the density difference.
This follows from symmetric tensor powers, each hit costing
at most $k$ on that edge. The constant term is precisely the
unconditioned coefficient.

For fixed $p,r$ both the uniform density error and these
derivatives tend to zero if
$$
                      n^4\log(2+\beta)=o(\log N).
$$
Indeed $b=N/n$ then gives $\delta_b\le C\beta^{31/32}/N$,
and $n^3\log(2+\beta)=o((\log N)/n)$ in (6).
For example use $N=32\cdot 3^i$ and $n=32$ times the
largest power of three at most $(\log N)^{1/5}$. Then
$n$ diverges and $b$ is a permitted ternary power eventually.
With $\mathcal O=1$ the density is real and uniformly bounded
below by $1/2$ eventually. Division at prescribed spatial
terminal arrays is therefore valid. In this range
$$
 \sup_W\left|\frac{H_{\mathcal O}(W)}{H_1(W)}
                          -\langle\mathcal O\rangle\right|
 \le 2\mathcal A_0(\mathcal O)+2C_J^p\mathcal A_0(1).
$$
This is a comparison of actual integrated coefficients. It
does not require a positive measure on every set of histories.

## 3. Physical spacetime rows

On the unit physical torus take $p$ rows of the form
$$
     N^{-5/2}\sum_{t,x\ {\rm fine\ sites}}
                          f_i(t,x;U(t))\lambda(t,x),
           \qquad \sup_{t,x,U}\|f_i(t,x;U)\|_2\le1 ,
$$
where $U(t)$ are all the spatial links of time $t$, and $x$
is a spatial site. The power is $N^{-4}N^{3/2}$ from the
[original physical scaling (2)](../stage30_20261124/wilson/exact_blocking.md).
The coefficients may include arbitrary same-slice parallel
transports. At each time the spatial row has norm at most
$N^{-1}$ since there are $N^3$ sites. Denote the full ordered
product by $\mathcal O$ here, with every coincidence retained.
Use a product of bounded Borel tests, one per terminal time,
of its edge products and all remaining spatial links, each of
modulus at most one. Let $\Delta$ compare the joint insertion
with the same joint insertion after integrating the **tests**
in the terminal products independently against Haar.

For sufficiently large $N$ and $b\ge C_0\beta\log N$ with
sufficiently large fixed $C_0$,
$$
 \boxed{\displaystyle
    |\Delta|\le C C_J^p n^4
                     \left(\delta_b^{1/n}+\frac{p}{\log N}\right).} \tag{7}
$$
In particular this tends to zero at each fixed degree throughout
$n^4=o(\log N)$. No Fourier regularity of the tests or rows is
required. The result compares tests in a product over times,
whereas (3) controls the full joint density for the different
source class in §2.

Indeed telescope over $3n^4$ edge arguments. For each of the
$N^p$ time assignments group all rows at a given time into
one coherent insertion. Use (1) with $L=b$ and the factor
$N^{-p}$. At the tested time $s$ take the minimum of $b$
and the cyclic distances to the $p$ row times. It is at most
$N/2$ and no larger than the actual neighboring gap. For zero
distance just take the undifferenced norm bound twice, since
a row may depend on the entire path. With $D=-\log\delta_b$,
which satisfies $\tfrac12\log N\le D\le 2\log N$ eventually,
the mean of the resulting decay factor is bounded above by
$$
 \begin{aligned}
 e^{-D/n}+\frac{p}{N}
          \sum_{j\ {\rm cyclic\ offsets}} e^{-D\,{\rm dist}(j,0)/N}
 &\le e^{-D/n}+\frac{p}{N}\left(1+\frac{2}{e^{D/N}-1}\right)\\
 &\le e^{-D/n}+C p/\log N .
 \end{aligned}
$$
The exponential at the minimum is the maximum of the individual
exponentials. We used its sum bound and the complete counting
measure on all row times. This proves (7).

The coefficient bounds keep the spatial links and the thermal
normalization even in the critical mass window. The temporal
edges in the full terminal density and the temporal stretches
of the hierarchical means in static forest (1) would introduce
other Gauss sectors. Equations (1)–(7) do not remove those
sectors or establish estimates for arbitrary renormalized
coincident composites.

[Finite calculations](check_wilson_thermal_grid_dec20.py)
test the two projection orders, cyclic gaps, joint weight
sums and all time assignments on small circles.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
