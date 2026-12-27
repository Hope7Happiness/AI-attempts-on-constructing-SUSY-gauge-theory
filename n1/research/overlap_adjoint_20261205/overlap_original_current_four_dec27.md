# All eighty-five dimension-four columns from separated pairs before testing the output

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **ef4cafb5d24bb843678e7a0a7ff8b4f566744811**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
ordered substitution with shared draws. Assume the
November estimates of §§7–16 and 118–120 used in the
cited adjoint inputs. Use the selected massless SU(2)
adjoint Majorana overlap, periodic fundamental links,
spin antiperiodic on all four axes, zero angle, trivial
imposed center, all saturations and one original vacuum
denominator. Take the cutoff limit at fixed period before
the selected period limit in the same physical units.

* [Output (1)–(9)](overlap_original_current_output_dec27.md)
  **147d23e999d9203fc71e0d7b3c264754b653770a**.
* [Current generation (1)–(11)](overlap_original_current_generation_dec27.md)
  **45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**.
* [Older fields (13)](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Fixed-ratio generation §§3–5](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Fields (1)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Generation §§2–6, §8](overlap_schedule_generation_dec26.md)
  **702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**.
* [Short distance §§1–4](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Short distance review §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
  **2cacbd56e0331d7dec68ac81910a10ad801b6b72**.
* [Original distances (4)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Return (1)–(5)](overlap_full_action_return_dec26.md)
  **b6feb990635d49475411435d7399f062e56ea721**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Reflection §§4–5](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Stress (1)–(3)](overlap_dimension_four_stress_dec27.md)
  **394760428ddbeb1081768dadd0f44ae3843ed453**.

## 1. The full weight-four space

Use the fields of Generation on the common schedule
in the range of Output §1. At weight four the two
types in Fields (2) are
$$
   F_p\cdot F_l,\qquad X_\alpha\cdot\nabla_\mu X_\beta .
                                                                    \tag{1}
$$
Here $p,l$ are increasing coordinate planes with
$p\le l$ in lexicographic order, $\mu$ is any of
the four coordinate directions, and $\alpha,\beta$
are ordered spin components in the raw reading
frame of Reflection (13). The dot is the invariant
adjoint metric. There are $6\cdot7/2=21$ and
$4^3=64$ components. In radial coordinates the
first gluino jets are independent of the zeroth
jets and $\nabla_\mu$ there reads the ordinary
first derivative. The zeroth curvature has six
independent planes. There is no invariant of one
adjoint letter, and the least weight of three
letters is $9/2$. The dimension is therefore
$85$ as in Older fields (1). No total derivative
or equation relation has been factored out.
The six lower fields and their $24$ profile
derivative components in Older fields (1) are
also kept.

We give replacements for (1) by numbers,
bilinears and separated pairs of the thirty
fields of Matching. They admit the simultaneous
bounds of Output (1), (8) and (9), including
the entire output at fixed period. The
fixed-ratio construction in Fixed-ratio
generation §§3–5 used the first derivatives
modulo relations on its separated words.
Here the vectors will span all $85$ formal
columns before any test of a null field on
an observed history.

## 2. Test profiles with exact first moments

Let $\varphi$ be a smooth nonnegative radial
function of integral one in the ball of radius
$1/16$ about zero. In the two input profiles
use the shape
$$
          \frac{4\cdot 2^4\varphi(2x)-\varphi(x)}{3} .             \tag{2}
$$
It is an allowed signed smooth test of integral
one. Its second radial moment is zero because
$4\cdot 2^{-2}-1=0$. Use translates centered
at $0,e_\mu$, where $e_\mu$ is the unit vector
in direction $\mu$. The correcting shape $\psi$
of Generation §5 has integral one and first
moments zero, for instance $\varphi$.

For a harmonic function $h$ on a ball about
zero the spherical mean of $x_\nu h(x)$ at
radius $r$ is $r^2\partial_\nu h(0)/4$. Indeed
multiply the unit-normal boundary integral of
$h$ in direction $\nu$ by $r$ and use the
divergence theorem, the volume mean of
$\partial_\nu h$ and the ball volume divided
by area $r/4$. Hence the integral with (2) is
zero. For a shifted ball the result on
$x_\nu h(x)$ is the center coordinate times
the value of $h$ there. It follows successively
in the two variables that a single free line
between the profiles, times a polynomial of
degree at most one in the positions, has exactly
its value at $(0,e_\mu)$. Indeed each component
of a spin or curvature line is a derivative
of the massless harmonic Green function off
the diagonal. No such assertion about a product
of lines is needed, since a double contraction
leaves a number.

