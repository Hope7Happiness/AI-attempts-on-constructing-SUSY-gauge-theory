# Technical review of the overlap pressure cutoff and the two comparison scales

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** The common rank event gives (1) over the full mass window, both bounds in (2) and (3) through every allowed total degree. Both endpoint powers and the smaller exceptional term in the coherent comparison follow. The coherent estimate is for fixed insertion counts. No bound on the interacting low readings follows. I reviewed the smooth bands and weighted marks inputs separately.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 11,646 exact checks. My independent diagnostic passed 2,752 exact checks.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_pressure_cutoff_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main also contains the seven preceding proof and checker pairs. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Chord differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Weighted tail | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |
| Smooth bands | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `7122e2608891e98f544bae352d76829e0aac7df8` | `444176e5442d1c08215181e6b4aa5ba1c068db6491d6621c1d8a9f478cc044a3` | `17d5893e86f44ffeec9d8becbf41fea5b9eaacc62345801aaae87238206707b1` |
| Parent, coherent cutoff | `3e86590436618acd37556908fa28975b6b954e76` | `3246741b8eaaa0696786369c2ddc03d6631f8c9a` | `842243f1fa4c4abda6c3ff0f38eed5922ca3af51e4b2f92f6049c222bf00201b` | `bfd82861afc268d5c039236080566ec0da75d2a2820d51fe8479f723f6085fd9` |
| Subject, pressure cutoff | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `33bd641c885dbbe35d64dcbc5a69f89f2deeddef` | `174a7228632ce51917e27db74fc7344b3b414ae2d252c0ec32efbfb3833a8815` | `7e508f1fccc9386c84821a4e549a5e67ece83037856b1191ba5d645e9c7fc259` |

Subject commit `3660a8e0c3a21ad977ade3e87923eefdb36f486f` and tree `33bd641c885dbbe35d64dcbc5a69f89f2deeddef`. Parent commit `3e86590436618acd37556908fa28975b6b954e76` and tree `3246741b8eaaa0696786369c2ddc03d6631f8c9a`. Input main commit `9cb19ba623008afe624e87358c7712ce1859dd82` and tree `5acee41465353654930f6aa594147471e5031390`.

## Pinned inputs

