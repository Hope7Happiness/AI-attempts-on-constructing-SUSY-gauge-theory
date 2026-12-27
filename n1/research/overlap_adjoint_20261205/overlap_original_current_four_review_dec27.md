# Scientific review of the eighty-five dimension-four columns

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Current generation.

**ACCEPT [Current four §§1–5, (1)–(7)](overlap_original_current_four_dec27.md)**
at **bb8b8165a172ced83decfb314c9997e7bf02706b**
in **c0029e819c2225541e7fa4c1e336ff1b4e270860**.
All 15 input pins agree on disk and at
**ef4cafb5d24bb843678e7a0a7ff8b4f566744811**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the cited adjoint inputs and November §§7–16 and
118–120, especially Proposition 118.6 and Lemma 118.7 on
pp. 954–955 for ordered substitution with shared draws.
Use the massless $SU(2)$ adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin on all
four axes, zero angle, trivial imposed center, all
saturations and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

## 1. Coordinates and moments

In [Fields (1)–(5)](overlap_fields_all_dimensions_dec25.md)
**62a24320746e84e9a011578754baed6f9886bbbd**
there is one invariant color pairing. Two zeroth
curvatures give $\binom72=21$ symmetric products.
A zeroth and a first gluino jet belong to distinct
spaces. They give $4\cdot4\cdot4=64$ directed products.
The unique orientation with the derivative second
already accounts for antisymmetry of the two slots.
The skew part in the two spin indices includes the
$4\cdot6=24$ total derivatives. For example the
derivative of $X_\alpha\cdot X_\beta$ reads
$$
 X_\alpha\cdot\nabla_\mu X_\beta
     -X_\beta\cdot\nabla_\mu X_\alpha .
