# Scientific review of generation by the two charges of the current

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E10.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed the current matrix.

**ACCEPT [Current generation §§1–4, (1)–(11)](overlap_original_current_generation_dec27.md)**
at **45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1**
in **582df21a962a89f8a95016fd88bd8cb62a525944**.
I checked the revised signs against the original version
**55c1cc2b9795bf93457c81ec9c069de2df74ef9d**.
All thirteen direct inputs agree on disk and at
**0e1e21111110151c866d9616ea6e7886704a4586**.
I verified the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02)
PDF pin **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the cited adjoint inputs and November §§7–16
and 118–120, in particular Proposition 118.6 and
Lemma 118.7 on pp. 954–955 for ordered substitution
with shared draws. Keep the selected massless $SU(2)$
adjoint Majorana overlap, periodic fundamental links,
antiperiodic spin on all four axes, zero angle, trivial
imposed center, all saturations and the original single
vacuum denominator. Take the cutoff limit at fixed
period before the selected period limit at the same
physical scale.

## 1. Spin projections and free rank

Use [Matrix (1)–(2)](overlap_original_current_matrix_dec27.md)
**acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**
and [Regulator parts (9)–(11), Theorem 3](overlap_schedule_regulator_parts_dec27.md)
**c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
For either input chirality $\sigma$, the two nonzero
directions remain separate under the invertible lifts.
At fixed $q$ the multipliers are
$\lambda_q(\sigma_q-\tau_q/2)$ and $\lambda_q\tau_q$.
Both are nonzero. The second may tend to zero relative
to the first. The fourth component of $T'$ gives
$2\gamma_4 T'_4=\gamma(F)\cdot X_\sigma$.

For cyclic spatial $(i,j,k)$,
$(\gamma_i\gamma_j)^2=-1$ and
$\gamma_i\gamma_j\gamma_k\gamma_4=\Gamma$.
Thus the curvature multiplying $\gamma_i\gamma_j$
on the spin space of sign $-\sigma$ is
$F_{ij}+\sigma F_{k4}$. On the trace input the sign
is reversed. The four restricted $\gamma_\mu$ span
the two by two matrices by their trace pairing.
The three spatial bivectors have trace Gram matrix
$-2$ times the identity on either chirality.
Consequently the sharp components span the six
stated directions for each charge.

