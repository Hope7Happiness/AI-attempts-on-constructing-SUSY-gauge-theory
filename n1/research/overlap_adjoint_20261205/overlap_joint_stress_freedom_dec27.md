# Uniqueness and the two stress improvements on the full common quotient

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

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

* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Older fields (1), Lemma 1, Theorem 2 and Corollary 3](overlap_schedule_older_fields_dec26.md)
  **9619a59c52f07cfea9d24405b46bfa1a675e0575**.
* [Algebra (1), (5), (9), (19) and Theorem 2, Steps 1–2](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.
* [Short (3)–(4), (8)–(9) and Theorem 1](overlap_schedule_short_distance_dec26.md)
  **405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2**.
* [Equations Theorem 1](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Symmetry (1)–(2), Theorem 3, §8 and (17)](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Stress Lemma 1 and (2)](overlap_stress_generators_dec26.md)
  **fab02bb6850cad013f7e8b148a10a9d72a59de5b**.
* [Contacts (1)–(2)](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Operators Theorems 1–2, (2)–(5)](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Real (1)–(5) and §4](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.

## 1. Statement on centered single fields

Use the coupling and period selection of Selection
with vacuum energy density $e=0$. Use the centered
polynomial fields $\overline O(V;g)$ of Symmetry §1,
on a compact smooth profile $g$. In the even space
$\mathcal Q_4$ of single fields through dimension
four divide out exactly the fields that vanish
beside all separated local words. This includes
the independent derivative columns **before**
division. Write $R$ for the neutral bilinear
of Algebra, transferred by $r$ of Older fields,
and use its profile derivatives. In frame components
$\partial_\mu R_\nu(g)=-R_\nu(\partial_\mu g)$.
Use the Euclidean metric $\delta$ and orientation
$\epsilon$ of Algebra (5), so
$$
 \begin{aligned}
  \mathcal C^1_{\mu\nu}
    &=\partial_\nu R_\mu-\delta_{\mu\nu}
       \sum_{\substack{\rho=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
                    \partial_\rho R_\rho ,\\
  \mathcal C^3_{\mu\nu}
    &=\sum_{\substack{\rho,\sigma=1,\ldots,4\\\mathrm{oriented\ frame}}}
          \epsilon_{\mu\nu\rho\sigma}\partial_\rho R_\sigma .
 \end{aligned}                                                       \tag{1}
$$

**Theorem.** Let $S_{\mu\nu}$ have entries in
$\mathcal Q_4$ and transform as a two-index tensor
under the proper signed permutations of the axes.
Assume conservation at separation and the translation
flux of Symmetry (2) around each local field beside
all separated words. Then, for the actual common
stress $\Theta=r\Theta^1$ of Older fields,
$$
          S=\Theta+y_1\mathcal C^1+y_3\mathcal C^3                 \tag{2}
$$
with unique numbers $y_1,y_3$. If $S$ is symmetric
they both vanish. Conversely all of (2) work.
This extends Stress Lemma 1(a) from the old
neutral subspace to the full even quotient, with
a flux hypothesis on the full local family.

## 2. Antisymmetric part

Older fields (1) and Lemma 1 give
$\dim\mathcal Q_4=6+24+85-40=75$.
Its representation of the proper signed
permutations is that of the free quotient.
Indeed $I_q$ in Symmetry Theorem 3 intertwines
these permutations by §8 there. The pulled back
null spaces converge to $\mathcal N^0$ by Equations.
An invariant complement of $\mathcal N^0$, obtained
with an averaged inner product, therefore complements
the pulled back spaces for all sufficiently large
interior levels $q$ of Short §1. It realizes both
representations. This uses no identification of
the two charge projections under $r$.

Use Algebra (1), (9) for the free polynomials.
Dimension three contributes two scalars and a
vector. At weight four the inversion-odd summand
has dimension $40-16=24$, the inversion-even
one $69-24=45$. The two-form representation
is even. Thus the vector and the odd summand
give no maps from two-forms. The two scalars
give none either, as checked below.

For a proper signed permutation $g$ let
$t,t_2,t_4$ be the traces of $g,g^2,g^4$
in the vector representation. The two-form
traces on $g,g^2$ and the symmetric traceless
two-tensor trace on $g$ are
$$
    w=(t^2-t_2)/2,\qquad w_2=(t_2^2-t_4)/2,\qquad
    s=(t^2+t_2)/2-1 .
$$
Use the two spins of Algebra (9). The symmetric
square of $(1,0)\oplus(0,1)$ contains two scalars,
$(2,0)$, $(0,2)$ and one $(1,1)$, since each
three-dimensional symmetric square splits into
its trace and its traceless part and the cross
term is $(1,1)$. Thus the character of the
weight-four even summand in (9) is
$(w^2+w_2)/2+2s+w$.

For completeness the counts below include both
signs of $t$. For each cycle of length $l$ and
sign product $\varepsilon$, its contribution
to the trace of the $k$th power is
$l\varepsilon^{k/l}$ if $l$ divides $k$ and
zero otherwise. For ordinary permutation parity
$\pm1$ keep the sign products with product equal
to that parity. Each cycle contributes $2^{l-1}$
choices of signs with that product.
$$
\begin{array}{c|rrr|rr|r}
 \#&|t|&t_2&t_4&w&s&(w^2+w_2)/2+2s+w\\ \hline
   2&4&4&4&6&9&45\\
  24&2&0&4&2&1&5\\
  64&1&1&1&0&0&0\\
  12&0&-4&4&2&-3&1\\
  48&0&0&-4&0&-1&-1\\
  42&0&4&4&-2&1&5
\end{array}                                                         \tag{3}
$$
The sum of $w$ is $12+48+24-84=0$.
The dimension of the space of covariant
antisymmetric arrays in $\mathcal Q_4$ is the
trace of averaging on the space of linear maps
from two-forms. Since the dual has character $w$,
this dimension is
$$
 \frac{2\cdot6\cdot45+24\cdot2\cdot5+12\cdot2\cdot1
                -42\cdot2\cdot5}{192}=2 .                            \tag{4}
$$

With the factor $1/2$ in antisymmetrization,
the antisymmetric parts in (1) are
$-\mathcal F/2$ and the Hodge dual
$*\mathcal F$, respectively, where
$\mathcal F_{\mu\nu}=\partial_\mu R_\nu-\partial_\nu R_\mu$
and $*$ is Euclidean Hodge duality on two-forms.
The self-dual and anti-self-dual pieces of
$\mathcal F$ are both nonzero by Algebra,
Theorem 2, Steps 1–2, (19). This independence
survives under $r$ by Older fields
Theorem 2(b,c) and the quotient identification
in Corollary 3. On these two pieces the matrix
of the two antisymmetric parts has rows
$(-1/2,1)$ and $(-1/2,-1)$. Its determinant
is one. This proves that (1) exhausts (4).

## 3. Symmetric zero-flux tensors

Contract (1) with a derivative of a profile
in the first slot. For $\mathcal C^1$ the
two resulting second derivatives of the
profile cancel by commutativity. For
$\mathcal C^3$ the Hessian contracts against
an antisymmetric pair. These computations
work in the product with derivatives taken
before restriction. Hence subtract the unique
combination of (1) found in §2 and subtract
$\Theta$ using Symmetry (2). The remaining
class is symmetric, conserved and has zero flux.

Suppose that this remainder is nonzero. Pull
each component back by $I_q^{-1}$ to the fixed
complement in §2 and divide the whole array by
its coefficient norm. This norm is nonzero at
every sufficiently large interior $q$. A
subsequence converges there to a unit tensor,
nonzero modulo $\mathcal N^0$. It is symmetric
and covariant. For every separated test product
of Short Theorem 1 at these scales, test the
conservation identity on the scaled derivative
profile. Test the zero flux with a scaled plateau
around one other label $I_q V$, with the exterior
labels on separated scaled supports. Since
$\partial_\mu(f^{(q)})=a_q^{-1}(\partial_\mu f)^{(q)}$,
multiplication by $a_q$ removes the common
derivative factor in either zero identity.
The scalar mean of a derivative on a compact
test integrates to zero. These are the tests of
Symmetry (17) with right side zero. The normalized
coefficients are bounded, so multilinearity on
a finite basis and Short (9) pass both tests to
the free limit, independently of the unnormalized
size of the remainder.

By the free conserved symmetric tensor calculation
of Symmetry §8, the covariant limit is
$xT^F+yT^X$, where $T^F,T^X$ give the unit
translation flux on the free curvature and
gluino letters respectively. There is no lower
weight contribution. Around the color and frame
contraction of the curvature square the flux is
$x$ times its derivative. Around a nonzero chiral
gluino bilinear it is $y$ times its derivative.
Both derivatives are detected beside separated
words. For example use the reflected scalar
two-point function, a positive constant times
$|z|^{-8}$ or $|z|^{-6}$ at nonzero displacement
$z$ by the free Wick contractions. Its directional
derivatives in a nonzero radial direction have
factors $-8$ and $-6$ respectively. Smooth tests
in disjoint small balls detect them too. Hence
$x=y=0$, contradicting the unit norm. This proves
(2), including uniqueness in the symmetric case.

## 4. Products and generators

The theorem concerns single centered classes.
For a different polynomial representative of
the same class the difference is a centered
null insertion of top at most four. Its full
product difference is Contacts (1)–(2), supported
on the incident diagonals. Even a column with
the name of a total derivative requires this
step if it was introduced independently and
identified only at separation. No null column
has been erased at coincidence.

The real-time field of such a null difference is
zero by the separated heat forms of Operators (2)–(5).
By Real (1)–(5) the two improvements have zero
integrated action on every local word vector
in each energy graph norm. This proves the
same translation generators for every (2).
Dropping centering can only add an invariant
constant matrix, hence a multiple of
$\delta_{\mu\nu}1$ by the signed permutations.
Real §4 excludes every nonzero multiple in
the supersymmetry normalization. The statement
does not classify noncovariant arrays or fields
above dimension four.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
