# Translation contacts of the original products at every derivative order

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
* [Contacts (1)–(4) and §4](overlap_full_action_contacts_dec26.md)
  **8bfeb1bac0f827d795692e19a75b7237e6197959**.
* [Orders (1)–(5)](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Outer §§3–4 and (4)](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Ward §§1–4, (1)–(5)](overlap_full_action_ward_dec26.md)
  **607f2d52319db1f4cb2e03dc23d88e2f89852852**.
* [Angular §§1–2 and (1)](overlap_full_action_angular_dec26.md)
  **c8fba3ce8c9d555f1e94685377ab3d878ab79918**.
* [Covariance (1)–(5)](overlap_full_action_covariance_dec26.md)
  **1557853631869268666bd7bf68d3ff42cfce6106**.
* [Symmetry §§1–2 and (1)–(5)](overlap_schedule_symmetry_dec26.md)
  **3d37f7dc1b91786a7556e9a66f32785911267f97**.
* [Translations (1), (5) and §3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Real (1)–(5)](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.
* [Algebra (5)](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791**.

## 1. Translation against a general local profile

Fix the choice of Selection with vacuum energy
density $e=0$. Use the completed products $T$
of Contacts including the scalar correction
of Translations (5). At the first position $x_0$
use the literal symmetric average of the centered
stress representative $\Theta_{\mu\nu}$ as in
Outer §4. In particular interchanging $\mu,\nu$
is an identity before taking any products.
Use $I$ for all other positions with the ordered
centered labels $F_I$ of tops $\Delta_i$, and
$\Phi$ for their smooth compact joint test.
Independent polynomial columns, equations,
both currents, arbitrary further stresses and
profile derivatives are all allowed. Restore
each one-point mean by linearity, integrating
its identity position separately. All equalities
of insertions below hold in expectation beside
every exterior $W$ of Contacts §1 with the stated
positive margins from the active supports.

For a nonempty incident set $A\subset I$, use
the weighted common point $y$, multiplicities,
normal derivatives $d^A$ of Orders (1), and
$$
       w_A=4+\sum_{\substack{i\in A\\\mathrm{labels}}}(\Delta_i-4).
$$
A block output is a centered representative in
the nested complements $U$ of Orders §2 on a
normal derivative of $\Phi$ at the diagonal of
$A$, or the integral of this test for a number.
Let $\beta$ index a basis of normal derivative
monomials, with one redundant direction omitted
per axis. Use $(d^A)^\beta$ for such a monomial.
The degree is output top plus normal order.
For an identity the top is zero. Multiplication
of a diagonal test by a smooth coefficient
always precedes the profile derivatives inside
the output field. Complete the output with the
remaining labels in $T$. Use the sign
$\epsilon(A,I\setminus A)$ for moving $A$
to the front in order, counting swaps of odd
inputs. A sum of block outputs includes this
sign for each term.

For a compact smooth function $f$ and fixed
translation axis $\nu$, consider the following
sum with the plus profile-derivative convention
of Ward, the negative of distributional divergence
for the first term:
$$
 \begin{aligned}
  &\sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ frame}}}
     T(\Theta_{\mu\nu}\, F_I)
          ((\partial_\mu f)(x_0)\Phi)\\
  &\hspace{8mm}
    +\sum_{\substack{i\in I\\\mathrm{positions}}}
        T(F_I)\big(\partial_{x_i^\nu}(f(x_i)\Phi)\big) .
 \end{aligned}                                                       \tag{1}
$$
The derivative on the second line acts on
**both** factors. This fixes the choice of
local translation on scalar insertions.
In particular that line gives zero on a
differentiated identity slot upon integration.

**Theorem.** Expression (1) is exactly
$$
 \boxed{\displaystyle
    \sum_{\substack{\varnothing\ne A\subset I\\\mathrm{incident\ labels}}}
        \epsilon(A,I\setminus A)
      \sum_{\substack{\alpha\\1\le|\alpha|\le w_A+1\\\mathrm{profile\ derivatives}}}
        T\big(C_{\nu,\alpha}(F_A)\,F_{I\setminus A}\big)
                 ((\partial^\alpha f)(y)\,;\Phi) .}                 \tag{2}
