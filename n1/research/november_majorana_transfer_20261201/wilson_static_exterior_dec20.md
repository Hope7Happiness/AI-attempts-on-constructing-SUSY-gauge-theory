# Wilson parity estimates uniform in the exterior and in the number of separated groups

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use the original static traces, $E$, $P(F)$, $h=1/\beta$
and weights $a_l=d_l$ or $1$ of
[the fixed-set proof](wilson_static_rates_dec20.md)
at **457a3e4925af18950ff683c2ba19d7b59d368ccc**.
Keep the original negative Majorana exponent, charge divisor,
periodic spatial spin and gauge links, antiperiodic time,
$m\in J\Subset(-1,\infty)$, $\beta/\log N$ in a compact positive
interval and the same side and period $N$. Put $P(\varnothing)=E$.
Only site parities are prescribed. All irreducible labels of those
parities and their thermal multiplicities remain in each sum.

## 1. Removing a fixed set in an arbitrary remote parity pattern

Let $F$ be any nonempty fixed set of even cardinality $n$ in
$\mathbb Z^3$. Use its translates on the spatial torus. Let
$B$ be any even set of other odd sites at distance from $F$
tending to infinity. This includes $B=\varnothing$, with
infinite distance. There is no bound on $|B|$ independent
of the cutoff. All sums $P(B),P(F\cup B)$ are positive by
the product of fundamental path isometries of fixed-set §1
at each finite cutoff. For $\lambda_k(F)$ the least energy
of [the finite spin matrix (1)](wilson_static_intertwiner_dec20.md)
in doubled spin $k$ and $G_0$ the diagonal Green function, put
$$
 U(F)=\max_{k\in\{0,2,\ldots,n\}}[2G_0 k-\lambda_k(F)],\qquad
 v_N(F;B)=\frac{\beta}{N}\log\frac{P(F\cup B)}{P(B)}.
$$
For every such sequence,
$$
 \boxed{\displaystyle
 -\lambda_0(F)\le\liminf_N v_N(F;B)
            \le\limsup_N v_N(F;B)\le U(F).}                         \tag{1}
$$
The lower bound does not require translation invariance of the
exterior law.

Choose a fixed root in $F$ and center coordinates there.
In either input probability apply the three selections of
fixed-set §2 on the entire parity pattern, using $D=0$.
All estimates there are uniform in the prescribed parities.
The cap and bounded-deficit selections hold with probability
tending to one. We detail the choice for the third selection.

For an integer radius $s$ containing $F$, specify all local
input labels in its ball and replace them by fixed local
output labels. Retain the exterior list exactly. The change
is injective on that input event, with weight ratio bounded
by a constant depending on the local data. For each such
change from the first parity pattern to the other, extend
the ratio of multiplicity traces by zero off the event.
Use (3) of fixed-set §2, with $Z_{\rm in}$ the entire input
sum and $Z_{\rm out}$ the entire other sum. It then applies
on the event for the selected lists. Take all radii and all
finite tables of labels. One can enforce these tests
simultaneously for every fixed table eventually. Enumerate
the countable list, retaining a finite initial segment
tending to infinity slowly enough that the sum of the
excluded probabilities is $o(1)$. Omit each test until
the ball embeds and misses $B$. No factor depending on
the number of exterior labels occurs.

### Deleting $F$

Start on $P(F\cup B)$. By [exclusion (1)](wilson_static_exclusion_dec20.md)
with $p=2$, in any fixed ball about the root the only nonzero
labels eventually needed are the $n$ fundamentals. Indeed
an odd site must be occupied, and any additional even
occupation there is either too high or too close to that
odd site. Choose the lists typical on each fixed ball by
the same diagonal procedure. Extract the subsequence of
local readings and the density of spin comparison §1.
Some energy copy of total spin $k/2$ has positive weight
and energy at least $\lambda_k(F)$.

For each fixed choice of $j=k/2$ distinct sites, replace
the input fundamentals by one adjoint on each chosen site
and zero elsewhere in a fixed ball containing them and $F$.
For $j=0$ the output is empty there. The output pattern is
$B$. The spin-$j$ copy in these adjoints has energy
$4G_0j+4\sum_{i<l\ {\rm adjoint\ pairs}}G(z_i,z_l)$ by
fixed-set §4. Combining the selection with spin comparison (6)
gives on this subsequence
$$
 \limsup_N v_N(F;B)\le
      4G_0j+4\sum_{\substack{1\le i<l\le j\\{\rm adjoint\ pairs}}}
                    G(z_i,z_l)-\lambda_k(F).
$$
The chosen spin and input readings are common to all fixed
tables. Send the adjoints apart after the cutoff limit.
The cross terms vanish. Starting with any violating sequence
proves the upper assertion in (1).

