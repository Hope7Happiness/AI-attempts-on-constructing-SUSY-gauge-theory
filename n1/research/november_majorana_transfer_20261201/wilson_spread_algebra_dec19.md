# Passing an ordered product of spatial sums through a Wilson transfer

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use the domain and the two cuts of
[weighted pressure §1](wilson_spread_pressure_dec19.md). This
note concerns fixed lengths of words, uniformly in all locations,
in the full compact mass interval and in the profiles.

## 1. An estimate for products of odd sums

On the spatial cut use $\rho'=(GG^\dagger)^N/Z_1$ with
$G=B^{1/2}K^{1/2}$ on invariants. On the kinetic cut use
$\rho=(G^\dagger G)^N/Z_1$. Extend the states by zero to the
unrestricted space. For either state $\sigma$ use the
right square norm $\|Y\sigma^{1/2}\|_2$ with Hilbert–Schmidt
subscript. Adjointing the product treats the left square.
All operators below act on smooth vectors at fixed cutoff,
where the kinetic convolution gives all finite derivative
moments. Matrix elements may also have a fixed finite list of
external indices. Work entrywise until invariant maps are needed.

Take fixed local factors and sums of the form
$$
             X(f)=\sum_{x\ {\rm spatial\ sites}} f(x)X_x,\qquad
                           \|f\|_2\le1 .                              \tag{1}
$$
Every **summed** factor is odd, of definite fermion parity one.
Fixed factors can have either parity. Each is a sum of length
pieces $l\ge0$ with support within $C(1+l)$ of its center.
Suppose every fixed product of individual pieces or their
adjoints has right square norm bounded by
$C_j\exp(-\eta_j\sum_i l_i)$ at product length $j$, uniformly
in the choices of centers. Here the sum is over factors and
$\eta_j>0$. One can apply this hypothesis after conjugation of
**all** operators by the same similarity if separated pieces
still commute with the graded signs. Then every fixed ordered
product of (1) and fixed factors has bounded right square norm.
Length tails cost an exponentially small error.