$$
The semicolon in a test signifies multiplication
on the diagonal after the indicated normal
derivatives on $\Phi$. The multi-index $\alpha$
counts derivatives of the test $f$ in the four
frame directions. Every $C_{\nu,\alpha}$ is
a block output of degree at most $w_A+1-|\alpha|$.
There is no undifferentiated $f$ term. The
coefficients are fixed by the original products
via (3)–(4) below. Their antisymmetric part
at first order is fixed by the angular action
as in (5). In particular the allowance for high
derivatives in (2) does not modify either rigid
motion.

## 2. Coefficients from the products

At the first position take the centered null
label of top five given by the first line of
(1) on $f$. It is in the separated null space
by Outer §3. Use Contacts (1)–(2) in the
coordinates of Ward §1, with extra normal
coordinate $x_0-y$. The extra normal derivative
is $\partial_{x_0}$ with $A$ held fixed.
The other normal derivatives preserve $y$
with $x_0$ fixed. Apply Contacts once to the contracted
null label, summing $\Theta_{\mu\nu}e_\mu$
over the frame before reduction, with
$e_\mu$ the profile derivative of Symmetry §1.
The separate summands need not be null.
Denote its
output at extra derivative $\alpha$ by
$C^{\,0}_{\nu,\alpha}(F_A)$. This is the block
output for the first line of (1) alone,
now including $\alpha=0$.

For the second line use $R_{D_\nu}$ of Ward §2.
Keep the separate contribution from position $i$
in $A$, denoted by $R_{D_\nu,i}(F_A)$. It is
the representative of $F_i e_\nu$ on a singleton,
and the contact from its null part on a larger
set. It includes the sign moving $i$ first inside
$A$. The derivative has already been used in
that label. Evaluate the remaining normal
derivatives on $f(x_i)\Phi$. On the diagonal
the derivative $d^A_{j,\lambda}$ on that factor
$f$ gives
$(\mathbf 1_{j=i}-m_j/m_A)\partial_\lambda f$,
where $m_j$ is the multiplicity and $m_A$ their
sum. Here $\mathbf 1$ is the indicator.

Thus for formal commuting variables $p_\lambda$
recording $\partial_\lambda$ on $f$, the
coefficient formula is
$$
 \begin{aligned}
 C_{\nu,\alpha}(F_A)
   &= C^{\,0}_{\nu,\alpha}(F_A)\\
   &\quad+[p^\alpha]\!
     \sum_{\substack{i\in A\\\mathrm{positions}}}
       R_{D_\nu,i}(F_A)
       \Big|_{d^A_{j,\lambda}\ \mapsto\
            d^A_{j,\lambda}+(\mathbf 1_{j=i}-m_j/m_A)p_\lambda}.
 \end{aligned}                                                       \tag{3}
$$
Here $[p^\alpha]$ extracts the ordinary monomial
coefficient and only the **normal derivatives**
are substituted. The displayed substitution
preserves their linear relations. It is just
the product rule, including its binomial
coefficients. The same formula at $\alpha=0$
gives $R_{\mathsf p_\nu}+R_{D_\nu}=0$ by Ward
(3), for each $A$, each field coefficient
and each number separately. This proves (2)
and its degree bound. If $I$ is empty the
centered null label gives zero beside $W$.
For constants on a neighborhood of the
incident positions the right side vanishes,
and the sign in (1) reproduces Ward (2).

Here is also a direct evaluation of (3) without
using any decomposition of the microscopic
currents into free fields. Order by increasing
length of $A$. Evaluate (1) on that sublist,
subtracting (2) for all its proper incident
sets. Extend (1) to a joint test of $x_0,x_I$
by linearity. In its second line first restrict
$x_0=x_i$, then differentiate the resulting
function at $i$. In (2) first take the root and
spectator normal derivatives separately, then
restrict. This extension follows by smooth
tensor product density on compact boxes and
Translations §3, since there are finitely
many restrictions and derivatives. Use, for
each $\alpha,\beta$, the joint test given by
$$
       \frac{(x_0-y)^\alpha}{\alpha!}\,
       \frac{u^\beta}{\beta!}\,\chi(x_0-y,u)\,g(y) ,
