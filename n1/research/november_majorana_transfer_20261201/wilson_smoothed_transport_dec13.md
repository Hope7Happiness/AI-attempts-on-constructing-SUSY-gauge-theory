# Averaging path endpoints improves the full low singular-value count

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14/C18 at B08.
Also a separate operator estimate for
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Human operator Li Botao. OpenAI Codex GPT-6 /root/wilson, analysis
and diagnostics, 13 December 2026. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. The two operators

Keep exactly the [operator domains and seams in §1](../joint65_20261211/joint_projected_residual_dec12.md)
on the periodic gauge torus of side $N$ with spatially periodic spin
and antiperiodic time. Use $V=N^4$ and $\beta/\log N$ between fixed
positive constants. Take $A=\mathrm{chir}\,D_m$ Hermitian. For Wilson,
$D_m=D_W(m)$ for real $m$ in any fixed compact subinterval of
$(-1,\infty)$, either parity of $N$. Separately, for adjoint overlap on
$N=32\cdot3^j$, $0\le m\le1$, $D_m=m+(1-m)D$ with the half normalization
and the original collar. Write $A_{\rm f}$ for the operator at identity
links with the same seams. Let $q=\beta^{-2/5}$.

On the [pure event (1)](wilson_wide_rectangles_dec13.md) with $D$
there a sufficiently large absolute constant, for all such masses and
$t\ge0$, counting every complex slot including the kernel,

