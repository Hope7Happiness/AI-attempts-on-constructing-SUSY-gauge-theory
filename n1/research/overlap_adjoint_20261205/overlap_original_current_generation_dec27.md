# Both charges of the conserved current generate the six bilinears and all twenty-four odd fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E10.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **0e1e21111110151c866d9616ea6e7886704a4586**.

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

* [Matrix (1)–(7)](overlap_original_current_matrix_dec27.md)
  **acf29996bf35b5d5b40bd7b2b3ae0c87598527e7**.
* [Regulator parts (6)–(11), Theorem 3](overlap_schedule_regulator_parts_dec27.md)
  **c842152274a6436ce4f478aa7aa5ff5cf396eec9**.
* [Matching (1)–(7)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Generation §§2–6, §8](overlap_schedule_generation_dec26.md)
  **702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**.
* [Short distance §§1–4](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Short distance review §§1–5](overlap_schedule_short_distance_review_supplement_dec26.md)
  **2cacbd56e0331d7dec68ac81910a10ad801b6b72**.
* [Original distances (4)](overlap_short_distance_dec25.md)
  **d15ad761d9ce7ffdf0b246d21c0c47e56441c27b**.
* [Slots (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Columns (4)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations (1)–(10)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Norm (1)–(7)](overlap_diagonal_density_norm_dec26.md)
  **9aa07406d81c0526053dc4e3a9777ad3fe560c8b**.
* [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.

## 1. Which current rows can be used

Take both charges of the conserved current $J$ of
Matrix, before its channel factors. Use $V_3$ and
$V_{7/2}$ of Matching, with six and twenty-four
components, respectively. We prove the following
two local replacements on the selected functional
of Generation. Each replacement is a linear combination of
numbers, single current components and products
of **two separated fields**.

* A field in $V_3$ uses only components of $J$.
* A field in $V_{7/2}$ uses one component of $J$
  and one field in $V_3$.

For a fixed smooth compact smearing the error beside
any finite set of separated exterior words is at
most $C M_{0,q}^{-4/5}$ in reflection norm. Here
$q$ is a large interior level, $a_q$ its spacing
and $M_{i,q}=a_i/a_q$ as in Generation. The two
supports of each pair stay in any prescribed open
neighborhood of the replaced support. They have
mutual distance at least $7a_q/8$. Use the time
half, margins and plane of Generation §2.

Let $\sigma$ denote the chirality sign of the
input gluino $X_\sigma$ in the spin space $S_\sigma$
of Regulator parts. The dot pairs the real adjoint
colors with the given invariant metric. For either
sign the current supplies separately
$$
             S_\mu=\gamma(F)\cdot\gamma_\mu X_\sigma,
       \qquad \gamma(F)\cdot X_\sigma .                            \tag{1}
$$
Here (1) means the **linear span of components**
at every fixed reference scale, including each
fixed interior $q$. Indeed the two projections in
Matrix (1)–(2) of $J$ are nonzero by Regulator parts
Theorem 3. The lifts preserve the two lines of
covariant combinations by (10)–(11) there. They
are invertible, so at level $q$ the two projections
supply the components of $S$ and of
$T'_\mu=\gamma_\mu\gamma(F)\cdot X_\sigma/2$ in
$O^{[q]}$ of Short distance (4). Multiplying the
fourth component of $T'$ by $2\gamma_4$ gives the
second expression in (1). Equivalently, in Short
distance (32) the multipliers are
$\lambda_q(\sigma_q-\tau_q/2)$ and $\lambda_q\tau_q$.
The second one can be small. No inverse uniform in
$q$ of either multiplier will be used. In particular
the nonzero trace partner is essential to the
following free calculation for the two masses.

Use the Euclidean Clifford matrices of Regulator
parts, with $\Gamma=\gamma_1\gamma_2\gamma_3\gamma_4$.
For each cyclic triple $(i,j,k)$ of the first
three axes, $\gamma_k\gamma_4=-\gamma_i\gamma_j\Gamma$.
Thus on $S_{-\sigma}$ the three coefficients of
$\gamma(F)$ on $\gamma_i\gamma_j$ are
$F_{ij}+\sigma F_{k4}$. On $S_\sigma$ they are
$F_{ij}-\sigma F_{k4}$. The components of $S_\mu$
span **all six**
$$
                 (F_{ij}+\sigma F_{k4})\cdot X_\alpha
              \qquad(\alpha\text{ of chirality }\sigma).          \tag{2}
$$
In fact the four maps $\gamma_\mu:S_\sigma\to
S_{-\sigma}$ form a basis of the matrix space by
$\operatorname{tr}_{S_\sigma}(\gamma_\mu\gamma_\nu)
=2\delta_{\mu\nu}$, with the Euclidean metric.
Take any matrix unit as their combination. It
puts a chosen input component in a chosen output
slot before the action of $\gamma(F)$. Varying
the output row gives every entry of $\gamma(F)$
paired with that input. The three matrices
$\gamma_i\gamma_j$ on $S_{-\sigma}$ have trace
pairing $-2$ on the diagonal and zero off it, so
one can extract each of (2).

## 2. The two free readings

Use two smooth radial integral-one bumps in
balls of radius $1/16$ centered at $0$ and at
the fourth unit vector $e_4$, in that order.
Here radial means about the respective centers.
For the kernels off the diagonal below, smearing
is exactly evaluation at the centers by the
mean-value theorem in each variable. The kernels
are derivatives of $|x-y|^{-2}$ and harmonic on
the two balls in the respective variables.

Use field order for (3)–(5), with the centered
Berezin gluino $\psi=\lambda+\chi$ of Slots (3).
In these displays write $\psi_\alpha$ for a spin
component, distinguishing it from the raw reading
letter $X_\alpha$ of Products (1). A singleton
odd source uses the same vector, while the
ordered field $\psi_\alpha\cdot\psi_\beta$
has reading $-X_\alpha\cdot X_\beta$ by
Reflection (13). In the orthonormal adjoint frame
the color factor of a line is the inverse metric.
Suppress it in the next calculation. For
$z=x-y$, Original distances (4) gives
$$
 \langle F_{12}(x)F_{12}(y)\rangle_0
   =-(\partial_1^2+\partial_2^2)\frac1{\pi^2|z|^2}
   =\frac{4(|z|^2-2z_1^2-2z_2^2)}{\pi^2|z|^6}.
$$
At $z=-e_4$ the increasing planes have diagonal
pairing $4/\pi^2$ on spatial planes and
$-4/\pi^2$ on planes containing the fourth axis,
by Matching §2. Hence
$$
 \langle(F_{12}+\sigma F_{34})(x)
         (F_{12}+\sigma' F_{34})(y)\rangle_0
             =\frac4{\pi^2}(1-\sigma\sigma')                      \tag{3}
$$
at these centers. Cross pairings with either of
the other two cyclic triples vanish.

First read a bilinear $\psi_\alpha\cdot \psi_\beta$
with $\alpha<\beta$. Put (2) with plane $12$
and spin $\alpha$ on the first bump. If $\beta$
has opposite chirality, put (2) with that
chirality and spin $\beta$ on the second.
If $\beta$ has the same chirality, put on the
second bump the $\beta$ component of
$-\gamma_1\gamma_2\gamma(F)\cdot \psi_\sigma$
from (1). Its coefficient at $F_{12}-\sigma F_{34}$
is precisely $\psi_\beta$, since
$(\gamma_1\gamma_2)^2=-1$. In both cases the
connected free coefficient at weight three is
$$
                \frac8{\pi^2} \psi_\alpha\cdot \psi_\beta .               \tag{4}
$$
There is one curvature contraction. It leaves
one invariant color pairing, with no trace factor
three. A spin contraction leaves weight four,
a double contraction a number. No derivative
has weight three in the expansion of this pair.

Next fix any of the six curvature combinations
$F_{ij}+\sigma F_{k4}$ and **any** spin $\beta$.
Use $\mathsf S$ here in field order, so at
$-e_4$ the spin pairing of the two gluinos is
$\gamma_4 C^{-1}/\pi^2$ by Matching §2 and Slots
(3), with $C$ the charge matrix. It pairs opposite
chiralities nondegenerately and vanishes on
equal ones. Extend spin labels linearly in the
next formula. Among the two input rows of
chirality $\sigma$ choose a nonzero linear
combination $\alpha$ for which
$\mathsf S_{\alpha\beta}(-e_4)=0$. There is at
most one linear condition. Take a spin row $\lambda$
of the opposite chirality (here $\lambda$ is
a spin label) with $\mathsf S_{\alpha\lambda}(-e_4)\ne0$. Use (2)
with $\alpha$ on the first bump and the ordered
bilinear $\psi_\lambda\cdot \psi_\beta$ on the second.
The two Wick signs are $+,-$, so at weight $7/2$
the result is
$$
 \begin{aligned}
 (F_{ij}+\sigma F_{k4})\cdot
 \big(\mathsf S_{\alpha\lambda}(-e_4)\psi_\beta
     -\mathsf S_{\alpha\beta}(-e_4)\psi_\lambda\big)
    &=\mathsf S_{\alpha\lambda}(-e_4)
       (F_{ij}+\sigma F_{k4})\cdot \psi_\beta .                        \tag{5}
 \end{aligned}
$$
There are no other connected contractions. The
six curvature combinations are a basis, since
each sum and difference recovers its two planes.
Thus (4) gives six independent columns and (5)
twenty-four. Explicitly in raw $V_3$ coordinates
the output of (4) is $-8X_\alpha\cdot X_\beta/\pi^2$.
For (5) use input $-X_\lambda\cdot X_\beta$
and output $\mathsf S_{\alpha\lambda}(-e_4)
(F_{ij}+\sigma F_{k4})\cdot X_\beta$.
Equivalently for a positive raw input the
line in (5) is the raw spin contraction
$-\gamma_4 C^{-1}/\pi^2$. These are the
columns for Generation §4 after the conversion
on the entire source coefficient below. In particular vanishing
of a single chirality pairing in (3) cannot
eliminate either mass in (4).

## 3. The interacting columns at one root

Write $w$ for the target weight and $w_i$ for the
two input weights. Use $\epsilon=1/100$, $P_q,R$
and $\varepsilon_q$ of Generation §2. For an input
vector $b$ in (4) or (5) use the thin field of
Generation (3) with
$$
           c=E_q^{-1}\kappa_q b,\qquad
           |c-b|\le C P_q^C\varepsilon_q^2 .                        \tag{6}
$$
Here $E_q$ and $\kappa_q$ on the input weight
are those of Short distance (8)–(9), Lemma 4.
There is no lower positive weight of the same
parity, and no mixing that reduces the number
of factors by two while retaining a field.
This proves (6). In particular the input in
$O^{[q]}$ is **exactly** $\kappa_q b$, so
(1) applies before any estimate on the output.
Constants in (6) are in the $c$ coordinates.
No error in the spin projection has been
multiplied by $1/\tau_q$.

Use the third case of Generation §5 for $k=2$.
The orders $\varpi_I$ are the last readings
to be tuned on the label set $I$. Take
$$
\begin{array}{c|cc|cc|c|cc}
 w&w_1&w_2&\varpi_1&\varpi_2&\varpi_{12}
       &w_1+w_2&w+1\\ \hline
 3&7/2&7/2&5/2&5/2&3&7&4\\
 7/2&7/2&3&5/2&2&7/2&13/2&9/2 .
\end{array}
$$
Both satisfy $w_i\le w+1$ and (13) there.
In the singleton parities $V_{\le\varpi_i}=0$,
so $d_i=0$. The singleton decay in Generation
(5) is just that for a zero set of lower
readings, from Columns (2) at the first
nonempty weight $w_i$. In applying Generation
Lemma 2 one may expand through weight five
for the even output and $11/2$ for the odd
output and keep the indicated components
**after** undoing $S$ in (9) there. The
error $P_q^C R^{w-10}$ is below $R^{-1}$.
This uses only the fixed finite orders of
that lemma and leaves the target in (12)
there unchanged. The degree budget in Short
distance review §1 is two letters per input.
The homogeneous coefficient of a single field
on the common integral-one shape $\psi$ reads
the identity at $w$ by Generation (8).

For each root $o$ take the actual tuned vector
$d_{12}(o)$ in raw reading coordinates and number
$N_{12}(o)$ for subtraction in the physical
remainder. Distinguish the two source expressions.
In the **raw operator** exponent of Generation
(14) call the subtracted entries $D,B$, with
term $-\eta_1\eta_2(D+B)$. By Reflection (14)
for two odd singles with raw singleton operators
$H_1,H_2$,
$$
 H_{12}=-H_1 H_2-D-B,\qquad
 A_{12}=\mathrm i^2(-1)H_{12}
        =(\mathrm i H_1)(\mathrm i H_2)-D-B .
$$
Here $H$ denotes left coefficients and $A$ the
physical operator. Thus $D$ is the raw field
with vector $d_{12}$ and $B=N_{12}$. In the
**Berezin** source polynomial for the same
physical remainder the uncorrected coefficient
is $-O_1 O_2$ for the physical fields $O_1,O_2$.
It acquires the positive field and number in
that coefficient before multiplying the whole
coefficient by $-1$. For an odd followed by an
even input $H_{12}=H_1 H_2-D$, $A_{12}=\mathrm i H_{12}$
and $B=0$. This implements Short distance review
§2 with the within-label conversion of Reflection
(13). The shape $\psi$ in the tuning has no spin
index and is unrelated to the centered letters.

Let $d_{12}^0$ be the corresponding column of
(4) or (5), with the raw coordinates just given
and the external coefficient in field order. By Generation
(12), (16) and (6), uniformly in the root,
$$
 \begin{aligned}
 |d_{12}(o)-d_{12}^0|
    &\le C P_q^C(R^{-1/2}+\varepsilon_q^2),\\
 |d_{12}(o)|+|N_{12}(o)|&\le C P_q^C .                              \tag{7}
 \end{aligned}
$$
The free coefficients are bilinear in the two
vectors, so (6) costs the stated error. At each
root the square matrix of actual columns has
inverse norm at most twice the inverse norm
of the free matrix, for large $q$. Indeed the
product of the latter norm with the norm of
the difference tends uniformly to zero by
Generation (2). We invert the **actual** columns.
The small error in (7) alone would not pay for
the number of cells in a physical profile.

For any of the chosen pairs let $O_1,O_2$ denote
the two thin fields at $o$ with the two bumps,
using Products scalars. Put $M=M_{0,q}$. For
each exterior word $W$ of §1, Generation (17)
with $\theta_{12}=w+1-3\epsilon$ gives
$$
 \left\|\left[
  \big(O_1O_2-N_{12}(o)-O(d_{12}(o),\psi)_o\big)W
                    \right]\right\|
      \le C_W P_q^C M^{-w-1+7\epsilon/2}.                          \tag{8}
$$
All scalars in the estimate use the actual
tuning, including the sum over scales. For a
fixed $q$ take a common convergent choice for
the auxiliary coefficients at the finitely
many roots in a compact region, first in
cutoff and then in period, as in Generation
§5 and Norm §4. No limit of the original
functional is changed. The coefficients are
calculated on the input group alone.

## 4. From the cells to the physical smearing

Apply the inverse in (7) to (8). This gives
the assertion of (8) with the field
$O(u,\psi)_o$ for any unit vector of $V_w$
and the corresponding combination of pairs
and numbers. For any bounded smooth profile
$\varphi$ on the fixed rescaled ball, use
also $k=1$ of Generation §5 at the same $w$
to replace $O(u,\varphi)_o$ by
$O(d(o),\psi)_o$, with $|d(o)|\le P_q^C$ and
error at most $C_W P_q^C M^{-w-1+3\epsilon/2}$.
The vector $d(o)$ depends linearly on the
profile and input separately, since (7) of
Generation is linear on singleton data and
the matrix for $\psi$ is fixed. All estimates
are in a fixed finite smooth norm, as in
Generation §2. Thus the pair replacement
has error at most the right side of (8) with
a possibly larger fixed power of $P_q$.

Take the partition $\chi_o$ of Generation
§8, Step 5, and use $\varphi(x)=\chi(x)f(o+a_qx)$
in each cell for the physical profile $f$.
For the physical reference $r$ and input
$v\in V_w$ use
$$
 O(v;f)=a_r^4
     \sum_{\substack{o\in\Lambda_q\\\mathrm{profile\ cells}}}
        O^{[q]}(\mathcal L_{q,r}v;f\chi_o),\qquad
 |E_q^{-1}\mathcal L_{q,r}v|
       \le C P_q^C M^{w-4+\epsilon}|v|.                             \tag{9}
$$
These are Short distance (4) and Columns
(6)–(8). There are at most $C M^4$ roots.
The fields on the right are thin fields with
the input in (9). The bound on the total error is
$$
 C_W |v|\,\|f\|_{C^{\mathsf r}} P_q^C
 M^{4+w-4+\epsilon-w-1+7\epsilon/2}
    = C_W |v|\,\|f\|_{C^{\mathsf r}} P_q^C M^{-1+9\epsilon/2}
    \le C'_W |v|\,\|f\|_{C^{\mathsf r}} M^{-4/5}.                            \tag{10}
$$
Here $\mathsf r$ in the smooth norm denotes
a sufficiently high derivative order, independent
of $q$. The reference in (9) is fixed. The last
inequality follows from Generation (2).

For the final translation correction apply
Translations (5)–(7) in both directions at
each fixed $q$, as in the last paragraph of
Generation §6. A single odd field has no
scalar shift. A change on a single bilinear
is a number, which in the second replacement
can leave a single current. There is no
multiple shift joining separated supports.
Retain those scalar terms exactly. This proves
§1 in the translation-corrected hierarchy.

At each fixed outer $q$ the coefficients of
the finitely many currents in (1) are ordinary
finite numbers. For the second replacement
apply the first to its surviving bilinear at
a finer interior level while holding the other
current fixed. Choose disjoint open neighborhoods
within the allowed region. The possible exterior
words form a finite list at this step. Divide
the required error by one plus the sum of the
absolute coefficients already fixed. This
proves arbitrary accuracy on $V_{7/2}$ using
only separated words of at most **three**
current components. It uses two resolution
limits in this assertion. No common rate at
equal resolutions is implied.

Finally Generation Theorem 2(b) gives density
of separated words in the thirty fields in
the reflection space of all polynomial fields.
Replace the factors one by one by the preceding
construction in disjoint neighborhoods, with
the remaining factors and previously chosen
terms as exterior. The same finite error
division proves
$$
 \boxed{\displaystyle \mathcal H=
 \overline{\operatorname{span}}\{
 [1],\ [J(g_1)\cdots J(g_n)]:
 n\ge1,\ \text{pairwise separated positive-time supports}\}.}       \tag{11}
$$
The current choices include both charges and
arbitrary test components. Multiplication by
the prescribed nonzero channel constants does
not change (11). The result concerns the full
selected reflection space. It gives neither
a vacuum uniqueness claim nor an identity
for unmodified coincident microscopic products.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