$$
where $u$ is the linear coordinate dual to
the independent $d^A$ and $\chi$ is compact
smooth and one near zero. The common profile
$g$ and exterior probes are those of Contacts
§2, with a sufficiently small normal support.
Write $b_{\nu,\alpha,\beta}$ for the collected
residual pairings just described. With $P$ the
square detecting matrix in the centered field
and number basis at the remaining top,
$$
  \boxed{\displaystyle
  \text{coefficient column at }(\nu,\alpha,\beta)
                =P^{-1}b_{\nu,\alpha,\beta}.}                        \tag{4}
$$
Indeed every other jet on the total diagonal
vanishes. Connected probes separate the centered
columns, and the unit-integral test at $W=1$
reads the numerical column. For an empty
coefficient space there is nothing to solve.
The matrix can be selected once per top, parity
and test box. The result is independent of
that choice by existence in (3) and separation.
Equivalently take the same tests on the original
completed cutoff products, with the earlier
proper terms evaluated by the same recursion.
The finite matrices converge in the cutoff
then period limits to the invertible ones,
as in Contacts (3), so each fixed recursion
converges. At the cutoff these projected values
need not already be exact contacts.

## 3. First moments and all orders of insertion

For different axes $\rho,\sigma$ write $e_\rho$
also for the unit derivative multi-index in
$\alpha$. On $U$ the following equality holds
as block outputs, with the spin action
$\Sigma_{\rho\sigma}$ of Symmetry and the angular
contacts $B_X$ of Angular (1) for displacement
$x_\rho e_\sigma-x_\sigma e_\rho$:
$$
 C_{\sigma,e_\rho}(F_A)-C_{\rho,e_\sigma}(F_A)
       =
  \begin{cases}
     \Sigma_{\rho\sigma}F_i & A=\{i\},\\
     B_X(F_A)               & |A|>1 .
  \end{cases}                                                       \tag{5}
$$
Use $f(x)=x_\rho$ times an enclosing plateau
with $\nu=\sigma$ in (1), and subtract the
exchanged expression. On the left, the two
terms of the stress with the undifferentiated
plateau cancel before evaluation. The shell is
the angular flux. The other line of (1) is
the orbital test derivative with the plus sign,
since $\rho\ne\sigma$. On the right of (2)
only the first derivatives survive. This proves
(5) by Angular (1) and the coefficient detection
of Ward §1. For arbitrary original labels the
left side of (5) is still computed by (3).
Its sum in (2) is the actual angular flux plus
the orbital test derivative. One may evaluate
the flux using Covariance (1), (5) on the
spectators, keeping the contact terms of every
null input.

To specialize to a different stress representative
of the same centered class, write the difference
in each component as a centered null of top four.
Use Contacts on it **on the derivative test**
in (1), adding the resulting incident terms.
They have degree bound $w_A$ before counting that
test derivative. If symmetric averaging has
been dropped, keep the two undifferentiated
plateau terms in the angular calculation.
For the two exact derivative improvements of
Algebra (5) used in Real, the additional first
line of (1) vanishes on every joint test.
In the first improvement the two orders of the
mixed profile derivative commute. In the
second, the two contracted derivatives are
symmetric and the orientation tensor is
antisymmetric. For a separately prescribed
column identified with such a derivative
only at separation, add its null difference
as above.

All formulas retain the complementary completed
products. Thus another divergence can appear
as an input in (1). For several divergences
expand the original expressions by multilinearity,
with derivatives on their own profiles before
restriction. To compare coefficients in different
orders, use the positive multiplicities of Orders
on the entire original list and the original
divergence labels. In those coordinates Orders
(2), (4)–(5) give the same final coefficients in
each order, including terms in which the first
contact contains the next divergence. For
comparison with (2) here one splits each
derivative into normal and common parts as in
Ward §1 and Orders §1. Common derivatives moved
to field labels are again resolved by Orders
(4) if they acquire null parts. A number
integrates its common derivative to zero.
This procedure terminates on any fixed list:
a new contact of a null label strictly shortens
it, and a surviving singleton keeps its own
profile derivatives in its representative.
Detection on the final blocks gives equality
in the same normal coordinates. No claim of
termwise commutation of individual proper
blocks in different coordinates is necessary.

These are distributional identities of the
original products, without a change of sources.
They do not identify an independently defined
microscopic displacement tensor.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
