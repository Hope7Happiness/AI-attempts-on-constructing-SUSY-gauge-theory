# Technical review of Wilson static multiplicities and the full collision factor

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(4) at the reviewed commit.** The screening constant depends on the maximum number of incident ends per site. There is no hidden dependence on the total dimension of the common static tensor product. The contact bound includes repeated temporal links, the original joint coherent map and the thermal seam. I found no blocking defect.

The [time-moment proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7693588094) explicitly left the growth of the collision constant open. I read `work/github_7693588094.txt`, Git blob hash `9c8987573e55e441120b37cd0f94b0df4f5e187a`, SHA-256 `b023c4ca9af7e4431c5c0a43c7fc5260be20d59e7af6b8dbf7630a341999c87b`. My verdict covers the static comparison and the point-current contact cost. The separate time summation and physical engineering rescaling are outside this review.

I authored neither reviewed file and supplied no step of this proof. I previously reviewed the Wilson kinetic lower bound, magnetic generator, smeared frame, speed, peak, full energy tail, full sheet transport, residual boxes, defect cost, clipped normalization and lower Wilson count. I contributed the fixed link deletion in the magnetic peak argument and geometric transport in separate spectral count work. Neither contribution is used for this static comparison.

## Immutable inputs

I read the Git objects directly. The first two files are the only changes. Paths are relative to `n1/research/november_majorana_transfer_20261201`. All other listed files match both parents of the merge, the merge and proposal main. The Casimir reference in static iteration is a commit whose file agrees with the blob cited in this manuscript. SHA-256 uses the raw payload without the Git header.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Casimir interpolation | `ec93e181de11ab354b4a03ef786b7d8817e5c375` | `46fa797c64a26734100d7906fa7b934a4e04ab8e` | `e3413a49e31d5b461c98a3c3a20d0339d7749e91a8400faaccc211b46d8339c8` | `a3c9f0c9373e1597911a180ebf5bd31fc635b0494a4878af9f445dea39234c8b` |
| Proposal main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` | `d3407cbca426346291d016c02b181944dbe1ff2b76ca3f1176d0018464b6bd8b` | `81207ea7ff09cf81659f744a35b04715644c29b62a793913b406cbe423d04836` |
| Kinetic lower | `08e845907fdd0affca9c67d5a40daa40be01b6ae` | `924f0e7de9d2480b4b7b87ebd09aa41b0398997c` | `7bf1c76c12e568a78926daae8ff70b1ad7e499315084dcf60b5ad167ac353b7f` | `c68bb732960d00860bb1b5f53c010d40c95f13be5eacc8a7b7a8be74b50982b1` |
| Main | `dce5cbed193068201e59df987be8b00d3a56507c` | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` | `78021ae2f5477048abe27099ec5a75a21bf22d0cc1ec1b3217481f110ed19b1e` | `71544cf30f0b53da0a2550370811909b377b2892318c592a8ce073753fcdd921` |
| Sole parent | `7c552172d5144fccfcfc2e7b31a17fa3de0d9935` | `35761cc5244c321854342adbf7926f7187d9da1b` | `622397875fdabde457f6f1f5f3959d689e4658be5a568f9d1323ace84ef464e4` | `f27b2f8ad27064fe6f97e0d1c18a038416c1afed5559d7e86d46b42cf48f2ef4` |
| Reviewed | `ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7` | `de0705a4c63ed0918bdae6569caeb46df3a4b6cc` | `55c28d6e864a7e7e116654881e871975479ba36842d3483c5ac0ceff286ef0df` | `06e265606a9f25decf9f42cd13309c15054cc15d5f575e89850089fe5e9bf845` |

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_static_multiplicity_dec14.md` | `73ac4a4f1886bb37da757ee6214bab6a91dc2544` | `b2acaeb88ecf22c370b6213061cae2aa258bef252da7f96577e6cd1651c0674e` |
| `check_wilson_static_multiplicity_dec14.py` | `72098d31d9b8d0a09d917f2ab8daf83d83b4c504` | `0450683426578b61dd39d9a10be2aecca8ad5c250c36a8b50a5b982c86206f1d` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` | `4ae75e619fbc07dfee97705f25c98cfc43775d0da25c374442b66c3d049d178b` |
| `../joint65_20261211/wilson_static_frames_dec12.md` | `50a8bd4ef4273842443377c63415e876332d9eaf` | `82a384c440d23b46ef261c02bab270ef02d7d8621b8519d0c618eb022a43eade` |
| `../joint65_20261211/wilson_casimir_interpolation_dec12.md` | `aaf1fc5d886d43630c7ebf7727ea3ea12b1a8f03` | `a1d57a430ee65fc64586c5e4c0aa4354b8735ff4c594195591d5c193f72ae0e5` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` | `eae263b24678a99cbab5ed6521afd3cfaec3b2e3e62332c0b233d457705cef5d` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../joint65_20261211/wilson_two_sided_time_dec12_second.md` | `1eb269bd52c98777aa073a07a9537a12ea0fdc54` | `780ad1c046f396bbb8060cf411b63b38867258125b4187ecaa1f69a0b56600e2` |
| `../joint65_20261211/wilson_temporal_products_dec12.md` | `a969bf6b875f832b55075eabd00533b7b8161232` | `92cfd106e3bfe297824d46894ccd58dce750c02d0650321256f7e5fc62c0ac8e` |
| `../wilson_physical_flux_current/ward_sectors_review.md` | `3bd2083dad01695b7132085f25759913261e3f6e` | `97c759ab0f10e22eb5b888492b481cc6c4d72ab81d92bf1cb44d4b52ac227364` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../wilson_physical_flux_current/tube_review.md` | `39562850c9a70b24a20c7101b7ab32d0d982f7fc` | `e5446ff57a0551d0ab9f7bf1c80f0a2b86f54a19b884de87d86fdc111f7d9a02` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` | `f8501a10badae173cfc3708bfc841ac4042108e7fca0bc33caf35f2a36cd6656` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `../wilson_temporal_clover_sources/README.md` | `3b7dba0c5327349111559c0e0d488c220c8fbc9e` | `d1f5754830c44d2dc03b129f874c2871f2040cc3f09d27835c090d4334e1b32c` |

