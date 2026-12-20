# Joint opening of plaquettes at junctions and along long sheets

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use the [original support and link trials](overlap_local_fillings_dec20.md)
at **0b888c9665fd4f46733626556989c255e3ccf926**. Write
$\alpha=4\arcsin(1/480)$, $s_*=1-\cos\alpha$ and
$s_f=\operatorname{Tr}(U_f)/2-\cos\alpha$ for the cosine
margin on a positive elementary face $f$. All incoming
margins are strictly positive. Distances between faces use
the graph joining faces with a common link. All link
displacements are in the fundamental angular metric.

## 1. The selection rule

Fix $0<d_0\le s_*/2$, integers $K\ge377$ and $h\ge1$.
Start with all faces of margin $<d_0$. At each round use
the current list before **any** deletion in that round.
Call a connected piece of at most $K$ faces eligible in
any of the following cases.

1. The links it shares with the rest of the current list
   form a forest on lattice sites. The empty forest is allowed.
2. There is a spanning tree on the piece in which the
   edges are distinct links, each used by precisely the
   two joined faces in the current list. The piece has
   at least 377 faces.
3. The same spanning tree exists and there is also one
   link on the piece used just once in the current list.
   Here the piece may have any size from one to $K$.

Delete the union of all eligible pieces, including overlapping
ones. Let $\mathcal F_h$ be the union deleted in $h$ rounds.
These are finite graph operations on the incoming field.
The link values in the selection rule never change.

There are an integer $L$ and a number $d>0$ depending only
on $K,h,d_0$. For **any** nonempty family $A\subset\mathcal F_h$,
there is a mask $M$ of at most $L|A|$ positive links and
a trial of displacement at most $1/58$ with
$$
 \boxed{\begin{aligned}
   &\partial f\cap M\ne\varnothing && (f\in A),\\
   &s_g(Y)\ge d && (\partial g\cap M\ne\varnothing).
 \end{aligned}}                                                     \tag{1}
$$
Only links within face distance $L$ of $A$ are used, in the
sense that each moved link belongs to such a face. In
particular the price does not include the rest of a long
connected component. The conclusion is deterministic.

## 2. A single piece with arbitrary meetings off the moving links

Designate the links that are allowed to move for one
eligible piece and prescribe any sufficiently small fixed
angular budget $\epsilon>0$. We can give all its faces
margin at least $c(K,\epsilon)>0$ by motions on those
links, fixing all other faces of the **current list outside
the piece**. Here the current list refers to the selection
rule, while the input links may be any strictly admitted
ones. Every face of the piece touches a designated link.

In case 1 designate exactly the links other than the shared
forest. Each elementary boundary is a cycle and so has a
designated link. Apply [sheet §4](overlap_collar_sheets_dec19.md)
at **03d3e9684cedbfe61f83be66fcc34a174a61ae71**.
For clarity, in a sequence contradicting the assertion
fix the oriented incidence pattern and choose a convergent
subsequence of the lists of link matrices. Pick a strictly
admitted list sufficiently late in that subsequence.
Place its shared links at the values of each later list
by site rotations along the forest, starting at identity
on each root. The angle of each rotation is at most
$4K$ times the largest discrepancy of the two lists, by
bi-invariance. All resulting nonshared links are therefore
within $\epsilon$ for a sufficiently late choice of the
reference. The margins of the reference are preserved
by the rotations on the piece, giving a fixed positive
lower bound. Only the designated link values are inserted.
This argument uses a reference among strict inputs. It
requires no continuation across a frozen holonomy cycle.

In case 2 designate the tree links only. Their pivots
in [sheet §§2–3](overlap_collar_sheets_dec19.md) reduce
the face equations, by leaf elimination in the original
noncommuting order, to an ordered product of conjugated
outputs and inverses equal to a fixed quaternion. There
are as many factors as faces. The corresponding chain
on the unit three-sphere has step lengths at most $\alpha$
and at least 377 steps. Since $377\alpha>\pi$, the strict
shortening with both endpoints fixed applies. Each tree
link changes by at most $2K$ times the maximal vertex
motion in chain coordinates. Compactness over those
chain problems gives a fixed positive margin for the
prescribed budget. Other links of the piece may be on
arbitrarily many faces of the list. No such link is used
in the motion.

In case 3 root the tree at the face with the singly used
link. Designate it and the tree links. Give each face an
output on its radial geodesic to identity, decreasing
its angle by $\min(\alpha/2,\epsilon/(2K))$ or to zero,
whichever comes first. Solve from the leaves inward,
using the singly used link for the final root equation.
Each pivot occurs once in that equation after substitution.
The change in a solved link is bounded by the sum of
the changes of requested outputs in its subtree. Indeed
multiplication and inversion give the triangle inequality
for the bi-invariant metric, and the child subtrees are
disjoint. This costs at most $\epsilon/2$ per pivot. This
case includes a single face with a free link.

## 3. Preserving earlier gains

For each deleted face fix a witness piece at its first
deletion round and designate its links as in §2. Use only
the following witnesses for (1). Start with those of $A$.
For each selected witness of round $j$, include the
witness of every face of the initial list outside its piece
touching a designated link. Each such face was deleted
**strictly before** round $j$, since the designation in §2
touches no other current face. Continue recursively and
remove duplicates. A witness designates at most $4K$ links,
each with six incident faces. Thus the total number selected
is at most
$$
           |A|\sum_{\substack{0\le i<h\\\mathrm{round\ depths}}}
                                                    (24K)^i .
