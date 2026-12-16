# Technical review of centered fine positions in the noncommuting holonomy tube

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** Equations (1)–(4) hold for fixed insertion counts, with the same coordinate frame on both sides and integration over the full twelve-dimensional ball. The frame independence concerns the color sum of each reading. The unrestricted complementary gauge integral remains open. I reviewed the screened pair, weighted marks and smooth bands inputs separately.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 2,484 exact checks. My independent diagnostic passed 21,897 exact checks.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_tube_positions_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main also contains the nine preceding proof and checker pairs. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Chord differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Weighted tail | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |
| Smooth bands | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `7122e2608891e98f544bae352d76829e0aac7df8` | `444176e5442d1c08215181e6b4aa5ba1c068db6491d6621c1d8a9f478cc044a3` | `17d5893e86f44ffeec9d8becbf41fea5b9eaacc62345801aaae87238206707b1` |
| Coherent cutoff | `3e86590436618acd37556908fa28975b6b954e76` | `3246741b8eaaa0696786369c2ddc03d6631f8c9a` | `842243f1fa4c4abda6c3ff0f38eed5922ca3af51e4b2f92f6049c222bf00201b` | `bfd82861afc268d5c039236080566ec0da75d2a2820d51fe8479f723f6085fd9` |
| Pressure cutoff | `3660a8e0c3a21ad977ade3e87923eefdb36f486f` | `33bd641c885dbbe35d64dcbc5a69f89f2deeddef` | `174a7228632ce51917e27db74fc7344b3b414ae2d252c0ec32efbfb3833a8815` | `7e508f1fccc9386c84821a4e549a5e67ece83037856b1191ba5d645e9c7fc259` |
| Parent, tube marks | `84d119c56e99b4cd1dd36f763ce656d77cce1364` | `d1510a516ce79f09137753eb6321e50a82b8def4` | `d95e27924a09b319f587d392153c685d812205a19062a30247fe932c6f279b00` | `d699c6be37f47a8dac5a3bc85fed8f5c41fb161708481d3e9b4f5264bca448b3` |
| Subject, tube positions | `ec60e23751276a4344bb03ab59cb9acff65373d9` | `b54a291421f9ea434ee240eaa60abb12c07ddf05` | `907fc455bd2e6a32635f6796c2505b12b956531f4ed335f10a24ff0aaa765647` | `2a8fed01d2c12c366aaf64d262ec08329ca84230e68b440dcb5410274fa9402b` |

Subject commit `ec60e23751276a4344bb03ab59cb9acff65373d9` and tree `b54a291421f9ea434ee240eaa60abb12c07ddf05`. Parent commit `84d119c56e99b4cd1dd36f763ce656d77cce1364` and tree `d1510a516ce79f09137753eb6321e50a82b8def4`. Input main commit `9cb19ba623008afe624e87358c7712ce1859dd82` and tree `5acee41465353654930f6aa594147471e5031390`.

## Pinned inputs

