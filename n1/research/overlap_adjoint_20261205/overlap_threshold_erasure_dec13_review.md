# Independent technical review of threshold erasure

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** I get the claimed error $Ckq^2$ in the logarithm for the whole range and in total variation when small. The initial coefficient law controls exceptional fields. The good-field lower bound gives positive success, with no order-one lower bound inferred at $j=0$. I wrote the prior geometric transport note and reviewed several operator inputs, including the fourth moment and smooth comparison. I checked the changed exponent and conditional erasure argument independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `9072d600858eab7bf25455c6620f4b2095d3eb3e` | `b1c452d3cecd8e11bb491cab01e3ee5606d52f4f` |
| Threshold erasure | `083a362f8c4f933036ea6ee19d6d660ff4b95c06` | `bad30a7cad956ef424632283a5371d619af65fd0` |

Only the first two files were added. The nine direct references and eight supporting sources agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `check_overlap_threshold_erasure_dec13.py` | `52385fbafa8eb30f5c9dd1f66147a0017ef3d7b0` | `7f5160480fbd37e4f6aefde73d80830a92fa3532bf8554b9f68533e12233219f` |
| `overlap_high_erasure_dec13.md` | `fbafc722157f96245a0c4b78a89f1f9b0b1594cf` | `36c2496e12eb48b47e19ab065ae3c803758907ff2e6939564bf04558ea6cab6f` |
| `overlap_unmarked_odds_dec13.md` | `b8bc54c582d47eb0aaa1e38544acca7911e98eb0` | `18fee66706d6f41035547dea11660627aec15fcca600efa2ac1f2d0dcf98b9a1` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_sharp_response_dec13.md` | `5f8fbb642d15e22981fd77cfee0aa7e124c78140` | `31afd0f6e7e02d688f18c748565907c2f3744348df8d8eb23d8df6dc98b0b21d` |
| `overlap_adjacent_counts_dec13.md` | `c325d380806401cabe2d798b04bd8e2afb7a19ce` | `8bd9e166d6794935870818aed07da722c3e212d35738e6cf50387470514a0bd8` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_smooth_comparison_dec13.md` | `9b8bbe1a05da673b9970fdedb3d1eff6c04439f8` | `a144e9be16eec408c8587d9559de8202f85f98d59f65608dfb803acf55a40439` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../november_majorana_transfer_20261201/wilson_iterated_transport_dec13.md` | `39a4a226476f115a47c27bcb87b40091df1b7578` | `46290ea66a9c1761d339e7b81055d0da873739583c43f50fe21b9609bbec81b2` |
| `../november_majorana_transfer_20261201/wilson_wide_rectangles_dec13.md` | `2dfba55654652d65de6c681298b380dbd0a97a09` | `85db4c705a7e279a3b4df8f03f703721726bde4991a4990efcd4baf3a226eeac` |

## Changed event and fourth moment

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, the original smooth collar and positive Majorana exponent, periodic links and spatial spin with antiperiodic time. Write $s=\beta^{-221/220}$ for the pressure error per site, $\sigma=1/[\beta(\log\beta)^2]$, $u_0^2=(\log\beta)/\beta$ and $q^2=(\log\beta)^2/\beta$. Then

$$
\frac{s}{\sigma}=\frac{(\log\beta)^2}{\beta^{1/220}}\to0,\qquad
\frac{N^3(1+\log\beta)}{V\sigma}
=\frac{\beta(\log\beta)^2(1+\log\beta)}N\to0.
$$

I went back to wide rectangles §4 before the final Markov step. The product expansion, at most $2dl$ colors and cut retention at least $1/2$ give a logarithmic moment bound $C N^3(1+\log\beta)+C V e^{-c A}/(dl)$ for a fixed positive constant times the sum of $X_{d,l}\mathbf1_{X_{d,l}\ge A}$ divided by $dl$. Here $X_{d,l}=\beta|1-U_{d\times l}|^2/(dl)$ for the fundamental rectangle, with threshold $A\ge0$. Iterated transport §3 and geometric transport §1 justify this range. With the shorter side first and both sides at most $2H\le2\sqrt\beta/\log\beta$, the clipping exponent is at least $(\log\beta)^2/4$, and the linear tilt multiplier is bounded by $4/\sqrt{\log\beta}$. Neither estimate uses $\sigma$.

The allowance $8V\sigma$ and union over orientations, lengths and integer thresholds through $4\beta$ leave pure failure at most $e^{-7V\sigma}$. In each real sea or original coefficient law, Cauchy–Schwarz and coefficient laws (2)–(3) give at most $\exp[-7V\sigma/2+CVs]$. The terminal estimate of local spectral law §5 costs a further factor $Z_{x_b}/Z_0$ for $x_b=2/(b+1)$, $b=N/32$, whose logarithm is at most $CV(x_b^2+x_b/\beta+s)$. These estimates give the stated $e^{-V\sigma}$ under each law, on a common event. A joint mark law has the same gauge marginal as the corresponding coefficient law.

For $1\le d,l\le H$, write $a=dl/\beta$, $Y=|1-U_{d\times l}|^2$ and $\langle\cdot\rangle$ for site mean. Dividing the log moment bound plus allowance by its coefficient gives

$$
 \langle Y\mathbf1_{Y\ge t}\rangle\le C\left[a e^{-ct/a}+\frac{a^2}{(\log\beta)^2}\right].
$$

Integration over $0\le t\le4$ gives $\langle Y^2\rangle\le C a^2$. This is the input for binary averages (3). Tiling, the subsequent row bounds and the color resolution use it unchanged. For $T=C_0a\log\beta$ with $cC_0\ge3$,

$$
\begin{aligned}
\langle Y^2\mathbf1_{Y\ge T}\rangle
 &\le4C\left[a\beta^{-3}+\frac{a^2}{(\log\beta)^2}\right]
 \le C'\frac{a^2}{(\log\beta)^2},\\
\langle Y^4\mathbf1_{Y<T}\rangle
 &\le3\int_0^T t^2\langle Y\mathbf1_{Y\ge t}\rangle\,dt
 \le C'[a^4+a^5\log\beta]\le C''a^4.
\end{aligned}
$$

The endpoints used are $1/\beta\le a\le1/(\log\beta)^2$. For the row norm of resolution fourth (2) replace the coefficient on the squared fourth norm by $\log\beta$. Its square cancels the first denominator for a chord bounded by $C\sqrt Y$. The squared-norm inequality (6) is stable under this choice because each component inequality is multiplied by its own fixed positive coefficient before adding. Thus (7) gives an exceptional piece of fourth norm at most $C u_0/\sqrt{\log\beta}$ at every level. In §5 its squared cost summed through $J\le C\log\beta$ is at most $C J u_0^2/\log\beta$. The bounded and eighth-moment pieces have unchanged estimates. This recovers (1) there on the new event.

The only spectral count needed follows from all ranks (1) and $AK=F+L$ at zero operator mass. The full rank $k$ through singular value $t$ satisfies $\sqrt k\le C(t+u_0)(kV)^{1/4}$, hence $k\le CV(t^4+u_0^4)$. This includes every zero. Momentum trace (2) needs the color result and the fixed collar gap. Smooth comparison then uses precisely these per-momentum and all-rank estimates for the scalar trace. For $m\ge u_0$, the first power in sharp response §2 has $D_t=C/t^2$ starting at $m$, giving $C u_0^2\log(2/m)$. For $m<u_0$, changing the probe from $u_0$ to $m$ costs $C u_0^4/m^2$ through $u_0$ and $C u_0^2$ per doubled band above it. The same applies at free links. This yields (2) with $R_1$ divided by $4V$, equivalently one term per quartet divided by $V$. No old kinetic potential tail is needed.

## Odds, conditioning and positivity

Let $v_i$ denote the squared singular value once per quartet. For $\beta^{-1/2}\le h\le u_0$ use $w_i=(1-v_i)/v_i$ at $v_i>h^2$ and zero elsewhere. Thus $0\le w_i\le\beta$. Between $h$ and $u_0$ in singular value, the count gives per volume

$$
\frac{C u_0^4}{h^2}\le C q^2,\qquad
\frac{C u_0^4}{h^4}\le C(\log\beta)^2
$$

for the first and second moments. Above $u_0$, the second moment costs a constant per doubled band, hence at most $C\log\beta$. In comparing the first moment to $R_1(u_0^2)$, the contribution of the latter through $u_0$ is at most $C u_0^2$ and each high weight above $u_0$ loses at most $u_0^2 w_i^2$. For the free weights the count through $t$ is at most $CVt^4$. Downward summation gives total free weight through $u_0$ at most $CVu_0^2$. The same split at $m$ bounds the change from $\alpha_N=c_N(0)$ to the free response $c_N(m)$ by $C m^2\log(2/m)$. Together with (2) this proves (3).

At fixed links prescribe the entire low marked set, of size $f$, with all zeros included. Every unmarked low slot has $v_i>0$ and every marked low slot has $1-v_i>0$. The conditional high law at total count $l$ therefore has weights given by products of $r=l-f$ high odds normalized by their elementary symmetric sum $e_r$ whenever positive. A unit value is never marked. The free match $j_{\rm f}(m_l)=l$ has $c_N(m_l)=l/(Vm_l^2)$ for $l>0$, bounded above and away from zero by the free count and a positive density in the interior.

For $0<l\le V u_0^2$ put $t=(l/V)^{1/4}$. Removing any $l$ labels costs at most $CV t^2+l/t^2$ from the weight above $u_0$, with the first cost zero if $t\le u_0$. Thus at least $cV$ remains there by (3). The same is true with no removals, so successive extension gives $e_r,e_{r+1}>0$. For a fixed label above $u_0$ of positive weight, moving its mark to every available label above $u_0$ gives outgoing weight at least $cV/w_i$ times the old weight. Each resulting set has at most $r$ preimages. The inclusion probability is at most $Crw_i/V$. The expected loss per volume above $u_0$ is then at most $C(l/V)\log\beta\le Cq^2$. Use the entire first moment between $h$ and $u_0$ for the rest. The mean remaining weight per volume is exactly $(r+1)e_{r+1}/(V e_r)$ by counting extensions. For the full free list the same swaps use $l$ marks and the low loss is bounded by the whole free weight through $u_0$. As $m_l^2\le C u_0^2$ these give both estimates of (4), including $l=0$.

For $l>V u_0^2$, use the Bernoulli probabilities $m^2(1-v_i)/(v_i+m^2(1-v_i))$ at $m=m_l e^{\tau/2}$ with $|\tau|\le1/2$. Multiplying (2) by $Vm^2$ and deleting all low labels gives the error in the high mean from the full free mean at most $C(l q^2+V u_0^4)$. Also $f\le C V u_0^4\le C l u_0^2$. The derivative of the free mean in $\tau$ is the sum of the individual variances, hence between $cl$ and $Cl$ by the free interior density and mean. Uniformly here,

$$
 l q^4> V(\log\beta)^5/\beta^3\to\infty,\qquad
 \left|\frac{r+1}{l}-1\right|\le \frac1l+C u_0^2\le C' u_0^2 .
$$

Consequently the means at $\tau=\pm C_0 q^2$ bracket $r\pm20\sqrt r$ and lie in $[r/2,2r]$ for sufficiently large fixed $C_0$ and then large $N$. Both have the same consecutive support so $e_r,e_{r+1}$ are positive. Their variances are at most $2r$. An integer interval of radius $4\sqrt r$ about either mean carries at least $7/8$ of the law. Translate this interval toward $r$ by its number of integers. It remains strictly on the original side of $r$ and is disjoint. By log concavity, a nonincreasing adjacent pair at $r,r+1$ at the upper tilt or a nondecreasing pair at the lower tilt would put at least $7/8$ on the copy too. Hence

$$
 e^{-C_0 q^2}\le m_l^2 e_{r+1}/e_r\le e^{C_0 q^2}.
$$

Multiplying by $c_N(m_l)(r+1)/l$ gives the first ratio of (4). The free list uses $r=l$ and zero mean error. The tilt argument is fieldwise, even for the last extension. It does not require any coefficient comparison beyond the stated range.

## Success subprobability and the large-batch cost

Use the integrated coefficient $P_{2j}$, free coefficient $p_{2j,\rm f}$ and joint law $\pi_j$ of §1. At each proposed remaining set $S$ sum over disjoint sets of $k$ erased marks. The undivided identity $(1-v_i)\mathbf1_{v_i>h^2}=v_i w_i$ holds even at $v_i=0$. Therefore

$$
 X_k\,d\pi_j=
 \frac{P_{2j+2k}\,p_{2j,\rm f}}{P_{2j}\,p_{2j+2k,\rm f}}\,
 b_{j,k}\,d\rho_{j,k},\qquad
 X_k=\frac{p_{2j,\rm f}}{p_{2j+2k,\rm f}}
 \frac{e_k(w_{S^c})}{\binom{j+k}k}.
$$

Initially $b_{j,k}\,d\rho_{j,k}$ denotes the success subprobability. At fixed good links and low set, each high set of size $r+k$, now $r=j-f$, has $\binom{r+k}k$ choices of the erased subset. Consequently

$$
\mathbb E_{\pi_j}(X_k\mid U,S\text{ on low labels})
 =\prod_{\substack{0\le a<k\\\mathrm{extensions}}}
 \left[\frac{(r+a+1)e_{r+a+1}}{V e_{r+a}}\,
 \frac{V p_{2j+2a,\rm f}}{(j+a+1)p_{2j+2a+2,\rm f}}\right]
 \in [e^{-C k q^2},e^{C k q^2}]
$$

by (4) at every extension and the positive lower bound for $c_N$. This comparison fixes the very same low set throughout.

By coefficient laws (1) and the integer-mean free estimate, the probabilities of count $l$ at $m_l$ lie in $[e^{-CVs},1]$ and $[1/(36V^2),1]$ respectively, both one at zero. Their quotient cancels the common mass power. As $\log V=o(Vs)$, coefficient laws (3) yields

$$
 \left|\log\frac{P_{2l}}{Z_{\rm g} p_{2l,\rm f}}
              -\frac{V a(m_l)}{\beta}\right|\le CVs
$$

with pure partition $Z_{\rm g}$ and Lipschitz correction $a$. The derivative of $j_{\rm f}$ in squared mass is at least $cV$ by the free interior density, so $|m_{j+k}-m_j|\le C\sqrt{k/V}$. Subtraction gives high erasure (5) independent of the threshold. For the exceptional gauge set the right side of the density identity is dominated by its prefactor times the original probability at $j+k$. Thus

$$
\mathbb E_{\pi_j}\big[X_k\mathbf1_{\rm bad}\big]
 \le \exp[-V\sigma+CVs+C\sqrt{kV}/\beta]
 \le \exp[-V\sigma/2+C'kq^2].
$$

Indeed $C\sqrt{kV}/\beta\le V\sigma/4+C^2 k/(\beta^2\sigma)$ and $1/(\beta^2\sigma)=q^2$. This last upper bound may exceed one for large batches. The total integral nevertheless lies between $(1-e^{-V\sigma})e^{-Ckq^2}$ and $(1+e^{-V\sigma/2})e^{C'kq^2}$ upon enlarging $C'$. The multiplicative errors cost at most $C kq^2$ in logarithm since $k\ge1$. This proves positivity and the first line of (1).

## Total variation

It suffices to treat sufficiently small $kq^2$. At fixed good links and low set the mean of $X=V^{-1}\sum_{i\notin S\ {\rm unmarked\ quartets}}w_i$ differs from $c_N(m_j)$ by at most $C q^2$ by (4). For two high indicators the determinant of their unnormalized joint table is the product of their odds times $a_r a_{r-2}-a_{r-1}^2\le0$, where $a_l$ is the elementary sum over all other high labels. Log concavity holds by Bernoulli convolution. The same sign holds under complementing both indicators and after fixing any other labels with positive conditional mass. Successively conditioning bounds each joint inclusion or absence by the product of its marginal probabilities. Expand the positive exponential in the unmarked indicators for one sign and the marked indicators for the other. For $0\le\theta\le1/\beta$ this gives

$$
 \log\mathbb E\exp[\pm\theta V(X-\mathbb E X)]\le
 \theta^2\sum_{i\ {\rm quartets}}w_i^2
 \le C V\theta^2(\log\beta)^2
$$

under this conditioning, using $e^x-1-x\le x^2$ on $[0,1]$. Choosing $\theta=c/\beta$ with small $c>0$ gives the two-sided failure bound $2\exp[-c' V(\log\beta)^2/\beta^2]$ at deviation $q^2$.

On its complement $X\ge c>0$. For independent draws with probabilities $w_i/(VX)$ on the available list, a union over pairs bounds the repetition probability by $\binom k2\sum_{i\notin S\ {\rm unmarked\ quartets}}w_i^2/(V X)^2$. The resulting exact decomposition is

$$
 X_k=\frac{k!e_k(w_{S^c})}{(VX)^k}
 \prod_{\substack{0\le a<k\\\mathrm{extensions}}}
 \frac{X V p_{2j+2a,\rm f}}{(j+a+1)p_{2j+2a+2,\rm f}} .
$$

The first factor differs from one by at most $C k^2(\log\beta)^2/V$. The derivative of $c_N$ in squared mass is bounded by $C\log N$ using squared free odds from the thermal gap upward, so $|c_N(m_{j+a})-c_N(m_j)|\le C a\log N/V$. By (4) the sum of log errors in the product is at most $C(kq^2+k^2\log N/V)$. For $k\le C/q^2$, both secondary errors divided by $kq^2$ tend uniformly to zero since $\beta$ is of order $\log N$. Thus $|X_k-1|\le C kq^2$ here.

On the exceptional mark choices at good links, $X_k\le C_1^k$ by (3), (4) and $k!e_k(w_{S^c})\le(VX)^k$. Since $1/q^2=o(V(\log\beta)^2/\beta^2)$ the failure exponent absorbs this factor. For exceptional links use the previous section and $\pi_j({\rm bad})\le e^{-V\sigma}$. Hence $\mathbb E_{\pi_j}|X_k-1|\le C kq^2$. Normalizing the density gives

$$
 \|\rho_{j,k}-\pi_j\|_{\rm TV}
 =\frac{\mathbb E_{\pi_j}|X_k-\mathbb E_{\pi_j}X_k|}{2\mathbb E_{\pi_j}X_k}
 \le\frac{\mathbb E_{\pi_j}|X_k-1|}{\mathbb E_{\pi_j}X_k}\le C' kq^2.
$$

For larger $kq^2$ enlarge the constant and use the probability bound one.

## Reproduction

Bash at the repository root and Python 3.13.2.

```sh
set -eo pipefail
rev=083a362f8c4f933036ea6ee19d6d660ff4b95c06
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_threshold_erasure_dec13.md check_overlap_threshold_erasure_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_threshold_erasure_dec13.py" | python3 -I -B -
```

```text
083a362f8c4f933036ea6ee19d6d660ff4b95c06 bad30a7cad956ef424632283a5371d619af65fd0 9072d600858eab7bf25455c6620f4b2095d3eb3e
A	n1/research/overlap_adjoint_20261205/check_overlap_threshold_erasure_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md
8cbc9b166efa367fa3b6457ab8f4e26425ef2850
51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34  -
52385fbafa8eb30f5c9dd1f66147a0017ef3d7b0
7f5160480fbd37e4f6aefde73d80830a92fa3532bf8554b9f68533e12233219f  -
Overlap threshold erasure: 11595 exact checks passed
```

The first independent test uses five fields with different positive gauge weights and a distinct free list. It compares the full pushforward with the density on all field and subset pairs, including null pairs. The first output line gives a counterexample to charging the success subprobability to the reference gauge marginal at $j$. At $h^2=1/24$, $j=0$, $k=1$, field index one has all six squared values equal to $1/4$. Its mass of success is $243/347494$, exactly its mass under $\pi_1$, and exceeds its mass $27/335918$ under $\pi_0$.

```sh
python3 -I -B - <<'PY'
from collections import Counter,defaultdict
from fractions import Fraction as Q
from math import comb,prod,factorial
t=Counter()
def ck(name,cond):
    assert cond,name
    t[name]+=1
