# Technical review of the weighted mixed overlap pair and one spectral mark

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** I found no blocking gap in (1)–(7) or the ordered equal-chirality bound. The reduction preserves the mesh contribution, the undivided neutral kernel term and the original positive-exponent measure. Uniform control of the resulting interacting spectral mark remains open.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 61,456 exact checks. My independent diagnostic passed 16,624.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main also contains the preceding chord-difference pair. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Parent, chord differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Subject, screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |

Subject commit `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` and tree `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117`. Parent commit `cfb8126f38f9b5de255e59db5be34639f26ec690` and tree `58d8274762a2f66eed9b69c133cafe5a66e1c734`. Input main commit `9cb19ba623008afe624e87358c7712ce1859dd82` and tree `5acee41465353654930f6aa594147471e5031390`.

## Pinned inputs

The four direct local proof pins agree with the cited blobs. I checked the orientation, quartet law, ordered line weights, index assumption and thermal seam against the indicated source passages.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md` | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `n1/research/overlap_adjoint_20261205/check_overlap_screened_pair_dec16.py` | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `4b74282f692f6ed49cf226245720b5986a736e48` | `376df4a10645e152cdbb8726cfccdd6ccae0d1b42c4578036c559038099f9fd0` |
| `n1/research/overlap_adjoint_20261205/overlap_chord_differences_dec16.md` | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `n1/research/overlap_adjoint_20261205/overlap_rational_pair_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `9c47f59c74bd0fbf456c1c3537d2c95c35ef9bb4` | `9b9197fe31686e21eb63f8b65c570bf058d804bca88257c2e5331daf1e085191` |
| `n1/research/overlap_adjoint_20261205/gauge_weight.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `n1/research/overlap_adjoint_20261205/overlap_chiral_positions_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `n1/research/overlap_adjoint_20261205/overlap_tree_moments_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `n1/research/overlap_adjoint_20261205/overlap_exterior_marks_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `n1/research/overlap_adjoint_20261205/spectral_mass.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `n1/research/overlap_adjoint_20261205/nonabelian_center_index.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `n1/research/overlap_adjoint_20261205/measure_and_chiral.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `n1/research/overlap_adjoint_20261205/overlap_blocked_propagator_dec14.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `40d77329acb863991456d35dea7ec7704b1ca9d6` | `e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9` |
| `n1/research/overlap_adjoint_20261205/overlap_terminal_aliases_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `02b0d415729e337beb8797db8ba1a182a139bbda` | `e8b259cd964fc3f7fd6db6b1fcdbc17885c64b4809171b6ee7919f067a0fa76d` |
| `n1/research/overlap_adjoint_20261205/free_anchor.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `n1/research/overlap_adjoint_20261205/flat_holonomy.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1c4f6a42ff9f3da430e8e653f5cb72551acb1f53` | `2226df4cdafe76c90f391e94802e6888ca3c5e301aeca0a93c411367218520ef` |
| `n1/research/november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |

I also read the following files in [the November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) at commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0` and checked the Git blob headers against the retrieved bytes. In a checkout of the donor, `git cat-file blob <Git-blob-SHA-1> | shasum -a 256` reproduces each raw digest.

| File | Bytes | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| [YM/CF/Lattice/Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean) | 3574 | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| [YM/CF/Lattice/Cliff.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean) | 3706 | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |

Run from the repository root to reproduce the local object identities and digests.

