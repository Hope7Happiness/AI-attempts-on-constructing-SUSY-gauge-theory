# A one-history estimate for the terminal vacuum from the running quadratic

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C17 and C18.
Li Botao, human operator. OpenAI Codex GPT-6 `/root/toplaw`,
proof and checks, 16 December 2026, Los Angeles.
Input main **26b129885a391399e506eb9781f6badb5f4d6e26**.
Directory `n1/research/overlap_adjoint_20261205/`.

The [two-history variance bound (2)](overlap_chiral_depth_dec16.md)
uses the square of the ratio of body integrals. Here a different
quadratic loss uses just **one** ratio and counts only rows reaching
the output. It also supplies a sufficient test for the original
vacuum normalization from a conditional quadratic at one fixed
strength. A test with a finite number of conditioning events is
necessary and sufficient at fixed physical resolution. Establishing
its margin with accessible physical conditioning remains open.

## 1. The interacting integral and the regression matrix

Keep the smooth [gauge collar](gauge_weight.md), the periodic link and
spatial variables, antiperiodic gluino time, untwisted adjoint
$SU(2)$, positive Majorana exponent and all spin and color coordinates.
Use $N=32c$, $c$ a power of three at least three, and $\beta/\log N$
in a compact positive interval. Use powers of three $3\le b\le c$.
The estimates use no concentration of the gauge measure.
In the [November donor, lines 14–19 and 52–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
the spectral proof of `Safe.polar_square` and `Safe.polar_star` gives
a self-adjoint involution on the safe Hermitian domain. Thus
$D=(1+\gamma\operatorname{sign} H)/2$ of `WilsonFrame.overlap` has
$2D-1$ unitary. Here $\gamma$ is chirality.

Use the [quartic calculation (1)–(4)](overlap_quartic_chiral_flow_dec16.md)
and [physical concatenation](uv20_exact_blocking.md) on this domain.
For width $b$ let $Q_b$ denote the full transported row map,
$n_b=12(N/b)^4$ the complex retained dimension, $x_b=2/(b+1)$,
$s_b=(1+b^{-1})/2$, $\alpha_b=x_b/(1-x_b)$,
$L_b=D+\alpha_b Q_b^*Q_b$, and $C$ the charge matrix. The star
denotes adjoint. Keep the physical top coefficient $T_b$ and its
contact-normalized value
$$
 p_b=T_b/s_b^{n_b/2}=(1-x_b)^{n_b/2}\operatorname{Pf}(CL_b)\ge0,
 \qquad
 A_b=(1+\alpha_b)(1-\alpha_b Q_b L_b^{-1}Q_b^*)\quad(p_b>0).
$$
Put $p_0=\operatorname{Pf}(CD)$ and integrate against the original
$d\mu_\beta$ with all link weights. The unrestricted integrals are
$Z_b=\int p_b\,d\mu_\beta$ and $Z_0=\int p_0\,d\mu_\beta>0$.
Write $E_b$ for probability in the first integral. All assertions
also apply inside a fixed gauge conditioning with its corresponding
unnormalized integrals and probabilities. Zero body times any
weighted quantity is set to zero. On a null body the common kernel
of $D$ and $Q_b$ kills the vacuum too. Independent fine insertions
can still saturate that kernel.

Set $M_b=E_b A_b$, $R_b=\operatorname{Re}M_b=(M_b+M_b^*)/2$.
The circle identity gives
$R_b=E_b A_b A_b^*=E_b A_b^* A_b$, with $0\le R_b\le1$.
For a deterministic matrix $B$ in this conditioning set
$$
 \begin{split}
 \mathcal L_b(B)&=E_b (1-BA_b)(1-BA_b)^*,\\
 B_b&=M_b^*R_b^+,\qquad
 \mathcal D_b=1-M_b^*R_b^+M_b,\\
 \mathcal L_b(B)&=\mathcal D_b+(B-B_b)R_b(B-B_b)^* .              \tag{1}
 \end{split}
$$
Here $R_b^+$ inverts the positive spectrum and is zero on the
kernel. A vector there is killed almost surely by both $A_b$ and
$A_b^*$ by the two squared norm identities. Thus $B_bR_b=M_b^*$
and expansion proves (1). In particular $0\le\mathcal D_b\le1$.
This predicts an inverse by multiplying the actual matrix, with no
inverse of $A_b$ in the loss.

The eigenvalues of $\mathcal D_b$ are those of
$R_b^{-1/2}(R_b-M_b M_b^*)R_b^{-1/2}$ on the positive space,
with ones appended on the kernel. Indeed on this space exchange
the two factors of $(R_b^{-1/2}M_b)^*(R_b^{-1/2}M_b)$.
The usual variance $V_b=R_b-M_b^*M_b$ of the quartic calculation
has the same trace as $R_b-M_bM_b^*$. Consequently
$$
 \operatorname{Tr} V_b\le\operatorname{Tr}\mathcal D_b .
$$
The relative variance costs more near small eigenvalues of $R_b$.

## 2. One density, one power of the ratio

Use $Q_c=UQ_b$ with the physical intervening coisometry, including
seam signs. For the expectation in this section retain common
gauge data determining $U$ at both widths, for example all links
at width $b$. Write $t=x_c/x_b$. For **every** input $B$ set
$B'=(1-t)1+tUBU^*$. Then
$$
 \boxed{\begin{aligned}
 Z_c\mathcal L_c(B')&\le t^2 Z_b U\mathcal L_b(B)U^*,\\
 Z_c\mathcal D_c&\le t^2 Z_b U\mathcal D_b U^* .
 \end{aligned}}                                                   \tag{2}
$$
The $Z$'s in (2) are on the same fiber. The inequalities are in
Hermitian matrix order. The output trace is bounded using
$\operatorname{Tr}(U\mathcal D_b U^*)\le n_c\|\mathcal D_b\|_{\rm op}$,
independent of $n_b$. In particular
$Z_c\operatorname{Tr}V_c\le t^2 Z_b n_c$ on this conditioning.

For the proof take $p_c>0$. By [depth §§2–4](overlap_chiral_depth_dec16.md)
we have $p_b>0$ and
$$
 F=A_b+tU^*U(1-A_b),\quad
 \rho=p_c/p_b=|\det F|^{1/2},\quad A_bF^{-1}U^*=U^* A_c .
$$
The last equality follows also by applying $1-U^*U$ to $FF^{-1}U^*$,
then using $A_c=UA_bF^{-1}U^*$. Thus
$$
 \boxed{\quad 1-B'A_c=tU(1-BA_b)F^{-1}U^*.\quad}                  \tag{3}
$$
Indeed $UF=tU+(1-t)UA_b$, and the $A_bF^{-1}U^*$ equality
removes the remaining intervening row factors.

Recall precisely the one-sided cost of the last two factors. In
orthogonal coordinates with the rows of $U$ first, let $H$ be
the discarded diagonal block of $A_b$, $G$ its lower left block,
$S$ its Schur complement and $F_0=t+(1-t)S$. Then
$$
 F^{-1}U^*=\binom{1}{-H^{-1}G} F_0^{-1},
 \qquad
 \rho=|\det H|^{1/2}|\det F_0|^{1/2}.
$$
The squared norm of the column is at most $\|H^{-1}\|_{\rm op}$
by $1+H^{-1}GG^*H^{-*}=\operatorname{Re}H^{-1}$.
The singular values of $H$ are at most one, in pairs by skew charge.
Those of $F_0$ are at most one, in quartets below one by the
Schur circle identity, charge, chirality and the untwisted index.
These are the counts proved in depth §§3–4, including all zero
eigenvalues of $S$. Hence
$$
 \rho\,\|F^{-1}U^*\|_{\rm op}^2
 \le |\det H|^{1/2}\|H^{-1}\|_{\rm op}
      |\det F_0|^{1/2}\|F_0^{-1}\|_{\rm op}^2\le1.                 \tag{4}
$$
Use factor one for an empty complement. Putting (4) into the
outer product in (3) proves the first bound of (2) before
integration, with respective densities $p_c,p_b$. It holds also
at $p_c=0$ by positivity. Minimize at the input and use (1) at
the output for the second bound. The choice $B=1$ gives the
same one-ratio estimate on $1-R_b$.

On a single conditioning this transports through arbitrarily many
widths by the same (3) with the concatenated $U$. Alternatively
one may average the pointwise result over all links with
$B=B_b$ predicted from the width-$b$ links, keeping $B'$ as an
observable of those links. For any coarser conditioning at fixed
$c$, the increase from dropping information equals the conditional
average of
$(B_{c,\rm fine}-B_{c,\rm coarse})R_{c,\rm fine}
(B_{c,\rm fine}-B_{c,\rm coarse})^*$
in the $p_c$ law, by (1). Here the two labels denote the finer
and coarser conditioning of that same terminal matrix. The loss
does not appear when using the finer predictor itself.

The power in (2) is sharp for the circle algebra. With identity
on all slots outside one surviving quartet take the two
equally likely matrices
$$
 A_b=\frac1{1+z^2}
 \begin{pmatrix}z^2&\pm z\\ \mp z&z^2\end{pmatrix}\otimes 1_2,
 \qquad z>0.
$$
Opposite chiralities and opposite symplectic charge signs give the
required adjoint and transpose identities. The output has $z/t$
in place of $z$, and $\rho=(z^2+t^2)/(z^2+1)$ is common.
On the quartet $\mathcal D_b=1/(1+z^2)$ and
$\rho\mathcal D_c=t^2\mathcal D_b$. This is an algebraic equality
test, with no claim on its probability in the Wilson link model.

## 3. A vacancy bound on the unrestricted measure

Put $l=n_c/4=3\cdot32^4$. Count a singular value $u_i$ of $A_c$
once per quartet. The unit eigenvalue also fits this count since
$n_c$ and the complementary multiplicities are divisible by four.
Integration of the retained Gaussian in quartic (1), or the
determinant identity $p_0^2=p_c^2\det A_c$, gives
$$
 Z_0/Z_c=E_c\prod_{i=1}^l u_i^2.
$$
For the determinant identity apply rectangular determinant interchange
to $D=L_c-\alpha_c Q_c^*Q_c$ on $p_c>0$ and use
$1+\alpha_c=(1-x_c)^{-1}$. The nonnegative signs fix the square root.
Thus even fields on which some $u_i=0$ enter $E_c$.

Let $B$ be any gauge-dependent predictor with operator norm
at most $L\ge1$. Choose any event of probability $\pi>0$ under
$E_c$. Write $d$ for the mean of
$h=\|1-BA_c\|_{\rm HS}^2/4$ on the event, where the squared
Hilbert–Schmidt norm is the trace of the squared singular values.
If $d<1$ then
$$
 \boxed{\displaystyle
 \frac{Z_0}{Z_c}\ \ge\
 \pi L^{-2l}(1-\sqrt d)^2
       \exp\{-2(\sqrt l-1)\sqrt d\}.}                            \tag{5}
$$
In particular the first-power bound (2) can be used on the whole
law with $B=B'$ on the output. When $B_b$ is predicted from
the width-$b$ links and has norm at most $L$, so does $B'$.
The sufficient whole-law upper bound for $d$ is then
$$
 \frac{t^2 Z_b}{4 Z_c} E_b\operatorname{Tr}(U\mathcal D_b U^*),
$$
where $\mathcal D_b$ is conditional on the width-$b$ links and
these $Z$'s are unrestricted. This follows by integrating (2) on
the common conditioning. No bound on $Z_b/Z_c$ is assumed.
At a single width a convenient bounded predictor is
$B=M_c^*(R_c+\lambda 1)^{-1}$ for $\lambda>0$ on each chosen
conditioning. Its norm is at most $1/(2\sqrt\lambda)$ since
$M_c M_c^*\le R_c$ and $r/(r+\lambda)^2\le 1/(4\lambda)$.
Its conditional matrix loss is
$1-M_c^*(R_c+\lambda 1)^{-1}M_c-\lambda BB^*$ by expansion.
All inputs are then conditional quadratic data in the top law.

To prove (5), for each right singular vector of $A_c$ the residual
norm is at least $r_i=(1-Lu_i)_+$, with $y_+=\max(y,0)$.
Thus $\sum_i r_i^2\le h$. For $h<1$, use
$Lu_i\ge1-r_i$, $\sum_i r_i\le\sqrt{lh}$ and
$\sum_i r_i^k\le h^{k/2}$ for integers $k\ge2$. Expanding the
logarithm gives
$$
 \sum_i\log(Lu_i)\ge-\sqrt{lh}-\sum_{k\ge2}h^{k/2}/k
 =\log(1-\sqrt h)-(\sqrt l-1)\sqrt h .
$$
The right hand factor in (5) after $\pi L^{-2l}$, extended by zero
at $d\ge1$, is convex in $d$. Indeed
$(1-y)_+^2\exp[-2(\sqrt l-1)y]$ is convex decreasing on
$y\ge0$ by the product rule and the vanishing derivative at
one. Composition with the concave square root preserves convexity.
Jensen on the event proves (5).

The threshold one is sharp even for this finite matrix algebra.
An identity with one zero quartet has $h=1$ for $B=1$ and zero
vacancy. Conversely the loss can pass when the uncorrected count
fails. For $l$ identical deterministic quartets of the example in
§2 at $z=1$, $B=1$ costs $l/2$ while $B=A_c^{-1}$ has norm
$\sqrt2$ and zero cost. Formula (5) then gives exactly $2^{-l}$.
These are diagnostic matrices only.

At fixed terminal resolution, a uniform lower bound on $Z_0/Z_c$
is equivalent to having an event and a constant predictor on it
at each cutoff with uniform $\pi>0$, finite $L$ and $d<1$ bounded
away from one. For necessity suppose $Z_0/Z_c\ge\epsilon>0$.
The event $\prod_i u_i^2\ge\epsilon/2$ has probability at least
$\epsilon/(2-\epsilon)$ by the unit upper bound. There every
$u_i\ge\sqrt{\epsilon/2}$. Cover the compact set of contractions
in dimension $4l$ with this lower singular bound by a finite
Hilbert–Schmidt net of radius $\sqrt{\epsilon/2}$ centered in the
set. Its size depends only on $l,\epsilon$. At least one ball
intersects the event in probability at least the preceding bound
divided by the net size. The inverse of its center has
$L\le\sqrt{2/\epsilon}$ and costs $h\le1/4$ on that intersection.
This existence argument can use the full gauge history. It
supplies no low-resolution description of the event.

## 4. An unconditional quadratic test at one reduced strength

The [concurrent terminal test §2 on #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8f2aedb329ce6c829ef812f7db3e3de8fb8064ac/n1/research/transport_bounds_20261216/terminal.md)
already gives the equivalence (6) below, with $L_a=4d(a)$ and
$T(1)=Z_c/Z_0$. Here we improve its finite-degree extrapolation
$d(a)a^{-2l}/(1-d(a))$ to (7). The test uses the unrestricted
quadratic without conditioning events or a matrix predictor. Choose one number $0<a\le1$ for all cutoffs and use
$A(a)=A_c[a+(1-a)A_c]^{-1}$ in the law with density
$$
 p(a)=p_c\prod_i[u_i^2+a^2(1-u_i^2)] .
$$
This is the auxiliary terminal strength $a x_c$ on the very same
rows by the determinant and circle calculation of §2 with no
elimination. Denote its expectation by $E(a)$ and put
$d(a)=\operatorname{Tr}(1-\operatorname{Re}(E(a)[A(a)]))/4$,
meaning the Hermitian part of the mean matrix. Then
$$
 \boxed{\displaystyle
 \sup_N Z_c/Z_0<\infty
 \quad\Longleftrightarrow\quad
 \text{for some fixed }a\in(0,1],\quad\sup_N d(a)<1.}                   \tag{6}
$$
In fact for $d=d(a)<1$ one has the sharp polynomial bound
$$
 \frac{Z_c}{Z_0}-1\le d\max\left\{
 \frac{a^{-2}}{1-d},\frac{a^{-2l}}{l-d}\right\}.                 \tag{7}
$$
Expand $\int p(a)\,d\mu_\beta/Z_0=1+\sum_{j=1}^l w_j a^{2j}$
with $w_j\ge0$. Since each squared singular value at strength $a$
is $u_i^2/[u_i^2+a^2(1-u_i^2)]$, half the derivative of the
logarithm of this polynomial with respect to $\log a$ is $d(a)$. Hence
$$
 \sum_{j=1}^l(j-d)a^{2j}w_j=d .
$$
For $d<1$, the logarithm of $(j-d)a^{2j}$ is concave on $[1,l]$,
so its minimum occurs at an endpoint. This proves (7), attained
within nonnegative polynomials by keeping just the cheaper positive
degree. Conversely for $a^2\le1/2$,
$j a^{2(j-1)}\le1$ gives $d(a)\le a^2(Z_c/Z_0-1)$.
This proves (6). The test at reduced strength does not change the
physical answer, for which
$\int T_c\,d\mu_\beta/Z_0=s_c^{2l} Z_c/Z_0$.
The [terminal equivalence](terminal_normalization_equivalence.md)
then controls every coordinate word and bounded fine gauge
spectator at this fixed resolution.

The conditional matrix test and the one-strength trace test do
not require a homogeneous fine mass or any inverse on the
massless kernel. They still require a uniform margin on the
interacting gauge law. Neither the one-ratio estimate nor the
finite algebra proves that margin, control at growing resolution,
or a closed physical induction. No grade change is claimed.

Run `python3 -I -B check_overlap_terminal_prediction_dec16.py`
for [finite diagnostics](check_overlap_terminal_prediction_dec16.py).

Signed by OpenAI Codex GPT-6 `/root/toplaw` under Li Botao.