## Intrinsic screening in a single sector

Use $N\ge8$, $M\ge3$, $\beta=4/g^2\ge4$, $m\in J\Subset(-1,\infty)$ and the original Wilson thermal trace. Gauge and spatial spin are periodic, temporal spin antiperiodic. The negative Majorana exponent and original charge divisor give the canonical positive transfer on invariants. For the sector with static tensor $R$ it is $T_R=K^{1/2}BK^{1/2}$ with the temporal convolution $K$ and full spatial gauge times Fock multiplication $B$. Its Schatten $M$-norm is $(\operatorname{Tr}T_R^M)^{1/M}$. Tensor the Fock vacuum by all oriented bond matrices, viewed as vectors with the two endpoint representations. The resulting wavefunction is equivariant, with constant squared norm $2^p$ for $p$ pairs. This remains so for repeated bonds. The strictly positive kinetic multipliers and the positive spatial matrix therefore give nonzero partition in every intermediate sector.

For temporary fermion-hop cuts $I$, all partially reduced shifts remain contractions. The one-body bound $B_m\ge(1+m)1$ still holds. Interpolating the strength of a single bond inserts six unit-row pairs, giving relative form cost at most $12/(1+\min J)$ by canonical metric (8). Integrating the form on each vector, tensoring by the static identity and restricting to Gauss invariants gives static iteration (3) uniformly in both the spectators and any earlier cuts.

For screening consider one such sector at a time. Detach the bonds internal to a union of tiles. Each further internal bond costs at most $8\beta$ in the logarithm of the scalar magnetic factor plus the preceding constant for any remaining fermion hop. Retain every kinetic convolution. The exterior includes the Fock space, external links and **all** static factors of this sector. After imposing the outside Gauss constraints, resolve it into irreducibles of spins $q_v$ at internal vertices and their multiplicity spaces. Equivariance makes the detached exterior transfer the identity on those irreducibles. With $Z_{\rm rest}(\boldsymbol q)$ the trace of its $M$th power on the multiplicity space, fixed internal doubled labels $l_e$ contribute

