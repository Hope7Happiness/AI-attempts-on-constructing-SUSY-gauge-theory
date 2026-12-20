# A linear cost in the log of the inverse comparison mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at
B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Input main
**f41068d0c90f3d836429e2b2dac95a42131dfa5b**.

Use the [November gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216)
and [half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64).
Keep the exact thermal operator, spin signs, Haar law and
[local fillings §§1–3](overlap_local_fillings_dec20.md) at
**0b888c9665fd4f46733626556989c255e3ccf926**.
Thus $H$ is the Hermitian Wilson kernel on real fields,
$\Gamma=\mathrm{chir}$, $D=(1+\Gamma\,\mathrm{sign}(H))/2$,
$D_m=m+(1-m)D$, $p_m=|\det D_m|^{1/2}$ and $0\le m\le1$.
Use $N=32\cdot3^i$, $V=N^4$, $0\le\beta\le N$.
An input $U$ belongs to the open gauge support. Let $M$
contain $k\ge1$ positive links. The incident gauge product
with each factor divided by its maximum is $e^{-S_M}$.

## 1. Fixed exterior

For real $t\ge1$ set $v=\max(m,e^{-t})$. Integrate with
probability Haar in the mask at fixed exterior,
$$
                 J_v=\int p_v(Y')e^{-S_M(Y')}\,dY'_M ,
