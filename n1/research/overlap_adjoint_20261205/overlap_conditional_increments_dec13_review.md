# Independent review of overlap conditional increments

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18 route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept the fieldwise coefficient inequality, conditional disintegration, analytic inverse bound, mixed-term Jensen tail, and physical-increment identity under the separately pinned pressure estimate. The polar-stencil constant and all finite algebra check out. The result is conditional: it does not establish the required interacting pressure estimate, an improved zero-mass derivative bound at the first coarse resolution, or normalization of the restored physical terminal source.

The issue contribution is accurately scoped. The note identifies fixed-law Taylor estimates and the physical variance identity from Issue #305 comment 7665993182, and joint tests from comment 7666005874, as proposed inputs. This review does not promote those comments into independent analytic suppliers.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `970937313f7d0401520e0fe964faa7b081dba314` |
| Reviewed tree | `4a4d1f5f637204f99030a1a57e98d449e5aaae7b` |
| Reviewed parent | `ce1fc6223e7c006cee78a02c1a00d589ce9fa766` |
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` |
| Input-main tree | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Note | `n1/research/overlap_adjoint_20261205/overlap_conditional_increments_dec13.md` |
| Note blob | `a1c7d9dfc1d88bc553c9f32d2aa44aa825510781` |
| Checker blob | `b7dc7880b5a68adf2d67039c9eec810f23d85872` |

The cited supplier pins are:

```text
measure_and_chiral.md                    1fd51842e3580d4434ec28a75565c891257b1d13
spectral_mass.md                         a810a09999f758d7e4cd4db668409fff03e6bf27
two_sided_low_mode_count.md              d99972aa42c991a3c4990bc64b7ed5df99848bba
overlap_prescribed_pressure_dec13.md     005ec3d17102bb872084e78e511a3a28a1c0748e
overlap_physical_tails_dec12.md          92039632f5cde84b7544a7acff655c59e5091c05
whole_coarse_haar_covariance_20261212.md 811434d856895a272c14a55992e59a220797a380
massless_top_law_fluctuations_20261212.md 1bcc5c2781bef940b84dc2e334cb4394e24fcae1
```

The pressure commit ce1fc622 is treated as a separate supplier, as requested. No pressure claim is independently certified here.

## Replay and independent checks

The immutable checker was replayed:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_conditional_increments_dec13.py
overlap conditional increments: 41671 exact assertions passed
```

The input-to-commit whitespace check produced no output:

```text
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75..970937313f7d0401520e0fe964faa7b081dba314
```

Independent checks passed:

1. Exact rational coefficient products for several volumes and spectra verified coefficient nonnegativity, total mass one, the mark recurrence, and the lower bound for the nonconstant part.

2. An independent finite-fiber mixture calculation with null fibers verified
   the exact identity
   V(x;f)-V(0;f)=integral v_+ plus the between-mean term, including z_0=0 and z_+=0 cases.

3. Independent layer-cake threshold checks verified the minimum of the total-mass bound and the exponential-tail bound used for the conditional mean-energy term.

4. Direct arithmetic verified the polar-stencil constants 96, 49, 64, 3/98, the disk constants 312 and 1/2, and the squared-dilation factor 768.

These finite checks cover algebra and conditioning identities only. They do not prove the pressure estimate, the whole-coarse conditional comparison, the analytic Wilson resolvent estimate, or the gauge-integrated normalization.

## Polar stencil and coefficient recurrence

For each site there are eight distinct oriented neighboring columns. Each has twelve spin-colour components and unit seam sign, so

$$
\|H_0-H_0^\dagger\|_{\mathrm{HS}}^2=8\cdot12V=96V.
$$

With H_0=V_{\mathrm{pol}}S, S=(H_0^\dagger H_0)^{1/2}, \|S\|\le7, and 2D=1+V_{\mathrm{pol}},

$$
96V
\le4\|(V_{\mathrm{pol}}-1)S\|_{\mathrm{HS}}^2
\le16\cdot49\|1-D\|_{\mathrm{HS}}^2
=64\cdot49\sum_i(1-v_i).
$$

Therefore

$$
\sum_i(1-v_i)\ge\frac{3V}{98}.
$$

The physical polynomial is a product of 3V quartet factors v_i+x(1-v_i). Replacing a remaining v_i in every degree-j term by 1-v_i produces a degree-(j+1) term at least the old term times 1-v_i. Each new term is counted j+1 times. Hence, without division by any v_i,

$$
(j+1)p_{2j+2}\ge\left(\frac{3V}{98}-j\right)p_{2j}.
$$

For j at most 3V/196, iteration gives

$$
p_{2j}\ge\frac{(3V/196)^j}{j!}p_0\ge p_0.
$$

Since p_+(x) is the sum of all nonconstant terms,

$$
\frac{3V}{98}x p_0\le p_+(x)\le x.
$$

The argument remains valid at exact kernels because it never divides by a singular value.

## Conditional disintegration and energy moments

For each selected law, write its density relative to the common gauge reference and disintegrate over the shared coordinates y. The two conditional hard fields are independent given y. The prescribed terminal products are functions of y, so both copies have the same endpoint data and the same coarse/tree comparison words.

The fieldwise comparison is

