# Smeared quadratic Wilson clovers with both temporal endpoints

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14,
D02 and D03. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Base **5ec17423dfd5d7266368b0d05151777d0621b012**.
Use [local sheets §§1–4](wilson_local_sheets_dec20.md) at
**27af1d116a8101dca529ad2ed10e0a09c93fafda**, with the same
thermal law, complete field content, masses, couplings and transfer.

## 1. The interval bound and centered error

Take $F_{\mu\nu}$ from [the current prescription (4)](../stage30_20261124/wilson/ward/current_and_ward.md),
blob **05529a8a27a14f7d99d927dc5f1daac5a51e85f5**. The dot below
uses the adjoint metric in the orthonormal basis $-i\sigma_j/2$,
with Pauli matrices $\sigma_j$. For ordered planes $\mu<\nu$,
$\rho<\sigma$ at a common center take
$$
 P(t,x)=\frac{F_{\mu\nu}(t,x)}{g}\cdot\frac{F_{\rho\sigma}(t,x)}{g},
 \qquad
 P(t,w)=\sum_{\substack{x\\\mathrm{spatial\ sites}}}w(x)P(t,x).
$$
Use complex weights with $\|w\|_1\le C_0$ such that
$|w|^{1/2}$ obeys local sheets (1) up to a fixed multiple.
Let $T=G_1^\dagger G_1$, $\tau=Z_1^{1/N}$ and
$\varrho=T^N/Z_1$. In kinetic centering denote the exact
three-slice interval $[t-1,t+1]$ carrying this insertion, divided
by $\tau^3$, by $M$. Use the original unmarked slices for
padding and $K^{1/2}$ at the outer cuts. For
$u=\operatorname{Tr}(\varrho^{1-3/N}M)$ we prove
$$
 \boxed{\begin{aligned}
 \|M\|_{N/3}&\le C,\\
 \big\|\varrho^{(N-6)/(2N)}
              (M-u\varrho^{3/N})\big\|_2^2
             &\le C\|w\|_1\|w\|_\infty+o(1),\\
 u&=\left(\sum_{\substack{x\\\mathrm{spatial\ sites}}}w(x)\right)
            \lim_{N'\to\infty}\langle P(0,0)\rangle_{{\rm free},N'}
              +o(1).
 \end{aligned}}                                                       \tag{1}
$$
The errors are uniform for the fixed bounds. The constant in
the last line is computed below. Here all operator norms with
subscripts are Schatten norms. In particular, (1) applies to
the spatial weights in a mixed equation contact. We do not
assume positivity of the signed fine-history measure.

## 2. Kinetic and spatial columns

A magnetic leaf in one color is a multiplication by
$q^j/(2g)$, where $U_f=q_0 1-i\boldsymbol q\cdot\boldsymbol\sigma$.
Its squared adjoint length is bounded by $C\beta E_f$.
For a temporal leaf differentiate at its center's endpoint
in the frame of the gluino there, using the left or right
invariant field $D^j$ at the appropriate end of the spatial
bond. With $d^j=D^j/\sqrt\beta$ the leaf is the signed
logarithmic derivative $\pm d^j\log k_\beta/2$ of the
transition kernel. Retain the orientation and the minus
on the final endpoint before its skew adjunction, as in
[thermal contacts (2)–(4)](wilson_thermal_contacts_dec19.md),
blob **ad0040ffcc2d3a5a9f6e7eed54b2558fb9e373cc**.
A derivative acting on the final endpoint gives an operator
on the right of that kernel with the additional minus.
It acts at the left of the center density. At the initial
endpoint it acts to the right of the center density.
This order includes its action on all following factors.

Write $L_e=\max(1,(l_e+1)/(A_0\beta))$, $L=\prod_e L_e$
as in [weighted rows §§1–2](wilson_spread_rows_dec19.md).
In this note put
$$
 \begin{aligned}
 H_w&=1+\sum_{\substack{x\\\mathrm{spatial\ sites}}}
           |w(x)|\sum_{\substack{f\ {\rm near}\ x\\\mathrm{spatial\ faces}}}
                                    \beta E_f,\\
 Q_w&=1+\sum_{\substack{x\\\mathrm{spatial\ sites}}}
           |w(x)|\sum_{\substack{e\ni x\\\mathrm{bonds}}}d(l_e),
 &d(l)&=l\log(1+l/\beta).
 \end{aligned}
