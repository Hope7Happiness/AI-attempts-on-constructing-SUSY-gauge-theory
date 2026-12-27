# Two endpoint estimates and the time average of a distant insertion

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

* [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
  **40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**.
* [Operators (1)–(5), (23)](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.
* [Slab (1)–(3)](overlap_diagonal_density_slab_dec26.md)
  **3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
* [Local §4 and corollary](overlap_diagonal_density_local_dec26.md)
  **35515869cc1bde938293cc00fcd9a11ad9090df2**.
* [Positive energy §4 and (6)](overlap_full_action_cone_dec26.md)
  **bcb145815c642316efb7af87b585df84a3adaf51**.
* [Outer (1) and §1](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Space (1), (6)–(7)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
* [Real (1)–(3)](overlap_joint_stress_real_dec27.md)
  **2963efb39779780601048ba6d19fcc145df15187**.

## 1. An insertion at either end of a slab

Use Strip §1, including its selection. Fix a
homogeneous completed Euclidean product $E$
in the open slab $0<x_4<\tau$ with positive
margins. Use all its internal contact terms.
Write $A=\mathbf O(E,\tau)$ for its bounded
operator of Slab (2), so $A\Omega=[E]$ on
the vacuum $\Omega$. Choose $0<\delta<\tau$
strictly below its earliest time. The empty
product is allowed with $A=e^{-\tau H}$.
Write $Y$ for a centered polynomial field
of either parity, with sharp form
$\varphi_Y(g_R)$ of Operators (1)–(3).
Here $g_R$ is supported in $|\mathbf x|\le cR$,
with derivatives of each fixed order bounded
by $C_j R^{-l}$ for $R\ge1$. No inner radius
is required until §3. In particular
$|g_R|_{*,j}\le C'_j R^{3-l}$ in the
spatial norm of Operators §1.

For the real time variable $t$, take
$\eta_R(t)=R^{-1}\eta(t/R)$ with
$\eta$ smooth compact and supported in
$[-\theta,\theta]$, $0<\theta<1/4$.
Write $Y(\eta_R\otimes g_R)$ for the
real-time operator of Operators (4).
For clarity use $s$ for Euclidean time.
For $0<s<\delta$ and $s>\tau$ respectively
use the following vectors at $z=s-\mathrm i t$:
$$
 \begin{aligned}
     L(z)&=e^{-zH}\varphi_Y(g_R)e^{zH}[E],\\
     U(z)&=(-1)^{|E||Y|}
          A\,e^{-(z-\tau)H}\varphi_Y(g_R)\Omega .
 \end{aligned}                                                       \tag{1}
$$
Here $|E|,|Y|$ are parities. Heat factors
multiply the sharp forms on both sides,
using $\Omega=e^{-H}\Omega$ and
$[E]=e^{-\delta H}[T_{-\delta e_4}E]$.
Thus (1) is holomorphic on the indicated
open strips in every graph norm of $H$ by
Operators (1) and Slab (3).

On testing in real $s$ with supports in
these intervals, (1) gives exactly the
class of the Euclidean insertion $Y$ to
the **left** of the product $E$. To verify,
for any $0<b<\delta$ consider the slab
of width $b$ for a smooth time test
supported in $(0,b)$. For one insertion
there the operator is the integral on
that test of
$$
               e^{-sH}\varphi_Y(g_R)e^{-(b-s)H}.                    \tag{2}
$$
Indeed pair on separated word vectors,
shift the origin to $b/2$, and apply
Operators (2) with time argument $s-b/2$,
using the heat shifts of both exterior
vectors by $b/2$. Each exterior has the
required margin. The integral is bounded
by the two gaps in (2) and the actual
operator is bounded by Slab (2), so equality
extends by Local §4. Apply (2) to
$[T_{-b e_4}E]$ for the lower end, choosing
$b$ above the test support. Above $\tau$
use the same one-insertion formula on the
vacuum after translation by $-\tau e_4$.
Composition with $A$ gives the second
formula in (1), with the sign from moving
$Y$ through $E$. No assumption on the
respective times **within** $E$ is used.

## 2. Endpoint evaluations to any fixed order

Fix an integer $n\ge1$. Choose compact smooth
real profiles $b_-,b_+$ in $(0,\delta)$
and $(\tau,\tau+1)$ with
$$
    \int s^j b_-(s)\,ds
       =\int(s-\tau)^j b_+(s)\,ds
       =\mathbf 1_{j=0},\qquad 0\le j<n .                           \tag{3}
$$
Use a nonnegative bump positive on an
interval in the prescribed support and
multiply by a polynomial of degree less
than $n$ in the respective coordinate.
The moment matrix is positive definite
by integrating the square of a real nonzero
polynomial against this bump. The profiles
may change sign. Their choice is fixed
independently of $R$.

**Lemma.** For every fixed energy power $k$
the following errors have norm at most
$C_{E,Y,\eta,n,k} R^{3-l-n}$ after
application of $(1+H)^k$, with dependence
also on the fixed profiles and spatial bounds:
$$
 \begin{aligned}
 &\int b_-(s)\eta_R(t)L(s-\mathrm i t)\,ds\,dt
             -Y(\eta_R\otimes g_R)[E],\\
 &\int b_+(s)\eta_R(t)U(s-\mathrm i t)\,ds\,dt
             -(-1)^{|E||Y|}A\,Y(\eta_R\otimes g_R)\Omega .
 \end{aligned}                                                       \tag{4}
$$

To prove this integrate (1) in $t$ first.
On the lower strip the vector at real $s$
after integration is
$e^{-sH}Y(\eta_R\otimes g_R)e^{sH}[E]$,
and on the upper strip it is
$(-1)^{|E||Y|}A e^{-(s-\tau)H}Y(\eta_R\otimes g_R)\Omega$.
These formulas follow in sharp form pairings
by Operators (3)–(4) and then as vectors
by (5) there. They extend continuously to
the endpoints $0,\tau$ in every graph norm.
For $j$ derivatives in $s$ of either integrated
vector replace $\eta_R$ by
$(-\mathrm i)^j\eta_R^{(j)}$ in the same
formula. Indeed $\partial_s=\mathrm i\partial_t$
on (1) at $z=s-\mathrm i t$. Integration by
parts has no boundary terms. The derivatives
extend continuously too. On the lower support
and the way down to zero, $e^{sH}[E]$ stays
bounded in each fixed graph norm by the
strict gap from $\delta$. At the upper end
use the heat on both ends of $A$ from Slab (3).
By Operators (5), the norm through power $k$
of either $j$th derivative is at most
$C_{j,k} R^{3-l-j}$: all time derivative
integrals cost the corresponding powers of
$R^{-1}$, and the spatial cost is $C R^{3-l}$.
Taylor's formula with integral remainder and
(3) prove (4). There is no unregularized
sharp-time ket at either endpoint in this
argument.

## 3. Moving a distant time profile to the upper end

Assume now that $g_R$ is also supported
outside the open ball of radius $R$. Fix
a compact smooth Euclidean profile $b$
in positive time. Use the vector $v_R$
of Strip (1) for this $b$. Take $L_0>0$
so that $b(\,\cdot-L_0)$ is supported
strictly above $\tau$. Choose the interval
of Strip to contain $[0,L_0]$ with its
required positive lower margin. For real
$s\in[0,L_0]$ define
$$
                 V_R(s)=\int\eta_R(t)v_R(s-\mathrm i t)\,dt .
$$
Suppose for $0\le j<n$, in the ordinary
vacuum norm,
$$
       \|Y(\eta_R^{(j)}\otimes g_R)\Omega\|
                              \le C_j R^{\gamma-j} .               \tag{5}
$$
Then
$$
 \begin{aligned}
      \|(1+H)^k V_R(0)\|
         &\le C_k\big(R^\gamma+R^{3-l-n}\big),\\
      \|(1+H)^k(V_R(0)-V_R(L_0))\|
         &\le C_k\big(R^{\gamma-1}+R^{3-l-n}\big).
 \end{aligned}                                                       \tag{6}
$$

In fact by Strip (2) and integration by
parts as above,
$$
    V_R^{(j)}(s)=(-\mathrm i)^j
              \int\eta_R^{(j)}(t)v_R(s-\mathrm i t)\,dt,\qquad
    \|(1+H)^k V_R^{(n)}(s)\|\le C_k R^{3-l-n}.
$$
Near $L_0$ use the upper formula of (1)
integrated against the shifted profile $b$.
It holds first at real shifts and then at
the needed complex arguments by uniqueness
on the vertical strip in which the shifted
support stays above $\tau$. In particular
$$
   V_R^{(j)}(L_0)=(-1)^{|E||Y|}(-\mathrm i)^j
       A\int b(r)e^{-(r+L_0-\tau)H}\,dr\,
                      Y(\eta_R^{(j)}\otimes g_R)\Omega .             \tag{7}
$$
Use (5) and boundedness of $(1+H)^k A$.
Taylor expansion from $L_0$ to zero with
the displayed $n$th derivative estimate proves
both inequalities in (6), omitting the constant
term for the second. This use of a finite
number of derivatives is uniform for a time
width proportional to $R$.

There is a useful special case. If $b=b_-$
of (3), the first estimate of (4) identifies
$V_R(0)$ with the real smeared field on $[E]$
up to its stated error. The integral at
$L_0$ in (7) has $\int b=1$. If also
$\|H Y(\eta_R\otimes g_R)\Omega\|\le
C R^{\gamma-1}$, one can replace its heat
multiplier by the identity at cost
$C_k R^{\gamma-1}$, since
$|e^{-u\lambda}-1|\le u\lambda$ for
$u,\lambda\ge0$. Hence
$$
 \begin{aligned}
   &\|(1+H)^k\big(Y(\eta_R\otimes g_R)[E]
        -(-1)^{|E||Y|}A Y(\eta_R\otimes g_R)\Omega\big)\|\\
   &\hspace{20mm}\le C_k\big(R^{\gamma-1}+R^{3-l-n}\big).
 \end{aligned}                                                       \tag{8}
$$
No uniform estimate on arbitrary input
vectors in the Hilbert completion follows
from this estimate on completed products.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
