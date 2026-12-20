# A one-loop holonomy reference with a uniform safe-arc mass

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at the B08.5, D01, D02 and E07 interfaces.
Li Botao, operator. OpenAI Codex GPT-5, derivation, 20 December 2026.
Input main **723ec8c609e0acbe0c62ebcac42a6581aa22de96**.

Keep the original massless terminal-top probability, physical sources,
contacts, positive single-Majorana power, periodic space and antiperiodic
time.  The [holonomy--variance certificate](overlap_holonomy_variance_certificate_dec20.md)
reduces the fixed terminal normalization to a safe-and-invertible holonomy
event plus two variance bounds.  Here we construct and normalize the natural
one-loop holonomy reference, including the two exactly saturated resonant
quartets.  The reference is not substituted for the physical gauge law.

Put `b=3^j>=3`, `N=32b` and `s_b=(b+1)/(2b)`.  On the Weyl interval use
`0<=theta<=pi`, where the fundamental Polyakov eigenangle is
`(pi-theta)/2`.  Thus `theta=0` is the charged thermal resonance and
`theta=pi` is the trivial holonomy.

## 1. Exact cancellation of the two resonant quartets

On the flat family of
[the exact thermal pole](terminal_thermal_holonomy.md), the two charged
zero-spatial-momentum colors have fine temporal momenta

\[
 {2\pi n+\theta\over N},\qquad {2\pi n-\theta\over N},
 \qquad 0\le n<N .
\]

For zero spatial momentum the overlap singular square is
`sin^2(q/2)`.  The finite sine product gives

\[
 \prod_{n=0}^{N-1}\sin^2{2\pi n+\theta\over2N}
   =2^{2-2N}\sin^2(\theta/2).
\]

The two charged colors therefore contribute a theta-dependent vacuum factor
`sin^4(theta/2)`.  Constants independent of theta cancel after normalizing
the holonomy law.

On the corresponding two charged terminal quartets, equation (6) of the
holonomy--variance certificate gives the common singular value

\[
 u_b(\theta)=
 \left[1+s_b^{-2}\cot^2(\theta/64)\right]^{-1/2}.
\]

The identity `p_0^2=p_b^2 det A_b` contributes `u_b(theta)^{-4}` from
these eight complex coordinates.  Hence their exact top-law factor is

\[
 \boxed{
 F_b(\theta)=\left\{\sin^2(\theta/2)
  \left[1+s_b^{-2}\cot^2(\theta/64)\right]\right\}^2 .}        \tag{1}
\]

It has a finite strictly positive limit at the resonance.  This is the
physical saturation factor on that flat sector, not a soft source.

## 2. The one-loop thermal reference

For four-dimensional `N=1` `SU(2)` Yang--Mills on
`R^3 times S^1`, the periodic adjoint
Majorana contribution cancels the gauge-boson holonomy potential.  The
antiperiodic seam multiplies the fermion winding `n` by `(-1)^n`.  With
the theta convention above, the remaining dimensionless one-loop potential
per unit four-volume is

\[
 W_1(\theta)={8\over\pi^2}
       \sum_{\substack{n\ge1\\n\ \mathrm{odd}}}{\cos(n\theta)\over n^4},
 \qquad |W_1(\theta)|\le {\pi^2\over12}.                       \tag{2}
\]

The sign puts the lower action at the trivial holonomy.  The bound uses
`sum_(n odd) n^{-4}=pi^4/96`.  The Weyl-reduced `SU(2)` Haar density is
proportional to `cos^2(theta/2)`.  Define the normalized reference
probability by the unnormalized density

\[
 w_b^{\mathrm{ref}}(\theta)=
   \cos^2(\theta/2)F_b(\theta)e^{-W_1(\theta)} .                \tag{3}
\]

It consists of the Weiss--Gross--Pisarski--Yaffe nonzero-mode reference and
the exact two-quartet finite-volume resonance factor.  Finite-`T^3` effects,
the difference from the complete finite-lattice top-law marginal,
transverse fields and every other terminal mode belong to the comparison
remainder in Section 4.

## 3. A rigorous fixed safe-arc probability

Let the safe interval be

\[
                   S=[\pi/4,3\pi/4].
\]

For `x=theta/64`, set
`g(theta)=sin(theta/2) cot(theta/64)=sin(32x)cot(x)`.  On the full Weyl
interval,

