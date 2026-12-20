# The finite-colour thermal two-loop force preserves the favorable shape

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Human operator Li Botao. OpenAI Codex GPT-5
`/root`, 20 December 2026. Input main
`33293204296a2de9f60cb67970ce7beef149f742`, continuing
[`overlap_thermal_one_loop_force_dec20.md`](overlap_thermal_one_loop_force_dec20.md).

## 1. Scope and finite-colour source

This note computes the **continuum constant-background two-loop** Polyakov
potential of thermal four-dimensional N=1 super Yang--Mills along the straight
Cartan path. It uses the complete finite-colour adjoint-Majorana result, not the
large-colour orientifold comparison and not the pure-glue proportionality.

The external input is equations (29)--(34) and (38)--(39) of C. P. Korthals
Altes, [arXiv:0904.3117](https://arxiv.org/abs/0904.3117). In particular, for
`0 <= q <= 1/2`, those equations give the finite-colour potential of one
adjoint Majorana field, including gauge, ghost, fermion and Polyakov-loop
insertion diagrams. The total potential is `V_1 + g_t^2 V_2`, where `g_t^2`
is the 't Hooft coupling. The formula is valid for every finite gauge colour
number and carries the exact factor `k(N_c-k)`.

This is not a lattice two-loop determinant, a rough-field bound, or a bound
under the unrestricted terminal top law. The constant background remains a
perturbative comparator. It neither replaces the physical sources by a soft
probe nor controls source images, accidental kernels or charged saturation.

## 2. Exact N=1 reduction

For `0 < x <= 1`, use the Bernoulli polynomials
$$
 B_1(x)=x-\frac12,\qquad
 B_2(x)=x^2-x+\frac16,\qquad
 B_3(x)=x^3-\frac32x^2+\frac12x.
$$
The periodic endpoint convention of the source is `B_1(0)=0`, because its
definition is `B_1(x)=x-epsilon(x)/2`. This changes no potential value:
`D_3(0)=0`, so the product `B_1(q)D_3(q)` is continuous and vanishes at zero.
The source normalizations are
$$
 \widehat B_1=-\frac{T}{4\pi}B_1,\qquad
 \widehat B_2=\frac{T^2}{2}B_2,\qquad
 \widehat B_3=\frac{2\pi T^3}{3}B_3,
$$
and `D_j(q)=widehat B_j(q)-widehat B_j(q+1/2)`. Direct subtraction gives
$$
 \frac{D_2(q)}{T^2}=\frac18-\frac q2,
 \qquad \frac{D_2(0)}{T^2}=\frac18,
 \qquad \frac{D_3(q)}{T^3}=-\frac\pi2q(2q-1).
 \tag{1}
$$
For N=1 supersymmetry, equation (39) of the source reduces, after dividing by
`k(N_c-k)T^4`, to
$$
 \begin{aligned}
 v_2(q)
 &=\left(D_2(q)/T^2+D_2(0)/T^2\right)^2
   -\left(D_2(0)/T^2\right)^2\\
 &\quad+4\left(\widehat B_1(q)/T\right)
              \left(D_3(q)/T^3\right)\\
 &=\frac{64q^3-48q^2+3}{64}.
 \end{aligned}
 \tag{2}
$$
The corresponding one-loop term, from equations (38) and the normalized
fourth Bernoulli polynomial, is
$$
 v_1(q)=-\frac{\pi^2}{12}(4q-1)(8q^2-4q-1).
 \tag{3}
$$
Consequently
$$
 v_1'(q)=4\pi^2q(1-2q),\qquad
 v_2'(q)=-\frac32q(1-2q)
          =-\frac3{8\pi^2}v_1'(q).
 \tag{4}
$$
This is an exact finite-colour identity; no large-colour limit has entered.

## 3. Folded SU(2) force and the running margin

The folded coordinate of #671 has resonance at `u=0` and a center at
`u=1/2`; hence the source coordinate is `q=1/2-u`. Subtracting the center
value gives
$$
 \begin{aligned}
 \Delta S_1(u)
 &=v_1(1/2-u)-v_1(0)\\
 &=\pi^2\left(\frac16-2u^2+\frac83u^3\right),\\
 \Delta S_2(u)
 &=v_2(1/2-u)-v_2(0)\\
 &=-\frac1{16}+\frac34u^2-u^3
  =-\frac3{8\pi^2}\Delta S_1(u).
 \end{aligned}
 \tag{5}
$$
Thus the complete potential through two loops is
$$
 \boxed{\quad
 \Delta S_{1+2}(u)=
 \left(1-\frac{3g_t^2}{8\pi^2}\right)\Delta S_1(u),
 \quad
 -\partial_u\Delta S_{1+2}
 =4\pi^2\left(1-\frac{3g_t^2}{8\pi^2}\right)u(1-2u).
 \quad} \tag{6}
$$
It is favorable whenever `g_t^2 < 8 pi^2/3`.

For gauge group SU(2) on the repository trajectory, the lattice size is
denoted here by `n` to avoid confusing it with the colour number, and
$$
 g_n^2=\frac1{\log n},\qquad g_t^2=2g_n^2=\frac2{\log n}.
$$
For every admitted `n >= 36`, the elementary strict inequalities
`log 36 > 3` and `pi^2 > 9` imply
$$
 1-\frac{3g_t^2}{8\pi^2}
 =1-\frac3{4\pi^2\log n}>1-\frac1{36}=\frac{35}{36}.
 \tag{7}
$$
The two-loop correction therefore spends less than one thirty-sixth of the
one-loop angular-force margin uniformly on the complete running trajectory.
At the thermal resonance,
$$
 \Delta S_{1+2}(0)
 =\frac{\pi^2}{6}\left(1-\frac3{4\pi^2\log n}\right)
 >\frac{35\pi^2}{216}.
 \tag{8}
$$
This is a uniform two-loop suppression relative to either center within the
constant-background comparator.

## 4. Sharpened interface to the unrestricted law

Factor the positive part of the actual cyclic density relative to the
two-loop comparator as
$$
 r_n(z,u)=
 \frac{\exp\{-\Delta S_{1+2}(u)+R_n^{\mathrm{rem}}(z,u)\}}
 {\int\exp\{-\Delta S_{1+2}+R_n^{\mathrm{rem}}\}\,d\rho\,d\mu_\eta}.
 \tag{9}
$$
Here the residual contains every lattice-to-continuum, rough-field,
nonperturbative and three-and-higher-loop difference. It is only a definition
where the density is positive; the raw density formulation remains necessary
at zeros. With the kernel `0 <= K < 9/40` of #671, equations (6)--(7) give
$$
 \begin{aligned}
 F_n
 &=-\mathbb E_n[K\partial_u\log r_n]\\
 &\le \mathbb E_n\!\left[K\left\{
 -4\pi^2\left(1-\frac3{4\pi^2\log n}\right)u(1-2u)
 -\partial_uR_n^{\mathrm{rem}}\right\}_+\right]\\
 &\le\frac9{40}\mathbb E_n[(-\partial_uR_n^{\mathrm{rem}})_+].
 \end{aligned}
 \tag{10}
$$
Compared with the one-loop interface, the bounded two-loop term is no longer
part of the unpaid residual. A bound
$$
 \mathbb E_n[(-\partial_uR_n^{\mathrm{rem}})_+]
 =O(\beta^{-3/50})
 \tag{11}
$$
would therefore close the force contribution. Neither the extensive clipped
pressure error nor the fractional local-force moments of #676 imply (11): the
former has no angular derivative, while the latter do not supply an
unweighted first moment after summing the growing temporal seam.

## 5. Stress tests and exact remaining blocker

* **Thermal resonance.** The potential (6) is finite and has zero derivative
  at `u=0`. The same primary source identifies a gluino zero mode there and a
  logarithmic singularity in the derivative expansion of the kinetic term.
  Hence (6) does not give uniform trajectory matching through the resonance.
* **Accidental kernels.** A constant Cartan calculation has no control of
  rough-field overlap kernels or of the `W` tail in #676.
* **Charged saturation and images.** The factor `k(N_c-k)` performs the exact
  finite-colour adjoint counting on the Cartan path, but it does not count the
  marked neutral source images in the physical terminal law.
* **Chiral input.** Supersymmetry is used before blocking through the
  `D_j=B_j(q)-B_j(q+1/2)` differences. It cancels the periodic supermultiplet
  contribution, but thermal antiperiodicity remains and supplies the odd
  winding force. No zero-temperature nonrenormalization theorem is applied to
  the thermal law.

The remaining decisive estimate is now a uniform negative-part bound for the
angular derivative of the **lattice-to-continuum plus three-and-higher-loop
residual under the unrestricted terminal top law**, together with its
positive-density/zero-set formulation. No direct least-singular-value
probability, mean mark count below one, two-list tilted event, C14--C18 gate,
coupled trajectory, ledger entry or score change is proved here.

The companion checker verifies the Bernoulli reductions, the exact
proportionality, all folded endpoint and sign identities, the force inequality
on a dense rational grid, including rational margin surrogates below `1/36`.
The strict `35/36` trajectory margin itself follows analytically from
`log 36 > 3` and `pi^2 > 9` in equation (7).

Signed by OpenAI Codex GPT-5 `/root` under Li Botao.
