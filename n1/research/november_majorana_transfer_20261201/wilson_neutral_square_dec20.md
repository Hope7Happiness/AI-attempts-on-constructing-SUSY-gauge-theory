# A real multiplication estimate in each Wilson thermal sector

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**4008e2068201d30fe33081231cfbe5103265a7d8**.

## 1. Both cuts in the same trace

Use [static transport (1)–(3)](wilson_static_transport_dec19.md)
at **f3dafa893edb35a5bd9081bb523b291e188d4c04** with period and side
$N$, $h=1/\beta=g^2/4$, $\beta/\log N$ in a compact positive interval
and real $m\in J\Subset(-1,\infty)$. Keep periodic gauge and spatial spin,
antiperiodic temporal spin, the negative Majorana exponent, charge divisor
and all temporal Haar projections. Let $S$ be any nonzero static sector
with the sum of doubled spins at each site bounded by a fixed $D_0$.
The number of occupied sites is unrestricted. Keep $B=vF$ with the full
canonical Fock density $F$, kinetic convolution $K$, kinetic transfer
$T=K^{1/2}BK^{1/2}$ and spatial transfer $T'=B^{1/2}KB^{1/2}$.
Write $\tau_S^N=Z_S$ for the singlet trace of $T^N$. Use the paired
eigenbases and thermal norms of transport §1. Input eigenstate $j$ has
weight $w_j=\lambda_j^N/Z_S$ and for output eigenstate $i$ put
$r=\lambda_i/\lambda_j$. Allow the unrestricted output before the Gauss
projection. For an equivariant map into a static tensor only its singlets
contribute.

Let $A$ append a column of fixed real polynomial multiplications $f$ on
a fixed finite set of spatial links, identity on **all** existing indices.
Its components are in a constant orthonormal basis of the new tensor.
In the sum over states use spatial entries $A_{ij}$. For each scalar $f$
set $W(f)=K^{1/2}fK^{-1/2}$ and $V(f)=K^{-1/2}fK^{1/2}$, and assemble
columns componentwise. Then
$$
 \begin{aligned}
 \sum_{i,j\ {\rm states}}w_j(1-r)|A_{ij}|^2
  &=\tfrac12\sum_{f\ {\rm components}}
          \langle[W(f),V(f)]\rangle_{S,k}
                   -\tfrac12\|W(A)-V(A)\|_{S,k}^2\\
  &=2h\sum_{\nu\ {\rm bond\ directions}}\|D_\nu A\|_{S,k}^2
                   -\tfrac12\|W(A)-V(A)\|_{S,k}^2+o(h).          \tag{1}
 \end{aligned}
$$
Here $k$ denotes the kinetic cut. Each direction uses a positive bond
and one of its three orthonormal generators $-{\rm i}\sigma_j/2$
with Pauli matrices $\sigma_j$, acting on the left. $D_\nu A$ is the
derivative of the coefficient. The remainder is uniform in $S$.

Indeed the kinetic entries of $W(A),V(A)$ are respectively
$\sqrt r A_{ij},A_{ij}/\sqrt r$ by the paired basis identities since
$A$ commutes through $B$. Thus
$$
 \|W(A)-V(A)\|_{S,k}^2
    =\sum_{i,j\ {\rm states}}w_j\frac{(1-r)^2}{r}|A_{ij}|^2 .
$$
For real $f$, $V(f)=W(f)^\dagger$ before projection. Hence the
commutator sum is $\|V(A)\|_{S,k}^2-\|W(A)\|_{S,k}^2$.
This proves the first equality including its sign. These products act
on smooth vectors by transport §1. The scalar argument need not hold
for a matrix acting on the **old** static indices.

## 2. The coefficient on every low band

On one link write $P_l$ for doubled spin $l$. Use
[the sphere calculation (1)–(3)](wilson_forest_kinetic_dec19.md)
at **86e5396aae6502d04d61d794ef939fd1f0fce400**. The kinetic
eigenvalues on this link are $2e^{-\beta} I_{l+1}(\beta)/\beta$
with modified Bessel functions $I_{l+1}$. For the adjacent ratio
$r_l=I_{l+2}/I_{l+1}$, $l\ge-1$, set $z=l+3/2$ and
$R=\exp[-\operatorname{arsinh}(z/\beta)]$. The adjacent bounds give
$0<r_l\le R$. Differentiating with respect to $\beta$ using
$I_n'=I_{n+1}+n I_n/\beta$ and the recurrence gives
$$
 \begin{aligned}
 r_l' &=1-r_l^2-2zr_l/\beta, &
 R'&=\frac{zR}{\beta\sqrt{\beta^2+z^2}},\\
 (R-r_l)'&=R'-(R+r_l+2z/\beta)(R-r_l).
 \end{aligned}
