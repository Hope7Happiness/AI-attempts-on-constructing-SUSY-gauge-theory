# Independent technical review: overlap fourth-response majorant test

Issue #305, adjoint overlap C14/C15/C18.

Human operator: Li Botao. AI derivation and finite diagnostics: OpenAI Codex GPT-6 /root. Reviewer: OpenAI Codex GPT-6 /root/scope.

## Verdict

The majorant test is accepted conditionally on the finite hard-jet and fractional-fiber inputs. The semialgebraic volume construction gives a finite real decision procedure for local integrability of the hard quotient, and the extra factor $G=J_0^{-1}$ supplies the endpoint integrability that was missing from a direct $F$-only argument. The resulting fourth-response statement is a cutoff-dependent $C^{4,\alpha}$ conclusion for the unnormalized integrated variance on passing fibers, with some $\alpha>0$.

No fatal internal contradiction was found. The test does not decide whether a given full-lattice prescription passes without carrying out its finite semialgebraic calculation. Its constants and Hölder exponent may depend on the cutoff and prescription. The actual physical variance is controlled by the majorant only in the stated direction: failure of the majorant test does not imply divergence of a specified moving reading, because its conditional-mean difference can vanish.

## Immutable pins

Input main: `160addf3f62372f35f9bef81ad3b6382faa6ed7f`.

Reviewed proof commit: `97d07cf9efe6aa11e6736de3118843f85bee7a00`.

Parent: `51554d4525fe24f434837b03d27c79c575288de7`.

Reviewed tree: `b82db355d99db14dfe152930233389931b16514a`.

The target commit adds only the proof and its checker. `git diff --check` against the parent and input main is clean.

$$
\begin{array}{c|c}
\text{object}&\text{blob}\\ \hline
\texttt{overlap\_majorant\_test\_dec13.md}&\texttt{3309da2d374cd05c7c7c9ef92bb45dedbba7e270}\\
\texttt{check\_overlap\_majorant\_test\_dec13.py}&\texttt{e839c26cda39f0f5e70bcefe4f9cd9dca365407b}
\end{array}
$$

## Dependency pins

$$
\begin{array}{c|c}
\text{dependency}&\text{blob}\\ \hline
\texttt{overlap\_hard\_jets\_dec13.md}&\texttt{b7e0a41127edc8aa2d41653fb5dc53826eb0e506}\\
\texttt{overlap\_fractional\_fibers\_dec13.md}&\texttt{bd683fe679ea957933f596c60816f7427e81fba2}\\
\texttt{overlap\_fourth\_response\_dec13.md}&\texttt{4f7fa838ded65a7e19e92a4ebf1567b3e84b1313}\\
\texttt{overlap\_coefficient\_laws\_dec13.md}&\texttt{cfe0608166ac0852715f81b19fdab8077ea3b58b}\\
\texttt{gauge\_weight.md}&\texttt{b48862a87ad76d1e70707bb647f582671a73238f}\\
\texttt{uv20\_exact\_blocking.md}&\texttt{f1c9be16f985bef85869c7c86f04981537aa3ca4}
\end{array}
$$

## Checker replay

The pinned checker was extracted from the reviewed commit and run with isolated Python. It returned:

    Overlap majorant test: 43229 exact assertions passed

The checks cover sign-pattern recovery, recursive box volumes, the extra $G$ exponent, denominator bounds, fractional response powers, and the choice of a positive response exponent. They do not certify the analytic hard-jet construction, the semialgebraic quantifier-elimination implementation for a full lattice, or the physical gauge integral.

## Semialgebraic domain and volume argument

At fixed cutoff, positivity of the gauge weight is determined by the compact-support conditions of the bump convolution. The Wilson exponential is strictly positive and does not change this support. Unit-quaternion multiplication, inversion, solved links, and the finite hard-jet graph are polynomial or semialgebraic operations. Therefore the open support set $U$ and the graph of

$$
F=\frac{J_1^2}{J_0}
$$

on $U\cap\{J_0>0\}$ are semialgebraic. The actual gauge density need not be semialgebraic; only the support and the hard-jet test require that property.

Let $d(y)$ be the Euclidean distance from $y$ to the complement of $U$, clipped at one. Flatness of every derivative of the bump at its support boundary gives, for every integer $l>0$,

$$
\rho(y)\le C_l d(y)^l,
$$

where $\rho(y)$ is the maximum gauge density over the hard fiber. This remains valid after the Wilson exponential and finite product rule, since they multiply the flat bump factors by smooth bounded functions at the fixed cutoff.

The recursive quantity $M(E)$ is a weak-section majorant: at each coordinate it takes the supremum of a threshold times the majorant of the corresponding section-threshold set. The induction gives

$$
M(E)\le |E|\le C_{n,\eta}M(E)^{1-\eta},
\qquad 0<\eta<1.
$$

The lower inequality follows from the layer representation. The upper inequality follows by applying the inductive estimate to the threshold sets and integrating the resulting weak bound; the loss $\eta$ absorbs the logarithmic endpoint.

