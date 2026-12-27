# Independent review of the shrinking bands, Ward identity and spectrum

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Separate Xu conditional Lean rubric 1.0.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the four modules.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct same-family
internal AI reviewer. No construction grade or ledger action.

**ACCEPT F4 F5 F6 G2 G3 G4 G5 G6** at
**ff20bd237c3ffebfff16614fb226c6fdb0dec04b**,
parent **629a0a297253c0ea3814da7724be91a3a8d4a4d6**.
I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
source lines 151–160, 1071–1192, 1708–1740 and 2127–2233,
TeX SHA-256 **8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**.

| Reviewed Lean source | Git blob |
|---|---|
| [RealBand](XuGap/RealBand.lean) | e1dde2d93d5d1dbd60a250018f6752df28ed46ab |
| [Ward](XuGap/Ward.lean) | 824d5ae044fa807a7696812e912d266d378ff785 |
| [Spectrum](XuGap/Spectrum.lean) | 4f004d6e9504a9b55d1a61b38561b44ba788de7e |
| [LastStep](XuGap/LastStep.lean) | eceb530c48d8b4be91af031a79d70181aeb6a2a5 |
| [Entry point](XuGap.lean) | d46641ade853fb253de2dfd49d3e4bff58f3889c |
| [Claude Opus 5.6 induction](../../../lean/MassGapBootstrap.lean) | d6d2b02fd84333de59f64315f5e8f8df30bdbe03 |

## F4, F5 and F6

**F4.** In `realScale`, convergence of $(1/2)^n$ to zero on the
nonnegative reals gives both eventual $x(1/2)^n\le1$ and, for
$x>0$, eventual $(1/2)^n\le x$. The two recursors coerce to $2^n$
and $(1/2)^n$ by `up_real` and `down_real`. `vanishes_real` applies
`MassGapBootstrap.vanishes` directly to the nonnegative lifts.

**F5.** For outer energy $e>0$ the bands of Appendix E.2 satisfy
$$
 E_n=\frac e2(1+2^{-n}),\qquad E_0=e,\qquad
 E_n-E_{n+1}=\frac e4\,2^{-n},\qquad e/2\le E_n\le e .
$$
Use the maxima $B,G$ of the compressed field and derivative
norms in §7. For dyadic relative transfer $s=4^{-m}$, dividing
the first input of `BandEstimates.bounds` by $e^5$ gives
$$
 \frac{B(E)}{e^5}
 \le C\left((E/e)^5 2^{-3m}+(e/E)2^{2m}\frac{G(E)}{e^6}\right)
 \le 2C\left(2^{-3m}+2^{2m}\frac{G(E)}{e^6}\right)
$$
on the bands. At $L=2^l$, $l\ge2$, the radius
$R_n=L2^{2n}/e$ gives
$R_n^4 B(E_n)^2/e^6=2^{4l+8n}(B(E_n)/e^5)^2$.
For the polynomial growth exponent $m$ of Appendix E.2,
first take $N>\max(55,2m)$. Then
$$
 L^{4-N}2^{(8-N)n}\le 2^{-44l-40n}.
$$
The weakened exponents do not require setting $N=48$ in an
unsummed high-energy estimate. The uniform coefficient $T$ of
this bound is an input.

`empty_band` bounds $2C,T$ by $2^c,2^t$, takes $k,a,l_0$ from
`exponents_exist`, increases $l$ to $l_0+2$, then invokes
smallness at $\delta=2^{-(a+12l)}$. The weaker hypothesis
$\forall\delta>0\ \exists e\in(0,e_0]$ with $B(e)\le\delta e^5$
suffices. The induction gives $B(E_n)/e^5\le2^{-(a+12l+24n)}$.
Neither the optimized fractional-power bound nor Xu's specific
exponent $25$ is needed.

**F6.** Write $D_i(E)$ for the given compressed component.
Contractivity and restriction give
$\|D_i(x)\|\le\|P_x\|^2\|D_i(y)\|\le B(y)$ for $0<x\le y$.
The finite nonempty maximum is therefore monotone. Thus
$0\le B(e/2)/e^5\le B(E_n)/e^5$ for all $n$.
`BandEstimates.zero_compression` concludes $D_i(e/2)=0$ for every $i$.

## G2, G3 and G4

**G2.** `sector_gap` chooses $d=e/4$. The two physical readings of
`L` and `Lstar` are $L_R P_d$ and $L_R^\dagger P_d$, respectively.
The adjoint of $L_R P_d$ would put $P_d$ on the wrong side.
The supplied weak smearing formulas for both low outputs vanish
pointwise after F6. With $P_{e/2}L_RP_d=0$ the assumed high
remainder equals $L_RP_d$. Its norm tends to zero, hence its
action on each vector tends to zero by `recover_charge`. The
second remainder gives the adjoint reading separately.

**G3.** With $A$ a local product and the first inner product slot
antilinear, the eventual time Ward hypothesis reads
$$
 \langle v,HP_d A\Omega\rangle
 =\langle L_R^\dagger P_d v,A\Omega\rangle
    -\langle A^\dagger P_d v,L_RP_d\Omega\rangle .
$$
The two translation factors of $\mathrm i$ cancel in the
commutator equality. The second term uses $P_d\Omega=\Omega$.
Both terms tend to zero. `cyclic_ward` tests at $v=HP_d A\Omega$
and extends by continuity over the dense linear span. It proves
$HP_d=0$ for the supplied bounded compression.

**G4.** Compressed uniqueness is assumed in the form
$HP_d v=0\Rightarrow P_d v\in\mathbb C\Omega$. This gives one
inclusion. Vacuum fixation gives the reverse inclusion in
`vacuum_range` and hence (1.3).

## G5 and G6

**G5.** `measure_empty` uses the assumed vector spectral integral
for $HP_d$. With zero compression its nonnegative integrand
has zero integral and is strictly positive on $0<p^0\le d$.
All vector measures vanish there. The open strip $0<p^0<d$
therefore misses `jointSupport`. Support at $p^0=d$ remains
possible as a boundary point.

**G6.** Write $E=p^0$, $r=\|\mathbf p\|$. The forward cone forces
$p=0$ if $E=0$. Otherwise the assumed longitudinal boost at
$u=(E+r)/d>0$ supplies a support point with energy
$$
 q^0=\frac{u(E-r)+(E+r)/u}{2}
     =\frac{(E^2-r^2)/d+d}{2}>0 .
$$
Thus $q^0\ge d$ gives $E^2-r^2\ge d^2$, also excluding nonzero
null momenta. `sector_invariant_mass` takes the same positive
cutoff and zero compression obtained from `sector_gap`.

## Verification and scope

I extracted the six pinned sources into a clean temporary directory
and ran `lean -j1 -o FILE.olean FILE.lean` in dependency order with
Lean 4.19.0 and mathlib **c44e0c8ee63ca166450922a373c7409c5d26b00b**.
All nine package revisions matched the manifest. All six files passed.
The 24 printed axiom reports in the new modules use only
`propext`, `Classical.choice` and `Quot.sound`.

The accepted implications assume the analytic estimates, smearing
formulas, both transfer tails, eventual Ward equality, density and
the stated vacuum and spectral data. The modules do not construct
the fields, verify these hypotheses for the adjoint overlap limit
or derive Lorentz covariance. The continuum mass-gap theorem from
Xu's local inputs remains open in Lean.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
