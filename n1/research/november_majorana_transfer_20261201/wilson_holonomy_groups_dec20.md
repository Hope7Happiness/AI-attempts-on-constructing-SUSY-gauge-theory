# The Coulomb upper bound for finitely many Wilson charges at arbitrary positions

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**2723903ba33b75e43ae681bba77096e6dc7b3405**.

## 1. Separated sites

Keep [the rate and spin comparisons (1)–(8)](wilson_holonomy_pairs_dec20.md)
at **f7ac33617525b3610aeb04065abb9d1d81d6a862**. Thus the
thermal $N^4$ lattice has periodic gauge links, antiperiodic time
and at least one antiperiodic spatial direction, real
$m\in J\Subset(-1,\infty)$, $h=1/\beta=g^2/4$ with
$\beta/\log N$ in a compact positive interval, the negative
Majorana exponent and original charge divisor. Use the original
multiplicity traces and the signed vacuum at those same signs,
$$
      v_N(l)=(Nh)^{-1}\log(Z_l^\eta/Z_\eta).
$$
For $n$ fixed positive doubled spins $k_i$ at mutually diverging
cyclic distances, with $G_0$ the counting Green function at zero
and $C_k=k(k+2)/4$, we prove
$$
          \boxed{\displaystyle
       \limsup v_N(l)\le-2G_0\sum_{i\ {\rm slots}}C_{k_i}.}         \tag{1}
$$
No rate of divergence, common direction or comparability of
distances is needed.

Pass to subsequences with limits, allowing $-\infty$. Use
$D=\lim v_N(l)+2G_0\sum_{i\ {\rm slots}}C_{k_i}$ as in the pair
comparison, with $D=0$ for the empty list. The assertion is
$D\le0$. For $n=1$ it is (8) there. For $n\ge2$ assume the result
for all shorter lists. Let $a$ be the supremum of the positive
part of $D/|l|$ over **all** choices of the $n$ fixed labels and
sequences, $|l|=\sum_{i\ {\rm slots}} k_i$. By (3) there
$a\le3G_0/2$. Suppose $a>0$.

Use only the same antiperiodic spatial axis for every reflection.
Pass to subsequences with fixed parity of $N$ and fixed signs.
We can move individual sites by bounded displacements without
changing $D$ by §1 of the pair comparison. In particular, after
selecting the two half lists of a cut, we may put any point
within bounded distance of its boundary at **any fixed feasible**
positive distance inside the same half. This never brings the
originals together at bounded cyclic distance. All other points
may be left where they are.

## 2. The counts in a reflection

Use a gap plane and the opposite gap or site plane. There are no
occupied sites on the planes in the following applications. Let
$r$ of the original sites lie in one open half. Its reflection
gives $2r$ sites. After extraction let $s$ of the $r$ originals
be at bounded axial distance from one of the two planes and let
the other distances tend to infinity. Replace the $s$ bounded
mirror pairs by single spins using (5) of the pair comparison.
That formula and (4) there give the upper bound on $2D$ by the
sum, one maximum in each half, of
$$
      D_{\rm out}+\sum_{\rm bounded\ mirror\ pairs}2G_d(2C_k-C_j). \tag{2}
$$
Here each replacement selects $j=0,2,\ldots,2k$ and $d$ is the
distance of the original to its mirror. The output sites diverge
mutually, the output count is at most $2r-s$, and its label sum
is at most twice the input label sum in that half. The count falls
further by one for each $j=0$. In particular there is no uncounted
interaction between opposite halves. They occur in separate traces.

At any step where no prescribed value of $d$ is needed, the sum
of the corrections in (2) can be made at most any given
$\epsilon>0$ in both halves together. Indeed only finitely many
fixed labels occur in that step, and $2G_d(2C_k-C_j)\le4G_d C_k$.
Move the indicated points inside their halves to sufficiently
large **fixed** distances, keeping the assigned gap or site plane.
Use odd $d$ at the former and even $d$ at the latter. These
distances still give bounded pairs in the cutoff limit, even if
they depend on $\epsilon$. Take the cutoff limit before decreasing
$\epsilon$. Unbounded distances from the planes are unaffected.

## 3. Lists already symmetric in the chosen direction

Suppose $n=2p$ and the sites are $p$ mirror pairs with equal
labels about some cut, with every point diverging from both planes.
Each half then has label sum $|l|/2$. Slide both planes together
in the positive axial direction by an integer number of steps up
to just before the first point would meet or cross a plane.
Explicitly, take the least forward distance to a point from either
plane, rounded up and decreased by one. It is nonnegative eventually.
Every site stays in its original half and at least one is now at
bounded distance from a plane. Thus one half in (2) has at most
$n-1$ outputs and the other at most $n$. By induction and the
definition of $a$, making the corrections small as in §2 gives
$$
            2D\le a|l|+\epsilon,\qquad D\le a|l|/2 .               \tag{3}
