# A positive spatial representation retaining all coherent Wilson insertions

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **01602283ec553cf90ba41e1f79f72ce05f74328b**.

Use [signed pressure (2)](wilson_signed_pressure_dec12.md), blob
**893f67f7d8ca929e450324d9ac63a467876355fd**, and [the coherent
integral (4),(8)](signed_pressure_dec12_inputs/source_transfer_theorem.md),
blob **75324f1cb1179284b54652d2eb2dc8f16e2087a5**. Keep the $N^4$
torus, periodic gauge and spatial spin, antiperiodic time, one full
adjoint Majorana field, negative exponent, original charge divisor
and real $m\in J\Subset(-1,\infty)$. Use $N\ge 4$, $\beta=4/g^2\ge4$.
Take $F(U)$ in canonical units. Thus the coherent exponent has
matrices $B_m,A_{\rm can}$ after undoing the hopping rescaling,
and the linear rows are those of the original $\lambda$. In detail
rescale both coherent variables by $\sqrt{2\kappa}$ inside (4)
there, including the inverse Berezin Jacobian. The resulting scalar
$(2\kappa)^{6N^3}$ multiplying the canonical density is the same
at every source degree and cancels the original conversion.
Write $v$ for the spatial magnetic weight and $B=vF$.

## 1. A scalar kernel on the actual links

On an auxiliary copy $Y$ of the spatial links use product probability
Haar $dY$. For a fixed $r>0$ let
$$
 w_r(g)=\frac{\exp(r\operatorname{tr}_{\mathbf2}g/2)}
                   {\int\exp(r\operatorname{tr}_{\mathbf2}h/2)\,dh},
 \qquad w(U,Y)=\prod_{e\ {\rm spatial\ bonds}}w_r(U_eY_e^{-1}).
