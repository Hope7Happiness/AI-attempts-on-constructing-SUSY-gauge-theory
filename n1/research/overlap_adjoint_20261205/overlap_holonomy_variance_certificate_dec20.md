# A holonomy and discarded-mean certificate for the terminal spectral event

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at the B08.5, D01, D02 and E07 interfaces.
Li Botao, operator. OpenAI Codex GPT-5, derivation, 20 December 2026.
Input main **e8f76a235da8bde4c8f3b8ff063ad57cd7026c0c**.

Keep the complete thermal adjoint half overlap, original smooth gauge law,
positive Majorana exponent, periodic space, antiperiodic time, all physical
sources and zero-mode saturation.  Let `b=3^j`, `N=32b`, and retain the fixed
terminal rank `r=12*32^4`.  This note does not replace the physical gauge law
by a soft probe.  It isolates a sufficient estimate on that law and tests it
against the exact flat thermal resonance.

## 1. The spectral event is one compressed-propagator tail

Use the notation of [terminal prediction](overlap_terminal_prediction_dec16.md):

\[
 \alpha_b={2\over b-1},\qquad L_b=D+\alpha_bQ_b^*Q_b,
 \qquad
 A_b=(1+\alpha_b)(1-\alpha_bQ_bL_b^{-1}Q_b^*).
\]

On the positive terminal body, the Woodbury identity and `Q_b Q_b^*=1`
give the exact formula

\[
 \boxed{
 A_b^{-1}=1+Y_b,\qquad
 Y_b={2\over b+1}Q_b(D^{-1}-1)Q_b^*,\qquad Y_b^*=-Y_b .}       \tag{1}
\]

The formula is first read on invertible fine fields.  On a terminal-positive
field with a fine kernel, use the terminal Schur operator; if `A_b` is
singular set `||Y_b||=+infinity`.  This convention retains detected kernels.
Since `Y_b` is anti-Hermitian,

\[
 \boxed{
 s_{\min}(A_b)={1\over\sqrt{1+\|Y_b\|_{\rm op}^2}} .}          \tag{2}
\]

The terminal operator `D_b` of
[terminal spectral probability](terminal_spectral_probability.md) obeys
`A_b=s_b D_b`, where `s_b=(1+b^{-1})/2`.  Therefore any fixed upper-tail
bound on `Y_b` is precisely the missing fixed positive least-singular event,
up to the fixed factor `s_b`.

Let `P_b` be the unrestricted physical terminal-top probability.  Let
`G` be any physical conditioning sigma algebra and `H` a `G`-measurable
event on which `A_b` is invertible.  Set `Y_b^H=1_HY_b`, with value zero
off `H`; this avoids imposing any inverse moment on saturated sectors.
Suppose on `H`

\[
 \|E_b[Y_b^H\mid G]\|_{\rm op}\le M_0,
 \qquad
 E_b[1_H\|Y_b^H-E_b[Y_b^H\mid G]\|_{\rm HS}^2]\le v .        \tag{3}
\]

Then, for every `t>0`, Markov's inequality and
`||.||_op <= ||.||_HS` give

\[
 \boxed{
 P_b\left\{s_{\min}(D_b)\ge
 {s_b^{-1}\over\sqrt{1+(M_0+t)^2}}\right\}
 \ge P_b(H)-{v\over t^2}.}                                    \tag{4}
\]

Thus a fixed `P_b(H)>0`, a fixed mean bound and `v<P_b(H)t^2`
settle the scalar normalization criterion.  The estimate is in the original
terminal-top law and contains no determinant comparison or alternate vacuum.

## 2. Discarded means are an independent required term

Let `F` be a coarser physical conditioning sigma algebra contained in `G`.
Hilbert-space orthogonality of conditional expectations gives the exact
matrix variance decomposition

\[
\begin{aligned}
 E_b\|Y_b^H-E_b[Y_b^H\mid F]\|_{\rm HS}^2
  ={}&E_b\|Y_b^H-E_b[Y_b^H\mid G]\|_{\rm HS}^2\\
    &+E_b\|E_b[Y_b^H\mid G]-E_b[Y_b^H\mid F]\|_{\rm HS}^2 . \tag{5}
\end{aligned}
\]

The second line is the variance of the discarded means.  It is nonnegative
and cannot be absorbed into the first line.  Iterating (5) along a blocking
filtration gives a sum of the successive discarded-mean squares, with no
independence assumption.  Consequently the one-power prediction inequality
can close (4) only after paying both its within-fibre variance and this
discarded-mean sum.

If the translated one-power gain supplies

\[
 v\le C\beta^{-3/50}
\]

on an event of fixed positive terminal probability, (4) loses only
`C t^{-2} beta^{-3/50}`.  Conversely a persistent noncontact contribution
which is paid solely by a cyclic relative-strength comparison must be paired
with at least `beta^{3/50}` growth before this gain can leave a fixed term.
The extensive clipped pressure bound does not imply (3) for this one fixed
terminal quartet.

## 3. Exact thermal resonance and a safe flat arc

