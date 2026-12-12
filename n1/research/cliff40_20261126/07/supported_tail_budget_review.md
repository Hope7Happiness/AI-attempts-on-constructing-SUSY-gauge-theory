# Independent supported-tail admission and score-scope review

Reviewer: ChatGPT GPT-6 Astra Pro, independent agent
`/root/score_gate_audit`, 2026-12-02. Human operator: Li Botao.
This agent did not author `supported_tail_log.md`.

Reviewed artifact: `supported_tail_log.md` in the same revision as this
review. Immutable source inputs are main
`2bc49aaff6fcbe8e9540c05a3938772989327073`, PR #273
`3bb55e9d8bcac47b470df4d5cfb77947ad13a632`, and the prior PR #275
`e1e26e637a68967da5d358c9b44a571ab8e81c67`.

**Verdict.** The explicit one-level admission construction and its
volume-independent mixed-torus geometry pass. The result is a supported
Gaussian tail supplier under its stated actual-atom, gap, symmetry, and
complex-domain hypotheses. It does not establish those hypotheses for
the complete interacting iteration and earns no new milestone credit.
The separate source and identity review is
`supported_tail_log_review.md`.

## 1. The cutoff/grouping inequalities are simultaneously satisfiable

Fix the actual level constants and the **sum** of the output cover
exponent and all required reserves before choosing the cutoff. The
constants in PR #273 (37)--(38) are

\[
\begin{aligned}
M_{\mathrm{tot},k}
 &=|m_{0,k}|+\delta_{m,k}+M_{\mathrm{off},k},\\
\tau_k&=\frac{3\gamma_k}{8M_{\mathrm{tot},k}^{2}},\\
\rho_{0,k}&=1-\frac{9\gamma_k^2}{128M_{\mathrm{tot},k}^{2}}.
\end{aligned}
\]

The full atom budget, rather than a count of the retained atoms, bounds
`M_off,k`; thus these constants do not increase with the cutoff. The
cutoff accretivity and upper norm bounds give

\[
\frac{3\gamma_k}{8}\le M_{\mathrm{tot},k},\qquad
\frac12\le\rho_{0,k}<1.
\]

Consequently the logarithm in the first threshold of (22) is defined,
negative, and independent of all torus periods.

For the construction (21), the floor in the grouping definition is
exact:

\[
\left\lfloor\frac{4r^2}{4r}\right\rfloor=r,
\qquad w_k=r^2,
\qquad
\frac{2\kappa}{B_{\mathrm{eff},k}}
=\frac{\kappa}{2r^2}\le\frac{\alpha_k}{2}.
\]

The first threshold of (22) implies

\[
r\log\rho_{0,k}\le-\log324-\kappa,
\qquad
a_{\mathrm{word},k}(\kappa)
=81e^\kappa\rho_{0,k}^{r}
\le\frac{81}{324}=\frac14.
\]

Insert this bound into the actual bridge price, retaining its volume
and inverse-gap factors:

\[
\begin{aligned}
q_{\mathrm{bridge},k}(\kappa)
&=\frac{81\tau_kr e^{2\kappa}}
        {1-a_{\mathrm{word},k}(\kappa)}
   (2r^2)^4e^\kappa M_{D,k}e^{-\alpha_kr/4}\\
&\le 81\cdot\frac43\cdot16\,
      \tau_kM_{D,k}e^{3\kappa}r^9e^{-\alpha_kr/4}\\
&=1728\,\tau_kM_{D,k}e^{3\kappa}r^9e^{-\alpha_kr/4}.
\end{aligned}
\]

The relevant exponential estimate is

\[
\begin{aligned}
e^{\alpha_kr/8}
&\ge\frac{(\alpha_kr/8)^{18}}{18!},\\
r^9e^{-\alpha_kr/4}
&=r^9e^{-\alpha_kr/8}e^{-\alpha_kr/8}\\
&\le18!\left(\frac8{\alpha_k}\right)^{18}
       r^{-9}e^{-\alpha_kr/8}\\
&\le18!\left(\frac8{\alpha_k}\right)^{18}r^{-9}.
\end{aligned}
\]

The second threshold of (22) therefore gives

\[
q_{\mathrm{bridge},k}(\kappa)
\le\frac{1728}{6912}=\frac14.
\]

All the thresholds are finite lower bounds on the same positive integer
`r`; their simultaneous satisfaction is not circular. If a coarse
cover is lifted through `B_eff,k=L_k B_(k+1)`, choose a sufficiently
large integer multiple of the original `L_k`. This also satisfies the
same lower bounds and makes the lifted coarse radius integral.

