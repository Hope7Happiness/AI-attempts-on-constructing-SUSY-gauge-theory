# Analytic review of the local Wilson inverse at the free decay exponent

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (8)** in the [local decay proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2da563b32b95fdd78b3fce8eaf5bd513a76911c0/n1/research/november_majorana_transfer_20261201/wilson_local_decay_dec13.md). The rate in (8) concerns the shifted inverse on a good cube and includes the additive boundary error. The estimates (2)–(3) use $0\le t\le\beta^2$. For $t>\beta^2$ the separate residual bound is $16/t$.

## Verified inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `46949282b1886f485cb50bfdb0db12561ae2159f` | `9d31e0d83f80d26e168f592e995a17512ffbec8b` |
| Site potential | `c586bac8966f82d21b9365d599356f3cf5d40e4a` | `bfa340eedfe3e11499bc8bb950cc62b260b85477` |
| Immediate parent | `f52aac5e49829ac914c313cf88d1012bd9c9c769` | `42c4bc057caf3e0c01d580c4b6784c3088f8f078` |
| Reviewed child | `2da563b32b95fdd78b3fce8eaf5bd513a76911c0` | `ee0e18a9d764385721494879ddcc6d8bb045c4d0` |

| File in `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` |
| `check_wilson_local_decay_dec13.py` | `a9af126c63546747688c85b194a0ad245192c085` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` |
| `check_wilson_onsite_gap_dec13.py` | `6770d9af8139942348674bf6497580fe575661d7` |
| `wilson_nested_cuts_dec13.md` | `05f36235fcc169c28191e916c1b0561a36ad7ef3` |

The proof and checker have SHA-256 digests `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` and `69bc25cf9a59499df3e2307ca475b37a1a4839ca430b1ba80edc24575e4c9699`. I checked the live issue and main revision, the onsite input, and the November [Gap.lean, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216), blob `db71bd3e8cf38dc64154e75552717e434acbc64d`. The local proof uses the algebra of `WilsonFrame`, `self_inc`, `lap_pair_err` and `cross_bound`. The uniform switch hypothesis of the donor's global `gap` cannot be presumed outside the good cube.

## Parameters and global estimate

Keep all large integer periods $N$, periodic gauge links, the sixteen real seams $\eta$, $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, fixed $a>0$, $0<\alpha<1/2$ and $0<\sigma<1/20$. Put $a\beta^{-\alpha}\le u=|m|\le1/2592$, $E_*=|\log(1+m)|$ and $\nu=1/2-\alpha$. Then $u/2\le E_*\le2u$. The site proof can use the actual $u$ throughout. Its penalty lower bound is pointwise for that $u$ and its degree parameter obeys $d_0\le C_{\alpha,a,A}\beta^{2\alpha}$.

For fixed $A\ge\max(10^8,1000/\sigma)$, the new power $K=\lceil50A/\nu\rceil$ gives $q_x\le C(C\beta^{-\nu})^K\le\beta^{-40A}$ on good radius-four cubes. At $b=u/512$, $M=16$, $n=\lceil16AMb^{-1}\log\beta\rceil$, the Chebyshev denominator is at least $\frac12\exp(2nb/M)\ge\frac12\beta^{32A}$. With $H_m=\mathrm{chir}\,D_W(m)$, $W=H_m+\mathrm i(q+t1)$, $J=C\,\mathrm{chir}$, $B^\eta(t)=JW$ and $G=(B^\eta(t))^{-1}$, the left residual gives

$$
 \|G-Q\|=\|(1-QB^\eta(t))G\|
 \le\frac{1024\beta^{-32A}}{u(1+t)}\le\beta^{-30A}.
$$

For the maximum cyclic distance from $X$, $d(\cdot,X)$, the change across a hop is at most one. Conjugating $W^\dagger$ by the weight with exponent $u\,d(\cdot,X)/10000$ leaves the onsite term unchanged. The eight spin-projector hops cost at most $8(e^{u/10000}-1)\le9u/10000$. Multiplying by the inverse norm costs at most $9\cdot512/10000<1/2$. This proves (4). The order $G^\dagger=J(W^\dagger)^{-1}$ is correct. The site unitary $J$ preserves each projected norm. The all-field rate is at least $E_*/20000$ before truncation.

## Local square and exact negative-mass threshold

Use $R=2n+8$ and the orthogonal projection $\Pi$ on the radius-$R$ cube about $x_0\in X$. On a good radius-$3R$ cube the represented chord satisfies

$$
 e=2\sqrt{2\beta^{-1+\nu}},\qquad
 e/u\le(2\sqrt2/a)\beta^{-\nu/2}.
$$

The two-hop commutators on zero-extended columns use only those faces. For the forward translations $T_i$ with seam, take $L_i=1-(T_i+T_i^\dagger)/2$, $X_i=L_i+\gamma_i(T_i-T_i^\dagger)/2$. The directional identities $X_i^\dagger X_i=2L_i$ and the six mixed-pair lower bounds $-5e$ imply

$$
 H_m^2\ge (m^2-30e)1+2(1+m)\sum_{i\ {\rm axes}}L_i
$$

as forms on this support. At positive mass accretivity gives $H_m^2\ge m^2 1$. At negative mass expand $H_{-u}=H_0-u\,\mathrm{chir}$ before compression. The quadratic identity

$$
 H_{-u}^2=uH_{-1}^2+(1-u)H_0^2-u(1-u)1
 \ge(u^2-30ue)1
$$

uses positivity of the full square $H_0^2$. Combining the latter bound at weight $1-u$ with the mixed-pair estimate at weight $u$ loses $30(2-u)ue\le60ue$. Also $2u(1+m)\ge u$. This proves (5) with the essential factor $u$ multiplying the chord error.

The square moves by at most one in the tilted axis $i$ since the same-axis second hops have cancelled. Removing the no-hop part of each mixed term involving $i$ subtracts exactly $X_j^\dagger+X_j=2L_j$. The full moving part is therefore bounded below by

$$
 -2(1+m)1-2\sum_{\substack{j\ne i\\{\rm axes}}}L_j-15e\,1 .
$$

A common short chart exists since $R/N\to0$. On each moving entry the Hermitian part of conjugation by $e^{\theta x_i}$ multiplies by $\cosh\theta$, including hops through the original seam. At zero transverse momentum the free squared symbol at imaginary axial momentum is

$$
 (1+m)^2+1-2(1+m)\cosh\theta .
$$

Its positive zero is $E_*$, with strict negativity above that zero. For $m=-u$ the root has $e^{E_*}=1/(1-u)$. The factor $1+m$ in the moving part is required at this threshold.

At $|\theta|=(1-\sigma)E_*$ convexity of $\sinh$ bounds $2(1+m)(\cosh\theta-1)\le(1-\sigma)^2u^2$ and $\cosh\theta-1\le u^2$. Reserve $\sigma H_m^2/2$ and apply (5) to the rest. The transverse coefficients are at least $(1-\sigma/2)u-2u^2>0$. After reserving also $\sigma u^2/2$ the scalar remainder is at least

$$
 (\sigma-\sigma^2)u^2-60ue-15eu^2\ge0
$$

eventually, uniformly since $e/u\to0$. The scalar $t^2$ is unaffected. This proves (6) on $\Pi(H_m^2+t^2 1)\Pi$. Replacing the compressed full square by the square of the compression would lose $\Pi H_m(1-\Pi)H_m\Pi$.

## Inhomogeneous equation and boundary

For $v=(W^\dagger)^{-1}f$ with unit or smaller $f$ supported in $X$, one has $(H_m-\mathrm i t)v=f+\mathrm i qv$. Multiply on the left by $H_m+\mathrm i t$, then project. With $T=\Pi(H_m^2+t^2 1)\Pi$ on retained sites,

$$
 T\Pi v=\Pi(H_m+\mathrm i t)f+
  \mathrm i\Pi(H_m+\mathrm i t)qv-\Pi H_m^2(1-\Pi)v .
$$

This keeps the order of the noncommuting potential. For $w=\lceil1/u\rceil$ and $S=\lceil A\log\beta/E_*\rceil$, the two sets have diameters at most $2w$. When $d(X,Y)\le2S$ all sites lie within $2S+4w<R$ of $x_0$ eventually. The potential term samples only the radius-$(R+1)$ cube. Its norm is at most $C(1+t)\beta^{-40A}/[u(1+t)]$. The exterior term is at most

$$
 \frac{C}{u(1+t)}\exp[-u(R-2w)/10000],
 \qquad \frac{uR}{10000}\ge\frac{262144}{10000}A\log\beta .
$$

Since $uw\le1+u$, the combined cost is at most $\beta^{-20A}$ eventually. From (5) the untilted inverse norm is at most $2/u^2$, so the final error is at most $\beta^{-18A}$. The inversion of these two errors is untilted.

For the first term let $f'$ be the tilted column and $z=T_\theta^{-1}(\Pi(H_m+\mathrm i t)\Pi)_\theta f'$. The adjoint reverses the tilt. Only the two axial hops change, by at most $2(e^{|\theta|}-1)\le C u$. Thus (6) gives

$$
 \frac{\sigma}{2}\big(\|H_m z\|^2+(u^2+t^2)\|z\|^2\big)
 \le\|f'\|\big(\|H_mz\|+(t+Cu)\|z\|\big).
$$

Cauchy–Schwarz and $u+t\le\sqrt{2(u^2+t^2)}$ give $\|z\|\le C_\sigma\|f'\|/(u+t)$. Choose the axis and sign so one source-target coordinate difference in the common chart is at least $d(X,Y)$ toward the target. All such differences are at least $d(X,Y)-4w$. The factor $e^{4E_*w}$ is bounded. This proves (8) with the asserted error and exponent.

## Short lifts, truncation and normalization

For $d(X,Y)\le S$ all removed distances are in $(S,S+4w]\subset(S,2S]$ eventually. The singleton estimates use the same $\Pi$ even when the chosen source site differs from $x_0$. Each set contains at most $(2w+1)^4$ sites. The matrix of removed site blocks has norm at most $\sqrt{|X||Y|}$ times the maximum block norm by Cauchy–Schwarz. Multiplying by $Cw^4$ costs at most $C\beta^{4\alpha}$. At distance $S$ the two available exponential margins are

$$
 e^{-E_* S/40000}\le\beta^{-A/40000},\qquad
 e^{-\sigma E_* S}\le\beta^{-\sigma A}.
$$

They absorb that loss. The additive errors in (1) and (8) also fit since $E_* S\le A\log\beta+E_*$. Thus (2) holds for the whole truncated block.

For $D=1-Q_S B^\eta(t)$ the interior $d(x,y)\le S-1$ is unchanged and $d(x,y)>S+1$ gives zero. On the two remaining shells the product contains at most nine site terms, with retained distances at least $S-1$. The lost factor is at most $C(1+t)/u\le C\beta^{2+\alpha}$. The powers left over from (2) are $A/200000\ge500$ and $\sigma A\ge1000$, proving (3). Since $S^4\le C\beta^{4\alpha}(\log\beta)^4\le\beta^2$ eventually for fixed $\alpha<1/2$, the maximum absolute row sum is at most $C\beta^{2-A/50000}$, including the fixed twelve coordinates per site. At $t>\beta^2$ it is at most $C/t$ by fixed range. In either case

$$
 \left(\sum_{\substack{0\le j\le k\\{\rm Neumann\ series}}}D^j Q_S\right)
 B^\eta(t)=1-D^{k+1}
$$

gives the stated inverse in the row norm.

Each polynomial path for a retained step has length at most $R+1<N/2$. A second lift of the endpoint would differ by $N$ in at least one coordinate, impossible for two such paths. The signs are therefore common at fixed endpoints for every seam. On concatenation the accumulated signs retain winding. The cube of radius $3R$ covers the supports from the two test sets, the one-hop dilation, the two-hop squared contraction and the radius-four penalty. The entries of the underlying contractions have bounded range and degree at most $C\beta^{2\alpha}$.

For fixed unit test columns, the sum of absolute coefficients after scaling the constituent matrix polynomials is at most $Cw^8(2/b+n/M)$ for the block and $1+C(1+t)(2/b+n/M)$ for one residual entry. Here $2/b+n/M\le C\beta^\alpha\log\beta$. Even dividing by the decay bounds for the whole scalar costs at most another $C\beta^A$ since $E_* S\le A\log\beta+E_*$. These are fixed powers for fixed parameters. Pointwise bounds permit choosing vectors at each field. A signed reflection argument with link-dependent vectors would also have to control that dependence. The fixed-polynomial description alone does not pay the reflection cost.

## Checks performed

```sh
rev=2da563b32b95fdd78b3fce8eaf5bd513a76911c0
sub=n1/research/november_majorana_transfer_20261201
git rev-parse '2da563b3^{tree}'
git diff --check "$rev^" "$rev"
git ls-tree -l "$rev:$sub"
for f in check_wilson_local_decay_dec13.py check_wilson_onsite_gap_dec13.py
do
  git show "$rev:$sub/$f" | python3 -I -B - || exit 1