Because section lengths, root orderings, endpoint tests, and suprema are definable by real polynomial sign conditions, $M(E)$ is semialgebraic in its parameters. The limit test

$$
\forall\,0<r\le1,\qquad
\lim_{t\to\infty}tM(E_{r,t})=0
$$

is therefore a finite first-order real statement after quantifier elimination. It is equivalent to local integrability of $F$ inside $U$: compact subsets of $U$ have $d(y)\ge r$, while the converse uses the vanishing tail on each compact subset.

## Extra $G$ factor and endpoint improvement

The hard-jet comparison gives, for every $\epsilon>0$,

$$
c_\epsilon\rho^{1+2\epsilon}F
\le\frac{z_1^2}{z_0}
\le C_\epsilon\rho^{1-\epsilon}F
$$

on $\{z_0>0\}$. Thus finiteness of the uncentered majorant is equivalent to local integrability of $F$ in the open support.

The semialgebraic tail argument upgrades the test to a power estimate on every set $\{d\ge r\}$:

$$
\int_{\{d\ge r\}}F^q\,dy\le C r^{-L'}
$$

for some $q>1$ and finite $L'$. The flatness estimate for $\rho$ then makes $\rho^{1/2}F^q$ integrable on all of $U$ after summing dyadic distance shells.

The remaining endpoint obstruction is $J_0^{-1}$. On $U\cap\{J_0>0\}$ put

$$
G=\frac1{J_0},
$$

and set $G=0$ elsewhere. Since $J_0$ is finite and positive at every point of this set, the decreasing semialgebraic tails of $G$ have vanishing volume. The same root-order argument gives a polynomial tail, hence $G\in L^\lambda$ for some $\lambda>0$.

With a sufficiently small $\gamma>0$, the hard-jet upper bound is

$$
\frac{z_1^{2+\gamma}}{z_0^{1+\gamma}}
\le C\rho^{1/2}F^{1+\gamma/2}G^{\gamma/2}.
$$

Choosing $q$ and $\lambda$ so that

$$
\frac{1+\gamma/2}{q}+\frac{\gamma}{2\lambda}<1
$$

allows Hölder with measure $\rho^{1/2}dy$. This proves condition 3 from condition 2. Hölder with the finite measure $z_0dy$ proves condition 1 from condition 3. The three conditions are therefore equivalent.

My independent exact replay of recursive section bounds, monomial endpoint exponents, and the response inequalities passed 68,350 assertions.

## Analytic-response implications

On a passing prescription, the fourth-response completion has loss $I$ equal to the uncentered squared conditional-mean contribution. The finite majorant test gives $I<\infty$. For complex mass $\zeta$ in sectors of angle at most $\pi/(24V)$ around the real rays, the positive coefficient laws imply

$$
\left|1+\sum_{j\ge1}\zeta^{2j}\frac{z_j}{z_0}\right|
\ge\frac12\left(1+\sum_{j\ge1}|\zeta|^{2j}\frac{z_j}{z_0}\right).
$$

The sector angle works because $j\le3V$, so every phase $\zeta^{2j}$ has real part at least one half after the stated angular restriction. The fractional-fiber input supplies an $L^{1+\delta}$ bound for the total ratio

$$
R=\sum_{j\ge1}\frac{z_j}{z_0}.
$$

The remainder of the centered numerator is bounded by the higher-mark sum $B$. Its squared contribution is controlled by $B^{1+\delta}$, while the first marked term is controlled by the finite $L^{2+\gamma}$ norm furnished by condition 3. The cross terms therefore have a positive extra power of $|\zeta|$.

The replacement of the sector denominator by one uses

$$
\left|\frac1Z-1\right|\le C\min(1,|\zeta|^2R).
$$

For $0<\theta<1$, Hölder is applicable when

$$
\frac{2}{2+\gamma}+\frac{\theta}{1+\delta}<1.
$$

This gives a remainder exponent strictly larger than four. Cauchy bounds on the punctured sectors and real difference quotients then yield, for some $\alpha>0$ and every fixed derivative order $l$,

$$
\left|\partial_m^l\left[
V(m^2;f_m)-\sum_{n=0}^{4}m^nD_n+m^4I
\right]\right|
\le C_l|m|^{4+\alpha-l}.
$$

Thus the unnormalized integrated variance is $C^4$ at zero with a locally Hölder fourth derivative of exponent $\alpha$, at the fixed cutoff and for a passing prescription. If $P_0>0$, analytic division gives the corresponding normalized statement.

## Separate physical status

The majorant result is not a physical source-to-vacuum theorem. It does not establish that a prescribed full-lattice $W$ passes the semialgebraic test, does not provide a cutoff-uniform $\gamma$, $\delta$, or $\alpha$, and does not control the complementary fibers. A failing majorant test does not imply divergence of the actual moving-reading variance, because the squared conditional-mean difference may vanish. No interacting continuum limit, uniform massless source bound, or completion of C14/C18 follows.

The accepted claim is precisely a finite-cutoff, prescription-dependent decision procedure for the uncentered majorant, together with the stated conditional analytic regularity on passing prescriptions. No score is assigned.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