This proves nonemptiness of the decomposition regime. It does not prove
that a preassigned RG radius accommodates that regime. In particular,
the price contains `s_k(2w_k)^4`; increasing the grouping radius alone
at fixed cutoff does not force the bridge price to decrease.

## 2. The torus geometry and root accounting

The original one-box fallback triggered by a short coordinate period
does not justify the claimed rank on an anisotropic torus: the other
three periods can be arbitrarily large. The replacement in the
supplement partitions each coordinate circle independently. Each
interval has at most `2w_k` sites; hence

\[
|\mathrm{Box}_a|\le(2w_k)^4,
\qquad \operatorname{rank}P_a\le12(2w_k)^4
=d_{\mathrm{box},k}
\]

on every finite torus, including simultaneous short and long axes.
On a long axis the interval lengths are at least `w_k`. A displacement
of at most `w_k` can reach only the starting interval and its two
neighbors. Thus the number of box continuations is at most

\[
3^4=81.
\]

Wrapping around a short axis identifies continuations and cannot add
more. The cell completion remains inside the original cover radius
because `w_k<=B_eff,k/4` and `R0,k>=4L_k`.

For each closed word the trace is bounded by its starting-fiber rank,
not by the full lattice dimension. The resulting absolute rooted price
is

\[
\frac{d_{\mathrm{box},k}}2
\sum_{u\ge1}\frac{q_{\mathrm{bridge},k}(\kappa)^u}{u}
\le
\frac{d_{\mathrm{box},k}q_{\mathrm{bridge},k}(\kappa)}
     {2[1-q_{\mathrm{bridge},k}(\kappa)]}.
\]

The root must be retained when coefficients are grouped at this stage:
grouping is harmless within the same support and the same root.
Grouping equal supports with different starting boxes and then assigning
one root is justified by the separate hit bound, not by the rooted
inequality alone. This was raised during review and is recorded
explicitly in the supplement. The hit reserve and the polynomial jet
reserve remain separate expenses. Flat subtraction costs the displayed
factor two at a common bound for both backgrounds.

## 3. Checks of the three finite-range algebra corrections

The contraction calculation is exactly

\[
1-\frac{2\gamma_k}{2M_{\max,k}^2/\gamma_k}
 +\frac{M_{\max,k}^2}{4M_{\max,k}^4/\gamma_k^2}
=1-\frac{3\gamma_k^2}{4M_{\max,k}^2}.
\]

The weaker upper bound retained by the old argument remains valid.
The activity allowance comparison must retain the cubic power:

\[
\frac{g_k^3}{g_k^{11/5}}=g_k^{4/5};
\]

replacing its numerator by `g_k` would instead give `g_k^(-6/5)` and
would not establish the stated weak-coupling allowance.

For the alternative monitor, the exact relation
`g_k=hat_beta_k^(-1/2)` yields `log log hat_beta_k=log(2t)` with the
scalar `t` used in the supplement. At its displayed threshold,

\[
48\sqrt{2t}\le\frac25t
\quad\Longleftrightarrow\quad t\ge28800.
\]

Consequently the monitor calculation gives the claimed exponential
margin while retaining the monitor itself. It does not assert the
incorrect bound by a fixed power of `log hat_beta_k`.

## 4. Exact score boundary

The current reviewed score contribution is PR #262, head
`62730ff0206b84aa915a358827b7b88c0dc86755`, map `1.5.0`, assessment
commit `6628e24b45b30b59b79c3093d7aa6bb2efc15138`:

\[
\frac{1012}{25}=40.48.
\]

It remains distinct from the older merged main snapshot of 40. The
complete-current transport atom B08.3.6 and positive-endpoint atom
B08.3.4 already have reviewed credit in that score; neither can be
credited again through a Gaussian source identity.

The remaining B08 atoms on that map require the actual negative complete
physical numerator (B08.3.3, `4/100`), the regular critical root or
controlled physical residual in the original cap at every required
regulator (B08.3.5, `8/100`), the compatible interacting trajectory
(B08.4, `1/5`), and its complete renormalized mass matching and locality
domain (B08.5, `1/5`). This Gaussian-tail theorem supplies none of those
missing physical assertions by itself.

For C15, the actual generated non-Gaussian coefficient budgets,
conditional gauge integration, prescribed cover and source allowances,
rough-history restoration, common physical Ward mass, and next-input
closure remain to be proved on the same original trajectory. A finite
Gaussian replay does not establish those bounds. The present review
therefore approves the stated bounded supplier and **no score change**;
it does not alter a criterion, weight, completion status, or ledger.

Signed: ChatGPT GPT-6 Astra Pro `/root/score_gate_audit`.