$$
No symmetry is required after this slide.

Suppose $n=2p+1$ and $p$ such pairs are accompanied by one
further spin $k$ at bounded distance from one plane. The point
can lie on a site plane initially. Move it to the first half
at mirror distance $d$ given by pair comparison (6), with the
parity prescribed by that plane. Only this pair has bounded
separation after reflection. Write $K$ for the sum of the labels
of one member of each of the $p$ distant pairs, so $|l|=2K+k$.
Reflect about the given cut. On the side missing the extra point
the $2p$ outputs contribute at most zero by induction. The side
containing the point has at most $n$ outputs with sum $2K+j$
after the one replacement. By (2) and pair comparison (7),
$$
 \begin{aligned}
  2D&\le 2aK+\max_{0\le j\le 2k}
                        [a j+2G_d(2C_k-C_j)]\\
    &\le 2aK+(2-1/144)a k
     \le (2-1/144)a|l| .
 \end{aligned}                                                       \tag{4}
$$
Both (3) and (4) supply the common strict bound
$D\le(1-1/288)a|l|$.

## 4. An arbitrary list

We detail the choice of a balanced cut even with ties, antipodal
points and odd periods. On the continuous coordinate circle of
circumference $N$ consider the open semicircle $(t,t+N/2)$.
For this geometric selection alone perturb the $n$ projected
positions individually by less than $1/10$ so that all $2n$
entry and exit times are distinct. At generic opposite times
the counts sum to $n$, and each jump has size one.
For $n=2p+1$ there is a jump from $p$ to $p+1$. Use the split
just after that jump and distinguish the entering point, assigned
to the larger side. For $n=2p$ there is a jump into $p$, since
the count is nonconstant and opposite counts sum to $2p$.
Distinguish the point at that jump on its assigned side. In
both cases the distinguished point is at a boundary in the
one-sided limit.

Round the first plane at the chosen jump time to a nearest
half-integer and use the opposite plane exactly $N/2$ away.
Restore the integer sites. Every point now on a plane or in the
wrong half was within one step of that plane before rounding.
Move just these points to the nearest integer strictly inside
their assigned half, with bounded tie choices. The distinguished
one is within bounded distance of a plane. This implements the
geometric split by bounded moves of actual static sites.
Take subsequences to stabilize the assignments and the bounded
offsets, sending all other offsets to infinity in distance from
both planes. Apply §2 with total correction at most $\epsilon$.

For even $n$ both halves have $p$ sites and at least one half
has a bounded pair. Thus both output counts are at most $n$.
Any output of size $n$ must have had no bounded pair. It is
exactly the paired list of (3). For odd $n$ the smaller half
gives at most $2p=n-1$ sites. The larger half has a bounded
pair, hence at most $2(p+1)-1=n$ outputs. Equality requires
exactly one bounded pair with nonzero output and all remaining
pairs diverging from both planes. This is precisely the list of
(4), since the replacement site is within bounded distance of
its plane. Each application of (3),(4) is to an output sequence
with its own limiting rate. Finite choices allow simultaneous
extraction. If an output has fewer than $n$ sites use induction.

In total the two output label sums are at most $2|l|$, so
$$
       2D\le 2(1-1/288)a|l|+\epsilon .
$$
The bound survives $\epsilon\downarrow0$ for every list.
Taking the defining supremum contradicts $a>0$.
This proves (1) by induction.

## 5. Returning to the original positions

For any fixed number of fixed spins, let $H$ be the sum of the
Coulomb operators of the fixed groups in [pair comparison §1](wilson_holonomy_pairs_dec20.md),
acting on their tensor product. Then
$$
                   \boxed{\displaystyle
               \limsup v_N(l)\le-\lambda_{\min}(H).}               \tag{5}
$$
Indeed apply (2) there to each group. For the resulting list of
mutually diverging total spins the added $2G_0 C_k$ terms are
canceled by (1), with the empty list giving equality zero.
Maximizing over the remaining total spins gives minus the sum
of the least group energies. Only a fixed site list is needed
in each intermediate comparison. One may also take finitely
many coincident slots by decomposing at each site. The sum of
multiplicities is bounded independently of $N$ and $H$ uses the
sum of the generators at that site, giving the same minimum over
the irreducible decompositions.

On any subsequence where every group has a singlet at its least
energy, equality holds in (5) as a limit. Take the all-singlet
choice in the successive rate formulas to end at the actual
vacuum. These claims do not assert a single-site lower bound for
a nonsinglet or removal of a change of spin divisor.

[Exact checks](check_wilson_holonomy_groups_dec20.py) cover balanced
cuts, reflection counts, both types of symmetric lists and the
loss factors in the induction.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
