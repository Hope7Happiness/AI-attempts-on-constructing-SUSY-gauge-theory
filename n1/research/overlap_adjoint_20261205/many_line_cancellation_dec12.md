# Cancellation of many centered line products in the massless integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
[Imaginary link estimate](imaginary_link_shifts_dec12.md)
**a821f23a1d702de4a7e9fd03715a6c04b8192f41**.
[Pure eligible-link estimate](terminal_link_haar_limit.md#eligible-one-link-integrals).

## 1. Uniform bound including full windings

Use the [thermal family, contours and positive exponent](imaginary_link_shifts_dec12.md)
there, $0\le m\le1$, $V=N^4$, $s=\beta^{-221/220}$,
$u=\beta^{-1}$. Use $q\ge1$ fundamental products $W_j$.
For each product select $L$ distinct positive links in
their given order, appearing once each. Allow other factors
before, between and after them, measurable functions into
$SU(2)$ of the unselected links $\mathcal F$. All $qL$
selected links must be distinct and no two may share a
plaquette. No selected link occurs in any other product.
This includes disjoint long straight segments on separated
lines, also products around an entire period.

Let $F(W_1,\ldots,W_q,\mathcal F)$ be an arbitrary complex
Borel function of modulus at most one with zero integral
over **each** $W_j$ in normalized Haar measure at fixed
remaining arguments. For $L\ge C\beta$,

$$
 \boxed{\displaystyle
  \left|\frac{1}{Z_m}\int J(U) F(W,\mathcal F)\,d\mu_\beta(U)\right|
                     \le \exp(C V s-c q L/\beta).}                   \tag{1}
$$

Here $J=p_m$ is the actual Pfaffian. One may also take the
massless physical terminal top $T_b$ at $b=N/32$ or any of
its fixed terminal coordinate coefficients, using $Z_0$,
with the source grid at any fixed origin. More generally
the proof uses only holomorphy of $J$ on the deformations
below and the following bound at real $U$, with
$\mathbb E_{\rm g}$ the pure gauge expectation and
$Z_{\rm g}$ its partition integral,

$$
   \mathcal M(U)=\frac{Z_{\rm g}}{Z_m}
        \sup_{X,\,|\tau|\le u}|J(U(i\tau))|,\qquad
   \mathbb E_{\rm g}\mathcal M^2\le e^{C V s}.                        \tag{2}
$$

Here $U_e(i\tau)=e^{i\tau X_e}U_e$ for arbitrary traceless
anti-Hermitian generators of fundamental norm at most one.
For the claimed coefficients (2) is [the imaginary comparison
(3)–(5)](imaginary_link_shifts_dec12.md). The estimate (1) is
useful once $qL$ exceeds a sufficiently large constant
times $V\beta^{-1/220}$. It is not yet a single-line bound.

## 2. Aligning small rotations without changing the pure law

For fixed $g_j\in SU(2)$ let $\mathcal L_{g_j}$ replace the
$j$th argument by $g_j W_j$. Then

$$
 F=\int F_g\,\prod_{j\ \mathrm{words}}dg_j,\qquad
 F_g=\prod_{j\ \mathrm{words}}(1-\mathcal L_{g_j})F,\qquad
 |F_g|\le2^q.
$$

All terms with at least one replacement vanish after that Haar
integration. Fix the $g_j$. For each $j$ choose a traceless
anti-Hermitian $X_j$ with eigenvalues $i,-i$,
such that $g_j$ lies in the circle
$e^{\theta X_j}$. Integration over that circle now kills $F_g$
in argument $j$, by translation of $\theta$. We obtain a bound
independent of the fixed $g_j$ and of the choices of axes.

On a pure conditional fiber over $\mathcal F$, all selected
links are independent. Use the six staple centers and fixed
eligibility threshold of the cited one-link estimate.
Each eligible link has a conditional density dominating
a fixed multiple of the uniform Haar probability on a ball
in class angle of radius $h_0=\beta^{-1/2}$ about a center
determined by $\mathcal F$. Put $h=h_0/4$.

Work in order in each word. Denote the intermediate real
base links by $V_e$. Let $P_e$ be the ordered product of
all preceding **base** factors in the word, including the
unselected factors. For an eligible link, take the following
component of its marginal with a fixed probability
$\lambda>0$.

* Sample $V_e$ uniformly in the ball of radius $h$ about
  the indicated center. Take an independent real variable
  $y_e$ with probability $dy/(\pi\sqrt{1-y^2})$ on $(-1,1)$.
* Output the actual selected link
  $U_e=P_e^{-1}e^{h y_e X_j}P_e V_e$.

At fixed $P_e$ this law is supported in the ball of radius
$2h$, and its density is bounded by the reciprocal Haar volume
of a ball of radius $h$. The ratio of the two ball volumes
at radii $h_0,h$ is uniformly bounded by the radial formula.
Thus the same $\lambda$ works for every $P_e$. On the remaining
component use the normalized residual law at that $P_e$,
taking $U_e=V_e$. At ineligible links just use the whole
original marginal for $U_e=V_e$.

This gives exactly the pure conditional product. Given the
whole past, the output law of the new link is its prescribed
marginal. Moreover all component flags on eligible links may
be drawn independently, and conditional on all flags and
base links the successful $y_e$ are still independent with
their original density. Indeed **no** base-link sampling
kernel uses earlier $y_e$, including in the residual case.
Write $R_j$ for the set of successful links in word $j$.
Successive multiplication gives the exact identity

$$
 W_j=\exp\left(h X_j\sum_{e\in R_j\ \mathrm{links}} y_e\right)
                            W_j^{\rm base}.                          \tag{3}
$$

The conjugations use the base prefixes, with the rotations
already accumulated on the far left. No commutation of the
base matrices is required.

## 3. Number of successful coordinates

Call a word good if $r_j=|R_j|\ge\lambda L/4$. Under the
augmented pure law the probability of fewer than $q/2$
good words is at most $C e^{-c qL}$. To verify this, first
consider more than $q/4$ words with fewer than $L/2$ eligible
links. There are then more than $qL/8$ ineligible links.
Each forces an incident face with deficit
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2>\delta^2/2$
for the fixed threshold $\delta$. These faces are distinct.
For each fixed selection of $k$ such links and one incident
face each, [the pure estimate (3)](../joint65_20261211/overlap_physical_tails_dec12.md)
bounds the probability by
$2^{3k/4} e^{-\beta k\delta^2/8}$. There are at most
$7^{qL}$ choices, so the cost is at most $e^{-c\beta qL}$
for sufficiently large $\beta$.

Otherwise if fewer than half the words are good, at least
$q/4$ fail among words having at least $L/2$ eligible links.
Given $\mathcal F$ each such failure costs $e^{-c L}$ by
the binomial lower tail, independently across the words.
A union bound with $2^q$ choices proves the assertion.
By (2) and Cauchy–Schwarz the integral on this exceptional
event costs at most $2^q e^{C V s-c qL}$ up to an absolute
factor.

## 4. Fourier damping on the good words

Fix flags and base data with at least $q/2$ good words.
Keep also all variables of the other words fixed. Use the
good circle angles in (3) as the arguments of $F_g$.
Its Fourier coefficients have modulus at most $2^q$
and vanish whenever any of these frequencies is zero.
First take a product Fejér mean in the good angles. It is
bounded by $2^q$ and has the same coefficient bounds and
zeros. Each good angle has an absolutely continuous law,
since $r_j\ge1$ and the independent angle is the sum in
(3) modulo $2\pi$. Their joint law is absolutely continuous.
At fixed cutoff one can pass to the original function
by bounded convergence along an almost everywhere convergent
subsequence of Fejér means, by their $L^1$ convergence on
this finite torus. Equivalently one can integrate the
bounded approximants against the $L^1$ density including
the original $J$. We give estimates uniform in the truncation.

For a term with integer frequencies $a_j\ne0$, deform each
successful variable of each good word to

$$
     z=y+i\operatorname{sgn}(a_j)\kappa h(1-y^2),
                     \qquad -1<y<1,                                \tag{4}
$$

where $\kappa>0$ is a sufficiently small fixed constant,
at most one. Relative to the real output $U_e$ this is
precisely an imaginary link shift with parameter of modulus
at most $\kappa h^2\le u$. The complex backward hops use
inverses. All real outputs along a successful coordinate
remain within the positive balls. The entire region of
the deformation has the uniform holomorphic extension of
$J$ by [the common complex neighborhood](marked_locality.md).
The real gauge factors have already been disintegrated
and do not appear in this deformation. For
$\xi=\operatorname{sgn}(a_j)\kappa h$,

$$
 \frac{1-z^2}{1-y^2}=1-2i\xi y+\xi^2(1-y^2),\qquad
 \left|\frac{dz}{\sqrt{1-z^2}}\right|
          \le e^{2\kappa^2 h^2}\frac{dy}{\sqrt{1-y^2}}.
$$

The square root continues from the positive one. The
endpoint connectors vanish by the integrable inverse
square root since the displacement is linear in the
distance to each endpoint. One-variable Cauchy deformation
applies successively at fixed cutoff.

Let $S_j=\sum_{e\in R_j\ \mathrm{links}}(1-y_e^2)$ and
$\alpha=\kappa h^2$. The Fourier exponential now has
modulus $\prod_{j\ \mathrm{good}}\exp(-\alpha |a_j|S_j)$.
The bound (2) uses the **same real outputs** for every
choice of frequencies and signs. Sum the geometric series.
After integrating also the fixed data, the absolute integral
over the nonexceptional event is at most

$$
 2^q e^{2\kappa^2 h^2 qL}
 \mathbb E_{\rm g}\left[
     \mathcal M(U)\,\mathbf1_{\{\#\mathrm{good}\ge q/2\}}
          \prod_{j\ \mathrm{good}}\frac{2}{e^{\alpha S_j}-1}\right],
                                                                         \tag{5}
$$

where expectation includes the auxiliary variables.

For $r=r_j\ge16$, write $Y=1-y^2$ for one coordinate.
Then $\mathbb E Y=1/2$ and $\mathbb E Y^{-1/4}<\infty$
by the displayed density. The arithmetic-geometric mean
inequality and concavity give

$$
   \mathbb E S_j^{-4}
       \le r^{-4}\left(\mathbb E Y^{-4/r}\right)^r
       \le r^{-4}\left(\mathbb E Y^{-1/4}\right)^{16}.
$$

Since $0\le Y\le1$ and $\alpha\le1$, the chord bound
on the exponential gives
$\mathbb E e^{-2\alpha S_j}\le e^{-c\alpha r}$.
Using $e^w-1\ge w e^{w/2}$ for $w\ge0$, then
Cauchy–Schwarz, we obtain

$$
    \mathbb E\left(\frac{2}{e^{\alpha S_j}-1}\right)^2
       \le 4\alpha^{-2}
          \left(\mathbb E S_j^{-4}\,\mathbb E e^{-2\alpha S_j}\right)^{1/2}
       \le C(\alpha r)^{-2}e^{-c\alpha r}.                           \tag{6}
$$

The expectation in (6) is conditional on the flags and
base data before deforming the good variables. Take
$L\ge C_\kappa\beta$ so that $\alpha r\ge1$ for every
good word. Apply Cauchy–Schwarz in (5), using (2) in one
factor and independence for (6) in the other. The resulting
bound is

$$
      \exp\big(C V s+Cq+2\kappa^2 h^2 qL-c\kappa h^2 qL\big).
$$

Choose $\kappa$ small compared with this last absolute
$c$, then enlarge the lower bound on $L/\beta$.
This absorbs $Cq$ and the Jacobian cost. Including the
exceptional event and integrating the $g_j$ proves (1).
The proof used zero integral in each word, with no
smoothness hypothesis on its dependence on the other words
or the transverse environment.

[Finite checks](check_many_line_cancellation_dec12.py)
test the base-prefix rotations, the centering operations,
the contour and the negative-moment powers. They do not
simulate an interacting probability law.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
