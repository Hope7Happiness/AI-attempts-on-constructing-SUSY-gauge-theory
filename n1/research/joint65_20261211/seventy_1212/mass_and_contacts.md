# The mass slot in the common source dictionary

Issue #305, input 96521ccab2fe4edeb7b144998da93f2a101f5bf7.
Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
This specifies the positive-mass case of [compatibility](compatibility.md).
In [joint §3](joint.md) overlap is always massless.
For $m\ge0$ the overlap **generator** still uses the undeformed
$D$, and the matrix in the **quadratic form** is $D_m=m+(1-m)D$.
With $A=i\alpha\,\mathrm{chir}(1-D)$ and constant $\alpha$,
$$
\begin{aligned}
 A^T C D_m+C D_m A
 &=i\alpha C\big[(1-D)\mathrm{chir}\,D_m+
                    D_m\,\mathrm{chir}(1-D)\big]\\
 &=i\alpha C\big[
 m(2\mathrm{chir}-D\,\mathrm{chir}-\mathrm{chir}\,D)
 +(1-m)(\mathrm{chir}\,D+D\,\mathrm{chir}
                   -2D\,\mathrm{chir}\,D)\big]\\
 &=2i\alpha m C(1-D)\mathrm{chir}(1-D).
\end{aligned}
$$
Indeed
$2(1-D)\mathrm{chir}(1-D)
=2\mathrm{chir}-2D\,\mathrm{chir}-2\mathrm{chir}\,D+2D\,\mathrm{chir}\,D
=2\mathrm{chir}-D\,\mathrm{chir}-\mathrm{chir}\,D$ by the sign square.
For a varying profile the ordered left side must be used.
The Jacobian derivative stays $-\operatorname{Tr}A$ in both cases.
This is the [original axial law §4](../../overlap_adjoint_20261205/uv20_exact_blocking.md)
under the change-of-variables convention. No extra trace from a
second determinant occurs. Exact blocking commutes with differentiating
this entire insertion as proved in the dictionary.

There is a version of the norm estimate without the small-denominator
test. Take $0\le m\le1$ and use $M_m(U)$, $z_m$ and $E_{k,m}$ as in
[comparison §3](comparison.md) with the deformed matrix throughout.
Write $Z_m/Z_1$ for the relative vacuum factor with $Z_1$ the pure
gauge integral. At any $\beta>0$ it is strictly positive, proven by
the original thermal anchor. For any polynomial satisfying (1) of
that comparison and its tree frame coefficient vector $P$, the exact
difference of the pairings equals
$$
 \frac{Z_1}{Z_m}\mathbb E_g\!\left[
  P\cdot\left(M_m(U)-M_m(1)
       +\left(1-\frac{Z_m}{Z_1z_m}\right) M_m(1)\right)\right].
$$
Here $z_m>0$ by the thermal free spectrum. Thus in (2) and (3) one may
use $Z_m/Z_1$ in place of $z-E_0$, by the same norm inequalities
and [the massive thermal sign](positive/README.md). This estimate
is an identity-based upper bound for the actual difference for
every such coupling. Its cost can be large. The massless simultaneous
window uses the more explicit bound in comparison §3. No falloff
is inferred on a logarithmic physical trajectory.

## Actual E03 and E05 subtractions on the same massless window

