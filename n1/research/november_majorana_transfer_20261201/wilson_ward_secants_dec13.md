# Both original Ward determinants from one positive law of pairs of energies

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. The physical fields and the two divisions

Use the [common construction](../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json)
**a220d46f9b2b9331fda57c727d194036b121e7f4**,
$3\mid N$, $N\ge36$, $g^2=1/\log N$, $\beta=4/g^2$,
$|m|\le1/2592$. Keep the complete signed Wilson–Majorana
measure, periodic gauge links, spatially periodic and
temporally antiperiodic spin. Use the integer $t=N/3$.
The full spatial sink, point probe, all clover leaves and
unit centered difference $\partial_0^c$ are those of
[the transfer readouts (2), (8)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.

The November QCD [Apollo, Arbit and destiny](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62)
**4249771c8b2369ed69cfdbdb041cf0beffdb3243**
separate the nonzero fields from the divergence relations.
In lines 48–62 the supplied signal relations, proper vector
and scalar inputs and positive distinct masses permit division
by a sum and a difference. There is no such flavor pair in
the adjoint theory. We derive the replacement for the original
physical two-readout system, including the obstruction to the
second division.

Let $Z_N$ be the physical thermal partition, $c_i$ the full
readouts and $\tau_i$ the electric derivative readouts.
Keep the [physical numerator $P$, determinant $\widehat\delta$
and Wronskian (2)–(10)](../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry.md)
**878b4443251dbf02417eccb338b9781de718b051**.
Thus $Z_N>0$ and

$$
 \begin{aligned}
 W&=c_1\partial_0^c c_1-c_2\partial_0^c c_2>0,\\
 P/Z_N^2&=(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2,\qquad
 \widehat\delta/Z_N^2=c_1\tau_2-c_2\tau_1 .
 \end{aligned}
$$

We divide both determinants by $Z_N^2W$ first. Division
of $P$ by $\widehat\delta$ will always require a separate test.

## 2. Removing the mixed density

For signed energy $E=-\log r$ with $r$ the transfer eigenvalue
ratio, let $f_t(E)=e^{-tE}/(1+e^{-NE})$. In the output
half $\gamma_0=+1$ let $\mu,\mu_{\rm E},\mu_{\rm B}$ be
the sums over its two spin outputs of the **adjoint**
two-weight measures of the full, electric and magnetic
rows respectively. They include both color and spatial sums
in each row, with profile $N^{-3/2}$ and field division by $g$
as in the transfer readouts. In particular the full row is
the sum of the electric and magnetic rows before squaring.
The adjoint exchanges the two spin halves for each plane
type by $-C\gamma_0$. Exchanging the transfer states thus
reflects the three measures to those for $\gamma_0=-1$,
as in [the Wronskian pairing (4)–(6)](wilson_wronskian_rate_dec13.md)
**7de8f102acd04694f54dcfcd679f7b35ea09eb36**.

The real signed measure $\mu_{\rm E}-\mu_{\rm B}$ is
absolutely continuous with respect to $\mu$. Indeed, on
each Borel set the squared norms in the two-weight space
are exactly these three masses. If the full norm vanishes
the two other vectors are opposite. More quantitatively,
on each set $J$,

$$
 |(\mu_{\rm E}-\mu_{\rm B})(J)|
 \le\sqrt{2\mu(J)(\mu_{\rm E}+\mu_{\rm B})(J)} .
$$

Use the real inner product of the sum with the difference.
The same argument on every subset, or taking densities
with respect to the sum of the three measures, gives

$$
 d(\mu_{\rm E}-\mu_{\rm B})=a\,d\mu,\qquad
                 a^2d\mu\le2(d\mu_{\rm E}+d\mu_{\rm B}).             \tag{1}
$$

In particular no pointwise bound $|a|\le1$ is assumed.
At degenerate energies use the ratio of the full masses of
the atom. The real part of the mixed full–electric measure
is exactly $(1+a)d\mu/2$ by polarization. This suffices
since the two mixed readouts are real. No mixed term has
been dropped from $\mu$.

Write $x=\sinh E$, and let $D(E)=x a(E)$.
For $s=\pm1$ take the full forms $F_s$, their negative
centered differences $R_s$ and the full–electric negative
differences $W_s$ in the transfer readouts. Reflection and
$\partial_0^c f_t(E)=-x f_t(E)$ give

$$
 \begin{aligned}
 F_s&=\int f_t(sE)\,d\mu(E),&
 R_s&=s\int x f_t(sE)\,d\mu(E),\\
 2W_s&=R_s+s\int D(E)f_t(sE)\,d\mu(E),&
 W/g^4&=2(F_-R_++F_+R_-).
 \end{aligned}                                                       \tag{2}
$$

Both $F_s$ are strictly positive: the weights are positive
and $\mu=0$ would give $W=0$. All integrals with the first
two powers of $x$ or $D$ are absolutely convergent by
(1), bounded total spectral masses and the two time gaps.
At a fixed cutoff it also suffices to use finiteness of the
separated forms at $t,t\pm2$.

## 3. A positive two-energy probability

Take an independent variable $E'$ with $y=\sinh E'$ and put

$$
 \begin{aligned}
 K(E,E')&=f_t(E)f_t(-E')-f_t(-E)f_t(E'),\\
 d\pi(E,E')&=\frac{g^4}{W}(x-y)K(E,E')\,d\mu(E)d\mu(E').
 \end{aligned}                                                       \tag{3}
$$

The ratio of the first product to the second in $K$ is
$e^{(N-2t)(E-E')}$. Hence $(x-y)K\ge0$ and it vanishes
on the diagonal, atoms included. Swapping $E,E'$ and
integrating gives total mass
$2g^4(F_-R_++F_+R_-)/W=1$.

The two exact normalized determinants are

$$
 \boxed{\begin{aligned}
 \frac{2\widehat\delta}{Z_N^2 W}
      &=1+\int\frac{D(E)-D(E')}{x-y}\,d\pi,\\
 \frac{2P}{Z_N^2 W}
      &=\int\frac{yD(E)-xD(E')}{x-y}\,d\pi .
 \end{aligned}}                                                       \tag{4}
$$

Take the two integrands to be zero on the diagonal.
Their absolute integrals are finite because the factor
$x-y$ cancels in (3) and $|K|$ is at most the sum of
its two products. In particular arbitrarily close distinct
energies need no separation estimate. To check (4), use the
complete independent products

$$
 \frac{P}{Z_N^2g^4}=2(R_+W_--R_-W_+),\qquad
 \frac{\widehat\delta}{Z_N^2g^4}=2(F_+W_-+F_-W_+).
$$

Substituting (2) cancels the full–full term in the numerator.
In the determinant that term is $W/(2g^4)$. The remaining
integrands against $f_t(E)f_t(-E')\,d\mu(E)d\mu(E')$ are
$yD(E)-xD(E')$ and $D(E)-D(E')$ respectively. Antisymmetry
replaces this product by $K/2$, proving (4).

For a constant $M$ and an affine function
$D(E)=q x-(1+q)M$, the two right sides are $1+q$ and
$(1+q)M$. The second division gives $M$ only for $q\ne-1$.
In particular the slope and negative intercept in (4)
distinguish a regular zero from a vanishing electric response.

## 4. An exact test without small energy spacings

For a real function $G$ use the two means

$$
 \langle G\rangle_s=F_s^{-1}\int G(E) f_t(sE)\,d\mu(E),\qquad
 X_s=\langle x\rangle_s,\qquad
 \Delta=X_+-X_-=\frac{W}{2g^4F_+ F_-}>0.
$$

Here $X_-=-R_-/F_-$ includes its sign.
By (4), the slope and negative intercept of the line through
$(X_s,\langle D\rangle_s)$ give the same two integrals exactly.
For any proposed physical reading $M$ and real $q$ put
$e_s=\langle D\rangle_s-qX_s+(1+q)M$. Then

$$
 \boxed{\begin{aligned}
 \frac{2\widehat\delta}{Z_N^2W}
      &=1+q+\frac{e_+-e_-}{\Delta},\\
 \frac{2(P-M\widehat\delta)}{Z_N^2W}
      &=\frac{(X_--M)e_+-(X_+-M)e_-}{\Delta}.
 \end{aligned}}                                                       \tag{5}
$$

In particular if
$|e_+|+|e_-|<|1+q|\Delta$ then the original quotient is
regular and

$$
 \left|\frac{P}{\widehat\delta}-M\right|
 \le\frac{|X_--M|\,|e_+|+|X_+-M|\,|e_-|}
               {|1+q|\Delta-|e_+|-|e_-|}.                            \tag{6}
$$

There is no division by $R_s$ or a pointwise mixed amplitude.
Even when $D$ is far from affine on the spectrum, only the
two **signed means** of its remainder enter (5). The exact
condition for $P=\widehat\delta=0$ is
$\langle D\rangle_s=-X_s$ for both signs, by $\Delta>0$.

At the original clock the [threshold limit (4)](wilson_current_threshold_dec12.md)
and (2) give uniformly on the mass cap

$$
       X_s-s\sinh|\log(1+m)|\longrightarrow0 .
$$

For masses tending to zero, $\Delta$ can therefore be small.
An estimate for $e_s$ at the needed physical rate under the
actual spectral law is still missing. No Ward sign, physical
root or compatible trajectory is inferred from (4) alone.

[Exact checks](check_wilson_ward_secants_dec13.py) test the
reflected measures, absolute-continuity bound, two products,
affine remainder and simultaneous-zero cases.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