done
```

The whitespace check passed. The two submitted checkers passed **12,974** and **208,976** assertions. Independent exact tests via `python3 -I -B -u -` gave the following counts.

| Calculation | Assertions |
|---|---:|
| Wilson square, moving terms, both signs and tilted local coercivity | 1,157 |
| Shifted solves, free threshold, compressed source and boundary terms | 1,472 |
| Four-dimensional lifts, seam products, deleted entries and residual shells | 186,662 |
| Large powers, errors, shell losses and normalization | 4,698 |
| **Total** | **193,989** |

The first test used periods 5 and 6, all twelve coordinates per time slice, transverse real Fourier phases and both temporal seams. Two successive slices carried noncommuting adjoint rotations in one spatial direction. Their fundamental unit quaternions had scalar component $(p^2-1)/(p^2+1)$ and vector length $2p/(p^2+1)$ on different axes, with $p=2^{50}$. I used $e=2^{-30}$, $1+m=(1\pm2^{-16})^{21}$ and $\sigma=1/21$. Both tilt factors $\exp(\pm(1-\sigma)E_*)$ are rational. The compressed chart straddled the temporal seam. I checked strict diagonal dominance with positive diagonal for the differences in (5) and (6) after clearing denominators. The short periods test matrix identities and inequalities, independently of the asymptotic sizes of $R,S$.

The second test solved reduced two-component cyclic Wilson systems at periods 9 through 12, $m=\pm1/2592$, $t=0,1/3,3$ with a nonconstant diagonal potential. The site-potential and boundary terms in (7) were separately nonzero. I checked their exact reconstruction and weighted source inequalities on the chosen columns. The third test used integer nearest-neighbor polynomials on four-dimensional tori of periods 13 and 14 with all sixteen seams, path degree five and truncation distance four, comparing torus evaluation against the lifted paths. The last test used exact exponent arithmetic with $\alpha=1/2-2^{-j}$ for $2\le j\le30$, $\log_2\beta=2^{j+14}$, and $\sigma=1/24,2^{-10},2^{-40}$. No interacting Haar integral or Lean build was run.

The signed estimate still needs gluing of complete inverse-step products, restoration of the site potential with all pairs and contacts, and the original thermal denominator on the same gauge history. No bound at a tuned critical trajectory, no unshifted physical-source theorem and no grade change follow here.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
