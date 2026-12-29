# Spectrum of the sparse axis fields

This proves (1) of [Spokes](spokes.md). The constants can
depend on the fixed coarse side $B$, with no dependence on
$b$ or on the continuous phase choices in any of A, B, C.
We use the half normalization, including its factor at the
free symbol. Set
$$
 W=-1+\sum_{i=1}^4(\operatorname{lap}_i+\gamma_i\operatorname{diff}_i),
 \quad K=\Gamma W,\quad D=\tfrac12(1+\Gamma\operatorname{sign}K),
 \qquad
 \operatorname{lap}_i=1-(T_i+T_i^*)/2,\quad
 \operatorname{diff}_i=(T_i-T_i^*)/2 .
$$
Here $\Gamma$ is chirality. See
[the original Wilson expansion](../overlap_adjoint_20261205/plaquette_low_mode_count.md),
[Ward (12)](../overlap_adjoint_20261205/ward20_current_and_defect.md)
and the [spin transfer](../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md).
A subscript 0 retains just the seam angles of Spokes §1,
including the original antiperiodic signs, with no uniform tilt.

## 1. A trace estimate on lines of codimension three

On the charged plane the unperturbed operator is free with
periodic momenta. On the remaining color it has the four
antiperiodic shifts. In both cases the Fourier symbol satisfies
$$
 K_0(p)^2=1+2\sum_{i<j}(1-\cos p_i)(1-\cos p_j),\quad
 |D_0(p)|\ge c |p|,\qquad p\in[-\pi,\pi]^4 .
$$
Indeed the squared singular value is scalar. Its only zero
is $p=0$, since the sines must vanish and the Wilson scalar
part must be negative. There $D_0=i\gamma\cdot p/2+O(|p|^2)$.
Compactness gives the bound away from zero.
Thus $\ker D_0=\operatorname{ran}P$ and on its complement
$\|D_0^{-1}\|\le C_B b$. Below $G_0$ denotes the inverse
extended by zero on $P$.

Let $\mathcal S$ be the union of all the full coordinate
lines used by the segments and optional differences. It
consists of at most $4B^3$ lines. With
$R_0(t)=(K_0-it)^{-1}$,
$$
 \|\mathbf1_{\mathcal S} R_0(t)G_0\|
   \le C_B(1+t^2)^{-1/2}. \tag{1}
