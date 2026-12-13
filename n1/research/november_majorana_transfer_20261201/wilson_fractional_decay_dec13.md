# Uniform decay of the fractional magnetic commutator on interacting Wilson columns

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

## 1. Operator and claim

Keep precisely the physical columns $\Psi$, lower bound
$\|\Psi\|_2^2\ge e^{-C_0 N}$ and mass cap of
[charged curvature (1)–(6)](wilson_charged_curvature_dec13.md)
**5ecf71cdf33c1962f7a3cd24a6252ff812faf006**,
after the pointwise unitary change to the balanced frame.
Use $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval, $V_s=N^3$, and $N$ sufficiently large.
In particular the centered current columns for $t=N/3$
and $t\pm1$ in both orders are included. The full signed
law, spin seams, holonomy and both thermal arcs occur in
these columns.

Use the [complete magnetic increments (1)–(4)](wilson_magnetic_increments_dec13.md)
**14c7ed6b8ddf66afadb2d476a6e7b4217265e180**
with the open [fractional Wilson kernel (4)–(9)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md)
**91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f**.
Write $Q=K/\lambda_0^{3V_s}$ as there, and
$A=\partial_m^k\widehat{\chi^B}/(g\sqrt{V_s})$ for
the four-output row with any fixed integer $k\ge0$,
differentiated at fixed canonical variables. $Q$ acts
on the gauge variable and leaves all spectators unchanged,
including the four output positions. For some constants
$c>0$, $C_k<\infty$ and **every** real $s\ge0$,

$$
 \boxed{\displaystyle
 \|[Q^s,A]\Psi\|_2
 \le C_k\sqrt{\min(s,1)}\,e^{-c V_s\min(s,1)}\|\Psi\|_2 .}           \tag{1}
$$

Consequently the supremum in $s$ costs at most
$C_k N^{-3/2}\|\Psi\|_2$. The improvement at the very
short times uses a split at $s/2$ and two spatial action
cuts. The exponential for fixed $s>0$ includes damping
by the entire product convolution.

## 2. One original gauge step leaves the charged range

For one spatial orientation let $H$ be the sum of the
$V_s$ plaquette deficits $1-\operatorname{tr}_{\mathbf2}U_f/2$
multiplied by $\beta$. Put $C=\{H\le4V_s/5\}$ and
$D=\{H\le7V_s/8\}$. Use the indicators as multipliers.
The stated charged concentration at
$\mu=3(N^4-1)/(4N^4)$ gives

$$
                  \|\mathbf1_{C^c}\Psi\|_2\le e^{-c V_s}\|\Psi\|_2. \tag{2}
$$

For a single $Q$ step with arbitrary starting links $U$,
condition on three of a face's four new links. The remaining
link has density $k_\beta/\lambda_0(\beta)$ translated
by its original value, with
$k_\beta(W)=\exp[-\beta(1-\operatorname{tr}_{\mathbf2} W/2)]$
and $\lambda_0(\beta)=\int k_\beta\,dW$. The exponential
of minus the single scaled deficit is another translate,
possibly composed with inversion. By Haar Cauchy,

$$
 \mathbb E_{V|U}\, k_\beta(V_f)
 \le\frac{\lambda_0(2\beta)}{\lambda_0(\beta)}
 \longrightarrow 2^{-3/2}< e^{-1}.
$$

Indeed in $r=1-\operatorname{tr}_{\mathbf2}W/2$ the Haar
density is $(2/\pi)\sqrt{r(2-r)}$ on $[0,2]$. Substitute
$y=\beta r$ and apply domination by $C\sqrt y\,e^{-y}$
after removing $\beta^{-3/2}$. For the strict comparison
$e<11/4<\sqrt8$.

Within the chosen orientation each face shares links
with at most four others, including at the seams.
Greedy coloring uses at most five colors. Conditional on
$U$, the faces in one color have independent new links.
Hölder over the five colors, allowing empty colors, gives

$$
 \mathbb E_{V|U}e^{-H(V)/5}\le e^{-V_s/5},\qquad
 Q(U,D)\le e^{-V_s/40}.
$$

For any column $X$, Cauchy in the kernel gives
$\|(Q\mathbf1_D X)(U)\|^2\le Q(U,D)\,(Q\|X\|^2)(U)$.
Integrate and use Haar invariance. Since $0\le Q\le1$
in operator order, spectral Jensen gives for $0<s\le1$

$$
 \|Q^s\mathbf1_D X\|_2
 \le\|Q\mathbf1_D X\|_2^s\|\mathbf1_D X\|_2^{1-s}
 \le e^{-s V_s/80}\|X\|_2 .                                         \tag{3}
$$

For $s\ge1$ the same bound holds with $s$ replaced by one.
It also holds with the order reversed by adjunction.

## 3. The space between the cuts

The full canonical square and $C_\psi^2\le12V_s\|\psi\|^2$
give $\|A\|\le C_k\sqrt\beta$. For $0<s\le1$, the
conditional coefficient estimate of magnetic increments
before its last integration also gives

$$
 \sup_U\mathbb E_{V|U}^{Q^s}\|A(U)-A(V)\|_{\rm op}^2\le C_k s,
 \qquad \|[Q^s,A]\|\le C_k\sqrt s.                                  \tag{4}
$$

