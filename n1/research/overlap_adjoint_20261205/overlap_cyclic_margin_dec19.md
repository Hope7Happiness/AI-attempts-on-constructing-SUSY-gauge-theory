# A free cyclic-response margin and the resonant obstruction

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap unrestricted normalization. OpenAI Codex `/root`, 19 December
2026. Input main `dbb0feba53b1c7e432ebb9b6ef3cd666c026636e`.

**Status.** This note fixes a quantitative perturbative target for the
three-list chiral quotient of `mass_quotient.md`.  At reduced terminal
strength `a=x_b/128`, the complete free thermal response has a cutoff limit
strictly below `3/5`, whereas the exact charged thermal resonance has response
at least four.  The interacting ultraviolet part above the comparison scale
of #665 tends to zero in the same cyclic law.  The remaining low response is
not bounded here, so this is not an interacting normalization theorem or a
score claim.

## 1. The three-list response is rational

Keep `N=32b`, `b=3^i`, the physical antiperiodic temporal spin character and
all three adjoint colors.  For the `k=3` mass lists of
`chiral/mass_quotient.md`, one quartet with squared overlap singular value
`v` has

\[
 y={\sqrt{v/(1-v)}\over a},\qquad
 t=3\operatorname{arsinh}(y/3),
\]

and contributes to the logarithmic response

\[
 g_3(y)={12\tanh(t/3)\over\sinh(2t)}
 =\boxed{\frac{2}
 {(1+y^2/9)(1+4y^2/27)(1+4y^2/9)}} .                \tag{1}
\]

Indeed `tanh(arsinh(y/3))=y/sqrt(9+y^2)`, while

\[
 \sinh t=y(1+4y^2/27),\qquad
 \cosh t=\sqrt{1+y^2/9}(1+4y^2/9).
\]

In particular

\[
 0\le g_3(y)\le\min\{2,2187/(8y^6)\},\qquad g_3(0)=2. \tag{2}
\]

This is the exact derivative observable `A_3(a)` of mass quotient (7), not a
classical-dimension surrogate.  The cancellations of the quadratic and
quartic mass jets have already occurred before (1).

## 2. A rigorous free margin at one fixed reduced strength

Take

\[
 a_N={x_b\over128}={1\over64(b+1)},\qquad Na_N={b\over2(b+1)}\longrightarrow
 {1\over2}.                                                        \tag{3}
\]

At the identity links, one quartet occurs for each color and each thermal
momentum.  Put

\[
 \kappa=(n_1,n_2,n_3,n_4+1/2)\in\mathbb Z^3\times
 (\mathbb Z+1/2).
\]

The exact free symbol of #659 gives
`N^2 v_N(kappa) -> pi^2 |kappa|^2`.  Consequently the complete free
response converges to

\[
 \boxed{\displaystyle
 A_{3,\mathrm f}=6\sum_\kappa
 {1\over
 (1+4\pi^2|\kappa|^2/9)
 (1+16\pi^2|\kappa|^2/27)
 (1+16\pi^2|\kappa|^2/9)}.}                       \tag{4}
\]

The convergence is dominated.  In the centered momentum zone, free-symbol
bound (8) of #659 and `sin(|p_mu|/2)>=|p_mu|/pi` give
`v_N>=|kappa|^2/(2N^2)`.  Equation (3) gives `a_N<=1/(2N)`, hence
`y_N^2>=2|kappa|^2`; (2) is summable in four dimensions.

We now give a rational certificate for a strict margin.  Isolate the two
points `(0,0,0,+/-1/2)`.  For all remaining points put

\[
 S=\sum'_{\kappa}|\kappa|^{-6}.
\]

The exact lattice certificate in the checker proves `S<12`.  Briefly, sum
the 788,514 points with `1<4|kappa|^2<1600` exactly.  For centers
`|kappa|>=20`, cover by their disjoint unit cubes.  A cube lies outside
radius 19 and its radial value differs by at most the factor `(21/20)^6`.
Thus its tail is at most