$$
 Z_{\rm rest}(\boldsymbol q)
 \prod_{e\ \mathrm{internal\ bonds}}\lambda_{l_e}^{M}
 \prod_{v\ \mathrm{internal\ vertices}}
 \dim\operatorname{Inv}\left(V_{q_v}\otimes
       \bigotimes_{e\ni v\ \mathrm{internal\ bonds}}V_{l_e/2}^{(\!*\,)}
                   \right).
$$

Here $V_{q_v}$ is the spin representation, the endpoint star denotes the dual when needed and $\operatorname{Inv}$ selects singlets. Each vertex multiplicity counts copies of **one** irrep in the internal legs, hence their product is bounded by $\prod_{e\ \mathrm{internal\ bonds}}(l_e+1)^2$. All copies on the exterior side have already been counted exactly once in $Z_{\rm rest}$. This trace is common to the old and replacement labels in the given sector. The argument never equates the exterior traces of two different static sectors.

At an interior vertex the exterior algebra of each of the two color triplets has maximum spin one. With at most $D$ static ends this gives $q_v\le2+D/2$. At the boundary any contributing assignment satisfies

$$
 2q_v\le\sum_{e\ni v\ \mathrm{internal\ bonds}} l_e,\qquad
 2q_v+\sum_{e\ni v\ \mathrm{internal\ bonds}} l_e\in 2\mathbb Z .
$$

On a tile of side lengths two or three choose $H$ as in §2. Replacing each intra-tile label by $H$ plus its parity and every inter-tile internal label by its parity preserves the displayed parity for half-integer exterior spin too. At least three intra-tile legs meet each vertex. Two of them have spin sum at least $H$, exceeding $q_v$ and dominating the largest leg $(H+1)/2$. The maximum spin is thus no larger than the sum of the remaining spins. Clebsch–Gordan iteration fills the resultant parity interval in steps of one in spin, giving a singlet.

Write $u_l=\log(\lambda_0/\lambda_l)$ for the one-link cost. The Bessel recurrence gives

$$
 \frac{2(l+2)}{\beta}\le\frac{\lambda_l}{\lambda_{l+1}}
 \le1+\frac{2(l+2)}{\beta},\qquad
 \lambda_l=\frac{2e^{-\beta}}{\beta}I_{l+1}(\beta)
$$