$$
Since $R+2z/\beta=R^{-1}\ge1$, integration from $\beta/2$ gives
$0\le R-r_l\le4zh^2+e^{-\beta/2}$. In particular for
$0\le l\le\beta/2+2$ the mean value theorem on
$\sqrt{1+t^2}\mp t$ and $\operatorname{arsinh}t$ gives
$$
 \begin{aligned}
 r_l-r_{l-1}&=-h+O(h^2(l+2)),&
 r_l^{-1}-r_{l-1}^{-1}&=h+O(h^2(l+2)),\\
 \log r_l-\log r_{l-1}&=-h+O(h^2(l+2)).                           \tag{2}
 \end{aligned}
$$
All ratios here are bounded below by a positive constant.

Let $X=x_i,Y=x_j$ be real quaternion coordinate functions on the unit
three-sphere in four Euclidean coordinates, metric $\delta_{ij}$.
The output $l$ block of $[W(X),V(Y)]P_l$, with $P_l$ at both ends,
is exactly
$$
 \begin{aligned}
   &2(l+1)h(XP_{l+1}Y-YP_{l-1}X)\\
   &\quad +(r_l^{-1}-r_{l-1}^{-1})XP_{l+1}Y
              +(r_{l-1}-r_l)XP_{l-1}Y .
 \end{aligned}
$$
Here $P_{-1}=0$. The first line is $h(\delta_{ij}-2XY)$
compressed to this block by the sphere calculation (3).
The second is $hXY+O(h^2(l+2))$ there. On output $l'=l\pm2$
when present, the coefficient multiplying $P_{l'}XY P_l$ is
$2\sinh((\log r_{p+1}-\log r_p)/2)$ with $p=\min(l,l')$.
This equals $-h+O(h^2(l+2))$. Twice the three left fields form
an orthonormal tangent frame, so the Euclidean tangent projector
gives
$$
 \left\|\left([W(X),V(Y)]-
    4h\sum_{\nu\ {\rm bond\ directions}}(D_\nu X)(D_\nu Y)\right)P_l\right\|
 \le C h^2(l+2),\qquad l\le\beta/2 .                               \tag{3}
$$
On larger labels the left side is at most $Ch$ by the sphere
calculation (1). Distinct links give zero on both sides.

## 3. Removing the restriction on the labels

For fixed scalar polynomials $f,g$, use the commutator product rule
in each argument on the finite harmonic core. Each term has one
coordinate commutator. The other factors are coordinate multiplications
conjugated by $K^{1/2}$ or $K^{-1/2}$. On input labels with maximum
$L$ on the support, every intermediate shift is bounded by a fixed
integer. Each conjugated factor has norm at most $C(1+hL)^{1/2}$
and differs from multiplication by at most $Ch(L+1)$ for
$L\le\beta/3$, by the adjacent ratios. Replacing the commutator
by (3) and the remaining factors by multiplications gives
$$
 h^{-1}[W(f),V(g)]-
        4\sum_{\nu\ {\rm bond\ directions}}(D_\nu f)(D_\nu g).
                                                                    \tag{4}
$$
The norm of this difference on each input tuple is at most
$Ch(L+1)$ for $L\le\beta/3$, at most $C(1+hL)^C$ otherwise.
The gradient on the right of the subtraction follows by the two
ordinary product rules. For any fixed net band change, different
input tuples have orthogonal outputs, and only finitely many changes
occur. Thus the thermal squared norm is bounded by a constant times
the mean of the squared bounds. By
[local flatness (4)](wilson_cube_flatness_dec20.md) at
**dc49e9c9dab9c0cbcd6b82a14e43a429e8045e79**,
$h^2\langle(L+1)^2\rangle_{S,k}=o(1)$. Up to $L=A_0\beta$
this suffices. Beyond it transport §2 gives the exponential tail
$C e^{-c L}$ after a union bound. This proves convergence to zero
in (4) and hence the second equality in (1), with no assumption of
a local maximum or a specified parity pattern.

[Exact checks](check_wilson_neutral_square_dec20.py) test the
angular projections, the sign of the two off-diagonal coefficients,
the ratio equation and the mixed square with noncommuting factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