All five direct proof citations match the pinned blobs. The remaining inputs give the pressure, thermal grid, chiral and minor context. I use the cited uniform logarithmic cost and pressure estimates as prior results.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_pressure_cutoff_dec16.md` | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `36768c25567bd081b70b0bec219e4f4cfb756f1a` | `7534b57e9889101dd0df9a3a6e18c457723439d2d540bf15655e293517b027a5` |
| `n1/research/overlap_adjoint_20261205/check_overlap_pressure_cutoff_dec16.py` | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `03d0491d6c106bea131bbd0c4198875084ff7702` | `e4f23d4949763933438e3d8507b7663e58eb594a6b445ac41fe345569e85c65b` |
| `n1/research/overlap_adjoint_20261205/overlap_logarithmic_cost_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `n1/research/overlap_adjoint_20261205/overlap_coefficient_laws_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `n1/research/overlap_adjoint_20261205/overlap_smooth_bands_dec16.md` | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `20b7ed7acf19129e967b35f7363a7f9819d4df56` | `69f3808048c39bd8324465b902cc5a7cc0b8a0d664d7c0fcf6997921c50853dd` |
| `n1/research/overlap_adjoint_20261205/overlap_coherent_cutoff_dec16.md` | `3e86590436618acd37556908fa28975b6b954e76` | `6d42ff1c6b0883290b70f063d06636fe1b93b6f5` | `48b216eca71be63f8339c89666f576ac1eb77d66abb5e177e800df633c007874` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_tail_dec16.md` | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `8e318cdd64ab406c5373b8433e192205900c0f6f` | `febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_marks_dec16.md` | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `n1/research/overlap_adjoint_20261205/overlap_soft_minors_dec16.md` | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `n1/research/joint65_20261211/joint_pressure_integral_dec12.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `06912f0508a715ed4c2645317eab7a615b5f79be` | `477dda939e057602658961da07e5cccc70a88ff333d7e4034cff37fe0a459a56` |
| `n1/research/joint65_20261211/thermal_mass_response_dec12.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `n1/research/overlap_adjoint_20261205/free_anchor.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `n1/research/overlap_adjoint_20261205/measure_and_chiral.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `n1/research/overlap_adjoint_20261205/gauge_weight.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

Run from the repository root to reproduce the local object identities and digests.

```sh
git log -1 --format='%H %T %P' 9cb19ba623008afe624e87358c7712ce1859dd82
git log -1 --format='%H %T %P' cfb8126f38f9b5de255e59db5be34639f26ec690
git log -1 --format='%H %T %P' d1819ed1e56eb9059ad748068fba096aa5dbcc7d
git log -1 --format='%H %T %P' 81172d0b2c9c086726552e0c70bc2ec5cf4c4784
git log -1 --format='%H %T %P' 785c928dcaafd23dbe55e6ac671ba8231698dba1
git log -1 --format='%H %T %P' 7ad78757416aab1bef61e70e8a5f9e8f73ad4437
git log -1 --format='%H %T %P' aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd
git log -1 --format='%H %T %P' 3e86590436618acd37556908fa28975b6b954e76
git log -1 --format='%H %T %P' 3660a8e0c3a21ad977ade3e87923eefdb36f486f
git diff --name-status 9cb19ba623008afe624e87358c7712ce1859dd82 3660a8e0c3a21ad977ade3e87923eefdb36f486f
git diff --name-status 3e86590436618acd37556908fa28975b6b954e76 3660a8e0c3a21ad977ade3e87923eefdb36f486f
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "9cb19ba623008afe624e87358c7712ce1859dd82"
chord = "cfb8126f38f9b5de255e59db5be34639f26ec690"
screened = "d1819ed1e56eb9059ad748068fba096aa5dbcc7d"
soft = "81172d0b2c9c086726552e0c70bc2ec5cf4c4784"
marks = "785c928dcaafd23dbe55e6ac671ba8231698dba1"
tail = "7ad78757416aab1bef61e70e8a5f9e8f73ad4437"
smooth = "aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd"
parent = "3e86590436618acd37556908fa28975b6b954e76"
subject = "3660a8e0c3a21ad977ade3e87923eefdb36f486f"
overlap = "n1/research/overlap_adjoint_20261205/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,chord,screened,soft,marks,tail,smooth,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,overlap+"overlap_pressure_cutoff_dec16.md"),
                 (subject,overlap+"check_overlap_pressure_cutoff_dec16.py"),
                 (base,overlap+"overlap_logarithmic_cost_dec13.md"),
                 (base,overlap+"overlap_coefficient_laws_dec13.md"),
                 (smooth,overlap+"overlap_smooth_bands_dec16.md"),
                 (parent,overlap+"overlap_coherent_cutoff_dec16.md"),
                 (tail,overlap+"overlap_weighted_tail_dec16.md"),
                 (marks,overlap+"overlap_weighted_marks_dec16.md"),
                 (soft,overlap+"overlap_soft_minors_dec16.md"),
                 (base,joint+"joint_pressure_integral_dec12.md"),
                 (base,joint+"thermal_mass_response_dec12.md"),
                 (base,overlap+"free_anchor.md"),
                 (base,overlap+"measure_and_chiral.md"),
                 (base,overlap+"gauge_weight.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. A single rank test, lines 10–71

Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)$, the thermal seam, periodic gauge and space, smooth collar measure $d\mu_\beta$ and positive Majorana exponent. For the full adjoint half overlap $D$, write $D_m=D+m(1-D)$ at sea mass $m$. With the original charge $C$ and one squared singular value $v_l$ per quartet,

$$
\begin{aligned}
 D_m^*D_m&=D^*D+m^2(1-D^*D),\\
 p_m^{\rm sea}&=\operatorname{Pf}(C D_m)
       =\prod_{l\ {\rm quartets}}[v_l+m^2(1-v_l)],\qquad
 Z_m=\int p_m^{\rm sea}\,d\mu_\beta .
\end{aligned}
$$

