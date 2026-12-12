# Mixed retained fields and growing microscopic words off the rectangle event

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **bd90f3b276f005664e51824c187ce37bf34cb9d9**.
Calculation by OpenAI Codex GPT-6, operator Li Botao, 12 December 2026.
The input [rectangle estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/940d35d6940f4b633e14038a24a0a79726f1aec8/n1/research/joint65_20261211/creutz_response_dec12.md)
is at **940d35d6940f4b633e14038a24a0a79726f1aec8**.

## 1. Simultaneous assertion

Keep the two distinct thermal measures and masses of
[the Creutz calculation §1](creutz_response_dec12.md).
Here $V=N^4$, $L=\lfloor\beta^{1/12}\rfloor$,
$\eta=(1+\log\beta)/L$ and
$R=\lfloor(\log N)^{1/144}\rfloor$. Let $\mathcal B$ be the event
that at least one of its four inequalities (8) fails in **any**
of the six coordinate planes. The means in that event are the
periodic Gaussian values from (5), including for temporal planes.
The two original vacuum denominators are used separately.

Take $b_*$ to be the first power of three at least $\eta^{-1/4}$.
In the actual sequence of kernels retain the coordinates at **every**
width $b_*\le 3^i\le N/32$ together. Also allow up to

$$
 d_N=\left\lfloor V\eta/\log N\right\rfloor
$$

earlier coordinates at any combination of smaller widths, including
the original fine field at width one. Use the ordered product in
one common history, with all cross contacts. Denote its undivided
coefficient at the original field $U$ by $I_{J,F}(U)$, with $J$
any subset of the first collection and $F$ a subset of earlier
coordinates. There is no division by a Pfaffian in this definition.

For each fixed $q\ge0$ and $A>0$ one can choose the threshold
constant $K$ in (8) independently of $N$ such that for all
sufficiently large cutoffs,

$$
 \boxed{
 \frac1Z\int_{\mathcal B}
 \sum_{\substack{J\ \mathrm{all\ subsets}\\
                 \mathrm{widths}\ \ge b_*}}
 \sum_{\substack{F\ \mathrm{earlier\ subsets}\\|F|\le d_N}}
       N^{q|F|}|I_{J,F}(U)|\,d\mu_\beta(U)
 \le e^{-A V\eta}.}                                                  \tag{1}
$$

Either collection includes its empty subset. A supremum-norm-one
gauge spectator may be chosen separately for every word. This
includes products of the actual final coordinates with growing
numbers of elementary insertions at distinct earlier depths.

## 2. Noise between different stops

Fix all gauge links. Write $\chi_i$ for the retained dimensionless
field at width $3^i$ and $\lambda=\chi_0$ for the original field.
Use the actual transport average $Q_{3^i}$ from width one and
the next single-step average $Q$ between the relevant fields.
The shift $\xi_{i+1}=\chi_{i+1}-Q\chi_i/\sqrt3$ is triangular
with unit Berezin Jacobian. Its centered quadratic factor is
normalized, with covariance $C^{-1}/3$ on Wilson and $-C^{-1}/3$
on overlap, using each route's own charge matrix. Distinct steps
have no contractions in these shifted variables. This follows
from [the Wilson kernel §§3–5](wilson/inputs/04_exact_blocking.md)
and [the overlap kernel §2](../overlap_adjoint_20261205/uv20_exact_blocking.md).

The fine part at level $i$ is $3^{-i/2}Q_{3^i}\lambda$.
For $i\le j$ the covariance of the noises at those levels is
the diagonal covariance at $i$ followed on the right by the
transpose of the remaining average divided by $3^{(j-i)/2}$.
Indeed only increments up to $i$ can contract. Its operator norm
is bounded by

$$
 c_{3^i}\,3^{-(j-i)/2},\qquad
 c_{3^i}=(1-3^{-i})/2 ,
$$

by $c_1=0$, $c_{3b}=(1+c_b)/3$, and the isometry of the
transposed average. The opposite blocks are fixed by skew
transpose. This agrees with [the overlap several-level formula](../overlap_adjoint_20261205/axial_block_contacts.md)
before microscopic contact subtraction. The matrix keeps the
actual link transports, pointwise before gauge integration.

Bound the norm of the entire noise covariance by the maximum sum
of block norms along a row and column, using the ordinary scalar
Schur bound on the vector of norms on the levels. It is at most

$$
 \tfrac12\left(1+2\sum_{\substack{h\ge1\\\mathrm{level\ gaps}}}
                   3^{-h/2}\right)=1+\frac{\sqrt3}{2}<2 .             \tag{2}
$$

In particular every contact Pfaffian on $s$ chosen rows has modulus
at most $2^{s/2}$ by its determinant square, with odd cases zero.

## 3. Whole sum in vacuum units

Put $u'=1/b_*$. In [the clipping identity](retained_pressure_dec12.md)
$C(u')=\max_k (u')^k W_k$ retains all singular fields. Its
[tilted estimate (7)](creutz_response_dec12.md) holds also for
$0<u'\le\eta^{1/4}$, because the only height-dependent costs
in that proof satisfy

$$
 (u')^4+(u')^2\beta^{-1/4}
 \le \eta+\sqrt\eta\,\beta^{-1/4}\le2\eta
$$

eventually. The tilted upper bound uses absolute integrals and
applies in every plane. No spatial transfer or signed temporal
Jensen inequality is needed here. Applying the same two tilts as
in (8) and taking the union over planes gives, for any fixed
$B>0$ and an appropriate $K$,

$$
 \frac1Z\int_{\mathcal B}C(1/b_*)\,d\mu_\beta\le e^{-B V\eta}.          \tag{3}
$$

Expand the word at the fixed field into fine and noise rows.
For $2k$ fine rows left after choosing the noise subset, of
which $f$ have earlier labels, the fine minor has modulus at most

$$
 (u')^{k-f/2} W_k\le b_*^{|F|/2} C(u').
$$

Each later row has norm at most $\sqrt{u'}$ and each earlier one
has norm at most one. Odd counts and dependent rows contribute
zero. The contact subsets with (2) thus give

$$
 |I_{J,F}(U)|\le
 (1+\sqrt2)^{|J|+|F|} b_*^{|F|/2} C(1/b_*).
$$

The number of later coordinates is bounded by

$$
 12 V\sum_{\substack{3^i\ge b_*\\\mathrm{retained\ levels}}}3^{-4i}
 \le \frac{243}{20}V\eta ,
$$

and the total number of earlier coordinates, including the fine
ones, by $(243/20)V$. Thus summing over $J$ costs at most
$(2+\sqrt2)^{(243/20)V\eta}$. For $F$ the weight and multiplicity
cost at most
$(1+d_N)[13 V(1+\sqrt2)N^q b_*^{1/2}]^{d_N}$, bounded by
$\exp(C_q V\eta)$ since $b_*\le N$ and $V=N^4$. Choose $B$
in (3) larger than $A$ plus both fixed log costs per $V\eta$.
This proves (1).

For example, a fixed number of local current or clover insertions
with polynomially many terms and polynomial coefficient bounds
fits this exceptional-set estimate by expanding the original
coordinates and absorbing any additional fixed polynomial into
(3). For a growing set the explicit total budget must be checked.
The whole contribution on the complementary event remains to be
controlled. Equation (1) does not give a lower bound on any Ward
determinant or on the probability of zero occupation in the
overlap terminal test.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
