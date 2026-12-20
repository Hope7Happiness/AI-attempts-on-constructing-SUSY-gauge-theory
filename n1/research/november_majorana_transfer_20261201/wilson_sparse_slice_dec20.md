# Arbitrary disjoint spatial transports in the physical Wilson trace

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14, C18,
D02 and D10. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **5ec17423dfd5d7266368b0d05151777d0621b012**.

## 1. A single slice without a common grid

Use the physical thermal prescription of [slice Haar §§1–4](wilson_slice_haar_dec12.md),
blob **55875b3c12b6c6b2f09e6388fb85511b5d180906**. On side $N$
keep the negative Majorana exponent, divisor $\operatorname{Pf}(C)$,
periodic gauge and spatial spin, antiperiodic temporal spin,
all temporal Haar integrals, real $m\in J\Subset(-1,\infty)$
and $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive
interval. The signed thermal integral has partition $Z_1$.
The spatial marginal $\rho$ on one time slice is a probability
by that proof, (5). The four-antiperiodic partition is $Z_4$.

Choose $q\ge1$ straight segments of length $b$, $1\le b\le N$,
in any spatial directions at any origins on this slice, with
no bond used twice up to reversal. Write $W$ for the ordered
fundamental products and $dW$ for independent probability Haar.
With total variation defined by the supremum over events, we prove
$$
 \boxed{\displaystyle
 d_{\rm TV}(\mathcal L_\rho(W),dW)
    \le C\left(q\sqrt{\frac{\beta}{N}}+\sqrt q\, e^{-c b/\beta}\right).}
                                                                    \tag{1}
$$
Vertices and incident faces may be shared. No divisibility or
bound on the number of unused coarse links enters (1).

Reorient to positive bonds, composing the test with inversion on
the affected factors. For a Borel event let $G$ be its indicator
minus its integral against $dW$. Translate $G$ by spatial lattice
vectors. Two segments on different axes cannot use the same bond.
For two on the same axis, a difference of translations giving
an intersection belongs to the difference of their origins plus
one of $2b-1$ axial offsets. Thus a greedy choice of translations
gives $p\ge N^3/(2q^2 b)$ copies with mutually disjoint bonds,
counting the zero displacement among the exclusions. This also
works for winding segments. Use this list on each of the
$h=\lfloor N/2\rfloor$ even times $0,2,\ldots,2h-2$.
Put $D=ph$ and form the normalized polynomial $Q(z)$ of
slice Haar (3), with one factor $1+zG$ at every translated
position and selected time. This is a polynomial of degree at
most $D$ with constant one. The original denominator is kept
in every term.

## 2. Bound the large degrees after the signed integral

For $b\ge A\beta$ use [graph densities (3)](wilson_graph_density_dec12.md),
blob **66b8900755fb43a4064e431083dc75be2421767d**.
In the Fourier inversion for any $k$ specified copies, the
zero list on even one copy gives zero by Haar centering.
For each nontrivial doubled spin $l\ge1$ its log cost before
inversion is at most $C_J b\beta^{-221/220}-c_1 b l/\beta$.
This absorbs to $-c_2 b l/\beta$ uniformly for large $N$.
Including the inversion charges, the sum on one edge is
$$
 \sum_{\substack{l\ge1\\\mathrm{doubled\ spins}}}
       (l+1)^3 e^{-c_2 b l/\beta}\le C e^{-c_3 b/\beta}.
$$
The ratio of the series after removing half the first exponent
to the corresponding geometric series with cubic weights is
bounded since $b/\beta\ge A$. The density series is absolutely
summable for each finite list. It may be paired directly with
the product of the bounded Borel tests, using the uniqueness of
a measure on matrix polynomials. The sum over nonzero lists per
copy costs at most $(1+C e^{-c_3 b/\beta})^q-1$.
We can assume $q\le e^{c_3 b/(2\beta)}$ by taking $c$ small
in (1) and using the bound one otherwise. The last cost is then
at most $C_1 q e^{-c_3 b/\beta}$. The constants do not depend
on $k$ since the graph estimate is simultaneous on all entries.

By [signed pressure (1)](wilson_signed_pressure_dec12.md),
blob **893f67f7d8ca929e450324d9ac63a467876355fd**,
$\log(Z_4/Z_1)\le72N^3/(1+m)$. Thus
$$
 |[z^k]Q(z)|
 \le \binom Dk (C_1 q)^k
      \exp(C_J N^3-c_3 k b/\beta),\qquad 1\le k\le D .             \tag{2}