All $3V$ factors are nonnegative and increasing in $m^2$. The free thermal point has no zero and lies in the positive collar, so $Z_0>0$. The event $\mathcal G$ uses the **massless** complex rank at threshold $N^{-1/6}$, including its kernel. Its complement depends only on links. Consequently the supremum in (1) equals the integral at $y=N^{3/2}$ in the same vacuum units. It suffices to bound this endpoint. At all $0\le y\le N^{3/2}$,

$$
\begin{aligned}
 m=x_b\sqrt y&\le 64N^{-1/4}\le1,\\
 v_l\le N^{-1/3}\quad&\Longrightarrow\quad
 v_l+m^2(1-v_l)
 \le N^{-1/3}(1+4096N^{-1/6})\le 4N^{-1/3}
\end{aligned}
$$

eventually. Thus every tested coordinate belongs to the massive count at $\delta=2N^{-1/6}$. This uses **all** massive labels in logarithmic cost (7), avoiding the correction for marked labels needed in its separate massless version. Indeed each counted quartet contributes at least $\log(h/\delta)$ to the all-label logarithmic sum there, since both $\sqrt{v_l}$ and $m$ are at most its massive singular value. Passing from quartets to complex coordinates costs four.

For $s=\beta^{-221/220}$, $h=s^{1/4}$ and $\beta/\log N$ in the fixed compact positive interval,

$$
 \log(h/\delta)=\tfrac16\log N-\tfrac{221}{880}\log\beta-\log2
 \ge\tfrac1{12}\log N\ge c\beta
$$

eventually, with $c>0$ independent of $m$. In (7) use the tail argument $AVs$ for fixed $A>0$. The massive bound is at most

$$
 \frac{(2C_0+2C_1+4A)Vs}{c\beta}.
$$

Here $C_0,C_1$ are the constants in logarithmic cost (1). Choosing $C_B\ge(2C_0+2C_1+4A)/c$ puts the failure probability below or equal to $e^{-2AVs}$ in the sea marginal. The joint mark experiment integrates out exactly, including the mandatory zero labels. No restriction from the separately conditioned fixed-count law applies.

For free squared singular values $v_{l,\rm f}$, the thermal inverse-square sum and the Lipschitz correction in coefficient laws (3) give

$$
\begin{aligned}
 \log(Z_m/Z_0)
 &\le m^2\sum_{l\ {\rm free\ quartets}}\frac{1-v_{l,\rm f}}{v_{l,\rm f}}
        +CV(m/\beta+s)\\
 &\le C V(m^2+m/\beta+s),\\
 \frac{m^2+m/\beta}{s}
 &\le4096N^{-1/2}\beta^{221/220}
          +64N^{-1/4}\beta^{1/220}\longrightarrow0 .
\end{aligned}
$$

Fix $C'$ so that the log ratio is at most $C'Vs$, then $2A\ge B+C'$ and finally $C_B$ as above. Multiplying the sea probability by $Z_m/Z_0$ proves (1). There is no union over masses.

### 2. Both sums and the late levels, lines 73–125

Take $N^{-1}\le d\le N^{-1/4}$ and $L\ge1$ with $L(0)=1$ and Lipschitz constant at most one. In smooth bands (1), $n(4t)$ counts positive singular coordinates through $4t$, so it is controlled by the full rank on $\mathcal G$ for $4t\le N^{-1/6}$. With $t=2^q d<1$, define the comparison size as in the manuscript,

$$
 \epsilon_L=\frac{L(\log(Nd))}{Nd^3}\sqrt{s/\beta}.
$$

For these early levels the summand obeys

$$
 \frac{\sqrt{n(4t)}}{(Nt)^3}L(\log(Nt))
 \le\sqrt{C_B}\,\epsilon_L(1+q\log2)2^{-3q}.
$$

At a late level $4t>N^{-1/6}$, necessarily $2^q>N^{1/12}/4$. Let $J$ be the first nonnegative integer satisfying that strict inequality. Replace $\sqrt{C_B}$ by $\sqrt{12\beta/s}$ using $12V$ for the rank. The whole late contribution divided by $\epsilon_L$ is bounded by

