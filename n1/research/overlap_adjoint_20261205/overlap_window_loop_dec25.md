# One Gaussian pair in the two fitted fermion coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [tree (1)–(3)](overlap_window_tree_dec25.md),
blob **002b3d6d8e26d18537b122bae1a9df1d572a4d68**,
through **6708d10b8de1470701133797cebecdb77a17ffad**.
This calculation gives arrays on the cover.
The signed mass and kinetic conditions are those
of [scalar §1](overlap_charged_scalar_dec25.md)
and [wave (1)](overlap_occupied_wave_dec24.md),
blob **98e52052436fd601bd05b5449c38bdfced0c89c0**.
We first bound the arrays. Comparing with the
integrated coefficients is a separate step.

## 1. The Wick operation and its connected term

At step $j+1\to j$ write $F$ for the sum of the
incoming classical pairs $F_{j+1}^u/L$ of tree,
using all sites for translation kernels, or only
the $L^4$ children for the coefficient assigned
to one output root $o$. Use the latter convention
in every term linear in $F$ for a rooted output.
Let $\mu$ have square zero and designate the
signed mass at output in lattice units.
Thus $\mu F$ inserts mass $\mu/L$ on the input.
All excitation coefficients below use the
positive logarithm of [action (4)](overlap_charged_action_dec25.md)
in the stated spin order, without the letter weights.

At identity let $\mathcal T$ mean the flat
zero-wave operation (6)–(7) of
[rectangular transfer](overlap_occupied_determinant_dec24.md),
blob **99ccc444c8cc938df7160bc6f07061d8c77ef898**,
on a polynomial in the input excitations.
It includes **all** internal contractions and
the projected output letters. The common line
is divided out, so $\mathcal T1=1$. Write
$[\,]_{>0}$ for deletion of exterior degree zero.
In particular $\mathcal T F=F_j^o(0)$ for the
rooted sum. For an incoming unmarked correction
$W$ and a mass correction $\mu V$ in the exponent,
both of first order in a second parameter $\xi$
with $\xi^2=0$, the coefficients of $\xi,\xi\mu$
in the transferred logarithm are
$$
 \left[\mathcal T W\right]_{>0},\qquad
 \left[\mathcal T V+\mathcal T(WF)
                    -(\mathcal T W)(\mathcal T F)\right]_{>0}.     \tag{1}
$$
Indeed expand $e^{\mu F+\xi(W+\mu V)}$ before
applying $\mathcal T$, then take the logarithm.
In the difference only pairings with a contraction
from $W$ to $F$ remain. The signs of the other
pairings agree because an entire even word moves
past another with positive sign. In particular
an incoming four-slot coefficient can give a
mass correction on two **or** four slots.
Its six-slot product cancels. This subtraction
also cancels the disconnected closed trace.

## 2. The conditional covariance

For the undressed step at fixed fine and coarse
links use $W(a,B)$ of [mixed (1)](overlap_occupied_mixed_dec24.md),
blob **0acf56e684731b3bb5b6cabfb00e02c4c1bd8326**.
Here the arguments distinguish this occupied
exponent from the input $W$ of (1).
Add to it $\mu$ times the open image of
$F$ using the incoming gauge jets, the
actual two ends and the occupied graph at
those links. Call this sum $W(a,B;\mu)$.
There is no closed pairing of $F$. The
open product commutes with the common
displacement, so this insertion is additive
in the outgoing logarithm, also at nonzero
links. Its constant term in the link variables
is $\mu F_j^o(0)$. For $k=1,2$ let $W_k(a,B;\mu)$
be the homogeneous Taylor degree $k$ in the
two link arguments. Use the same rooted
fine slice as in mixed and write $Z$ for a
centered Gaussian on that slice with covariance
$C_{\rm id}(0)$, the inverse classical fine
Hessian at fixed coarse links. Define the flat
coefficients $Q_j$ and $Q_j^o$ by
$$
 Q_j+\mu Q_j^o=
 \left[\mathbb E\, W_2(Z,0;\mu)
       +\tfrac12\mathbb E\{W_1(Z,0;\mu)^2\}\right]_{>0}.           \tag{2}
$$
The first term on the left uses all translates
and the second keeps the specified parent.
All products are exterior products with the
actual coefficient order. Each term of (2)
has two or four slots.

