# Independent technical review of the Wilson inverse block moments

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(8). No correction required.** The constants are uniform in the specified site pair. The result permits arbitrary complex perturbations in the stated operator ball and deterministic weights in (8). It leaves the spatial maximum, unshifted inverses on bad fields and critical tuning open.

I authored the upstream geometric transport argument and previously reviewed related Wilson results including the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, end intervals, scaled spectators, heat weights, cyclic limit, spacetime rows and complex sources. I independently checked the present one-face comparison, ordered paths, energy estimates and two-sided identity.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main and sole parent | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Reviewed commit | `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da` | `132943add24717c4a3b4fc5a57e647fbeb0e1baf` |

The two additions on `work/270-wilson-local-moments` are listed first. Paths are relative to `n1/research/november_majorana_transfer_20261201`. The next seven entries match all seven direct supplier pins. The remaining ten document supporting calculations and prior authorship. All seventeen existing files agree with the parent.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_block_exponential_dec13.md` | `1ddc914dcef8b7f5bf3539853895dfb0b58d6347` | `aa17d651b17cce5709005ca3f7af925dde5684e0dbb114915717768031280622` |
| `check_wilson_block_exponential_dec13.py` | `62b5996cf273b8f4eb6b9a4d70b5baa0fa7695eb` | `e7fa97d7ae6952c1660c29114e3eca134013ceb47211f141f811adcda1c8f855` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` | `bfedd9066c10b90320300cfb5dbbb797fa0002bfb3f735098f09a05efc5216af` |
| `../joint65_20261211/joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` | `fd768fafd0701e09aa7f945690eb35ef46d0d2edfea2fc1b1915c0bd57ac1f79` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` | `68f2a8922604aaf88aea8c2b1980fdc493086f6c29fb3861af8dac576bf6e803` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |

KaTeX 0.16.21 parsed 16 displayed and 139 inline expressions in the manuscript in strict mode.

## Signed restoration and marginal estimates

Take the original thermal law with periodic gauge and spatial spin, antiperiodic temporal spin and volume $V=N^4$. Both parities are allowed. With $\beta=4/g^2$ and $\beta/\log N$ in a compact positive interval, $\log V\le C\beta$ and $g^{-4}=\beta^2/16$. For the fixed residual constants $0<c<c'<2G_0+4I_W$ the mass band $-cg^2<m\le1/2592$ eventually lies in one compact interval $J\subset(-1,\infty)$. The all-periods hypotheses $N\ge36$ and $4\le\beta\le B_0\log N$ follow for a fixed $B_0$.

For $D=D_W(m)$, the normalized Pfaffian $P_m=\operatorname{Pf}(-CD)/\operatorname{Pf}(C)$ with charge $C$ satisfies $P_m^2=\det D$. The latter is real by chirality. On the no-defect event $G$, residual inverse (1) keeps it nonzero up to the fixed endpoint $m_1$, and accretivity keeps it nonzero above. The boxes are independent of $m$. Continuing from the positive leading term $(-m)^{6V}$ gives $P_m>0$ on $G$. The spin orientation is that of shifted winding §1. Defect cost (2) gives $Z_m=\int P_m\,d\mu_\beta>0$ with the original gauge weight $d\mu_\beta$.

For the exact set $S$ of bad boxes, $P_S$ projects onto their sites and $M_S=D+c'g^2P_S$. Its shifted vacuum $p_S$ is nonzero on the sector $\Omega_S$. At the fixed squared radius $t_0$ the exterior remainder satisfies

$$
 |p_S|\|R_S\|_{t_0}\ge |p_S||R_S(0)|=|P_m|.
$$

This uses the constant coefficient of the undivided polynomial even at $P_m=0$. On $G$ the remainder is one. Above $m_1$ take $G$ to be all fields. Exterior restoration (1) therefore gives for the stated positive measure $d\nu_*=|p_S|\|R_S\|_{t_0}\,d\mu_\beta/Z_m$ and any bounded test $f$,

$$
 \left|\int f\,d\nu_*-\frac{1}{Z_m}\int fP_m\,d\mu_\beta\right|
 \le 2\|f\|_\infty\nu_*(G^c)
 \le 2\|f\|_\infty V e^{-\kappa/g^4},
 \qquad \nu_*(1)\le1+V e^{-\kappa/g^4}.
$$

The exponent comes from the volume per residual box in residual boxes (1), with the fixed exterior cost absorbed before summing sectors. The defect cost, heat bound and determinant comparison used in exterior restoration apply to the shifted matrix throughout.

For a spatial face deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ the signed integral is a positive slice expectation. All periods (1) allows a smaller positive exponent by monotonicity on that slice. In particular the surface term in its (5) obeys $N^{-1}\le e^{-s/(2B_0)}$ through $0\le s\le2\beta$, as required for the exponential moment.

For a temporal face, work in the physical trace of signed pressure §2 and signed thermal electric spectrum (2)–(3). Thermal tails §2 uses $8\mid N$ in its slab construction. A single replacement uses only the transition kernel. In temporal gauge on this transition multiplication by $e^{\alpha\beta E_f}$ changes that bond kernel from $e^{-\beta E_f}$ to $e^{-(1-\alpha)\beta E_f}$. Both central convolutions commute with left and right endpoint actions. Thus the gauge projection, holonomy and spatial Fock multiplier stay in the trace. Cyclicity allows a marked seam. No division of the time axis into slabs is needed.

At coupling $x>0$, doubled spin $l\ge0$ and dimension $\nu=l+1$, the class Haar integral gives the multiplier

$$
 \lambda_l(x)=\frac{2e^{-x}}{\pi\nu}
 \int_0^\pi e^{x\cos\theta}\sin\theta\sin(\nu\theta)\,d\theta
 =\frac{2e^{-x}}{x}I_\nu(x)
$$

by parts, with $I_\nu$ the modified Bessel function. For successive dimensions the power series gives

$$
 \frac{I_{\nu+1}(x)}{I_\nu(x)}
 =\frac{d}{dx}\log\!\big(x^{-\nu}I_\nu(x)\big)
 =\frac{d}{dx}\log\int_{-1}^1 e^{xt}(1-t^2)^{\nu-1/2}\,dt .
$$

The last derivative increases by the positive variance of $t$ under this normalized weight, as in signed electric flux §4. For $0<\alpha\le1/2$ telescoping over successive dimensions and substituting $t=s/(1-\alpha)$ in the trivial representation gives

$$
 \begin{aligned}
 \frac{\lambda_l((1-\alpha)\beta)}{\lambda_l(\beta)}
 &\le\frac{\lambda_0((1-\alpha)\beta)}{\lambda_0(\beta)}\\
 &=(1-\alpha)^{-3/2}
 \frac{\int_0^{2(1-\alpha)}e^{-\beta s}
           \sqrt{s(2-s/(1-\alpha))}\,ds}
      {\int_0^2 e^{-\beta s}\sqrt{s(2-s)}\,ds}
 \le 2^{3/2}.
 \end{aligned}
$$

Tensoring with the other positive bond factors, congruence by the spatial and Fock square root and restriction to Gauss invariants give $0\le T_*'\le2^{3/2}T_*$ for the marked and original transfers. The positive trace-class factors at finite volume permit

$$
 0\le\operatorname{Tr}\!\left(T_*^{(N-1)/2}T_*'T_*^{(N-1)/2}\right)
 =\operatorname{Tr}(T_*^{N-1}T_*')
 \le2^{3/2}\operatorname{Tr}(T_*^N).
$$

This argument works without commutation of the two transfers. Choose a common $\alpha$ in the spatial and temporal bounds. Since $0\le E_f\le2$, restoration costs at most $2\exp(2\alpha\beta+\log V-\kappa\beta^2/16)$, proving (2).

For the quaternion scalar $q_0=\operatorname{tr}_{\mathbf2}U_f/2$, the adjoint rotation has trace $4q_0^2-1$. Thus with $C_2$ from (2) and moment exponent $p\ge2$,

$$
 \begin{aligned}
 \|1-\operatorname{Ad}U_f\|_{\rm HS}^2&=8(1-q_0^2)\le16E_f,\\
 \left(\int\|1-\operatorname{Ad}U_f\|_{\rm HS}^p\,d\nu_*\right)^{1/p}
 &\le4 C_2^{1/p}\left(\frac{p}{2e\alpha\beta}\right)^{1/2}.
 \end{aligned}
$$

The maximum of $t^{p/2}e^{-\alpha\beta t}$ is attained at $p/(2\alpha\beta)$. This proves (3) uniformly, including inversions and traversals with multiplicity.

## The energy bounds and the ordered paths

Write $H=\operatorname{Re}D_W(0)+g^2 1$ and use spin chirality $\mathrm{chir}$. Then $g^2 1\le H\le(8+g^2)1$ by the four unitary shifts, and $H$ commutes with chirality. For the Hermitian $A=\mathrm{chir}\,D$ and $B=\mathrm{chir}(M_S+E)$, the perturbation radius $(c'-c)g^2/4$ lies inside the residual inverse (1) radius $m+cg^2+(c'-c)g^2/4$. Hence

$$
 \|H^{1/2}B^{-1}H^{1/2}\|_{\rm op}\le C,\qquad
 \|B-A\|_{\rm op}\le (c'+(c'-c)/4)g^2.
$$

Above $m_1$, $\operatorname{Re}(D+E)\ge(m_1-\|E\|_{\rm op})1\ge(m_1/2)1$ eventually. Local rows (2) uses the site length inequality under unitary covariant shifts and $N^{-1}\le g$ in the torus Sobolev bound. Its dual gives $\|H^{-1/2}v\|_2\le C\|v\|_{4/3}$ in site counting norms, proving (4). For unit vectors $u,v$ each supported at one site,

$$
 |u^\dagger B^{-1}v|
 \le C\|H^{-1/2}u\|_2\|H^{-1/2}v\|_2\le C.
$$

The twelve slots only change the constant for a Hilbert–Schmidt block. All estimates are fieldwise.

For the free thermal matrix $D_{\rm f}$ the momentum $k$ has temporal component shifted by $\pi/N$. With $w_i=1-\cos k_i$ in axis $i$, thermal mass response (2) gives the squared free singular value

$$
 q_m(k)^2=m^2+2(1+m)\sum_{i\ {\rm axes}}w_i
       +2\sum_{\substack{i<j\\{\rm axis\ pairs}}}w_iw_j
       \ge m^2+c_J|k|^2 .
$$

Projected residual (4) uses transported resolvent §2 at zero spectral height. The thermal grid avoids the origin at both parities. At momentum scale $h\ge1/N$ the normalized sample count is at most $Ch^4$ and each order $l$ derivative of the localized inverse costs $C_l h^{-1-l}$. Summation by parts gives $C_l h^3(1+h\,\operatorname{dist}(z,y))^{-l}$ per dyadic piece, with the last piece cut below the first thermal sample. Summing for $l>3$ gives for $G_{\rm f}=(\mathrm{chir}\,D_{\rm f})^{-1}$ and $r_y(z)=1+\operatorname{dist}(z,y)$,

$$
 \|G_{\rm f}(z,y)\|_{\rm HS}\le C r_y(z)^{-3}.
$$

This deterministic bound uses no exceptional event.

Take $T=(\beta/p)^{1/4}\ge4$. Then $3T+2<N/2$ eventually since $p\ge2$. In the column at $y$ use the diagonal color transport $U(\cdot,y)$ and the radial cutoff $\chi$ of §3. For $K=U\chi G_{\rm f}$ columnwise, $L=AK-1$ and $A_{\rm f}=\mathrm{chir}\,D_{\rm f}$ the expansion in smoothed transport §3 is

$$
 L_y=(AU-UA_{\rm f})\chi(G_{\rm f})_y
              +U[A_{\rm f},\chi](G_{\rm f})_y ,
 \qquad
 \|K_y\|_{\rm HS}^2\le C\sum_{\substack{r\ge1\\{\rm shells}}}r^{-3}\le C'.
$$

Here $U(y,y)=1$ and $\chi(1)=1$. Only the eight off-site hops contribute. For a neighbor $z'$ of $z$, append the hop $z'\to z$ to the ordered path to $z'$. Each adjacent perpendicular swap replaces one two-hop transport by the other side of a single face. Multiplication on both sides by unitary transports preserves their Hilbert–Schmidt difference, equal to the face chord. The number of swaps is bounded by the length of the original path, at most $r=r_y(z)$. Opposite steps then cancel. All displacements in support share one lift. The seam sign belongs to the free spin stencil, with the same total sign on both routes. From (3) and the triangle inequality in $L^s(d\nu_*)$ the path cost is $Cr\sqrt{s/\beta}$ for $s\ge2$. The adjacent free block costs $Cr^{-3}$. The cutoff difference costs $1/T$ on $T/2\le r\le3T$. This proves (5) without a joint face law.

Let $\|\cdot\|_s$ on scalar random variables denote the $L^s(d\nu_*)$ norm. Minkowski at exponent $3s/4$ moves this norm inside the counting norm of exponent $4/3$. Apply (4) separately on the twelve input slots and sum over shells. The bounded total mass absorbs the norms of deterministic terms.

$$
 \begin{aligned}
 \big\|\,\|H^{-1/2}L_y\|_{\rm HS}\,\big\|_s
 &\le C\sqrt{s/\beta}
   \left(\sum_{\substack{1\le r\le3T\\{\rm shells}}}r^{1/3}\right)^{3/4}
    +C(T^4T^{-16/3})^{3/4}\\
 &\le C(T\sqrt{s/\beta}+T^{-1}).
 \end{aligned}
$$

For $L'=BK-1$ and $L''=B^\dagger K-1$ each extra column costs at most $Cg^{-1}\|B-A\|_{\rm op}\|K_y\|_{\rm HS}\le C/(g\beta)$ after $H^{-1/2}$. Here $A^\dagger=A$. These bounds hold simultaneously for the entire complex ball. At $s=2p$, $T\sqrt{2p/\beta}=\sqrt2/T$, $1/(g\beta)=1/(2\sqrt\beta)\le1/T$. This proves (6).

## Two-sided estimate and weights

The order of the adjoints is essential. Direct multiplication gives

$$
 \begin{aligned}
 (L'')^\dagger B^{-1}L'
 &=(K^\dagger B-1)B^{-1}(BK-1)\\
 &=K^\dagger BK-K^\dagger-K+B^{-1},\\
 B^{-1}&=K-K^\dagger L'+(L'')^\dagger B^{-1}L'.
 \end{aligned}
$$

The last block at $(x,y)$ factors as

$$
 (H^{-1/2}L''_x)^\dagger
 (H^{1/2}B^{-1}H^{1/2})(H^{-1/2}L'_y).
$$

After taking the supremum, Hölder at $2p,2p$ and (4), (6) give $C(p/\beta)^{1/2}$ in $L^p$. The contribution of $K_x^\dagger(B-A)K_y$ costs $C/\beta$ by the column bound. The geometric and annular terms of $K_x^\dagger L_y$ use (5) and

$$
 \begin{aligned}
 \sum_{z\ {\rm sites}}r_x(z)^{-3}r_y(z)^{-2}
 &\le\sum_{z\ {\rm sites}}\big(r_x(z)^{-5}+r_y(z)^{-5}\big)
 \le C\sum_{\substack{r\ge1\\{\rm shells}}}r^{-2}\le C',\\
 T^{-4}\sum_{\substack{z\ {\rm sites}\\r_x(z)\le2T}}r_x(z)^{-3}
 &\le CT^{-3}.
 \end{aligned}
$$

The first line uses the smaller radius. The truncation cost is at most $CT^{-3}$ even at shortest-path ties. Since $T^{-3}\le T^{-2}=\sqrt{p/\beta}$, right multiplication by chirality restores the claimed Wilson block bound for $T\ge4$. For $T<4$ the deterministic interacting and free bounds suffice because $\sqrt{p/\beta}>1/16$.

Thus the supremum $X(x,y)$ of the Hilbert–Schmidt difference from $F(x,y)=U(x,y)D_{\rm f}^{-1}(x,y)$ satisfies (7). On each of finitely many measurable sectors, inversion is continuous on the perturbation ball by (4). A countable dense subset gives the same supremum. With $C$ from (7), monotone convergence and $j!\ge(j/e)^j$ for $j\ge1$ give

$$
 \int e^{a\beta X(x,y)^2}\,d\nu_*
 \le\nu_*(1)+
 \sum_{\substack{j\ge1\\{\rm exponential\ series}}}
 \frac{(2aC^2j)^j}{j!}
 \le\nu_*(1)+\frac{2eaC^2}{1-2eaC^2}
 \qquad (0<2eaC^2<1).
$$

This proves (1). For the deterministic weights $b_x\ge0$, their total $L_b$ and the site multiplier $W(x)=\sqrt{b_x}\,1$, the squared Hilbert–Schmidt norm is a sum of squared block norms. Consequently

$$
 \begin{aligned}
 \sup_E\|W((M_S+E)^{-1}-F)W\|_{\rm HS}^2
 &\le\sum_{x,y\ {\rm ordered\ site\ pairs}} b_xb_y X(x,y)^2,\\
 \left(\sum_{x\ {\rm sites}} b_x X(x,x)\right)^2
 &\le L_b\sum_{x\ {\rm sites}} b_x X(x,x)^2 .
 \end{aligned}
$$

When $L_b>0$, dividing by $L_b^2$ gives convex weights $b_xb_y/L_b^2$ and $b_x/L_b$ respectively. Jensen followed by (1) proves both lines of (8) with the same constants. At zero total weight each numerator vanishes. No supremum over the volume has entered.

## Reproduction

Run the shell block at the repository root. The submitted executable checks rational real residuals, Bessel and radial identities, lifted paths, shell powers and weighted block identities.

```sh
set -e
rev=8e60b23bc7ae670ce62b65d2ff3da515c99ec6da
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_block_exponential_dec13.md check_wilson_block_exponential_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_block_exponential_dec13.py" | python3 -I -B -
```

```text
8e60b23bc7ae670ce62b65d2ff3da515c99ec6da 132943add24717c4a3b4fc5a57e647fbeb0e1baf 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
A	n1/research/november_majorana_transfer_20261201/check_wilson_block_exponential_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_block_exponential_dec13.md
1ddc914dcef8b7f5bf3539853895dfb0b58d6347
aa17d651b17cce5709005ca3f7af925dde5684e0dbb114915717768031280622  -
62b5996cf273b8f4eb6b9a4d70b5baa0fa7695eb
e7fa97d7ae6952c1660c29114e3eca134013ceb47211f141f811adcda1c8f855  -
Wilson block exponential: 83946 exact checks passed
```

The independent block below ran with `python3 -I -B -`, Python 3.13.2 and SymPy 1.14.0. It tests coefficients of the variance numerator, a noncommuting transfer congruence, complex nonnormal residuals with a nondiagonal energy square root, deliberately incorrect adjoints, finite-supremum weighted powers and signed sectors. The last test uses actual noncommuting signed permutation rotations, each local closed face, and both seam directions at odd and even periods.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac
from sympy import I, Matrix, diag, eye

counts = Counter()
def check(name, condition):
    if not condition:
        raise AssertionError((name, counts))
    counts[name] += 1

# Numerator of the derivative of the adjacent Bessel ratio.
for nu in range(1, 10):
    def coeff(j):
        return Q(fac(nu), 4**j * fac(j) * fac(nu+j))
    for k in range(17):
        v = sum((2*i+2)*(2*i+1)*coeff(i+1)*coeff(k-i)
                for i in range(k+1))
        v -= sum(4*i*(k+1-i)*coeff(i)*coeff(k+1-i)
                 for i in range(1, k+1))
        check("variance", v > 0)

# Convolution order before and after a noncommuting congruence.
S = Matrix([[5, I, 1], [-I, 4, 2], [1, 2, 6]])
T, U = (S*d*S for d in (diag(4, 5, 1), diag(11, 6, 1)))
check("order", S.is_positive_definite and T*U != U*T)
check("order", U.is_positive_definite and (11*T-4*U).is_positive_semidefinite)
for N in range(3, 13):
    num = ((T**(N-1))*U).trace().expand()
    den = (T**N).trace().expand()
    check("trace", 0 < num and num**2 <= 8*den**2)

# Dense complex matrices and a nondiagonal energy square root.
def clean(M):
    return M.applyfunc(lambda x: x.expand())
K = Matrix([[I, 2, 1-I], [0, 1, -I], [1+I, 1, 1]])
J = clean(S.inv())
errors = []
for k in range(1, 7):
    B = S + Matrix([[I, 1, k*I], [1-I, -I, k], [k, I, 2]])/32
    L, R = clean(B*K-eye(3)), clean(B.H*K-eye(3))
    D = clean(B.inv())
    check("nonnormal", clean(B*B.H-B.H*B) != 0*eye(3))
    X = clean(R.H*D*L)
    check("residual", clean(K-K.H*L+X) == D)
    check("metric", X == clean(clean(J*R).H*clean(S*D*S)*clean(J*L)))
    check("wrong adjoint", X != clean(L.H*D*L) and X != clean(R.T*D*L))
    errors.append(clean(D-K))

def sq(x):
    return (x*x.conjugate()).expand()
pairs = list(product(range(3), repeat=2))
worst = {(i,j): max(sq(M[i,j]) for M in errors) for i,j in pairs}
for w in product(range(3), repeat=3):
    W = diag(*w)
    b = [x*x for x in w]
    total = sum(b)
    vals = []
    for M in errors:
        v = sum(map(sq, W*M*W))
        check("weighted", v == sum(b[i]*b[j]*sq(M[i,j]) for i,j in pairs))
        vals.append(v)
    for h in range(1, 5):
        check("pair Jensen", max(vals)**h <= total**(2*h-2) *
              sum(b[i]*b[j]*worst[i,j]**h for i,j in pairs))
        check("site Jensen", sum(b[i]*worst[i,i] for i in range(3))**h <=
              total**(h-1)*sum(b[i]*worst[i,i]**h for i in range(3)))

# Signed good, positive bad, negative bad, and singular sectors.
for n in (2, 11, 97):
    eps = Q(1,n)
    signed = [1, eps/4, -eps/4, 0]
    upper = [1, eps/3, eps/3, eps/3]
    for f in product((-5, 0, 3), repeat=4):
        delta = sum(z*(u-s) for z,u,s in zip(f,upper,signed))
        check("restoration", abs(delta) <= 2*max(map(abs,f))*eps)

# SO(3) matrices encoded by the signed images of the three basis vectors.
one = (1,2,3)
generators = (one, (2,-1,3), (1,3,-2), (-3,2,1), (3,1,2))
def mul(A,B):
    return tuple((1 if j>0 else -1)*A[abs(j)-1] for j in B)
def inv(A):
    return tuple(A.index(i)+1 if i in A else -A.index(-i)-1 for i in one)
def chord2(A,B):
    return 6-2*sum((i==j)-(i==-j) for i,j in zip(A,B))
def walk(x, steps):
    A, spin = one, 1
    for i,d in steps:
        y = list(x)
        y[i] = (x[i]+d)%N
        if i==3 and abs(y[i]-x[i])>1:
            spin *= -1
        tail = x if d>0 else y
        j = i + sum((k+1)*(u+1)**2 for k,u in enumerate(tail))
        edge = generators[j%len(generators)]
        A = mul(edge if d>0 else inv(edge), A)
        x = tuple(y)
    return x, spin, A
def path(z):
    return [(i, 1 if q>0 else -1) for i,q in enumerate(z) for _ in range(abs(q))]
check("noncommuting", mul(generators[1], generators[2]) !=
      mul(generators[2], generators[1]))
for N in (31,32):
    seam = moved = 0
    for root in ((0,N-1,1,0), (N-1,0,0,N-1)):
        for z in product(range(-2,3), repeat=4):
            if sum(map(abs,z))>3:
                continue
            for axis,d in product(range(4), (-1,1)):
                end = list(z)
                end[axis] += d
                w = path(z)+[(axis,d)]
                loc,sig,A = walk(root,w)
                seam += (sig<0)
                check("seam", sig == (-1 if (root[3]+end[3])//N else 1))
                cost = count = 0
                B = A
                j = len(w)-1
                while j and w[j-1][0]>axis:
                    x = walk(root,w[:j-1])[0]
                    a,b = w[j-1:j+1]
                    p,s,C = walk(x,[a,b,(a[0],-a[1]),(b[0],-b[1])])
                    w[j-1:j+1] = b,a
                    q,t,D = walk(root,w)
                    check("face", (p,s,q,t)==(x,1,loc,sig)
                          and chord2(B,D)==chord2(C,one))
                    cost += chord2(C,one)
                    count += 1
                    B = D
                    j -= 1
                check("cancel", (loc,sig,B)==walk(root,path(end)))
                moved += (A!=B)
                check("path", chord2(A,B)<=count*cost and
                      count<=1+sum(map(abs,end)))
    check("coverage", seam>0 and moved>0)

print(dict(counts))
print("Independent exact checks", sum(counts.values()))
```

```text
{'variance': 153, 'order': 2, 'trace': 10, 'nonnormal': 6, 'residual': 6, 'metric': 6, 'wrong adjoint': 6, 'weighted': 162, 'pair Jensen': 108, 'site Jensen': 108, 'restoration': 243, 'noncommuting': 1, 'seam': 3872, 'face': 3744, 'cancel': 3872, 'path': 3872, 'coverage': 2}
Independent exact checks 16173
```

The 83,946 submitted and 16,173 independent checks total 100,119. These finite checks supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
