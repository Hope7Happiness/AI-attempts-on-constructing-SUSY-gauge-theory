# Finite calibration of every simultaneous subtraction on the thirty low fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **9c1bd0aab75a63ef507b481b0668206b772511a9**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Matching §§1–3, (1)–(6)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Reflection §5, (13)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.
* [Low contacts §§1–4, (1)–(5)](overlap_current_comparison_contacts_dec26.md)
  **4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
* [Planes §3, (3)](overlap_dimension_four_planes_dec27.md)
  **979fba2686e3c288d1874050027cc99cd451dcd0**.
* [Inverse §§1–3, (1)–(6)](overlap_dimension_four_inverse_dec27.md)
  **61e94acd67b5cf80edba0475679ed38182c2cc8e**.
* [Stress (1)–(4)](overlap_dimension_four_stress_dec27.md)
  **394760428ddbeb1081768dadd0f44ae3843ed453**.
* [Current contacts §§1–5, (1)–(17)](overlap_current_contacts_dec26.md)
  **45912f1080e1fef6680f00a638a5fa509117777d**.
* [Pair Theorems 1–4 and Corollary 1](overlap_schedule_pair_contact_dec27.md)
  **4dbf7a9d6d18680eb6120b44600230a80212d871**.
* [Null operators Theorem 1 and Proposition 1](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Ward numbers Theorem 1, (26)–(27)](overlap_ward_numbers_dec26.md)
  **104952de812bf6e26c15c6c6e9cc9f2222f0ff49**.
* [Separation §1, (1)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Numbers (1)–(7)](overlap_dimension_four_numbers_dec27.md)
  **8e8a8195463204d1f36d2e93d6d8deba526de73f**.
* [Volume §§1–6, (1)–(9)](overlap_dimension_four_volume_dec27.md)
  **3c92ee439af322716b14d5bf81bbfe63c4451c87**.
* [Sectors §§1–4, (1)–(7)](overlap_dimension_four_sectors_dec27.md)
  **70ea52c6917bcfa1e91eb9951500127561852a50**.

## 1. Target and separated single fields

Take the six bilinears and 24 odd fields of
Matching in the common coordinates. Write $Z$
for the limiting source polynomial of any one
fixed admissible prescription on these fields
with the same singletons as in Volume. Include
the changes of Pair Theorems 2–3, for example.
For its calibration use the original four-space
functional before decomposition. The singletons
have zero mean here by Matching §1. We will give
the full pair field term and **all** the numerical
coefficients for simultaneous separation using
only fixed tests of this limiting functional
and tests of separated single fields. The
auxiliary choices of limit points for the
coefficients of Volume §6 will disappear.
The physical selection defining $Z$ is kept.

At one radius $a_q$ let $S_q$ use just the
separated product of the single fields with
the multiplier of Separation (1) on all pairs.
The constant term is one. This expression
is defined at every $q$ from the single-field
correlations off the pair diagonals. Write
$v$ for a bilinear-valued antisymmetric map
of **two odd input vectors** and $\Psi(v)$
for the source substitution with identity
singletons and just that pair as a nonlinear
field term. It reads the joint profile on
the pair diagonal without differentiation.
The field-order sign is plus $v$, so the
ordered odd product in the source substitution
has the **minus** sign of Low contacts §1.
Composition gives exactly
$$
     \Psi(v)\circ\Psi(w)=\Psi(v+w),\qquad
                      \Psi(v)^{-1}=\Psi(-v),                       \tag{1}
$$
since no output bilinear can enter a new
field term. A pair can enter a numerical
term. All numbers will be in the source
order of Low contacts (3), outside the
pair multipliers.

For a block $I$ with $j$ odd and $b$ bilinear
positions the weight is $w_I=4-j/2-b$.
A multiple block can have a field only at
$j=2,b=0$, and then only the bilinear of
(1). Numerical blocks require even $j$,
$w_I\ge0$ and at most $w_I$ derivatives.
Thus the proposed answer has the form
$$
           Z_q=e^{n_q}\,S_q\big(\Psi(v_q)\big),                    \tag{2}
$$
where composition is on the sources.
The coefficients $n_q$ are local numerical
exponents with zero constant and singleton
parts. No upper bound on the number of
disjoint blocks in the product is imposed.

## 2. A reference family for the estimates

First use any of the coefficient choices
of Volume §6. By (1) and the weight bounds
the resulting product for the prescribed
$Z$ has the form
$$
       Z_q^0=e^{n_q^0}S_q\big(\Psi(v_q^0)\big).