```sh
git log -1 --format='%H %T %P' 9cb19ba623008afe624e87358c7712ce1859dd82
git log -1 --format='%H %T %P' cfb8126f38f9b5de255e59db5be34639f26ec690
git log -1 --format='%H %T %P' d1819ed1e56eb9059ad748068fba096aa5dbcc7d
git diff --name-status 9cb19ba623008afe624e87358c7712ce1859dd82 d1819ed1e56eb9059ad748068fba096aa5dbcc7d
git diff --name-status cfb8126f38f9b5de255e59db5be34639f26ec690 d1819ed1e56eb9059ad748068fba096aa5dbcc7d
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "9cb19ba623008afe624e87358c7712ce1859dd82"
parent = "cfb8126f38f9b5de255e59db5be34639f26ec690"
subject = "d1819ed1e56eb9059ad748068fba096aa5dbcc7d"
overlap = "n1/research/overlap_adjoint_20261205/"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,overlap+"overlap_screened_pair_dec16.md"),
                 (subject,overlap+"check_overlap_screened_pair_dec16.py"),
                 (parent,overlap+"overlap_chord_differences_dec16.md"),
                 (base,overlap+"overlap_threshold_erasure_dec13.md"),
                 (base,overlap+"overlap_rational_pair_dec15.md"),
                 (base,overlap+"gauge_weight.md"),
                 (base,overlap+"overlap_centered_minors_dec15.md"),
                 (base,overlap+"overlap_chiral_positions_dec15.md"),
                 (base,overlap+"overlap_tree_moments_dec15.md"),
                 (base,overlap+"overlap_exterior_marks_dec13.md"),
                 (base,overlap+"spectral_mass.md"),
                 (base,overlap+"nonabelian_center_index.md"),
                 (base,overlap+"measure_and_chiral.md"),
                 (base,overlap+"overlap_blocked_propagator_dec14.md"),
                 (base,overlap+"overlap_terminal_aliases_dec13.md"),
                 (base,overlap+"free_anchor.md"),
                 (base,overlap+"flat_holonomy.md"),
                 (base,wilson+"adjoint_full_operator_audit.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. Sign, multiplicity and the probability law, lines 10–64

Use the thermal adjoint half overlap $D$ at $N=32b$, $b=3^j\ge3$, $V=N^4$. The gauge links and spatial spin are periodic, the temporal spin antiperiodic. Keep the smooth collar measure $d\mu_\beta$ and $\beta/\log N$ in the indicated compact positive interval. In the original order the spin/color permutation has sign $(-1)^{6\cdot3}=1$ per site. The charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ has Pfaffian $-1$ per spin block and $\operatorname{Pf}C=(-1)^{3V}=1$. Thus the exponent $+\lambda^T C D_m\lambda/2$ for $D_m=D+m(1-D)$ gives the original polynomial $\operatorname{Pf}(C D_m)$.

The donor polar involution and chirality make $2D-1$ unitary, with $D^*=\mathrm{chir}\,D\,\mathrm{chir}$. Thus $D$ is normal and $D+D^*=2D^*D$. Each nonreal eigenvalue has even complex multiplicity by the antiunitary $\mathrm{chir}\,\mathrm{spinJ}$ followed by conjugation, which preserves its eigenspace and squares to $-1$. Its conjugate has the same multiplicity. At zero, let $h_\pm$ count the quaternionic lines of either chirality. The untwisted index input gives $2(h_+-h_-)\in4\mathbb Z$. Thus $2(h_++h_-)$ is divisible by four, including accidental pairs. The remaining multiplicity at one is also divisible by four by subtraction from $12V$.

For squared singular values $v_l$ counted once per quartet, there are $3V$ labels. From $D_m^*D_m=D^*D+m^2(1-D^*D)$ and the positive-mass orientation continued from $m=1$,

$$
\begin{aligned}
\operatorname{Pf}(CD_m)
 &=\prod_{l\ {\rm quartets}}[v_l+m^2(1-v_l)],\\
p_0&=\prod_{l\ {\rm quartets}}v_l,\qquad
p_2=\sum_{l\ {\rm quartets}}(1-v_l)
                  \prod_{\substack{i\ne l\\{\rm quartets}}}v_i .
\end{aligned}
$$

Here $p_0,p_2$ are ordinary coefficients, with no derivative factorial. At free links each allowed temporal momentum has nonzero sine since the temporal extent is even. The free symbol in free anchor §1 gives $0<v_l<1$. The collar weight is positive near identity, so $P_i=\int p_i\,d\mu_\beta>0$ for $i=0,2$. Consequently $P_0=Z_0$ is the vacuum denominator and $P_2$ normalizes the original one-mark law $\pi_1$ of §1. Neither the gauge weight nor the Pfaffian is changed to a probe-mass law.

### 2. Contact subtraction and two probe masses, lines 66–116

Let $E$ include the whole kernel. On the positive squared singular space of value $v$, $K=D^+-(1-EE^*)$ is $D^{-1}-1$. The spectral identities give

$$
\begin{aligned}
K&=\frac{D^*-D}{2v},\qquad K^*=-K,\qquad K^*K=\frac{1-v}{v}1,\\
A_m&=\frac{D_m^{-1}-(D_m^{-1})^*}{2(1-m)}
=\frac{D^*-D}{2[v+m^2(1-v)]}
=K(1-e_m(v)),\\
e_m(v)&=\frac{m^2(1-v)}{v+m^2(1-v)},\\
\frac{4e_{m/2}(v)-e_m(v)}3
&=\frac{m^4(1-v)^2}{(4v+m^2(1-v))(v+m^2(1-v))}
=e_{m/2}(v)e_m(v).
\end{aligned}
$$

Hence $A_{\rm aux}(m)=(4A_{m/2}-A_m)/3$ has the remainder in (2). On the kernel $D_m^{-1}$ is the real scalar $m^{-1}$ for $m>0$, while $K$ vanishes by the restricted contact subtraction. All probes vanish there. Skew adjunction and conjugation by chirality give off-diagonal chiral blocks. Real mass and the paired reality relation preserve the quaternionic structure.

For $z=N\sqrt v>0$, the product of the two $e$ factors at $m=1/N$ is at most $\min(1,1/(4z^4))$. Its square is bounded by $\chi(z)$ of §1. Thus for $x_b=2/(b+1)$,

$$
\frac{x_b^2}{4}\|K-A_{\rm aux}(1/N)\|_{\rm HS}^2
=x_b^2\sum_{\substack{l:\ v_l>0\\{\rm quartets}}}
 \frac{1-v_l}{v_l}[e_{1/(2N)}(v_l)e_{1/N}(v_l)]^2 .
$$

The factor four is the complex trace multiplicity. The squared Hilbert–Schmidt norm counts all complex entries.

### 3. Third commutator and the Schatten exponents, lines 118–177

For axis $\ell$, $0\le j\le\lfloor\log_2(N/2)\rfloor$, let $m_j=2^j/N$ and $U_{j,\ell}$ multiply at site $X$ by $\exp(2\pi\mathrm i\,2^j X_\ell)$. The derivation $\partial T=U_{j,\ell}T-TU_{j,\ell}$ multiplies each site block by the difference of the two phases. Each corresponding Wilson hop has difference at most $2\pi m_j$ also at the seam. The row and column sum bound yields $\|\partial^a H\|\le C_a m_j^a$, $1\le a\le3$, for the Hermitian Wilson kernel $H$. The closed collar gives $H^2\ge1/2$ and $\|H\|\le13$. The positive spectral projection contour in §3 stays at distance at least $1/\sqrt2-1/4$ from its spectrum.

For an invertible matrix $T$ write $R=T^{-1}$ in the next calculation. Applying Leibniz to $\partial R=-R(\partial T)R$ gives the ordered identity

$$
\begin{aligned}
\partial^3 R={}&-R(\partial^3 T)R
 +3R(\partial^2 T)R(\partial T)R\\
&+3R(\partial T)R(\partial^2 T)R
 -6R(\partial T)R(\partial T)R(\partial T)R .
\end{aligned}
$$

Using the resolvent on this contour proves (4) for $D$ through $D=(1+\mathrm{chir}\operatorname{sign}H)/2$. Chirality commutes with the site phase and gives the same estimate for $D^*$. For a nonreal phase, taking the adjoint of a commutator alone would change that phase.

Now take $T=D_m$ or its adjoint, $m\in\{m_j/2,m_j\}$. Each product with $r=2,3,4$ inverse factors uses total differentiated order three. Hölder with exponent $2r$ on each inverse has reciprocal sum $1/2$. Squaring the Hilbert–Schmidt estimate uses exactly

$$
\begin{aligned}
m_j^6\|R\|_{2r}^{2r}
&=4m_j^6\sum_{l\ {\rm quartets}}[v_l+m^2(1-v_l)]^{-r}\\
&\le4^{r+1}(5/4)^{4-r}m_j^6
\sum_{l\ {\rm quartets}}(v_l+m_j^2)^{-4}.
\end{aligned}
$$

Indeed $4[v+m^2(1-v)]-(v+m_j^2)\ge(3-m_j^2)v\ge0$ and $v+m_j^2\le5/4$. The factors $1/[2(1-m)]$ are bounded. This proves (5), including the kernel in the trace, since the phase need not preserve that subspace.

### 4. Summing the levels for a fixed matrix, lines 179–258

The chord comparison requires the same $A_{\rm aux}(1/N)$ at every frequency. Subtract and add $A_{\rm aux}(m_j)$ before applying the third commutator. On the positive spectral space the undifferentiated difference has norm bounded separately by $CN$, $Cv^{-1/2}$ and $Cm_j^4v^{-5/2}$ by the massive inverse norm and (2). On the kernel it vanishes. Since $\|\partial^3 T\|_{\rm HS}\le8\|T\|_{\rm HS}$, multiplying the two squared bounds by $x_b^2$ costs per quartet at most

$$
C\,\frac{2^{6j}}{(z^2+2^{2j})^4},\qquad
C\min(1,z^{-2},2^{8j}z^{-10})\quad(z>0)
$$

respectively. Here $48\le Nx_b=64b/(b+1)<64$. Both costs are bounded at $z\le1$. For $z>1$ the second is bounded by $C2^{6j}z^{-8}$ when $2^j\le z$, and by $Cz^{-2}$ otherwise. The first obeys both bounds.

For $z>1$ let $r=\lfloor\log_2 z\rfloor$ in the level sum. Extending either positive range upwards if needed,

$$
\begin{aligned}
z^{-8}\sum_{\substack{0\le j\le r\\{\rm dyadic\ levels}}}
 4^j(1+j)^2
 &\le\tfrac43 z^{-8}4^r(1+r)^2,\\
z^{-2}\sum_{\substack{j>r\\{\rm dyadic\ levels}}}16^{-j}(1+j)^2
 &\le z^{-2}16^{-r}(1+r)^2
 \left(\frac{1+1/16}{(1-1/16)^3}-1\right).
\end{aligned}
$$

Thus the sum is bounded by $C z^{-6}(1+\log z)^2$. At $z\le1$ the entire weight sum is finite. The mesh term after scaling costs at most $C N^{-4}(1+\log N)^2\min(1,z^{-2})$ at $z>0$, with the minimum replaced by one at zero. Since $z^{-4}(1+\log z)^2$ decreases on $[1,N]$, this has the required bound.

For the site chord weight $w(t_{12})$ of chord differences §2, the third commutator produces the sixth power of the phase difference. For distinct sites at largest cyclic coordinate distance $d$, the largest level with $2^j d\le1/2$ has $2^j d>1/4$. Its sixth power is at least eight in the maximizing axis, and the chord length lies between $4d$ and $4\pi d$. Thus the level sum controls $w(t_{12})$ there. Coincident sites use $w(1/N)$ exactly. This proves (7) from the full squared site blocks.

For $v>1/4$ the sum of the majorants in (7) is at most $3N^4(2/N)^6(1+\log N)^2$. For $0<v\le1/4$,

$$
x_b^2\frac{1-v}{v}\chi(z)
\ge 1728\,z^{-2}\chi(z)
\ge1728
\begin{cases}
1,&z\le1,\\
z^{-6}(1+\log z)^2,&z>1 .
\end{cases}
$$

The cost one at zero must be retained in the bound on the smooth matrix.

### 5. Undivided insertions, lines 260–300

An ordered plus and minus line use the centered insertions $\lambda^T C P_i\lambda/2-1$ for the line projections $P_i$. On the invertible locus the complex determinant of a quaternionic scalar is half its squared Hilbert–Schmidt norm. Summing color lines gives $p_0\|K_{+-}(X,Y)\|_{\rm HS}^2/2$. Since $K_{-+}=-K_{+-}^*$ and the weight is symmetric, the weighted sum uses precisely one quarter of the full squared block norms. In particular the unweighted ordered sum at fixed invertible field is

$$
\tfrac14 p_0\|K\|_{\rm HS}^2
=p_0\sum_{l\ {\rm quartets}}\frac{1-v_l}{v_l}=p_2.
$$

Splitting $K$ into the common probe and remainder costs at most twice the sum of their squares. Use (7) on the former and $w\le1$ with (3) on the latter. Multiplication by $p_0$ cancels the selected positive $v_l$ exactly. Any unselected zero annihilates the remaining product. This gives the term with $\mathbf1_{\{v_l>0\}}\chi(N\sqrt{v_l})$ in the original mark law.

The centered minor rule requires $1-h_+=1-h_-\ge0$ for this pair. At $h_+=h_-=1$ each site density $a_\pm(X)$ is half the complex trace of the corresponding kernel projection at $X$, with total one. The sum of the undivided products is $p_{\rm red}$, the product of the nonzero quartet values. Here the unique zero quartet is forced and $p_2=p_{\rm red}$. Therefore the remaining integrated term is bounded by

$$
\frac{x_b^2}{P_0}\int_{h_+=h_-=1} p_{\rm red}\,d\mu_\beta
\le x_b^2\frac{P_2}{P_0}\Pr_{\pi_1}(v_l=0).
$$

Since $\chi(0)=1$, these terms combine to (1). For two equal chiralities the rule forces two kernel lines there and none on the other side. The rank-two paired determinant summed over unordered sets is one by centered minors (3). Ordering contributes $2!$, with distinct lines at a common site retained. This gives twice the same last bound. Multiple zero quartets kill every one-mark weight and both pair readings.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show d1819ed1e56eb9059ad748068fba096aa5dbcc7d:n1/research/overlap_adjoint_20261205/check_overlap_screened_pair_dec16.py | python3 -I -B -
```

