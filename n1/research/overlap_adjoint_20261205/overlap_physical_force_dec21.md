# The physical breaking paired with a chiral clover current

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap E07 and current contacts.
Operator Li Botao. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **dfc756a0486892f97da2446a001cd213e541db0a**.

## 1. The two force terms on the full measure

Use [the positive-exponent Ward calculation (1)–(4), (11)–(20)](ward20_current_and_defect.md)
at **e15e7ad13ed0742d07ce68b7cd1c07cabbcfda36**. Work at zero mass
and zero external center background on the thermal sequence of
[the signed estimate (1)–(6)](overlap_signed_force_dec21.md)
at **bd722f923d6aee7a2cf2ba062edcc17ca00089ca**. Use $a=1/N$ on
the unit torus, $V=N^4$, $g^2=4/\beta$ and the original vacuum
$p_0\,d\mu_\beta/Z_0$, denoted by $\langle\cdot\rangle_0$.
Brackets on fermion words include ordered Berezin integration
with this denominator. Take the physical fields
$B/(g a^{9/2})$ and $S_\nu/(g a^{7/2})$, $B$ as in (17) there.
The chirality sign is $s=\pm1$, $P_s=(1+s\,{\rm chir})/2$.
For a smooth spinor test $\xi=P_s\xi$ on two physical positions
take periodic spatial and antiperiodic temporal continuation in
**each** position. Put $u(Y)=\xi(Y,Y)$, which is periodic.
For one common gauge spectator $|h|\le1$ the physical row is
$$
 \frac1{g^2}\sum_{\substack{x,y\\{\rm sites}}}
 \xi(ax,ay)^T C\left\langle B(x)[hP_s S_\nu(y)]^T\right\rangle .     \tag{1}
$$
Indeed $a^8 a^{-9/2}a^{-7/2}=1$. No division by $V$ occurs.

Write $A^i=\gamma(F^i(y))$ for the clover in the orthonormal
$T_i=-\mathrm i\sigma_i/2$ color frame. Let $\mathcal X_{\kappa i}$
be the endpoint derivative at $y$ of [the first ghost (2)](chiral_supercurrent_first_ghost.md)
at **2ba6413d6670d95c817bb445a85a68097e727f64**. It acts on a scalar
as $X_{(y,\kappa),i}+R^j{}_{i} X_{(y-\hat\kappa,\kappa),j}$ with
$R=\operatorname{Ad}U_{y-\hat\kappa,\kappa}$. The contribution
of the collar alone in (1) is
$$
 -\frac1{2Z_0}\sum_{\substack{y,\kappa\\{\rm sites,\ axes}}}
 \int h\,[P_s A^i\gamma_\nu\gamma_\kappa u(ay)]^T
       p_0\,\mathcal X_{\kappa i}\log\prod_f w(U_f)\,d\mu_\beta .      \tag{2}
$$
The log stands for the smooth weighted derivative. The contribution
of the **entire cubic term** is (2) with
$p_0\,\mathcal X_{\kappa i}\log\prod_f w(U_f)$ replaced by
$\mathcal X_{\kappa i}p_0$.

Fix the two external rows before differentiating.
For the positive Gaussian the ordered same-input-chirality pair
is $-p_0P_{-s}C^{-1}P_{-s}^T$ times the site identity and inverse
color metric, by [the chiral contact (1)–(2)](chiral_supercurrent_contact.md).
The two rows use that input chirality. Here the index input
is the later [all-component theorem, Claim](nonabelian_center_index.md)
at **16b339afb085c1c1a8dfa6ca6f02ec49f55d221f**, also used in
[the one-ghost selection after (2)](one_susy_ghost_chiral_index_selection.md).
All six center periods vanish. Thus the fine index belongs to
$4\mathbb Z$ at every point of the closed support.
By [the real structure and mass parity §§1,3](spectral_mass.md)
at **44696809e864b0a0e87b725fe95a4626e1fed480**,
$$
 \dim\ker D=\operatorname{index}(D)
                  +2\dim(\ker D)_{\rm chir=-1}\in4\mathbb Z .
$$
The negative chiral dimension is even. This excludes the potential
two-slot case left open by the earlier Ward calculation. In the
open Wilson-kernel gap the integer index is locally constant by
continuity of the spectral sign. Taking a neighborhood of each
support point preserves its divisibility, while the real structure
holds on all these real gauge fields. Hence a singular kernel has
at least four slots throughout this neighborhood, and both the
two-row coefficient and the vacuum vanish there at every singular
point. On the invertible locus the centered inverse exchanges
chiralities by the overlap identity. Together these prove the
undivided two-row equality on an open set before differentiation.
Moving the charge
form across the second row gives
$$
 -\xi^T C\gamma_\kappa C^{-1}(P_s A^i\gamma_\nu)^T
       =(P_s A^i\gamma_\nu\gamma_\kappa\xi)^T .