$$
Take the near list to contain all magnetic leaves of the test.
For a static sector $R$ with a bounded number of pairs under
the incidence cap, (4) of local sheets and weighted rows (1)
give
$$
 \|H_w^{i/2}G_R Q_w^{j/2} L^j\|_{2N}\le C\tau^{1/2},
                  \qquad 0\le i,j\le2 .                             \tag{2}
$$
Indeed use half of each available exponent to dominate the
powers, reducing both exponent coefficients by a fixed factor
to leave room for $L^j$ in three-lines. The common reference
is $\|G_1\|_{2N}=\tau^{1/2}$. This also holds for a single
static adjoint at any vertex. Embed it by two fundamental pairs
on an incident bond with a singlet at the other end, and
restrict to that summand. All the displayed weights and $G_R$
respect this embedding.

Consider the orthogonal direct sum indexed by $x$ of the
Gauss spaces with one adjoint at $x$. The column from the
neutral sector with entries $\sqrt{|w(x)|}\,d_x^j$, one
chosen incident derivative per spatial center, maps into this
sum with the adjoint components $j$ retained. Gauge rotation
of the incident field is exactly the adjoint at its base.
Dividing this column on its input by $Q_w^{1/2}L$ gives norm
at most $C$. In fact on each kinetic tuple
$$
 \sum_{\substack{x\\\mathrm{spatial\ sites}}}|w(x)|
      \sum_{\substack{j=1,2,3\\\mathrm{adjoint\ metric}}}
         (d_x^j)^\dagger d_x^j
    =\sum_{\substack{x\\\mathrm{spatial\ sites}}}
       |w(x)|\frac{l_{e(x)}(l_{e(x)}+2)}{4\beta}\,1
             \le C Q_w L^2
$$
by weighted rows §2. A magnetic column with components
$\sqrt{|w(x)|}\,q^j/(2g)$ has norm at most $C$ after division
by $H_w^{1/2}$. The diagonal dividing factors may also be
placed on the corresponding output since the derivatives
preserve kinetic labels and the magnetic entries are scalar
multiplications. These assertions give the adjoint row bounds
too. Include the phase of $w(x)$ on either side without
changing a norm. Where $w(x)=0$ use zero. The sum over $x$
is now a row times a block-diagonal operator times a column.
For every block in (2) the direct sum costs at most the
additional factor $(N^3)^{1/(2N)}$, bounded uniformly.
All angular identities may first be made on finite harmonics,
then extended in the indicated norms by (2) and the kinetic
tail bound there.

## 3. All leaf combinations

Expand the two clovers without changing the order. Except
for a shared-leaf correction each differentiated kernel places
its field $d^j$ next to the central slice, using the endpoint
rule above. It commutes with the convolution half on its own
side. Work first on the full space with the combined site
action and then on invariants. The outer transitions are
unmarked with neutral colors at their cuts. A contracted
column uses the intermediate adjoint restriction just described,
since it is an intertwiner. No isolated charged component
is projected onto neutral states.

* Two magnetic leaves have a scalar coefficient dominated by
  $C H_w$ after summation. Put the weight on one half of the
  central $G_1^\dagger G_1$ in spatial centering.
* Two derivatives on the same side give an invariant kinetic
  operator bounded on every spin tuple by $C Q_w L^2$.
  This follows by the two column bounds and contraction of
  the shared color and site, also for two different incident
  bonds. Put this weight on that kinetic end of the central
  product.
* Two derivatives on opposite sides give a sum of the form
  $d_x^j G^\dagger G d_x^{\prime j}$ with the original signs
  and weights. Between the row and column use the direct sum
  of $G_{x}^\dagger G_{x}$, where the subscript here means
  one adjoint at $x$. Put $Q_w^{1/2}L$ on each kinetic end.
  This costs $C\tau$ in norm $N$ by (2) and Hölder.
* For a left derivative and a magnetic leaf the central
  expression before the sum is $d_x^j G^\dagger F_x^j G$
  up to its signed numerical coefficient, with $F_x^j$ here
  the magnetic leaf including its scale. This order follows
  from the common multiplication by $B$ and the leaf, which
  commute. The direct sum is on $G^\dagger$ only. Put
  $Q_w^{1/2}L$ and $H_w^{1/2}$ at its respective ends.
  Equation (2) and the remaining neutral half cost $C\tau$.
  For a right derivative the direct sum is on $G$ and the
  weight order is reversed. No commutation of a derivative
  through $B$ or the leaf has been used.

