# Exact loss of overlap kernel detection at intermediate physical block widths

Issue #305. Human operator Li Botao (李博滔). Author ChatGPT GPT-6,
`/root/second`. Adjoint overlap C14/C15/C17. Input main
e0db2ff6877dbcad0645d7fe72ad54e410580f7c and
[the companion uniform cell obstruction](../wilson_1212/overlap_cell_obstruction.md)
at SHA-256 `b7d67de5cbce3a0b825d54e039720bca3326452dd6ea8ea5db14928752e7cb3c`.
Use its exact thermal frame, action, $N=32\cdot3^j$, $\beta$, $h$,
$\tau$, constant links and zero vectors. The half-overlap is the
[November operator, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
Use the [actual ordered blocking](../../overlap_adjoint_20261205/uv20_exact_blocking.md)
and [lifted top density](../../overlap_adjoint_20261205/fixed_resolution_saturation.md).
The issue here is the *other* possibility left by the analytic
selection of the angle in the companion paper.

For every sufficiently large cutoff take the **first** $n\ge1$ with
$3^n> 2\pi/h^2$. Thus $3^n\le6\pi/h^2=6\pi\sqrt{\beta/12}$ and
$n\le j$ eventually. Pick an integer $k$ nearest to $3^nh/(2\pi)$
among integers not divisible by three. Consecutive admissible integers
differ by at most two. Consequently
\[
 \alpha=2\pi k/3^n,\qquad |\alpha-h|\le 2\pi/3^n<h^2.
\]
This is inside the *same* angle interval. Every cell still has
$\lambda_2\ge 2^{-17}h^4$, every plaquette lies strictly inside the
positive collar, and $\beta S_W/(4N^4)$ still tends to $9/2$.
Both chiralities of the thermal zero vectors remain.

At level $s$ the links on the input of the ordered ternary map are
the constant powers $U_\mu^{3^{s-1}}$. A wave constant in the three
spatial directions and with time factor $e^{-i\tau x_4}$ stays in this
class. The new temporal frequency is multiplied by three at each
step. Its original temporal sign persists because $e^{-i\tau N}=-1$.
The internal tree paths never cross the chosen seam. In particular
the matrix acting on its color at step $s$ is exactly
\[
 \frac19\prod_{\mu=1}^{4}
 \left(1+ e^{-i\delta_{\mu4}3^{s-1}\tau}
              \operatorname{Ad}(U_\mu^{3^{s-1}})
     +e^{-2i\delta_{\mu4}3^{s-1}\tau}
              \operatorname{Ad}(U_\mu^{2\cdot3^{s-1}})\right).
 \tag{1}
\]
Here the order is increasing, since a transport from a site to the
root multiplies its first root-edge matrix on the left. Expanding
gives each of the 81 original terms with its physical coefficient.
The extra physical field dilation, if acting on the conditional
mean, is $1/\sqrt3$. No commutation of link matrices is needed.

At $s=n$ the first two adjoint rotations are through
$2\pi k/3$ up to the orientation sign, around axes 1 and 2.
For either rotation the sum of its zeroth, first and second powers
is three times the orthogonal line projection onto its axis. Indeed
the other two eigenvalues are the primitive cube roots of unity.
The two consecutive projections multiply to zero in either order.
Hence the **whole** matrix (1) vanishes. This includes every output
spinor and any color amplitude left by the previous steps.

For every $n\le s\le j$, put $b=3^s$ and retain the original
$c_b=(1-b^{-1})/2$. The physical zero modes from the companion paper
therefore obey
\[
 Dv=0,\qquad Q_b v=0,\qquad
 \big[D+(bc_b)^{-1}Q_b^\dagger Q_b\big]v=0 .
 \tag{2}
\]
Thus **the lifted scalar itself vanishes** at these angles.
The companion instead chooses generic angles giving a nonzero lifted
scalar at a vacuum zero. The two conclusions concern different fields.

For fixed $\delta>0$ restrict to all cells with
$\lambda_2>2^{-18}h^4$ and
$|\beta S_W/(4N^4)-9/2|<\delta$. Both are strict in a neighborhood of
the tuned configuration. As in the companion, it lies in the open
positive-collar component of the identity. The real analytic vacuum
Pfaffian is nonzero at the identity and nonnegative throughout, so
positive-vacuum open sets accumulate here. On those sets every lift
is invertible, by $\operatorname{Re}D=D^\dagger D$. For any finite
threshold the least singular values of **all** the finitely many
lifts in (2) are simultaneously smaller than its positive reciprocal
on a sufficiently small neighborhood, by continuity. Intersection
with the positive-vacuum sets gives positive measure for the original
vacuum and also for every corresponding tilted Pfaffian law.
Thus a uniform history-wise inverse bound fails even on the stated
action and cell restrictions, already at a block side at most
$6\pi\sqrt{\beta/12}$. This is no assertion about conditional
gauge-integrated inverses, moments or the first two fixed steps.

The [checker](check_overlap_blind.py) expands all 81 ordered products
for each primitive orientation and two temporal rotations that do not commute with the spatial ones,
with the temporal phase retained as a polynomial variable. Run

```sh
python3 -I -B n1/research/joint65_20261211/iterate_1212/check_overlap_blind.py
```
