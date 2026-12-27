# Energy graph bounds for moving a distant insertion past a completed Euclidean product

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

* [Polarization (1)–(4)](overlap_joint_stress_polarization_dec27.md)
  **b06d62a15c79d3fa6c583de635cfc99502ed052b**.
* [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
  **c47c278f5e4a4b6394f08b686e5bd419a4420732**.
* [Outer (1) and §§1–2](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Positive energy (1)–(6)](overlap_full_action_cone_dec26.md)
  **bcb145815c642316efb7af87b585df84a3adaf51**.
* [Local §4 and corollary](overlap_diagonal_density_local_dec26.md)
  **35515869cc1bde938293cc00fcd9a11ad9090df2**.
* [Tempered (1)–(3)](overlap_diagonal_density_tempered_dec26.md)
  **d86d12b4a6a882aa7330ddf524ee465583071b7c**.
* [Space (1)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Operators (1)–(5)](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Real (1)–(3)](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.

## 1. A spatially separated insertion in Euclidean time

Work in the polynomial reflection space $\mathcal H$
of Outer (1) for the time unit vector $e_4$.
Use Selection (1)–(3), including its original
zero energy density and common subsequences.
Let $E$ be a completed product of arbitrary fixed
local fields on a smooth joint test with compact
support in positive Euclidean time. Include all
coincidences of $E$. Let $\mathbf\Theta$ be
time reflection with reversal and write $[E]$
for its positive class. Denote by $H$ the
Hamiltonian and by $\mathbf P$ the three
momenta of Positive energy.

Take a single field $Y$ of fixed top and parity
and a compact smooth time test $b$. For $R\ge1$
let $g_R$ be a smooth spatial profile supported
in $R\le|\mathbf x|\le cR$ with $c$ fixed. For
some fixed real $l$ require bounds $C_j R^{-l}$
on derivatives of every fixed order $j$, including
order zero. One application is
$g_R=\partial_j\chi_R$ with $l=1$ for the
spatial cutoff in Real. Take an open bounded
interval $I$ of real shifts such that on
its closure $b(\,\cdot-s)$ has a common
positive time margin. Put
$$
    v_R(s)=\big[Y(b(\,\cdot-s)\otimes g_R)\,E\big],
                       \qquad s\in I .                              \tag{1}
$$
The moving label stays at a spatial distance
from $E$ for all sufficiently large $R$.
The time supports can overlap. Products are
the original ones with the indicated order.
For an inhomogeneous list expand by parity.

**Theorem.** For all sufficiently large $R$
the vector (1) continues holomorphically to
$$
        \operatorname{Re}z\in I,\qquad
        |\operatorname{Im}z|<R/4
$$
in every energy graph norm. On this rectangle
for every fixed nonnegative integer $k$,
$$
     \boxed{\displaystyle
       \|(1+H)^k v_R(z)\|\le C_{E,b,g,k} R^{3-l}.}                   \tag{2}
$$
Only the fixed derivative bounds of the spatial
profiles enter the constant. The same argument
works with additional powers of a derivative
in $s$ by differentiating $b$. It uses no
separated representation of the internal
positions of $E$.

## 2. Translating the reflected pair in one spatial reconstruction

Partition $g_R$ into the six regions
$\mathbf x\cdot a>R/2$ for $a$ an oriented
spatial coordinate unit vector. They cover
the annulus since some component has modulus
at least $R/\sqrt3$. Use smooth fixed functions
of $\mathbf x/R$ with sum one there. Work on
one piece, retaining the notation $g_R$.
Write $Y_s=Y(b(\,\cdot-s)\otimes g_R)$,
and $T_v$ for translation of supports by $v$.
For real $s-u,s+u\in I$ the kernel of Polarization
(1) is
$$
 \begin{aligned}
 \langle v_R(s-u),v_R(s+u)\rangle
      &=\omega\big((\mathbf\Theta E)
                 (\mathbf\Theta Y_{s-u})Y_{s+u}\,E\big)\\
      &=\omega\big((\mathbf\Theta E)E\,
             T_{u e_4}((\mathbf\Theta Y_s)Y_s)\big).
 \end{aligned}                                                       \tag{3}
$$
Indeed the reflected test is displaced by
$+u$ as is the unreflected one. Moving $E$
across the two fields costs the square of
the same parity sign. The common translation
in the second line is a real Euclidean change
of the two positions, including the reflected
one with its conjugation already performed.

Use $a$ as reflection direction with plane
$x\cdot a=R/4$, shifting the common origin
to that plane. The first group $(\mathbf\Theta E)E$
is on the negative side at distance at least
$R/8$ for $R$ sufficiently large. The second
group $(\mathbf\Theta Y_s)Y_s$ is on the
positive side at distance at least $R/4$.
Translate the first group toward the plane
by $R/8$ and take its inverse reflection,
so the reflection of the resulting word
is precisely the translated first group.
Translate the second toward the plane by
$R/8$. Write $\xi,\zeta_s$ for the two
positive classes after these operations.
Use $R$ large enough that both shifted
regions are strictly positive after the
reflection. Denote the generators of Outer
§1 in this direction by $H_a$ and $P_{a,4}$
for the normal and the tangential $e_4$
translations, respectively. By (3),
$$
   K(s,u)=\left\langle \xi,\,
        e^{-(R/4)H_a-\mathrm i u P_{a,4}} \zeta_s\right\rangle .     \tag{4}
$$
Each of the two heat factors of width $R/8$
can be moved to the second slot. Coordinate
permutation and Positive energy (4), also
Local §4, give $|P_{a,4}|\le H_a$ on this
entire space. Thus the middle operator is
a contraction for $|\operatorname{Im}u|\le R/4$,
holomorphic in the open strip by the joint
spectral calculus. The gap here is spatial
in the original frame. There is no need to
separate $Y_s$ in the original time direction
from $E$.

## 3. Norms, graph powers and the available time range

Tempered (2) on arbitrary translates, integrated
in the sector measure or used in the original
form, gives $\|\xi\|\le C_E$ independently of
$R$. Indeed its squared norm is the expectation
of a fixed number of translated and reflected
compact lists. For $\zeta_s$ cover the moving
spatial region by unit boxes with a translated
smooth partition. There are at most $C R^3$
terms in each of the two test factors. Each
local profile norm through the finite required
order is at most $C R^{-l}$. The squared
norm of a pair of such unit-box terms is
bounded by $C R^{-4l}$ by that same translate
bound with four insertions, even when some
projections meet. Therefore
$$
        \|\zeta_s\|\le C R^{6-2l},\qquad
        |K(s,u)|\le C_E R^{6-2l}.                                  \tag{5}
$$
Only the number of terms in the spatial
partition depends on $R$. Continuity of the
real vectors in (1) and of $\zeta_s$ follows
from the same estimates applied to test
differences. In (4) this gives joint continuity
for real $s$ and complex $u$ in the strip.
Equations (3)–(5) verify all hypotheses of
Polarization. Its exact identity (2) proves
the bound in (2) here for $k=0$ on this piece.
Sum the six continued vectors by the triangle
inequality. No estimate of the inner product
between different pieces is required.

On the real interval a power of $H$ on (1)
is the corresponding positive common test
derivative in time by Outer §1. It expands
into finitely many terms of the same shape
with derivatives of $b$ and of the joint
test of $E$. All these supports still have
the original margins. Thus the $k=0$ proof
continues each such vector with the same
power of $R$. To identify the continued
vectors apply the bounded projection onto
the orthogonal complement of the graph
of $(1+H)^k$ to the pair consisting of the
continued vector and its proposed image.
The projection vanishes on the real interval
and hence throughout the rectangle by
holomorphic uniqueness. This proves (2)
including holomorphy in the graph norm.
Translation of $b$ has derivative $-b'$
on the real interval, so its continued
derivatives agree by the same uniqueness.

In particular smearing $v_R(s-\mathrm i t)$
over $|t|\le\theta R$ with fixed $\theta<1/4$
stays in the proved rectangle. If one uses
instead an insertion whose spatial support
enters that of $E$, (4) is no longer available.
No holomorphic continuation of an arbitrary
coincident product in its separate times
has been assumed or obtained.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
