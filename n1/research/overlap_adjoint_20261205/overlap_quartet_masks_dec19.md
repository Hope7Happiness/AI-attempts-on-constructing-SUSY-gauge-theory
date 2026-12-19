# Real two-link opening including stationary extended profiles

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the exact isolated neutral quartet (1), measure $\nu$ in (2),
weights $w_e,h_e$ and three scaled axes of
[the link divergence calculation](overlap_quartet_divergence_dec19.md)
at **990e6f3337b4de86e4544e2074db99acc165de4f**.
All estimates hold on any fixed such window, also with fixed relaxed
constants. We keep the complete thermal half overlap. Write $J=(1+G^2)^{-1/2}$.
We call a positive link regular here if
$$
 V h_e\le A,\qquad
 N^2\operatorname{Tr}(w_e J^2)\le A,\qquad
 \text{every face incident to }e\text{ belongs to }K                 \tag{1}
$$
for a fixed $A<\infty$ and a compact subset $K$ of the positive
collar. We can use different fixed constants for different tests.
All other links retain the original gauge law. The exponential in
$w_e$ is chosen with fixed sufficiently small exponent throughout.

## 1. Two classes in original vacuum units

Use either of the following tests, with $\delta>0$ fixed. A larger
finite list of fixed shapes is allowed by taking a union.

1. At least $\delta V$ regular links have
   $V(\sum_{i\ {\rm axes\ of}\ e}\|A_i\|_{\rm HS}^2)^{1/2}\ge\delta$,
   using $A_i=PG_iP$ with the **scaled** derivative of $G$.
2. At least $\delta V$ translates of a fixed pair of distinct
   positive links $e,f$ are regular at both links and satisfy
   $V(\sum_{i,j\ {\rm axes\ of}\ e,f}\|S_{ij}\|_{\rm HS}^2)^{1/2}
   \ge\delta$. Here $S_{ij}$ is the mixed derivative of the
   fixed-$P$ Schur complement of $D$ in **raw** left angles at the
   two links. With $D_h^{-1}$ the inverse on $1-P$ extended by zero,
   and subscripts on $D$ denoting raw derivatives,
   $$
   S_{ij}=P(D_{ij}-D_iD_h^{-1}D_j-D_jD_h^{-1}D_i)P .                    \tag{2}
   $$
   Indeed $P$ reduces $D$. There is no lower bound on any first
   derivative in this test.

Write $\mathcal E_1,\mathcal E_2$ for the respective events inside
the fixed window. Then
$$
 \boxed{\quad \nu(\mathcal E_1)\le C N^2\beta,\qquad
                \nu(\mathcal E_2)\le C N^6\beta^4 .\quad}              \tag{3}
$$
For the first use the count after (5) in the link calculation,
since $d_e\le(A+\beta)/N^2$. For the second, on
$\sigma_1\ge1/V$ use $d\nu=p_0\,d\mu_\beta/(4N^2\sigma_1^2 Z_0)$,
at cost $V^2/(4N^2)$. We now prove the other part, including
$\sigma_1=0$.

## 2. One reference on each real fiber

Fix the translate of the two links and every exterior link. Take
any qualifying reference on this fiber with $\sigma_1<1/V$. Use
six raw left coordinates $z$ there, three at each link, and put
$B=(w_e+w_f)^{1/2}$. By the Wilson contour in the divergence
calculation and the two-ended resolvent identity, for complex
coordinates in a fixed small polydisc
$$
 E=D(z)-D(0)=B H(z) B,\qquad \|H(z)\|\le C\max_{i\ {\rm raw\ axes}}|z_i| .               \tag{4}
$$
The reversed hop uses the analytic inverse. The small complex
perturbation preserves the Wilson contour and the exponentially
weighted resolvent bounds by the same Neumann argument. Since the
hard slots have $2N\sigma\ge g$, one has
$|D_h^{-1}|\le C N J$ by scalar comparison. Thus at the reference
$$
 \|PB\|_{\rm HS}\le C/\sqrt V,\qquad
 \|D_h^{-1}B\|_{\rm HS}+\|B D_h^{-1}\|_{\rm HS}\le C .