$$
The site identity sets $x=y$. Differentiating the positive
exponential inserts $+\lambda^TC(XD)\lambda/2$. This even factor
passes the first gluino with sign $+1$. Hence the coefficient
$-g^2/4$ in (17) gives the same $-1/2$ in (2) after (1).
This includes the four-row coefficient on singular strata.
No clover or spectator derivative belongs to this cubic term.

For $h=1$ **each term vanishes separately**, for every test in
(1), at every cutoff. The same holds for bounded Borel $h$
invariant under all site inversions. More generally one inversion
$y\mapsto z-y$ suffices when $h$ is invariant under it and
$u(ay)=u(a(z-y))$. The integer vector $z$ allows a half-integer
center. This includes a single normalized elementary plaquette
trace at its own center and constant $u$.

Indeed pull back $U_{y,\kappa}\mapsto U_{z-y-\hat\kappa,\kappa}^{-1}$.
On the cover $\lambda_y\mapsto{\rm chir}\,\lambda_{z-y}$ preserves
antiperiodicity. Its site permutation, seam signs on twelve
variables and spin determinant all have determinant one.
Forward and backward Wilson hops exchange, chirality reverses
each gamma, and spectral calculus intertwines the half overlap.
This is the [spin lift of the mass-pair calculation](mixed_ghost_mass_pair_inversion.md).
Thus $p_0$, the gauge product and Haar measure are invariant.
Reversing all steps permutes the four leaves of a fixed oriented
plane. Differentiating $U^{-1}$ on $U\mapsto e^{tT_i}U$ gives
$-U^{-1}T_i$, while differentiating on $U\mapsto U e^{tT_i}$
gives $-T_iU^{-1}$. The two endpoint derivatives therefore
interchange with a minus sign. Both integrands change sign
after reindexing. For $h=1$ use $z=2y$ separately at each $y$.

For smooth $h$ let $L$ be the sum over links of
$\langle|X_e h|^2\rangle_0^{1/2}$. For the sum of (2) and the
cubic term divided temporarily by $V$, the norm is at most
$$
 C\|u\|_\infty
       \left((1+\log\beta)^{33/2}\beta^{-3/4}
                    +e^{-V(1+\log\beta)^{33}\beta^{-3/2}}+gL/V\right).
                                                                    \tag{3}
$$
Apply the signed estimate to $I=hp_0$, $Z=Z_0$.
Its absolute mass is at most one and its second moment is bounded
by the vacuum one. Forward and transported backward clovers
form local test arrays with bounded row and column counts
in their derivative matrices. The squared test norms sum to at
most $C\|u\|_\infty^2\sum_{f\ {\rm faces}} E_f$, since
$E_f=1-\operatorname{Tr}U_f/2$ bounds the squared chord up to
a fixed factor. Thus $\sigma=0$ in that estimate. Subtract the
extra $p_0X_e h$ by Cauchy–Schwarz. Here and below
$$
 \sup_f\langle E_f\rangle_0\le C/\beta,\qquad
 \sup_y\left\langle\sum_{\substack{i=1,2,3\\{\rm color\ metric}}}
                    \|A^i\|^2\right\rangle_0\le Cg^2 .
$$
The energy and exception bounds of the signed proof give the
first after translations within each plane and $0\le E_f\le2$.
Each plane sum is bounded by the full positive sum.
The clover chord bound gives the second and hence the $gL/V$ term.

## 2. All contacts of the physical row

Let $K_{\mu\nu}^s$ be the local matrix in
[the chiral contact (1)](chiral_supercurrent_contact.md).
Write $\partial_{1,\mu}$ for a derivative in the first physical
position and $\partial_\rho$ for a derivative of $u$.
For $\rho<\sigma$ let $U_f$ be the positive plaquette at lower
corner $z$ in that plane and $Y_f=a(z+(\hat\rho+\hat\sigma)/2)$
its center.

For smooth $h$ the difference of (1) from the sum of the following
three rows has norm at most $C a\|\xi\|_{C^5}$. This norm on the
test includes all partials through order five. The constants are
uniform in $h$ and in the thermal sequence.
$$
 \frac12\sum_{\substack{y,\kappa\\{\rm sites,\ axes}}}
    \left\langle(\mathcal X_{\kappa i}h)
         [P_s A^i\gamma_\nu\gamma_\kappa u(ay)]^T\right\rangle_0 ,
                                                                    \tag{4}
$$
$$
\begin{aligned}
 &\frac3{16}\sum_{\substack{f=(z,\rho,\sigma),\,\rho<\sigma\\
                              {\rm positive\ faces}}}
   \langle h(\operatorname{Tr}U_f-2)\rangle_0
   \left[P_s\gamma^{\rho\sigma}\gamma_\nu
    \left\{-\gamma_\rho
       \left(2a\partial_\sigma+\frac{a^3}{12}\partial_\sigma^3
                   +\frac{a^3}{4}\partial_\rho^2\partial_\sigma\right)
    \right.\right.\\
 &\hspace{42mm}\left.\left.
       +\gamma_\sigma
       \left(2a\partial_\rho+\frac{a^3}{12}\partial_\rho^3
                   +\frac{a^3}{4}\partial_\sigma^2\partial_\rho\right)
    \right\}u(Y_f)\right]^T ,                                      \tag{5}
