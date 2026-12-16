# Technical review of distinct spectral marks for weighted overlap insertions

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** I found no blocking gap in (1)–(6). I read the mark law on the available set sizes $0\le j\le3V$, with $3V$ the number of quartets. All terminal counts fit this range. The hierarchy is a sufficient condition at fixed terminal resolution. The bounds on its interacting mark integrals remain open. I reviewed the screened pair input separately.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 14,398 exact checks. My independent diagnostic passed 20,786.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_weighted_marks_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main also contains the preceding chord differences, screened pair and soft minors with their checkers. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Chord differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Parent, soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Subject, weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |

Subject commit `785c928dcaafd23dbe55e6ac671ba8231698dba1` and tree `d9a6980b20a184c5a89abf9b8e804eef4540149d`. Parent commit `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` and tree `f31b662c57503dd39269c29085aadae356de7197`. Input main commit `9cb19ba623008afe624e87358c7712ce1859dd82` and tree `5acee41465353654930f6aa594147471e5031390`.

## Pinned inputs

All eight direct source pins match the cited blobs. I also checked the ordered line convention, the lower-dimensional Gram expansion, the original thermal mass polynomial and the hypotheses of the terminal coefficient comparison.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_weighted_marks_dec16.md` | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `987b5b12a2dbaf658d1f35061965bf92008011e0` | `fef70030166dfb07c4d487b2679c1166eb1145fddba0d25f5d7552bfe9a22900` |
| `n1/research/overlap_adjoint_20261205/check_overlap_weighted_marks_dec16.py` | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `bddc1ac777f18200195cdcae08fd5fe5bfd09eb4` | `f90c603641be9c5e6f32c8d0ff7e82ddc6e66a1d608f6d8defb2187de45e4d53` |
| `n1/research/overlap_adjoint_20261205/spectral_mass.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `n1/research/joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md` | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `n1/research/overlap_adjoint_20261205/overlap_tree_moments_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `n1/research/overlap_adjoint_20261205/overlap_soft_minors_dec16.md` | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `c014c05ed04e5cba4fb18c4f936c62149c9d189c` | `a2cf6c75edae312365fbcf53077b93b0e92fec2136e3cb4def6710584b1e9662` |
| `n1/research/overlap_adjoint_20261205/terminal_paired_visibility.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `n1/research/overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `n1/research/overlap_adjoint_20261205/overlap_chord_differences_dec16.md` | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `n1/research/overlap_adjoint_20261205/overlap_chiral_positions_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `n1/research/overlap_adjoint_20261205/physical_source_pfaffian_bound.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10` | `76f1d1fe5943d250276b0ce09885ee8e7152362c38b8a8ff420cd2f17ef722ef` |
| `n1/research/overlap_adjoint_20261205/fixed_resolution_saturation.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` | `9298c208cfa1bd24bdf3b1bea9fea203bf459339a89b32286e4091a617c482e0` |
| `n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `n1/research/overlap_adjoint_20261205/terminal_quadratic_response.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `n1/research/overlap_adjoint_20261205/measure_and_chiral.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `n1/research/overlap_adjoint_20261205/free_anchor.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `n1/research/overlap_adjoint_20261205/nonabelian_center_index.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |

Run from the repository root to reproduce the local object identities and digests.

```sh
git log -1 --format='%H %T %P' 9cb19ba623008afe624e87358c7712ce1859dd82
git log -1 --format='%H %T %P' cfb8126f38f9b5de255e59db5be34639f26ec690
git log -1 --format='%H %T %P' d1819ed1e56eb9059ad748068fba096aa5dbcc7d
git log -1 --format='%H %T %P' 81172d0b2c9c086726552e0c70bc2ec5cf4c4784
git log -1 --format='%H %T %P' 785c928dcaafd23dbe55e6ac671ba8231698dba1
git diff --name-status 9cb19ba623008afe624e87358c7712ce1859dd82 785c928dcaafd23dbe55e6ac671ba8231698dba1
git diff --name-status 81172d0b2c9c086726552e0c70bc2ec5cf4c4784 785c928dcaafd23dbe55e6ac671ba8231698dba1
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "9cb19ba623008afe624e87358c7712ce1859dd82"
chord = "cfb8126f38f9b5de255e59db5be34639f26ec690"
screened = "d1819ed1e56eb9059ad748068fba096aa5dbcc7d"
parent = "81172d0b2c9c086726552e0c70bc2ec5cf4c4784"
subject = "785c928dcaafd23dbe55e6ac671ba8231698dba1"
overlap = "n1/research/overlap_adjoint_20261205/"
wilson = "n1/research/november_majorana_transfer_20261201/"
joint = "n1/research/joint65_20261211/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,chord,screened,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,overlap+"overlap_weighted_marks_dec16.md"),
                 (subject,overlap+"check_overlap_weighted_marks_dec16.py"),
                 (base,overlap+"spectral_mass.md"),
                 (base,joint+"overlap_current_hierarchy_dec12_second.md"),
                 (base,overlap+"overlap_threshold_erasure_dec13.md"),
                 (screened,overlap+"overlap_screened_pair_dec16.md"),
                 (base,overlap+"overlap_tree_moments_dec15.md"),
                 (parent,overlap+"overlap_soft_minors_dec16.md"),
                 (base,overlap+"terminal_paired_visibility.md"),
                 (base,overlap+"terminal_normalization_equivalence.md"),
                 (chord,overlap+"overlap_chord_differences_dec16.md"),
                 (base,overlap+"overlap_centered_minors_dec15.md"),
                 (base,overlap+"overlap_chiral_positions_dec15.md"),
                 (base,overlap+"physical_source_pfaffian_bound.md"),
                 (base,overlap+"fixed_resolution_saturation.md"),
                 (base,overlap+"uv20_exact_blocking.md"),
                 (base,overlap+"terminal_quadratic_response.md"),
                 (base,overlap+"measure_and_chiral.md"),
                 (base,overlap+"free_anchor.md"),
                 (base,overlap+"nonabelian_center_index.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. Mark normalization and kernel selection, lines 10–98

The thermal adjoint half overlap $D$ has $12V$ complex coordinates at $V=N^4$, $N=32b$, $b=3^i\ge3$. Keep the original periodic gauge links, periodic spatial spin, antiperiodic temporal spin, smooth collar $d\mu_\beta$ and $\beta/\log N$ in the stated compact positive interval. The charge $C$ has $\operatorname{Pf}C=(-1)^{3V}=1$ and the exponent is positive. The physical probe mass $u$ gives $D+u(1-D)$.

Every nonreal eigenvalue has even complex multiplicity by the paired antiunitary composed with chirality, and its conjugate has the same multiplicity. Denote by $h_\pm$ the number of quaternionic lines of the corresponding chirality in the full kernel. The untwisted index input gives $2(h_+-h_-)\in4\mathbb Z$. Consequently $h=h_++h_-$ is even and the kernel has $h/2$ quartets. Subtracting the nonreal and zero eigenspaces from $12V$ shows the multiplicity at one is also divisible by four. For squared singular values $v_l$ counted once per quartet, the positive-mass orientation and the spectral mass identity therefore give

$$
\begin{aligned}
\operatorname{Pf}(C[D+u(1-D)])
 &=\prod_{l\ {\rm quartets}}[v_l+u^2(1-v_l)],\\
P_{2j}
 &=\int\sum_{\substack{|S|=j\\{\rm quartet\ sets}}}
 \prod_{l\in S}(1-v_l)\prod_{i\notin S}v_i\,d\mu_\beta .
\end{aligned}
$$

Even temporal extent makes the sine of each free temporal momentum nonzero. Thus all free $v_l$ lie strictly between zero and one. Positivity near identity gives $P_{2j}>0$ for each available degree. Dividing by $P_{2j}$ gives the set law $\pi_j$, with no ordering factor. Taking $x_b=2/(b+1)$ and the weight $\chi$ of (1), the normalized mark $M_j$ is exactly this integral with a factor $x_b^2\chi(N\sqrt{v_l})$ for every selected label, divided by $P_0=Z_0$. In particular $M_0=1$. A set omitting any zero has zero weight. Equal positive numerical values remain distinct labels.

For $k_+$ plus and $k_-$ minus lines, let $k=k_++k_-$. The centered minor has $k_++h_-$ quaternionic rows and $k_-+h_+$ quaternionic columns. Saturating the two kernel blocks requires $k_\pm\ge h_\pm$. The selection rule of centered minors (1) is therefore

$$
k_+-h_+=k_--h_-=m\ge0,\qquad k=h+2m,\qquad
h\ge|k_+-k_-|.
$$

In particular odd $k$ vanishes and $h\le k$ on contributing fields. The reduced factor $p_{\rm red}$ counts four square roots of $\sqrt{v_l}$ per positive quartet, giving $\prod_{v_l>0}v_l$ including positive modes at one.

### 2. One squared singular value per positive quartet, lines 100–138

Let $E_\pm$ include the two kernel spaces and $E=(E_+,E_-)$. The centered inverse on the complement is $K=D^+-(1-EE^*)$, with $D^+$ zero on the kernel. Write $K_{+-}=A+L$ with $A$ the plus-from-minus block of the common mass probe $A_{\rm aux}(1/N)$ in screened pair (2). Both blocks annihilate the minus kernel and have image perpendicular to the plus kernel.

On a squared singular space of value $0<v<1$, $K$ is skew-adjoint and reverses chirality. Both chiral products of its off-diagonal block with the adjoint equal $(1-v)/v$ times the identity on the appropriate space. So the two spaces have equal dimension, and the block divided by $\sqrt{(1-v)/v}$ is a paired unitary. If the full complex space has dimension $4d$, each half has $2d$ complex slots and $d$ quaternionic lines. The residual block thus has exactly $d$ squared singular values there, counted with quaternionic multiplicity. At one the block vanishes.

With $e_m(v)=m^2(1-v)/(v+m^2(1-v))$ for a probe mass $m$ in the following formula, screened pair (2)–(3) give

$$
x_b^2s_l=x_b^2\frac{1-v_l}{v_l}
       [e_{1/(2N)}(v_l)e_{1/N}(v_l)]^2
 \le x_b^2\frac{1-v_l}{v_l}\chi(N\sqrt{v_l})=a_l
$$

on each such line. The index $m$ in the insertion count remains $k_\pm-h_\pm$.

For a plus line $i$ and minus line $j$ at sites $X,Y$, $w(t_{ij})$ is the clipped chord weight including mesh contacts. A squared quaternion norm equals half the complex Hilbert–Schmidt square. The opposite block is the negative adjoint. By symmetry of the weight, the sum $H$ in soft minors (3) is exactly one quarter of the weighted full squared norm in screened pair (7), with $x_b^2$ included. Each zero costs at most one in its majorant. At $v_l>1/4$ the total costs at most $192(1+\log N)^2/N^2$ before the common constant. For $0<v_l\le1/4$ set $z=N\sqrt{v_l}$. Since $Nx_b\ge48$,

$$
a_l\ge1728\,z^{-2}\chi(z).
$$

This controls one at $z\le1$ and $z^{-6}(1+\log z)^2$ at $z>1$. Both are also at most one. These two bounds together yield the truncation $\min(1,a_l)$ in (3), which is needed when a smooth factor revisits a marked label.

### 3. Powers and exclusion, lines 140–169

I checked the input from soft minors (1)–(3) before applying (4). The paired Gram matrix for a real parameter $u\ge0$ in the augmented minor argument is

$$
\begin{aligned}
Y&=\begin{pmatrix} L&\sqrt u\,E_+\\-\sqrt u\, E_-^*&0\end{pmatrix},\\
Y^*Y&=\operatorname{diag}(L^*L+uE_-E_-^*,u1_{h_+}),\\
\sqrt{\det_{\mathbb C}(1+zY^*Y)}
 &= (1+zu)^h\prod_{l\ {\rm quaternionic\ singular\ labels}}(1+zs_l)
 \qquad (z\ge0).
\end{aligned}
$$

In the Gram expansion, each selected lower row and right column carries one factor of $u$, since each has two complex slots. The coefficient of $u^h z^{h+m}$ takes all of them and gives $e_m((s_l)_l)$, the elementary symmetric sum of degree $m$. This keeps distinct labels even for coincident values. It works for rectangular $Y$ and includes $e_0=1$.

Expansion by partial matchings of size $p$ removes $p$ pairs of one line each from opposite chiralities. Their chord edges form a forest, which extends to a tree by additional edges of weight at most one. Thus the minimum tree product $w_N$ is at most the product on those $p$ edges. For fixed unmatched sets, each admissible matching occurs $p!$ times in the ordered lists used to bound its weight by $H^p/p!$. The other lines retain one augmented minor, giving the elementary symmetric sum of degree $m-p$. All powers match,

$$
x_b^h\,x_b^{2p}\,x_b^{2(m-p)}=x_b^{h+2m}=x_b^k .
$$

In particular the singular block is never estimated by a power allowing repeated poles. The matching count and the prefactor $k_+!k_-!$ for passage from line sets to ordered lists depend only on $k$.

For (4) fix the initial set of $m-p$ distinct positive labels in $e_{m-p}((x_b^2s_l)_l)$. Replace each of its factors by $a_l$. In the expansion of the $p$ copies of (3), all copies of $\min(1,a_l)$ on an initial label cost at most one. For a new label use the bound $a_l$ on its first occurrence and one on all later occurrences. For a final set of size $j$ there are at most

$$
\binom{j}{m-p}(j+2)^p\le2^j(j+2)^p,\qquad m-p\le j\le m
$$

assignments, including the scalar $\delta_N=(1+\log N)^2/N^2$ and the kernel term $h/2$. These two factors are bounded by one and $k/2$, respectively. If $j=h=0$, only $p=m$ and all scalar choices survive, giving $\delta_N^m$. If $j=0$ and $h>0$, the term $e_0(a)=1$ is allowed by $j+h/2>0$. This covers pure kernel saturation and $p=m=0$.

### 4. Returning to the original mass coefficients, lines 171–193

For a positive label set $I$ of size $j$, append all zero labels to obtain $S$. Then $|S|=j+h/2$ and $\chi(0)=1$. Directly,

$$
\begin{aligned}
x_b^h p_{\rm red}\prod_{l\in I}a_l
 &= x_b^{h+2j}
 \prod_{l\in I}[(1-v_l)\chi(N\sqrt{v_l})]
 \prod_{\substack{i\notin I,\ v_i>0\\{\rm quartets}}}v_i\\
 &= x_b^{2|S|}
 \prod_{l\in S}[(1-v_l)\chi(N\sqrt{v_l})]
 \prod_{i\notin S}v_i.
\end{aligned}
$$

There is exactly one forced part for each field. No fieldwise vacuum denominator appears. At fixed $h_\pm,p,j$ positivity bounds the normalized integral by $M_{j+h/2}$. The number of admissible count triples and the possible kernel splits depend only on $k$. The positive mark counts satisfy

$$
\max(1,|k_+-k_-|/2)\le j+h/2\le m+h/2=k/2.
$$

The exceptional scalar term requires $h=0$, whence $k_+=k_-=m$ and $p_{\rm red}=p_0$ is the vacuum density. Its integral in $Z_0$ units costs at most $\delta_N^{k/2}$. This proves (2). At any finite cutoff the ordered measure uses distinct lines, so $k>6V$ gives zero if considered, and only existing mark counts are used.

### 5. Terminal hierarchy and short chords, lines 195–234

There are $r=12\cdot32^4$ terminal complex coordinates and $r/2$ paired lines. The real transported average $Q_b$ acts trivially on spin and is coisometric. With $c_b=(1-b^{-1})/2$,

$$
\frac{x_b}{1-x_b}=\frac1{bc_b},\qquad
\frac{c_b}{1-x_b}=\frac{1+b^{-1}}2 .
$$

This gives the physical density $T_b=c_b^{r/2}\operatorname{Pf}(C[D+(bc_b)^{-1}Q_b^*Q_b])$. The expansion in terminal line subsets has common factor $[(1+b^{-1})/2]^{r/2}\le1$ and **no** ordered factorial. Each nonempty subset of $k$ lines gives after normalization the square of the left side of tree moments (2). By Cauchy–Schwarz its value is at most $\lambda_N(1/w_N)\mu_N(w_N)$, with $\lambda_N$ the product of uniform probabilities on the prescribed terminal cells. The first factor is bounded by tree moments (5). The empty contribution is at most one. Since $k\le r/2$, the largest order of marks is $r/4=3\cdot32^4\le3V$. Summing the fixed finite family proves (6).

For an ordered terminal coordinate subset $J$, the pinned terminal estimate first expands the finite noise of covariance $-c_b C^{-1}$. A noise subset of size $s$ costs at most $c_b^{s/2}$ by the Pfaffian norm. The remaining coisometric rows have scale $b^{-1/2}$ and cost $c_b^{(|J|-s)/2}$ in the finite-rank comparison at strength $(bc_b)^{-1}$. Hence the undivided coefficient $I_J$ satisfies

$$
 |I_J|\le 2^{|J|}c_b^{(|J|-r)/2}T_b
 \le 2^r3^{r/2}T_b.
$$

This holds also at vacuum zeros. Any spectator of modulus at most one preserves the integrated bound. Extensions to rows of bounded norm use finite exterior minors with constants depending on the row bounds.

For $k\ge2$ restrict the square-root comparison to shortest chord at most $\rho$, $0<\rho<1/2$. In a minimizing tree one may include a shortest edge by cycle exchange. Conditional on either endpoint, the radius-$u$ probability is bounded by $Cu^4$. The reciprocal edge weight thus costs at most $C/(1+j\log 2)^2$ in dyadic shell $2^{-j-1}<t\le2^{-j}$. Integrate tree leaves and sum the short-edge tail, giving $C_k/(1+\log(1/\rho))$. Under uniform bounds on the stated $M_j$, Cauchy–Schwarz gives $C_r/\sqrt{1+\log(1/\rho)}$ for this part of the positive upper bound. This is conditional on the mark bounds and does not split the physical Pfaffian into spatial probabilities.

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show 785c928dcaafd23dbe55e6ac671ba8231698dba1:n1/research/overlap_adjoint_20261205/check_overlap_weighted_marks_dec16.py | python3 -I -B -
```

```text
{'slot bound': 126, 'multiplicity': 543, 'all slots': 56, 'unselected zero': 2561, 'integrand': 1512, 'selected pole': 5503, 'distinct products': 4026, 'vacuum': 1, 'even': 35, 'integrated': 35}
14398 exact checks passed
```

## Independent exact diagnostic

The first calculation uses 16-coordinate paired matrices with noncommuting quaternionic rotations, all 13 kernel count pairs of even total, and degenerate positive quartets. It extracts every centered subset reading from complementary Pfaffians. It tests selection, the unordered minor sum, the matching inequality with rational edge weights in $(0,1]$, ordered multiplicities and the physical prefactors for terminal projections. These finite matrices test the algebra. The physical chord comparison and terminal rank are handled analytically above.

The next calculation propagates coefficients indexed by the actual set of labels already used. It checks the bound on each coefficient before summation. The last calculation uses physical $x_b$ with values at zero, one and positive $N\sqrt{v_l}\le1$, where no logarithm is needed. Unit labels have zero marked weight. Both the generating polynomial and individual coefficients are tested.

Run the following block with Python 3 and SymPy.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations, product, permutations
from math import comb, factorial, prod
from fractions import Fraction as F
from sympy import Matrix, Rational as Q, I, diag, eye, zeros, expand
from sympy import kronecker_product as kron

tests=Counter()
def check(label,ok):
    if not ok:
        raise AssertionError(label)
    tests[label]+=1

def elementary(values,k):
    out=[1]+[0]*k
    for a in values:
        for j in range(k,0,-1):
            out[j]+=a*out[j-1]
    return out[k]

def pfaffians(A):
    @lru_cache(None)
    def pf(ids):
        if not ids:
            return 1
        return expand(sum((-1)**(j+1)*A[ids[0],ids[j]]*pf(ids[1:j]+ids[j+1:])
                           for j in range(1,len(ids)) if A[ids[0],ids[j]]!=0))
    return lambda mask:pf(tuple(i for i in range(A.rows) if not mask&(1<<(i//2))))

# Quaternionic rotations in a finite paired matrix with four lines per chirality.
q=Matrix([[0,1],[-1,0]])
z=diag(I,-I)
check("noncommuting",q*z==-z*q)
W=kron(Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2,eye(2))
U=W*diag(eye(2),q,z,q*z)
V=W*diag(z,eye(2),q*z,q)
R=diag(U,V)
E=eye(16)
G=diag(eye(8),-eye(8))
C=-kron(eye(8),q)*G
check("paired",R.H*R==E and R.T*C*R==C and pfaffians(C)(0)==1)
def clean(A):
    return A.applyfunc(expand)
def edge(i,j):
    return Q(1,256) if i%4//2==j%4//2 else Q(2,3)
def tree(mask):
    unseen={i for i in range(8) if mask>>i&1}
    if not unseen:
        return 1
    seen={unseen.pop()}
    w=1
    while unseen:
        a,j=min((edge(i,j),j) for i in seen for j in unseen)
        unseen.remove(j)
        seen.add(j)
        w*=a
    return w

for hp,hm in product(range(5),repeat=2):
    if (hp+hm)%2:
        continue
    h=hp+hm
    ts=(96,96,127,4096)[:4-max(hp,hm)]
    D=eye(8)
    Y=zeros(4)
    S=zeros(4)
    for j in list(range(hp))+list(range(4,4+hm)):
        D[j,j]=0
    v=[0]*(h//2)+[1]*(abs(hp-hm)//2)
    for l,t in enumerate(ts):
        i,j=hp+l,hm+l
        a=Q(1,1+t*t)
        v.append(a)
        D[i,i]=D[j+4,j+4]=a
        D[i,j+4],D[j+4,i]=-a*t,a*t
        Y[i,j]=t
        S[i,j]=t*Q(t*t,96**2+t*t)*Q(t*t,192**2+t*t)
    D=clean(R*kron(D,eye(2))*R.H)
    K=clean(U*kron(Y,eye(2))*V.H)
    L=clean(U*kron(S,eye(2))*V.H)
    A=K-L
    check("circle",clean(D.H*D)==(D.H+D)/2 and (C*D).T==-C*D)
    check("kernel",D.rank()==16-2*h and U[:,:2*hp].H*L==zeros(2*hp,8)
          and L*V[:,:2*hm]==zeros(8,2*hm))
    red=prod(a for a in v if a)
    sv=[a*a for a in S if a]
    for u in (Q(1,7),1,2):
        check("quaternion count",clean(eye(8)+u*L.H*L).det()==prod(1+u*a for a in sv)**2)
    # Complementary Pfaffians, then subset inversion of the contacts.
    pf=pfaffians(C*D)
    B=[(-1)**((mask&15).bit_count())*pf(mask) for mask in range(256)]
    for i in range(8):
        for mask in range(256):
            if mask>>i&1:
                B[mask]-=B[mask^(1<<i)]
    raw=Counter()
    weighted=Counter()
    for mask,y in enumerate(B):
        p,n=(mask&15).bit_count(),(mask>>4).bit_count()
        check("positive",y>=0)
        if p-hp!=n-hm or p<hp:
            check("selection",y==0)
        raw[p,n]+=y
        weighted[p,n]+=tree(mask)*y
    x=Q(1,2)
    H=x**2*sum(edge(i,j+4)*expand(sum(a*a.conjugate() for a in
                A[2*i:2*i+2,2*j:2*j+2]))/2 for i,j in product(range(4),repeat=2))
    for m in range(len(ts)+1):
        p,n=hp+m,hm+m
        check("mass coefficient",raw[p,n]==red*elementary([t*t for t in ts],m))
        count=sum(comb(p,l)*comb(n,l)*factorial(l) for l in range(m+1))
        upper=red*x**h*count*sum(H**l*elementary([x*x*a for a in sv],m-l)/factorial(l)
                                       for l in range(m+1))
        check("tree matching",x**(p+n)*weighted[p,n]<=upper)
        lists=sum(B[sum(1<<i for i in I+J)] for I in permutations(range(4),p)
                  for J in permutations(range(4,8),n))
        check("ordered",lists==factorial(p)*factorial(n)*raw[p,n])
    for b in (3,9):
        x,c=Q(2,b+1),Q(b-1,2*b)
        for mask in (0,17,51,255):
            n=mask.bit_count()
            P=diag(*(int(mask>>(i//2)&1) for i in range(16)))
            top=c**n*pfaffians(C*(D+P/(b*c)))(0)
            centered=sum(x**k.bit_count()*B[k] for k in range(256) if not k&(255^mask))
            check("terminal",top==Q(b+1,2*b)**n*centered)

# Track the set of distinct labels through successive multiplications.
for weights in [(F(0),F(1,289),F(7,6),F(7,6),F(10**8)),
                (F(1,293),)*5, (F(10**9),)*5, ()]:
    n=len(weights)
    delta=F(7,1000)
    for g,m in product(range(4),range(6)):
        if not (g+m):
            continue
        for p in range(m+1):
            r=m-p
            d={sum(1<<i for i in seed):prod(weights[i] for i in seed)
               for seed in combinations(range(n),r)}
            for _ in range(p):
                new=Counter()
                for mask,val in d.items():
                    new[mask]+=val*(delta+g)
                    for i,a in enumerate(weights):
                        new[mask|(1<<i)]+=val*min(a,1)
                d=new
            H=delta+g+sum(min(1,a) for a in weights)
            check("powers",sum(d.values())==H**p*elementary(weights,r))
            for mask,val in d.items():
                j=mask.bit_count()
                check("range",m-p<=j<=m and g+j<=g+m)
                distinct=prod(a for i,a in enumerate(weights) if mask>>i&1)
                if j+g==0:
                    check("vacuum only",p==m and val==delta**m)
                else:
                    check("one copy",val<=comb(j,r)*(j+1+g)**p*distinct)
# Mark generating polynomials, evaluated at nontrivial strengths.
for b in (3,9,27):
    N=32*b
    x=F(2,b+1)
    # All nonunit labels have z<=1. Unit labels have 1-v=0.
    for values in product((F(0),F(1,N*N),F(1,N**6),F(1)),repeat=4):
        g=values.count(0)
        red=prod(v for v in values if v)
        a=[x*x*(1-v)/v for v in values if v]
        for y in (F(1,9),F(2)):
            lhs=prod(v+y*x*x*(1-v) for v in values)
            rhs=(x*x*y)**g*red*sum(elementary(a,j)*y**j for j in range(5-g))
            check("forced marks",lhs==rhs)
        for j in range(5):
            Qj=sum(prod(x*x*(1-v) if i in J else v for i,v in enumerate(values))
                   for J in combinations(range(4),j))
            check("coefficient",Qj==(0 if j<g else x**(2*g)*red*elementary(a,j-g)))

print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'noncommuting': 1, 'paired': 1, 'circle': 13, 'kernel': 13, 'quaternion count': 39, 'positive': 3328, 'selection': 3004, 'mass coefficient': 29, 'tree matching': 29, 'ordered': 29, 'terminal': 104, 'powers': 332, 'range': 4244, 'one copy': 4224, 'vacuum only': 20, 'forced marks': 1536, 'coefficient': 3840}
20786 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