$$
\sum_{e\ \mathrm{positive\ links}}\|U_e-U'_e\|^2
\le768\bigl(E(U)+E(U')\bigr).
$$

The number 768 is two copies of the 384 one-end word bound. It remains valid when the conditional laws differ because it is a deterministic inequality for any two hard fields with the same shared coordinates.

For the coefficient densities, the recurrence gives a pointwise ratio bound by the vacuum denominator; for p_+(x), use p_+(x)<=x and the lower bound on its integral. Together with the pinned pressure/tail supplier this gives, for every selected law,

$$
\mathbb E e^{\beta E/16}\le e^{C_rV},
\qquad
\mathbb E E\le\frac{C_rV}{\beta}.
$$

This is the only place where the pressure estimate is used. The prescribed-product and unrestricted cases retain their own integrals; no cross-law normalization is silently made.

## Analytic inverse and coefficient variance

For fixed terminal rows of norm at most one, define

$$
G_z=\left(D+z(1-D)+Q_3^TQ_3\right)^{-1},
\qquad
f_z=b^{-1}F_iQ_bG_zC^{-1}Q_b^TF_j^T.
$$

On the disk with R=1/1248, the pinned zero-probe bounds give \|G_z\|<=312. After the exponential distance conjugation, the bound is at most 624; the Neumann series therefore converges on a neighborhood of the closed disk.

For the two conditional fields,

$$
G_z-G'_z=-(1-z)G_z(D-D')G'_z.
$$

The supplied resolvent and stencil estimates, with the left and right row factors retained, give

$$
|f_k(U)-f_k(U')|^2
\le R^{-2k}2048\cdot312^4(1+2^{20})^4b^{-6}
\sum_e\|U_e-U'_e\|^2.
$$

The Cauchy factor R^{-2k} is the full derivative scope: the statement is for every fixed Taylor coefficient k, with no claim of a uniform bound as k grows.

Using the 768 comparison and the energy moment, with V=32^4b^4, gives the integrated conditional variance scale

$$
\operatorname{Var}_{\mathrm{cond}}(f_k)
\le\frac{C_rR^{-2k}}{\beta b^2}.
$$

For two independent conditional copies, one-half of the mean squared difference is exactly the conditional variance, so no independence across different y fibers is needed.

## Mixed variance identity and Jensen tail

At each y let z_0,z_+ be the unnormalized masses, h_0,h_+ the conditional means, and v_0,v_+ the unnormalized variances. The mixture expansion gives exactly

$$
V(x;f)-V(0;f)
=\int v_+\,dy
+\int\frac{z_0z_+}{z_0+z_+}|h_0-h_+|^2\,dy.
$$

The zero-denominator convention makes this identity valid when either fiber is absent. The first term is controlled by the conditional variance estimate.

For the second term, conditional Jensen and the fieldwise link comparison give

$$
|h_0-h_+|^2
\le C R^{-2k}b^{-6}\bigl(e_0(y)+e_+(y)\bigr).
$$

The weight w=z_0z_+/(z_0+z_+) obeys w<=z_+ and w<=z_0. For the e_0 term, the energy exponential moment gives

$$
\int_{e_0\ge t}w\,dy
\le\min\left\{Z_+(x),\,
Z_0\exp\left(C_rV-\frac{\beta t}{16}\right)\right\}.
$$

Integrating this layer-cake bound yields the logarithmic mass-ratio term and therefore

$$
0\le\frac{V(x;f_k)-V(0;f_k)}{Z_+(x)}
\le\frac{C_rR^{-2k}}{\beta b^2}
\left(1+\frac{\log^+(98/(3Vx))}{V}\right).
$$

The lower bound Z_+(x)>=(3V/98)xZ_0 was used only to replace Z_0/Z_+(x). The deterministic disk estimate supplies the separate upper bound C R^{-2k}/b^2. For x at least e^{-AV}, the logarithmic correction is bounded by a constant depending on A.

The normalized variance relation is algebraically exact:

$$
\frac{V(x;f)}{Z_m}-\frac{V(0;f)}{Z_0}
=\frac{Z_+(x)}{Z_m}
\left(
\frac{V(x;f)-V(0;f)}{Z_+(x)}
-\frac{V(0;f)}{Z_0}
\right).
$$

## Derivative scope and remaining obstruction

At the first coefficient p_2, the right derivative is

$$
V'(0+;f)
=\int v_1\,dy
+\int_{\{z_0z_1>0\}}z_1|h_0-h_1|^2\,dy.
$$

At z_0=0 the mixed term vanishes, and at z_1=0 both terms vanish. Since p_+(x)/x<=1, the fixed-cutoff difference quotient is integrable. Polarization extends the same argument to cross covariances.

The expansion of the normalized variance through order m^2 uses only f_0,f_1,f_2 and the displayed right derivative. It does not require differentiating conditional means as functions of m. However, the improved bound for the mixed term at x=0 is not obtained: w/x is not uniformly bounded by z_0 there. The note correctly leaves the required upper bound on P_2/Z_0 and the normalization of the restored physical terminal source unresolved.

## Scope

This is a conditional finite-cutoff analytic increment estimate for the specified positive laws and prescribed fibers. It does not prove the pressure supplier, a uniform interacting gauge integral over the pointwise witnesses, a massless vacuum denominator bound at the required scale, the normalized two-row Ward estimate, reflection positivity, continuum reconstruction, or closure of C14/C18. No grade or milestone change follows.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