```text
{'circle': 1, 'mass': 1, 'skew': 1, 'two masses': 1, 'inverse cube': 90, 'order': 90, 'commutator': 28404, 'return to first mass': 28404, 'summed': 1052, 'physical strength': 11, 'shifted denominator': 693, 'soft': 660, 'positive': 1024, 'forced': 1024}
61456 exact checks passed
```

## Independent exact diagnostic

The first calculation uses paired 24-coordinate matrices with complex rotations and evaluates the signed Pfaffians of complementary coordinate sets directly. Grouping the spin pairs and moving whole pairs past each other preserves the orientation. These are algebraic tests of the normalized readings. The second calculation uses all 192 coordinates of each of two thermal $2^4$ fields, free links and the charged flat holonomy of the pinned example in the gauge with the holonomy on the cut. Its spatial Fourier blocks include all three colors. This smaller even period tests the matrix identities only.

The last tests use complex phases with ordered, noncommuting inverse products, then exact rational probe costs at the physical $32\cdot3^n$ periods. For the logarithmic weights the finite tests use the integer dyadic level. The analytic level and mesh inequalities above use the actual logarithms.

Run the following block with Python 3 and SymPy.

```python
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import prod, comb
from sympy import Matrix, Rational as Q, I, diag, eye, zeros, expand, sqrt, simplify
from sympy import kronecker_product as kron

tests=Counter()
def check(label,condition):
    if not condition:
        raise AssertionError(label)
    tests[label]+=1

def pfaffians(A):
    @lru_cache(None)
    def pf(ids):
        if not ids:
            return 1
        return sum((-1)**(j+1)*A[ids[0],ids[j]]*pf(ids[1:j]+ids[j+1:])
                   for j in range(1,len(ids)) if A[ids[0],ids[j]]!=0)
    def omit(*lines):
        return expand(pf(tuple(i for i in range(A.rows) if i//2 not in lines)))
    return omit

# Twelve paired lines in two sites, plus lines first.
J=kron(eye(12),Matrix([[0,1],[-1,0]]))
G=diag(*([1]*12+[-1]*12))
C=-J*G
E=eye(24)
check("charge",pfaffians(C)()==1)
W=eye(12)
for j in (0,1,2,6,7,8):
    a,b=(Q(3,5),Q(4,5)) if j<6 else (Q(5,13),Q(12,13))
    W[j,j]=W[j+3,j+3]=a
    W[j,j+3],W[j+3,j]=b,-b
U=diag(*(z for j in range(12) for z in ((I,-I) if j%3==0 else (1,1))))*kron(W,eye(2))
check("isometry",U.H*U==E and U.T*C*U==C and G*U==U*G)
def hs(T):
    return expand(sum(z*z.conjugate() for z in T))

for kind in ("regular","mixed","plus","minus","double"):
    D=zeros(12)
    vv=[]
    for i,t in enumerate([Q(3,4),2,0,63,1024,4]):
        if i<2 and kind in ("plus","minus"):
            D[i+6*(kind=="plus"),i+6*(kind=="plus")]=1
            vv.append(i)
        elif (i==0 and kind=="mixed") or (i<2 and kind=="double"):
            vv.append(0)
        else:
            v=1/(1+Q(t)**2)
            D[i,i]=D[i+6,i+6]=v
            D[i,i+6],D[i+6,i]=v*t,-v*t
            vv.append(v)
    D=U*kron(D,eye(2))*U.H
    check("half overlap",D.H+D==2*D.H*D and D.H==G*D*G)
    check("paired",D*J==J*D.conjugate() and (C*D).T==-C*D)
    check("polar",(G*(2*D-E))**2==E)
    kernel=D.nullspace()
    P=zeros(24)
    if kernel:
        L=Matrix.hstack(*kernel)
        P=L*(L.H*L).inv()*L.H
    K=(D+P).inv()-E
    check("complement",K.H==-K and G*K==-K*G and K*P==zeros(24))
    check("multiplicity",P.trace()==4*vv.count(0))
    red=prod(v for v in vv if v)
    coeff=prod(vv)
    p2=sum((1-v)*prod(vv[:i]+vv[i+1:]) for i,v in enumerate(vv))
    for m in (0,Q(1,96),Q(1,2),1):
        A=C*(D+m*(E-D))
        check("signed Pfaffian",pfaffians(A)()==prod(v+m*m*(1-v) for v in vv))
    pf=pfaffians(C*D)
    groups=[range(6),range(6,12)]
    def ordered(i,j):
        a,b=2*(i>=6)-1,2*(j>=6)-1
        return a*b*pf(i,j)-a*pf(i)-b*pf(j)+pf()
    def block(i,j):
        return K[2*i:2*i+2,2*j:2*j+2]
    mixed=0
    for i,j in product(*groups):
        u=ordered(i,j)
        if kind=="regular":
            z=coeff*hs(block(i,j))/2
        elif kind=="mixed":
            z=red*P[2*i,2*i]*P[2*j,2*j]
        else:
            z=0
        check("mixed minor",u==z)
        mixed+=u
    check("mixed total",mixed==p2*int(kind in ("regular","mixed")))
    for lines,name in zip(groups,("plus","minus")):
        same=sum(ordered(i,j) for i,j in product(lines,repeat=2) if i!=j)
        check("ordered same",same==2*p2*int(kind==name))
    def probe(m):
        A=(D+m*(E-D)).inv()
        return (A-A.H)/(2*(1-m))
    B=D.H*D
    for m in (Q(1,96),Q(1,2)):
        def error(m):
            return m*m*(E-B)*(B+m*m*(E-B)).inv()
        A=(4*probe(m/2)-probe(m))/3
        check("two masses",K-A==K*error(m)*error(m/2))
        check("real zero",A*P==zeros(24))
        def e(v,m):
            return m*m*(1-v)/(v+m*m*(1-v))
        check("complex trace",hs(K-A)==4*sum((1-v)/v*(e(v,m)*e(v,m/2))**2
                                                for v in vv if v))

# Complete 2^4 thermal fields. Fourier transform spatial sites only.
gamma4=kron(Matrix([[0,1],[1,0]]),eye(2))
chir=kron(eye(2),diag(1,1,-1,-1))
phase=kron(diag(1,-1),eye(4))
def diff(A):
    return phase*A-A*phase
def clean(A):
    return A.applyfunc(expand)
slots={}
for seam in (-1,1):
    # The + sign includes the charged adjoint holonomy in the time cut.
    T=Matrix([[0,1],[seam,0]])
    slots[seam]=[]
    for k in range(4):
        H0=kron(2*k*eye(2)-(T+T.H)/2,eye(4))+kron((T-T.H)/2,gamma4)
        H=chir*H0
        if seam<0:
            omega=sqrt(4*k*k+1)
            check("free square",H**2==omega**2*eye(8))
            S=H/omega
            v=[(1+2*k/omega)/2]*2
        else:
            S=chir if k else -chir*kron(T,eye(4))
            v=[int(k>0),1]
            check("holonomy sign",S*H==H*S and S**2==eye(8) and
                  (S*H).is_positive_definite)
        D=(eye(8)+chir*S)/2
        check("zero count",8-D.rank()==4*v.count(0))
        slots[seam].extend(v*comb(3,k))
        for m in (Q(1,2),Q(1,4)):
            B=D+m*(eye(8)-D)
            R=B.inv().applyfunc(simplify)
            P=clean(R.H*R)
            for r in (2,3,4):
                check("Schatten",simplify((P**r).trace()-4*sum(
                    (z+m*m*(1-z))**(-r) for z in v))==0)
            a,b,c=diff(B),diff(diff(B)),diff(diff(diff(B)))
            third=-R*c*R+3*R*b*R*a*R+3*R*a*R*b*R-6*R*a*R*a*R*a*R
            check("inverse",(third-diff(diff(diff(R)))).applyfunc(simplify)==zeros(8))
            check("site phase",simplify(hs(clean(third))-64*(
                hs(R[:4,4:])+hs(R[4:,:4])))==0)
for spectrum,nzero in [(3*slots[-1],0),(slots[-1]+2*slots[1],8)]:
    check("full spectrum",4*len(spectrum)==192 and 4*spectrum.count(0)==nzero)


# Non-selfadjoint phases and ordered inverse products.
phase=diag(1,I,-1,-I)
for t in range(1,8):
    B=Matrix([[t+3,2,-1,I],[I,3,t,0],[0,1,2,-1],[-I,1,1,4]])
    R=B.inv().applyfunc(expand)
    a,b,c=diff(B),diff(diff(B)),diff(diff(diff(B)))
    parts=[(c,),(a,b),(b,a),(a,a,a)]
    terms=[]
    for entry in parts:
        W=R
        for f in entry:
            W=clean(W*f*R)
        terms.append(W)
        moment=clean((R.H*R)**(1+len(entry))).trace()
        check("trace bound",hs(W)<=moment*prod(hs(f) for f in entry))
    check("order matters",terms[1]!=terms[2])
    check("complex phase",clean(-terms[0]+3*(terms[1]+terms[2])
          -6*terms[3]-diff(diff(diff(R))))==zeros(4))

# Exact dyadic levels, including near-zero, mesh and band endpoints.
for n in range(1,7):
    b=3**n
    N=32*b
    x=F(2,b+1)
    J=(N//2).bit_length()-1
    check("physical scale",48<=N*x<64)
    for z in [F(0),F(1,N),F(1),F(N,2),F(N)]+[
            F(2**k*8+d,8) for k in range(J+1) for d in (-1,0,1)]:
        v=(z/N)**2
        level=max(0,int(z).bit_length()-1)
        total=0
        for j in range(J+1):
            f=2**j
            m=F(f,N)
            def rem(t):
                return e(v,t)*e(v,t/2)
            actual=(1-v)/v*(rem(m)-rem(F(1,N)))**2/N**2 if v else 0
            envelope=min(z**(-2),f**6*z**(-8)) if z>1 else 1
            check("probe return",actual<=envelope)
            for a in (m/2,m):
                for r in (2,3,4):
                    trace=m**6/(N**2*(v+a*a*(1-v))**r)
                    check("all inverse powers",trace<=4**4*envelope)
            total+=F((j+1)**2,f**4)*envelope
        cost=(level+1)**2*z**(-6) if z>1 else 1
        check("dyadic sum",total<=6*cost)
        if 0<v<=F(1,4):
            mark=(level+1)**2*z**(-4) if z>1 else 1
            check("small positive",cost<=x*x*(1-v)*mark/v)
        if v>F(1,4):
            check("high total",3*N**4*cost<=192*(J+2)**2*F(1,N**2))
        check("mesh",F((J+2)**2,N**4)*(min(1,z**-2) if z else 1)<=4*cost)

print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'charge': 1, 'isometry': 1, 'half overlap': 5, 'paired': 5, 'polar': 5, 'complement': 5, 'multiplicity': 5, 'signed Pfaffian': 20, 'mixed minor': 180, 'mixed total': 5, 'ordered same': 10, 'two masses': 10, 'real zero': 10, 'complex trace': 10, 'free square': 4, 'zero count': 8, 'Schatten': 48, 'inverse': 16, 'site phase': 16, 'holonomy sign': 4, 'full spectrum': 2, 'trace bound': 28, 'order matters': 7, 'complex phase': 7, 'physical scale': 6, 'probe return': 2226, 'all inverse powers': 13356, 'dyadic sum': 210, 'mesh': 210, 'small positive': 198, 'high total': 6}
16624 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