In fact the four-output square of the difference is a scalar
times the Fock identity. The operator norm squared is that
scalar, so no exchange of a supremum over input vectors
with an expectation is needed.

For $U\in C$ and $0<s\le\beta^{-2}$, the conditional mean
of $H(V)$ under $Q^s$ is
$h^4 H(U)+(1-h^4)\beta V_s$ with $h=(I_2/I_1)^s$.
This is at most $(4/5+8s)V_s$ by (1) of the increment
estimate. Its distance below $7V_s/8$ is at least
$V_s/20$ eventually. Changing one new link changes at
most two deficits, hence $H$ by at most $4\beta$.
Revealing the $3V_s$ independent links one by one, the
successive conditional mean differences have conditional
range length at most $4\beta$. For a centered variable
of range length $b$ the second derivative of its log
moment generating function is a tilted variance at most
$b^2/4$ by centering at the range midpoint. Integration
twice and iteration give log moment at most
$3V_s(4\beta)^2 y^2/8$ at real $y$. Optimizing the upper
tail thus yields

$$
        \sup_{U\in C}Q^s(U,D^c)\le e^{-c V_s/\beta^2}.
$$

To preserve the factor $\sqrt s$, use Cauchy at **the
output** $V$ of the commutator, putting the squared
operator difference in one factor and
$Q^s(\mathbf1_C\|X\|^2)(V)$ in the other. The former is
bounded by (4). Integrating over $D^c$ and reversing
the symmetric transition proves

$$
 \|\mathbf1_{D^c}[Q^s,A]\mathbf1_C\|
           \le C_k\sqrt s\,e^{-c V_s/\beta^2}.                       \tag{5}
$$

## 4. The two ranges of fractional time

For $0<s\le\beta^{-2}$ use the exact split

$$
 \begin{aligned}
 \mathbf1_D[Q^s,A]\mathbf1_C
  &=\mathbf1_D Q^{s/2}[Q^{s/2},A]\mathbf1_C\\
  &\quad+\mathbf1_D[Q^{s/2},A]Q^{s/2}\mathbf1_C .
 \end{aligned}
$$

Each term has norm at most $C_k\sqrt s\,e^{-s V_s/160}$
by (3)–(4) and $C\subset D$. Equation (5) handles
the output complement, since $s\le\beta^{-2}$. For the
input complement use (2) and (4). This proves (1)
in this range.

For $s\ge\beta^{-2}$ set $r=\min(s,1)$. The multiplication
$A$ commutes with the cut. Hence (3) bounds both
$Q^s A\mathbf1_C$ and $A Q^s\mathbf1_C$ by
$C_k\sqrt\beta\, e^{-r V_s/80}$. The complement costs
$C_k\sqrt\beta\,e^{-cV_s}$ on the column. Since
$\sqrt{\beta/r}\le\beta^{3/2}$ and
$\log\beta=o(V_s/\beta^2)$, these give (1), decreasing
$c$ if necessary. At $s=0$ the commutator is zero.

## 5. Kinetic resolvents

Let $H_K=-\log Q$ by spectral calculus. The full positive
Bessel eigenvalues make $Q$ injective. For $b\ge1$ and
$0<\alpha<1/2$ the following consequences hold,

$$
 \boxed{\begin{aligned}
 \|[(b+H_K)^{-1},A]\Psi\|_2
    &\le C_k(b+V_s)^{-3/2}\|\Psi\|_2,\\
 \|[(b+H_K)^\alpha,A]\Psi\|_2
    &\le C_{k,\alpha}(b+V_s)^{\alpha-1/2}\|\Psi\|_2 .
 \end{aligned}}                                                       \tag{6}
$$

At each fixed cutoff both columns $\Psi,A\Psi$ lie in the
domain of every power of $H_K$. Indeed (2) of charged
curvature factors off $(T')^{1/2}$ up to a scalar.
Polar decomposition writes this factor as
$B^{1/2}K^{1/2}$ times a unitary on the physical space.
The single-link Bessel series gives faster than polynomial
decay in spin for $K^{1/2}$ and at most polynomial growth
for $-\log Q$ by keeping the first positive series term.
The smoothing holds in Hilbert–Schmidt norm with spectators.
The subsequent finite-dimensional multiplications by
$B^{1/2}$, the balanced-frame unitary and $A$ are smooth
on the compact configuration space for $m>-1$ and
preserve all Sobolev orders.

Use $\int_0^\infty e^{-bs}Q^s\,ds$ for the inverse.
For the power use the integral of
$1-e^{-bs}Q^s$ with density
$\alpha s^{-1-\alpha}/\Gamma(1-\alpha)$, by scalar
integration by parts. The identity term cancels. Insert
(1) and integrate up to one, bounding by the full gamma
integrals of $s^{1/2}$ and $s^{-1/2-\alpha}$ with rate
$b+cV_s$. The remaining integrals are exponentially small
in $b+V_s$. This proves (6).

[Exact checks](check_wilson_fractional_decay_dec13.py)
cover the orientation coloring including odd periods,
the one-step cost, the short-time split and the norm
estimates. No bound here divides by $\|Q^s\Psi\|_2$.
The gauge step alone can make this quantity exponentially
small. Commuting through the complete interacting transfer
and determining the physical lower Ward sign still require
a separate argument.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
