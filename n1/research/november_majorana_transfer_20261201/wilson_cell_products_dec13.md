# Signed Wilson products with tests on sums of local plaquette energies

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. Products and witnesses

Use [the two vacuum bounds (1)–(3)](wilson_cell_vacuum_dec13.md)
**a744c5c9b4eb719cdc67633f97f9ef28df33071e**,
[unequal slabs (2)–(6)](wilson_unequal_slabs_dec13.md)
**bd79176535aa56c7b89941b46c721e318c590a28**
and [nested choices §§2–4](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**.
Use the original $I^\eta$ over periodic gauge links for
any real spin signs, negative Majorana exponent and
division by $\operatorname{Pf}(C)$. Write $Z_4$ for
the partition with four antiperiodic signs. Once again
$N$ is any sufficiently large integer, $V=N^4$ and
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Use $c_0$ from the vacuum bounds. Take

$$
 \begin{aligned}
   d&=\lfloor c_0\beta^{1/4}\rfloor,\qquad
   L=d\lfloor\beta^{1/2+1/1760}/d\rfloor,\qquad
   d^{-2}\le u=|m|\le1/2592,\\
   2&\le r_0\le C(1+\log\beta)^2,\qquad
                r_0\le R\le C\sqrt\beta\log\beta .
 \end{aligned}                                                       \tag{1}
$$

Take $k$ scalar factors, $p$ unitary transport entries
of total length $\Lambda$, and $h$ ordered unit or smaller
deterministic one-site Majorana rows $r_i$ as in unequal
slabs §1. We make the following changes to the scalar list.

* An ordinary factor can now have link radius $r_0$
  in each matrix entry or scalar polynomial. For an entry
  of polynomial degree $j\le R$ in the Hermitian contraction
  with fixed hop range $r$, use radius $rj+r_0$.
  For a scalar polynomial on a smaller cube one can use
  its actual support cube and degree one in the count.
  The supremum is at most one. Link degrees in a matrix
  entry or scalar polynomial are still at most $\beta^{C_0}$.
* The deferred factors have recorded cubes of radius
  at most $C R$ containing their expansions, with at most
  $C$ ordinary entries per term and sum of absolute
  coefficients at most $\beta^{C_0}$. Their modulus
  is at most one, with the following exception.
  Selected deferred factors have global bound $\beta^{C_0}$.
  Their cubes, with multiplicity, have overlap at most
  a fixed $B$ at any site. Each has at most $\beta^{C_0}$
  specified nonempty sets $F$ of distinct faces in
  its cube. With $E_f=|1-U_f|^2/2$ for the fundamental face,
  require modulus at most one unless at least one such
  set witnesses
$$
          \beta\sum_{f\in F\ {\rm faces}}E_f
                           >D(\log\beta+|F|).                        \tag{2}
$$
  All link endpoints and face vertices used are included
  in the recorded cubes. The constants and exponents
  above are fixed independently of the sufficiently large
  choice of $D$. One may take larger uniform bounds
  that hold eventually for each fixed $D$.

Let $P$ be the scalar and transport product, and $\lambda(r_i)$
evaluation of the row on the field. Then uniformly in every
list, all positions and both signs of the mass,

$$
 \boxed{\displaystyle
    \frac{\left| I^\eta[P\prod_{i=1}^h\lambda(r_i)]\right|}{Z_4}
        \le(C\sqrt\beta)^h
          \exp\!\left[o(1)(k+p)+C\Lambda/L\right].}                 \tag{3}
$$

In particular a test on a set of order $\log\beta$ faces
can use a fixed multiple of $1/\beta$ for its average
deficit. An individual exceptional face can also be
tested separately at order $(\log\beta)/\beta$.

## 2. Splitting before choosing cell indicators

Put $n=8\lfloor N/(8L)\rfloor$, $N'=nL$. Use the
uniformly translated grid with $n-1$ lengths $L$
and a last length $L+N-N'$ in each direction.
Call any length strictly larger than $L$ long.
For now work in the original integral **without**
cell tests. Split scalar factors and transport entries
successively at these four grids, still before taking
any slab norm. In each axis choose nested bands of
translations and maximize over expansion terms as
in unequal slabs §3. A miss leaves the cube inside one
slab. Every child support is inside its parent, so that
a new direction preserves all previous localizations.
A scalar on a boundary link can be assigned to either
side in any direction tangential to it. Each elementary
link is uncut by integer slices. Only the transport
pieces must be split at changes between slabs.
Their total length is unchanged, and over all four
grids the expected logarithmic cost is $C\Lambda/L$.

Here are details for the growing $r_0$. Take
$\epsilon=1/1760$ and a large fixed power of two $M$.
Use the same bands as in unequal slabs, but stop
polynomial splitting at the least power $W_b$ of $M$
at least $r_0$. A degree-$j$ factor starts at the
least power at least $\max(j,W_b)$, a deferred one
at the least power at least $R$. On a hit above
$W_b$ split each current entry into at most $M$
children as in nested choices (2), with total degree
at most its old degree and each degree at most
$W/M$ for current width $W$. At degree one keep
one child. On an initial deferred hit take its
expansion first, then this split in the same band.

Since $W/M\ge r_0$, a child's recorded radius is
at most $(r+1)W/M$. There is at most one relevant
plane per child in the band because $M R+O(R)=o(L)$.
The number of possible next subbands hitting this
child is at most $C_*$ independent of $M$ and $r_0$.
Use $C_*\ge2$ also covering the two planes for §5.
As before there are at most $M$ children apart from
a fixed initial multiplier. Choose $M$ so that
$\log_M C_*<\epsilon$. Conditional on the first hit,
the expected total number of hits descending from it,
including itself, is at most $C W^\epsilon$ with
$W$ the first band size. Choices maximizing the
current uncut integral always precede the next
subband draw. Thus the first-hit probability is at most
$C W/L$, including for smaller initial degrees waiting
for their first level. On a hit at $W_b$ use the
entire single-link expansion, also expanding any
deferred factor just hit. The remaining translation
digits can then be drawn without further matrix splits.

Indeed at this bottom level a constituent uses at most
$B_0=C_M(1+r_0)^4$ links, with link degree at most
$W_b\beta^{C_0}$ by matrix multiplication. Use integer
upper bounds throughout. The Haar polynomial dimension on
one link is at most $(1+\lceil W_b\beta^{C_0}\rceil)^4$.
The bounded constituent has an expansion into at most
$B_0$ elementary entries **per term** at logarithmic
price $C B_0\log\beta$ by nested choices §2.
Higher band hits cost $C_M\log\beta$ each.

Give an ordinary degree-$j$ occurrence weight
$j^{1+\epsilon}$, a deferred one $C R^{1+\epsilon}$
to cover all its constituents, and each elementary
entry $1/B_0$. Weights add and cannot increase in
the splitting. For $W\le M\max(j,r_0)$ the hit and
bottom estimates give a mean log price bounded by
$C(1+\log\beta)^{16}j^{1+\epsilon}/L$ for one
ordinary occurrence. The same bound uses the initial
weight for a deferred factor. This loose power absorbs
$B_0$, $\max(1,r_0)^{1+\epsilon}$ and $\log\beta$.
Thus if $T$ is total initial scalar weight, all four
directions together cost at most

$$
       C\Lambda/L+C(1+\log\beta)^{16}T/L                            \tag{4}
$$

in expected logarithm. Since $T\le C k R^{1+\epsilon}$
and $(1+\epsilon)/2<1/2+1/1760$, the second term is
$o(1)k$. Only intact selected factors need (2) from now on.

## 3. Whole cells and slab choices

For the final grids, keep the resulting term in the
original integral. Each product cell with all four
lengths $L$ now gets its own expansion
$1=(1-B_i)+B_i$, with $B_i$ the bad indicator of
vacuum bounds (1) on that **closed** cell. Use
identity with no expansion on a cell with a long side.
For a fixed term let $S$ be the set of cells given
$B_i$. Apply unequal slabs (3) in each axis, i.e.
Schatten Hölder with power $n$ and traces of the
powers $(A_i^\dagger A_i)^{n/2}$ of the slab kernels.
Handle the one-site rows in the coherent basis
once per direction at mean log cost $C h$.

The cell functions are assigned intact to their own
slabs in every direction. They are bounded scalar
functions on the closed slab. Their common boundary
links remain shared integration variables. The
spatial action factors split in square roots, and
the full Fock density and the orders at the shared
slices are those of unequal slabs §2. Thus these are
bounded spatial kernels with the prescribed adjoints.
The next axis can still use its own assigned cells
and scalar pieces. In particular the product of
these four norm inequalities bounds log modulus
by mean terminal log modulus under four uniform
choices of original slab indices. A zero factor in a
required product gives the bound immediately.

All four final signs are antiperiodic. The expected
terminal row count is $h$. The expected number of
intact selected factors is at most the initial number
of deferred factors, since all such cubes miss all
four final planes. Their overlap bound persists on
the copies, and reflection and complex conjugation
preserve (2), with the corresponding reflected sets.
A regular choice of four lengths $L$ has side $N'$
and $n^4$ reflected copies of the tests on the one
chosen cell. In particular either **all** cells have
the good restriction or **all** have the bad one.
The probability of the latter choice is $|S|/n^4$.
The probability of a choice involving a long slab is
at most $4/n$. These probabilities do not depend on
the magnitudes of the terminal integrals.

## 4. Absorbing scalar failures at the terminal integral

Use primes for terminal counts. Bound each intact
selected modulus by
$1+\beta^{C_0}\sum_{F\ {\rm witnesses}}{\bf1}_{(2)}$
at that field. In the product expansion choose $j$
of the $k'$ intact selected factors and a witness for
each. For $A$ their union, the overlap hypothesis gives

$$
   \beta\sum_{f\in A\ {\rm faces}} E_f
           > (D/B)\left(j\log\beta+
                     \sum_{F\ {\rm chosen}}|F|\right)
$$

when $j>0$ and all chosen tests fail. Bound the product
of indicators by

$$
     H_A\exp\!\left[-\frac{D}{16B}
           \left(j\log\beta+\sum_{F\ {\rm chosen}}|F|\right)\right],
       \qquad H_A=\exp\!\left[\frac\beta{16}
                               \sum_{f\in A\ {\rm faces}} E_f\right].
$$

Include $j=0$ with weight one. The ordinary entries
and transports have modulus at most one. At a regular
choice apply the complementary Pfaffian estimate of
[repeated faces §3](wilson_repeated_faces_dec13.md)
**cd42c1b8a64fbb5b720804e92a60cff7562f4f13**
to all rows pointwise. On the good restriction this
costs $(2/u)^{h'/2}$ against the positive oriented
vacuum. On the bad restriction it costs $\beta^{h'/2}$
against the product clipped at $\beta^{-1}$, including
singular fields. Both fit $(C\sqrt\beta)^{h'}$.
Use the corresponding line of vacuum bounds (2)
for the remaining integral with $H_A$. It costs
$e^{C|A|}$ in addition to the cell term. Take
$D/(16B)\ge\max(C,2C_0+4)$, which absorbs this
face cost, the scalar powers and all witness choices.
Summing over $j$ now costs at most
$(1+\beta^{-4})^{k'}$.

For a long choice, the same expansion works because
$H_A$ times the pure density is at most one in Haar
units. The complementary row coefficient costs at most
$9^{6V'}$ on volume $V'\le9^4 V$. Use the original
partition lower bound, and on regular choices the
change from $Z_4(N')$ to $Z_4(N)$, from
[signed surface (2)–(3)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**.
Thus in the original $Z_4$ units each terminal log
bound is at most

$$
 h'\log(C\sqrt\beta)+k'\beta^{-4}+
 \begin{cases}
     C V L\log\beta/N+n^4 e^{-c\beta}
                               &\text{regular, good},\\
     C V L\log\beta/N-c\beta n^4
                               &\text{regular, bad},\\
     C V\log\beta             &\text{long}.
 \end{cases}                                                        \tag{5}
$$

Taking the mean gives the penalty $-c\beta|S|$
before the sum over indicator assignments. The
triangle inequality for that sum costs at most
$(1+e^{-c\beta})^{n^4}$. Including (4), the total
logarithm in original units is bounded by

$$
 h\log(C\sqrt\beta)+C\Lambda/L+
       C(1+\log\beta)^{16}T/L+\beta^{-4}k_{\rm def}
               +V\beta^{-10},                                      \tag{6}
$$

where $k_{\rm def}$ is the initial deferred count.
Indeed $C V L\log\beta/N+2n^4 e^{-c\beta}\le V\beta^{-10}$
eventually. No translation choice for (4) depended on
the cell tests that were introduced afterwards.

## 5. Returning to the unmodified product

As in unequal slabs §5, first apply $\lceil N/L\rceil$
independent translated two-half reflections per axis
to the original product **before** using (6).
For the growing support the band calculation in §2
now has first-hit probability $C W/N$ per step.
The half-link rule of nested choices §2 costs at most
$C\log\beta$ per elementary crossing and leaves one
occurrence. A preexisting elementary entry crosses
with probability at most $2/N$. This price is covered
by $C(1+\log\beta)^{16}/N$ times its weight $1/B_0$.
New elementary crossings are included in the cost of
the bottom expansion. The expected total weight cannot
increase, and neither can the mean intact deferred count.
In particular the selected cubes still have bounded
overlap. The total mean cost has the bound (4) plus
$C h$ for all changes of row basis.

Use (6) on a nonempty final word and exactly one
on the empty word in $Z_4$ units. All original cubes
have radius $O(R)=o(L)$ and the newly recorded
supports project inside them or inside the original
paths. The fold calculation of unequal slabs §5
gives probability at most
$C(k+h+p+\Lambda/L)L^4/V$ of a nonempty word.
Its expected extra cost is bounded by
$C(k+h+p+\Lambda/L)L^4\beta^{-10}$, proving (3).
Neither the vacuum with the good restriction nor
the absolute vacuum was divided out.

[Exact checks](check_wilson_cell_products_dec13.py)
test the stopping scale, charges, overlapping witnesses,
uniform slab choices and both orders of summation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
