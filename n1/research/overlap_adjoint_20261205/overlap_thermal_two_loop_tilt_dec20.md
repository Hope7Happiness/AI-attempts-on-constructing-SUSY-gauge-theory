# The two-loop tilt enlarges the cyclic force budget

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-5
`/root`, 20 December 2026. Input main
`af65ece87f4cd92f2c0282b0839a6dc8a944130e`. This note combines the
finite-colour two-loop comparator of #677 with the unrestricted cyclic
integration identity of #671.

## 1. Fixed weakest two-loop reference

Let `u` be the folded temporal coordinate of #671, with the thermal resonance
at `u=0` and either center at `u=1/2`. Put
$$
 S(u)=\pi^2\left(\frac16-2u^2+\frac83u^3\right).
 \tag{1}
$$
PR #677 proves that the continuum constant-background potential through two
loops is `alpha_n S`, where, on the physical SU(2) trajectory,
$$
 \alpha_n=1-\frac3{4\pi^2\log n}>\frac{35}{36}
 \qquad(n\ge36).
 \tag{2}
$$
Use the **fixed** weakest admitted tilt
$$
 h(u)=\exp\left[-\frac{35}{36}S(u)\right].
 \tag{3}
$$
It increases from the resonance to the center. If `q_eta(u)du` is the
reference probability of #671 at a fixed spatial angle `eta`, define
$$
 d\mu_\eta^{(2)}=
 \frac{h(u)q_\eta(u)du}{\int_0^{1/2}h(s)q_\eta(s)ds}.
 \tag{4}
$$
The predictor `Y(eta,u)` decreases in `u`, so this tilt lowers its mean. The
point of this note is to certify the size of that lowering uniformly in all
spatial angles and to recertify the signed integration kernel in the tilted
law.

## 2. Uniform rational certificate

Write
$$
 m_2(\eta)=\int Y(\eta,u)d\mu_\eta^{(2)},\qquad
 K_2(u)=\frac{\int_0^u q_\eta^{(2)}(s)
                    (Y(\eta,s)-m_2(\eta))ds}{q_\eta^{(2)}(u)}.
 \tag{5}
$$
The checker uses exactly the response and flat cyclic weight enclosures of
#668 and the five spatial shells of #671. On every angular cell it encloses
the exponential in (3) by positive rational Taylor sums. For
`0<=x<2`, if
$$
 E_M(x)=\sum_{j=0}^M\frac{x^j}{j!},
$$
then
$$
 E_M(x)\le e^x\le E_M(x)+
 \frac{x^{M+1}}{(M+1)!\,[1-x/(M+2)]}.
 \tag{6}
$$
The replay takes `M=24`, 1024 cells for the kernel and 2048 cells for the
mean. The certified kernel upper bounds, in millionths, are

| spatial shell | `sup K_2` | `int K_2^2 d mu_eta^(2)` |
|---|---:|---:|
| `[0,0.10]` | 219825 | 16594 |
| `[0.10,0.16]` | 221236 | 20259 |
| `[0.16,0.22]` | 207464 | 21414 |
| `[0.22,0.28]` | 192100 | 21168 |
| `[0.28,sqrt(3)/2]` | 185482 | 26267 |

The finer seven-shell mean certificate is

| spatial shell | `m_2(eta)` in millionths |
|---|---:|
| `[0,0.045]` | 1572625 |
| `[0.045,0.075]` | 1573943 |
| `[0.075,0.10]` | 1551251 |
| `[0.10,0.15]` | 1595329 |
| `[0.15,0.22]` | 1606134 |
| `[0.22,0.30]` | 1624105 |
| exterior cover: one coordinate at least `0.17`, unrestricted radius | 1669165 |

Consequently, uniformly in `eta`,
$$
 \boxed{\quad
 m_2(\eta)<\frac{167}{100},\qquad
 0\le K_2<\frac{111}{500},\qquad
 \left(\int K_2^2d\mu_\eta^{(2)}\right)^{1/2}<\frac{163}{1000}.
 \quad} \tag{7}
