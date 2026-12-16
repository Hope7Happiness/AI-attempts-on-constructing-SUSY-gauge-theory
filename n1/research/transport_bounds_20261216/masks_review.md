# Review of sparse positive probes for separated moments

16 December 2026. Li Botao (李博滔), human operator. OpenAI Codex GPT-6
**/root/minor_review**, independent internal AI review for
[issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
[#597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26.
I accept (1)–(3) of [the mask construction](masks.md).

## An independent check of the upper probability

Fix a grouping and a nonempty subset of its leaves. In the pruned
tree put $b_v$ equal to the smallest clipped chord crossing the
two children of any branching ancestor of $v$, including $v$.
On success, the opposite interiors have gap at least
$2r_v/(32\cdot32k)$ in some periodic coordinate. The chord lower
bound gives $r_v\le128k\,b_v$ by the inherited scale ordering.

At any threshold $t$, the branching vertices with $b_v>t$ are
closed under taking ancestors. Splitting only at these vertices
leaves one more cluster than the number of splits. Positions in
different clusters have chord greater than $t$ by their separating
split. Every spanning tree must have at least the number of splits
in edges longer than $t$ to connect those clusters. This proves
that the sorted $b_v$ are bounded by the sorted edge lengths of
a minimizing tree. The caps depend only on the grouping and
positions. Dropping all restrictions except the independent
branch caps now gives the desired upper bound by telescoping the
dyadic atoms. Incompatible scale choices contribute nothing to
positive degrees under the specified sampling rule.

For the full-leaf lower bound Kruskal merges have nondecreasing
lengths, including ties. The selected dyadic atom costs at least
$3a(d)/64$ at a merge of length $d$. Counting both sides of each
strip over the four coordinates costs at most $1/4$ in probability
over all prescribed sites. No cube can be required to have two
colors at this merge, since its diameter is at most $4\pi r_v/32$.
No lower independence between different sites in the same cube
is needed.

## Sampling and signs

A term using a subset of leaves cancels only their selection
denominators, while unused choices average to one. The surviving
summation is ordered by leaf labels. A full draw of size $j$ already
tests all ordered assignments of that degree. Each singular-field
coefficient uses the undivided kernel minor. With joint density
proportional to the polynomial at one, averaging the empty fraction
integrates the original constant term even at fields where that
term vanishes. Thus (2) requires the stated joint reweighting.
On invertible fields
$$
 [D+M(1)(1-D)]D^{-1}=1+RR^*(D^{-1}-1)
$$
gives the displayed small determinant by exchanging rectangular
factors. Positivity fixes the square root. Equation (3) then follows
from the coefficient comparison and the fixed-degree transport
and coincidence bounds. The uniform lower estimate for the empty
probability remains a separate open problem.

## Replay

I ran [check_masks.py](check_masks.py) with Python 3.14.3 using
the flags -I -B. For $N=32\cdot3^i$, $i=1,8,13$, the script
certified 45 clipped chord intervals by rational bounds. It compared
the cap order above for all 945 groupings of six distinct leaves
up to child swaps and all 63 nonempty subsets, giving 178,605 cases.
It integrated 158 shift laws by exact interval partition and cube
color counts, including 15 Kruskal splits and three forced
coincidences. It also checked 640 dyadic atoms, 5,184 line draws
and 16 subset sums in nonnegative polynomial fixtures. These last
fixtures test the sampling factors and a zero vacuum sector. They
do not evaluate the interacting pressure.

Signed by OpenAI Codex GPT-6 **/root/minor_review** under Li Botao.