The six direct citations agree with their pinned blobs. The remaining rows give the pointwise mark reduction, the radial and integrated tube estimates, and the underlying normalization and spectral inputs.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_tube_positions_dec16.md` | `ec60e23751276a4344bb03ab59cb9acff65373d9` | `a8f74e55a535320f451027a31822b9b42fe18e2f` | `861521555e097ec7af4b62a4264f9efa278eb0e4936f290a65cde8d9daac4008` |
| `n1/research/overlap_adjoint_20261205/check_overlap_tube_positions_dec16.py` | `ec60e23751276a4344bb03ab59cb9acff65373d9` | `8462ad5bbc866b9b98fdd7ddb7dc9072faaabba6` | `0f607388e12127c516cf9aca16395080aa75d078539546a4c06759fbb0f960cc` |
| `n1/research/overlap_adjoint_20261205/overlap_tube_marks_dec16.md` | `84d119c56e99b4cd1dd36f763ce656d77cce1364` | `f0f9c9e48a9099aee83dfe73be4a3d8619059643` | `e69bf45bc87f548aaa4421e8f7f83630ebc359ae4e8ea14a15bfa85b62cdb51a` |
| `n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `n1/research/overlap_adjoint_20261205/overlap_tree_moments_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `n1/research/overlap_adjoint_20261205/overlap_soft_minors_dec16.md` | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `n1/research/overlap_adjoint_20261205/overlap_smooth_bands_dec16.md` | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `20b7ed7acf19129e967b35f7363a7f9819d4df56` | `69f3808048c39bd8324465b902cc5a7cc0b8a0d664d7c0fcf6997921c50853dd` |
| `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md` | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_marks_dec16.md` | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `n1/research/overlap_adjoint_20261205/noncommuting_radial_source_normalization.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `db7ea5ed4db655072f3827dd3896957c268ddb3a` | `3e4406d650e79d2e262634c05c42dab9537ebb2a5d09e2a5c1c287bbdc180269` |
| `n1/research/overlap_adjoint_20261205/holonomy_tube_terminal_hierarchy.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `6a3cb58a375e9cd3d23817bbbcbd667c1f869676` | `e8391a54393229d6949c3372b9e2941571ff3346ecd0f4152fa56d60a696db04` |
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
git log -1 --format='%H %T %P' 84d119c56e99b4cd1dd36f763ce656d77cce1364
git log -1 --format='%H %T %P' ec60e23751276a4344bb03ab59cb9acff65373d9
git diff --name-status 9cb19ba623008afe624e87358c7712ce1859dd82 ec60e23751276a4344bb03ab59cb9acff65373d9
git diff --name-status 84d119c56e99b4cd1dd36f763ce656d77cce1364 ec60e23751276a4344bb03ab59cb9acff65373d9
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
coherent = "3e86590436618acd37556908fa28975b6b954e76"
pressure = "3660a8e0c3a21ad977ade3e87923eefdb36f486f"
parent = "84d119c56e99b4cd1dd36f763ce656d77cce1364"
subject = "ec60e23751276a4344bb03ab59cb9acff65373d9"
overlap = "n1/research/overlap_adjoint_20261205/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,chord,screened,soft,marks,tail,smooth,coherent,pressure,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,overlap+"overlap_tube_positions_dec16.md"),
                 (subject,overlap+"check_overlap_tube_positions_dec16.py"),
                 (parent,overlap+"overlap_tube_marks_dec16.md"),
                 (base,overlap+"overlap_centered_minors_dec15.md"),
                 (base,overlap+"overlap_tree_moments_dec15.md"),
                 (soft,overlap+"overlap_soft_minors_dec16.md"),
                 (smooth,overlap+"overlap_smooth_bands_dec16.md"),
                 (screened,overlap+"overlap_screened_pair_dec16.md"),
                 (marks,overlap+"overlap_weighted_marks_dec16.md"),
                 (base,overlap+"noncommuting_radial_source_normalization.md"),
                 (base,overlap+"holonomy_tube_terminal_hierarchy.md"),
                 (base,overlap+"free_anchor.md"),
                 (base,overlap+"measure_and_chiral.md"),
                 (base,overlap+"gauge_weight.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. Ordered lines, contacts and color frames, lines 10–60 and 197–215

Keep the massless adjoint half overlap $D$, positive Majorana exponent with original charge $C$, periodic gauge and space, and the antiperiodic temporal seam. For $N=32b$, $b=3^i\ge3$, use $x_b=2/(b+1)$. At fixed sites use the same fine coordinate lines on both sides. The ordered plus and minus lists $I,J$ have respective sizes $k_+,k_-$ and total size $k$. The centered coefficient $B_U$ at links $U$ uses the polarized distinct-line convention of tree moments (1). Repeated identical lines receive zero, while different lines at coincident sites retain the mesh weight.

For a line projection $P_i$ the quadratic $\lambda^T C P_i\lambda/2$ in the original Grassmann field $\lambda$ squares to zero. With scalar source $u$ at a single position and chirality,

$$
 \prod_{i\ {\rm three\ colors}}
      [1+u(\lambda^T C P_i\lambda/2-1)]
 =(1-u)^3\exp\left(\frac{u}{1-u}
        \sum_{i\ {\rm three\ colors}}\lambda^T C P_i\lambda/2\right).
$$

The sum of the three projections is the complete site and chirality projection. A multiplicity of $r$ ordered slots gives $r!$ times the coefficient of $u^r$. This proves the color-sum statement, including coincidences. It does not imply frame independence of an individual absolute difference in (1).

On the gapped inner ball, the centered minor selection rule forces $k_+=k_-=m$ for a nonzero reading. Write $K=D^{-1}-1$ and $K_0=D_0^{-1}-1$ for the interacting and free centered inverses. With the plus-from-minus blocks $T=x_b K_{+-}$, $S=x_b(K_0)_{+-}$ restricted to the lists, set $d(T)=|\det_{\mathbb C}T|^{1/2}$. The complex matrices have size $2m$ and $k=2m$. Thus, with vacuum Pfaffians $p_0(U)$ and $p(1)$,

$$
 x_b^k B_U=p_0(U)d(T)^2,\qquad
 x_b^k B_{\rm f}=p(1)d(S)^2 .
$$

The empty selection gives an exact cancellation for every field.

### 2. Determinant stability, lines 62–108

With all but one quaternionic column fixed, $d$ vanishes identically if those columns are dependent. Otherwise a left quaternionic unitary puts their span in the first $m-1$ rows. The remaining factor of $d$ is the quaternion norm of the last entry of the moving column. This gives both subadditivity and the reverse triangle inequality for changing that column.

Expanding each column into single-entry columns leaves at most $m!$ row permutations. For any such permutation $\pi$ the pairs of slots $(i_{\pi(j)},j)$ form a forest. The minimum product $W$ over trees is at most the product of the corresponding edge weights $w$, since extra edges cost at most one. With $h(T)^2=\int w(i,j)|T(i,j)|^2\,di\,dj$, independent slot measures and identical measures within each list, each matching contributes at most $h(T)^m$ in the weighted product norm. For a telescoping step using $l$ columns of $T$, one of $T-S$ and $m-1-l$ of $S$, this becomes $h(T)^l h(T-S)h(S)^{m-1-l}$. Summing proves both bounds in (2), including $m=1$. There is no restriction to distinct labels in these product integrals. The final determinants vanish on repeated rows or columns.

For the original counting measures use $W=w_N$ and the clipped chord weight $w(t)=t^4(1+\log(1/t))^2$, with $t=1/N$ on the diagonal. Write $H_L$ for the weighted complex Hilbert–Schmidt square of smooth bands §1 with $L(s)=1+s$. For a single quaternion its complex Hilbert–Schmidt square equals twice its squared norm, so $h(T)^2\le H_L(K)$ and likewise for $S,T-S$. In particular

$$
 \sum_{I,J\ {\rm ordered\ lists}}W\,|d(T)^2-d(S)^2|
 \le\|\sqrt W(d(T)-d(S))\|_2
       (\|\sqrt Wd(T)\|_2+\|\sqrt Wd(S)\|_2).
$$

With (3) this gives the stated inner bound after multiplication by $p_0(U)$.

### 3. Gap, seam and Fourier difference, lines 110–169

For the four generators in the marked ball $|H|\le A$ use links $\exp(\mathrm i H_\mu/N)\exp Y_e$ with $\|Y_e\|\le M/N^2$ and one marked zero per direction. On the inner ball $|H|\le\delta$ put $\eta=|H|+1/N$. The free thermal momenta have $|p|\ge\pi/N$. The free singular value bound $c|p|$ and the tube estimate $\|D-D_0\|\le C_M\eta/N$ give a gap at least $c'/N$ for both operators by fixing $\delta$ sufficiently small and then taking $N$ large. This argument requires no gap on the outer part.

Write $A_U=\Gamma D$, $A_0=\Gamma D_0$ using spin chirality $\Gamma$. For the level $j$ site phase $\exp(2\pi\mathrm i\,2^j X_\ell)$ in direction $\ell$, let $\partial$ denote the commutator with this multiplier and $m_j=2^j/N$. The phase ratio on an oriented hop in this direction is $e^{\pm 2\pi\mathrm i m_j}$, even across the seam. The thermal sign is identical in both operators. Each Wilson hop difference costs $C_M\eta/N$ and each commutation adds a factor bounded by $2\pi m_j$.

On the common gapped Wilson contour the resolvent difference is the interacting resolvent times the Wilson difference times the free resolvent. A commutator of a resolvent inserts a commutator of its kernel between two resolvents. The total order is additive and exactly one differentiated or undifferentiated Wilson difference remains. By screened pair (4) and contour integration,

$$
 \|\partial^a(A_U-A_0)\|\le C_M(\eta/N)m_j^a,\qquad 0\le a\le3 .
$$

At band scale $t<1$ and real Fourier variable $u$,

$$
 e^{\mathrm i uA_U/t}-e^{\mathrm i uA_0/t}
 =\frac{\mathrm i u}{t}\int_0^1 e^{\mathrm i(1-s)uA_U/t}
       (A_U-A_0)e^{\mathrm i s uA_0/t}\,ds .
$$

After $a$ commutations the number $p$ of insertions is between one and $a+1$. Their total differentiated order is $a$, so each term costs at most $C_M(\eta/N)m_j^a |u/t|^p$. For the smooth compactly supported functions $f(s)=\phi(s/2)-\phi(s)$ and $g(s)=f(s)/s$ extended by zero at zero, six integrations by parts give finite absolute Fourier moments through four. Consequently for $F=f,g$,

$$
 \|\partial^a(F(A_U/t)-F(A_0/t))\|
 \le C_{\phi,M}\frac{\eta}{Nt}(m_j/t)^a,\qquad 0\le a\le3 .
$$

### 4. Rank and the first scales, lines 171–195

Take $0<c_0<\min(c'/2,1)$ and $t=2^q c_0/N<1$, $q\ge0$. Write $z=Nt$. For either Hermitian argument $A_U,A_0$ the band has the form $t^{-1}g(A/t)\Gamma-f(A/t)$ with $\Gamma$ on the right. By tube marks §2 and $z\ge c_0$, the difference $\Delta B_t$ has rank at most $C(1+4z)^4\le C_{c_0}z^4$. This uses rank subadditivity for the two ranges, without identifying eigenvectors. The third commutator has at most four times this rank, even for coincident phase shifts. Thus

$$
\begin{aligned}
 \|\Delta B_t\|&\le C\eta/(Nt^2),\\
 \|\partial^3\Delta B_t\|&\le C\eta/(Nt^2)\min(1,(m_j/t)^3).
\end{aligned}
$$

For $z\ge1$, smooth bands (4) and its dyadic sum yield

$$
 \sqrt{H_L(\Delta B_t)}
 \le C x_b z^2\,\frac{\eta}{Nt^2}\,\frac{1+\log z}{z^2}
 \le C\eta\frac{1+\log z}{z^2}.
$$

For $c_0\le z<1$, the direct bound $w\le1$ gives instead

$$
 \sqrt{H_L(\Delta B_t)}\le C x_b z^2\,\frac{\eta}{Nt^2}
 \le C\eta\le C\eta/z^2 .
$$

For an individual band the same calculation with operator bound $C/t$ gives $C(1+\log^+z)/z$, where $\log^+z=\max(0,\log z)$. The sub-mesh start is justified directly. Both initial multipliers vanish by $2c_0<c'$, and the terminal multiplier equals one by $\|D\|,\|D_0\|\le1$. The telescope and the two geometrically summable bounds prove (3) and (4) without extending the stated cutoff domain of smooth bands (1).

### 5. Haar comparison and outer kernels, lines 217–233

Keep the original Haar, action and collar measure $d\mu_\beta(H\mid Y)$ at each fixed transverse $Y$, with $\beta/\log N$ in the prescribed compact positive interval. In tube marks §4 the radial parameter is $\lambda=\beta+2\log N/(3\pi^2)$. For Pauli coefficient vectors $\mathbf h_\mu$, the quartic action and common positive factor there are

$$
 S(H)=2\sum_{\substack{\mu<\nu\\{\rm coordinate\ planes}}}
       |\mathbf h_\mu\times\mathbf h_\nu|^2,\qquad
 W(Y)=p(1)e^{-S(0,Y)}N^{-12},
$$

where $S(0,Y)$ denotes the central negative log gauge weight. The determinant exponent follows from $-\operatorname{Tr}_{\rm ad}[K_\mu,K_\nu]^2=32|\mathbf h_\mu\times\mathbf h_\nu|^2$ for the Hermitian adjoint generators $K_\mu$. The four marked Haar charts supply $N^{-12}$ and left translation preserves the unmarked factors.

Write $F_N(1;U)$ for the weighted marked product at unit generating variable. Tube marks (2) and §4 give

$$
\begin{aligned}
 p_0(U)\,d\mu_\beta(H\mid Y)
 &\le F_N(1;U)\,d\mu_\beta(H\mid Y)
 \le C W(Y)e^{-\lambda S(H)}\,d^{12}H,\\
 Z_0(Y)&\ge cW(Y)\lambda^{-3}\log\lambda,\\
 \int_{|H|\le A}|H|e^{-\lambda S(H)}\,d^{12}H&\le C_A\lambda^{-3}.
\end{aligned}
$$

The last two different powers of $\log\lambda$ agree with the integrated tube calculation. For the rescaled squared singular values $x\ge y\ge z$ of the real matrix of Pauli columns, the density after $v=xy$, $w=xz$ is proportional to $x^{-1}(1-v/x^2)(1-w/x^2)(v-w)$ with the common scale $\lambda^{-3}$. The exponential is $e^{-2(v+w+vw/x^2)}$. For $x>2$ the $v,w$ integral is bounded above by $C/x$ and below by $c/x$ on the retained rectangle $1\le v\le2$, $0\le w\le1/2$ through $x\le A^2\sqrt\lambda/3$. The additional $|H|$ is bounded by $\lambda^{-1/4}\sqrt{3x}$, removing the logarithm from the upper estimate.

On $|H|>\delta$, weighted marks (2) before integration bounds the interacting tree sum including $x_b^k$ by $C_k F_N(1;U)$, also at vacuum zeros. The free tree sum in free vacuum units is bounded by (2)–(3) of the subject, so the free contribution there costs at most $C_k p_0(U)$. Use $\mathbf1_{\{|H|>\delta\}}\le |H|/\delta$ and the inner bound $C\eta p_0(U)$. Division by the same $Z_0(Y)$ gives

$$
 C_{A,M,k,\delta}\left(\frac{1}{\log\lambda}+\frac1N\right)
 \le \frac{C'_{A,M,k}}{\log\log N}.
$$

The constants are uniform in $Y$ after fixing $\delta$. This is (1) at the same free and interacting cutoff. The comparison requires the complete marked ball and retains the undivided outer readings.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show ec60e23751276a4344bb03ab59cb9acff65373d9:n1/research/overlap_adjoint_20261205/check_overlap_tube_positions_dec16.py | python3 -I -B -
```

```text
{'forest': 2288, 'base': 44, 'stability squared': 44, 'ordered product': 28, 'norm dyadic': 80}
2484 exact checks passed
```

## Independent exact diagnostic

The quaternionic test uses different positive slot measures on the two lists and a rational rotation of three colors. It checks the one-column root inequality by squaring only when both sides are nonnegative. For nonnegative determinant values $a,b$ with $a+b>0$, $(\sqrt a-\sqrt b)^2\le(a-b)^2/(a+b)$. Dropping positive cross terms on the squared right side of (2) gives a stronger test in these examples. The thermal model uses one signed axis and two opposite spin branches. It tests the differentiated exponential difference coefficient by coefficient through power six. The physical periods are checked separately for phase wrapping and band powers. The last checks concern the quartic factors and the change of variables in the integrated tube. The analytic estimates above supply the uniform bounds.

Run the following block with Python 3 and SymPy.

```python
from collections import Counter
from itertools import combinations, permutations, product
from math import prod, factorial
from sympy import I, Matrix, Rational as Q, eye, diag, zeros, expand
from sympy import kronecker_product as kron

tests=Counter()
def check(label,ok):
    if not ok:
        raise AssertionError(label)
    tests[label]+=1

# Three colors at one site and a fourth line at another site.
q=Matrix([[0,1],[-1,0]])
z=diag(I,-I)
u=[eye(2),q,z,q*z]
check("noncommuting",q*z==-z*q)
def matrix(seed):
    return Matrix(8,8,lambda i,j:
        Q(((i//2+1)*(j//2+seed+1)+3*seed)%9-4,5)
        *u[(i//2+3*(j//2)+(i//2)*(j//2)+seed)%4][i%2,j%2])
T=matrix(2)
S=T+matrix(3)/7
R=kron(Matrix([[3,-4,0,0],[4,3,0,0],[0,0,5,0],[0,0,0,5]])/5,eye(2))
check("color frame",R.T*R==eye(8) and R.det()==1)
Trot=R*T*R.T
def d2(B,P,M):
    def ix(p):
        return [2*i+j for i in p for j in range(2)]
    return expand(B.extract(ix(P),ix(M)).det(method="domain-ge"))
def edge(i,j):
    return Q(1,53) if (i==3)==(j==3) else Q(4,5)
def tree(P,M):
    sites=len({i==3 for i in P+M})
    return Q(1,53)**(len(P+M)-sites)*Q(4,5)**(sites-1)
def weight(P,M):
    return prod(i+1 for i in P)*prod(5-i for i in M)
def h2(B):
    return sum(weight((i,),(j,))*edge(i,j)*d2(B,(i,),(j,))
               for i,j in product(range(4),repeat=2))
ht,hs,hd=map(h2,(T,S,T-S))
check("individual frame",d2(T,[0],[0])!=d2(Trot,[0],[0]))
for B in (T,S,Trot):
    check("repeated row",d2(B,[0,0],[1,2])==0)
    check("repeated column",d2(B,[2,3],[1,1])==0)
for m in range(1,5):
    groups=Counter()
    rotated=Counter()
    size=diff=0
    opts=list(combinations(range(4),m))
    for P,M in product(opts,repeat=2):
        a,b=d2(T,P,M),d2(S,P,M)
        check("paired determinant",a>=0 and b>=0)
        key=(3 in P,3 in M)
        groups[key]+=a
        rotated[key]+=d2(Trot,P,M)
        w=tree(P,M)
        for perm in permutations(M):
            check("completion",w<=prod(edge(i,j) for i,j in zip(P,perm)))
        factor=factorial(m)**2*weight(P,M)*w
        size+=factor*a
        # Upper bound the squared difference of roots by a rational.
        diff+=factor*((a-b)**2/(a+b) if a+b else 0)
        start=S.copy()
        for j in M:
            end=start.copy()
            end[:,2*j:2*j+2]=T[:,2*j:2*j+2]
            delta=start.copy()
            delta[:,2*j:2*j+2]=(T-S)[:,2*j:2*j+2]
            A,B,C=[d2(X,P,M) for X in (start,end,delta)]
            check("column root",A+B<=C or (A+B-C)**2<=4*A*B)
            start=end
    check("grouped contacts",groups==rotated)
    check("ordered norm",size<=factorial(m)**2*ht**m)
    check("norm difference",diff<=factorial(m)**2*hd*
          sum(ht**l*hs**(m-1-l) for l in range(m)))

# One-axis signed thermal half overlaps on the two opposite spin branches.
n=4
G=zeros(2*n)
G[:n,n:]=G[n:,:n]=eye(n)
U=diag(*([1,I,-1,-I]*2))
def clean(X):
    return X.applyfunc(expand)
def spin(q):
    T=zeros(n)
    for i in range(n):
        T[i,(i+1)%n]=q*(-1 if i==n-1 else 1)
    check("signed wrap",clean(T**n+q**n*eye(n))==zeros(n))
    D=(eye(n)-T)/2
    return clean(diag(D,D.H))
r=8*n
phase=(r*r-1+2*r*I)/(r*r+1)
D=spin(phase)
D0=spin(1)
check("thermal inverse",all(abs(t)==1 for t in D0[:n,:n].inv()))
check("small perturbation",expand((phase-1)*(phase-1).conjugate())<Q(1,16*n*n))
for B in [D,D0]:
    check("half overlap",G*B==B.H*G and clean(B+B.H-2*B.H*B)==zeros(2*n))
def ads(B):
    L=[B]
    for _ in range(3):
        L.append(clean(U*L[-1]-L[-1]*U))
    return L
# Difference of exponential Taylor coefficients times the order factorial.
A=G*D
A0=G*D0
M=ads(A-A0)
W=[ads(clean(A**j)) for j in range(7)]
V=[ads(clean(A0**j)) for j in range(7)]
for j in range(1,7):
    for a in range(4):
        total=zeros(2*n)
        for k in range(j):
            for l in range(a+1):
                for p in range(a+1-l):
                    b=a-p-l
                    c=factorial(a)//(factorial(l)*factorial(p)*factorial(b))
                    total+=c*W[k][l]*M[p]*V[j-k-1][b]
        check("Duhamel difference",clean(total-W[j][a]+V[j][a])==zeros(2*n))

# The physical periods use odd thermal frequencies modulo 2N.
for N in [96,288,864]:
    for j in range((N//2).bit_length()):
        h=2**j
        for sign in (-1,1):
            for x in range(N):
                y=(x+sign)%N
                check("seam phase",(h*(y-x-sign))%N==0)
        check("odd shift",all(((r+2*h)%(2*N))%2 for r in range(1,2*N,2)))
    for q in range(17):
        z=Q(2**q,16)
        t=z/N
        if t>=1:
            continue
        x=Q(64,N+32)
        rankroot=z**2
        direct=x*rankroot/t
        difference=direct/(N*t)
        if z<1:
            check("submesh",direct<=64/z and difference<=64/z**2)
        else:
            check("band powers",direct/z**2<=64/z and difference/z**2<=64/z**2)

# The quartic Casimir factors and the integration density.
def K(v):
    a,b,c=v
    return -2*I*Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
for j in range(7):
    H=Matrix([[1,j,0,1],[0,2,j,1],[j,0,3,-2]])
    S=0
    cost=0
    for i,l in combinations(range(4),2):
        v,w=H[:,i],H[:,l]
        S+=2*v.cross(w).dot(v.cross(w))
        cost-=((K(v)*K(w)-K(w)*K(v))**2).trace()
    check("adjoint curvature",cost==16*S)
    gram=H*H.T
    check("Gram cross terms",S==gram.trace()**2-(gram**2).trace())
for x in range(2,9):
    for v,w in [(Q(1),Q(0)),(Q(2),Q(1,2)),(Q(3,2),Q(1,4))]:
        y,z=v/x,w/x
        density=(x-y)*(x-z)*(y-z)/x**2
        check("radial density",density==(1-v/x**2)*(1-w/x**2)*(v-w)/x)
        check("inner rectangle",density>=Q(1,8*x) and x+y+z<=3*x)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'noncommuting': 1, 'color frame': 1, 'individual frame': 1, 'repeated row': 3, 'repeated column': 3, 'paired determinant': 69, 'completion': 208, 'column root': 140, 'grouped contacts': 4, 'ordered norm': 4, 'norm difference': 4, 'signed wrap': 2, 'thermal inverse': 1, 'small perturbation': 1, 'half overlap': 2, 'Duhamel difference': 24, 'seam phase': 21312, 'odd shift': 23, 'submesh': 12, 'band powers': 26, 'adjoint curvature': 7, 'Gram cross terms': 7, 'radial density': 21, 'inner rectangle': 21}
21897 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