To verify (2), extract the link-independent
exponential first. Equations (3)–(5) of mixed
now apply coefficientwise in $\mu$. In particular
the covariance of the fine linear term with
the classical cubic at $B=0$ is zero. After
one Gaussian integration by parts the remaining
expected derivative of the cubic is an invariant
color covector on each slice link. The unmarked
occupied scalar also has zero first derivative.
At nonzero $B$ the other terms through joint
degree two in $B$ and the noise amplitude are
precisely the stationary terms, including the
second derivative of the stationary field.
For the mass these are the three terms of tree.
For positive unmarked degree they cancel with
the stationary graph already removed. This
is a conditional calculation, so no fine
massless physical inverse occurs.

A change of linear slice fixing the roots
does not change (2). For clarity, the unmarked
and marked transfer coefficients at fixed coarse
identity are invariant under the internal
gauge, which acts trivially on the output slots.
The change between nonlinear slices has a linear
part identifying the two Hessians, hence their
Gaussian laws. Its quadratic part inside a
first derivative has zero expectation by color
covariance of the change and the absence of an
invariant color vector. This proves the assertion
for the second Taylor term as well. The result
also follows by averaging translated tree
choices as in mixed §3. The covariance joins
two rooted derivatives with the exponential
sum of [stationary §3](overlap_occupied_stationary_dec24.md).
For a fixed slot or the mass root, sum the first
kernel, then the joining covariance and the other
kernel in hit order. The tree and stationary
bounds apply to all its two-link derivatives.
Consequently $Q_j,Q_j^o$ have uniformly bounded
sums in connected length with a positive rate
at fixed $L$, independently of $j,N$.
## 3. Both normalizations

Set $W_N=V_N^u=0$. Use the actual inverse
coupling $\beta_{j+1}$ from
[running (3)](overlap_occupied_running_dec24.md).
Write $W=W_{j+1}$, $V=L^{-1}\sum_u V_{j+1}^u$
with the same children as for $F$. In (1) use
the flat tensors, including their free band
projections. Let $D_j$ be (3) of wave, and
$D_j^o$ the derivative at zero wave of the
flat transferred $F$ in the logarithm. For
the latter use the wave multiplier on the
entire ket, stripping the new scalar and the
new displacement before reading the open pair.
Explicitly this is the sum of the two products
in rectangular (7) with one end differentiated
at $z=0$ and the other kept at zero. This follows
by applying (7) with the column $e^{z/2}S$
as in [integrand §1](overlap_occupied_integrand_dec24.md).
The perturbed line is common to the two terms
of first and zeroth mass degree. These wave
derivatives are bounded in the same exponential
sums at fixed $L$ by the augmented inverse.
On the constant test $D_j^o$ has signed
reading $-v$ in unweighted coordinates.
In fact at zero momentum the output wedge
fills minus, and a plus creation and a minus
removal each get relative factor $e^{-z/2}$
under the exterior wave multiplier. The
transformed occupied subspace there stays minus.
Both statements use the ket action, including
the filled-line factor.

Define $\zeta_j$ by the first equation and
the finite test in
$$
 \begin{aligned}
 W_j&=[\mathcal T W]_{>0}+\beta_{j+1}^{-1}Q_j+\zeta_j D_j,
                       &W_{q_f}(W_j)&=0,\\
 V_j^o&=\left[\mathcal T V+\mathcal T(WF)
                        -(\mathcal T W)(\mathcal T F)\right]_{>0}
        +\beta_{j+1}^{-1}Q_j^o+\zeta_j D_j^o-\alpha_j F_j^o(0),
                       &P_3 V_j^o&=0 .                             \tag{3}
 \end{aligned}
$$
Here $W_{q_f}$ uses both signs of $q_f=\pi/n_0$
in the cover symbol. By wave (4) the denominator
has modulus at least $1/2$. $P_3$ in (3)
takes the entire constant reading on the cover,
with the same $h^2$ as in
[insertions §2](overlap_division_insertions_dec24.md).
The two signed entries of each pre-subtraction
mass coefficient coincide and are real by the
paired reality and reflection of scalar §1.
Thus $\alpha_j$ is uniquely specified as
either pre-subtraction entry divided by $h^2$.
Every translate gives the same answer.
At the unmarked input $W_j$ the two-slot
part has one excitation of each type and the
four-slot part has two of each, by (1)–(2)
and induction. The mass part has relative
charge $2$ or $-2$ as an integer here.
This counting is for the cover calculation
through this order only.

## 4. Uniform bound through an arbitrary number of steps