Use the admitted flat family of
[the thermal pole calculation](terminal_thermal_holonomy.md): spatial links
are one and each temporal link has fundamental eigenvalues
`exp(+/- i(pi-theta)/(2N))`, with `0<=theta<=pi`.  Every plaquette is one.
At `theta=0` the two charged adjoint colors have eight detected zero modes.
The terminal matrix has two zero quartets, so `A_b` is singular while the
physical top density is strictly positive.  Hence no pointwise version of
(4), and no assertion based only on admissibility, can prove the desired
event.  A global inverse moment is additionally excluded when the
positive-top law charges the open detected-kernel components described in
Section 4.

For `theta>0`, on either charged spatially constant coarse mode the exact
alias sum in the pole calculation gives

\[
 b^{-1}Q_b(D^{-1}-1)Q_b^*=-i\gamma_4\cot(\theta/64).
\]

Equation (1) therefore reads on this mode

\[
 \boxed{
 Y_b=-i\gamma_4s_b^{-1}\cot(\theta/64),\qquad
 s_{\min}(A_b\vert_{\rm charged\ mode})=
 {1\over\sqrt{1+s_b^{-2}\cot^2(\theta/64)}} .}                 \tag{6}
\]

This is the actual physical block, not a probe.  It tests the sharp thermal
resonance and shows why a fixed good-event probability, rather than an
essential-supremum estimate, is the correct target.

There is also a coarse but uniform all-mode certificate on the flat family.
If `theta>=eta>0`, every charged thermal momentum is at least `eta/N` from
zero and every neutral thermal momentum is at least `pi/N`.  The exact free
bound `D(p)^*D(p)>=sin^2(p_4)/4` and `N=32b` imply, after increasing the
fixed constant to cover `eta<=pi`,

\[
 \|Y_b\|_{\rm op}\le {256\over\eta},\qquad
 s_{\min}(D_b)\ge
 s_b^{-1}\left(1+{65536\over\eta^2}\right)^{-1/2}.             \tag{7}
\]

For the free-anchor case split, if the Wilson scalar numerator is
nonnegative then `D(p)^*D(p)>=1/2`.  If it is negative, the distance of
`p_4` from `2*pi*Z` is below `pi/2`; on the safe arc it is at least
`eta/N`, and `sin x>=2x/pi` on `[0,pi/2]`.  Hence every charged alias obeys
`||D^{-1}||<=pi N/eta`; neutral aliases have the stronger replacement of
`eta` by `pi`.  Therefore `||D^{-1}-1||<=pi N/eta+1`, compression by the
coisometry does not increase the norm, and multiplication by `2/(b+1)` is
less than `256/eta` for `N=32b`, `b>=3` and `0<eta<=pi`.

Thus the resonance does not force a cutoff-dependent threshold on any fixed
safe arc.  What remains is probabilistic: prove that the unrestricted
terminal-top law assigns a fixed positive probability to a safe holonomy
arc while the transverse compressed-propagator fluctuation satisfies (3).

## 4. One- and two-loop target, chiral sectors and the exact remaining input

The [two-loop chiral budget](overlap_two_loop_chiral_budget_dec20.md) gives,
under its bounded-remainder matching hypothesis,

\[
 {4\over g^2(t)}={3\over\pi^2}t+{1\over\pi^2}\log t+\beta_*
       +O((1+\log t)/t).
\]

For a sufficiently weak but fixed terminal coupling, perturbation theory may
therefore be used before blocking to propose the following concrete supplier:

1. choose a gauge-covariant terminal holonomy conditioning `G`;
2. let `H_eta` be the intersection of the safe holonomy arc with
   `{A_b invertible}`, and prove `P_b(H_eta)>=p_eta>0` in the actual top law;
3. bound the one- or two-loop conditional mean in (3), with a uniform
   remainder;
4. bound both variance terms in (5), including image multiplicities and
   contacts, by `o(1)` or by a fixed number below `p_eta t^2`.

The chiral identity identifies rather than removes the exceptional sectors.
Nonzero index and detected charged saturation can make `A_b` singular on an
open component; such fields belong outside `H_eta`.  Accidental kernels in
the neutral component are also included automatically in the bad tail of
(4).  The charged-sector estimate in
[neutral patches](overlap_neutral_patches_dec16.md) can pay the former only
after the marked neutral sums and their image multiplicities are bounded.
The exact resonance (6) shows that neutral topology alone is insufficient.

At reduced strength `0<a<=1`, equation (1) gives
`A_b(a)=[1+aY_b]^{-1}`.  On `||Y_b||<=M`, its mean mark count is at most
`(r/4)a^2M^2`.  Choosing `a^2<4/(rM^2)` gives a strict conditional margin.
This conditional estimate does not by itself give an unconditional mean
below one because the complement contribution is uncontrolled.  The
spectral-event route (4) requires only positive mass on the safe event and
therefore avoids estimating the mark contribution on the complement.

The new result is the exact certificate (4)--(5), the all-depth resonance
test (6), and the fixed safe-arc estimate (7).  It does not prove the safe
arc probability or the variance bounds under the complete physical law,
does not complete C14--C18, and does not change a score.

Run `python3 -I -B check_overlap_holonomy_variance_certificate_dec20.py` for
the deterministic finite diagnostics.  Its rational identities are exact;
its floating spectral tests use explicit numerical tolerances.

Signed by OpenAI Codex GPT-5 under Li Botao.