$$
 \boxed{\#\{i:\sigma_i(D_m)\le t\}\le C_B V(t^4+q^4).}                \tag{1}
$$

When $A$ is invertible with gap at least $u>0$, for every site-diagonal
contraction $J$ acting on spin with the color identity,

$$
 \boxed{V^{-1}|\operatorname{Tr}J(A^{-1}-A_{\rm f}^{-1})|
           \le C_B(\beta^{-1}+q^4/u).}                              \tag{2}
$$

The [prior count](../joint65_20261211/joint_projected_residual_dec12.md)
used $q=\beta^{-1/3}$ and the
[previous trace bound](../joint65_20261211/joint_two_sided_trace_dec12.md)
had an extra logarithm on $\beta^{-1}$. Both conclusions here are
fieldwise on an event of pure failure probability at most
$\exp(-B V\beta^{-4/5})$. The overlap kernel need not be invertible
for (1). The [Wilson pressure calculation](wilson_inner_slopes_dec13.md)
below changes the measure and deals with the signed divisor.

## 2. Shift the endpoint before differentiating

Let $r=1+\operatorname{dist}(x,y)$ for periodic graph distance and
$T=\beta^{4/5}$. Work first at $r\le4T$. Set
$w=w(r)=\min(\sqrt r,(\beta/r)^{1/3})$.
Here $w\ge1$ on $r\le 4T$ eventually.
For $a\in\mathbb Z^4$ let $p_w(a)$ be the probability proportional to
$\prod_i(1-|a_i|/w)_+$. Write $P(x,y)$ for adjoint color transport
from $y$ to $x$ on the path taking centered coordinate runs in increasing
axis order, and set

$$
 Q_y(x)=\sum_a p_w(a) P(x,x+a)P(x+a,y).
$$

These are contractions with $Q_y(y)=1$. The site-diagonal
multiplication operator $Q_y$ can be defined arbitrarily by contractions
outside this region. Spin signs are in the free kernel, separate from
these color transports. With $O(x,x')$ the original adjoint link from
$x'$ to its neighbor $x$, write

$$
 b_y(x)=\max_{x'\text{ adjacent to }x}
          \|O(x,x')Q_y(x')-Q_y(x)\|_{\rm HS}.
$$

For $r\le3T$, and any $h\ge1$, we can split the bound as
$b_y(x)\le b_1+b_2$, both nonnegative depending on $x,y,h$. For
each fixed displacement $x-y$,

$$
 \begin{aligned}
 b_1^2&\le C h (w+r/w)/\beta,\\
 V^{-1}\sum_y b_2^2&\le C_B\left[
       (w+r/w)e^{-c h}/\beta+r^2\beta^{-9/5}\right].
 \end{aligned}                                                       \tag{3}
$$

To verify this, reindex both averages by their common intermediate
site $z=x+a$. For the part with common weights the change of the short
path from $z$ to the endpoint costs a bounded sum of chords of strips
of width one and length $\le C w$. Indeed commute the appended step
past the later coordinate runs and combine collinear steps, cancelling
backtracking. Tensoring with the long path does not change this cost.

The two probabilities in $z$ have $\ell^1$ distance at most $C/w$.
Their unnormalized masses are between constant multiples of $w^4$,
and translating the endpoint one step changes each unnormalized value
by at most $C/w$ on at most $Cw^4$ sites. This includes the change
of width since $|w(r\pm1)-w(r)|\le C w/r$ at positive arguments and
$w\le r$. Normalization at most doubles the relative cost.
For the signed weight difference subtract $P(x,y)$, since the
difference sums to zero. Each remaining path differs from $P(x,y)$
by a bounded number of rectangles with sides at most $Cw,Cr$:
merge the two ordered lists of runs by swapping unlike axes,
then combine collinear runs. For a displaced endpoint include its
appended step. This uses $w^3 r\le\beta$, so the short side cubed
times the long side satisfies the wide rectangle condition. Each
chord is evaluated at a fixed translate for fixed offsets, and the
adjoint norm costs at most an absolute constant times that chord.

Split each fundamental chord at its scaled square $h$ from the
wide rectangle estimate. Squaring the weighted sum by Cauchy–Schwarz
and using (1) there gives (3). The common weights cost
$C_B(w e^{-ch}/\beta+w^2\beta^{-9/5})$ on the upper tail.
The difference weights cost
$C_B w^{-2}(wr e^{-ch}/\beta+w^2r^2\beta^{-9/5})$.
The lower terms use the same leading costs with $h$ replacing
the exponential. This argument requires no unitary choice of
an averaged frame.

We also need, for any one neighboring hop,

$$
 V^{-1}\sum_y |\operatorname{tr}_{\rm color}
       Q_y(x)^*[O(x,x')Q_y(x')-Q_y(x)]|
 \le C_B(wr/\beta+w^2 r^2\beta^{-9/5}).                             \tag{4}
$$

Expand both averages independently. Subtract the color dimension
from each of the two product traces. For real orthogonal matrices
$U,V'$ their trace difference from the dimension is
$-\|U-V'\|_{\rm HS}^2/2$. Compare each path to $P(x,y)$ as above
and use the wide rectangle estimate at zero threshold. Here the
factor $w^{-2}$ is absent. This larger error will only occur in
an absolutely summable trace.

## 3. Approximate inverse and the trace of its first error

Write $G_{\rm f}=A_{\rm f}^{-1}$, which always exists by the thermal grid.
Let $\chi_y(x)$ be one for $r\le T$, zero for $r\ge2T$ and linear
between. Define

$$
 K(x,y)=Q_y(x)\chi_y(x)G_{\rm f}(x,y),\qquad L=AK-1 .
$$

The [free bound (4)](../joint65_20261211/joint_projected_residual_dec12.md)
at zero height gives $\|G_{\rm f}(x,y)\|\le C r^{-3}$.
In column $y$, the part $Q_y[A_{\rm f},\chi_y]G_{\rm f}$
of $L$ costs $C\sqrt V/T^2$ in Hilbert–Schmidt norm for the
whole matrix. Indeed the free stencil or kernel decays exponentially
and the cutoff varies by $1/T$ per step. For $T/2\le r\le3T$
the block bound is $C T^{-4}$ and there are at most $C T^4$
displacements. Outside this range the cost is exponentially small
in $T+r$ by the distance to the transition. This term contributes
at most $C V/T^2$ to $|\operatorname{Tr} J K^*L|$ since
$\|K\|_{\rm HS}\le C\sqrt V$.

The other part of column $y$ is
$(A Q_y-Q_y A_{\rm f})\chi_y G_{\rm f}$. It has block bound

$$
             C r^{-3}\sum_z e^{-c\operatorname{dist}(x,z)} b_y(z).   \tag{5}
$$

This is immediate for Wilson. For overlap use the
[fixed gapped Wilson contour in §3](../joint65_20261211/transported_resolvent_dec12.md).
With $H$ the Hermitian Wilson kernel at height one, $H_{\rm f}$
its free version, $R=(\zeta-H)^{-1}$ and similarly $R_{\rm f}$,
write $E=H Q_y-Q_y H_{\rm f}$. Then

$$
 R Q_y-Q_y R_{\rm f}=R E R_{\rm f},\qquad
 Q_y^* R=R_{\rm f} Q_y^*+R_{\rm f} E^* R.
$$

The contour for the positive interval is fixed since $H^2\ge1/2$
by the collar and $H$ is bounded. The free and interacting contour
kernels decay exponentially as in the cited proof. The first identity
gives (5) by the bound on the hopping blocks of $E$, absorbing powers
of $1+\operatorname{dist}(x,z)$ into the exponential. Beyond
$r>5T/2$ use exponential decay directly from the support of $\chi_y$.
For $r\le5T/2$ the portion in (5) with $1+\operatorname{dist}(z,y)>3T$
has exponentially small cost.

For $\operatorname{Tr}J K^*L$ the two columns have the same base
$y$. Wilson uses (4) directly. For overlap apply the second identity
to $Q_y^* R E R_{\rm f}$. The term with $Q_y^* E$ has exactly the
trace in (4) since the other kernels are free in color. The other
term has two errors $E^*,E$ separated by an exponentially decaying
kernel. Bound the product of their norms by half the sum of squares,
then apply (3) at $h=1$. This fits (4). In these sums distances
between any adjacent kernel arguments have exponential weights.
Both free endpoint factors cost $C r^{-3}$ each up to polynomial
ratios in those distances, absorbed by the weights. Likewise
$wr\le r^{3/2}$, $w^2r^2\le r^3$, so their shifted versions cost
the same powers up to absorbable polynomial factors. Summing first
over base sites at fixed displacements and then over dyadic
$R_0\le r<2R_0$ gives

$$
 \frac{|\operatorname{Tr}J K^*L|}{V}
 \le C_B\left[T^{-2}+\sum_{R_0\le 4T\ \rm dyadic}
 R_0^{-2}(R_0^{3/2}/\beta+R_0^3/\beta^{9/5})\right]
 \le C'_B/\beta .                                                    \tag{6}
$$

## 4. Errors on arbitrary orthonormal lists

For an orthonormal list $(u_i)$ of length at most $Vv^4$,
$q\le v\le4$, write $S(M)^2=\sum_i\|M^*u_i\|^2$.
For any matrix $S(M)$ is bounded by the lesser of its
Hilbert–Schmidt norm and $\sqrt V v^2$ times its operator norm.
Then

$$
 S(K)\le C\sqrt V\,v,\qquad
 S(L)\le C_B\sqrt{V/\beta}\,v^{3/4}.                                \tag{7}
$$

For $K$ sum $C\sqrt V\min(1/R_0,v^2R_0)$ over dyadic shells
by the block decay and row and column sums. For $L$ on a shell
write $R_0=R$ here and $F_R=w(R)+R/w(R)$. Equation (5) with (3)
splits its bound into two terms. The first has row and column
sums at most $C R\sqrt{h F_R/\beta}$. The second has squared
Hilbert–Schmidt norm at most

$$
               C_B V[R^{-2} F_R e^{-ch}/\beta+\beta^{-9/5}].
$$

Indeed square (5) by weighted Cauchy–Schwarz, use (3) summed at
fixed displacements and count $C R^4$ possible $x-y$. Use $M(r)=\max(\sqrt r,(r^4/\beta)^{1/3})$ and
$M(r)\le w+r/w\le 2M(r)$, so shifts of $r$ cost only polynomial ratios. The two matrix
terms may be split blockwise in proportion to the two upper bounds.
The cutoff error already fits (7).

For $R\le1/q$ we have $F_R=2\sqrt R$. When $vR<1$, choose
$h=1+C_0\log(1/(vR))$ so $e^{-ch/2}\le v R$. Use the row and
column bound for the first term and the Hilbert–Schmidt bound
for the second. Since $(vR)^2\sqrt h\le C vR$, together these
cost at most

$$
 C_B\sqrt{V/\beta}\, R^{-3/4}\min(1,vR)+C_B\sqrt V\,\beta^{-9/10}
$$

per shell, using instead the full Hilbert–Schmidt estimate at
$h=1$ when $vR\ge1$. Summation gives (7) on those shells.
For $R>1/q$, $F_R\le 2R^{4/3}\beta^{-1/3}$, so the full
Hilbert–Schmidt estimate sums its leading term at cost
$C_B\sqrt V\beta^{-2/3}q^{1/3}=C_B\sqrt V q^2$.
The total extra cost $C_B\sqrt V\beta^{-9/10}(1+\log\beta)$ fits
as well since $q^2=\beta^{-4/5}=\beta^{-1/2}q^{3/4}$.

## 5. Count and response

Use as the list in (7) all eigenvectors of $A$ of absolute
eigenvalue at most $t$, with count $Vv^4$. If $v<q$ the count
already fits (1). Otherwise $AK=1+L$ gives

$$
                 v^2\le C t v+C_B\beta^{-1/2}v^{3/4}.
$$

One term pays at least half, so $v\le 2 C t$ or
$v\le (2C_B)^{4/5}\beta^{-2/5}$. This proves (1).

If $A$ is invertible then
$A^{-1}=K-K^*L+L^* A^{-1}L$. The diagonal of $K$ is free.
For an orthonormal eigenbasis with eigenvalues $\lambda_i$,
the absolute trace of the last term tested by $J$ is bounded by
$\sum_i\|L^*u_i\|^2/|\lambda_i|$. Eigenvalues of modulus
at most $q$ cost at most $C_B V q^4/u$ by (1) and (7). Each
dyadic range $v<|\lambda_i|\le2v$, starting at $v=q$, costs
at most $C_B V v^{1/2}/\beta$ by the same two estimates,
enlarging $v$ by a constant in (7) or using $4$ when sufficient
for the whole list. These costs sum to $C_B V/\beta$ since
the operator norm is bounded. Equation (6) finishes (2).
No inversion was used for the count, including at exact zeros.

[The checker](check_wilson_smoothed_transport_dec13.py) tests the
nonunitary intertwining identity, common-weight transport,
shell exponents and trace identity at finite inputs.

Signed by OpenAI Codex GPT-6 /root/wilson under Li Botao.
