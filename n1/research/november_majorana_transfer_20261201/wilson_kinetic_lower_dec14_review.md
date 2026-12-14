# Technical review of the Wilson kinetic lower bound on the Gauss space

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted the lower bound in (1), the large-time lower bound and (2)–(8) at the reviewed commit.** The lower proof works independently of the upper commutator estimate. The two-sided statement uses the parent estimate at derivative order zero, whose review is separate. I found no blocking defect.

I wrote neither kinetic manuscript nor either checker and supplied no part of the reviewed proof. I previously reviewed the magnetic generator, smeared frame, speed, peak, full energy tail, full sheet transport, residual boxes, defect cost, clipped normalization and lower Wilson count. I contributed the fixed link deletion in magnetic peak (5) and geometric transport in separate spectral count work. Neither contribution enters this proof.

## Immutable inputs

I read Git objects directly. The reviewed diff adds exactly the first two files. Paths in the second table through the manifest are relative to `n1/research/november_majorana_transfer_20261201` at the reviewed revision. File three is unchanged from the sole parent and the subsequent files through the manifest are unchanged from input main. The next four files use the last four revisions of the first table, in order, with the same path convention. The source transfer file matches the original source map at `n1/research/cliff40_20261126/15/b08_signal/determinant/sources/source_transfer_theorem.md`. The canonical connection also matches its copy in the open input. SHA-256 uses the raw object payload without the Git header.

The separate [PR 292 original color contraction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/1d6bffee514273087b97dde167bc66598b41695e/n1/research/november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md), (2), (3), (6), is due to ChatGPT GPT-6 Astra Pro `/root/transverse_physical_bound` under Li Botao, 2 December 2026. I used that immutable source as an open input. The kinetic upper manuscript credits the proposal for kinetic control and reentry to Li Botao and ChatGPT GPT-6.2.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` | `d3407cbca426346291d016c02b181944dbe1ff2b76ca3f1176d0018464b6bd8b` | `81207ea7ff09cf81659f744a35b04715644c29b62a793913b406cbe423d04836` |
| Upper, sole parent | `68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f` | `d0ac18180600664b821255e4ed558266827679ad` | `e723c88565a8aec759bb40cfbeecb956c5a00eaa6711ad8572cc4546692cdc14` | `5bbb3bbfc4cdd0ddb1bb2939a3743f41cb194868e696aa67a88600086dd23895` |
| Reviewed | `08e845907fdd0affca9c67d5a40daa40be01b6ae` | `924f0e7de9d2480b4b7b87ebd09aa41b0398997c` | `7bf1c76c12e568a78926daae8ff70b1ad7e499315084dcf60b5ad167ac353b7f` | `c68bb732960d00860bb1b5f53c010d40c95f13be5eacc8a7b7a8be74b50982b1` |
| Open PR 292 | `1d6bffee514273087b97dde167bc66598b41695e` | `e180e9a7ddd78854983d57e1009ef7fae67ec4e5` | `dfcfc092297e83a329142036c80cdcb4cbcdceeb6f227fe0be82358e9e632263` | `6bd2aee6e20407c06375969ef53d33ffe1cf26328b3ad7c43e726d6083e1b324` |
| Original current and source map | `7e9f165bab5eae628409d158ba6c9ec9f38cc2ce` | `781e05dd098babcc5599213b15c6576e99eb408c` | `9e8bd6bdc9ebcc7ce0ccf73743879706fb669fb7213639740c4b42371635f4c3` | `c311e0269cb564c709a4bb80c33930f484702807aa6d8179ba06598ac826538e` |
| Native spin blocks | `4c0b7dd456020c8b721e2b034e493e4e83934808` | `8dad2086b311707b51d6669e0362997fe0f64d6f` | `419b368736154691a57024d5dbafe5ef660de4bc87d7ce38db354fcf34537aad` | `02e508605777e01aceb48d9b7f65a3346d1201c072a3074238b587cf76b99abe` |
| Canonical connection | `7afea40e945d02113c0045ad58025cbc67d4ed1d` | `412b5b992dbdd26af7e767b25983d6e5854b876a` | `5f9a7b48c303a7581b77af50ac59f6fbb6c60b06f38a8eac7533d3909d7f3f7f` | `748787e44bb912e88b6ce435d7fd54675e01f0b9b5edceb2df4ebc5b6010cd76` |

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_kinetic_lower_dec14.md` | `1e76c1c2caec8e3b36f15909cc0cdcc8a1d2af59` | `8ee63dc63e5360ba04dbc497641833528c424d61808ad6f87b83b2fde9c7b0d3` |
| `check_wilson_kinetic_lower_dec14.py` | `2e9ab72adae4c7e42893fc61e0c22cc9e967f3ed` | `b03425f31bc8e135bd38900f9f360ebd4710cf1513c641b2da8becaad2e7fe21` |
| `wilson_kinetic_operator_dec14.md` | `a8c4b09f37572fbe6344db325bb1b162f6504402` | `c6351da5ccd1499d3fb8cc34f331a56d3d8210ed9aafd5536b7bf3e2ec1a1f37` |
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `wilson_magnetic_generator_dec13.md` | `7f7f715d36921086cab865a35b4e9a3a9ba06564` | `16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0` |
| `wilson_magnetic_increments_dec13.md` | `14c7ed6b8ddf66afadb2d476a6e7b4217265e180` | `883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5` |
| `../joint65_20261211/wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `../joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` | `8e6ec789d17c67d5eb7ca37ac74b2628d54c3fe3085484c85a077cf7b3b888a7` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `../november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `../november_b08_ward_sign_20261202/complete_density_transfer_identity.md` | `4f815b2979b61e060ebbb6e5665692b1b1a53fe1` | `efa2ea12048da11f1a621cc8742b82535dc62c68aef2f45c73fd1d8bfd82456c` |
| `../november_b08_ward_sign_20261202/current_normalized_heavy_halo/connection/canonical_electric_metric_connection.md` | `8207ea7906e681cf9bbcdbfe8bc8905e7dcfcb7b` | `a11eede503f217134280cb098467f3114e7908c95c2b4d84703018e7621a49f1` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