$$
\begin{aligned}
 \sqrt{12\beta/s}\sum_{\substack{q\ge J\\{\rm dyadic\ levels}}}
             (1+q)8^{-q}
 &=\sqrt{12\beta/s}\,8^{-J}
             \left[\frac{8(1+J)}7+\frac8{49}\right]\\
 &\le C\beta^{441/440}(1+\log N)N^{-1/4}
       \longrightarrow0.
\end{aligned}
$$

This proves the spatial bound for the centered inverse $K$ and its smooth low part $K_{\le d}$ in the weighted squared Hilbert–Schmidt norm $H_L$ of smooth bands §1. Only the fieldwise estimate of that note is used.

For $t<\sqrt{v_l}\le2t$ the other summand satisfies

$$
 x_b^2\frac{1-v_l}{v_l}(N\sqrt{v_l})^{-4}
    L(\log(N\sqrt{v_l}))^2
 \le \frac{64^2(1+\log2)^2}{(Nt)^6}L(\log(Nt))^2.
$$

There are at most $n(4t)/4$ such quartets. Sum over the disjoint bands, including their upper endpoints. The sum of squares of the nonnegative spatial majorants is at most the square of their sum, proving the second line of (2) independently of any lower bound on $H_L$.

### 3. Coherent comparison and total degrees, lines 127–162