$$
Use the enlarged list of [Short distance §1](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
The separate $6+24$ coordinates below the explicit
$85$ of [Older fields (1)](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
are the six bilinears and their profile derivatives.
The reduced prescription of [Derivatives (8)](overlap_schedule_derivatives_dec26.md)
**fbdcb76d2c635202ced943ba9b9ca62f88abf29e**
on a total derivative instead acts on the negative
profile derivative. No equality of two independently
fitted labels is required here.

For a sphere of radius $r$ and harmonic $h$, writing
$dS$ for surface area and $B_r$ for its enclosed ball,
$$
 \frac{\int_{\partial B_r} x_\nu h\,dS}{|\partial B_r|}
   =\frac{r\int_{B_r}\partial_\nu h\,d^4x}{|\partial B_r|}
   =\frac{r^2}4\partial_\nu h(0) .
$$
The weights $4/3,-1/3$ at radii $r/2,r$ have
total mass one and zero weighted second moment.
Translation therefore preserves just the center
coordinate times the value there. Use this first
in one variable and then the other. The two supports
have gap at least $7/8$ in rescaled units, so each
single line from [Original distances (4)](overlap_short_distance_dec25.md)
**d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**
is harmonic on both balls separately. Only one
position factor is needed. Double contractions
contribute numbers.

## 2. Signs and rank

With [Matching §2](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
and [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**
the raw line is $Q=-\gamma_\mu C^{-1}/\pi^2$.
For an even pair of bilinears the four contractions
$(1,3),(1,4),(2,3),(2,4)$ cross $1,2,0,1$
spinors, giving $-,+,+,-$. After exchanging the
first two or last two indices in the sums, each
contributes $A Q B/4$. The first surviving slot
is evaluated at zero and the second at $e_\mu$.
The integral-one output shape with zero first
moments makes the lower-to-top derivative term
in the inverse of Generation (8) zero. This gives
the directed matrix in (4).

Since $Q$ is invertible, $B\mapsto Q B Q^{\mathsf t}$
permutes the space of skew matrices bijectively.
Products of two such matrices include every
off-diagonal unit and span all diagonal ones by
the three-square formula of §3. This gives 16
directions for each of the four independent jets.

On two odd inputs the physical product has
$\mathrm i^2=-1$ multiplying the product of the
two raw singleton operators. The spin contraction
therefore contributes $-Q_{\alpha\beta}$ to the
curvature monomial, also for equal planes. Each
open pair has a single color pairing and no trace
factor. The curvature contraction can add a lower
field and directed first jets. The resulting upper
block in the directed rows leaves the triangular
rank $64+21$ unchanged. No spin or field equation
projection has been applied.

## 3. Exact lower terms and estimates

Use [Generation (8), (12)–(17)](overlap_schedule_generation_dec26.md)
**702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**
with $w=4$ and the degree and absolute line error
rules of [Short distance review §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
**2cacbd56e0331d7dec68ac81910a10ad801b6b72**.
Each of the two original inputs has two factors.
The singleton thresholds $2,5/2$ for the two types
give empty field spaces. The sums $6,7$ both exceed
five. For the actual columns at one root the uniform
error $C P_q^C R^{-1/2}$ on the top block tends to
zero. Once its product with the free inverse norm
is below $1/2$, the actual inverse costs at most
twice the free inverse norm.

In each inverted pair, subtract the actual number
and the entire tuned lower field from the pair to
obtain the desired top field plus the remainder.
In the singleton profile change add its actual
lower field to the reconstructed top contribution.
These operations precede all estimates of the
resulting difference. In particular the free column
error is never summed over physical roots.
The triangular $E_q$ can itself include profile
components in a top field. They are already in
$O(u,\psi)_o$ and stay there. The explicit lower
entries of $E_q^{-1}\mathcal L_{q,r}V$ supply
additional bilinears on their stated profiles.

By [Return (1)](overlap_full_action_return_dec26.md)
**b6feb990635d49475411435d7399f062e56ea721**
and [Columns (6)–(8)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
use the first bound of Return at weight four in
the $a_q$ units of Short distance (4). For a cell
cutoff $\chi_o(x)=\chi((x-o)/a_q)$,
$$
 a_q\partial_\mu(f\chi_o)
  = a_q(\partial_\mu f)\chi_o
       + f(\partial_\mu\chi)((x-o)/a_q).
$$
The second terms cancel on summing the partition.
Both terms are bounded in the required rescaled
norm. This accounts for all 115 components including
a representative with improvements as in
[Stress §1](overlap_dimension_four_stress_dec27.md)
**394760428ddbeb1081768dadd0f44ae3843ed453**.

## 4. Extension of the output estimates

Use [Output §§1–4, (1)–(9)](overlap_original_current_output_dec27.md)
**147d23e999d9203fc71e0d7b3c264754b653770a**
under its period, level, margin and separation
hypotheses. For weight $w_i=3$ or $7/2$ on the
two inputs the excess of the singleton weight
exponents over the pair exponent below $q$ is
$$
 2(w_i-3\epsilon/2)-(5-7\epsilon/2)
        =2w_i-5+\epsilon/2>0 .
$$
At and above $q$ the correcting field uses at most
weight four. It consumes both variables so its weight
has the two powers in Output (3). Repeated variables
annihilate products with either input. Enlarging $B$
there pays the growth of Short distance Lemma 1.
With fixed gaps the mixed estimates (4)–(5) of
Output still apply across unequal choices of $q$.

Remove the remaining numbers on each subset in
the exponent with the original signs. In particular
a change on one bilinear of an even pair leaves the
other bilinear and changing both can give a number.
Retain the singleton change on the original top
field too. The pending number at observed level $s$
is the negative sum of the scalar steps below $s$
by Output (6). Since $s\le l_0$ their weights do
not change. This leaves the complete output estimate
of Output (7) before evaluation against any bra.

The additional finite columns at each fixed weight
enter the same full ket bound and compact selection
of [Limits (1), §2](overlap_schedule_limits_dec26.md)
**6cb1cb6755310124994ad9b99596bf95b2c66336**
as specified in Short distance §1. The subsequent
conditional substitutions of [Fixed limit §4](overlap_joint_schedule_limits_dec26.md)
**61cffc261002b5877ff8a6035100c614e8fbff8b**
are bounded at fixed $s,d$. Thus the conclusion
in total variation is at fixed period. For the
volume claim use the local observations and the
whole measured coefficient measure in Output §4.
The selection of the profile maps is made on the
input groups alone. One extra profile derivative
preserves the Fourier summability argument.

At $\epsilon=1/100$ the worst power after summing
the cells is $4+\epsilon-5+7\epsilon/2=-191/200$.
Absorbing $P_q^C\le M^\epsilon$ leaves $-189/200$.
Expanding the product of differences on separated
regions gives the stated sum of individual errors.
In the last two stages of [Current generation §§3–4](overlap_original_current_generation_dec27.md)
**45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**
the outer coefficients and gaps stay fixed until the
inner limits. Two odd slots cost at most six currents.

## 5. Independent controls

I used a Euclidean Clifford representation by signed
occupation flips with Gaussian integer phases and
$C=\gamma_1\gamma_3$. I evaluated the four contractions
directly for all 144 ordered elementary pairs and
axes. Each agreed with $A Q B$. Integer elimination
on real and imaginary columns, including multiples
by $\mathrm i$, gave rank 16 over the complex numbers
on each axis. The symmetric and skew projections
of the 64 directed columns have ranks 40 and 24.
For each of the four nonzero spin entries on axis
four I obtained rank 85 after adjoining all 21
curvature columns with the directed contributions
of their curvature contractions.

For each signed coordinate direction I took the
homogeneous Taylor terms of $1/|z+x|^2$ at $x=0$
through degree ten with $z$ the signed unit vector.
I checked harmonicity and evaluated sphere moments
of the terms and their first and second derivatives
using the exact even monomial integrals. With two
radii and four choices of the extra coordinate all
10,560 signed first moments vanished. The uncorrected
single radius gave 192 nonzero cases. I also checked
539 polynomial derivative identities on partitions
of unity.

[Schedule checks](check_overlap_schedule_dec26.py)
**622ade08b9a5405a1f8c9ebf5dc216ad551d5d27**
and [Joint schedule checks](check_overlap_joint_schedule_dec26.py)
**5227b80569c55122c7cd6165b709f4c02eb71cb0**
passed 13 tests each. The [Fixed-ratio checks](check_overlap_generation_dec26.py)
**5129ba3dd787708d0b5ba32f98e53056e1e08339**
passed 256 comparisons. The earlier construction
of [Fixed-ratio generation §§3–5](overlap_generation_dec26.md)
**665ec8161370442f24ec4a74efc49f2925192fb7**
is background for the rank calculation. This review
uses the common schedule for the interacting lifts
and [Products (3)–(8)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
for the actual subtraction prescription.

Acceptance is conditional on the cited analytic
estimates. This is a rank statement on formal
columns and a replacement on separated regions.
It supplies no independence assertion modulo null
fields or choice of diagonal extension. Grading and
formal verification are outside this review.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