\[
 {64\over\pi}\cos(\pi/64)\le g(\theta)\le32 .                 \tag{4}
\]

The lower bound uses `sin(32x)>=64x/pi`, `sin x<=x`; the upper bound is
`sin(32x)/sin x<=32`.  Since `pi<22/7` and
`cos(pi/64)>63/64`, the left side of (4) is greater than `20`.  Also
`1/2<s_b<=2/3`.  Taking the square root of (1) gives the uniform bounds

\[
 810000\le F_b(\theta)\le4097^2.                               \tag{5}
\]

On `S`, `cos^2(theta/2)>1/8`; its length is `pi/2`.  Equations (2)--(5)
therefore give

\[
 \begin{aligned}
 P_b^{\mathrm{ref}}(S)
 &\ge {1\over16}{810000\over4097^2}e^{-\pi^2/6}\\
 &>{810000\over96\,4097^2}>{1\over2000}.                      \tag{6}
 \end{aligned}
\]

For the middle inequality, `pi^2<10` and the exponential series gives
`exp(5/3)<6`.  One exact bound is

\[
 \sum_{n=0}^{5}{(5/3)^n\over n!}
 +{(5/3)^6\over6!}\,{1\over1-5/21}
 ={2964467\over559872}<6 .
\]

Thus neither the Haar factor, the one-loop potential nor exact thermal
saturation squeezes the safe arc as the cutoff grows.  Direct deterministic
quadrature gives a reference safe mass between `0.5645` and `0.5647` for
the tested widths; only the rigorous `1/2000` bound is used below.

## 4. The precise physical comparison theorem still required

Choose a gauge-invariant terminal holonomy coordinate `theta_b` in the
complete physical top law.  Let `mu_b^all` be its full unnormalized
holonomy pushforward and let `mu_b^inv` be the submeasure restricted to
fields for which `A_b` is invertible.  Let `mu_b^ref` be the finite measure
with density (3).  Suppose one- or two-loop matching with bounded remainder
proves that for a theta-independent positive number `c_b` and one fixed
`R<infinity`, for every Borel set `E` in the Weyl interval,

\[
 e^{-R}c_b\mu_b^{\mathrm{ref}}(E)
 \le \mu_b^{\mathrm{inv}}(E),
 \qquad
 \mu_b^{\mathrm{all}}(E)
 \le e^Rc_b\mu_b^{\mathrm{ref}}(E).                            \tag{7}
\]

uniformly in the cutoff.  Apply the lower inequality to `S` and the upper
inequality to the full Weyl interval.  After normalization, (6) gives the
actual top-law event

\[
 \boxed{
 P_b\{\theta_b\in S,\ A_b\ \mathrm{invertible}\}
       \ge {e^{-2R}\over2000}.}                                \tag{8}
\]

This formulation includes the probability lost to charged saturated
components and accidental kernels.  A comparison only on the vacuum-positive
component, without its weight in the full top law, does not imply (8).

On the event in (8), apply the conditional certificate with a physical
conditioning sigma algebra.  If its conditional mean has operator norm at
most `M_0` and the full unnormalized variance, including discarded means,
obeys

\[
 v_b\le {e^{-2R}\over4000},                                    \tag{9}
\]

then the choice `t=1` gives

\[
 P_b\left\{s_{\min}(D_b)\ge
 {s_b^{-1}\over\sqrt{1+(M_0+1)^2}}\right\}
 \ge {e^{-2R}\over4000}.                                      \tag{10}
\]

The translated `beta^{-3/50}` gain pays (9) for all sufficiently large beta
if `R` and `M_0` are fixed and the variance coefficient is uniform.  If the
log-density remainder `R` grows, (8) no longer supplies the fixed positive
probability required by terminal normalization.  This is why an extensive
clipped pressure error, or a remainder growing like a positive power of the
volume, cannot be used here.

The exact new result is the reference mass (6) and transfer implication
(8)--(10).  The physical comparison (7), the conditional mean bound and the
two variance estimates are not proved.  No full interacting limit, gate or
score change is claimed.

Run `python3 -I -B check_overlap_one_loop_holonomy_marginal_dec20.py` for
the deterministic exact and floating diagnostics.

Signed by OpenAI Codex GPT-5 under Li Botao.

