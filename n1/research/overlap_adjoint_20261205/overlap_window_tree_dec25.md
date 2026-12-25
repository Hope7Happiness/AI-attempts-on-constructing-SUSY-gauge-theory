# The constant mass tangent on the stationary histories

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the target](overlap_window_target_dec25.md) through
**2d74f6e75f17876039e481c07cb11eaf61786c9d**.
We calculate the scale factors of
[the real signed mass](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**.
A step from $j+1$ to $j$ has physical length
ratio $L$. In the signed basis of that note put
$v=(1,1)^T$. The normalized column at one root
and its exact multiplier are
$$
       H_j^o=h^2 U_j^o v,\qquad
       \lambda_j=L^3/c_{j+1,j}.
$$
Here $U_j^o$ is the actual fitted column of
[inverse (1)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**.
The reading on $H_j^o$ is $v$ after division
by the stencil weight $h^2$. In the unweighted
spin coordinates the two entries are the coefficients
of $X_{+,1}X_{+,2}$ and $-X_{-,1}X_{-,2}$ in
each matching color. Thus for the actual one-mark
step $T_j$ at the unmarked parameters
$$
    L^{-1}\sum_{\substack{u\ \mathrm{at}\ o\\\mathrm{children}}}
                    T_j H_{j+1}^u=\lambda_j H_j^o .                \tag{1}
$$
This is the original uniform tangent in
microscopic mass. In particular the power on
each child in (1) is $L^{-1}$.

## 1. Leading column and its two gauge derivatives

For each $j$ there is a translation family $F_j^o$
of two-excitation tensors, specified here through
second Taylor order at identity in the gauge links.
Use the same projected excitation coordinates as in
[action §2](overlap_charged_action_dec25.md), with
the [stationary graph and scalar](overlap_occupied_stationary_dec24.md),
blob **be6db9289afcec35ad04616a858153b785a437dd**.
The Taylor terms are taken in the full tensor with
its projections, in the ambient site space. Their
constant signed reading in the gauge and momentum
variables is $v$. The tensors have only two
particles or two holes. For a uniform perturbation
use the sum over $o$.

At $N$ apply the original ordered pair of the
appropriate sign to the Wilson wedge. Each of its
slots is replaced by its open projection, by the
creation and removal rules of [words §1](overlap_occupied_words_dec24.md).
There is no same-type contraction. At the next step
use the stationary fine gauge field $V(B)$ at
coarse potential $B$, the stationary incoming
graph, the actual four-box column, and zero
additional wave. Apply
[rectangular (6)–(7)](overlap_occupied_determinant_dec24.md),
blob **99ccc444c8cc938df7160bc6f07061d8c77ef898**,
to the two letters of the input, both of the
same type. Keep the Taylor terms through degree
two in $B$ in their resulting open product.
Sum over the children with the factor in (1).
This defines $F_j^o$. The occupied scalar
divides out of the two-slot tangent in this
calculation. The new unperturbed graph agrees
through order two by stationary (1). The
one-mark insertion commutes as a whole with
the outgoing even excitation exponent.
Equivalently take the coefficient of a scalar
variable of square zero in its logarithm.
All statements are identities of derivatives,
without a background restriction on the
original expectation.

Use the covering-lattice version of the
stationary Taylor kernels for this calculation.
Here and below, a kernel bound in connected
length means the absolute sum at an assigned
root after multiplication by $e^{c l}$ for
some $c>0$, with $l$ the span of the arguments
and that root in lattice units. Any fixed
number of position moments can be used at a
smaller rate. A representation by paths can
use path lengths bounded by a fixed multiple
of this span plus one. For every $j$ the
three Taylor tensors just defined have a
common bound $C_L$ of this kind, independent
of $j,N$. We prove the bound and state the
finite-mesh comparison below.

## 2. Zeroth order

Use [linear (2)](overlap_division_linear_dec24.md)
and [ends (5)–(8)](overlap_occupied_ends_dec24.md),
blob **3c27ff60b3809220492baf75556549295d15ff1b**.
A constant output test in its band gives exactly
$L^{-3/2}$ times that constant test on the
corresponding fine band, at **every** fine
position. All nonprincipal alias factors vanish
at zero momentum and the principal factors are
the ones in (6) there. Hence the bare reading
is preserved by $L^{-1}L^4(L^{-3/2})^2=1$.

Use the sum weighted by $\exp(c r)$ with $r$
the sum of distances of the slots from their
assigned root. A projected tensor with zero
reading has **total** flat coefficient zero
on summing the two positions. Indeed each free
projection at zero is exactly the corresponding
band, and the alternating color-invariant spin
pair is exhausted by the two signed components.
Subtract the open product at the root on both
slots, keeping the fine projections on the input.
A telescoping displacement on one slot costs
$C L^{-5/2}$ per fine step by linear (2). The
other end costs $C L^{-3/2}$. For displacement
length $r$ the outgoing exponential costs at
most $C e^{Ccr/L}$ after paying the two end
displacements from their exponential sums.
Thus on the zero-reading subspace the factor
after (1) is bounded by
$$
       C L^{-1}\sup_{r\ge0} r e^{-c(1-C/L)r}.                      \tag{2}
$$
Here the initial rate $c$ is fixed small
independently of $L$ by the free strip. The
fixed projection factors themselves have
the same strip by [bands (3)–(4)](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**.
Keep the result in the actual projected bands
at flat links, so no changes of paths occur
in this estimate. Split off the bare matching
pair projected at this level, whose norm is
bounded and whose reading is $v$. Its image
has bounded norm by the two undifferenced end
bounds. Take (2) below $1/2$. Subtraction of
the next matching pair leaves a recurrence with
bounded forcing and coefficient below $1/2$.
This proves the uniform zeroth-order bound.

## 3. First and second orders

Complete a flat pair covariantly by transporting
both slots to the assigned root along shortest
coordinate paths averaged over the orders,
then projecting each slot at the actual reference.
Do this on the small chart first. Its fixed
derivatives have the connected bounds at a
smaller rate, by differentiating the paths and
the reference projections. For the remaining
Taylor orders use the based curvature coordinates
of stationary §3. In increasing order $k=1,2$
subtract the completed lower terms. The
degree-$k$ difference kills a gauge gradient
in each argument and already lies in the
two indicated free bands. To see this, differentiate
covariance and the two projection identities,
using the lower zeros. The axial expansion of
stationary (4) thus gives a degree-$k$ tensor
in based circulations. Replace them by the
actual curvature coordinates, with their
transports and the two projections. The
completion realizes that order exactly and
has the fixed derivative bounds at a smaller
positive rate. In particular this procedure
includes the second derivative generated by
transport of the zeroth and first orders.

For the uniform recurrence at order $k$ keep
the incoming curvature coefficient as a
separate linear term. Its entire order-$k$
image uses the **flat** two ends and the
linear stationary curl row $\Psi$ of
[November Theorem 8.1](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
as in stationary (2)–(3). There is no need
to expand this term back from links to
curvatures again. Use that expression as
the inherited part of the new curvature
coefficient. With $r$ now also including
the distances of the $k$ curvature arguments,
the output length is bounded by $C+C r/L$
plus the two end and $k$ curl displacements
in coarse units. The coefficient on the
inherited norm is at most
$$
           C L^{-1} L^4 (L^{-3/2})^2 (L^{-2})^k
                               = C L^{-2k}.                         \tag{3}
$$
The constant is fixed before $L$ for small
enough rates by the uniform exponential
bounds for the ends and curls. Projecting
at flat links a second time is unnecessary
inside the operation, as the ends already
have the prescribed ranges. The remaining
generated coefficient at order $k$ depends
only on the previously bounded orders and
on the stationary operators. It has the
bound of stationary (4) by the very same
inverse and path products. For example a
derivative on an open end differentiates
one of the two endpoint matrices, the
input graph or the augmented inverse by
$-A^{-1}(dA)A^{-1}$. Two derivatives give
the same products with a second derivative
or two first derivatives in both orders.
The stationary link argument has two such
bounded derivatives in the fixed tree slice.
A product has connected length bounded by
the sum of the lengths on the joined rows.
Converting this generated part to based
curvatures costs only the axial path powers
of stationary §3 at a smaller rate.
First fix the zeroth-order rate, then one
rate per generated order, preserving it
in its own inherited bound (3).
Taking $C L^{-2k}<1/2$ proves the claim.

## 4. Finite histories

All these ideal Taylor kernels can be used
on the infinite cover. The gauge stationary
and covariance kernels there are those of
Theorems 8.1 and 9.1. The free symbols are
the ones of bands. Here is the error rule for
using them in a finite step. For a connected
product of exponentially summed paths,
periodize the endpoints including the actual
spin signs. Through a given root every term
whose connected length is below $c_0 n_j$
for small fixed $c_0$ has a common lift.
The remaining sum is at most $C_L e^{-c_L n_j}$
in a weaker exponential norm. For inverse
products the same rule follows by cutting
the input and output kernels at a small
fraction of the side, multiplying, and using
the resolvent identity with the two bounded
inverses. For the slice Hessian use its fixed
tree version on periodic repeats of one cell.
The transformed real critical point is independent
of the tree by stationary §2. On the slice
the covariance contracts only gauge-invariant
quantities or quantities expressed in the same
root frames. A change of tree is an invertible
change of the internal linear slice, fixing the
root values. The factors of its determinant
cancel in the normalized Gaussian integral.

For the stationary rows defined inductively
the gauge rows have the period comparison used
in [running §1](overlap_occupied_running_dec24.md),
blob **52565373e8e22a80c3396679b6485691534042a8**.
For the fermionic rows take the same orders,
placements and axial completions in stationary
§3 on short common lifts. The comparison of
each step on lifted coefficients costs
$C_L e^{-c_L n_j}$ plus $C_L$ times the
incoming discrepancies in a smaller fixed
exponential norm, by its two linear inherited
bounds and the finite products at lower orders.
One may compare one order at a time, keeping
its rate for the inherited row and using
strictly larger rates only for the previously
bounded orders. Winding rows obey the direct
exponential estimate of stationary §3.
Since $n_{j+r}=L^r n_j$, the accumulated price is
bounded by
$\sum_{r\ge0}C_L^{r+1}e^{-c_L L^r n_j}
 \le C'_L e^{-c'_L n_j}$.
The same argument applies to (2)–(3).
At no point is a periodic physical vacuum
used for normalization. Finite representatives
may instead be obtained directly by the
induction on the finite stationary germs,
with the same comparison.

The unweighted coefficient and its first two
gauge derivatives here are **classical**
Taylor data only. To identify (1) beyond
this order one must retain the gauge covariance,
the higher excitation terms and the unmarked
wave normalization.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