Use $B=1$ in (1). In coherent cutoff (1), $E_{k_+,k_-}(d)$ is the norm of the difference of the two square roots and $M_{k_+,k_-}(d')$ is the weighted position integral at $d'=1,d$. For fixed chiral counts $k_+,k_-$ with total $k$, the nonempty matching estimate costs $H_L(K-K_{\le d})$ per pair after squaring. On $\mathcal G^c$ each unordered reading summed over sets is bounded by the coefficient of $u^k$ in $p_u^{\rm sea}$. The smooth multiplier has modulus at most one, and the kernel columns are unchanged. Ordering costs $k_+!k_-!$. Multiplying by $x_b^k$ and using positivity at $y=1$ gives the squared error contribution at most $C_k e^{-Vs}$. Thus for either starting cutoff,

$$
 E_{k_+,k_-}(d)
 \le C_{k,\phi}
   \sum_{\substack{1\le p\le\min(k_+,k_-)\\{\rm matching\ sizes}}}
      \epsilon_L^p\sqrt{M_{k_+-p,k_--p}(d')}
       +C_k e^{-Vs/2}.
$$

The absolute estimate of coherent cutoff (5) follows by factoring a difference of squares. For (6) take a fixed finite collection closed under removing one pair, containing $(0,0)$. The maximum square root $R(d')$ over that collection is at least one. When $\epsilon_L\le1$, using both starting cutoffs gives

$$
 |R(1)-R(d)|\le C(\epsilon_L+e^{-Vs/2})\min(R(1),R(d)).
$$

A bounded $\epsilon_L$ gives a bounded ratio by retaining the finite powers.

For the marked polynomial use $L(t)=1+t$ and the original weight $\chi$ from weighted tail (1). For each $\sqrt{v_l}>d$ the high mark ratio is $a_l=x_b^2(1-v_l)\chi(N\sqrt{v_l})/v_l$. Those denominators are positive. The low polynomial retains the constant factor $v_l$ on each such label. All zeros remain on the low side. Multiplication by the high product of $1+y a_l$ exactly recovers the full integrand. On $\mathcal G$ the coefficient of $y^p$ in that product is at most $(C\epsilon_L^2)^p/p!$ by (2). On $\mathcal G^c$ the nonnegative truncated polynomial is bounded by $p_{x_b\sqrt y}^{\rm sea}$ since $0\le\chi\le1$.

For $F_{j_*}$ the normalized sum through degree $j_*$, this gives

$$
\begin{aligned}
 1\le F_{j_*}(y,d)&\le F_{j_*}(y,1)\\
 &\le \sum_{\substack{0\le p\le j_*\\{\rm high\ mark\ counts}}}
     \frac{(Cy\epsilon_L^2)^p}{p!}F_{j_*-p}(y,d)+e^{-Vs}\\
 &\le e^{Cy\epsilon_L^2}F_{j_*}(y,d)+e^{-Vs}.
\end{aligned}
$$

The constant coefficient after integration is one. Division proves (3) simultaneously for all $0\le j_*\le3V$ and $0\le y\le N^{3/2}$. No individual small coefficient is divided out.

### 4. Endpoint powers, lines 164–189

The square root in $\epsilon_L$ equals $\beta^{-441/440}$. For the multiplier $L_N\ge1$ in the stated cutoff range,

$$
\begin{aligned}
 d=L_N N^{-1/3}\beta^{-1/1320}
 &\ \Longrightarrow\
 \epsilon_L=L_N^{-3}\beta^{-1}(1+\log(Nd))
 \le C L_N^{-3}\quad (L(t)=1+t),\\
 d=L_N N^{-1/3}\beta^{-147/440}
 &\ \Longrightarrow\
 \epsilon_L=L_N^{-3}L(\log(Nd))
 \le (1+a)L_N^{-3}
\end{aligned}
$$

in the second line for the moving minimum of smooth bands §4 with $a\ge0$. Both choices require $d\le N^{-1/4}$ as stated. In the first case $y=o(L_N^6)$ suffices for convergence in (3) uniformly in the degree cutoff. The full $y$ window by itself gives an inequality only. In the second case $a=L_N\to\infty$ makes the spatial comparison error vanish relatively and the limiting inverse tree tail vanish by smooth bands (5). This second weight leaves the marked polynomial outside that conclusion.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show 3660a8e0c3a21ad977ade3e87923eefdb36f486f:n1/research/overlap_adjoint_20261205/check_overlap_pressure_cutoff_dec16.py | python3 -I -B -
```

```text
{'square root': 1, 'first endpoint': 1, 'second endpoint': 1, 'rank transition': 1, 'late bands': 1, 'tilt': 1, 'mass range': 30, 'massive coordinate': 540, 'late threshold': 4320, 'translated series': 30, 'exceptional domination': 3360, 'degree independent': 3360}
11646 exact checks passed
```

## Independent exact diagnostic

The period tests use integer powers to avoid fractional-root rounding. The joint-law tests sum all mark subsets and compare exponentiated logarithmic counts for positive-probability configurations. In the last test, $z=N\sqrt v$ takes dyadic values, zero or the unit singular endpoint $z=N$. The two polynomial variables are $y$ and $\log 2$, kept formal. At $z=N$ the mark vanishes. Replacing $\log 2$ by one majorizes every nonnegative coefficient for the exceptional comparison. The finite examples test algebra and quantifiers. The uniform pressure and logarithmic estimates enter the proof separately.

Run the following block with Python 3.10 or later.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, prod

tests=Counter()
def check(label,ok):
    if not ok:
        raise AssertionError(label)
    tests[label]+=1

# All powers are tested by positive integer comparisons on allowed periods.
def tail(q):
    return F(56*(1+q)+8,49*8**q)
for i in range(38,125):
    N=32*3**i
    x=F(2,3**i+1)
    check("actual mass",x*N<64 and x**4*N**3<1)
    check("mass inclusion",x**12*N**11<=3**6)
    check("crude inclusion",64**12<=3**6*N)
    J=0
    while (4*2**J)**12<=N:
        J+=1
    check("first late",(4*2**(J-1))**12<=N<(4*2**J)**12)
    check("late decay",N*tail(J)**4<(128*(J+1))**4)
    for a in [F(1),F(3,4),F(5,11),F(1,128),F(1,2**32)]:
        check("cutoff range",a**4*N**3>=1 and a<=1)
        q=J-1
        while (4*a*2**q)**12<=N:
            q+=1
        check("late shift",q>=J and tail(q)<=tail(J))
        check("infinite remainder",tail(q)-tail(q+1)==F(1+q,8**q))

# Use squared thresholds and exponentiate the log test before comparison.
for v in [(F(0),F(1,4096),F(1,64),F(1)),
          (F(0),F(0),F(1,1024),F(1,4)),
          (F(1,1024),F(1,64),F(1,64),F(1,2))]:
    prev=F(0)
    for m2 in [F(0),F(1,4096),F(1,1024),F(1,16),F(1)]:
        massive=[a+m2*(1-a) for a in v]
        sea=prod(massive)
        check("mass monotonicity",prev<=sea)
        prev=sea
        marginal=F(0)
        for S in product((0,1),repeat=len(v)):
            weight=prod(m2*(1-a) if bit else a for a,bit in zip(v,S))
            marginal+=weight
            if not weight:
                continue
            den=[max(m2,a) if bit else a for a,bit in zip(v,S)]
            check("mandatory marks",min(den)>0)
            for h2,d2 in [(F(1,16),F(1,64)),(F(1),F(1,1024)),(F(1),F(1,4))]:
                r=4*sum(w<=d2 for w in massive)
                exp2L=prod(max(1,h2/b) for b in den)
                check("massive log count",exp2L**4>=(h2/d2)**r)
        check("sea marginal",marginal==sea)

# Solve for the N and beta powers, with or without the spatial logarithm.
s=-F(221,220)
for loss in (0,1):
    betaPower=(s-1+2*loss)/6
    check("cutoff exponent",betaPower==[-F(147,440),-F(1,1320)][loss])
    check("squared error",s-1-6*betaPower+2*loss==0 and 3*(-F(1,3))+1==0)
    check("endpoint window",F(1,3)-F(1,4)==F(1,12) and betaPower<0)

# Sparse polynomials in y and log(2), keyed by their two degrees.
def mul(P,Q):
    out=Counter()
    for (i,j),a in P.items():
        for (r,s),b in Q.items():
            out[i+r,j+s]+=a*b
    return out
def truncate(P,n):
    return {ij:a for ij,a in P.items() if ij[0]<=n}
def leq(P,Q):
    return all(a<=Q.get(ij,0) for ij,a in P.items())
def at_log_one(P):
    R=Counter()
    for (i,j),a in P.items():
        R[i,0]+=a
    return R
unit={(0,0):F(1)}
N=288
x=F(2,10)
for grid in [(0,0,1,2,16,N),(0,1,4,4,8,128),(1,2,4,8,32,32),
             (0,)*6,(N,)*6,(1,1,1,1,1,1)]:
    for threshold in (1,2,4,16):
        low=full=sea=high=unit
        first=Counter()
        for z in grid:
            v=F(z*z,N*N)
            w=x*x*(1-v)
            j=0 if z in (0,N) else z.bit_length()-1
            check("dyadic argument",z in (0,N) or z==2**j)
            weight=w/F(max(1,z)**4)
            marked={(1,0):weight,(1,1):2*j*weight,(1,2):j*j*weight}
            factor={(0,0):v,**marked}
            full=mul(full,factor)
            sea=mul(sea,{(0,0):v,(1,0):w})
            if z<=threshold:
                low=mul(low,factor)
            else:
                low=mul(low,{(0,0):v})
                ratio={ij:a/v for ij,a in marked.items()}
                high=mul(high,{**unit,**ratio})
                first.update(ratio)
        check("factorization",full==mul(low,high))
        check("zero order",min(i for (i,j),a in full.items() if a)==grid.count(0))
        series=Counter(unit)
        power=unit
        for p in range(1,len(grid)+1):
            power=mul(power,first)
            series.update({ij:a/factorial(p) for ij,a in power.items()})
        check("factorial bound",leq(high,series))
        for k in range(len(grid)+1):
            cut=truncate(low,k)
            total=truncate(full,k)
            check("all degree cuts",leq(cut,total) and leq(total,mul(cut,series)))
            check("sea upper",leq(at_log_one(total),sea))
            if k<grid.count(0):
                check("forbidden degree",not any(total.values()))

print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'actual mass': 87, 'mass inclusion': 87, 'crude inclusion': 87, 'first late': 87, 'late decay': 87, 'cutoff range': 435, 'late shift': 435, 'infinite remainder': 435, 'mass monotonicity': 15, 'sea marginal': 15, 'mandatory marks': 97, 'massive log count': 291, 'cutoff exponent': 2, 'squared error': 2, 'endpoint window': 2, 'dyadic argument': 144, 'factorization': 24, 'zero order': 24, 'factorial bound': 24, 'all degree cuts': 168, 'sea upper': 168, 'forbidden degree': 36}
2752 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