For a repeated temporal leaf on a common transition at the
same center use thermal contacts (2). For one component the
kernel is $(d^j)^2 k_\beta/4+q_0 k_\beta/16$.
Indeed the second derivative of the half trace in this
generator is $-q_0/4$. Reversing one leaf changes both
signs. Other incident bonds on the same transition use
separate kernel factors. The metric sum gives **$3q_0/16$**
for the correction in equal orientation. Keep the two
temporal links of this bounded scalar, giving one static
fundamental pair on the crossing, with the actual temporal
Haar projection. The fundamental spatial entries have norm
at most one. Sum the weight absolutely at cost $\|w\|_1$
and use the bounded pair price of [static pairs (6)](wilson_static_pairs_dec19.md).
Thus the correction including the three slices costs at most
$C\tau^3$ in norm $N/3$. For all other terms the two unused
transfers cost $\tau$ each in norm $N$. This proves the first
line of (1). The construction uses no product of two separately
compressed currents at the same site.

## 4. Both ends of the centered interval

By [the signed patch limit (1)](../joint65_20261211/wilson_patch_limit_dec12.md),
blob **626607a1cbf3dc60934ca61aba658e8ec6a4ce16**,
the mean of each term is its free value up to uniform $o(1)$.
The adjoint of a three-slice interval is the conjugate reversed
word with the two arguments of every crossing interchanged by
[two intervals §2](../joint65_20261211/wilson_two_interval_limit_dec12.md),
blob **d50a387d31d5d97ee7acae78a7f1fea702ab5124**.
The square on the left of (1) is the centered reading of
two consecutive reflected intervals of total width six.
Apply the same fixed-width patch limit before the two spatial
sums. The errors cost at most $o(1)(1+\|w\|_1)^2$, since every
individual expectation is bounded. This retains the
coincidences and both time endpoints in the free calculation.

After subtracting means only the two cross contractions of
the quadratic Gaussians remain. For a fixed $x$ a free edge
kernel as a function of the other position has counting square
norm bounded by $C$. Indeed restriction of the orthogonal
four-dimensional curl projection to two slices has operator
norm at most one, and the fixed clover sums and translations
cost a constant. Thus for each cross term with kernels $P_1,P_2$,
$$
 \sum_{\substack{x,y\\\mathrm{spatial\ sites}}}
  |w(x) w(y) P_1(x,y)P_2(x,y)|
       \le C\|w\|_1\|w\|_\infty
$$
by Cauchy–Schwarz in $y$. This proves the square estimate,
also with the two intervals interchanged.

For ordered planes the one-color clover in the free rule is
the average of four oriented curl entries. In momentum
$p\in[-\pi,\pi]^4$ the positive face has curl coefficients
$e^{ip_\mu}-1$ and $-(e^{ip_\nu}-1)$ on the opposite
axis slots. The clover average multiplies by
$(1+e^{-ip_\mu})(1+e^{-ip_\nu})/4$ from the four starting
corners. The diagonal of the curl projection is the sum
of the squared moduli of those two differences divided by
the sum over all axes. An off-diagonal plane covariance at
one center vanishes by reflection of an axis belonging to
only one plane. The omitted zero momentum has weight $N^{-4}$,
and the bounded symbol is continuous off that point. By
Riemann convergence, for $\mu<\nu$ and $\rho<\sigma$,
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\langle P(0,0)\rangle_{{\rm free},N}
 =3\,{\bf1}_{\{(\mu,\nu)=(\rho,\sigma)\}}
   \int_{[-\pi,\pi]^4}\frac{d^4p}{(2\pi)^4}
 \cos^2(p_\mu/2)\cos^2(p_\nu/2)
 \frac{\sin^2(p_\mu/2)+\sin^2(p_\nu/2)}
      {\sum_{\substack{\alpha=0,1,2,3\\\mathrm{axes}}}\sin^2(p_\alpha/2)} .} \tag{3}
$$
The three is the adjoint color multiplicity. For identical
planes the integrand is positive on an open set and bounded
above by one. The free prescription already includes the
factor $1/g$ and the $1/8$ in the original clover definition.

[Exact checks](check_wilson_clover_squares_dec20.py) cover
the endpoint correction, direct sums, projection and common
clover phases. This result concerns a scalar insertion and
its integrated square. The physical engineering power of the
renormalized curvature remains separate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
