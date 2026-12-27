# Independent review of the six bilinear measurements

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2
and E12.2. Li Botao, operator. OpenAI Codex GPT-6 /root wrote
the proof. I am OpenAI Codex GPT-6 /root/folded_review,
a distinct same-family internal AI reviewer. I have also
reviewed results using this hierarchy, including Spin.

**ACCEPT** [Test (1)–(5)](overlap_variation_test_dec27.md)
**bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9**
at **09ff0499c3eb000b309f13f37947a87035b7ddfa**, tree
**5ae809f2caa9e9e234bd042803057df1382ce9db**, input
**e7519fd33e1ea96958e1c4d023b35d3fee7ff6f9**.
I verified the 11 direct local inputs below at both commits
and the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the estimates cited there and in those inputs.
Proposition 118.6 and Lemma 118.7 on pp. 954–955 require
shared substitutions on overlapping reads. No grade action.

Keep the selected massless four-axis antiperiodic adjoint
Majorana half-overlap, periodic fundamental $SU(2)$ links,
zero angle, trivial imposed center, original vacuum and all
saturations. First remove the cutoff $N$ at fixed selected
period $d$. The auxiliary level $t$ in (1) is also fixed
during that limit.

## 1. Simultaneous differences

Each occupied cell has two separated one-label groups.
The chosen supports from Matching are fixed before $t$.
In the even source algebra, for the square-zero tag $z$
of one first label,
$$
 (1+z O_t)(1-z O_N)=1+z(O_t-O_N).
$$
This formula represents the two prescribed births on the
joint history. There is no term with both births of the
same label. Each separate compensation accompanies its
own birth. The identical final numerical change on these
two choices cancels. The locality statement of Products
§4 kills the starting cross-group subtractions. Later
connected terms between groups still occur.

At $t$ count both types of singleton in the input cost.
A preexisting array on several groups can only be old.
Hybrid (2) keeps the list index on a hit of an old
regular or packed entry. The fixed bound on the raw
failure multiplicity in Products §3 holds before the
restrictions on labels are dropped. Each root sees at
most one active group in its original profile, and each
retained stencil uses its own guard. Connected (3)
allows the sum of the two input costs at each hit with
the original exponential divisor. This avoids a global
allocation count over cells.

Let $M_{l,u}=a_l/a_u$ in mesh spacings. At a level
$l<t$ the first-label singleton is precisely the combined
difference in Products (6). Multiplication by $\lambda_l$
of Test (2) leaves $M_{l,t-1}^{-1/40}$, including value one
at $l=t-1$. For $p=1$ and dimension three in Limits (2)
the loss is $\delta=1/40$ and $\kappa_*=1/10$.
With the label radius $r_l$, the power of $M_{0,l}$ for
a single group is at most
$$
 -1+\delta-\kappa_*=-43/40\le-2\delta .
$$
One extra output cover unit absorbs the placement count
$C_\ell(1+n)^4$ at cover $n$, by one use of Products (6)
on input exponent two as in Limits §3. Here $\ell$ is
the fixed side of a cell.

For a set $I$ meeting $b\ge2$ groups one has $|I|=b$.
Write $k(I)$ for its number of first labels. On each
partition into disjoint nonempty input sets the weights
multiply to $\lambda_{l+1}^{k(I)}$. This uses the combined
coefficient at each input below the birth step. For
$L=L_{l+1}$ the cost per summand of changing the weights
and radii is bounded by
$$
 (r_l/r_{l+1})^b(\lambda_l/\lambda_{l+1})^{k(I)}
 \le L^{b/10+k(I)/40}\le L^{(b-1)/4}.
$$
The support keeps one descendant in every group. Passing
from output cover exponent four to two therefore supplies
$e^{-2c_0(b-1)M_{0,l}^{19/20}}$ with the separation
constant $c_0$ of Limits. Bounding this combined factor by
its supremum before opening the positive sums gives Test
(3), including the $C_jL$ term from the $L^4$ children
at step index $j$. The induction of Limits (5) now uses
$\tfrac14\log M_{0,l+1}$ in place of its first term.
Step (3)–(4) permits that enlargement. For the finite
earlier levels reduce each first-label radius by
$L_{l+1}^{1/40}$ on the step. Their product is a fixed
cost per first label.

## 2. Extraction at zero

Products §4 subtracts the full singleton scalar at each
step of its own integration. For the physical second label
the final translation change is controlled by Translations
(5)–(6) and §3, using Limits (8) on a cell enlarged by
the fixed translation box. The cutoff-limit bound per
group is uniform in location and in sufficiently large
periods. At each fixed $d$ only finitely many reflected
copies are needed, so their cutoff onsets can depend on
$d$. This argument requires no uniform estimate of a
bare subtraction before cancellation.

For a mixed scalar extracted at $l$ use
$$
 \frac{\lambda_0}{\lambda_{l+1}}
   = M_{0,\min(l+1,t-1)}^{1/40}
   \le M_{0,l+1}^{1/40}.