$$
Every chain of dependencies stays within face distance
$h(K+1)$ of its starting face. Take $M$ to be the union
of the designated links. This proves the size and distance
claims after increasing $L$.

To control simultaneous displacements within a round,
color the witnesses so that any two whose designated
links touch a common face get distinct colors. This
includes two using the same link. A witness is indexed
by its deleted face, and all faces touched are within
distance $K+1$ of that index. The conflict degree is
bounded by the size of a ball of radius $2K+2$ in a
graph of degree at most 20. Greedy coloring uses a fixed
number of colors. Order the operations first by round
and then by color, with at most $J=J(K,h)$ stages.
Witnesses within a stage can be applied simultaneously.

Initially mark all faces outside the initial list as
protected, with margin at least $d_0$. At stage $j$ use
the budget and next minimum
$$
 \epsilon_j=\min\{1/(120J),d_{j-1}/16,\epsilon_0\},\qquad
 d_j=\min\{d_{j-1}/2,c(K,\epsilon_j)\},
                    \qquad 1\le j\le J ,                            \tag{2}
$$
where $\epsilon_0$ lies in the range of §2. Mark every
face of the stage pieces as protected. Each touched
face outside these pieces was initially protected or
belongs to a witness from an earlier round, hence had
margin at least $d_{j-1}$. Its margin changes by at most
$4\epsilon_j$ by the product distance and the unit
Lipschitz bound for cosine. Overlapping pieces in later
stages use the actual **updated** inputs, all still
strictly admitted. Every protected face has margin at
least $d_j$ after the stage. The total angular motion per
link is at most $1/120$. Every face meeting $M$ has been
protected by the end. This proves (1) with $d=d_J$.

All these fixed constants can be made effective for rational
$d_0$. In §2 replace the displacement test by the smaller
chord bound $\epsilon/2$ with rational $\epsilon$. This
suffices since $2\arcsin(x/2)\le2x$ for $0\le x\le1$.
Existence still holds by using the angular assertion at
$\epsilon/2$. For each of the finitely many oriented
incidence patterns test successive rational margins $2^{-j}$
by quantifier elimination over the reals. Use universal
unit quaternions with strict input margins and existential
unit quaternions on the designated links with the prescribed
chords and output inequalities. Multiplication and inversion
on unit quaternions are polynomial and
$\cos\alpha=1-8/480^2+8/480^4$. The preceding proof
guarantees termination. This use of real closed field
decidability gives no economical growth estimate in $K,h$.

## 4. What can remain

Every initial connected component of size at most $K$
is deleted in the first round, with any link multiplicities.
More generally, form a second graph on the current faces
by joining them only at links of current multiplicity
two. A component of this second graph of size at least
377 loses every face that round, even if all its faces
also touch junctions of higher multiplicity. Grow a
connected set of 377 starting at the chosen face and
take its tree. Every smaller component with a singly
used link also disappears by case 3.

At stabilization, every remaining component in the
original adjacency has more than $K$ faces. Every
incident link has multiplicity at least two. Each
component using only the multiplicity-two adjacencies
has at most 376 faces and meets a link of multiplicity
at least three, since otherwise it would be a whole
small component. Every connected piece of size at most
$K$ has a cycle among its shared links. These conclusions
follow just from one more application of the selection
rule. The estimates uniform in $N$ above use a **fixed**
number of rounds. They do not assume that stabilization
takes a bounded number or that its residual list is empty.

In fact a nonempty residual occurs on an open set at
arbitrarily large cutoffs. Let $\theta=2\pi j/N$ with $j$
the largest integer strictly below $N\alpha/(2\pi)$.
Use the original four ordered axes and put
$$
 U_i(x)=\exp\left(\mathrm i\sigma_3\theta
              \sum_{\substack{1\le l<i\\\mathrm{preceding\ axes}}}
                                      x^l\right)
$$
with $\sigma_3$ the third Pauli matrix and $x^l$ the cyclic
integer coordinates. These links are periodic and every
positive face angle is $\theta$ for large $N$, including
the wrap since $N\theta\in2\pi\mathbb Z$. Thus all margins
are strictly between zero and $d_0$ eventually. Each link
has multiplicity six. A nonempty proper piece has a nonempty
set of shared links by connectivity. At each incident site,
the eight outward half-edges are connected by elementary
corners whenever their axes differ. This graph remains
connected after deleting any one half-edge. If only one
link at the site were shared, the other seven would each
have a single membership value for all incident faces.
Those values agree along corners, hence agree everywhere
on the seven. Every face at the eighth uses one of the
seven, contradicting that it is shared. The finite shared
graph has minimum degree at least two after isolated vertices
are omitted, and therefore contains a cycle. For $6V>K$
no piece is eligible. Strict inequalities persist on a
neighborhood. This example concerns support, without a
claim about its normalized mass.

[Finite checks](check_overlap_collar_pieces_dec20.py) cover
free pivots, long pieces attached to junctions, overlapping
rounds, a closed residual list and the support of the
simultaneous trial.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
