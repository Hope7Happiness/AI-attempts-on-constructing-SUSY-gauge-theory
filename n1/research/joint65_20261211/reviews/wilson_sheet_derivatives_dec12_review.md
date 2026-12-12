# Independent AI technical review of Wilson sheet mass derivatives and physical time differences

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · C14 with C18 and current interfaces.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(8) at the submitted pin. The estimates retain every fixed centered time-difference order for either real mass derivative. The all-time supremum in (7) uses positive mass-derivative order. The complex Taylor remainder in the final paragraph is in the logarithmic increment $z$ on the disk stated there. The Ward bounds are absolute bounds on normalized determinants and give no control of their ratio at a zero.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/814d639f6b88088108fb2c51d4a6d837fa7dad24) `814d639f6b88088108fb2c51d4a6d837fa7dad24` adds just the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a46a7b483c31400c0ec1bf78fa1d860ad42baa18) `a46a7b483c31400c0ec1bf78fa1d860ad42baa18`, the complex sheet bound. I checked the [time moments](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6e3952499c9c7de555dab31db2e1e9c9b807f720) `6e3952499c9c7de555dab31db2e1e9c9b807f720` and [pair comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/a7da9e8990881faf99d4100a041da7cc3f6e57a2) `a7da9e8990881faf99d4100a041da7cc3f6e57a2`. The other references agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05edd12652ce05f09b14cd6e60ed7b399e4714e) `f05edd12652ce05f09b14cd6e60ed7b399e4714e`. I compared `git ls-tree` and `git hash-object` on the files relative to `n1/research/joint65_20261211/`. The B08 condition and physical reflection proof below supply the original signs independently of the spectral estimates.

| File | Git blob |
|---|---|
| `wilson_sheet_derivatives_dec12.md` | `571fd6af9db001545c2d8da494238f3e82836e0f` |
| `check_wilson_sheet_derivatives_dec12.py` | `a71c2ebecb61a9e264027fab68058b317e9ec8ee` |
| `wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` |
| `wilson_sheet_pair_dec12.md` | `6a195ee55020dc33c5fabce790c204b240dff301` |
| `wilson_current_mass_response_dec12_second.md` | `62244694b968ba6fd783fa2e51c09168cf619a18` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md` | `559730c22753e2559903b381b06d4f3cdb5af2f7` |
| `../team_20261124/b08/README.md` | `d816ea77ee0583dfcd8c400ff978b31adf7b27d1` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` |

## Radius and continuation from the diameter

On the uniform choice the denominator of the second entry in the minimum for $r$ is bounded by $C_J V\beta^{-1/20}$ for sufficiently large $\beta$, since $V=N^4$ and $\beta\le B_0\log N$. That entry tends to zero. This proves the lower bound for $R$. Both choices shrink uniformly, since even the exceptional-set choice obeys $r^2\le1/(16LV)$. Its admissibility is a condition on the center alone. Real displacements along the diameter stay in a larger compact real interval where the real time estimates apply without any exceptional-set restriction.

For $w=4z/r$ the Cayley map has the exact value

$$
 \frac{1+w}{1-w}=\frac{1-|w|^2+2i\,\operatorname{Im}w}{|1-w|^2}.
$$

It maps the upper half disk to the first quadrant, with the two specified rays as boundaries. Reflection handles the lower half. The upper limit of the subharmonic comparison at the two corners is nonpositive by continuity and the diameter bound. The zero-diameter case follows from uniqueness of analytic continuation. This proves (2). For $|w|\le1/2$ the argument is bounded in modulus by $2|w|/(1-|w|^2)$. Hence $4|w|\le 16R/r=\theta$ on the smaller disk, and the stated polynomial $M$ has uniformly bounded $M^\theta$.

For large $d$, real-mass mixed forward differences are integrals of mixed derivatives with volume $h^n$. Even allowing shifted starting times, the largest displacement is at most $d/32+(j+1)h\le3d/64$. Adding the Cauchy radius $d/16$ still gives $7d/64<d/8$. Thus the original time disks apply, including their vanishing bound for $d\ge\delta N$. There is no need for analytic time dependence at complex mass. At complex mass each fixed forward-difference stencil costs at most $2^n$ times the full complex contact bound. Apply (2) with the real estimate clipped to $M$. Since $B_*\ge1$ and $h/d\le1$, the resulting bound is (4). A vanishing prefactor stays vanishing since $1-\theta$ stays bounded away from zero.

## Recovering the time powers

On the lifted grid the spin signs obey the translation law. In one variable $E_{i,2h}-1=(E_{i,h}-1)(E_{i,h}+1)$. Commutativity of the translations in different variables gives (5), with the factor $2^{-j}$ absorbed into the $j$ averages. Telescoping those averages gives one additional difference in each term and at most $j-1$ averages. After the shift back by $j_i$ any translated start is within $j+jh\le2jh\le d/32$ of the original tuple. Each corresponding higher difference has total order $j+1$. For $h<H$ its estimate is

$$
 d^j h^{-j} (h/d)^{(j+1)(1-\theta)}
       =(h/d)^{1-(j+1)\theta}
       \le (h/d)^{1/2}
$$

for sufficiently large $\beta$ at fixed $j$. The largest step has $H\ge2$ and $d/H<128(j+1)$. The top-order cost $(d/H)^{j\theta}$ is therefore bounded even if $H=2$. Summing the dyadic half powers is uniformly bounded. The last step equals the original stencil because