$$
The second side uses normality. The hard compression of $D(z)$
is invertible on the polydisc after reducing its fixed radius.
Its determinant magnitude to power one half on the real slice
lies between $e^{-C|z|}p_{\rm hard}(0)$ and
$e^{C|z|}p_{\rm hard}(0)$ by
$\|D_h^{-1}E\|_1\le C|z|$ and the log series. The Schur matrix $S$
has norm at most $C/V$ there and throughout the complex polydisc
by (4) and its two outer $PB$ factors.

For real $z$ let $X$ be the hard-corrected graph map from $P$
with $PX=1$ on the low space and $D(z)X=PS$. Compressing
$D+D^*=2D^*D$ gives $S+S^*=2S^*S$. Chirality Hermiticity and the
quaternionic real structure pass through elimination. Hence
$Y=S(1-S)^{-1}$ is skew adjoint, chiral odd, and has one
quaternionic entry $y$ with opposite block $-y^*$.
In particular $|\det S|^{1/2}=|y|^2/(1+|y|^2)$.
See also the [real Haar opening](higher_order_real_fiber_opening.md).
The analytic bound on $V(Y-S)$ is $C/V$ on the polydisc.
Cauchy's formula and (2) therefore give a mixed quadratic
coefficient of some entry of $VY$ bounded below in modulus by a
positive constant. The dimensions are fixed and the singular
value equality makes the modulus of every such entry at most
$V|y|$ on real coordinates.

Take $h=1/\beta$. On the cube $z=h t$, $|t|_\infty\le1$, the
coefficient of $t_i t_j$ has modulus at least $c h^2$ in that
entry of $VY$. In uniform cube probability $t_i t_j$ is orthogonal
to every other monomial of total degree at most two and its squared
norm is $1/9$. Cauchy's estimate bounds the remaining Taylor tail
by $C h^3$ uniformly. Thus the cube mean of $|y|^2$ is at least
$c h^4/V^2$. On this cube the Haar Jacobian is bounded above and
below in raw coordinates. Every touching collar has a fixed positive
margin, and the change of the gauge logarithm is bounded by
$C(1+\beta)h$. All other plaquettes are unchanged. If $w$ is
the gauge density relative to product Haar, this gives
$$
 \int_{\text{cube at reference}}p_0 w\,dU_e\,dU_f
     \ge c\,w(0)p_{\rm hard}(0)\,h^{6+4}/V^2 .                         \tag{5}
$$
The massless vacuum appears after integration on the real fiber.

On a fixed enlargement of this cube the moving $p_{\rm hard}$,
where the event is tested, is at most $C p_{\rm hard}(0)$.
To see this, in the Schur block factorization both triangular
off-diagonal parts have trace norm at most $C |z|/\sqrt V$ by
(4), the hard inverse bounds and rank four. Hence the norm on
every exterior power of either factor is at most $e^{C|z|}$,
using the product of $1+$ the singular values of its perturbation.
The inverse norm of the hard compression is at most $C N$ by
the preconditioned Neumann series. The four Schur singular values
are at most $C/V$ and eventually smaller than all hard ones.
The $(12V-4)$-th exterior norm of the diagonal factor is precisely
the hard-compression determinant magnitude. Taking square roots
proves the assertion. The gauge comparison on the enlargement
still costs a fixed factor.

Use a maximal $C_1 h$-separated set of qualifying references in the
two-link fiber with its product group distance, choosing $C_1$ so
that the inner cubes in (5) are disjoint. Compactness bounds its
cardinality and the fixed enlargements cover all qualifying points.
Their total integral of $p_{\rm hard}w/(4N^2)$ is at most
$C V^2/(N^2 h^4)$ times the original vacuum integral on this fiber,
by (5) and the upper bound times the cube volume $C h^6$. This
inequality of measurable fiber integrals needs no measurable
selection. Integrate over the exteriors, sum over $V$ translates
and divide by $\delta V$. This gives the second part of (3).