Let $x_j=x+j\ell$ as in running. For a mass
tensor use the sum at the assigned root of
absolute entries with weight $(1+r)^2 e^{c r}$,
$r$ the sum of slot distances to that root.
For the unmarked translation kernels fix the
first slot and use the other distances to it.
Use the particle first for a particle–hole pair.
Slot permutations and finite numbers of choices
of a distinguished slot are included by summing
in the chosen order, or by fixing each distinguished
slot in turn. For two slots reversing the order
leaves the distance unchanged. For four slots
one can take the maximum of these sums. Write
$\|\cdot\|_c$ for these norms. At some $c>0$
depending on $L$,
$$
 \boxed{\displaystyle
      \|W_j\|_c+\|V_j^o\|_c+|\alpha_j|+|\zeta_j|
                                      \le C_L/x_j .}               \tag{4}
$$
The last two terms concern $j<N$. A smaller
fixed rate can be used for each successive
forced equation below.

First consider a four-slot contribution of
$\mathcal T$ to four slots. At a fixed first
output slot use the reverse end sum $CL^{5/2}$
on that leg and $CL^{-3/2}$ on the other three,
by [ends (8)](overlap_occupied_ends_dec24.md).
The resulting factor is $CL^{-2}$. A mass
four-slot contribution uses
$CL^{-1}L^4(L^{-3/2})^4=CL^{-3}$.
For the weighted estimates the sum of distances
at output is at most $C+C r/L$ plus at most
four times each new end displacement. These
costs fit in (8) for any sufficiently small
$c$, with constants fixed before $L$.
Contractions on four slots giving two require
only a bound $C_L$ at a potentially smaller
rate. Indeed a fixed input displacement is
paid by the input weight. The closed pair
uses the bounded kernel (6)–(7) of rectangular
transfer and the two open ends use their
exponential sums. A change of distinguished
slot costs at most a fixed multiple of the
input length. The scalar terms are deleted.
It follows from the first line of (3) for four
slots, without any use of the two-slot norm,
that their unmarked norm is at most $C_L/x_j$.
Here and below $\beta_{j+1}$ is comparable
with $x_{j+1}$ and $x_j/x_{j+1}\le1$.

For the unmarked two-slot part let $J$ be
the coefficient of the first derivative on
the full cover, as in [lifts (1)](overlap_occupied_lifts_dec24.md).
The value at zero vanishes and there is just
this one real coefficient. Because its
$W_{q_f}$ is zero, $|J|\le C q_f\|W_{j+1,2}\|_c$
by Taylor with the two moments. For the projected
symbol of $W_{j+1,2}+J D_{j+1}$ both jets vanish.
By [cancellation (2)](overlap_occupied_cancellation_dec24.md),
blob **cd213eb2739fe44ee330d8cffb65d7b236714e6c**,
the two-open image costs $C/L$ times this
norm. For the removed $J D_{j+1}$ use the
direct end sum $CL$ times its norm. The
subscript $2$ denotes excitation degree.
The operator refitting the output by $D_j$
has norm bounded independently of $L$ by
wave (2)–(4) on the cover, using the two
moments. Thus the homogeneous factor is
$C(L^{-1}+Lq_f)<1/2$. The four-slot input
and (2) have bounded cost $C_L/x_j$ here.
This proves the desired bounds on the
unmarked two-slot part and $\zeta_j$.

The connected product of (1) has norm at
most $C_L\|W\|_c$ in a smaller rate. For each
of its finitely many contraction patterns,
fix $o$, sum the $F$ kernel, use one crossing
contraction with its two exponential sums
from rectangular (6) and [curved transfer §4](overlap_occupied_curvature_dec24.md),
then fix that slot in $W$. Bound the other
contractions by their suprema. The open ends
have exponential sums. Every output slot now
lies on this connected set. The diameter cost
of a fixed number of factors is absorbed in
a smaller positive rate. This estimate has
no unrooted translation count. The four-slot
mass recurrence therefore has homogeneous
factor $CL^{-3}$ with forcing $C_L/x_j$,
including the already controlled $W$.

Finally the two-open image of $V_{j+1,2}^u$
has zero constant reading after (3)'s child
sum, by tree §2. The estimate there with
the second moment has factor $C/L$ independent
of the small rate now available. For $r\le L$
use $C r/L$ by the first difference estimate,
with weight ratio at most $C/(1+r)^2$.
For $r>L$ use the two undifferenced products
with ratio at most $C(1+r/L)^2/(1+r)^2$.
In these comparisons $e^{c C r/L}$ is paid
by the input exponential. All other terms
of this equation cost $C_L/x_j$. Their
constant readings alone determine $\alpha_j$,
and tree §2 bounds the subtracted pair.
Solving these four recurrences successively
proves (4). No repeated rate decrease is
needed in the homogeneous operations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
