# The two-current identity for renormalized marks, and the bare pair of currents

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 26 December 2026 UTC.
Input main **262baa0898d80e85ebe41daffcd4daa0c3c03bd5**. Use
[the two-current identity](double_current_legendre_contacts_dec08.md), blob **b7e0a3ef6ad909ba5007fa9b676501a9a087f98a**,
[the source amputation](full_source_legendre_axial_dec07.md), blob **6bf054b919411cb4bde43e428df8ca2a752c26c7**,
[the products note](overlap_composite_products_dec25.md), blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[insertions §1](overlap_division_insertions_dec24.md), blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
[collision (3)–(6)](overlap_division_collision_dec24.md), blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[the joint list](overlap_antiperiodic_tags_dec25.md), blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**,
[joint (1)–(2)](overlap_division_joint_dec24.md), blob **a6eabf5dfdace4684494449f516d7c7c81bdc2af**,
[sewing (2)](overlap_mixed_sewing_dec25.md), blob **0d6a9488e23f5b1585c1c9d9ba3f6696eb0f895e**,
[raw (1)–(2)](overlap_mixed_raw_dec25.md), blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**,
[family §§1–3](overlap_mixed_family_dec25.md), blob **5f0685ba0bccbb970885783c60819db6a08d3579**, and
[the spin note §5](overlap_spin_currents_dec25.md), blob **ff99dc9d737bb2273a0f3797c23706b79753916d**.

The two-current identity of 8 December gives at each cutoff the complete contact of two marked
currents in the amputated functional of the blocked gluino: a connected pair, the exchange of an
inverse source Hessian, and the responses to gauge sources. Later notes define renormalized products
by local subtractions. This note relates the two as far as the present estimates allow. It does
**not** complete the comparison, and §5 lists what is missing.

* The identity holds with renormalized marks, and has the same form (Theorem 1). This is algebra.
* For bare currents born at the cutoff, without a block field, the renormalized product is the bare
  pair plus an explicit product of two clovers at one site, minus the counterterm of the products
  note, plus its scalar. For fixed renormalized vectors, and with functions of the auxiliary links and tags, the sum has a limit (Theorem 2).
* With a block field we prove a limit only for marks that are born at the level $t(N)$ of the family
  note. There the exchange tends to zero in every degree of the classical field (Theorem 3). The
  reason is simple. The covariance of the block field tends to that of its own independent noise. So
  this is no test of an interaction, and it says nothing on the exchange for the original current.

Spin is antiperiodic on all four axes and the bare mass is zero. The results are conditional on the
packets cited and on their November inputs. No grade is changed or proposed.

## 1. Marks

Fix a selected period $d$ and a width $u=3^j/32\le d/32$. At the cutoff $N$ let $b=u/a_N$, a power
of $3$ for large $N$, and let $\chi_b$ be the original block field with the mean
$b^{-1/2}Q_b\lambda$ and all its block noise. It has $12(d/u)^4$ components. Let $\eta$ be its
left odd sources.

The **gauge sources** are real bounded Borel functions $h_1,\dots,h_r$ of the measured links $W$
at fixed positive widths and of the auxiliary links and tags $A$ of the levels $0,\dots,s$, with
real parameters $g_i$, $|g_i|\le T$. The 8 December note calls them $t_i$.

A **mark** is a parameter $\tau_i$ of a label $i$ of the products note, with a profile in $C^5$.
It is odd for a current. For an even label it is an ordinary commuting parameter. We need only the
part that is linear in each $\tau_i$, and take all derivatives in even marks at $\tau_i=0$. An
**exponent** is an even polynomial $\mathcal E(\tau)$ in the marks,
$$
  \mathcal E(\tau)=\sum_{\varnothing\ne I}\tau^I\big(O_I-w_I\big),\qquad \tau^I=\prod_{i\in I}\tau_i\ \text{ in increasing order,}                \tag{1}
$$
where $O_I$ is a function of the links and an element of the Grassmann algebra of $\lambda$ with
the parity of $\tau^I$, and $w_I$ is a number. $O_I$ and $w_I$ do not depend on $\eta$ and $g$.
Let
$$
  Z(g,\eta;\tau)=\int\exp\big(g\cdot h+\eta^T\chi_b+\mathcal E(\tau)\big)                                          \tag{2}
$$
be the integral over the original measure with undivided minors, over the block noise and over the
auxiliary history, whose laws are probabilities. All pairings are kept. For
$\mathcal E=\sum\tau_iO_i$ this is the functional of 8 December. As there
$$
  W=\log\frac{Z(g,\eta;\tau)}{Z(g,0;\tau)},\qquad \varphi=\partial^L_\eta W,\qquad
  \Gamma=W-\eta^T\varphi,\qquad \mathcal K=\Gamma+\log Z(g,0;\tau) .                                                \tag{3}