## 3. Sixty-four directed first derivatives

Let $A,B$ be alternating four-by-four spin
matrices. In the free raw coordinates use
the bilinears $X^T A X/2$ and $X^T B X/2$
with the color metric understood. Write $Q$
for the **raw** spin contraction at separation
$-e_\mu$, with the color pairing suppressed.
It is $-\gamma_\mu C^{-1}/\pi^2$ by Current
generation §2 and rotation of the free kernel
of Original distances (4). The charge matrix
$C$ and each $\gamma_\mu$ are invertible.
The coefficient on a single contracted line
between the two ordered pairs with spin labels
$\alpha,\beta$ and $\gamma,\delta$ is
$$
 \begin{aligned}
     &-Q_{\alpha\gamma} X_\beta(x)\cdot X_\delta(y)
       +Q_{\alpha\delta} X_\beta(x)\cdot X_\gamma(y)\\
     &+Q_{\beta\gamma} X_\alpha(x)\cdot X_\delta(y)
       -Q_{\beta\delta} X_\alpha(x)\cdot X_\gamma(y) .
 \end{aligned}                                                      \tag{3}
$$
Here the constant entries $Q$ apply to the
Taylor terms through first degree after using
§2. Multiplying by the ordered coefficients
of $A,B$ gives the matrix $A Q B$ on the two
remaining letters in that order. Each of the
four terms has the same contribution after
the two skew symmetries, canceling $1/4$.
Both external labels are even. Thus the
weight-four column in the second type of
(1) is exactly
$$
                        X^T A Q B\,\nabla_\mu X .                  \tag{4}
$$
Only the second position contributes the
derivative by §2. The first moments of
$\psi$ are zero, so undoing $\mu_\psi$ of
Generation (8) cannot change (4) via the
lower weight-three term.

The matrices $A Q B$ span the entire space
of four-by-four matrices. In fact $Q B Q^T$
runs through the alternating matrices and
$$
                    (A Q B) Q^T=A(Q B Q^T).
$$
For $E_{ij}$ the matrix unit in spin entries
$i,j$, let $A_{ij}=E_{ij}-E_{ji}$. For distinct
$i,j,k$,
$$
 A_{ij}A_{jk}=E_{ik},\qquad
 -A_{ij}^2=E_{ii}+E_{jj},\qquad
 E_{ii}=\tfrac12(-A_{ij}^2-A_{ik}^2+A_{jk}^2).
$$
Thus for each axis we can take sixteen of the
ordered elementary pairs in (3) giving a basis.
The four sets are independent by the distinct
first jets. There is no $F\cdot F$ term in
these contractions.

## 4. The curvature block

For each $p\le l$ take $F_p\cdot X_\alpha$
and $F_l\cdot X_\beta$ on the same two profiles,
now along axis four. Fix $\alpha,\beta$ for
which $Q_{\alpha\beta}\ne0$. The raw spin
contraction leaves, in the physical external
order of Reflection (14),
$$
                       -Q_{\alpha\beta} F_p\cdot F_l .             \tag{5}
$$
The sign is that of the product of the two
single odd operators $\mathrm i H_1,\mathrm i H_2$
of Current generation §3. A curvature contraction
also leaves a weight-three field and possibly
first derivatives of the second type in (1).
Nothing else at weight four arises. The color
metric pairs the two remaining curvatures once.
Consequently the $85$ weight-four columns
in (4) and (5) have block triangular matrix
with diagonal blocks of ranks $64$ and $21$.
This also specifies why all directed derivatives
are kept through the inverse. The argument has
not set any of them to zero on field equations.

## 5. Inverting on the common schedule