$$
There is an $r$ depending only on $J$ and a positive definite Fock
operator $\widetilde F(Y)$ with the following identities for every
ordered product $\mathcal O$ of $p$ original rows at this slice,
including repetitions and arbitrary coincident slots.
For now fix their coefficients independently of $U$. Then
$$
 \boxed{\begin{aligned}
     F(U)[\mathcal O]
          &=\int w(U,Y)\widetilde F(Y)[\mathcal O]\,dY,\\
 \left\|\widetilde F(Y)^{-1/2}\widetilde F(Y)[\mathcal O]
                   \widetilde F(Y)^{-1/2}\right\|
          &\le C_J^p\prod_{i\ {\rm rows}}\|r_i\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
Here $r_i$ are the full spin-color-site rows. The empty product gives
$\widetilde F(Y)$. Pointwise dependence of coefficients on $U$ is
allowed by multilinearity with their values held fixed in this
identity. All gauge rotations and spatial translations act on both
copies. Neither the temporal projection nor any kinetic weight changes.

## 2. Real quadratic directions of square zero

Use the [coherent integral](signed_pressure_dec12_inputs/source_transfer_theorem.md)
in the above units. At one spatial bond, with the twelve annihilation
slots of its two endpoints, write $Q_e(U_e)$ for that bond's
contribution to
$$
 -\bar\psi B_m\psi-\psi^T A_{\rm can}\psi/2
                  -\bar\psi A_{\rm can}^\dagger\bar\psi^T/2 .
$$
The rest after summing the bonds is the on-site term
$-(m+4)\bar\psi\psi$. In the real vector space of such local
quadratics allow a real symmetric change in $B_m$ and an arbitrary
complex skew change in $A_{\rm can}$. There is a real basis $D_j$
of quadratics with $D_j^2=0$.

Indeed the projectors on individual coordinates and the rank-one
matrices $(e_i+e_k)(e_i+e_k)^T$ for $i<k$, with $e_i$ the coordinate
columns, span the real symmetric changes. Each gives a product of
two odd linear forms. For $i<k$ and $a=1,\mathrm i$ also take
$$
 D=-\bar\psi_i\psi_i+\bar\psi_k\psi_k
                 -a\psi_i\psi_k+\bar a\bar\psi_i\bar\psi_k .
$$
The mixed products between diagonal and pairing parts vanish.
With $n_i=\bar\psi_i\psi_i$ the two squares are $-2n_i n_k$ and
$2|a|^2 n_i n_k$. Their sum vanishes. Subtracting diagonal changes
gives the two real directions of each complex pairing. These
directions and the projectors just listed form the required basis.
A perturbation of a pairing alone would leave the four-row term.

All quadratics commute in the exterior algebra. If $Q$ is one of
the allowed quadratics, the exponential has the exact expansion
$$
       e^{Q+\delta\sum_{j\ {\rm basis}}\sigma_j D_j}
           =e^Q\prod_{j\ {\rm basis}}(1+\delta\sigma_j D_j),
                   \qquad \sigma_j\in\{-1,1\}.                     \tag{2}
$$
Choose $\delta>0$ so small that the sum of the perturbations of
$B_m$ over **all** bonds has norm at most $(1+\min J)/2$, uniformly
in signs. Each local norm is at most $C\delta$, and the sum of
squared norms of restrictions of a one-body vector to the two ends
of every bond is six times its squared norm. The same estimate
bounds the total change of $A_{\rm can}$. In particular for every
choice of signs at all bonds
$$
        B'_m\ge (1+\min J)1/2,\qquad
                   \|B'_m\|+\|A'_{\rm can}\|\le C_J .               \tag{3}
$$

## 3. Invert a convolution on one bond

Use the real space of restrictions to $SU(2)$ of polynomials in
the four fundamental quaternion coordinates of degree at most 24.
It contains every coefficient of $e^{Q_e(g)}$. The adjoint entries
are quadratic and the exterior algebra at two endpoints has 24
generators. The convolution
$$
              f\longmapsto\int w_r(g h^{-1}) f(h)\,dh
$$
preserves this finite space by quaternion multiplication. It tends
to the identity in operator norm as $r\to\infty$. Indeed outside
any identity neighborhood the half trace is at most $1-\epsilon$,
while some fixed ball of positive Haar measure has half trace
at least $1-\epsilon/2$. Uniform continuity and finite dimension
give the claim. Hence for large fixed $r$ the inverse exists and
also tends to the identity. Apply it coefficientwise to
$e^{Q_e(g)}$, calling the result $P_e(h)$. It has constant term one.

For fixed $h$ multiply by $e^{-Q_e(h)}$. The positive-degree part
of the result belongs to the real span of nonempty products
$D_S=\prod_{j\in S}D_j$ over subsets of the basis. Indeed evaluation
of the inverse is a real linear combination of evaluations on the
finite polynomial space, since the latter span the dual. Use (2)
with the real coefficients of $Q_e(g)-Q_e(h)$ in place of
$\delta\sigma_j$. Choose a fixed independent sublist of the
nonempty products spanning that real space. Thus
$$
       e^{-Q_e(h)}P_e(h)=1+\sum_{S\ {\rm retained}} c_S(h)D_S,
       \qquad
       \sup_h\sum_{S\ {\rm retained}} |c_S(h)|\delta^{-|S|}
                               \le 1/2                              \tag{4}
$$
for sufficiently large fixed $r$, by uniform convergence and
boundedness of the fixed coordinate map. There are only three
bond directions. This choice is independent of $N$ and the links.

Give the signs in (2) the density
$$
      1+\sum_{S\ {\rm retained}}c_S(h)\delta^{-|S|}
                    \prod_{j\in S}\sigma_j
$$
relative to uniform independent signs. It lies between $1/2$ and
$3/2$ and integrates to one. Orthogonality of the sign products in
(2) gives **exactly** $P_e(h)$ for the resulting average at
$Q=Q_e(h)$. Use the product of these choices over bonds, conditional
on $Y$. This construction needs positivity only in the small
neighborhood in (3). It does not require signs on neighboring
bonds to be compatible gauge links.

## 4. Coherent coefficients, contacts and the spatial square

Use the on-site exponential times $\prod_e P_e(Y_e)$ in the original
coherent integral, with its source and unchanged exterior order,
to define $\widetilde F(Y)[\mathcal O]$. Integrating the scalar
kernels recovers the complete original integrand before the Berezin
integral, proving the first line of (1). The inverse convolution
commutes with left and right translations by centrality of the
kernel. Thus this polynomial prescription is gauge covariant
and translation covariant even if the choice of coordinates for
the auxiliary signs is not.

For every sign choice, (3) gives a strictly positive canonical
operator $F'$ by the triangular factorization in signed pressure
(2). The same calculation holds with arbitrary real symmetric
positive $B'_m$ and skew $A'_{\rm can}$. For example expanding
the pairing factors in the coherent integral inserts annihilators
on the left and creators on the right, while orthogonal
diagonalization gives the determinant times exterior powers
in the middle. Expand each physical row into its two coherent
parts and move the barred variables last with their exterior
signs. For each resulting word apply the [source formula (8)](signed_pressure_dec12_inputs/source_transfer_theorem.md).
The half conjugations there obey the [canonical metric (3)–(5)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
with $M=(B'_m)^{-1}$. In particular each linear operator has
norm at most $\|M\|^{1/2}$ times its row norm by the canonical
anticommutator. Telescoping the halves and summing the $2^p$
terms gives the second line of (1) with $F'$ in place of
$\widetilde F$. For vectors $\xi,\zeta$ the absolute matrix
element of $F'[\mathcal O]$ is therefore at most the stated
constant times $\|F'^{1/2}\xi\|\|F'^{1/2}\zeta\|$. Average and
use Cauchy–Schwarz. This proves strict positivity and (1) for
the mixture. No product of separately mapped coincident sources
has been used.

In the spatial Hilbert space enlarged by $L^2(dY)$ let
$$
  (W f)(U,Y)=v(U)^{1/2}w(U,Y)^{1/2}\widetilde F(Y)^{1/2} f(U).
$$
Then $W^\dagger W=B$, and insertion of the middle matrix in (1)
between $W^\dagger,W$ gives $vF[\mathcal O]$ including its contact.
The positive scalar square roots extend holomorphically by halving
the exponents. At real links replace each $U_e$ by
$e^{\mathrm i u_e X_e}U_e$ with $X_e$ traceless anti-Hermitian
of fundamental norm one and real $|u_e|\le1$. The directions
may depend on **all original links**. Writing $U'$ for the
result, one has
$$
 \boxed{\displaystyle
 \left|\log\frac{|v(U')w(U',Y)|}{v(U)w(U,Y)}\right|
                       \le C_J\beta\sum_{e\ {\rm bonds}}u_e^2 .}    \tag{5}
$$
For a face or kernel write $f(z)$ for the half trace obtained
by replacing the links by $e^{z u_e X_e}U_e$ at fixed directions,
using inverses on backward links. Then $f(t)$ is real for real
$t$, hence $f'(0)$ is real. It is the **imaginary** argument
$z=\mathrm i t$ that occurs in (5). For either coefficient
$\alpha=\beta,r$,
$$
 \left.\frac{d}{dt}\log|\exp(\alpha f(\mathrm i t))|
                     \right|_{t=0}
              =\alpha\operatorname{Re}(\mathrm i f'(0))=0 .
$$
For example $X=\mathrm i\sigma_3$ and $H=e^{\mathrm i\theta\sigma_3}$
give
$\operatorname{tr}_{\mathbf2}(e^{\mathrm i t u X}H)/2=
\cosh(tu)\cos\theta-\mathrm i\sinh(tu)\sin\theta$.
The [first review](wilson_thermal_lift_first_review_dec20.md)
instead took $X=\sigma_3$, Hermitian, and the logarithm of the
modulus of a trace in place of its exponential. Real rotations
can indeed have a linear cost.
On a face the second derivative is bounded by
$4e^4\sum_{e\in f}u_e^2$ by the product rule, using inverses on
backward links. For a single auxiliary kernel the bound is
$e u_e^2$ before multiplying by $r$. Each bond meets four
spatial faces. Integration gives (5). The Fock factor at $Y$
is unchanged. There is no term linear in the displacement or
in the number of unshifted sites.

This is a spatial representation at the original cutoff. A product
of positive Fock matrices in temporal order with the gauge
rotations still has the original trace. No pointwise sign of the
spacetime Pfaffian follows.

[Exact checks](check_wilson_thermal_lift_dec20.py) test the exterior
signs, sign averages, inversion, real and imaginary derivatives, positive shifts and contacts.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
