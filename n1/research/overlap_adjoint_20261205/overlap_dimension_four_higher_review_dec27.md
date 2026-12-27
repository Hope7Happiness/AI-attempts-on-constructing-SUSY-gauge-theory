# Scientific review of the finite probe calibration through dimension four

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Planes, Flow, Inverse,
Tuning, Sectors and Unequal.

**ACCEPT [Higher §§1–5, (1)–(11)](overlap_dimension_four_higher_dec27.md)**
at **b448f04f8c820d78d8810906af272f5c8cb17be9**.
All nineteen direct inputs agree on disk and at
**09ad1dfc25af16aac09c7ba55b032a1cfa9213dc**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use the stated adjoint estimates and the hypotheses of
§§7–16 and 118–120, in particular Proposition 118.6 and
Lemma 118.7 on pp. 954–955. Retain massless adjoint Majorana
overlap, periodic fundamental $SU(2)$ links, antiperiodic
spin on all four axes, zero angle, trivial imposed center,
all saturations and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

## 1. Initial bounds and projection

Use [Separation (1)](overlap_dimension_four_separation_dec27.md)
**cacbe29b11589ba46b46b6a466c998cac785a9ef**
once per surviving pair after all block derivatives.
[Batches §5](overlap_dimension_four_batches_dec27.md)
**ba74552ecbb592d43686ca57ebbec53f13af80ee**
distinguishes the multiplicity per original crossing
pair. The starting point here is [Volume §§5–6](overlap_dimension_four_volume_dec27.md)
**3c92ee439af322716b14d5bf81bbfe63c4451c87**
with [Tuning (9)](overlap_dimension_four_tuning_dec27.md)
**1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**
and [Numbers (6)](overlap_dimension_four_numbers_dec27.md)
**8e8a8195463204d1f36d2e93d6d8deba526de73f**.
A fixed admissible change acts on both terms of the
difference. With output dimensions $\Delta'_B$ and
derivative orders $k_B$ of the inner field blocks, use
[Stencils (5)](overlap_dimension_four_stencils_dec27.md)
**8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**.
For an outer field of dimension $w$ or a number at
$w=0$, with $k'$ more derivatives, the power before
losses is bounded by
$$
 4+\sum_{\substack{B\\\mathrm{field\ blocks}}}(\Delta'_B-4)-w-k'
 \le w_A-w-\left(k'+\sum_{\substack{B\\\mathrm{field\ blocks}}}k_B\right).
$$
The derivatives on a grouped argument act on its
whole test. Numerical exponents add under composition.

By [Planes (1)–(3)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**,
$\mathcal N_2\cap\mathcal L=0$ and
$\mathcal L\subset\mathcal U_4$. The only possible
null projection at a multiple block has $w_A=4$ and
normal order zero. It kills the entire lower part,
including all tangential bilinear coordinates. Thus
$|\pi v_A|\le C|(v_A)_4|\le C_\epsilon M^\epsilon$
even when its undifferentiated bilinear before projection
costs $C_\epsilon M^{1+\epsilon}$.

## 2. Symmetry of the target

Use [Null operators (4), (7), (12)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
for the chosen target, with its unchanged singletons.
By Proposition 1 the conjugated vector at degree zero
is still $\xi_{n,f}$, and the field contacts $X_{n,f}$
start at degree one. Evaluating at zero sources fixes
$b_{n,f}[0]=\nu(n)\int f$ with the actual mean.
This is the uncentered convention of
[Contacts §§1–2](overlap_full_action_contacts_dec26.md)
**8bfeb1bac0f827d795692e19a75b7237e6197959**.
With one summand in (7), differentiation gives
$$
 e^{-s}\frac{d}{dt}\big(e^s Z[\Sigma]\big)
   = b_{n,f}[\Sigma] Z[\Sigma]
        -\partial_{\xi_{n,f}}Z[\Sigma]
        +\partial_{X_{n,f}[\Sigma]}Z[\Sigma]=0 .
$$
The sign agrees with [Flow (2)](overlap_dimension_four_flow_dec27.md)
**1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
[Inverse (3)–(5)](overlap_dimension_four_inverse_dec27.md)
**61e94acd67b5cf80edba0475679ed38182c2cc8e**
uses the reverse vector change and centered means.
Here the change at degree $l$ is $-\xi_{n_A,f_A}$
and the added number is $+\nu(n_A)\int f_A$.
Each contributing distinguished block is even. The source in $f_A$
consumes $l$ positions, so the ordinary argument at
degree $j$ in the recursion uses degrees at most $j-l$.
This gives polynomial dependence on $t$. Every fixed
coefficient of the inner maps costs $C_\epsilon M^\epsilon$
by dividing the loss over the finitely many factors.

In (8) the entire error is evaluated on these inner maps.
Only they and their numerical exponential multiply the
previous error. The discarded null is never treated as
zero on a test differentiated before the pair cutoff.

## 3. Recovery of each coefficient

The probes in Planes §3 isolate the normal index since
$\partial_u^\alpha(u^\beta\chi(u)/\beta!)|_{u=0}=\delta^\alpha_\beta$.
Use [Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
for lifting derivatives on successive diagonals.
A tangential derivative acts on the common profile.
Its integral vanishes in the numerical coordinates.
Connected tests separate the field complement and
the identity test then separates the number. This
gives the invertible uncentered matrix $P$.

At degree $l$ every proper term is known. A block
using the full active list has no other active input
and its pair factors with the probes are one. Thus
(9) subtracts the current reference column with error
exactly $P^{-1}$ applied to the tested whole difference.
For $m$ odd active labels, $n$ odd exterior labels and
$p=m\bmod 2$, the relative conversion is
$$
 (-1)^{\binom{m+n}{2}+\binom{p+n}{2}}
     =(-1)^{\binom m2}.
$$
This is [Comparison §2](overlap_dimension_four_comparison_dec27.md)
**059e53b25251c0012c822f718b9d97aac76d3d14**.
It includes the minus sign for two odd inputs. With
[Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
the reversal and conjugation act on the entire list.
The barycenter is fixed by permutations. For the
allowed symmetries all transported references agree
on proper blocks and obey the tested bound. Apply
the inverse transport to each comparison before
averaging. This controls the averaged solution
without asserting each original probe equality.
The low-list special case retains the rate of
[Calibration (10)](overlap_dimension_four_calibration_dec27.md)
**005e1429218d42647c56bf88729d238c50d185de**.

The change (11) adds precisely $V_l,d_l$ at degree
$l$ because the linear parts are the identity and
zero. An output in $V_4$ forces every intermediate
and initial dimension to be four, with no profile
derivatives at either step. Its projected coordinate
therefore comes from the outer complement or, for
the identity term, directly from $V_l$. Because
$\mathcal U_4$ contains $\mathcal L$, a vector lies
in $\mathcal U_4$ exactly when its $V_4$ projection
lies in the projection of $\mathcal U_4$. New
tangential terms cause no exception. This proves
closure through all the higher degrees.

For $m\ge2$ inputs of dimension four the field count is
$75+6\cdot4(m-1)$ and the numerical count is
$\binom{4(m-1)+4}{4}$. They give $75+24+70=169$
and $75+48+495=618$ at $m=2,3$.

## 4. Slabs, sectors and several differences

Use [Slab §§1–2](overlap_diagonal_density_slab_dec26.md)
**3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
Every term of (6) has a bounded slab operator at
fixed supports. Pair the difference against separated
word vectors on both exterior sides. The supports
satisfy the exterior hypothesis of Null operators,
and fixed changes inside exterior groups are finite
sums of permitted exterior words. The pairings vanish.
Density on both sides gives the operator identity.
A pure number here multiplies the empty slab heat.
[Fibers (2)–(3)](overlap_diagonal_density_fibers_dec26.md)
**8b774d4f37e5013115ad45d2af33023fc6f9d25b**
passes that whole finite combination to the same
simultaneous sectors. Both positive heat margins remain.

At separated groups local changes factor in the source
algebra. If $j$ of $h$ designated differences use a
change from (11), each of those $j$ has a coefficient
from (10), and the remaining $h-j$ retain their
previous difference estimates. The reduced groups
use their bounded whole approximations. The total
power is $(j+h-j)(-1/8+\epsilon)$. In (8) distribute
a smaller loss over the fixed finite steps before
using this argument. A term acting on the empty
difference vanishes.

For [Sectors §§1–4](overlap_dimension_four_sectors_dec27.md)
**70ea52c6917bcfa1e91eb9951500127561852a50**
the common-point derivatives, restrictions and integrals
preserve the gaps. A nonzero block on translated cubes
requires intersecting supports, hence bounded relative
displacements. The original partition sum with weight
$(1+|y|)^{4p+2}$ for $p$ positions still works after the
fixed increase of derivative order.
[Evaluation (2)–(3)](overlap_joint_covariance_evaluation_dec27.md)
**b05723c06ecd352845b0eed53e1d945ec387f16e**
commutes with each such operation on the polynomial
positions, with the entire measured list evaluated once.

## 5. Exact controls

For a scalar check with variables $x,y,z$ and fixed
rational parameters $a,b,c,L,U$ I used
$$
 p(y)=1+ay+by^2,\qquad
 u=(x+Ly)(1+cy),\qquad v=z-Uy,\qquad
 Z=p(y)(1+2u+v+uv).
$$
The null direction $(-L,1,U)$ has field contact
$c(x+Ly)/(1+cy)$ in the first component and
numerical contact $p'(y)/p(y)$ with constant part
$a$. The difference of the two vector directions
annihilates both $u$ and $v$. With $f=y^l$ fixed
at the starting source, (7) gives
$$
 y_t=y-tf,\qquad x_t=\frac{u}{1+cy_t}-Ly_t,\qquad
 z_t=z-Utf,\qquad e^{s(t)}=\frac{p(y)}{p(y_t)} .
$$
I checked the derivatives, invariance and transported
error in 3,840 rational cases. Reversing the scalar
sign, omitting the numerical factor or freezing the
field contact broke the identity.

For a second test with rational coefficients $\mu,\beta$
and $\beta\ne0$, set
$\Psi(x,y)=(x+My^2,y)$ and $S(x,y)=1+x+\mu y-My^2$.
Precomposing by $y\mapsto y+\beta y^l$ gives
$1+x+\mu(y+\beta y^l)$. Changing the second component
alone leaves the extra coefficient $-2M\beta$ at
degree $l+1$ for $l\ge2$. I checked 5,400 such cases,
5,400 uncentered probe inversions, 3,587 allowed
weight compositions and 1,681 source signs.

The [Null operator checks](check_overlap_schedule_null_operators_dec26.py)
**50c2814e1ace45d3d71e2d704d7c68df0b4bce1b**,
[Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**,
[Order checks](check_overlap_order_dec26.py)
**d77a3f1340be6ef05d76de9fd04e2672ea5ad782**
and [Joint stress checks](check_overlap_joint_stress_dec27.py)
**9dba10684db9691d54f246d9142298a90094bb25**
passed.

This acceptance is for fixed finite degree, target,
complements and probes, under the stated hypotheses.
The target readings are necessary inputs. I make no
claim of uniformity in degree. This internal scientific
review excludes stability, grading and formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