In the units of [Matching §2](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
with [Original distances (4)](overlap_short_distance_dec25.md)
**d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**,
the four diagonal entries of the negative Hessian of
$1/|z|^2$ at $-e_4$ are $2,2,2,-6$. The plane
entries are their pairwise sums. The normalized
radial profiles preserve each derivative kernel by
harmonicity. Their minimum distance in rescaled units
is $1-2/16=7/8$. In (4) opposite input chiralities give
$4(1+1)/\pi^2$. At equal chirality the factor
$-\gamma_1\gamma_2$ on the trace input gives the
same result. The one contracted color index pairs the
two open colors without a closed loop.

In (5) there are two input spin rows and at most
one vanishing condition against $\beta$. Nondegeneracy
against the opposite chirality supplies $\lambda$ with
$\mathsf S_{\alpha\lambda}\ne0$. It is independent
of $\beta$ if both belong to the same spin space.
The two choices of contraction cross zero and one
intervening spinors. The output has the specified
spin and curvature. For each cyclic triple taking both
signs gives determinant $-2$ on the two planes.

## 2. The two conversions

Use [Slots (3)](overlap_occupied_words_dec24.md)
**72170af7001bbbb355ebe1409d7f09eb4df5b1f1**
with the raw spinor of [Products (1)](overlap_schedule_products_dec26.md)
**6e9b4c707fe61b3e652d119cd70eb058fc749b41**
and [Reflection (13)–(14)](overlap_schedule_reflection_dec26.md)
**beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
For two odd labels, moving the second source to the
left and then forming the physical operator gives
$$
 H_{12}=-H_1H_2-D-B,\qquad
 A_{12}=H_{12}=(\mathrm iH_1)(\mathrm iH_2)-D-B.
$$
In particular the number subtracted from the physical
pair is $B$. In a Berezin source polynomial the whole
coefficient is multiplied by $-1$ in going to physical
order. Within a single even label
$\psi_\alpha\cdot\psi_\beta$ has reading
$-X_\alpha\cdot X_\beta$. Thus the raw target of (4)
is $-8X_\alpha\cdot X_\beta/\pi^2$.
For odd followed by even, $A_{12}=\mathrm i(H_1H_2-D)$.
The positive field-order line in (5) uses the negative
raw bilinear as input. With a positive raw input the
line is $-\gamma_4 C^{-1}/\pi^2$. These signs
also follow by counting spinors before and after
the contraction. Each removed pair changes the
within-label phase by $\mathrm i^2$.

## 3. The two low weights

In [Short distance (4), (8)–(9), (32), Lemma 4](overlap_schedule_short_distance_dec26.md)
**405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**
the two input types each have two factors. A contraction
inside a label has no remaining positive-weight field.
The lowest weight in each parity precludes any lower
column. For the input vector $b$,
$$
 E_q^{-1}\kappa_q b-b=E_q^{-1}(\kappa_q-E_q)b .
$$
This costs $C P_q^C\varepsilon_q^2$ and the actual
input to $O^{[q]}$ is exactly $\kappa_q b$. Thus
division by the small trace multiplier is confined to
forming an exact linear combination at fixed $q$.
Use two letters per input and absolute kernel errors
as in [Short distance review §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
**2cacbd56e0331d7dec68ac81910a10ad801b6b72**.

[Generation §5, (13)–(17)](overlap_schedule_generation_dec26.md)
**702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**
explicitly permits the third case for two inputs.
The excesses $w_1+w_2-w-1$ are $3$ and $2$.
Each $w_i\le w+1$ and each singleton threshold
$w_i-1$ has empty reading space in its parity.
The final clause of Lemma 1 gives decay directly.
With $\epsilon=1/100$ I obtain
$$
\begin{array}{c|ccc|c}
 w &\theta_1&\theta_2&\theta_{12}
   &-\theta_{12}+\epsilon/2\\ \hline
 3&349/100&349/100&397/100&-793/200\\
 7/2&349/100&299/100&447/100&-893/200 .
\end{array}
$$
The two inequalities (15) have slacks $3,601/200$
and $2,401/200$, respectively. The single-profile
replacement at weight $w$ has exponent
$-w-1+3\epsilon/2$.

In Lemma 2 take the full auxiliary order five or
$11/2$, respectively. Undo $S$ before projecting.
After rescaling the retained component the remainder
costs $P_q^C R^{-7}$ or $P_q^C R^{-15/2}$.
The line error costs $P_q^C R^{-3}$ and
$w-\theta_{12}=-97/100$. The singleton map on the
integral-one profile is the identity at the lowest
weight. This gives (7) by (12) and (16) uniformly
at the roots. For large $q$ the inverse free matrix
times the column error has norm at most $1/2$.
The inverse of the actual matrix therefore costs
at most twice the free inverse norm. Applying it
to the actual tuned residual avoids adding the
column error once per physical cell.

## 4. From the local estimate to the space

Use Generation (17) with the same fixed finite list
of exterior words. At fixed $q$, choose the bounded
coefficients at the finitely many roots in both
successive limits as in [Norm §4](overlap_diagonal_density_norm_dec26.md)
**9aa07406d81c0526053dc4e3a9777ad3fe560c8b**.
This use of Norm concerns the limit procedure.
The sharper power comes from Generation. The reflected
copies use the transported coefficients on the same
grid plane. Keep all the subtracted numbers.

[Columns (6)–(8)](overlap_schedule_columns_dec26.md)
**0af3494e8e99bbc22130965f8848da43fbe0af50**
gives the power $w-4+\epsilon$ in the physical lift.
All rescaled derivatives of the required finite orders
are bounded by a fixed higher norm of the original
test. Adding the four powers from the cell count and
allowing $P_q^C\le M^{\epsilon}$ gives
$$
 4+w-4+\epsilon-w-1+7\epsilon/2+\epsilon
       =-189/200<-4/5 .
$$
[Translations (5)–(7)](overlap_schedule_translations_dec26.md)
**5f988c639db34254db83b538ce41e709b3d2a66e**
has no joining block on these separated factors. A singleton scalar shift on a
bilinear leaves at most one current in the mixed pair.

For the odd target hold each finite outer combination
fixed before improving its bilinear factors. Choose
the inner errors below the required tolerance divided
by one plus the sum of the absolute outer coefficients.
This retains separation in disjoint open neighborhoods.
The three-current assertion uses successive resolutions.
Generation Theorem 2(b) gives density of separated words
in the thirty columns in its polynomial reflection space.
The same finite division of errors with all other factors
as exterior proves (11) without a multiplication bound
on arbitrary reflection classes.

## 5. Independent checks

I represented the Clifford generators by signed flips
of two occupation bits with Gaussian integer phases.
I used $C=\gamma_1\gamma_3$ in that frame and verified
$C^{\mathsf t}=-C$ and $C\gamma_\mu C^{-1}=-\gamma_\mu^{\mathsf t}$.
I performed integer elimination on real and imaginary
parts, including each row multiplied by $\mathrm i$
and halving the resulting real rank. For each charge
the ranks of the sharp, trace and combined rows are
$6,2,8$. All six chosen bilinear columns have coefficient
$8$ in units $1/\pi^2$ in Berezin order. The selected
odd columns have rank 24. With both traces removed,
the bilinear rank drops to four. With a single charge
and its trace the rank is one. I also checked the
source phases for all 36 pairs of input spinor counts
from zero to five and all feasible cross-contraction
counts.

I ran the exponent, tuning, flat-step and window parts
of the [Generation checks](check_overlap_schedule_generation_dec26.py)
**474d50924866cfcbecd01d72961a24d4e23261e9**
with 14,038 comparisons. The [Short distance checks](check_overlap_schedule_short_distance_dec26.py)
**67cd6f0ad6e8db06c1c4ce2d34070e9a9e87cc7d**
and [Regulator parts checks](check_overlap_schedule_regulator_parts_dec27.py)
**aa84d5df16dee250be71c655c6fa58f3d35c08f7**
passed with 12,838 and 2,927 comparisons.

Acceptance is conditional on the stated analytic
inputs. The finite tests check algebra and powers.
The scope excludes an equal-resolution three-current
rate, independent measured sectors, vacuum uniqueness,
a spectral gap, grading and formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