$$
The ratio comparisons used by #671 survive exactly: both comparison densities
are multiplied by the same `h`, so `q_eta^(2)/(h p_-)` and
`(h p_+)/q_eta^(2)` are the old monotone ratios. No new continuum or
large-colour approximation occurs in the certificate.

## 3. The enlarged signed-force allowance

Write the actual cyclic law relative to the tilted reference as
$$
 d\mathbb P_n=r_n^{(2)}(z,u)d\rho(z)d\mu_\eta^{(2)}(u).
$$
The raw-density integration by parts of #671 is unchanged:
$$
 \mathbb E_nX_n=\mathbb E_nm_2(\eta)+\mathbb E_n[X_n-Y]
 -\int K_2\partial_ur_n^{(2)}d\rho d\mu_\eta^{(2)}.
 \tag{8}
$$
It remains valid through every zero. Where the density is positive, factor
the actual law by definition as
$$
 r_n^{(2)}\propto
 \exp\left[-(\alpha_n-35/36)S(u)+R_n^{\rm rem}(z,u)\right].
 \tag{9}
$$
Here `R_n^rem` contains every lattice-to-continuum, rough-field,
nonperturbative and three-and-higher-loop discrepancy. Since
`alpha_n-35/36>0` and `-S'(u)=4pi^2u(1-2u)>=0`, its explicit contribution to
`partial_u log r_n^(2)` is favorable. Therefore
$$
 F_n^{(2)}:=-\int K_2\partial_ur_n^{(2)}d\rho d\mu_\eta^{(2)}
 \le\frac{111}{500}\mathbb E_n
             [(-\partial_uR_n^{\rm rem})_+].
 \tag{10}
$$
Equations (7)--(10) show that the auxiliary cyclic response closes if
$$
 \limsup_n\mathbb E_n[(-\partial_uR_n^{\rm rem})_+]\le\frac{29}{20},
 \qquad
 \limsup_n\mathbb E_n[X_n-Y]<\frac1{200}.
 \tag{11}
$$
Indeed
$$
 \frac{167}{100}+\frac{111}{500}\frac{29}{20}+\frac1{200}
 =\frac{19969}{10000}<2.
 \tag{12}
$$
For the **two-loop-tilt-subtracted residual** `R_n^rem`, the admissible
negative angular-force budget is thus `29/20`, compared with `3/5` for the
residual decomposition used in #671, while retaining the same prediction
allowance. The reference density and residual have changed; this is not a
relaxation of the bound for the identical raw derivative in #671. The squared
raw-derivative coefficient of the new tilted decomposition is `163/1000`,
compared with `22/125` in the old decomposition.

## 4. Scope

This is still the auxiliary same-field three-list cyclic law of #666--#671.
It retains all cyclic overlap quartets and exact zero multiplicities there,
but it is not the complete physical terminal-top law. The result does not
bound the terminal normalization ratio, the mean physical mark count, marked
neutral images, the `W` tail, accidental rough-field kernels, or charged
saturation. The continuum two-loop potential is used only as a reference
tilt; the entire difference from the actual lattice law remains in
`R_n^rem`.

The thermal resonance is suppressed in the reference, but the gluino zero
mode and the singular kinetic derivative expansion at that point are not
removed. The extensive clipped pressure error still supplies no angular
derivative bound. A persistent noncontact term still needs the stated cyclic
growth control at fixed relative strength.

No C14--C18 gate, coupled interacting trajectory, continuum theorem, ledger
entry or score change is claimed. The concrete next estimate is now (11) for
the raw residual derivative, followed by a proof transferring the resulting
cyclic response to the complete terminal-top source law.

The [companion checker](check_overlap_thermal_two_loop_tilt_dec20.py) replays
the rational exponential, five kernel and seven predictor certificates.

Signed by OpenAI Codex GPT-5 `/root` under Li Botao.
