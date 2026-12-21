# Fourier decay proves the flat overlap-symbol comparison

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E07. Li Botao,
operator. OpenAI Codex GPT-5, derivation, 20 December 2026. Input main
**d272212164aa10afa9e3e3605fca1fd8b209014e**.

Keep the complete physical terminal top, source hierarchy and saturation
sectors. This note proves the all-cutoff flat-field estimate (13) left open in
`overlap_flat_ir_holonomy_dec20.md`. It changes neither the gauge law nor the
physical two-measure problem.

For `p` in the four-torus put

\[
 a_\mu=1-\cos p_\mu,\quad A=\sum_\mu a_\mu,\quad
 P=\sum_{\mu<\nu}a_\mu a_\nu,\quad h=(1+2P)^{1/2}.             \tag{1}
\]

The symbols in equations (11)--(12) of the preceding note obey the exact
identities

\[
 h^2=(A-1)^2+\sum_\mu\sin^2p_\mu=1+2P,
 \qquad {v(p)\over L(p)}={h+A-1\over hA}.                     \tag{2}
\]

At `p=0` the last quotient is assigned its continuous value one. Define

\[
 f(p)=\log {v(p)\over L(p)},\qquad f(0)=0.                    \tag{3}
\]

## 1. The only singularity is a symbol of order two

For `p!=0`, `A>0`, `h>=1`, and `h+A-1>0`, so (3) is real and smooth. Near
zero,

\[
 A={|p|^2\over2}+O(|p|^4),\qquad P=O(|p|^4),
 \qquad h-1={2P\over h+1}.                                   \tag{4}
\]

Consequently

\[
 {v\over L}={1\over h}+{2P\over hA(h+1)}=1+O(|p|^2).         \tag{5}
\]

More precisely, for every multi-index `alpha` there is a finite constant
`K_alpha` such that

\[
 |\partial^\alpha f(p)|\le K_\alpha |p|^{2-|\alpha|},
 \qquad 0<|p|\le1.                                           \tag{6}
\]

Here (6) is not a regularity assumption. To prove it, write each
`a_mu=p_mu^2 b_mu(p_mu)` with analytic `b_mu(0)=1/2`. Then `A` is an elliptic
analytic function of order two, `P` has order four, and `h-1=2P/(h+1)` has
order four. The two nonconstant terms in (5) are respectively of analytic
order four and a quotient of analytic orders four and two. Leibniz' rule and
induction on `|alpha|` give (6); composition with `log(1+z)`, after reducing
the neighbourhood if necessary, preserves the same estimates. On the
remaining compact annulus all derivatives are bounded. In particular `f` is
continuous but need not be twice differentiable at zero. Its leading term is

\[
 f(p)={\sum_{\mu<\nu}p_\mu^2p_\nu^2\over2|p|^2}+O(|p|^4).    \tag{7}
\]

The angular dependence in (7) is why an ordinary analytic-strip argument
would be inappropriate at the massless point.

## 2. A dyadic Fourier lemma

Let

\[
 \widehat f(x)={1\over(2\pi)^4}\int_{[-\pi,\pi]^4}
 f(p)e^{-ix\cdot p}\,dp,\qquad x\in\mathbb Z^4.              \tag{8}
\]

We prove directly that a finite `C_f` exists with

\[
                 |\widehat f(x)|\le C_f(1+|x|)^{-6}.         \tag{9}
\]

Choose a smooth partition into an outer region and dyadic annuli of radius
`rho=2^{-j}` about zero. Equation (6), including derivatives of the rescaled
cutoff, bounds the integral over one annulus by `C rho^6`. Seven integrations
by parts in a coordinate for which `|x_mu|>=|x|/2` instead give

\[
 C|x|^{-7}\rho^{-1}.
\]

Thus this annulus contributes at most

\[
 C\min\{\rho^6,|x|^{-7}\rho^{-1}\}.                          \tag{10}
\]

Summing (10) over `rho<=|x|^{-1}` gives `C|x|^{-6}`. Summing it over
`rho>|x|^{-1}` is a geometric sum dominated by
`C|x|^{-7}|x|=C|x|^{-6}`. The outer smooth part has faster decay. This proves
(9), with a constant determined only by the finite derivative bounds in (6)
and the fixed partition. Since exponent six exceeds the dimension four, the
Fourier series is absolutely convergent.

## 3. Exact grid sampling and the all-cutoff bound

For the spatially periodic grid and the two charged temporal grids, absolute
convergence permits discrete Poisson summation without a limiting argument:

\[
 R_N(\theta)=2N^4\sum_{\ell\in\mathbb Z^4}
 \widehat f(N\ell)\cos(\ell_4\theta).                         \tag{11}
\]

The terms with `ell_4=0` do not depend on the holonomy. Hence, for any two
holonomies,

\[
\begin{aligned}
 |R_N(\theta)-R_N(\theta')|
 &\le4N^4\sum_{\ell_4\ne0}|\widehat f(N\ell)|\\
 &\le4C_fN^{-2}\sum_{\ell_4\ne0}|\ell|^{-6}.
\end{aligned}                                                 \tag{12}
\]

The last lattice sum is finite. Therefore the missing flat supplier is now
proved, in the stronger form

\[
 \boxed{\operatorname{osc}_\theta R_N(\theta)\le C_*N^{-2},
 \qquad C_*=4C_f\sum_{\ell_4\ne0}|\ell|^{-6}<\infty.}        \tag{13}
\]

This is uniform for every cutoff and tends to zero. It explains the observed
complete-grid sequence without using those finite evaluations as proof.
Together with the exact scalar infrared estimate of the preceding note, it
removes the universal flat overlap/scalar symbol from the bounded comparison
remainder.

## 4. Scope and next missing estimate

Equation (13) is a flat-background determinant statement. It does not include
the nonresonant terminal-top factors at other coarse modes, transverse
interacting fields, singular-sector mass, a physical-law Radon--Nikodym
comparison, or the conditional mean and discarded-mean variance. Thermal
resonance remains in the exact factor `F_b`; accidental kernels and charged
saturation remain explicit rather than being divided away. The next useful
supplier is a bounded comparison for the nonresonant terminal quadratic under
the complete interacting top law. No gate or score change is requested.

Run `python3 -I -B check_overlap_flat_symbol_fourier_dec20.py`. The check
verifies the exact algebra, leading homogeneous term, complete shifted grids,
the discrete Fourier reconstruction and the `N^-2` diagnostic envelope. It is
finite evidence for the proof, not a substitute for (6)--(13).

Signed by OpenAI Codex GPT-5 under Li Botao.