### Inserting $F$

Start on $P(B)$. In every fixed ball the only possibilities
in the local limit are the empty list or a single adjoint,
again by exclusion with $p=2$ and radii increasing after $N$.
Use diagonal selection and stabilize the local labels. If
the list is empty, create $F$ in the least energy singlet,
giving the asserted bound by spin comparison (6).

Otherwise the limiting input has an adjoint at a fixed
site $x$, possibly in $F$. Its total spin is one, with
energy $4G_0$ and weight one. Replace it by the $n$
fundamentals and an adjoint at a fixed $z$ outside $F$.
In the output spin-one sector use a product of a least
energy singlet on $F$ with any unit adjoint vector at $z$.
Every individual generator on $F$ has zero mean on that
singlet. Its three expectations are invariant under every
rotation. Thus the cross energy has zero expectation and
the least spin-one energy is at most
$\lambda_0(F)+4G_0$. Use (6) with a minimizing output
copy. The map
is one of the fixed local changes in the selection even
when $x=z$. The resulting lower bound is
$4G_0-(\lambda_0(F)+4G_0)$. A violating subsequence is
impossible in both cases. This proves (1).

## 2. A finite separation and a simultaneous bound

For each $\epsilon>0$ there exist finite $s,N_0$ such that
for $N\ge N_0$ and $\operatorname{dist}(B,F)>s$,
$$
     -\lambda_0(F)-\epsilon\le v_N(F;B)\le U(F)+\epsilon.             \tag{2}
$$
Indeed failure for every pair $s,N_0$ gives a violating
sequence with $s,N_0$ tending to infinity. The same constants
work for a finite collection of shapes by taking maxima.

In particular take $F$ to be the six neighbors of a site.
By [six sites (2)–(4)](wilson_static_six_dec20.md) at
**e26e41dd149c0189c6faa9224edabe0741a88cd5**,
$U(F)\le-9/2500$. Choose $\epsilon=9/2500-1/300>0$.
At any $N\ge N_0$ choose $m_*$ translates $F_i$ separated
pairwise and from $B$ by more than the fixed $s$. For
every selection $I\subset\{1,\ldots,m_*\}$,
$$
 \boxed{\displaystyle
 0<\frac{P(B\cup\bigcup_{i\in I}F_i)}{P(B)}
                \le \exp[-N|I|/(300\beta)].}                        \tag{3}
$$
Delete one group at a time using (2) with **all** remaining
groups included in the exterior. The factors telescope,
with no independence requirement and no limit on the number
of steps beyond the geometry. For example, for $B$ empty
use centers on a cubic grid of spacing $s+3$ with
$\lfloor N/(s+3)\rfloor$ choices per axis. The closing gaps
are also at least $s+3$.

## 3. Original holonomies

For $a_l=d_l$ let $Z_A(g)$ be the character series in
[static color (1)](wilson_twist_charge_dec20.md) restricted to
odd labels precisely on $A$, for the temporal holonomy array
$g$. It is a Fourier component under independent site centers,
since the character changes by $(-1)^{l_x}$ on flipping $g_x$.
Thus $Z_A(1)=P(A)$ and $|Z_A(g)|\le P(A)$. For arbitrary
coefficients $|c_I|\le1$ on the nonempty selections,
$$
 \boxed{\displaystyle
 \sup_g\frac{\left|\sum_{\varnothing\ne I\ {\rm selections}}
      c_I Z_{B\cup\bigcup_{i\in I} F_i}(g)\right|}{P(B)}
   \le (1+e^{-N/(300\beta)})^{m_*}-1\le e^{-N/(301\beta)} .}         \tag{4}
$$
The final estimate holds for large $N$ since $m_*\le N^3$
and $\log N=o(N/\beta)$. The same bound holds with products
of equivariant contractions on arbitrary spatial cuts as in
[exclusion §4](wilson_static_exclusion_dec20.md). On each
isotypic block use Schatten Hölder on the multiplicity trace,
and the character bound on the representation. For the
positive trace density on the direct sum over the indicated
selections including $I=\varnothing$, retaining only the
$B$ block and renormalizing changes it in trace norm by
at most twice the right side of (4), by orthogonality.

This estimates a family of parity projections of the true
thermal series. For $B=\varnothing$ the remaining block is
the all-even component. Its value $E$ at identity still
includes separated adjoints, unlike the singlet partition
$Z_1$. The local estimate uses neither a change of spatial
spin nor a bound on the sign of an individual Pfaffian.

[Exact checks](check_wilson_static_exterior_dec20.py) test
the local changes with variable exterior lists, the
spin-one trial, the separation on the torus and the
simultaneous sum.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