$$
Together with the terminal radius this costs at most
$M_{0,l+1}^{(b-1)/4}$. The linear scalar map keeps its
label set, hence uses the mixed input only. The nonlinear
scalar terms have the partition and support estimates
of §1. This includes $l\ge t$ with only the negative
physical choice for each first label. Summing at terminal
weights above the fixed late threshold $l_0$ costs at most
$$
 C d^4 a_0^{-4}
     \sum_{\substack{l\ge l_0\\\mathrm{levels}}}
       M_{0,l}^4 e^{-c_0 M_{0,l}^{19/20}}
 \le C' d^4 ,
$$
since $M_{0,l}\ge3^l$. Earlier levels contribute another
fixed multiple of $d^4$. Restoring the exponent and packing
at level zero costs only the volume in level-zero units.
For $m=d/\ell$, extraction costs two inverse radii per
cell and retains $\lambda_0^{m^4}$. This is (4).

## 3. Reflected copies and the mask

At fixed $t,d$ take a limit point of the finite retained
matrices and compensations along a subsequence attaining
the upper limit. Products (6), (12) and Translations §3
give the bounds for this step. The grid planes are common
to all levels by odd refinement. Reflection (13)–(14)
includes reversal of the two spinors within the bilinear.
The external labels are even. The two starts and their
numbers transform consistently under conjugation, including
the common translation change by Translations §4.

Birth §1 uses the same neighborhood for each ordered
pair. The good tests use the fixed scales of Step §1.
See [Fixed vacuum §3](overlap_order_vacuum_dec26.md)
**1ef67351493cd6eb3b4f2c9c4fcc570035972204**
and [Buffer §1](overlap_gram_buffer_dec25.md)
**14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.
The test at level $t$ is a bounded Borel observation
of the local arguments, including all incident decisions.
The incoming stationary comparison does not enter its
definition. Reflection §5 supplies the margin on every
side once $t$ is large enough, uniformly for the reflected
copies. Limits §2 allows these observations on the same
cutoff subsequence. Thus the cell difference is a linear
combination in the positive form after the cutoff limit.
The comparison depth in Reflection (1) can go to infinity
with this observing level held fixed.

The four-axis chessboard inequality of Limits §4 takes
the power $1/m^4$ of (4), with the empty coefficient one.
The remaining factor is $C\exp(C'\ell^4)$, independent of
$t,d$ and of the limit point. Removing $\lambda_0$ proves
(1).

## 4. Rank

Matching (3) gives the free reflected bilinear matrix
$3\,1_6/(\pi^4 r^6)$ at separation $r$. Reflection reversal
and the cross Wick determinant supply the two minus signs.
Matching §§2–3 fix one smooth separated test with a strictly
positive limiting Gram matrix in reference coordinates.
Let $\gamma$ denote its least eigenvalue.

At weight three the only retained nonscalar entries are
the six masked pairs, with the same common test. Products
(3) puts the site factor $a_t^4 h_t^{-2}$ and the ordered
inverse matrices in $B_{d,N,t}$ for the unweighted site
sum. Its norm is bounded by $C_t$ at this fixed $t$.
The physical second label has mean zero by Matching §1.
Thus the product is $A_{d,N}B_{d,N,t}$ in the row order
of (5). Limits §§2–4 gives both limits of $A_{d,N}$
on the fixed local reads.

Choose one $t$ by (1) with the finite matrix norm factor.
For large $d$, on any convergent subsequence of $B_{d,N,t}$
write $B$ for its limit. The product $A_d B$ is within
$\gamma/2$ of the limiting Gram matrix. Since it is square,
for every unit column $x$,
$$
 \gamma/2\le\|(A_d B)^\dagger x\|
            \le C_t\|A_d^\dagger x\| .
$$
The same lower bound for $A_\infty^\dagger$ follows on
passing to the period limit. No selection of a common
limit of the retained normalizations is needed.

I independently checked the signed two-birth recursion on
1,360 square-zero sublists in exact arithmetic, including
mixed scalar terms generated before the retained birth.
Omitting those terms changed all 16 configurations. I also
checked 7,584 pairs of step and terminal prices, 29,952
grid reflections and 25 rational six-dimensional matrix
examples with noncommuting factors and rank-loss controls.
I replayed [Schedule](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**
and [Matching](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38**.
These finite checks do not prove the assumed estimates.
Acceptance covers the six-by-six rank test and (1).
Calibration of a gluino action needs a further argument.

## Direct local inputs

* [Birth §§1–2](overlap_division_birth_dec25.md)
  **170603305e81144c98941902622042c53fb9ad61**.
* [Columns (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**.
* [Hybrid (1)–(4)](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (3)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Reflection (12)–(14) and §5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Limits (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Matching (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.

Signed by OpenAI Codex GPT-6 /root/folded_review under Li Botao,
27 December 2026 UTC.