$$
The linear part of $\eta\mapsto\varphi$ has an inverse of norm at most $2$ at $\tau=0$, by (9) of
the source amputation. That note uses thermal spin and gauge-invariant $h_i$. Its proof is
pointwise in the links and uses the circle identity and the noise only. So it holds for all
bounded $h_i$, and for the present spin by §5 of the spin note.

## 2. The identity

Write $\langle X\rangle$ for $\int Xe^{g\cdot h+\eta^T\chi_b}/\int e^{g\cdot h+\eta^T\chi_b}$.

**Theorem 1.** *For two odd marks, at $\tau=0$ and fixed $\varphi$,*
$$
\begin{aligned}
 \partial^L_{\tau_2}\partial^L_{\tau_1}\mathcal K\Big|_\varphi=\Big[&-\langle O_1O_2-O_{12}+w_{12}\rangle
      +\langle O_1\rangle\langle O_2\rangle\\
   &+\sum_{j,k}\big(\partial^L_{\eta_j}\langle O_1\rangle\big)\big[(\partial^L_\eta\varphi)^{-1}\big]_{jk}
      \big(\partial^L_{\eta_k}\langle O_2\rangle\big)\Big]_{\eta=\eta(g,\varphi)} .
\end{aligned}                                                                                    \tag{4}
$$
*This is (12) of the two-current identity with one more local term. Its rules (17)–(19) for
derivatives at fixed $\varphi$ hold with the exponent (1). The first line of (17) applies to $g$
and to even marks, the second to odd marks. These derivatives commute up to the signs of the odd
marks.*

*Proof.* The proof of (9)–(12) there uses only that the exponent is even, that $\eta$ occurs as
$\eta^T\chi_b$, and that the marks are parameters. At $\tau=0$ the derivative
$\partial^L_{\tau_2}\partial^L_{\tau_1}\exp\mathcal E$ is $-O_1O_2+O_{12}-w_{12}$, since
$\partial^L_{\tau_2}\partial^L_{\tau_1}\tau_1\tau_2=1$. The change of variables $\eta\to\varphi$
is one invertible map over the algebra of the marks, where the even ones are commuting parameters.
Pull the derivatives back through it, as there. $\square$

## 3. The original currents without a block field

Here the marks are born at the level $N$. For a current with vector $v$ and profile $f$ collision
(3) and insertions (1) give
$$
   O_i=\sum_xu_i(x)^T\lambda(x),\qquad u_i(x)\ \text{a linear function of the }\ a_N^{1/2}f_i(a_Nx)\,F_\rho(x)/g_{\rm bare} ,                        \tag{5}
$$
with coefficients in the spin indices from the invertible matrix of the depth $N$ and from $v$.
$F_\rho$ are the six clovers. For another choice of $v$, which depends on $N$, (5) is the smeared
original current $S_\nu=\gamma(F)\gamma_\nu\lambda$.

The products note uses **centered** fields. By insertions (2) the fine contact of a source
$\theta^T\lambda$ is $\frac12\theta^TC^{-1}\theta$, and it is removed at the same links. So the
centered form of a polynomial in $\lambda$ is the linear map with
$$
      \mathsf c\big(e^{\theta^T\lambda}\big)=e^{-\frac12\theta^TC^{-1}\theta}\,e^{\theta^T\lambda}\qquad(\theta\ \text{odd}).                                                   \tag{6}
$$

**Theorem 2.** *Let $O_{12}$ and $w_{12}$ be the bilinear and the scalar of collision (6) and of
the products note (11) for two currents. The renormalized product at the cutoff is*
$$
  \boxed{\ \mathsf T_N(12)=O_1O_2+\sum_xu_1(x)^TC^{-1}u_2(x)-O_{12}+w_{12}\ } .                                       \tag{7}