def poly(w):
    a=[Q(1)]
    for x in w:
        a=[b+x*c for b,c in zip(a+[0],[0]+a)]
    return a
n=6
V=n//3
sectors=[[s for s in range(1<<n) if s.bit_count()==j] for j in range(n+1)]
def ins(s,i):
    return (s>>i)&1
def mass(v,s):
    return prod(1-x if ins(s,i) else x for i,x in enumerate(v))
free=[Q(i,12) for i in (1,3,5,8,9,10)]
fields=[[Q(i,12) for i in a] for a in
        [[9]*6,[3]*6,[0,2,2,3,5,12],[0,0,1,4,8,11],[1,2,4,6,12,12]]]
A=[{(u,s):Q(g)*mass(v,s) for u,(v,g) in
    enumerate(zip(fields,(17,1,3,1,5))) for s in S} for S in sectors]
P=[sum(a.values()) for a in A]
F=[sum(mass(free,s) for s in S) for S in sectors]
ck('positive',min(P+F)>0)
U=range(len(fields))
wrong=None
for h2 in map(Q,('1/24','1/12','1/6','1/4')):
    W=[[((1-x)/x if x>h2 else Q(0)) for x in v] for v in fields]
    low=[sum((x<=h2)<<i for i,x in enumerate(v)) for v in fields]
    e=[poly(w) for w in W]
    for j in range(n):
        for k in range(1,n-j+1):
            Y=defaultdict(Q)
            for (u,s),m in A[j+k].items():
                for r in sectors[j]:
                    if r&s==r and not (s^r)&low[u]:
                        Y[u,r]+=m/(P[j+k]*comb(j+k,k))
            b=sum(Y.values())
            ratio=P[j+k]*F[j]/(P[j]*F[j+k])
            ck('success',0<b<=1)
            X={}
            groups=defaultdict(lambda:[Q(0),Q(0)])
            for (u,s),m in A[j].items():
                w=[x for i,x in enumerate(W[u]) if not ins(s,i)]
                a=poly(w)[k]
                X[u,s]=F[j]*a/(F[j+k]*comb(j+k,k))
                ck('density',m*X[u,s]/P[j]==ratio*Y[u,s])
                if not m:
                    ck('null',Y[u,s]==0)
                g=groups[u,s&low[u]]
                g[0]+=m
                g[1]+=m*X[u,s]
                if sum(w):
                    T=sum(w)
                    collision=comb(k,2)*sum(x*x for x in w)/T**2
                    ck('collision',1-collision<=factorial(k)*a/T**k<=1)
            for (u,s),(m,mx) in groups.items():
                if not m:
                    continue
                r=j-s.bit_count()
                z=Q(1)
                for a in range(k):
                    if not z:
                        break
                    z*=((r+a+1)*e[u][r+a+1]/(V*e[u][r+a]))*(
                        V*F[j+a]/((j+a+1)*F[j+a+1]))
                ck('product',mx==m*z)
            M=sum(m*X[key] for key,m in A[j].items())/P[j]
            ck('integral',M==ratio*b)
            tv=sum(abs(m/P[j]-Y[key]/b) for key,m in A[j].items())/2
            diff=sum(m*abs(X[key]-1) for key,m in A[j].items())/P[j]
            ck('TV',tv<=min(1,diff/M))
            for u in U:
                bad=sum(Y[u,s] for s in sectors[j])
                old=sum(A[j][u,s] for s in sectors[j])/P[j]
                new=sum(A[j+k][u,s] for s in sectors[j+k])/P[j+k]
                if wrong is None and bad>old:
                    wrong=(h2,j,k,u,bad,old,new)
                ck('exception',bad<=new)
