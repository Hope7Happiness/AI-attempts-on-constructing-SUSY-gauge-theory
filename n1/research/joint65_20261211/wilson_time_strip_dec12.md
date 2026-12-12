# Thin temporal Wilson loops under the original signed measure

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4**.
Input from [the physical electric tails](wilson_thermal_tails_dec12.md)
and [the open pressure comparison](creutz_response_dec12.md).
The missing estimate is the simultaneous signed expectation of
a *product* of temporal face matrices with their actual color
transports, as opposed to the product of their separate traces.

## 1. Temporal propagation

Use the original Wilson–Majorana family with $N=32\cdot3^j$,
$V=N^4$, $\beta=4/g^2$ and $\beta/\log N$ in a compact positive
interval. Keep any compact real mass interval $J\subset(-1,\infty)$,
periodic gauge and spatial spin variables, antiperiodic time spin,
the canonical negative exponent and the oriented division by
$\operatorname{Pf}(C)$. Use $\langle\cdot\rangle_m$ for expectation
in this original integral at mass $m$. For a straight spatial path
of $d$ bonds in direction $i$ write $W_{d,t}$ for the normalized
fundamental trace of the rectangle it sweeps through $t$ time
steps. Put $W_{d,0}=1$. The time period is included, with the
actual two temporal holonomies. Use
$\ell=\lfloor\beta^{1/12}\rfloor$ and
$\eta=(1+\log\beta)/\ell$.