$$
*The second term is a quadratic form in the clovers at one site. So $\mathsf T_N(12)$ is obtained
from the functional (2) with the original pair by an exponent (1) with a field
$O'_{12}=O_{12}-\sum_xu_1^TC^{-1}u_2$. If the vectors $v$ are fixed and the $h_i$ are functions of
the auxiliary arguments $A$ only, $\langle\mathsf T_N(12)\rangle|_{\eta=0}$ converges on the
selected sequence. The limit is the same as for the birth at $t(N)$. The same holds for any number
of currents, bilinears and new labels, with
$\mathsf c(e^{\mathcal E_N(\tau)})=e^{\mathcal E'_N(\tau)}$. Here $\mathcal E_N$ is (11) of the
products note, and $\mathcal E_N'$ is of the form (1) modulo squares of even marks, with $O'_I$ of
finite range.*

*For $h_i$ that are invariant under the gauge transformations of all levels, and any two currents,
the exchange term in (4) is zero at $\varphi=0$, at each cutoff. So there
$\partial_{\tau_2}\partial_{\tau_1}\mathcal K=-\langle O_1O_2-O'_{12}+w_{12}\rangle$, which
converges if the vectors $v$ are fixed and the $h_i$ are functions of the auxiliary arguments
only.*

*Proof.* Put $\theta=\tau_1u_1+\tau_2u_2$ in (6). Since $C^{-1}$ is skew,
$\frac12\theta^TC^{-1}\theta=\tau_1\tau_2\sum_xu_1^TC^{-1}u_2$. The terms $O_{12}$ of collision
(6) are centered bilinears. For them the map $\mathsf c$ is the subtraction of the pairing of two
fields at one site. It is antisymmetric in the spin indices and contains a number and no field,
and it is the convention for the $X$ letters in insertions §1. So in (7) $O_{12}$ is the centered
bilinear. This gives (7) from the coefficient of $\tau_1\tau_2$. The convergence is Theorem 2 of
the products note, which is for the centered marks and the auxiliary arguments.

In general let $\Delta=-\frac12\sum C^{-1}_{ij}\partial_i\partial_j$ with left derivatives in
$\lambda$. Then $\mathsf c=e^\Delta$. The logarithm of $e^\Delta e^{\mathcal E_N}$ exists as a
formal power series in the marks. It is a sum over connected chains and closed cycles of pairings,
since a stencil has at most two slots. Only the terms without squares of even marks are needed. So
$O'_I$ is a sum of terms with at most $|I|$ stencils, where neighbors in a chain share a site. A
cycle is a function of the links. The stencil of $K$ in the products note joins two sites, so
$O'_I$ is not local at one site in general. The dimension of such a term can be larger than four.
The last paragraph is (13) of the two-current identity, for $\eta=0$ and $\varphi=0$. There
$\langle O_i\rangle=0$ by the parity of the gluino. $\square$

So at each cutoff, without block fields, the renormalized product is the original pair with an
explicit term with two clovers and the subtraction of the products note. This is a rewriting at
the cutoff and not a comparison of two limits that are defined independently. A word $Y$ with
gluino slots of an auxiliary level is not included. Family §1 allows marks born at $N$ only if
their pairings with $Y$ are removed too, and (2) keeps them. For such $Y$ the products with marks
born at $t(N)$ have the limit. By power counting the term with two clovers is of order $a_N^{-3}$.
The coefficients in $O_{12}$ and $w_{12}$ are given by recursions and not in closed form. For the
original currents $S_\nu$ the vector $v$ depends on $N$, and we state no limit. (7) is not the
local contact (3) of 8 December, which is a variation of one current.

## 4. Marks with a block field

Now let $t=t(N)=\lfloor(\log_L\log x_N)/8\rfloor$ be the level of birth in family §1. The marks
are functions of the links of level $t$ and of $B_t\lambda$. They are not functions of the
original current at the level $N$. We use the raw prescription (1) of the raw note. By (2) and §3
there, which treat marks together with elementary rows, the centered one has the same limits. Let
$$
   \varepsilon_N=x_N^{-1/100}+L^{-(t-1-s)/20}+a_N/u ,\qquad
  \mathsf z_N(g;\tau)=\int dH(W)\int\nu_{s,N}(dA;\tau)\,e^{g\cdot h(W,A)} .                                             \tag{8}
$$
$H$ is the Haar law of the measured links and $\nu_{s,N}(\cdot;\tau)$ is the law of sewing §1 of
the auxiliary arguments with the marks, divided by the original vacuum. It converges in variation,
by Theorem 2 of the products note. Call the limit of $\mathsf z_N$ $\mathsf z(g;\tau)$. Its
coefficients are the renormalized products of the marks with $e^{g\cdot h}$.

**Theorem 3.** *Every coefficient in $\eta$ or $\varphi$ and in $\tau$, with any number of
derivatives in $g$, satisfies, uniformly for $|g_i|\le T$,*
$$
\boxed{\ \begin{aligned}
  Z(g,\eta;\tau)/Z(0,0;0)&=e^{\frac14\eta^TC^{-1}\eta}\,\mathsf z_N(g;\tau)+O(\varepsilon_N),\\
  \Gamma(g,\varphi;\tau)&=\varphi^TC\varphi+O(\varepsilon_N),\qquad
  \log\frac{Z(g,0;\tau)}{Z(0,0;0)}\to\log\mathsf z(g;\tau) .
 \end{aligned}\ }                                                                                \tag{9}
$$
*The constants depend on $d,u,s,T$, the marks and the $h_i$. So the derivatives of $\Gamma$ in the
marks and in $g$ at fixed $\varphi$ are $O(\varepsilon_N)$ in every degree in $\varphi$. The
exchange in (4), and every term of a higher derivative with an inverse Hessian, is
$O(\varepsilon_N^2)$. If at least one derivative in a mark or in $g$ is taken, then at fixed
$\varphi$*
$$
  \partial\cdots\partial\,\mathcal K\longrightarrow\partial\cdots\partial\,\log\mathsf z(g;\tau) ,                                              \tag{10}
$$
*the connected renormalized products, with no dependence on $\varphi$.*

*Proof.* There are finitely many coefficients, and their number does not depend on $N$. They
belong to the joint list, with bounded factors $e^{g\cdot h}$. By sewing (2) the measure of each
coefficient on $(W,A)$ is the product of the measured factor and of $\nu_{s,N}$, up to
$C\varepsilon_N$ in variation. With new labels the factor of the marks is at most
$C_p(V_tL^{\kappa_pt})^p\le e^{CV_t}$ by the products note §4, which is the multiplier admitted in
the proofs of the raw and sewing notes. The rate in $t$ is that of Theorem 2 of the products note.
For this spin the joint list gives the transfer.

The measured factor for ordinary rows of one width is $\exp(\frac12\eta^TN\eta)$ by joint (2). For
different cells of one grid $N$ is zero. For equal cells it is $\frac12(1-1/b)C^{-1}$ in the units
of $\chi_b$, from $a(h-1)/2$ in the units of joint (1). It contains no link. The fine contact in
joint (2) adds $C^{-1}/b$. The sum is $s_bC^{-1}$ with $s_b=\frac12(1+1/b)$, as in (7) of the
source amputation. This proves the first line.

The body of $\mathsf z_N(g;0)$ is at least $e^{-T\sum\|h_i\|}$. So
$W=\frac14\eta^TC^{-1}\eta+O(\varepsilon_N)$, where $\mathsf z_N$ cancels with all its dependence
on $\tau$ and $g$. Then $\varphi=\frac12C^{-1}\eta+O(\varepsilon_N)$. The inverse of a polynomial
map in finitely many odd variables with invertible linear part is given by finitely many
operations on the coefficients. So $\eta=2C\varphi+O(\varepsilon_N)$, and
$\Gamma=\varphi^TC\varphi+O(\varepsilon_N)$ by $C^T=-C$.

A derivative of $\mathcal K$ at fixed $\varphi$ is the same derivative at fixed $\eta$, plus a sum
over trees, by (17) and (18) of the two-current identity. The edges are inverse Hessians, and the
vertices are derivatives of $W$ in $\eta$, in the marks and in $g$. A vertex without a mark and
without a derivative in $g$ has at least three edges, and a tree with an edge has at least two
vertices. The limit of $W$ is quadratic in $\eta$ and contains neither $\tau$ nor $g$. So every
vertex is $O(\varepsilon_N)$. $\square$

**What this means.** $\frac12C^{-1}$ in (9) is the limit of the noise $c_b=\frac12(1-1/b)$. The
part of the covariance that comes from the gluino, the average of $b^{-1}Q_bD^{-1}Q_b^\dagger$
over the links, tends to zero. So $\Gamma$ tends to the Legendre functional of independent
Gaussian noise. The exchange is small because the marks decouple from $\chi_b$, so that the rows
$\partial_\eta\langle O_i\rangle$ tend to zero. The noise keeps the inverse bounded. If the noise
is left out, the bound on the inverse is $b$, a power of $1/a_N$, and $\varepsilon_N$ is much too
large for any conclusion. The joint list says the same: elementary rows and measured links carry
contacts only. In particular the products of a mark with block fields and measured links
factorize, also where their supports meet. So the divergence of a conserved current has no local
term at such a row or link. This is a property of observables that decouple, and not a
transformation law of the gluino.

For $d\to\infty$ the marks, rows and functions are kept in a fixed cube. The coefficients of
$\mathsf z$ converge on one subsequence of periods, by Theorem 4 of the products note. The
constants in (9) depend on $d$. Block fields of several widths are not treated here.

## 5. What this gives and what it does not

For E13.2 this gives the algebra of 8 December for renormalized marks, the exact relation (7)
between the bare pair of currents and the renormalized product without block fields, with its
limit for fixed renormalized vectors and functions of the auxiliary arguments, and the vanishing
of the exchange for marks born at $t(N)$. The clause "The complete original current-current
contact and every extension must agree in the same prescription on their common physical domain,
including after any change of method" is **not** proved. The following is missing.

* A limit of the functional (2) with the block field $\chi_b$ and marks at the level $N$. There
  the slot of the current is paired with $\chi_b$ through the fine contact. This term is linear in
  $\eta$ and contains a covariant row of clovers over the block. We have no estimate for it.
* Gauge sources that depend on measured links, together with marks at the level $N$, also for
  $\eta=0$. So the gauge responses of the original currents are not compared. The same is true for
  raw words in auxiliary fields with such marks.
* The coefficients (14), (15) of 8 December for the original current $S_\nu(y)$. (9) concerns
  marks born at $t(N)$ only.
* The matrix between $S_\nu$ and the conserved combinations. It is not computed in the packets.
* The terms of the lattice Ward identity (6) of 8 December: its local contact (3) with the
  coefficient $+4$ and the fermionic term, and its defect $B$. They are not matched with the
  renormalized contact (16) of [the note on coinciding points](overlap_coinciding_ward_dec25.md),
  blob **f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74**.
* An amputated functional in which the exchange has a limit that is not zero.

The products here are in the scheme of the products note. The minimal scheme of the note on
coinciding points and the standard scheme of [the note on the
contacts](overlap_current_contacts_dec26.md), blob **45912f1080e1fef6680f00a638a5fa509117777d**,
differ from it by finite changes. For the minimal scheme these are limits on a further subsequence
of cutoffs and periods, as stated in the note on coinciding points.

## 6. Finite check

    python3 -I -B -W error check_overlap_marked_identity_dec26.py

The [checker](check_overlap_marked_identity_dec26.py) uses small Grassmann algebras with four
sources, three odd marks, one even parameter to first order and four letters, with a sum over
three gauge configurations.

* It computes the Legendre functional with random non-Gaussian actions and random local terms for
  all sets of odd marks. It compares its derivatives with (4), and checks that (4) fails without
  the local term. It compares the rules (17) of the two-current identity with direct
  differentiation, for two and three odd marks in all orders and for one odd mark with the even
  parameter, which stands for an even mark or for $g$, multiplies a random even polynomial and has
  local terms with the odd marks.
* It checks (6) and (7) with random rows $u_1,u_2$ and a random skew matrix, that centering a
  random exponent gives an even exponent, that (4) holds with the centered marks, that the pair
  term vanishes if the two rows have no common letter and no local term is put in, and that the
  pairing of a mark with the block field is not zero.
* It perturbs the product law of (9) by a random polynomial of size $\varepsilon$. It finds the
  first power of $\varepsilon$ in $\Gamma$ and in one second derivative of $\mathcal K$, and the
  second power in the exchange, in the sum of the trees with three odd marks, and in the mixed
  response.
* It adds the births of the block noise exactly, and checks on a line of sites with random links
  that the contact of one width contains no link and that of two widths does.

It does not test an interacting integral, a limit of the original measure, the comparison of the
raw and the centered prescription in the limit, new labels, words with auxiliary slots, or the
covariance argument at $\varphi=0$.

## 7. Review

A separate agent of the same model family read a first version. It confirmed (4), the rules for
odd marks, the orders in $\varepsilon_N$, the units of the noise and $\Gamma=\varphi^TC\varphi$
with its own exact programs. It rejected the main claim of that version, that the original contact
and the renormalized product are the same functional in the limit, and with good reason: the limit
was proved only for marks that are not the original ones, and the exchange vanishes because of the
noise. It also found that the pairing of the marks with the block field and the product of two
clovers were left out, that the rules fail for even marks with square zero, and wrong statements
on several widths and on the lattice Ward identity. This version is written anew with these
corrections.

The same agent then read this version, with §3. It confirmed (6) and (7) with sign and factor, and
that the bilinear in (7) is the centered one, by hand and with its own exact program. It found
that the limit in Theorem 2 was claimed also for words with auxiliary slots, which the sources do
not cover, that the reason given for the rate with new labels was wrong, and that the list in §5
was incomplete. These and smaller points are repaired above. The last repairs were not read again.

Of $56$ deliberate changes of the checker $53$ were caught. The other three change no assertion:
the start value of an iteration that is checked at its end, a random even polynomial that is
replaced by another one, and a sample with centered marks that is left out. A reading by another
model family is asked for.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