$$
In particular the pressure cost is paid once. This uses the
same scalar conservation as in the pinned
[November pressure input, Ray.ready, lands, entry and moves](signed_pressure_dec12_inputs/Runs.lean#L40-L77),
massive QCD **53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7**,
proof/YM/Massive/Pressure/Runs.lean. There the entrance integral
carries the actual insertion and every stop multiplies it by
one common scalar. Here (2) uses the original Wilson joint integral
directly. No selection of a new mass or use of a Dirac determinant
is involved.

## 3. Recover the singly marked expectation

Take
$$
 l=\left\lceil\max\left(1,\frac{2 C_J N^3\beta}{c_3 b},
                  eD C_1q e^{-c_3 b/(4\beta)}\right)\right\rceil .
$$
Since $D\ge N^4/(6q^2 b)$,
$$
 \frac lD\le C\left(q^2\frac{\beta}{N}
                      +q e^{-c_3 b/(4\beta)}\right).                \tag{3}
$$
For $k>l$ use $\binom Dk\le(eD/k)^k$ in (2), giving
$|[z^k]Q|\le e^{-c_3 k b/(4\beta)}$. Increase $A$ so the tail
on the unit disk costs at most one. The cases $l\ge D/4$
or $b<A\beta$ follow by the trivial total variation bound,
enlarging $C$.

For completeness use the positive spatial transfer $T'$ of
slice Haar (5), $r=N-2h$ and the multiplication $M(z)$ by
the product of all $p$ factors at a selected time. Then
$$
 Q(z)=\frac{\operatorname{Tr}[(T')^r(T'M(z)T')^h]}{Z_1},
 \qquad
 |Q(iy)|\le e^{Dy^2/2},\qquad
 Q(t)\ge e^{D(t\,\mathbb E_\rho G-t^2)}                            \tag{4}
$$
for real $y$ and real $|t|\le1/2$. Indeed $|G|\le1$ and
Schatten Hölder gives the first bound. For the second use
convexity of the $h$-th power on the positive spectrum in
each eigenvector of $T'$, then Jensen for the logarithm in
each multiplication state and in the thermal mixture.
Each translate has the same mean, and
$\log(1+tG)\ge tG-t^2$. This is precisely the argument of
slice Haar (6)–(7). It uses no spacetime probability.

Set $\epsilon=\sqrt{l/D}<1/2$ and write $Q_l$ for the
degree-$l$ truncation. The polynomial $Q_l(i\epsilon x)$
on $-1\le x\le1$ has modulus at most $e^{l/2}+1$.
Its Chebyshev coefficients are bounded by twice this
quantity by the cosine integral formula. The recurrence
gives $|T_j(\pm i)|\le3^j$ for the Chebyshev polynomial
of order $j$, so $|Q(\pm\epsilon)|\le e^{C l}$ including
the tail. Using both signs in (4) gives
$|\mathbb E_\rho G|\le C\sqrt{l/D}$. This proves (1) by (3),
with $c\le c_3/8$.

## 4. The variance of a spatial sum

Take a gauge-invariant bounded spatial cylinder $F$ of a fixed
list of $q$ segments as in §1 and $\mathcal H=\int F\,dW$.
Write $F_x$ for its translate, and take arbitrary complex
weights $f(x)$ on the spatial sites, in counting norms. Then
$$
 \boxed{\begin{aligned}
 \mathbb E_\rho\left|
   \sum_{\substack{x\\\mathrm{spatial\ sites}}}f(x)(F_x-\mathcal H)
                         \right|^2
 &\le C\|F\|_\infty^2
 \left[q^2 b\|f\|_2^2+
       \left(q\sqrt{\frac{\beta}{N}}+\sqrt q\,e^{-c b/\beta}\right)
          \|f\|_1^2\right].
 \end{aligned}}                                                     \tag{5}
$$
For a bad displacement with shared bonds bound the product
by $4\|F\|_\infty^2$, and sum the weights at fixed displacement
by Cauchy–Schwarz. There are at most $2q^2 b$ such displacements.
For any other pair the product of the centered tests, with
one complex conjugated, has independent Haar mean zero.
Apply (1) to its $2q$ segments, and use the bound on the
product and the definition of total variation. This proves (5)
without a pointwise estimate on two different time slices.

The [exact checks](check_wilson_sparse_slice_dec20.py) cover the
translation counts, shared-bond contribution, centered products,
truncation and the transfer inequalities. Uniformity in (1)
and (5) uses the signed analytic estimates above.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