Use [E03.1](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/cf725256ec10b54dd856de1b31521df7cfd25844/n1/research/openai_november_reproduction_20261201/overlap/E03_EXACT_VACUUM_CONTACT.md)
and the [first-lift formulas (1)–(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9aff3d193b84ed43b391d880cbf8002a843569e1/n1/research/openai_november_reproduction_20261201/overlap/E05_FIRST_LIFT_CURRENT_LOCAL_SUBTRACTION.md)
with the [left-tag order and thermal signs](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/36869335b88483138338c0d01c9f582b265069a5/n1/research/openai_november_reproduction_20261201/overlap/E05_PHYSICAL_AP_FULL_LEFT_TAG_ADDENDUM.md).
Their PR availability is unchanged. The structural proof in
[the dictionary](compatibility.md) does not need their bounds.
Here we additionally show why even the normalized high-pair error
can be controlled for $g_n<e^{-n}$, where simply multiplying the old
pointwise estimate by $g_n^{-2}$ would not work. Borel link functions
are spectators. Link differentiation, if performed, is for differentiable
coefficients with the required integrable derivative. No derivative
of an arbitrary measurable test is used.

On the massless window the sum of the scaled clover second moments
at a site is bounded by an absolute constant, uniformly over $n,L$.
Indeed the limiting periodic curl covariance before engineering
rescaling is a projection followed by averages of norm at most one.
Its trace on the six planes and three colors at one site is at most
18. The independent constant term contributes $6/N^4$. The 18
coordinate comparisons cost at most $18 e^{-N^2}$. Hence, for
all sufficiently large $n$,
$$
 \left\langle E_F(x)/g_n^2\right\rangle_0\le19,\qquad
 \left\langle\sqrt{E_F(x)E_F(y)}/g_n^2\right\rangle_0\le19
$$
by Cauchy–Schwarz on the actual nonnegative gauge marginal.
Here $E_F(x)=\sum_{a,\rho<\sigma}(F^a_{\rho\sigma}(x))^2$.
With $G_x^a=\gamma(F^a(x))$ the scaled E03 contact is exactly
$-2\delta_{xy}\langle\sum_a(G_x^a/g_n)^2\rangle_0$.
The Clifford scalar term is $+2\delta_{xy}\langle E_F(x)/g_n^2\rangle_0$
times the identity. The oriented pseudoscalar term is kept in the
unintegrated insertion, and vanishes in the unmarked vacuum by axis
reflection as in E03. It may not be discarded with an arbitrary spectator.

For the E05 high pair use its notation for the two unscaled clover
rows $J_x,R_y$ and its gapped inverse $G$. Keep the high pair
$-J_xG_{xy} C^{-1}R_y^T$ and its complete retained complement.
With left tags the multiplying high factor is
$\exp(+\eta^T G C^{-1}\eta/2)$; moving one odd tag past a row
accounts for the opposite ordered covariance sign. This exact
factorization preserves every lower coefficient, including on a
physical kernel. Only the high two-current term carries the vacuum
Pfaffian factor used for the next estimate.

The row norms are bounded by $C\sqrt{E_F(x)}$ and
$C\sqrt{E_F(y)}$ by their finite Clifford sums. Before averaging keep
these bounds as factors, and use the uniform exponential bound
$C e^{-s d(x,y)}$ on $G_{xy}$ from the cited first lift.
The expected absolute kernel with both $g_n^{-1}$ factors is at most
$19 C e^{-s d(x,y)}$, with the fixed spin constants included in $C$.
Its degree-$j$ displacement sum is at most
$19 C'\sum_{r\ge0}(1+r)^{3+j}e^{-sr}$, uniformly for every fixed $j$.
For a bounded gauge spectator multiply the estimate by its sup norm.
For the Taylor coefficients keep the prescribed signs $\epsilon_{xy}$
from the thermal lift $x+r_{xy}=y+Nw$ and use
$$
 -\frac{a^{|\alpha|+1}}{\alpha!}
 \sum_y\epsilon_{xy}r_{xy}^\alpha
 (J_x/g_n) G_{xy} C^{-1}(R_y/g_n)^T,\qquad
 a=1/n,\quad |\alpha|\le4 .
$$
The Taylor remainder in the test costs $C a^5 |r_{xy}|^5$
times its fifth derivative seminorm. Thus at fixed physical side $L$
the integrated absolute remainder is bounded by $C_L V a^6=C_L L^4 a^2$
for bounded test seminorms, and the expected coefficient variation
is at most $C V a^{|\alpha|+1}$. The highest degree costs $C L^4 a$.
For the strict local approximation $G_{K,J}$ of E05 (6)–(7) use
the same uniform error $N^{-12}$ inside its range $\mathscr R$ and
the exponential bound outside. By the same two-row argument the
error in the expected variation at degree $|\alpha|$ is at most
$$
 C_\alpha V a^{|\alpha|+1}(1+\mathscr R)^{4+|\alpha|}
 \big(N^{-12}+e^{-s\mathscr R/2}\big).
$$
Take $K,J$ sufficiently large fixed multiples of $\log N$ rounded
up as in E05, giving $\mathscr R$ of order $(\log N)^2$. The error
is then bounded by $C_L a^2$ for each degree. The fourth-order
cell reproduction there costs $C a^5$ times the expected variation
with the corresponding smooth-test seminorms. This too is bounded
by $C_L a^2$.

Every retained and subtracted term is a full source coefficient in
the dictionary. The finite sums and bounded kernel matrices satisfy
the action-weighted comparison budget for fixed physical tests since
$\sqrt{E_F(x)}\le C\sqrt{S_W}$ pointwise. Apply reflection to the
original positive-half words. The separate nonlocal high and retained
terms need not each be positive-half insertions. The high-pair estimate
does not control the interacting low-pair limit or multi-current
collision renormalization.