The final file is from `yang-mills-group/OpenAI-chiral-20261115` at manifest revision `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. Its bytes match the manifest and the cached recursive listing, SHA-256 `55f0b7a3618570a483891d5673fca73f94c626ef934373169c6177fb378c8f60`. Reconstructing the Git trees from that listing reproduced all 919 listed subtree IDs and gave root tree `91795db484ac3175bc4de69403ee9ddd356db381`, payload SHA-256 `e354d94142f9989f120bbf6f0325497c67211f40cc6f7aabc8f5194fbd11fb84`. This is a reconstruction from cached metadata. I checked lines 21–56 and did not fetch the donor commit or run Lean.

## Which operator is tested

Keep $N\ge36$, $\beta=4/g^2\ge1$ with $g=2/\sqrt\beta$, $-3/4\le m\le1/2592$, the original boundary conditions and real $f_{ij}(y)$ before the complete spatial matrix. For $A=\widehat\chi_f$ the commutator is the difference between acting with $Q^s$ after $A$ on each of its four outputs and acting before $A$ on its input. The measure is product spatial Haar probability and the canonical Fock space has all $6N^3$ modes. This convention keeps the separate $1/g$ outside $A$.

On one link, $\theta$ denotes the eigenangle, $\chi_l$ the trace for doubled spin $l$ and $I_l$ the modified Bessel function at $\beta$. Central convolution on each matrix element gives

$$
 \frac{2e^{-\beta}}{\pi(l+1)}
 \int_0^\pi e^{\beta\cos\theta}\sin\theta\sin((l+1)\theta)\,d\theta
 =\frac{e^{-\beta}(I_l-I_{l+2})}{l+1}
 =\frac{2e^{-\beta} I_{l+1}}{\beta}.
$$

Dividing by the value at $l=0$ on each link gives $Q=K/\lambda_0^{3N^3}$ with link eigenvalues $e^{-u_l}=I_{l+1}/I_1$. Only positive spectral powers and their contractivity are needed. Every spin projection commutes with the independent left and right endpoint actions. The vacuum is fixed by exterior second quantization. Gauge transport on the coefficient and on the canonical modes is the same real orthogonal adjoint action at the sites, so the color contraction intertwines the two gauge actions. Thus $Q^s$, the joint spin projections and the four-output row preserve the required invariance. Restricting the input gives the middle inequality of (1).

## Canonical square and the four clover readings

The mass value $-1/2$ in PR 292 is insufficient by itself for the full band. Source transfer (8), the original field rescaling (3) and signed pressure (2) yield the two linear orders $cF_m^{\rm can}$ and $F_m^{\rm can}c^\dagger$ for $0<\kappa=1/[2(m+4)]<1/6$. The factor $L$ of PR 292 (2) satisfies

$$
 L^{-1}cF_m^{\rm can}L^{-\dagger}=L^{-1}cL=B_m^{-1/2}c,\qquad
 L^{-1}F_m^{\rm can}c^\dagger L^{-\dagger}=(B_m^{-1/2}c)^\dagger .
$$

The annihilator exponential commutes with $c$ and the scalar determinant cancels. Here $L$ denotes the canonical factor only in this calculation. The spin blocks of density (18) give $\mathrm i\sigma_1,-\mathrm i\sigma_2,\mathrm i\sigma_3$ respectively for planes $23,13,12$ with $\sigma_i$ the Pauli matrices. For the spin tensor $\epsilon$ with entry $\epsilon_{12}=1$ each block obeys $(\mathrm i\sigma_i)\epsilon=\epsilon\overline{\mathrm i\sigma_i}$. The creator pair of outputs is therefore the unitary $\epsilon$ applied to the adjoint annihilator pair written as a column. Adding their squares gives the canonical anticommutators. The spin trace is two for equal planes and zero for distinct planes. In particular for the real coefficient vector $V_p$ of one square and any real spin-independent coefficient map $D_0$, the four-output square is $2|D_0V_p|^2$ times the Fock identity. This also applies to a difference of two such maps before projection.

For the positive square $p$ at $y$ in plane $i<j$, read successive corners in the order $y,y+\hat i,y+\hat i+\hat j,y+\hat j$, with hats denoting unit steps. The paths in current (4) are the cyclic shifts of $(+i,+j,-i,-j)$. The reversed term has the opposite sign at each corner. In the basis $-\mathrm i\sigma_k/2$ the coefficient of $(G-G^{-1})/8$ for $G=a1+\mathrm i b\cdot\sigma$ is $-b/2$. No extra two arises from the plane order. A link outside the neighboring input square makes each such $G$ Haar, giving $\int |b|^2=3/4$. The four values need not be independent. Distinct site slots in the identity frame already give

$$
 \|W_p^\circ\psi\|^2
 =2\frac{3}{16}
    \sum_{x\ \mathrm{corners\ of}\ p}|f_{ij}(x)|^2 .
$$

Independent center signs commute with all endpoint actions and with $Q^s$. Adjoint transport and hence the whole $B_m^{-1/2}$ are even on every link. Each of the four readings, including its reversed term, changes precisely the four boundary parities of $p$. On this torus distinct squares have distinct edge sets. A simultaneous parity projection therefore retains all four readings of $p$ and excludes every other square, even for the nonlocal frame.

## Allocation and the spin scale

Here $L(v)=\log(1+\sqrt{v/\beta})$ as in the lower manuscript and $\mathcal B_f(s)$ is the maximum of the weighted Euclidean norm of the $L(v_\alpha)$ with total nonnegative budget $1/s$. For $z=\sqrt{v/\beta}>0$,

$$
 \frac{d}{dv}L(v)^2=\frac{\log(1+z)}{\beta z(1+z)},\qquad
 \frac{d}{dz}\frac{\log(1+z)}{z}
 =\frac{z/(1+z)-\log(1+z)}{z^2}<0 .
$$

The right derivative at zero is $1/\beta$. Thus Jensen's inequality gives (2) for $M$ equal magnitudes by allocating $1/(Ms)$ per active slot. The common profile has $M=3N^3$ and $\|f\|_2=\sqrt3$. Both norms scale by $1/g$ for the physical row.

The maximum is attained on a compact simplex. For a maximizer the sum over all site planes of $|f_\alpha|^2[\beta^{-1}+L(v_\alpha)]^2$ is at least $\|f\|_2^2/\beta^2+\mathcal B_f(s)^2$. Within a plane each site has at most $9^3-1$ excluded neighbors. The largest of at most $3\cdot9^3$ class sums gives precisely (3), also when $f=0$. Relative to $y$ the pair of squares has vertices with $i$ offsets $0,1$, $j$ offsets $-1,0,1$ and other offset zero. Coincident vertices would force periodic maximum-coordinate distance at most two. Thus the selected pairs have disjoint vertices including across seams.

For $\nu=l+1$ and positive argument $x$, the ratio $r=I_{\nu+1}(x)/I_\nu(x)$ is the mean of $t$ in the probability density on $[-1,1]$ obtained by normalizing $e^{xt}(1-t^2)^{\nu-1/2}$. This follows by differentiating $\log(x^{-\nu} I_\nu(x))$. Its derivative is the positive variance. The recurrence gives $r'=1-(2\nu+1)r/x-r^2$, hence $r<\exp[-\operatorname{arsinh}((\nu+1/2)/x)]$. In $1/r=2(\nu+1)/x+I_{\nu+2}(x)/I_{\nu+1}(x)$ the last ratio lies below $\exp[-\operatorname{arsinh}((\nu+1)/x)]$. This proves both adjacent bounds in kinetic cut §3 for every $x>0$.

Consequently the largest $l$ with $u_l\le v_\alpha$ exists. At $x=\beta$ the increment $\delta_l=u_{l+1}-u_l$ satisfies

$$
 \begin{aligned}
 v_\alpha&<u_{l+1}\le\frac{(l+1)(l+4)}{2\beta}
             \le\frac{(l+3/2)^2}{\beta},\\
 \delta_l&\ge\log(1+(l+3/2)/\beta)\ge L(v_\alpha),\\
 \delta_l&\ge\frac{3}{2\beta+3}\ge\frac{3}{5\beta},
 \qquad \delta_l\le\frac{l+2}{\beta}.
 \end{aligned}
$$

For the last half of the increments, $u_l\ge(l/2)\log(1+l/(2\beta))\ge l^2/(4\beta+2l)$. Hence $u_l\ge l^2/(6\beta)$ for $l\le\beta$ and $u_l\ge l/6$ for $l>\beta$. Since $su_l\le1$, for $0<s\le\beta$ the following direct estimate verifies the upper side of (4) independently of the parent’s (3).

$$
 s(\delta_l+3u_1)\le\frac{s(l+8)}{\beta}
 \le\begin{cases}
 \sqrt{6s/\beta}+8s/\beta,&l\le\beta,\\
 6/\beta+8s/\beta,&l>\beta
 \end{cases}
 \le14 .
$$

Even that upper comparison can be omitted for the lower conclusion. As $3u_1\ge9/(5\beta)$ and $s[\beta^{-1}+L(v_\alpha)]\le s/\beta+\sqrt{s/\beta}\le2$, monotonicity gives

$$
 1-e^{-s(\delta_l+3u_1)}
 \ge\frac{s[\beta^{-1}+L(v_\alpha)]}{1+s[\beta^{-1}+L(v_\alpha)]}
 \ge\frac{s}{3}[\beta^{-1}+L(v_\alpha)] .
$$

## Invariant test and spin projection

At each selected slot put the character of its chosen doubled spin on $\widetilde p$, based at $y-\hat j$. It shares just $e=(y,i)$ with $p$, traversed oppositely. The product times the Fock vacuum is invariant by conjugation. Haar integration over one edge of each disjoint $\widetilde p$ gives norm one. On each edge the character expansion uses only the selected irreducible representation or its equivalent dual, including the constant for $l=0$. Thus the entire input is a simultaneous eigenvector of all center changes, with signs $(-1)^l$ on the chosen edges and $+1$ elsewhere. Its energy is

$$
 E=4\sum_{\alpha\in D\ \mathrm{site\ planes}}u_{l_\alpha}\le4/s .
$$

For the bare vector, all edges outside $p$ retain these input labels. The other three edges of $p$ each occur linearly in fundamental matrix coefficients, including inverses. Thus the off-$e$ conditions of $P$ are automatic. They commute with the projection on $e$. In the bare calculation one may omit them before integrating out the remaining links of $\widetilde p$. They cannot simply be omitted for the complete frame.

Reverse the neighboring trace if necessary, using $\chi_l(G^{-1})=\chi_l(G)$. With $U,U'$ the two shared-link variables, the remaining product $R$ on $\widetilde p$ is Haar independent of the bare coefficients. Schur orthogonality gives the kernel

$$
 \begin{aligned}
 &(l+2)\chi_{l+1}(UU'^{-1})
   \int \chi_l(UR)\overline{\chi_l(U'R)}\,dR\\
 &\quad=\frac{l+2}{l+1}\chi_{l+1}(UU'^{-1})\chi_l(UU'^{-1})\\
 &\quad=\frac{l+2}{l+1}
   \sum_{\substack{1\le j\le2l+1\\\mathrm{odd\ doubled\ spins}}}
              \chi_j(UU'^{-1}).
 \end{aligned}
$$

In the last equality the multiplicity of each odd weight $k$ is $(2l+3-|k|)/2$ for $|k|\le2l+1$ on both sides. Bare components have doubled spin one as functions of $U$, and the projection kernel there is $2\chi_1$. Averaging the unprojected norm over $R$ also gives the original norm, since $\int|\chi_l(UR)|^2\,dR=1$. Thus the squared fraction is $(l+2)/(2l+2)$, equal to one at $l=0$. The averaging is over independent Haar variables in the squared norm. No claim of a uniform fraction at fixed $R$ is required.

## Full spatial frame and spectral comparison

Unitarity of each spatial shift in `WilsonFrame.lap_factor` gives

$$
 0\le1-(T_i+T_i^\dagger)/2=(1-T_i)^\dagger(1-T_i)/2\le2.
$$

With $\lambda=1+m$ the three axes give $\lambda 1\le B_m\le(\lambda+6)1$. The frame endpoints $a=(\lambda+6)^{-1/2}$, $b=\lambda^{-1/2}$ and midpoint $c_0=(a+b)/2$ obey $c_0\ge a>1/3$ and $b/a\le5$, with equality of the ratio possible at the lower mass endpoint. The relative error is at most $(5-1)/(5+1)=2/3$. Apply the CAR square with $D_0=B_m^{-1/2}-c_0 1$ before projection. Then

$$
 \begin{aligned}
 \|P W_p\psi\|
 &\ge c_0\|P W_p^\circ\psi\|-\|(W_p-c_0 W_p^\circ)\psi\|\\
 &\ge c_0\left(\sqrt{\frac{l+2}{2l+2}}-\frac23\right)
                  \|W_p^\circ\psi\|\\
 &\ge\frac13\left(\frac1{\sqrt2}-\frac23\right)
                  \sqrt{\frac38}|f_\alpha| .
 \end{aligned}
$$

The strict margin uses $1/2-4/9=1/18$. This controls recoupling on every link without commuting the frame with $P$. On the range of $P$ the four changed parities identify $p$, so $PA\psi=PW_p\psi$. Its fixed link labels give energy $E-u_l+u_{l+1}+3u_1$. Other parity sectors may share this energy but are orthogonal to the range. Hence

$$
 P[Q^s,A]\psi=-e^{-sE}(1-e^{-s(\delta_l+3u_1)})PW_p\psi .
$$

The projected vectors for different selected squares are mutually orthogonal. Summing their squared bounds on this single input and using (3) proves the lower inequality of (1) with the admissible constant

$$
 c=\frac{e^{-4}\sqrt{3/8}}{9\sqrt{6\cdot9^3}}
                  \left(\frac1{\sqrt2}-\frac23\right)>0 .
$$

For $s\ge\beta$, use the constant field times the vacuum. Every surviving output sector has four odd link labels and energies at least $4u_1$, regardless of the frame's additional even shifts. By (6) each site plane occurs in four distinct squares, so $\|A\psi\|^2\ge(3/2)a^2\|f\|_2^2$. Therefore

$$
 \|[Q^s,A]\|_{\rm Gauss}\ge
  (1-e^{-12/5})\frac{\sqrt{3/2}}3\|f\|_2 .
$$

Both arguments include $s=\beta$. On the upper side the parent (1) at $k=0$ applies on the same space with precisely the same allocation. Use the second entry of its minimum for $s\le\beta$ and the first for $s\ge\beta$. No lower estimate for a prescribed interacting column follows from the existence of these test vectors.

## Submitted replay

At the repository root with the pinned objects available I ran the following with Python 3.13.2. The lower manuscript parsed under KaTeX 0.16.21 in strict mode with 12 displays and 123 inline expressions.

```sh
rev=08e845907fdd0affca9c67d5a40daa40be01b6ae
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~2"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_kinetic_lower_dec14.md check_wilson_kinetic_lower_dec14.py wilson_kinetic_operator_dec14.md
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_kinetic_lower_dec14.py" | python3 -I -B -
```

```text
08e845907fdd0affca9c67d5a40daa40be01b6ae 924f0e7de9d2480b4b7b87ebd09aa41b0398997c 68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f
68a8bf2be1ce9b7fb3c4e0a2846ab54d265d903f d0ac18180600664b821255e4ed558266827679ad 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4
9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 10a9fbc44ccdf0b23ff48359c6f7141cd17d6178 931973c526b68b15ff9ca0e1f7536ecf4df09fd9 0344e46df82b41686821a1b4c78ef0c313864f4c
A n1/research/november_majorana_transfer_20261201/check_wilson_kinetic_lower_dec14.py
A n1/research/november_majorana_transfer_20261201/wilson_kinetic_lower_dec14.md
1e76c1c2caec8e3b36f15909cc0cdcc8a1d2af59
8ee63dc63e5360ba04dbc497641833528c424d61808ad6f87b83b2fde9c7b0d3  -
2e9ab72adae4c7e42893fc61e0c22cc9e967f3ed
b03425f31bc8e135bd38900f9f360ebd4710cf1513c641b2da8becaad2e7fe21  -
a8c4b09f37572fbe6344db325bb1b162f6504402
c6351da5ccd1499d3fb8cc34f331a56d3d8210ed9aafd5536b7bf3e2ec1a1f37  -
{'tensor product': 41, 'unit norm': 41, 'center': 41, 'Haar projection': 318, 'upward': 41, 'no omitted sector': 41, 'leaf square': 1, 'neighbor': 3567, 'boundary': 3567, 'change of sector': 7134, 'all corners': 3, 'coloring': 324, 'pair separation': 333, 'energy allocation': 1500, 'log at origin': 1500, 'frame endpoints': 79, 'margin': 53, 'concave profile': 6059}
Wilson kinetic lower: 24643 exact checks passed
```

## Independent exact diagnostics

I tested (7) by solid harmonics on the unit three-sphere. For Cartesian coordinates $x$ on $\mathbb R^4$, the character extends homogeneously to the harmonic polynomial $H_l(x)$ given by the recurrence in the code. Indeed the character on the sphere is $\sin((l+1)\theta)/\sin\theta$ for $x_0=\cos\theta$. Its spherical Laplacian $\partial_\theta^2+2\cot\theta\,\partial_\theta$ gives eigenvalue $-l(l+2)$, canceled by the radial part on extending with degree $l$. Its translates span the doubled-spin $l$ matrix elements by Schur orthogonality. They exhaust the degree $l$ spherical harmonics by equality of dimensions $(l+1)^2$. In the variable $x$ representing $UR$, right translation by $R^{-1}$ rotates the original coordinate of $U$. Averaging the coefficient of a real linear form over $R$ makes its second moment a scalar matrix by transitivity on the unit sphere. Real and imaginary parts can be treated separately since the projection kernel is real. Thus it suffices to sum squared norms over four coordinates.

With $\Delta$ the Euclidean Laplacian, for $l\ge1$ the lower harmonic part of $x_j H_l$ on the sphere is $\partial_jH_l/(2l+2)$, since

$$
 \Delta(x_j H_l)=2\partial_j H_l,\qquad
 \Delta(|x|^2\partial_j H_l)=4(l+1)\partial_j H_l.
$$

For a harmonic polynomial $H$ of degree $d$ the Fischer norm squared, the sum of squared monomial coefficients weighted by multi-index factorials, equals $2^d(d+1)!$ times the squared norm on the sphere with Haar probability. Indeed Gaussian integration pairs all indices across the two factors by harmonicity, and the radial moment is $2^d(d+1)!$. Differentiation is adjoint to multiplication by the coordinate in the Fischer product. Euler's homogeneous identity gives

$$
 \sum_{j\ \mathrm{Cartesian\ coordinates}}\|\partial_j H_l\|_{\rm Fischer}^2
 = l\|H_l\|_{\rm Fischer}^2 .
$$

The lower fraction is $2l(l+1)/(2l+2)^2=l/(2l+2)$. Its complement agrees with (7), also for the constant polynomial. The code computes both harmonic parts separately.

The oriented test uses $a1+\mathrm i b\cdot\sigma$, so the vector product in quaternion multiplication carries a minus sign. The Fock test uses all 64 states of six active modes and Gaussian integer entries for the two CAR orders. The matrix with diagonal 11 and off-diagonal $-4$ has endpoint eigenvalues 3 and 15. Subtracting its midpoint 9 gives square $36$ times the identity. This tests the extreme relative error $2/3$ on a finite real frame. The Bessel test brackets the adjacent ratio by backward recurrence from order 500 using positivity and $I_{501}/I_{500}<\beta/(2\cdot501)$.

Run the following as standard input to `python3 -I -B -`.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import factorial, prod

counts = Counter()

def test(label, result):
    if not result:
        raise ArithmeticError(label)
    counts[label] += 1

def add(f, g, scale=1):
    h = defaultdict(int, f)
    for a, v in g.items():
        h[a] += scale*v
    return {a:v for a,v in h.items() if v}

def move(f, j, diff=False):
    h = {}
    for a, v in f.items():
        if diff and not a[j]:
            continue
        b = list(a)
        b[j] += -1 if diff else 1
        h[tuple(b)] = a[j]*v if diff else v
    return h

def rad(f):
    return reduce(add, (move(move(f,j),j) for j in range(4)), {})

def harmonic(f):
    return not reduce(add, (move(move(f,j,True),j,True) for j in range(4)), {})

def norm(f, degree):
    if degree < 0:
        assert not f
        return 0
    assert all(sum(a)==degree for a in f)
    return sum(prod(map(factorial,a))*v*v for a,v in f.items()) / F(2**degree*factorial(degree+1))

prev, H = {}, {(0,0,0,0):1}
for l in range(22):
    test('solid', harmonic(H) and norm(H,l)==1)
    up = down = 0
    for j in range(4):
        low = {a:F(v,2*l+2) for a,v in move(H,j,True).items()}
        high = add(move(H,j), rad(low), -1)
        test('Laplacian', harmonic(low) and harmonic(high))
        up += norm(high,l+1)
        down += norm(low,l-1)
    test('upper spin', up==F(l+2,2*l+2))
    test('lower spin', down==F(l,2*l+2))
    prev, H = H, add(add({},move(H,0),2), rad(prev), -1)

def mul(x,y):
    return (x[0]*y[0]-sum(x[i]*y[i] for i in (1,2,3)),) + tuple(
        x[0]*y[i]+y[0]*x[i]-x[j]*y[k]+x[k]*y[j]
        for i,j,k in ((1,2,3),(2,3,1),(3,1,2)))

def inv(x):
    return (x[0],-x[1],-x[2],-x[3])

def scale(t,x):
    return tuple(t*v for v in x)

def rotate(q,x):
    return mul(mul(q,x),inv(q))

def unit(t):
    v = (t,t+1,2-t)
    r = sum(a*a for a in v)
    return tuple(F(a,1+r) for a in (1-r,2*t,2*t+2,4-2*t))

# Directed edges A->B, B->C, D->C, A->D, E->F, F->B, E->A.
edges = [(0,1),(1,2),(3,2),(0,3),(4,5),(5,1),(4,0)]
U = [unit(t) for t in range(7)]
g = [unit(-t-2) for t in range(6)]
V = [mul(mul(g[i],u),inv(g[j])) for (i,j),u in zip(edges,U)]
p = (1,2,-3,-4)
q = (5,6,-1,-7)
loops = [p[k:]+p[:k] for k in range(4)]+[q]

def hol(W,c):
    return reduce(mul, (W[i-1] if i>0 else inv(W[-i-1]) for i in c))

for c,x in zip(loops,(0,1,2,3,4)):
    t = hol(U,c)
    test('unit and noncentral', mul(t,inv(t))==(1,0,0,0) and abs(t[0])<1)
    test('gauge action', hol(V,c)==rotate(g[x],t))
    test('reverse', hol(U,tuple(-i for i in reversed(c)))==inv(t))
    for mask in product((-1,1),repeat=7):
        switched = [scale(s,u) for s,u in zip(mask,U)]
        sign = prod(mask[abs(i)-1] for i in c)
        test('oriented center', hol(switched,c)==scale(sign,t))
for u,v in product(U,g):
    test('adjoint', rotate(scale(-1,u),v)==rotate(u,v))

# Gaussian integers are pairs. Each list has three site-color slots.
def columns(X, adjoint):
    rows = [[],[],[],[]]
    for r,s,t in zip(*X):  # planes 23, 13, 12
        for j,(a,b) in enumerate([((0,t),(-s,r)),((s,r),(0,-t))]):
            rows[j+2].extend((a,b))
            rows[j].extend((scale(-1,b),a))
    for state in range(64):
        col = {}
        for j,row in enumerate(rows):
            for k,(a,b) in enumerate(row):
                bit = 1 << k
                if bool(state & bit) != ((j>=2) ^ adjoint):
                    continue
                z = (-1)**((state & (bit-1)).bit_count())
                col[j,state^bit] = (z*a,-z*b if adjoint else z*b)
        yield col

def dot(u,v):
    R = I = 0
    for h in u.keys() & v.keys():
        a,b = u[h]
        c,d = v[h]
        R += a*c+b*d
        I += a*d-b*c
    return R,I

def trans(v,n):
    return tuple(n*x-4*sum(v) for x in v)

for raw in [((3,-2,5),(0,0,0),(0,0,0)),((1,2,-3),(-4,2,7),(9,-8,1))]:
    for n in (15,6):
        X = [trans(v,n) for v in raw]
        if n==6:
            for v,w in zip(raw,X):
                test('endpoint error', trans(w,n)==scale(36,v))
        val = 2*sum(a*a for w in X for a in w)
        for adj in (False,True):
            cols = list(columns(X,adj))
            for i,j in product(range(64),repeat=2):
                test('CAR entries', dot(cols[i],cols[j])==(val*(i==j),0))

for beta in map(F,(1,'3/2',4,17,256)):
    lo, hi = F(0), beta/(2*501)
    for nu in range(499,0,-1):
        p = 2*(nu+1)/beta
        lo, hi = 1/(p+hi), 1/(p+lo)
        if nu<=217:
            test('Bessel brackets', 0<lo<=hi<1 and lo*(lo+p)>1>hi*(hi+p-1/beta))

print(dict(counts))
print(sum(counts.values()), 'independent exact checks passed')
```

```text
{'solid': 22, 'Laplacian': 88, 'upper spin': 22, 'lower spin': 22, 'unit and noncentral': 5, 'gauge action': 5, 'reverse': 5, 'oriented center': 640, 'adjoint': 42, 'CAR entries': 32768, 'endpoint error': 6, 'Bessel brackets': 1085}
34710 independent exact checks passed
```

The finite tests check algebraic identities and selected ratios. Uniformity follows from the preceding inequalities. This verdict concerns the undifferentiated magnetic row and the stated kinetic convolution. It supplies no lower bound in an interacting thermal state, no comparison after changing only one transfer centering, and no Ward numerator sign.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
