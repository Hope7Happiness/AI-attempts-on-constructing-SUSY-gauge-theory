# Dissemination along time without a prescribed partition

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Output [this directory](./). Input main
**ec9bb9bec9351cb8e80a39c450b5e7d533bb1683**,
map 1.11.0, ledger **49c1b7b4a53fee34f25610a498d6141cf4ab53c0**,
assessment **74480f7f61baaab6f738fbcb93623d0b65e07c09**.
Use [the acceptances](../../milestones/catalog.md) and
[obstructions G22, G28 and G32](../../milestones/obstructions.md).
Begin with [November Lemma 124.1, pp. 1003–1004 and
Lemma 125.1, pp. 1007–1011](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
The missing estimate in [rows (2)–(3)](overlap_volume_rows_dec25.md),
blob **ffe33e7ad09103765397f2bcc7b078e35dde63e4**,
is summability in the number of slots. The power five
in the exponent there prevents summation even with
one factorial in the denominator.

Keep [the thermal fit](overlap_volume_target_dec25.md) throughout,
including the single adjoint Majorana half overlap at zero
bare mass, the physical plaquette law, equal periods and
all original saturation sectors. Use the paired comparison
with its own fitted numbers. Only its time axis will
be reflected.

## 1. A finite inequality

Write $n=2P$ for the number of time sites.
Use cuts immediately before sites $p$ and $p+P$
on the circle of integers modulo $n$. Let $m(t)$
count the marks of a word $W$ at time $t$, with
total $m$. A copy retains the entire list on
its slice up to reflection and reversal. Fix
a positive integer $B$. A cut is usable when
neither of the intervals
$$
                 [p-B,p+B),\qquad [p+P-B,p+P+B)
$$
contains any mark. Take intervals of integer sites
on the cover and their images on the circle.

Suppose a finite class contains both reflected
doublings at every usable cut. Its absolute readings
$\Phi$ are nonnegative, with $\Phi=1$ for an empty
word, and satisfy at such a cut
$$
       \Phi(W)^2\le\Phi(W_+)\Phi(W_-).                              \tag{1}
$$
Here $W_+$ repeats the half $[p,p+P)$ in reverse
reflected order on its complement, and $W_-$ does
the same for the other half. Suppose all words
with at least $n/(32B)$ **occupied times** have
$\Phi(W)\le A^m$, $A\ge1$. Then the same bound
holds on the full class.

Indeed, if the conclusion fails choose a nonempty
word maximizing $\log\Phi(W)/m$, and among these
choose one with largest $m$. Zero readings can be
omitted. The two new counts at any usable cut sum to
$2m$. By (1) and maximality every nonempty child
has the maximizing quotient. Neither count can
exceed $m$, so both are $m$. Thus at each usable cut
$$
                \sum_{\substack{p\le t<p+P\\\mathrm{times}}}
                              m(t)=m/2 .                            \tag{2}
$$
Both children in turn satisfy (2) on their own
usable cuts.

Let $E$ be the set of usable cuts of this word.
By hypothesis fewer than $n/(32B)$ times are
occupied. Each forbids at most $4B$ cuts, so
$|E^c|<n/8$. Define an $n$-periodic real sequence
$F$ by $F(0)=0$ and
$$
                      F(t+1)-F(t)=m(t)-m/n .
$$
The sum around the period vanishes. Equation (2)
gives $F(p+P)=F(p)$ on $E$, which is invariant
under adding $P$.

For $p,p+q,p-q\in E$ and $0\le q\le P$, use
the doubled first half from $p$. Its cut at
$p+q$ is usable. In the original half the
two neighborhoods are covered by those at
$p+q$ and $p+P-q$. Their reflected parts use
these same neighborhoods, including when a
neighborhood crosses either join.
The change of the half-count from $p$ to $p+q$
removes $[p,p+q)$ and adds the reflected image of
$[p+P-q,p+P)$. By (2) on this child,
$$
       F(p+q)-F(p)=F(p+P)-F(p+P-q)=F(p)-F(p-q).                    \tag{3}
$$
By periodicity and symmetry in $q,-q$ this
holds at every residue with the three cuts usable.

Choose $p$ maximizing $F$ on $E$. For every
$u\in E$ with $2p-u\in E$, equation (3) forces
$F(u)=F(p)$. There are at least $n-2|E^c|>3n/4$
such $u$. Two are adjacent on the circle.
The first of these is usable, so $m(u)=0$.
Yet $F(u+1)-F(u)=-m/n<0$, a contradiction.
This proves the assertion even with unequal
multiplicities on the occupied times.

## 2. Application to the paired integral

Take $n=n_j=n_0dL^j$ and use [the buffered transfer](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.
At each level-$j$ site $v$ take the signed sum
over three colors of the two ordered partners in
one chirality $\sigma$ from
[sites §1](overlap_division_sites_dec24.md),
blob **7f037e7b00c8360ffa27dfb527c7d95d375278cd**,
now on the centered level-$j$ letters. Count a
single such sum as one mark. Allow multiplicity
up to three separately in each chirality and
no restriction in space. Fix an upper bound $K$
on the total slice multiplicity. Use $B$ above
the fixed margin of buffer §1 by two.

Use $\Phi$ equal to the modulus of the normalized
comparison reading in [plane (1)–(6)](overlap_gram_plane_dec25.md),
blob **c278ff8605df25b6f17d1f8dacf7f1de356e0ef6**.
The operators are even singlets. The reflection
exchanges the two chiralities by a unitary map on
the spin pairs. Its alternating square between
these two-dimensional spaces has modulus one.
The order reversal, the two chiral signs, the
field-order conversion and the two seam signs
can only change a common phase. This uses the
same color contraction at every site, as in
[current §1](overlap_gram_current_dec25.md).
Thus it suffices to take the finite class of
all arrays at these multiplicities, discarding
overall phases. The reflected half products use
the same joint samples, also on overlapping
stencils in one half. The gap at a usable cut
gives (1) by buffer (1) and plane (6). The
positive denominator here is the vacuum of
that same comparison. No factor involving a
spatial vacuum quotient appears in (1).

One can restrict all slices to any fixed
transverse set, or require any fixed bound on
the number of marks above every prescribed
spatial subset on **each** slice. Both
restrictions are preserved in (1).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