$$
using zero off the gauge support. Let $Y$ be **any** admitted
trial agreeing off $M$, within angular distance $1/58$ of $U$
on each changed link. Write $s_f(Y)$ for its cosine margins.
For a changed link $e$ put $d_e=\min_{f\ni e}s_f(Y)$ over
its six incident faces. Allow all integers $0\le r\le12V$.
For $H_{M,r}$, the supremum of the square root of the norm
of $\bigwedge^{12V-r}D_m(z)$ in local fillings §1, we prove
$$
 \boxed{\displaystyle
 H_{M,r}(U)e^{-S_M(Y)}
   \le J_v\exp\left\{\frac{rt}{2}
      +Ct\sum_{\substack{e\in M\\\mathrm{moved\ links}}}
                      [1+\log(2+\beta)+\log(1/d_e)]\right\}.        \tag{1}
$$
The complex target can have zeros. The comparison mass appears
only at the real integration points. No singular-value test,
even on the retained slots of the incoming field, is used.
All $C,c$ in the proof can be chosen absolute, changing
between inequalities.

## 2. A finite rational replacement with its error frozen at the target

Fix one of the target arrays $Z_e=\exp(z X_e)U_e$,
$\|X_e\|\le1/55$, $|z|\le3/2$, with $X_e=0$ off $M$.
Take a real $Y'$ near $Y$ within $1/55$ of $U$ on each
changed link. Both Wilson matrices differ from $H(U)$ by
norm at most $6/13$ by [comparison (2)](overlap_collar_comparison_dec19.md).
Their difference has rank at most $24k$ since each changed
stencil has range on the two endpoints. The two rectangles
with real intervals $[1/8,8],[-8,-1/8]$ and imaginary
interval $[-1,1]$ have boundaries at distance at least
$1/\sqrt2-1/8>6/13$ from the original bands
$1/\sqrt2\le |h|\le7$. All resolvents on the contours
are uniformly bounded by the Neumann series. The contours
enclose the two continued groups of eigenvalues, by the
same argument on the straight perturbation from $H(U)$.

Use even $L$ and [the rational sign](overlap_site_quotient_dec19.md)
at **8794d86b7f326e8b1c089eb0435a99e859050f2f**,
$$
 S_L(h)=\frac{(8+h)^L-(8-h)^L}{(8+h)^L+(8-h)^L},\quad
 D_{m,L}=\frac{1+m}{2}+\frac{1-m}{2}\Gamma S_L(H).
$$
On the right contour $|(8-h)/(8+h)|\le\rho<1$ by compactness,
and on the left use its reciprocal. The error from the sign
constant on each rectangle is bounded by $C\rho^L$.
Freeze the matrix $E=D_m(Z)-D_{m,L}(Z)$ and put
$A(Y')=D_{m,L}(Y')+E$, with this same $E$ for all $Y'$.
Then
$$
 A(Z)=D_m(Z),\qquad
          \|A(Y')-D_m(Y')\|_1\le C k\rho^L .                         \tag{2}
$$
Indeed the difference of the errors is a contour integral
with the difference of the two resolvents. It has integrand
of rank at most $24k$ and norm at most $C\rho^L$ after
multiplication by the scalar error and the fixed spin
factor. This gives (2) in trace norm. Bounding the two
errors separately would introduce the entire volume.

Choose the least even $L\ge2$ with $\rho^L\le e^{-t}$, so
$L\le C t$. At each real point $Y'$ of positive support the
circle identity gives
$\|D_m D_v^{-1}\|\le1$, $\|D_v^{-1}\|\le e^t$.
By (2) the first $12V-r$ decreasing singular values of
$A D_v^{-1}$ have product at most $e^{Ck}$. Indeed in
slot $j$ the value is at most one plus the $j$th decreasing
singular value of $(A-D_m)D_v^{-1}$, by rank approximation.
The full sum of the latter values is at most $Ck$.
For arbitrary isometries $P,Q$ with $12V-r$ columns,
exterior powers therefore give
$$
       |\det(P^\dagger A(Y')Q)|^{1/2}
              \le e^{Ck+rt/2} p_v(Y').                             \tag{3}
$$
The factor $e^{rt/2}$ bounds the missing inverse square
roots of $D_v$. The isometries can be fixed at the target
to realize its exterior norm. For zero columns use the
empty determinant one.

## 3. The polynomial and the cost of its denominator

Use the three real coordinates $y_e^i$ in
$$
 U'_e=\frac{(1-|y_e|^2)1+2\mathrm i y_e^i\sigma_i}
                   {1+|y_e|^2}U_e,\qquad
 |y_e|^2=\delta_{ij}y_e^i y_e^j ,
$$
with Pauli matrices $\sigma_i$ and Euclidean metric
$\delta_{ij}$. Continue the quadratic expression bilinearly
for complex coordinates. On a real radius the angle is
$2\arctan |y_e|$. At the target write
$X_e=\mathrm i \theta n^i\sigma_i$ with real unit $n$
and $0\le\theta\le1/55$. Its coordinate is
$n\tan(z\theta/2)$, zero for $\theta=0$. Each coordinate
has modulus below $1/10$ and the modulus of
$g_e=1+|y_e|^2$ is between $1/2$ and $2$. These follow
from the sine and cosine series for $|z\theta/2|\le3/220$.
Use the same bounds on the real trial neighborhoods below.

For pole label $-L/2\le j<L/2$ let $t_j,w_j$ be the shifts
and residues of the cited rational sign, with residue $w_j^2$.
Write $R=\operatorname{diag}_j(H-\mathrm i t_j)$,
$w=(w_j)_j$ acting on the layer factor, and
$\alpha=(1+m)/2$, $\lambda=(1-m)/2$.
In the variables on the mask the following is a polynomial
of degree at most $96L$ **in each scalar coordinate**,
$$
 \begin{aligned}
 B(y)&=\left(\prod_{e\in M\ {\rm links}}g_e^{48L}\right)\det R(y),\\
 B(y)\det(P^\dagger A(y)Q)
 &=\left(\prod_{e\in M\ {\rm links}}g_e^{48L}\right)
      \det\begin{pmatrix}
        R(y)&w^T Q\\
        -\lambda P^\dagger\Gamma w & P^\dagger(\alpha 1+E)Q
      \end{pmatrix}.                                               \tag{4}
 \end{aligned}
$$
The Schur complement uses $wR^{-1}w^T=S_L(H)$ in the
displayed order. A forward or reverse adjoint link has
numerator degree at most four and denominator $g_e^2$.
At most $24L$ rows involve a given link, even with a thermal
minus sign. In each determinant monomial involving $j'$
entries of this link the numerator degree after clearing is
at most $4j'+2(48L-2j')=96L$. This also bounds the degree
of $B$ itself. The constant matrices in the other blocks do
not add any link degree.

On the target and real boxes $B$ is nonzero, and
$$
            \left|\log\frac{|B(y)|}{|B(Z)|}\right|\le C k L .       \tag{5}
$$
Indeed at every imaginary pole the inverse norm is at most
$(1/\sqrt2-6/13)^{-1}$ by comparison with $H(U)$.
The relative matrix of each pair of corresponding blocks is
identity plus a matrix of rank at most $24k$ and bounded norm
in either order. The determinant modulus is at most
$(1+C)^{24k}$ in both directions. Include the powers of
$g_e$ and all $L$ poles. In particular the gauge-dependent
auxiliary determinant has been paid once.

## 4. Real intervals and Haar integration

Center a product of three intervals of half-width
$a_e=c d_e^2/(1+\beta)$ at each trial coordinate of $Y$,
with a fixed sufficiently small $c$. Every point $Y'$ in
this box stays within $1/55$ of $U$. Indeed coordinate
displacements change angular distance by at most a constant
times their Euclidean length on this chart, and
$1/55>1/58$. Each face moves by at most $C c s_f(Y)^2/(1+\beta)$,
including along the straight coordinate segment. Its margin
stays above $s_f(Y)/2$. The derivative estimate of
[angular variation (4)](overlap_collar_rotations_dec20.md)
therefore gives $S_M(Y')\le S_M(Y)+Ck$ by bounded incidence.
The box has Haar measure at least
$\prod_{e\in M\ {\rm links}} c' a_e^3$ since the normalized
Haar density in each chart is $4/[\pi^2 g_e^3]$.

For a complex polynomial of one real variable of degree
at most $n$, an interval $I$ of half-width $a\le1/4$ with
center of modulus at most $1/10$ and complex $|u|\le1/10$,
$$
 |P_1(u)|^{1/2}\le
 e^{C n(1+\log(1/a))}
          \frac1{2a}\int_I |P_1(x)|^{1/2}\,dx .                     \tag{6}
$$
For a root of modulus at most two, the mean log distance
on $I$ is at least $\log a-1$ by projection to the real
axis and minimization at the midpoint. The target distance
is at most three. For a root outside that disk the ratio
of target distance to any real distance is at most two.
Factor the polynomial, sum the log costs and use Jensen
for the exponential. A zero target value needs no argument.

Apply (6) in the $3k$ scalar coordinates of (4), one at
a time with all others held fixed. Integrating the resulting
nonnegative inequalities is valid also for identically zero
slices. By (5) this controls the square root of the modulus
of the target compression by the box average of the left
side of (3) times
$\exp[C L\sum_{e\in M\ {\rm links}}(1+\log(1/a_e))]$.
Insert (3), the upper bound on the action in the box and the
lower Haar density. The inverse box volume is absorbed into
this exponential. Taking the target isometries and then the
supremum proves (1).

The finite [checks](check_overlap_real_fillings_dec20.py)
cover the noncommuting compression, link chart, pole
determinant and denominator powers. The analytic estimates
above use a real integral of $p_v$ with all original fields.
At zero input mass, the conversion from that integral to
the original vacuum still has to be made.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