First use the tuned remainder of Generation
§5 at target $w=4$. For the two bilinears
use $(w_1,w_2)=(3,3)$ and for the odd pair
$(7/2,7/2)$. The singleton orders $w_i-1$
are below the first nonempty fields in each
parity. The sums of the input weights are
$6,7\ge5$ respectively. Use the shapes of
§2 on the two inputs, and the same $\psi$
on the output of all pairs. Choose the
thin inputs $c_i$ of Generation (3), (14)
to be the indicated **raw** basis vectors
with the indicated external order. No
projection onto the current is needed at
this step. Let $d_{12}$ be the tuned vector
in $V_3\oplus V_4$ in that order convention.
By Generation Lemma 4, for every large
interior $q$ the component in $V_4$ differs
from its computed free vector by at most
$C P_q^C R^{-1/2}$ uniformly in the roots.
The symbols $P_q,R,\epsilon$ are those of
Generation §2. This error tends to zero,
so the actual matrix of these top components
has a bounded inverse. Keep the entire
lower component with its actual sign and
the numbers of Output (6).

Thus the thin field $O(u,\psi)_o$ of Generation
(3) at root $o$, $u\in V_4$, $|u|\le1$, is a
combination of the two-field words above and
bilinears and numbers up to a bounded
combination of the tuned remainders. At
this step $\psi$ is fixed. Even the lower
component on $\psi$ is an available field
since $E_q$ preserves the lowest weight.
For a general bounded shape $\varphi$ use
in addition the $k=1$, $w=4$ case of
Generation §5. Its vector on $\psi$ has
norm at most $P_q^C$ and its lower component
again gives a bilinear. In particular the
difference at an arbitrary shape is a
combination of one-root remainders with
cost at most $C P_q^C$. The error is
carried by these remainders only. The
size of an individual scalar correction
after the last change of mesh need not
enter this estimate.

For the physical field $O(V;f)$ take the
common reference $r$ of Short distance §1
through weight four, and $M=M_{0,q}$.
The exact profile partition of Current
generation (9), now with $V$ in the $115$
coordinates of Older fields (1), uses
$$
                |E_q^{-1}\mathcal L_{q,r} V|
                           \le C P_q^C M^\epsilon |V| .             \tag{6}
$$
Use Return (1) and Short distance Lemma 4.
The $V_4$ component is treated just above.
The $V_3$ components on the profile or on
$a_q\partial_\mu$ of the profile are already
bilinears at this step. The derivative in
cell units preserves the shape bound after
one more derivative on the input. Since the
sum of the localized profiles is $f$, summing
their derivatives also recovers the entire
original profile derivative. No change of
the test rule is made at a boundary between
cells.

For each region this gives the representation
of Output §2 with (2) there at $w_i=4$.
The exponents of the two new pair types and
the singleton are $5-3\epsilon$ and $5-\epsilon$
on the full sets. The singleton exponents
inside the pairs are $w_i-\epsilon$ for their
respective input weights. They satisfy
Generation (15), since even for two bilinears
$$
             2(3-3\epsilon/2)-(5-7\epsilon/2)
                             =1+\epsilon/2>0 .
$$
The bound above $q$ uses Short distance
Lemma 1 with $B$ of Output chosen also for
these weights. The correcting singleton on
$\psi$ has weight at most four. It carries
the two source variables of its pair and
has no mixed product with its own inputs.
All remaining within-group numbers cancel
as in Output (6), with every numerical
change on an input bilinear kept when
rewriting the pair. It can leave a single
bilinear or a number. The lower terms
produced by the inverse are outside the
remainder.

Consequently Output (7) applies with any
fixed number of these additional groups.
Summing with (6) costs per region
$$
          C P_q^C M^{4+\epsilon-5+7\epsilon/2}
                                    \le C' M^{-4/5}.               \tag{7}
$$
This proves Output (1), (8) and (9) including
weight four, for both the fixed-period output
and the indicated volume bounds. The same
selection on singleton profiles and the same
Fourier argument apply. In translating the
provisional scalars to the physical ones,
keep the change also on the original weight-four
field. A prescribed mean subtraction is a
further fixed number.

In particular the single normalized stress
representative of Stress §1 can be used in
(6) with exactly its specified coefficients.
The replacements apply to each of its
improvements on the prescribed tests.
A separated word of fields through weight
four can now be obtained from separated
current words alone. At the first step
replace the weight-four positions together.
At the second replace the remaining odd
positions by Current generation (5), keeping
any desired currents as they stand. At the
third replace the remaining bilinears by
Current generation (4). In each step keep
the gaps of the preceding one fixed until
the inner limits have been taken. The bound
on the number of currents per original
position of weight four is $2\cdot3=6$.
This construction by itself makes no choice
of an extension on a coincidence diagonal
of the original positions.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