For $1\le d\le\beta^{1/64}$, all sufficiently large cutoffs and
all $m\in J$, we obtain
$$
 \boxed{\begin{aligned}
 \left|\beta(1-\langle W_{d,1}\rangle_m)-\mu_{d,1}\right|
       &\le C_J\sqrt\eta\, d^{7/2},\\
 \mu_{d,1}&=\frac d2-\frac{d^2}{2V}
       +\frac1V\sum_{\substack{k\ne0\\\mathrm{periodic\ momenta}}}
       \frac{|e^{id k_i}-1|^2}
                 {4\sum_{\nu\ \mathrm{axes}}\sin^2(k_\nu/2)},\\
 \langle W_{d,t}\rangle_m
       &\ge\left(1-\frac{\mu_{d,1}+C_J\sqrt\eta\,d^{7/2}}{\beta}
            \right)^t
       \ge e^{-C'_Jtd/\beta}, \qquad 0\le t\le N .
 \end{aligned}}                                                       \tag{1}
$$
The sum term in $\mu_{d,1}$ is uniformly bounded. Thus when $d$
also grows, $\beta(1-\langle W_{d,1}\rangle_m)/d\to 1/2$.
No positivity of the Pfaffian at each field is used.

For a static fundamental and its dual at those endpoints, let
$T_R$ and $T_1$ be the charged and neutral [physical transfers](wilson_static_frames_dec12.md).
The same proof gives
$$
 \boxed{\displaystyle
 \frac{\|T_R\|_N}{\|T_1\|_N}\ge
          1-\frac{\mu_{d,1}+C_J\sqrt\eta\,d^{7/2}}{\beta}.}          \tag{2}
$$
In particular there is no fixed power of $\beta$ lost per step
in this lower estimate, even for the growing separations here.
We prove the signed one-step estimate first.

## 2. A positive kinetic deformation with a prescribed first derivative

Use the [canonical transfer](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
$T=K^{1/2} B K^{1/2}$ in the neutral invariant space,
$B$ the complete Fock times spatial Wilson multiplication and
$K$ the product of normalized crossing kernels
$e^{-\beta E_f}$ with $E_f=1-\operatorname{tr}_{\mathbf2} U_f/2$.
Write $Z_1=\operatorname{Tr} T^N$, $\rho=T^N/Z_1$.
In this section restrict $K$ temporarily to the $d$ indicated
links before projection. On their slice values $X$ write $U(X)$
for the ordered product in the fundamental representation,
acting by multiplication on an extra color doublet. Let
$\operatorname{tr}_2$ here denote the **normalized** trace of
the extra doublet. Then
$$
       H=\operatorname{tr}_2(U^\dagger K U),\qquad
       S=\beta(1-K^{-1/2} H K^{-1/2})
$$
have the following interpretation. $H$ has kernel $K(X,Y)$
times $\operatorname{tr}_2(U(X)^\dagger U(Y))$. Restoring the
temporal site averages gives exactly the marked crossing in
$W_{d,1}$. Thus $S$ in the kinetic centering is its scaled
deficit insertion. It is symmetric on finite harmonic sums.
It need not commute with $K$. All of these scalar gauge operators
commute with the simultaneous site rotations, also when only
these path bonds are acted on. This follows from cancellation at
the internal vertices of the path and the common endpoint
rotations in the two factors of the normalized trace.

Fix a sufficiently small constant $\alpha>0$. On just these
links let $D$ be the product of the ratios
$$
 D_l=\frac{\lambda_l(\beta(1+\alpha/d))}{\lambda_l(\beta)},
 \qquad \lambda_l(x)=2e^{-x}I_{l+1}(x)/x ,
$$
acting at doubled representation label $l$. Here $I_\nu$ is
the modified Bessel function. We will prove
$$
                  \|S D^{-1/2}\|\le C_\alpha d^3,\qquad
                  \operatorname{Tr}(\rho D)\le C_J .                 \tag{3}
$$
For thermal expectations extend by the identity on all other
bonds and on the Fock space. The first bound is before the Gauss
restriction. Write $b=C_\alpha d^3$ for this upper bound. On the
finite harmonic core, for real $z$, put
$$
                     R(z)=1+z S+2z^2 b^2 D .
$$
On any finite joint label cutoff $P$ on the path, compress all
three terms. On its range $S_P=P S P$ obeys $S_P^2\le b^2 D_P$
by (3). Hence
$$
 \begin{aligned}
 R_P(z)&\ge 1+z S_P+2z^2 S_P^2\ge\tfrac78\,1,\\
 \log R_P(z)&\ge 1-R_P(z)^{-1}
                    \ge z S_P-C z^2 S_P^2 .
 \end{aligned}                                                       \tag{4}
$$
Indeed use inverse order on positive matrices and
$1-1/(1+x+2x^2)\ge x-Cx^2$ on the real line, by multiplying
by the positive denominator. The extra term in the deformation
is quadratic. It gives a genuine positive transfer and leaves
the original first derivative intact. After passage to the limit
the scalar crossing kernel divided by the unmarked kernel is
$$
                 1+z F +2z^2 b^2
                    \exp\left(-\frac{\alpha}d
                           \sum_{f\ \mathrm{strip}}\beta E_f\right),
 \qquad F=\beta(1-W_{d,1}).                                          \tag{5}
$$
The scalar in (5) may have either sign. The positivity in (4)
is operator positivity.

## 3. The two bounds in (3)

For $l\ge0$ put $u_l=\min(l^2/\beta,l)$. The
[adjacent Bessel ratios, §4](../wilson_signed_electric_flux/README.md)
give, with absolute positive constants,
$$
       e^{-C\alpha/d+c\alpha u_l/d}\le D_l
               \le e^{C\alpha/d+C\alpha u_l/d}.                    \tag{6}
$$
Indeed
$\partial_x\log\lambda_l(x)=-1+l/x+I_{l+2}(x)/I_{l+1}(x)$,
and the last ratio is between
$\sqrt{1+((l+2)/x)^2}-(l+2)/x$ and the same expression with
$l+3/2$. Use $\sqrt{1+y^2}-1=y^2/(1+\sqrt{1+y^2})$
and integrate on the indicated interval, with $0<\alpha\le1$.
For one bond $\operatorname{Tr}\rho\,e^{c' u_l}\le C_J$ at
some $c'>0$ by [the electric estimate (2)](wilson_thermal_tails_dec12.md),
since $u_l\le C l\log(1+l/\beta)$. Take $\alpha$ sufficiently
small depending on this estimate. Scalar Hölder at exponent $d$
for the commuting label projections proves the thermal part of
(3) without any independence between the bonds.

For each bond write $U_e$ for its matrix multiplication,
$K_e$ for the one-link convolution and
$$
               A_e=K_e^{1/2} U_e K_e^{-1/2}=U_e+\Delta_e .
$$
We use the following one-link bounds. First $U_e$ is unitary
and shifts a harmonic $l$ only to $l\pm1$. For a spectral
projection $P_l$ on the link,
$$
                   \|\Delta_e P_l\|\le C(l+1)/\beta .                \tag{7}
$$
Indeed the two block changes are multiplication by
$\sqrt{\lambda_{l\pm1}/\lambda_l}-1$ after projection of
$U_e P_l$. The adjacent ratio inequalities above give the bound
in both directions, including large $l$. It holds for
$\Delta_e^\dagger P_l$ too by reversing the two blocks.

The partial trace $\operatorname{tr}_2(U_e^\dagger\Delta_e)$
is diagonal in $l$, with scalar
$$
  \frac{(l+2)\sqrt{\lambda_{l+1}/\lambda_l}
             +l\sqrt{\lambda_{l-1}/\lambda_l}}{2(l+1)}-1 ,
                                                                         \tag{8}
$$
omitting the second term at $l=0$. To see this, the kernel of
$\operatorname{tr}_2(U_e^\dagger K_e^{1/2}U_e)$ multiplies the
central square-root convolution by half the fundamental
character. Use $\chi_{1/2}\chi_{l/2}
=\chi_{(l+1)/2}+\chi_{(l-1)/2}$ with negative labels omitted
and the dimension factors in the convolution series.
Expression (8) is bounded in modulus by
$C[\beta^{-1}+(l+1)^2/\beta^2]$. For $l\le\beta$ the two
square roots equal $1\mp l/(2\beta)$ with errors at most
$C(\beta^{-1}+l^2/\beta^2)$, by the ratio bounds and Taylor
expansion on a compact interval. Their weighted first-order
difference costs at most $1/(2\beta)$. For $l>\beta$ use (7).


Now $K^{-1/2} H K^{-1/2}$ is the normalized partial trace of
$(\prod_e A_e)^\dagger\prod_e A_e$ with the original path
ordering. This follows by moving **only** the scalar kinetic
factors on other bonds through a given matrix. Expand each
$A_e=U_e+\Delta_e$. The constant term is one. A term with one
change reduces under the normalized trace to (8) or its adjoint.
The other bonds cancel, since those scalar entries commute with
the entries on the changed bond. No cyclic rearrangement of
operators sharing a bond is needed. By (6) the sum of these
linear terms after right multiplication by $D^{-1/2}$ has norm
at most $C_\alpha d^2/\beta$.

For a term with $k\ge2$ changes, distribute the one-link factors
of $D^{-1/2}$ to their own bonds. For an unchanged bond the
cost is at most $e^{C\alpha/d}$. With $j=1,2$ changes on one
bond the two appearances together cost at most
$$
               e^{C\alpha/d}
                     \big(C_\alpha\sqrt{d/\beta}\big)^j .
$$
Here is a way to separate the factors without paying a color
dimension per unchanged bond. Commute half of the exponent of
the individual weight $D_l^{-1/2}$ to each changed appearance
when there are two, or all of it to the unique change when
there is one. Moving the scalar past an occurrence on that
bond can shift its argument by at most one. Formally split
the right occurrence on each **changed** bond into its two
harmonic shifts. Through that shift use the corresponding
shifted diagonal factor. The bound needed for either changed
occurrence is a constant times
$$
             \sup_{l\ge0}\frac{l+2}{\beta}
                     e^{-c\alpha u_l/(4d)}
                  \le C_\alpha\sqrt{d/\beta},
$$
since $d\le\beta$. A unit shift of $l$ changes $u_l$ by at most
a constant. The two shift blocks and their possible adjoints
give at most a fixed factor per change. Leave all matrices
on the same two-dimensional color space in order, using
operator norms and the norm-one partial trace. The total
contribution from these terms is at most
$$
  C\sum_{\substack{2\le k\le2d\\\mathrm{expansion}}}
       \binom{2d}{k}(C_\alpha\sqrt{d/\beta})^k
                 \le C_\alpha d^3/\beta,
$$
by $d^{3/2}/\sqrt\beta\le1$. Multiply by $\beta$ to prove the
first part of (3).

## 4. The pressure derivative inequality

Along each spatial line in direction $i$, take $\lfloor N/d\rfloor$
consecutive paths of length $d$ with disjoint bonds, leaving
the last remainder. Use the same list on every time transition.
There are $q=N^3\lfloor N/d\rfloor$ strips over all gaps, so
$V/(2d)\le q\le V/d$. On a transition take the product
$\mathcal R$ of the corresponding $R(z)$, initially with each
factor compressed to a finite cutoff on its own links and extended
by one outside that cutoff. They commute since their bonds are
disjoint. Their endpoints may meet. They preserve the full Gauss
space. For bounded positive $\mathcal R$ so obtained,
$$
 \log\frac{\operatorname{Tr}
              (T^{1/2}\mathcal R T^{1/2})^N}{Z_1}
                 \ge N\operatorname{Tr}(\rho\log\mathcal R).         \tag{9}
$$
In fact the trace of the power dominates the sum of the
$N$th powers of the diagonal in a $T$ eigenbasis, by scalar
Jensen on the spectral measures. Divide by $Z_1$ and apply
Jensen twice to the log, first over eigenstates and then to
each diagonal of $\mathcal R$.

Let the link cutoffs tend to infinity. The trace on the left
can equivalently use the spatial-centered operator
$B^{1/2} K^{1/2}\mathcal R K^{1/2} B^{1/2}$ by cycling factors.
Here $K$ again means the entire kinetic convolution. On a path
the middle product converges in trace norm. Indeed the
uncompressed terms are $K$, $\beta(K-H)$ and the
increased-coupling convolution times scalar constants. Each is
trace class, and the cutoffs commute with $K$. Tensoring the
finite list at fixed volume, sandwiching by $B^{1/2}$ and
projecting preserve convergence. Thus the limiting numerator,
denoted $Z(z)$, is exactly the original oriented integral
times the product of the marks (5) inside that integral.
The first-order terms on the right of (9) converge by the
same trace argument with a single changed transition. Each
gives $\langle F\rangle_m$ by translations. The quadratic
cost in (4) is bounded at all cutoffs by $C z^2 b^2$ per path,
by (3) and $S_P^2\le b^2 D_P$. Consequently
$$
  \log\frac{Z(z)}{Z_1}
       \ge q\big[z\langle F\rangle_m-C_J z^2 d^6\big].              \tag{10}
$$
This passage uses no unbounded inverse outside finite harmonic
sums. In particular $Z(z)>0$ for the real parameters considered.

## 5. The upper comparison with prescribed strips

We give the details for $|z|=\sqrt\eta\,d^{-5/2}$.
For a face put $X_f=\beta E_f$ and for a fixed large constant
$A_0$ set $h=A_0(1+\log\beta)$,
$H_h=\sum_{f\ \mathrm{faces}}X_f\mathbf1_{\{X_f\ge h\}}$.
The ordered strip filling and the chord inequality give
$0\le F\le d\sum_{f\ \mathrm{strip}} X_f$. On a strip with no
face above this threshold, $|z|F\le |z|d^2 h<1/2$ eventually.
On any other strip the sum of all $X_f$ is at most $d$ times
its sum over $X_f\ge h$. Taking absolute values of the product
in (5) therefore gives the upper bound
$$
 \exp\left(z\sum_{\mathrm{strips}}F+2q z^2 b^2+
                                     2|z|d^2 H_h\right).
$$
Indeed on the second kind of strip one can always replace $zF$
by $|z|F$ at that cost. Distinct strips use distinct faces.

Use [the same-mass comparison (1), (5)](thermal_mass_response_dec12.md)
to bound the absolute physical integral in units of $Z_1$.
On the shell $\sum X_f\le A'V$ this costs $C_J V\eta$ in
log beyond the pure probability. Alternatively this follows from
[the fieldwise clipping (2)](transported_resolvent_dec12.md)
at $\beta^{-1}$ and the same-mass lower bound. Off this shell
the product is at most $\exp(C V+\sum X_f/4)$ by the preceding
display. The [pure shell argument](electric_thermal_law_dec12.md)
gives an omitted cost at most $e^{-V}$ in original units on
increasing $A'$, also after centering by $z q\mu_{d,1}$ since
$|z| q\mu_{d,1}\le C V$. In the pure upper comparison separate
$H_h$ by Cauchy–Schwarz. By [the pure estimate (4)](overlap_physical_tails_dec12.md),
also valid with trivial collar by its same character and transfer
proof, its extra log cost is at most $C V\eta$ by choosing $A_0$
large, since $4|z|d^2\le1/8$ eventually.

For the remaining pure factor, write $P$ for the periodic curl
projection on one color and $A$ for the matrix of the $q$
oriented strip fillings as rows on the positive faces. The
Gaussian mean per strip is $\mu_{d,1}$, by
[the curl calculation (5)](creutz_response_dec12.md). To verify
the displayed expression in (1), put $a_\nu=4\sin^2(k_\nu/2)$.
The Fourier variance of one color on the filling is the periodic
average, omitting zero, of
$$
 \left|\sum_{\substack{0\le j<d\\\mathrm{path\ steps}}}
                   e^{ij k_i}\right|^2
                   \frac{a_i+a_0}{\sum_{\nu\ \mathrm{axes}}a_\nu},
$$
where axis zero is time. Average $a_0$ over the three transverse
choices, and multiply by $3/2$ for the colors and half the
squared chord. Orthogonality gives the term $d/2$ with the
omitted zero corrected by $-d^2/(2V)$. The remaining term
uses $a_i|\sum_j e^{ij k_i}|^2=|e^{id k_i}-1|^2$.
Its absolute upper bound follows by summing the reciprocal
symbol on four-dimensional shells.

For $v=2z$ the required estimate under the pure probability is
$$
 \frac1V\log\mathbb E_{\rm g}
   \exp\left[v\left(\sum_{\mathrm{strips}}F-q\mu_{d,1}\right)\right]
 \le C\left(\eta+|v|d^3/\ell+v^2d\right).                           \tag{11}
$$
Here the rows are prescribed and sparse, so we check the
translation step. Use the open product partition of
[the Creutz comparison (2)–(6)](creutz_response_dec12.md),
with sides in $[\ell,2\ell]$. Translate the partition uniformly.
Each strip is internal with the same probability
$\theta=1-O(d/\ell)$, by the fixed shape. Write the uncentered
sum as the average of the internal sums divided by $\theta$.
Apply convexity of the exponential with the **center also inside**
this average, centering each internal sum by its own number of
rows times $\mu_{d,1}$. This gives exactly the desired center
after averaging, whether or not the internal row counts vary.

On a bad box the tilted energy changes by at most the fraction
$|v|d/\theta$ since the strips share no faces. On a good box
the linearized squared curl reading $Y$ satisfies
$|F-Y|\le C(Y+d^4)/\ell$ by the same product expansion on
$2d+2$ links. The scalar error over all the rows thus costs
$C|v| Vd^3/\ell$. The disjoint fillings give $\|A\|^2=d$,
also an upper bound on each restriction. The change in the
one-color trace of $A_{\rm int}^* A_{\rm int}$ from the periodic
to the open projection is therefore bounded by $C Vd/\ell$
by the rank estimate there. On the periodic projection each
retained diagonal has exactly the same mean by translation.
The open projected matrix has trace at most $q d\le V$ by
contraction, hence trace of its square at most $Vd$. The
Gaussian log determinant remainder costs $C V v^2 d$ since
$|v|d/\theta\to0$. The relative precision and bad-box errors
cost $C V\eta$ just as in that proof, since $|v|d/\theta$
is small and the trace per box is at most its internal strip
count times $d$, bounded by a constant times its volume.
This proves (11) with both signs.

Combining (10) and (11), and dividing by $q|z|$, yields
$$
 |\langle F\rangle_m-\mu_{d,1}|
 \le C_J\left(\frac{d\eta}{|z|}+|z|d^6+\frac{d^4}{\ell}
                         +|z|d^2\right)
 \le C'_J\sqrt\eta\,d^{7/2}.
$$
The relative error divided by $d$ tends to zero since
$\eta d^5\to0$. This proves the first line of (1).


## 6. Unmodified propagation through any number of steps

Use the spatial-centered transfers $T'_1,T'_R$ with the same
nonzero eigenvalues as $T_1,T_R$. The multiplication $Q$
by the spatial path matrix maps the neutral space to the two
static endpoints with the normalized matrix inner product
$\operatorname{tr}_2(X^\dagger Y)$. It is isometric and acts
trivially on the full Fock state. As in
[the two-endpoint calculation (3)](../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md),
$$
 \langle W_{d,t}\rangle_m=
 \frac{\operatorname{Tr}
       ((T'_1)^{N-t}Q^\dagger(T'_R)^t Q)}{Z_1}.                       \tag{12}
$$
Here use Wilson fermions throughout. Inserting Haar projections
gives the endpoint transports on all $t$ transitions. $Q$
intertwines the site actions and commutes with the common
$B^{1/2}$, including its canonical Fock part. The inserted
matrices have no spin sign. The full ordinary Fock trace
retains the original time seam. This gives (12) for the signed
law, including $t=N$ by cycling the charged trace with $Q Q^\dagger$.

The energy-basis argument of
[the static interval (4)](wilson_clifford_static_dec12.md)
now makes (12) the $t$th moment of a nonnegative ratio with
first moment $\langle W_{d,1}\rangle_m$. Jensen gives (1),
and Hölder at $t=1$ gives (2). For the last inequality of
(1) use $\mu_{d,1}\le C d$ and $1-y\ge e^{-2y}$ on
$0\le y\le1/2$.

If $m\ge0$, or in either [strict signed comparison regime
(1)](physical_1212/signed_radius.md), we also have
$$
 \frac{\|T_R\|_N}{\|T_1\|_N}\le(4Z_{\rm abs}/Z_1)^{1/N},\qquad
 \langle W_{d,t}\rangle_m\le Z_{\rm abs}/Z_1 .
$$
Here $Z_{\rm abs}$ integrates the absolute vacuum Pfaffian.
Indeed the two endpoint characters have product bounded by four,
and each normalized loop trace is bounded by one at each field.
The absolute ratio is one on the nonnegative interval and is
bounded by $1+2E$ with the exponentially small $E$ of the
cited comparison in its stated regimes. Thus the original
expectation tends uniformly to one for $td/\beta\to0$ there.
For other signed masses the lower bounds (1)–(2) remain valid
without an assertion that the signed expectation is at most one.
The width-one deformation and propagation do not fix a
renormalization of a physical static line or tune the Ward mass.

[Finite checks](check_wilson_time_strip_dec12.py) exercise
the normalized trace, harmonic shifts, kinetic deformation,
sparse pressure and temporal reconstruction.