\end{aligned}
$$
$$
 \frac1{g^2}\sum_{\substack{y,\mu\\{\rm sites,\ axes}}}
    \left[\left(a\partial_{1,\mu}+\frac{a^3}{6}\partial_{1,\mu}^3\right)
                      \xi(ay,ay)\right]^T C
                         \langle h K_{\mu\nu}^s(y)\rangle_0 .         \tag{6}
$$
The derivatives in (6) act before restriction to the diagonal.
Row (4) has norm at most $CgL\|u\|_\infty$. In particular removing
only (5) and (6) leaves an error bounded by
$C(a\|\xi\|_{C^5}+gL\|u\|_\infty)$. For constant $u$ and first
and third pure first-position derivatives zero at the diagonal,
the same bound holds for the **unmodified** physical row (1).
It tends to zero if $gL\to0$ for bounded tests in $C^5$.
This includes bounded smooth functions with bounded first
derivatives of a fixed number of links and their convex averages.
For example $\xi(X,Y)=\cos(\pi(X_4-Y_4))\zeta$ with $P_s\zeta=\zeta$
keeps a nonzero diagonal for $\zeta\ne0$ and the thermal signs.

Insert the $y$-dependent spinor into
[the first ghost (2), (5)](chiral_supercurrent_first_ghost.md)
and sum over $y$ with $1/g^2$. The variation of the explicit
gluino is zero by chirality. The derivative on $h$ is precisely
(4). The derivative on $A^i$ gives $3\epsilon\operatorname{Tr}U_f/8$
per endpoint in the corresponding plane, by
$\sum_{i\ {\rm color\ metric}}T_i^2=-3\mathbf1/4$.
For the four bases $z,z+\hat\rho,z+\hat\rho+\hat\sigma,z+\hat\sigma$
of this same face the signs are respectively
$(+,+,-,-)$ on $\rho$ and $(-,+,+,-)$ on $\sigma$.
The constant trace 2 drops out exactly on summing $z$ by periodicity.
The first signed difference is the value of $u$ on the two
lower corners minus that on the two upper corners. Taylor expansion
at $Y_f$ gives
$$
 -2a\partial_\sigma u-\frac{a^3}{12}\partial_\sigma^3u
    -\frac{a^3}{4}\partial_\rho^2\partial_\sigma u
    +O(a^5\|u\|_{C^5}).
$$
On the other axis exchange $\rho,\sigma$ and negate. Even powers
cancel in opposite pairs. This proves (5) with error at most
$CVa^5g^2\|u\|_{C^5}$. For constant $u$ this entire
derivative term vanishes on the links before any integration.
The central difference on the current contact is
$[\,\xi(ay+a\hat\mu,ay)-\xi(ay-a\hat\mu,ay)\,]/2$.
Its odd Taylor terms give (6), with error bounded by
$CVa^5\|\xi\|_{C^5}$ using $\sup_y\langle\|K^s_{\mu\nu}(y)\|\rangle_0
\le Cg^2$. The lift across time keeps these Taylor formulas valid
at both ends. This proves the error since $Va^5=a$.

For bounded Borel $h$ one can retain the full weak variation
[first ghost (3)](chiral_supercurrent_first_ghost.md) in place
of (4) and the exact clover derivative together. The $O(a)$
current error is unchanged. The bound on (4) uses the displayed
derivative cost.

## 3. The surviving coefficient

Take $\beta=3\log N/\pi^2$ and the integral $I$ of
[the chiral contact (3)–(4)](chiral_supercurrent_contact.md).
For $\nu=4$ and $\xi(X,Y)=e^{\mathrm i\pi(X_4-Y_4)}\zeta$, the
first-position central difference is exactly
$\mathrm i\sin(\pi a)\zeta$ on the diagonal. At $h=1$ the row
(1) is therefore
$$
 \frac{\mathrm i V\sin(\pi a)}{g^2}\,
       \zeta^T C\langle K^s_{44}(0)\rangle_0,\qquad
 \lim_{N\to\infty}a^3\,\text{row (1)}
                    =18\,\mathrm i\pi I\,\zeta^T .
$$
Here $\beta\langle K_{44}^s\rangle_0 C\to72 I P_s$ and
$1/14\le I\le1/4$. For common smooth $|h|\le1$ with $a^3gL\to0$,
subtracting $18\,\mathrm i\pi I\,\langle h\rangle_0\zeta^T$ from
$a^3$ times (1) gives a limit zero by the mean absolute site
estimate of that same contact proof and (4). The opposite chirality,
general low modes and the full renormalization problem remain open.

[Finite calculation](check_overlap_physical_force_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