$$
Indeed for the original common prescription
this is immediate from Tuning §5 and Numbers
(6). A fixed change $e^s Z_{\rm common}(\Psi(w))$
adds $w$ to its field map and replaces its
numerical exponent by $s$ plus the old one
evaluated on $\Psi(w)$. The new error is
the original error on a finite sum of joint
tests, independent of $q$ before applying
the approximation. A diagonal restriction
with derivatives on the new coordinates
acts by the ordinary chain rule on the
original positions. The sum of the two
deficits $4-7/2$ on a pair equals $4-3$.
Consequently all the estimates of Volume
(9) and Sectors (1), (4)–(7) apply to this
family in the changed prescription. In
particular for $M=M_{0,q}$ and every
$\epsilon>0$,
$$
 \begin{aligned}
 |v_q^0|&\le C_\epsilon M^\epsilon,\\
 |(n_q^0)_{I,\beta}|&\le C_{\epsilon,I} M^{w_I-|\beta|+\epsilon},\\
 |(Z_q^0-Z)_I(\Phi)|&\le C_I M^{-1/8}\|\Phi\|_{C^r}.                \tag{3}
 \end{aligned}
$$
Use normal coordinates as in Planes (3)
for a number, dropping integrated tangential
derivatives. All constants in this note can
depend on the fixed probes and the compact
box. A term of the fixed change which is
a pure number has zero difference on an
empty sublist. For several groups separated
by positive gaps the change factors over
them, so the estimates retain the separate
powers per difference.

## 3. Six tests of the pair

Fix once the physical scale, profile $g$
and invertible six-by-six reflected bilinear
matrix $G^2$ of Matching (5)–(6) in the limit.
Let $f$ equal one near the support of $g$,
with both profiles away from the reflected
support. Denote the six reflected tests by
$B_l^R$ as in Low contacts (4). For each
ordered pair of odd fields $O_i,O_j$ first solve
for $v_q^{\rm test}(O_i,O_j)$ by
$$
 \begin{split}
 (G^2 v_q^{\rm test}(O_i,O_j))_l
   ={}&\omega\big(B_l^R\,T(O_i(f),O_j(g))\big)\\
     &-\omega\big(B_l^R\,
             S_q(O_i(f),O_j(g))\big) .                             \tag{4}
 \end{split}
$$
Here $T$ denotes the target product of $Z$,
and in the second line $S_q$ denotes the
separated insertion before expectation.
The probe support is fixed as $q$ changes.
The distances to it exceed the support
radius of the pair multiplier for large
$q$. Thus its cross factors are one.

To ensure the antisymmetry of the result,
take
$v_q(O_i,O_j)=(v_q^{\rm test}(O_i,O_j)
-v_q^{\rm test}(O_j,O_i))/2$ in the **labels**,
keeping $f,g$ in the indicated positions. By multilinearity
it suffices to do this on a basis. The
equations are the corresponding antisymmetrized
probe conditions. If the prescription is
equivariant under the signed spin symmetries,
charge and reflection, and $\eta$ is radial,
one can average the resulting **map** over
these finite symmetries, conjugating for
antilinear elements. In Reflection (14) the
conjugation reverses the two odd inputs, so
restoring their original order gives a minus
sign in the transported field map. In that
case the probe
condition is the average of the transported
solutions. No average of the products of
several pairs is intended.

To verify the error use (3) for the active
pair with the reflected exterior. Its
numerical correction multiplies the zero
one-point function. The field correction
uses $fg=g$ and gives $G^2 v_q^0$ with
exactly the sign in (4). Thus in the fixed
finite-dimensional coordinates
$$
                         |v_q-v_q^0|\le C M^{-1/8}.                  \tag{5}
$$
For the averaged variant, the transported
reference expressions each have (3) in
the original integrated tests, by symmetry.
They all give (5) against the unaveraged
probe solution, so all their maps differ
by at most $C M^{-1/8}$. This justifies
averaging even without assuming symmetry
of the auxiliary choices of §2.

Let $w=v_q-v_q^0$. Define a comparison
expression
$$
       Z_q^1=Z_q^0(\Psi(w))
          =\exp\!\big(n_q^0(\Psi(w))\big)
                                S_q\big(\Psi(v_q)\big).             \tag{6}
$$
Then $Z_q^1-Z$ has the error bounds of (3).
Indeed use $Z_q^0-Z$ unchanged, and on the
difference $Z_q^0(\Psi(w))-Z_q^0$ every
partition has at least one factor $w$.
The remaining **whole** $Z_q^0$ on each
collapsed test has a uniform bound by (3)
and the target bound. This proof applies
to the insertion norms of Sectors as well.
It avoids multiplying (5) by the growing
coefficients of an uncompensated product.
In (6) the exponent still satisfies the
numerical bound of (3).

## 4. A finite list of numerical tests

In the integrated source algebra at the
chosen four-space limit form
$$
             D_q=\log Z-\log S_q\big(\Psi(v_q)\big).               \tag{7}