\[
 (21/20)^6\int_{|x|\ge19}|x|^{-6}d^4x
 <(21/20)^6\,{10\over19^2}.
\]

The exact finite sum plus this tail is below `12`.  Using
`pi>3.14159`, (2) therefore gives

\[
 \begin{aligned}
 A_{3,\mathrm f}
 &\le {12\over(1+\pi^2/9)(1+4\pi^2/27)(1+4\pi^2/9)}
       +{6561\over512\pi^6}S\\
 &<0.592<\frac35<2.                                      \tag{5}
 \end{aligned}
\]

The threshold two is the exact sufficient response threshold in mass
quotient (8)--(9).  Thus the free thermal field has a margin exceeding
`1.4` at the fixed reduced strength `1/128`; no strength tending to zero is
being substituted after the cutoff limit.

## 3. The interacting ultraviolet response vanishes

Use the original massless gauge measure and the positive same-field cyclic
integral `Z_3(a_N)`; its normalized law is the one defining `A_3(a_N)`.
Let

\[
 q={(1+\log\beta)^4\over\sqrt\beta}
\]

as in the sharp projection of merged #665.  On its comparison event, the
count through every `u>=q` is at most `C V u^4`.  From (2), on
`sqrt(v)>q`,

\[
 g_3(y)\le {2187\over8}a_N^6{(1-v)^3\over v^3}
           \le C a_N^6v^{-3}.
\]

Dyadic summation using the sharp count gives, pointwise on that event,

\[
 \sum_{\sqrt v>q}g_3(y)\le C a_N^6Vq^{-2}
             \le {C\over N^2q^2}=o(1). \tag{6}
\]

The sum includes every quartet, all three adjoint weights and their quartet
multiplicities.  Terminal blocking and source-image multiplicities are not
controlled by this estimate.  On the exception the sum is at most `6V`.
The argument of sharp mark (8) bounds the
integral there in original `Z_0` units by `exp[-Vq_0^2]`, with
`q_0=(1+log beta)^2/sqrt(beta)`, because `R_3(a_N)<=p_{a_N}` and
`Z_3(a_N)>=Z_0`.  Therefore (6) also holds in expectation under the complete
cyclic law.

The exact remaining target for this route is consequently

\[
 \limsup_N\mathbb E_{3,a_N}
 \sum_{\sqrt v\le q}g_3\!\left({\sqrt{v/(1-v)}\over a_N}\right)<2. \tag{7}
\]

This is a one-power expectation in the auxiliary same-field cyclic law built
from the original gauge measure.  It is not the physical terminal-top law.
It retains the variance of any discarded conditional means and does not use
the extensive clipped-pressure error to control one quartet.

## 4. Thermal resonance forbids a uniform flat bound

At the flat holonomy with zero spatial angles and `theta_4=pi/2`, #660 shows
that each charged adjoint weight has one zero quartet.  Equation (1) gives

\[
                    A_3(a_N;\theta_4=\pi/2)\ge2+2=4.       \tag{8}
\]

Each such quartet has cyclic factor `r_3(0,a_N)=a_N^2`; it is retained by
the positive cyclic law and can saturate physical sources.  Thus the free
margin (5) cannot be extended uniformly over flat torons.  An interacting
proof of (7) must average resonant neighborhoods with their correct
determinant/source weights, not delete them or replace the physical source by
a soft probe.

Equations (5)--(8) provide a quantitative free perturbative benchmark for a
one-loop analysis and a sharp resonance test.  They do not bound the
microscopic response in (7), the
terminal top, exceptional source integrability or the coupled trajectory.
No C14--C18 gate, ledger entry or score change is requested.  Open PRs #600
and #603 are untouched.

## 5. Reproduction

Run

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_cyclic_margin_dec19.py
```

The checker verifies (1) symbolically, the exact Epstein-tail certificate,
the rational upper bound in (5), finite thermal lattices through `N=96`, the
continuum sum and the two charged resonant quartets.  It does not integrate
the interacting gauge law.