$$
 2^{-j_i} E_{i,-j_i}(E_{i,2}-1)^{j_i}
    =\left(\frac{E_{i,1}-E_{i,-1}}{2}\right)^{j_i}.
$$

This holds also across any spin seam. The case $j=0$ follows directly at order zero. Multiplying by $(1+d)^j$ costs only a fixed factor at these separations. The same argument propagates the vanishing prefactor on $d\ge\delta N$, where one can use $N^j$. This proves (6).

Cauchy differentiation in $z$ gives $\ell!R^{-\ell}$. For the additive increment $u$ with $|u|\le(1+m)R/2$, the branch through zero satisfies

$$
 |\log(1+u/(1+m))|
   \le \frac{|u|}{1+m-|u|}
   \le\frac{R}{2-R}\le R .
$$

The additional factor $(2/(1+m))^\ell$ is uniformly bounded for each fixed order. The center radius, mass selection and profiles are held fixed throughout. For $d<128(j+1)$ the fraction of tuples is at most $C_{j,k}/N$ by the pair union bound. The full contact estimate at every shifted tuple with exponent loss one gives the stated vanishing contribution. For the separated tuples the neighboring-gap count applies directly to $B_*^p$. Its small-gap power is $1-p(k-2)/(2(k-1))$, positive in the stated range and equal to one at $k=2$. For odd $k$ the ordered coefficient is zero by parity. This verifies (1) with the supremum taken inside the sum.

## Pair estimate including contacts

The comparison to the free pair on the same thermal lattice is uniform on the larger real mass interval. Differentiating the free Wilson inverse gives $-D_m(1)^{-2}$ since $\partial_m D_m(1)=1$. Its norm is bounded by the reciprocal singular value squared. On the shifted grid the four-dimensional shell count gives a uniform normalized bound on this sum, including zero mass, and the time phases have modulus one. The real mass change along the diameter is at most $C_J r$. Comparing both real endpoints to their free values proves a uniform vanishing diameter bound for $A_z-A_0$. The half-disk argument then gives the same conclusion on $|z|\le R$.

For bounded $d$ every shifted tuple is covered by this difference estimate. For unbounded $d$, $B_*=1$. At the top dyadic step the bounded factor $(d/H)^j$ preserves vanishing. For the remaining steps (6)'s proof bounds the contributions for $A_z$ and $A_0$ separately by $C(h/d)^{1/2}$. Their difference also has the direct stencil bound $C(d/h)^j\sup|A_z-A_0|$. The terms with $h/d<\alpha$ sum to at most $C\sqrt\alpha$, while those with $h/d\ge\alpha$ are bounded in number at fixed $\alpha$ and vanish uniformly. Taking the limits in this order proves the weighted difference bound. Every positive mass derivative removes the subtracted constant, proving (7) for both mass conventions.

## Original Ward readouts

I checked B08 equations (2.1)–(2.2), (3.1)–(3.2) and the physical reflection equations (1)–(5) directly. The sink spinor multiplies on the left of the probe correlator. The two trace matrices are $C$ and $C\gamma_0$. The temporal Clifford matrix anticommutes with the electric bivectors and commutes with the magnetic ones, giving $S_0=\gamma_0\chi-2T_0$ and $T_0=\gamma_0\chi^E$. Thus

$$
 s_1=\partial_0^c c_2-2\tau_1,\qquad
 s_2=\partial_0^c c_1-2\tau_2 ,
$$

$$
 \frac{P}{Z_N^2}=s_2\tau_1-s_1\tau_2
 =(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2,\qquad
 \frac{\widehat\delta}{Z_N^2}=c_1\tau_2-c_2\tau_1.
$$

The terms with two mixing readouts cancel in the numerator. Two constant profiles contribute $N^{-3}$, canceled by the $N^3$ translates for each displacement. Restoring the two original fields contributes $g^2$ per pair. At $t=N/3$, the $s_i$ and $\tau_i$ sinks each take one centered difference, while $c_i$ takes none. This gives exactly the two powers of $N$ for $P/Z_N^2$ and one for $\widehat\delta/Z_N^2$, with common divisor $g^4$. The product rule splits the fixed weight as $R^a R^{\ell-a}$. Each factor already includes the denominator derivatives. The original negative exponent gives the sign $(-1)^{\ell+s}$ for $s$ nonconstant partition factors in the additive Taylor expansion, in agreement with the scalar insertion formula. The logarithmic derivative includes all chain terms.

The same separated bound holds uniformly on the $z$ disk, so each weighted normalized determinant has a vanishing supremum there. The Taylor remainder through order $l$ on $|z|\le qR$ is bounded by that supremum times $q^{l+1}/(1-q)$. This establishes the last assertion in its stated mass coordinate.

## Checks executed

All **4,327** submitted assertions passed. My independent exact checks passed **16,033** assertions.

* **6,611** checked the Cayley map, half-disk geometry, radius constants, largest dyadic step, Cauchy margins, geometric tails, the mass change of variable and Taylor bounds.
* **5,075** checked translation operators on antiperiodic grids as full signed stencils, including multiple wraps, mixed orders, individual doubling identities and recovery across a chain of dyadic scales.
* **224** checked the physical Clifford and charge matrices, direct four-leaf electric and magnetic spinor contractions with all three colors, both trace readouts, cancellation and Cramer's rule for the normalized determinants.
* **4,123** checked the ordered scalar insertion expansion, logarithmic versus additive derivatives through order seven, both normalized determinant products with split radius factors and the shifted inverse-square shell bound at even and odd periods.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