ck('wrong law fails',wrong)
print(*wrong)
print(dict(t),sum(t.values()))
PY
```

```text
1/24 0 1 1 243/347494 27/335918 243/347494
{'positive': 1, 'success': 84, 'density': 3840, 'collision': 3408, 'null': 1728, 'product': 659, 'integral': 84, 'TV': 84, 'exception': 420, 'wrong law fails': 1} 10309
```

The second test uses $r=14400$ independent pairs with odds two and eight at squared mass $1/4$, tilted by factors $2/3$ and $3/2$. The probability polynomial before normalization is a power of $2v^2+5uv x+2u^2 x^2$ for tilt factor $u/v$. Differentiation of this power gives the integer recurrence below. Both runs check the complete probability sum, translated intervals and adjacent comparison. A separate finite list tests every joint inclusion and absence, and the corresponding exponential moments. In the last algebraic checks the variables for $\beta$ and $\log\beta$ are independent positive numbers, with $a\le1/(\log\beta)^2$. The asymptotic limits are established in the analysis above.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
t=Counter()
def ck(name,cond):
    assert cond,name
    t[name]+=1
r=14400
s=isqrt(r)
for u,v in ((2,3),(3,2)):
    a,b,c=2*v*v,5*u*v,2*u*u
    z=a+b+c
    mean=Q(r*(b+2*c),z)
    var=r*(Q(b+4*c,z)-Q(b+2*c,z)**2)
    ck('bracket',r<=2*mean<=4*r and abs(mean-r)>=20*s)
    ck('variance',0<var<=mean)
    lo=-((-mean+4*s)//1)
    hi=(mean+4*s)//1
    shift=(1 if u<v else -1)*(hi-lo+1)
    ck('disjoint',hi-lo<abs(shift) and
       (hi+shift<r if u<v else lo+shift>r))
    total=near=copy=0
    d,e=0,a**r
    for i in range(2*r+1):
        total+=e
        if lo<=i<=hi:
            near+=e
        if lo+shift<=i<=hi+shift:
            copy+=e
        f,g=divmod(b*(r-i)*e+c*(2*r-i+1)*d,a*(i+1))
        ck('coefficient',e>0 and g==0)
        if i==r:
            ck('adjacent',(f>e if u>v else f<e))
        d,e=e,f
    ck('normalization',total==z**r and e==0)
    ck('interval',8*near>=7*total and 8*copy<=total)
from itertools import combinations
from math import prod
w=[0,1,1,2,3,5,9]
I=set(range(len(w)))
for r in range(len(I)):
    A={frozenset(s):prod(w[i] for i in s) for s in combinations(I,r)}
    for sign in (False,True):
        laws={s if sign else frozenset(I-s):m for s,m in A.items()}
        z=sum(laws.values())
        p=[Q(sum(m for s,m in laws.items() if i in s),z) for i in sorted(I)]
        for n in range(len(I)+1):
            for T in combinations(I,n):
                joint=Q(sum(m for s,m in laws.items() if s.issuperset(T)),z)
                ck('joint',joint<=prod(p[i] for i in T))
        for b in (Q(5,4),Q(2)):
            lhs=sum(m*b**sum(w[i] for i in s) for s,m in laws.items())
            rhs=z*prod(1+p[i]*(b**w[i]-1) for i in I)
            ck('moment',lhs<=rhs)
for log in (2,4,8,16,32,64):
    beta=2**(2*log)
    V=beta**4
    sigma=Q(1,beta*log**2)
    q2=Q(log**2,beta)
    u2=Q(log,beta)
    for area in (1,2,beta//log**2):
        a=Q(area,beta)
        T=3*a*log
        ck('tail',a/beta**3<=a*a/log**2)
        ck('layer',a*a*T**3/log**2<=27*a**4)
        ck('weight',a*a/log**2*log**2==a*a)
    for h2 in (Q(1,beta),Q(1+log,2*beta),u2):
        ck('threshold',u2**2/h2<=q2 and u2**2/h2**2<=log**2)
    for k in (1,1/q2,V//4,V):
        for c in (1,3,5,9):
            x,y=V*sigma/4,c*c*k*q2
            ck('pressure',(x+y)**2-Q(c*c*k*V,beta**2)==(x-y)**2)
    ck('fluctuation',q2**2/log**2==q2/beta)
print(dict(t),sum(t.values()))
PY
```

```text
{'bracket': 2, 'variance': 2, 'disjoint': 2, 'coefficient': 57602, 'adjacent': 2, 'normalization': 2, 'interval': 2, 'joint': 1792, 'moment': 28, 'tail': 18, 'layer': 18, 'weight': 18, 'threshold': 18, 'pressure': 96, 'fluctuation': 6} 59608
```

The submitted checker gives 11,595 checks and the independent tests 69,917, for 81,512 total. The finite lists test the identities without representing a physical overlap ensemble. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