with $I_{l+1}$ the modified Bessel function. The ratio is also at least one. Consequently $u_l\le l\log(1+2(l+1)/\beta)$, and the last half of the factors gives $u_l\ge c l\log(1+l/\beta)$ above a fixed multiple of $\beta$. Splitting there proves $u_{d l+d}\le C_d(\beta+u_l)$ for each fixed positive integer $d$. The tile height is bounded by a $D$-dependent constant plus six times the maximum nearby internal boundary label. A tile contains at most 27 sites and a boundary bond is needed only by its endpoint tiles. Hence the total replacement cost is at most $C_D(\beta\,\#\mathrm{bonds}+E_\partial)$ with $E_\partial$ the original internal boundary energy.

## Repeated projection and spatial variation

Let $\widetilde T=G^\dagger G$ for $G=\widetilde B^{1/2}K^{1/2}$ in the sector under study. For one label assignment with projector $P$ and internal energy $E$, compare $\|P\widetilde T P\|_M/\|\widetilde T\|_M$ by positive min–max after detachment on both sides. In each exterior block the denominator contains the replacement term, so summing over blocks loses no multiplicity. Absorb $2\log(l+1)/M$ into $u_l/4+C\beta$ on each bond. This gives the bound $\exp(C_0\beta\,\#\mathrm{bonds}-3E/4+C_1E_\partial)$ for the repeated compression itself.

For one seed link, let $E_r$ be the energy on the growing tile neighborhoods of screening (26). There are at most $C(r+1)^3$ internal bonds and $E_{\partial,r}\le E_r-E_{r-1}$ for $r\ge1$. Choose $0<\delta<1/2$ so $C_1\delta\le1/8$. At the first $r$ with $E_{\partial,r}\le\delta E_r$, a seed energy at least $h$ forces $E_r\ge h(1-\delta)^{-\max(r-1,0)}$. Such an $r$ exists by periodicity. Reserve $E_r/8$ to sum the independent labels using $\sum_{l\ge0\ \mathrm{doubled\ spins}}e^{-u_l/8}\le C(1+\beta)$. For $h\ge A\beta$ the remaining $E_r/2$ absorbs the volume cost and leaves $ch+\beta(r+1)^3$ by increasing $A$. Thus the projection on the bad event is dominated by a sum whose congruence by $\widetilde T^{1/2}$ is summable in Schatten norm. For the doubled-spin tail $Q_{e,u}$ this proves (2) since

$$
 \frac{\|GQ_{e,u}\|_{2M}^2}{\|G\|_{2M}^2}
 =\frac{\|\widetilde T^{1/2}Q_{e,u}\widetilde T^{1/2}\|_M}
        {\|\widetilde T\|_M}
 \le C e^{-cu},\qquad u\ge A\beta .
$$

This also bounds the single-insertion probability by Hölder and gives the second moment $C\beta^2$. For a colored left derivative $D_{e,i}$, use $\mathcal T$ for the unprojected cut transfer and $P$ now for its Gauss projector. The double commutator gives

$$
 \begin{aligned}
 \operatorname{Tr}P\mathcal T^{M-1}D_{e,i}^\dagger\mathcal T D_{e,i}
 &=\operatorname{Tr}P\mathcal T^M D_{e,i}^\dagger D_{e,i}\\
 &\quad+\tfrac12\operatorname{Tr}P\mathcal T^{M-1}
 K^{1/2}(D_{e,i}^2\widetilde B)K^{1/2}.
 \end{aligned}
$$

Only $\mathcal T$ passes through $P$. The Casimir and the two- and four-row relative derivative estimates bound this by $C\beta^2\operatorname{Tr}P\mathcal T^M$. The scalar derivatives use four faces. The remaining hops have the same relative bounds. Cauchy–Schwarz on the spectral sum in static frames §2 gives $\int|D_{e,i}w|\le C\beta$ for the normalized spatial density $w$ of $(GG^\dagger)^M$. This proof uses the weaker second moment above and needs no stronger neutral-sector estimate.

## Comparing one pair with common spectators

Transport the pair on its single bond. The base fiber is spin zero plus spin one. On spin zero use the scalar row and on spin one the three rows of the adjoint of the matrix of based plaquette vectors, with planes $12,23,31$. Each column has a private link absent from the other two. In this link a component $f$ perpendicular to their span is a coordinate on the unit three-sphere. Its gradient square is $1-f^2$ and $\Delta f=-3f$. With $H_h$ the clip to $[-h,h]$, integrating $\operatorname{div}(w H_h(f)\nabla f)$ gives

$$
 (1-h^2)\Pr_w(|f|<h)\le h\left(3+\int|\nabla w|\right)
 \le C h(1+\beta).
$$

Take $h=c/\beta$ and a union over three columns at **one** base. With probability at least one half each column has distance at least $h$ from the span of the others. Each row of the inverse frame then has norm at most $1/h$, giving least singular value at least $h/\sqrt3$. Tensoring with the identity on $S$ preserves the sum-of-squares lower bound. Reversing direction traces over the added pair only. The maps intertwine the site actions, so physical compression retains the pointwise calculation. This proves (3) without any simultaneous event on the spectator pairs.

In Casimir interpolation (3) the ratio of input to output kinetic eigenvalues is interpolated at $(l_{\rm in}+1)^2/\beta-(l_{\rm out}+1)^2/\beta$ on each link. The operators carrying the interpolation coefficients act on the output. Tensoring a word with the static identity preserves its coefficient norm. The two endpoint Gauss projections commute with every tuple of labels and have norm one. For a word of length $b$ the sum of band widths is at most $b$, giving at most $3^b$ blocks in a row or column regardless of the dimensions inside a block. The maximum-label shell splits into at most $b$ disjoint parts each dominated by one link tail. Thus the shell sum is bounded by

$$
 b\sum_{u>A\beta\ \mathrm{maximum\ doubled\ labels}}
   e^{-cu}(1+u/\beta)^{2b}
 \le [C(1+b)]^{Cb}.
$$

This applies to the final half factor and the full steps in static iteration (5)–(7). No physical projection is inserted between colored derivatives. The cut density on the used links commutes with the word apart from the spatial scalar. Casimir commutators increase length to at most $3b$ and conjugating each scaled derivative by that scalar replaces it by the derivative plus length-four plaquette multiplications. This gives length at most $12b$. The initial length and coefficient sum are fixed for one pair. The sum of log costs through step $j$ is bounded by $C^{j+1}$ since $\sum_{r=0\ \mathrm{transport\ steps}}^j (1+r)12^r\le C^{j+1}$.

For each frame map $f_i$ the resulting bound is static iteration (8) uniformly in $S$. Pair the operator $f_i(\widetilde T'_{\rm in})^jG_{\rm in}$ with its adjoint and pay for the remaining input powers. The reciprocal Schatten exponents add to

$$
 2\frac{2j+1}{2M}+\frac{M-2j-1}{M}=1.
$$

At equality $2j+1=M$ the remaining factor is the identity. The ratio in (3) is thus at most $C\exp(2C^{j+1})(\|\widetilde T_{\rm out}\|_M/\|\widetilde T_{\rm in}\|_M)^{2j+1}$. Restoring the cuts costs at most $2C_J(2j+1)|I|$ in the logarithm with $|I|\le C(1+j)^3$. Taking both directions and telescoping over the $p$ pairs proves (1). Each intermediate sector satisfies the same local cap. The case $p=0$ is equality. At $M=N$ the fixed choice $2/(2j+1)\le\epsilon$ gives the stated $\beta^\epsilon$ per pair. For $N<2j+1$ one uses $j=0$ and the bounded coupling range there.

## Actual contact factor in (4)

The probe is the point clover–gluino row of temporal products §4, including the full $\bar\lambda\gamma(F)$ probe of temporal clover §1. The current is $\gamma(F)\gamma_\mu\lambda$ with color contracted. Both have one gluino per center and a separate $1/g$. The four clover paths in current (4) are the cyclic shifts of $(+\mu,+\nu,-\mu,-\nu)$, each with its inverse subtracted and coefficient $1/8$. Spatial paths need no static charge. For the forward $0i$ square based at $(t,x)$ the ordered product is

$$
 U_0(t,x)\,U_i(t+1,x)\,U_0(t,x+\hat i)^{-1}\,U_i(t,x)^{-1}.
$$

Here $\hat i$ is the spatial unit step. Cycling or reversing the path retains a single fundamental and dual on neighboring sites across one transition. Repeated temporal matrices on that transition use the tensor product in the **same** site Haar integral. The original fermion sign remains at the temporal seam.

At one spacetime center the twelve original Grassmann coordinates annihilate every word of degree above twelve before integration. For one end site and one transition, the possible centers are the site and six neighbors on either end slice. Thus $D=14\cdot12=168$ works, independent of the total number of centers. For $a$ current or probe factors the numbers $p_t$ of pairs satisfy $\sum_{t\ \mathrm{transitions}}p_t\le a$ term by term.

At one slice let $r$ be its number of gluino rows. In the original normalization each row splits isometrically into annihilator and creator parts. The unique stable sorting sign is the parity of creator-before-annihilator inversions. The exact coherent image in each sorted term places the density between the two ordered lists. Its relative norm is bounded by the product of the row norms divided by $(1+m)^{r/2}$, by canonical metric (4)–(7). Summing the binary choices multiplies the bound for unit rows by at most $2^{r/2}$. This gives (8) there for arbitrary $r$ without a factorial. It retains every coincident contact. The spatial, color and readout coefficients have boundedly many bounded entries per insertion. Even summing the two endpoint indices of each static leg at both slice ends costs at most $16^{p_t}$ per transition. The entire contracted maps can be restricted to the physical spaces.

In the exact slice factor $G_{\rm left}^\dagger H G_{\rm right}$ of Ward compression, $H$ is this joint relative matrix. For a transition with static tensor $R_t$,

$$
 \left(\frac{\|G_{R_t}\|_{2N}}{\|T_1\|_N^{1/2}}\right)^2
 =\frac{\|T_{R_t}\|_N}{\|T_1\|_N}.
$$

Across the full circle the $2N$ half steps supply the original partition denominator $\|T_1\|_N^N$ and reciprocal exponents summing to one. For a union of intervals use just the included half steps with their actual exponents and neutral boundary cuts. Each neutral half has normalized cost one. Thus the total factor is at most

$$
 C^a(\sqrt\beta/2)^a
 \prod_{t\ \mathrm{transitions}}(C_\epsilon\beta^\epsilon)^{p_t}
 \le (C'_\epsilon\beta^{1/2+\epsilon})^a .
$$

This proves (4) for uniformly bounded fixed readouts and the stated supports. It gives no estimate independent of the incidence cap for general static tensors and no bound on an isolated open interval trace with unspent Hölder exponents.

## Submitted replay

I ran the following at the repository root with Python 3.13.2. The manuscript parsed under strict KaTeX 0.16.21 with six displays and 105 inline expressions.

```sh
rev=ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev^^2"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_static_multiplicity_dec14.md check_wilson_static_multiplicity_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_static_multiplicity_dec14.py" | python3 -I -B -
```

```text
ab6c7aa9d7e9af54a6dfea600fcffc23b73d12e7 de0705a4c63ed0918bdae6569caeb46df3a4b6cc 7c552172d5144fccfcfc2e7b31a17fa3de0d9935
7c552172d5144fccfcfc2e7b31a17fa3de0d9935 35761cc5244c321854342adbf7926f7187d9da1b 08e845907fdd0affca9c67d5a40daa40be01b6ae dce5cbed193068201e59df987be8b00d3a56507c
dce5cbed193068201e59df987be8b00d3a56507c e7a944bb0a8442289c8db8c1e3c3efb286674daa 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 62382d1ed1054c889f39468c44ad5ae1071cc76b
A n1/research/november_majorana_transfer_20261201/check_wilson_static_multiplicity_dec14.py
A n1/research/november_majorana_transfer_20261201/wilson_static_multiplicity_dec14.md
73ac4a4f1886bb37da757ee6214bab6a91dc2544
b2acaeb88ecf22c370b6213061cae2aa258bef252da7f96577e6cd1651c0674e  -
72098d31d9b8d0a09d917f2ab8daf83d83b4c504
0450683426578b61dd39d9a10be2aecca8ad5c250c36a8b50a5b982c86206f1d  -
{'decomposition': 441, 'exterior parity': 2580, 'exterior multiplicity': 2580, 'least even': 15, 'polygon': 2940, 'singlet': 2352, 'Holder': 463, 'frame support': 463, 'frame cost': 3241, 'spectator dimension': 55, 'frame lower': 4, 'distinct ends': 7236, 'site cap': 603, 'stable sort': 8191, 'binomial': 13, 'zero exterior': 15}
Wilson static multiplicity: 31192 exact checks passed
```

## Independent finite diagnostic

For doubled-spin labels I computed tensor multiplicities by successive differences of adjacent weights. If $t$ counts doubled weights, the character of the two Fock triplets is $[2(1+t^2)(1+t^{-2})]^2=4(t+t^{-1})^4$. Thus the code takes four copies of the product with four additional fundamental characters. The exterior traces are positive finite fixtures in each irreducible block. Separate tests traverse the four clover readings and inverses across even and odd seams and check the colored trace identity with a derivative that does not preserve the projected space.

The last test directly integrates the coherent exterior algebra of three modes with a nondiagonal number matrix of eigenvalues $2,3,5$ and a noncommuting skew pairing. It compares every coordinate word in every order with its sorted operator image. Mixed rows have Euclidean norm three. For their joint image $X$ on $n$ rows, the positive block test with diagonal blocks $3^n F$ and off-diagonal blocks $X,X^T$ verifies the relative estimate at one-body lower bound two. The seventh row duplicates the first after saturation.

Run this as standard input to `python3 -I -B -`.

```python
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from math import prod

counts = Counter()
def test(label,ok):
    if not ok:
        raise ArithmeticError(label)
    counts[label] += 1

@lru_cache(None)
def irreps(labels):
    # t^(-sum(labels)) times a polynomial in t^2.
    a = [1]
    for l in labels:
        prefix = [0]
        for c in a:
            prefix.append(prefix[-1]+c)
        a = [prefix[min(j+1,len(a))]-prefix[max(0,j-l)]
             for j in range(len(a)+l)]
    d = len(a)-1
    a.append(0)
    return {2*j-d:a[j]-a[j+1] for j in range((d+1)//2,d+1)
            if a[j]>a[j+1]}

for D,k in product((0,1,2,5,13,47,167,168),range(3,7)):
    ext = (1,)*(D+4)+(37,11,2)[:6-k]
    outer = {q:4*r for q,r in irreps(ext).items()}
    test('exterior dimension',sum((q+1)*r for q,r in outer.items())==
         64*2**D*prod(t+1 for t in ext[D+4:]))
    if k==6:
        test('interior maximum',max(outer)==D+4)
    for d in (2,9,64):
        src = tuple(d+i%3 for i in range(k))
        src = (src[0]+(sum(src)+sum(ext))%2,)+src[1:]
        mult = irreps(src)
        test('detached singlets',sum(n*mult.get(q,0) for q,n in outer.items())
             ==4*irreps(src+ext).get(0,0))
        dim = prod(x+1 for x in src)
        for q in outer.keys() & mult.keys():
            test('multiplicity',0<mult[q]<=dim)
            H = 2*((q+7)//4)
            for inner in range(3,k+1):
                dst = tuple((H if j<inner else 0)+x%2 for j,x in enumerate(src))
                test('replacement character',irreps(dst).get(q,0)>0)
        for m in (3,8,21):
            common = {q:r*((2*q+1)**m+19**m) for q,r in outer.items() if q in mult}
            test('same trace',sum(r*mult[q] for q,r in common.items())
                 <=dim*sum(common.values()))

def path(x,w,n):
    edges = []
    v = list(x)
    for a in w:
        j = abs(a)-1
        if a<0:
            v[j] = (v[j]-1)%n
        edges.append((tuple(v),j,1 if a>0 else -1))
        if a>0:
            v[j] = (v[j]+1)%n
    assert tuple(v)==x
    return edges

for n in (8,9):
    centers = set()
    for t in (0,n-1):
        for y in product((0,1,n-1),repeat=3):
            x = (t,)+y
            for i,j in combinations((1,2,3,4),2):
                p = (i,j,-i,-j)
                for k in range(4):
                    w = p[k:]+p[:k]
                    inv = tuple(-s for s in reversed(w))
                    e = path(x,w,n)
                    test('ordered inverse',path(x,inv,n)==[(a,b,-s) for a,b,s in e[::-1]])
                    legs = [(a,s) for a,b,s in e if b==0]
                    if i>1:
                        test('spatial',not legs)
                        continue
                    (a,r),(b,s) = legs
                    test('oriented pair',a[0]==b[0] and r+s==0 and
                         sum(min((u-v)%n,(v-u)%n) for u,v in zip(a,b))==1)
                    if (n-1,0,0,0) in (a,b):
                        centers.add(x)
    test('seam incidence',len(centers)*12==168)

def tm(A):
    return [list(r) for r in zip(*A)]

def mat(*args):
    A = args[0]
    for B in args[1:]:
        A = [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
    return A

def add(A,B,k=1):
    return [[x+k*y for x,y in zip(r,s)] for r,s in zip(A,B)]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def trace(A):
    return sum(row[i] for i,row in enumerate(A))

P = [[1,0,0],[0,1,0],[0,0,0]]
T = [[3,1,0],[1,2,0],[0,0,4]]
D = [[0,-1,1],[1,0,-2],[-1,2,0]]
def comm(X):
    return add(mat(D,X),mat(X,D),-1)

for m in range(3,16):
    R = mat(P,*([T]*(m-1)))
    full = trace(mat(R,tm(D),T,D))
    test('colored trace',2*full==2*trace(mat(R,T,tm(D),D))+trace(mat(R,comm(comm(T)))))
    test('projection loss',full>trace(mat(R,tm(D),P,T,P,D)))

# Three canonical modes. Bits 2i,2i+1 are psi_i, bar(psi)_i.
def wedge(X,Y):
    out = Counter()
    for u,a in X.items():
        for v,b in Y.items():
            if u&v:
                continue
            inv = sum((v & ((1<<i)-1)).bit_count() for i in range(6) if (u>>i)&1)
            out[u|v] += (-1)**inv*a*b
    return {k:v for k,v in out.items() if v}

def word(rows):
    x = {0:1}
    for r in rows:
        x = wedge(x,{1<<i:v for i,v in enumerate(r) if v})
    return x

B = [[3,1,0],[1,4,1],[0,1,3]]
A = [[0,1,2],[-1,0,1],[-2,-1,0]]
E = eye(6)
gauss = {0:1}
for i,j in product(range(3),repeat=2):
    for a,b,c in ((2*j,2*i+1,B[i][j]),(2*i,2*j,-A[i][j] if i<j else 0),
                  (2*i+1,2*j+1,A[i][j] if i<j else 0)):
        if c:
            gauss = wedge(gauss,{0:1,(1<<a)|(1<<b):c*(-1)**(a>b)})

basis = [[i for i in range(3) if (u>>i)&1] for u in range(8)]
outer = []
for L,J in product(basis,repeat=2):
    k = len(L)
    sign = (-1)**(k*(k+1)//2+k*len(J))
    x = word([E[2*i] for i in L]+[E[2*i+1] for i in J])
    outer.append({m:sign*v for m,v in x.items()})

def integral(rows):
    g = wedge(gauss,word(rows))
    flat = [wedge(g,z).get(63,0) for z in outer]
    return [flat[i:i+8] for i in range(0,64,8)]

Fock = integral([])
def op(r,j):
    a = [[0]*8 for _ in range(8)]
    for s in range(8):
        for i in basis[s]:
            a[s^(1<<i)][s] = (-1)**basis[s].index(i)*r[2*i+j]
    return tm(a) if j else a

def sorted_word(rows,choice):
    inv = sum(choice[:i].count(1) for i,t in enumerate(choice) if not t)
    factors = [op(r,0) for r,j in zip(rows,choice) if not j]
    factors += [Fock]+[op(r,1) for r,j in zip(rows,choice) if j]
    return [[(-1)**inv*x for x in r] for r in mat(*factors)]

def positive(A):
    B = [list(map(F,r)) for r in A]
    if B!=tm(B):
        return False
    while B:
        if B[0][0]<=0:
            return False
        B = [[x-y*r[0]/B[0][0] for x,y in zip(r[1:],B[0][1:])] for r in B[1:]]
    return True

test('positive density',positive(Fock))
for r in range(7):
    for p in permutations(range(6),r):
        rows = [E[i] for i in p]
        test('Berezin order',integral(rows)==sorted_word(rows,tuple(i%2 for i in p)))
R = [[3*x-1 for x in r] for r in E]
for n in range(1,8):
    rows = (R+R[:1])[:n]
    X = integral(rows)
    Y = [[0]*8 for _ in range(8)]
    for choice in product((0,1),repeat=n):
        Y = add(Y,sorted_word(rows,choice))
    test('mixed rows',X==Y)
    H = [[3**n*x for x in r] for r in Fock]
    test('relative norm',positive([r+s for r,s in zip(H,X)]+[r+s for r,s in zip(tm(X),H)]))
    if n==7:
        test('saturated duplicate',not any(map(any,X)))

print(dict(counts))
print(sum(counts.values()),'independent exact checks passed')
```

```text
{'exterior dimension': 32, 'detached singlets': 96, 'same trace': 288, 'multiplicity': 1815, 'replacement character': 4387, 'interior maximum': 8, 'ordered inverse': 2592, 'oriented pair': 1296, 'spatial': 1296, 'seam incidence': 2, 'colored trace': 13, 'projection loss': 13, 'positive density': 1, 'Berezin order': 1957, 'mixed rows': 7, 'relative norm': 7, 'saturated duplicate': 1}
13811 independent exact checks passed
```

These finite tests check the local algebra. Uniformity in the spectator count follows from the block comparison and the one-pair iteration. No numerical assertion about the interacting Haar integral or the signed Ward numerator is made.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