## 3. A sufficient condition without derivatives

In the neutral window suppose the total fundamental plaquette
deficit is at most $C_E V/\beta$, and
$$
 \operatorname{Tr}J^2\le C_0 N^2,\qquad
 \#\{x:V|u(x)|\,|w(x)|\ge\epsilon\}\ge\epsilon V .                   \tag{6}
$$
Here $u,w$ are unit vectors of the two low chiral lines, with
site spin-color norms. Their partners have the same site norms.
In this paragraph $w$ denotes that vector. Then, for sufficiently
large fixed $A$, some compact $K$ containing a neighborhood of
identity and some fixed pair and $\delta>0$, these fields satisfy
the second test. This implication uses no global supremum on
the low profiles or on the hard columns.

In fact $\operatorname{Tr}|D_h^{-1}|^2\le C N^2\operatorname{Tr}J^2
\le C V$. Also the separated window itself gives
$$
 \|Q_b D_h^{-1} Q_b^*\|\le \|D_h^{-1}\|
             =1/\sigma_5\le 2N/g
$$
by the original coisometry. We use only the local-limit argument
from the next citation. Its sublevel result, terminal block
determinant and 72-link chart do not enter (3). The six raw
coordinates above cost $h^6/h^{6+4}=\beta^4$.
Use the [pointed limit with average column and profile
bounds](neutral_ultrasmall_quartet_source.md) at the sites in (6).
For clarity, the weight $(1+\mathrm{dist}(x,y))^{-6}$ has bounded
sum. The mean over centers of its convolution with
$V(|u|^2+|w|^2)+\|D_h^{-1}P_y\|_{\rm HS}^2$ is bounded, where
$P_y$ is the full site projection. Discard fewer than
$\epsilon V/4$ centers by a fixed large threshold. Discard also
centers within $\lfloor\beta^{1/16}\rfloor$ of plaquettes of chord
above $\beta^{-1/8}$, at cost $C V\beta^{-1/2}$. The rooted frames
on the remaining boxes tend locally to flat frames, with the
seam moved away. The two $\sqrt V$-rescaled vectors and the hard
columns have uniform polynomial envelopes at every offset.

The quoted argument needs only $\sigma_1\to0$ in this local limit.
Indeed the residual of a rescaled vector is bounded at fixed offset
by $C_x\sigma_1$ since $P$ reduces $D$ and bounds every unit low
vector there. The limiting free solutions have Fourier support at
zero and hence are polynomials. Fatou's bound with the power six
excludes every positive polynomial degree in four dimensions.
Their product of constant norms is at least $\epsilon$. Hard
columns at fixed source offsets have weak square-summable limits
solving the free inverse equation since the local $P$ entries
tend to zero. The free inverse column is unique by its Fourier
symbol. Thus the [two separated link calculation](rough_quartet_two_link_opening.md)
applies directly to (2). In its metric the leading Clifford and
color insertion has coefficient $-1/(2\pi^2 R^3)$ at separation
$R$ along a third axis, with error at most $C R^{-4}|u||w|$
for the limiting constants. Some common color direction has
insertion norm at least $2|u||w|/(5\sqrt{15})$. Fix $R$ large
before taking the local limit. The finite change from half Pauli
matrices to Pauli matrices multiplies both raw derivatives by two.
The exponential Wilson tails against the polynomial bounds pass
the mixed derivatives to that limit. A sequence violating the
uniform lower test would admit exactly this subsequence, a
contradiction. At the two fixed offsets the same polynomial bounds
give (1) since $J$ on the hard space is bounded by
$|D_h^{-1}|/(2N)$ and the low contribution to $N^2\operatorname{Tr}
(w_e J^2)$ is at most $C N^2/V$. This proves the assertion.

The price in (3) is for the hard measure. The complete source
still requires an estimate of the physical rows on these sets
and control of their complement, including protected index sectors.

Signed by OpenAI Codex GPT-6 /root.