$$
For one line parallel to axis 1 take unitary Fourier transform
in that axis. At fixed $p_1$ its value is a sum of the
perpendicular Fourier coefficients with prefactor $n^{-3/2}$
and phases of modulus one. By Cauchy–Schwarz the squared
cost is bounded by
$$
 \frac C{1+t^2}\,
 \frac1{n^3}\sum_{p_\perp:\,p\ne0}
       \frac1{|p_\perp|^2+|p_1|^2}\le\frac{C'}{1+t^2}.
$$
For nonzero perpendicular momenta, shells of grid radius $k$
have at most $C(k+1)^2$ points with denominator bounded
below by $c k^2/n^2$ for $k\ge1$. A bounded number of
innermost nonzero points cost $O(n^2)$ each, including the
possible perpendicular zero with nonzero axial momentum.
Summing in $p_1$ by Plancherel proves the estimate. The argument
applies independently to the spin-color blocks with their
respective characters. Summing the squared bounds over
the fixed number of lines proves (1). Using only a full-space
operator bound $C_B b$ here would generally lose the high gap.

## 2. Uniform high gap and the low count

Write $J_K=K-K_0$, $R(t)=(K-it)^{-1}$.
The bounded hopping stencil and [Spokes §1](spokes.md) give
$$
 \|J_K y\|\le C b^{-1}\|\mathbf1_{\mathcal S}y\|
                  +C b^{-4}\|y\|.
 \tag{2}
$$
Indeed each modified nonuniform edge has both endpoints on
one of those lines. The uniform increment on every edge is
$O(b^{-4})$. Thus $K$ retains a fixed gap and both resolvents
are bounded by $C/\sqrt{1+t^2}$. The sign difference has the
absolutely convergent representation
$$
 D-D_0=-\frac{\Gamma}{2\pi}
             \int_{-\infty}^{\infty}R(t)J_K R_0(t)\,dt .
 \tag{3}
$$
This follows by symmetric integration of the scalar resolvent
at a real nonzero spectral value and the resolvent identity.
Using (1),(2) in (3) yields
$$
 \|(D-D_0)G_0\|\le C_B(b^{-1}+b^{-3}) .
$$
In particular $\|D y\|\ge c_B b^{-1}\|y\|$ on $P^\perp$
for all sufficiently large $b$.

On the constant charged columns $K_0=-\Gamma$ and $R_0(t)$
preserves that space. Its mass fraction in the lines is
bounded by $C_B b^{-3}$ in squared norm. Thus (2),(3) yield
$$
 \|DP\|\le C_B b^{-5/2}. \tag{4}
$$
The min–max principle applied to the two subspaces proves that
exactly eight singular values are below $\kappa/b$ for a
sufficiently small fixed $\kappa>0$. We have yet to show their
sizes. The upper bound in (4) by itself would not prove a
nonvanishing Pfaffian.

## 3. The size of the compressed matrix

The full Wilson perturbation is Hermitian in $K$. In (3)
expand once more by
$R=R_0-R_0 J_K R$. On compression to $P$ the remainder
is $O_B(b^{-5})$ since each end contributes $J_K R_0(\pm t)P$
of norm at most $C_B b^{-5/2}/\sqrt{1+t^2}$, and the
middle resolvent gives one more integrable power. For the
linear term the divided difference of the sign on $- \Gamma$
is zero within an eigenspace and one between the two eigenspaces.
Indeed for $s,t'\in\{1,-1\}$ its integral coefficient is
$-\pi^{-1}\int (s-it)^{-1}(t'-it)^{-1}dt$, equal to the
difference quotient at distinct values and zero for equal
values by differentiation on either open half-line. Therefore
with $A=P J_K P$,
$$
 PDP=\tfrac14\Gamma(A-\Gamma A\Gamma)+O_B(b^{-5}).
$$
On the constant charged space we have exactly
$$
 A=\Gamma\left[\sum_i\operatorname{av}_x(1-\cos\phi_i(x))
      +\sum_i\gamma_i J\,\operatorname{av}_x\sin\phi_i(x)\right].
$$
In taking the difference the backward edge has the same spatial
average after a shift. The scalar term is killed by the divided
difference, while $\Gamma\gamma_i=-\gamma_i\Gamma$. Thus
[Spokes (3)](spokes.md) gives the actual coefficient
$$
             PDP=\frac{1}{2 b^4}M+O_B(b^{-5})\qquad
                  \text{on }\operatorname{ran}P .\tag{5}
$$
An estimate that retains only the absolute maximum gauge angle
would not see this power. In particular the same sparse lines
that change the two observed averages by order one contribute a
specific linear shift in (5), canceled as prescribed in Spokes (2).

## 4. Spectral angle and inverse

Let $E$ denote the rank-eight projection already counted.
The half-overlap is normal and $D^*=\Gamma D\Gamma$, since
$2D-1$ is the product of two self-adjoint involutions.
Hence $E$ commutes with $D$ and with $\Gamma$. Put
$\delta_b=\|(1-E)P\|$. The high spectral gap and (4) first
give $\delta_b=O_B(b^{-3/2})$. The following stronger bound
is needed for the compression error.

Use the off-diagonal block equation on the orthogonal
decomposition $P\oplus P^\perp$. For $x\in\operatorname{ran} E$
write $x=u+y$ with $u=Px$. Then
$$
 D_0 y=(1-P)D x-(1-P)(D-D_0)P u
                     -(1-P)(D-D_0)y .
$$
The **left** inverse estimate
$$
 \|G_0(D-D_0)\|\le C_B/b
$$
follows by taking adjoints of the right estimate after
conjugation by $\Gamma$, since both $D,D_0$ are
$\Gamma$-Hermitian and $G_0^*=\Gamma G_0\Gamma$.
For the constant input one has the improvement
$$
 \|G_0(D-D_0)P\|\le C_B b^{-5/2}.\tag{6}
$$
To prove (6) use (3) with $R$ replaced first by $R_0$
and the remainder as in §3. The operator
$G_0\Gamma R_0(t)\mathbf1_{\mathcal S}$ has norm at most
$C_B/\sqrt{1+t^2}$ by the line calculation of §1 on its
adjoint. In that calculation the order of the Fourier spin
matrices is immaterial to their norm bound, and $\Gamma$
preserves each color. In the linear term use this bound on
the line-supported part of $J_K R_0(t)P$ with norm
$O_B(b^{-5/2})/\sqrt{1+t^2}$. The uniform part costs
$O_B(b\cdot b^{-4})/\sqrt{1+t^2}$ before the other
resolvent factor. In the remainder,
$\|G_0\Gamma R_0(t)J_K\|\le C_B b^{-1}/\sqrt{1+t^2}$
by the same decomposition, and the last factor is
$J_K R_0(t)P$. All these products are integrable. This
proves (6).

The two one-sided spectral angles are equal because the
ranks are equal. The squares of their norms are one minus
the smallest squared singular value of $EP$ between its
two ranges. In particular $\|(1-P)E\|=\delta_b$.
As $D$ maps $E$ to itself and $\|DE\|\le C_B b^{-5/2}$,
applying $G_0$ in the block equation and taking the supremum
over unit $x$ gives
$$
 \delta_b\le C_B b\,\delta_b b^{-5/2}
                 +C_B b^{-5/2} + (C_B/b)\delta_b .
$$
Absorb the two small terms. Thus $\delta_b=O_B(b^{-5/2})$
and the same is true of $\|P-E\|$.

Take the isometry $U=EP(PEP|_P)^{-1/2}$ from $P$ to $E$.
On $P$, $PEP=1+O_B(b^{-5})$ and
$\|P(1-E)D(1-E)P\|\le\delta_b^2$.
Since $E$ reduces $D$, (5) implies
$$
 U^* D U=(2b^4)^{-1} M + O_B(b^{-5}).
$$
The matrix $M$ is skew-adjoint, unitary and exchanges the
two chiralities. This proves (1) of Spokes, including the
multiplicities since $U$ commutes with the spin grading in
the two ranges. The spectrum is strictly nonzero. The
nonnegative Pfaffian of the [real adjoint measure](../overlap_adjoint_20261205/measure_and_chiral.md)
is therefore strictly positive. As $M^{-1}=-M$, we obtain
the useful operator estimate, extending $M$ by zero off $P$,
$$
 \left\| E(D^{-1}-1)E+2b^4 M\right\|\le C_B b^3,
 \qquad
 \|(1-E)(D^{-1}-1)\|\le C_B b .                 \tag{7}
$$
For the first estimate use the convergent inverse expansion
on $P$ and $\|U-P|_P\|=O_B(b^{-5/2})$. Only the actual
nonzero-rank examples are inverted here. No inverse at a
singular configuration, and no probability estimate from
a fixed-field inverse, is used.