$$
The second term means the logarithm after
substitution. It exists exactly at fixed $q$
since the constant term is one. On a block
$I$ with $|I|\ge2$, even $j$ and $w_I\ge0$
use coordinates $x,u$ of Planes §3 with $x$
the common point, $u$ independent relative
coordinates. Choose a fixed compact smooth
$g_0$ with $\int g_0=1$ and a compact smooth
$\chi$ equal to one near zero. For each
relative multi-index $\beta$ with
$|\beta|\le w_I$ set
$$
 \begin{aligned}
    \Phi_\beta(x,u)&=g_0(x)\,u^\beta\chi(u)/\beta!,\\
    (n_q)_{I,\beta}&=(D_q)_I(\Phi_\beta),\\
    (n_q)_I(\Phi)&=
       \sum_{\substack{|\beta|\le w_I\\\mathrm{relative\ derivatives}}}
             (n_q)_{I,\beta}
             \int (\partial_u^\beta\Phi)(x,0)\,d^4x .              \tag{8}
 \end{aligned}
$$
On all other sets take zero. Source coefficients
in (7) on joint tests use the tensor products
on disjoint sublists, with their permutation
signs. All distributions have finite order on
compact sets at fixed $q$. Thus (7) on the
tests of (8) is specified without a new product
of distributions on the same argument. If
desired one may take product cutoffs on the
original positions equal to one near the
support of $g_0$ on the diagonal, taking one
position as the center. Then the polynomial
in differences gives finitely many tensor
tests directly by the binomial formula.
Use this last choice throughout for a finite
list of ordinary tensor moment readings.

The operation in (8) is a projection on the
local numbers of that order. In fact for
all the allowed $\alpha,\beta$,
$$
         \int(\partial_u^\alpha\Phi_\beta)(x,0)\,d^4x
                                  =\delta^\alpha_\beta .
$$
Use the graded average of the projection
over permutations of the positions. In
detail conjugate the test projection by
each permutation, acting also on the label
list, and average the results with equal
weights. It still fixes all the allowed
local numbers, since the span is invariant
and each conjugate is the identity there.
One can include the signed and antilinear
symmetries of §3 the same way. This ensures
the sublist and permutation laws even if
the auxiliary relative coordinates were
chosen by an ordering. The profiles for
these tests are fixed for each set size.
No external probes are modified by the
projection.

For the proof put $n_q^1=n_q^0(\Psi(w))$
as in (6). Then
$$
       D_q-n_q^1=\log Z-\log Z_q^1 .
$$
Every term of the right hand side is
bounded on each fixed test by $C M^{-1/8}$
after telescoping the finite powers as in
Volume §6. On tensor tests use (6) and the
uniform bounds on each sublist, and on
joint tests use the same Fourier argument.
The projection fixes $n_q^1$, so
$$
                 |(n_q-n_q^1)_{I,\beta}|
                             \le C_I M^{-1/8}.                      \tag{9}
$$
This is an estimate of coefficients in
fixed normal coordinates. For forbidden
sets $n_q=n_q^1=0$. Formula (2) now gives
$Z_q=\exp(n_q-n_q^1)Z_q^1$. By (9) and
the bounds on the full sublists of (6),
$$
 \boxed{\displaystyle
        |(Z_q-Z)_I(\Phi)|\le C_I M^{-1/8}\|\Phi\|_{C^r}.}            \tag{10}
$$
Both coefficient bounds of (3) hold for
$v_q,n_q$. The difference in (7) need not itself be
local at finite $q$. Only its projection
is used as a local number.

To see the insertion assertion explicitly,
(6) and the last exponential identity
hold before any exterior pairing, by
(1) and the ordered block expansion.
On each changed group expand the difference
as the original error, an expression with
at least one $w$, or one with at least
one coefficient of (9). For a separated
product of $h$ such differences retain
all remaining unexpanded differences as
groups in Volume or Sectors. Each of the
other designated groups has already supplied
$M^{-1/8}$ from (5) or (9). Diagonal
restrictions and numerical integrations do
not enlarge the group supports. Thus the
gain remains $M^{-h/8}$ in the corresponding
bounds, including inside the slabs. For the
Schwartz estimate use the same factorization
over gaps and telescoping as in Sectors §3.
For the retained measuring apparatus perform
the full evaluation of Sectors (6) once.
The tests of (4) and (8) are never taken
in a new sector or with a different spectator.

## 5. Amount of input and meaning of the calibration

The only nontrivial numerical blocks require
$$
                   j+2b\le8,\qquad j\ \text{even}.
$$
At $j=8$ there is just the undifferentiated
relative jet with $b=0$. Thus for a fixed
basis the completed target readings needed
by (4) and (8) form a **finite** family
independent of $q$ and independent of the
length of later words. The remaining inputs
in these formulas are separated products
at the specified radius, including the
ones at smaller list sizes in the logarithm.
In particular (8) uses the already calibrated
pair when it is nested in a numerical block.

Any two choices made in the estimates of
§2 yield the same formulas (4), (7)–(8)
for the prescribed probes. A change of the
probes can alter the finite-radius result
but has the same limit by (10). The calculation
does not determine numerical expectation
values from symmetry alone. It uses the
completed target on the stated finite
tests. It does not change the normalization
of a current, imply uniqueness of the
physical selection, or compare with the
unmodified microscopic marked variation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