To prove this first fix all lengths and induct on the number
of sums, for every finite product length. Move the leftmost
sum to the front past fixed factors, retaining the graded
commutators $XY-(-1)^{|X||Y|}YX$, with $|X|$ the parity.
Each commutator restricts $x$ to a ball of radius bounded by
$C(1+l+l')$ about a fixed center. Sum these terms by triangle
and induction, using $|f(x)|\le1$. For a word starting with
$X=X(f)$ write $Y$ for the rest. Then
$$
 \begin{aligned}
 \|XY\sigma^{1/2}\|_2^2
 &\le\operatorname{Tr}\sigma Y^\dagger
              (X^\dagger X+XX^\dagger)Y\\
 &\le\|Y\sigma^{1/2}\|_2
                \|(X^\dagger X+XX^\dagger)Y\sigma^{1/2}\|_2 .
 \end{aligned}                                                       \tag{2}
$$
Expand the anticommutator. Its terms vanish for disjoint
supports. At every remaining displacement $z$,
$\sum_{x\ {\rm sites}} |f(x)f(x+z)|\le1$. Apply induction
with both factors in the anticommutator fixed. Each contributing
length occurs twice there and is counted once after taking the
square root. Only polynomial costs in the total length enter
from the neighborhood counts, absorbed by decreasing the
exponential rate at the finitely many steps. Sum the lengths.
A factor with an extra small scalar bound can be divided by
that scalar before the argument, provided the hypotheses hold
for the divided pieces.

For the spatial application take the differential words $W$
of [mixed moments §5](../joint65_20261211/wilson_mixed_moments_dec12.md)
and their similarities $R=B^{1/2}W B^{-1/2}$. Here and below
the number of derivatives, scaled faces, path products and
canonical entries per local word is bounded. Walk lengths
have exponentially summable scalar coefficients, with the
interior ordered matrix products kept intact. By mixed moments
(7)–(10) and [all periods §2](../joint65_20261211/wilson_all_periods_dec12.md)
the local hypothesis holds. For adjoints first expand
$W^\sharp=B^{-1}W^\dagger B$, adding the lengths of its new
walks. For a word of **specified original lengths**, the
adjoint similarity itself can have distant tails. To apply
the support argument take length pieces in the uncentered
algebra, as detailed next.

## 2. The adjoint and separated supports

For precision, the involution in the uncentered algebra in (2)
is $\sharp$, not the ordinary formal adjoint. We give the
version of the induction that avoids a locality assumption on
a Fock square root or its inverse.

Fix pieces of $W_x$ before similarity. Ordinary graded
commutators pass through the common similarity, and disjoint
uncentered pieces supercommute. In the anticommutator step
for a piece of length $l$, use the **whole** adjoint of its
similarity in (2). Expand that adjoint only on the right
side as the same similarity of $B^{-1}W_x^\dagger B$.
For new walk length $j$ this is supported in a ball of
radius $C(1+l+j)$ and has scalar coefficient sum bounded by
$C(1+l+j)^C e^{-\eta(l+j)}$. Indeed $B^{-1}d B$
adds $(d\log v)+F^{-1}(dF)$ for a scaled derivative
$d=D/\sqrt\beta$, and the conjugation of a canonical row
uses the inverse spatial Wilson walks of mixed moments (8)–(9).
The full adjoint is used only once per step of (2).
Consequently the displacement count on the right can be
taken $C(1+l+j)^3$. Sum the new lengths after the induction
on fixed factors. When a summed adjoint is itself an original
factor of the word, expand it first in this same uncentered
class. These expansions preserve an exponential tail in the
original length, since all sums use a fixed number of
derivatives and products with the additional polynomial
length costs just given. The local square bounds for pieces
follow directly by moving the derivatives to the right as
in mixed moments (7). This proves §1 in the spatial application.

The same argument gives a useful vanishing rule. If
$\|f\|_\infty\to0$, a graded commutator of the sum with
**one fixed local factor** tends to zero in every fixed
word, measured in either square norm. Indeed the neighborhood
bound acquires the factor $\|f\|_\infty$, with the other
sums estimated by (2). The assertion permits a fixed number of
moving centers. The kinetic application below has local ordinary
adjoints already before any restriction.

## 3. From the square bounds to a thermal power

For either cut and an integer $p\ge1$, every such product $X$
satisfies
$$
 \|\sigma^{1/(2p)} X\|_{2p}^{2p}
       \le\operatorname{Tr}\sigma(XX^\dagger)^p .                  \tag{3}
$$
This follows from the Araki–Lieb–Thirring inequality as in
[thermal contacts (7)](wilson_thermal_contacts_dec19.md).
The right side is bounded by the product estimates above.
For an unbounded product one can take its closure from the
smooth domain. Its adjoint agrees with the formal adjoint on
that domain, and all the products and formal adjoints used
here preserve smoothness. Thus thermal eigenvectors of nonzero
weight lie in the domain of all the indicated positive powers.
Apply the bounded inequality after truncating the positive
modulus on the output, then use convergence on these vectors
and Schatten duality on finite matrices. Equivalently the
difference of two modulus truncations satisfies the same
bound with a tail of the finite right side. For rectangular
maps the state is on the output and the squared products
have all intermediate components. In particular, if a
gauge-covariant final map has physical output, its restriction
to invariant input only decreases the norm. We never insert
a projector between individual colored factors for the
local estimates.

## 4. Products of the kinetic errors

Let $L=K^{1/2}$ and truncate the local input walks at
$D\log\beta$ for fixed $D>0$. On finite harmonic expansions
take the two transforms
$$
 V(W)=L^{-1}W L,\qquad W(A)=L A L^{-1}
$$
of [static transport (1)](wilson_static_transport_dec19.md).
In this section we write the second transform in full to
distinguish it from the differential word $W$. We need
the error
$$
       E(W)=L^{-1} W L-L\mathcal P(W)L^{-1}                        \tag{4}
$$
of [kinetic transport (1)–(8)](../joint65_20261211/wilson_kinetic_transport_dec12.md).
Use a **fixed** sufficiently high order in $\mathcal P$,
the left and right Casimir polynomial there, on each individual
input. It uses a common support for contracted terms. All these
expressions have finite propagation in harmonic labels at
fixed $N$ with polynomial growth in the input labels by the
adjacent Bessel ratios. Thus products and formal adjoints
preserve smoothness. Outside the bonds of a local piece the
kinetic factors cancel.

For a fixed product $X_1\cdots X_j$ of truncated local
words or odd sums, let $\mathcal P$ act **separately** on
each factor, including fixed ones. For any prescribed $A>0$
and fixed integer $p\ge1$,
$$
 \boxed{\displaystyle
 \left\|\rho^{1/(2p)}
   \left[L^{-1}X_1\cdots X_j L
       -L\mathcal P(X_1)\cdots\mathcal P(X_j)L^{-1}\right]\right\|_{2p}
              \le C\beta^{-A}.}                                    \tag{5}
$$
This is a product replacement. It does not require a Casimir
polynomial to be multiplicative.

Here are the needed local estimates. Normalize each unmodified
transform $L^{-1}W L$ and approximate transform $L\mathcal P(W)L^{-1}$
by dividing by $\beta^b$, where $b$ is one plus half the maximal
number of scaled multiplication faces in that input. Normalize
(4) instead by multiplying by $\beta^M$, with $M$ arbitrarily
large but fixed. Take products and adjoints of the normalized
pieces in any fixed number needed in (2)–(3).

On input tuples with all labels on the combined support at
most $\sqrt\beta\log\beta$, successive tuples differ by at
most $C_D(1+\log\beta)$ in total, with the constant here
also allowing the fixed number of factors. On these tuples
each scaled derivative and each power of $(l+1)^2/\beta$
of fixed degree costs at most a power of $1+\log\beta$.
The ratio of kinetic square roots on the changed bonds is
bounded, by the adjacent ratios or (6) of kinetic transport.
The number of possible shift tuples on one piece is at most
$C_*^{1+l}$ by the tensor product rule and the total degree
$C(1+l)$. For clarity, a **uniform** norm bound for the
unmodified transform can avoid this shift count. Factor the
path into its individual unitary link matrices with the
original intermediate color space retained. Conjugation
distributes over that product. On the low bands each unit
fundamental or adjoint matrix after conjugation differs from
the original by at most $C(1+\log\beta)/\sqrt\beta$, by its
fixed number of harmonic shifts and adjacent ratios. The
product therefore costs at most
$(1+C(1+\log\beta)/\sqrt\beta)^{C_D(1+\log\beta)}\le C_D$.
Use the same argument on adjoints and bound scaled faces by
$C\sqrt\beta$ each. The scaled derivatives commute with $L$.
The normalization by $\beta^b$ thus covers all the remaining
fixed powers of $\log\beta$ while retaining the original
exponential summability in $l$.

For (4) use the scalar difference in kinetic transport (5).
With expansion order $r$, its low-band bound is
$C_r\beta^{-r-1}(1+\log\beta)^{C_r}$, including the bounded
square-root ratio. This holds also for the adjoint with
the same entrywise error and for either input or output
cut as in [odd spectrum (7)](../joint65_20261211/wilson_odd_spectrum_dec12.md).
The block Schur count costs at most $C_*^{1+l}\le C\beta^{C_D}$
on this piece, since both the Casimir polynomial and the
transform preserve its shift bands. This exponent is
independent of $r$. First choose $M,D$ and then $r$ large
enough to absorb that cost, all original powers, and
$\beta^M$. This proves the local bounds on the low bands also
for the approximate transform by subtraction. The low cutoff
may be enlarged by each of the finitely many shift margins
above, still inside the expansion range $3\sqrt\beta\log\beta$.

On the remaining input shells with maximum label $u$ on
the combined support, each transform, its approximation
and its adjoint, including the normalizations, cost in a
fixed product at most
$$
             C\beta^{C'}(1+u/\beta)^{C'(1+\log\beta)}
$$
times the product of the scalar coefficient bounds. Indeed
use the adjacent ratios in the finitely many changed bands,
the same shift count and the fixed-degree Casimir polynomials.
The square of the Hilbert–Schmidt norm of the shell times
$\rho^{1/2}$ is at most
$C(1+\log\beta)e^{-c u\log(1+u/\beta)}$
by [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md)
and a union over the support. This is a **single** shell on
a fixed product of specified pieces. No union over positions
in a profile sum is used. Above $\sqrt\beta\log\beta$ the
square root of this bound absorbs the displayed cost and
the shell sum to every fixed inverse power of $\beta$.
For example $C'(1+\log\beta)\le cu/4$ eventually there,
and $u\log(1+u/\beta)$ dominates a constant times $u^2/\beta$
up to $\beta$ and a constant times $u$ above it.
This proves the local hypothesis of §1 uniformly in the
truncation. The same argument includes products of the
adjoints on the unrestricted space.

For the [first review's objection](wilson_spread_algebra_first_review_dec19.md),
on finite harmonic sums the two separate identities are
$$
 \begin{aligned}
 (L^{-1}X_1 L)(L^{-1}X_2 L)&=L^{-1} X_1(LL^{-1})X_2 L
                                      =L^{-1}X_1 X_2 L,\\
 (L\mathcal P(X_1)L^{-1})(L\mathcal P(X_2)L^{-1})
       &=L\mathcal P(X_1)(L^{-1}L)\mathcal P(X_2)L^{-1}
                                      =L\mathcal P(X_1)\mathcal P(X_2)L^{-1}.
 \end{aligned}
$$
All factors here preserve finite harmonic sums after walk
truncation. The two pure products therefore agree with the
two endpoints of (5) by induction. In their difference the
exact ordered sum is
$$
 \sum_{\substack{1\le i\le j\\\mathrm{factor\ positions}}}
 \left(\prod_{h<i} L^{-1}X_h L\right)
 E(X_i)\left(\prod_{h>i}L\mathcal P(X_h)L^{-1}\right).
$$
Indeed the negative part at position $i$ cancels the positive
part at $i-1$ for $i>1$. Keep each **mixed** product as
displayed for the estimates, with no cancellation of the
two factors of $L$ or of $L^{-1}$ at a change of orientation.
Each summand has a factor (4).
Apply §§1 and 3 to the normalized pieces, using ordinary
graded commutativity on disjoint supports. Undoing the
normalizations costs at most $\beta^{(j-1)b-M}$ for the
largest $b$. Choose $M>A+(j-1)b$. This proves (5), including
overlapping centers, with no spatial counting factor.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
