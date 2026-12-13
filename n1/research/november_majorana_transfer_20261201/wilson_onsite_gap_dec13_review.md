# Analytic review of the Wilson onsite penalty and shifted inverse

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Derivation and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (7)** in the [onsite gap proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c586bac8966f82d21b9365d599356f3cf5d40e4a/n1/research/november_majorana_transfer_20261201/wilson_onsite_gap_dec13.md). The singular-value estimate is for the auxiliary skew matrix with the site potential still present. The simultaneous probability and moment bounds use the pure Wilson law.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/46949282b1886f485cb50bfdb0db12561ae2159f) | `46949282b1886f485cb50bfdb0db12561ae2159f` | `9d31e0d83f80d26e168f592e995a17512ffbec8b` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c586bac8966f82d21b9365d599356f3cf5d40e4a) | `c586bac8966f82d21b9365d599356f3cf5d40e4a` | `bfa340eedfe3e11499bc8bb950cc62b260b85477` |

| File in `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` |
| `check_wilson_onsite_gap_dec13.py` | `6770d9af8139942348674bf6497580fe575661d7` |
| `wilson_local_spectral_filter_dec13.md` | `25e55c61e8d90a18dfc293a1231bfcf28c83585e` |
| `check_wilson_local_spectral_filter_dec13.py` | `3abdb17e0588d6e23ab14bb7cb9cbd0cd9d0a253` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `check_wilson_restricted_sign_dec12.py` | `93f42f397d51013e041abff185ec872e9aae240e` |
| `wilson_random_reflections_dec12.md` | `18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8` |
| `check_wilson_random_reflections_dec12.py` | `f5dcf98c8c43a7593c0fb9a8eaade9379fe7b495` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |

The SHA-256 digests of the submitted proof and checker are `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` and `2b65972ff0b0045a2c3a578a9f4c4e682b79da1a0832b61766089b82d28e6fb5`, respectively.

I read the live issue, the repository acceptance and obstruction records, and the [November donor, Gap.lean, lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216). GitHub returned blob `db71bd3e8cf38dc64154e75552717e434acbc64d`. The donor's `WilsonFrame`, `self_inc`, `lap_pair_err`, `cross_bound` and `gap` use unitary translations commuting with spin, the Euclidean Clifford relations, and for the last estimate a uniform commutator bound. Here the unrestricted link field requires a new local form estimate in place of that last hypothesis.

## Charge and penalty

Keep the Wilson parameter one and the original negative Majorana exponent. The Berezin integral is divided by $\operatorname{Pf}(C)$ for the charge matrix $C$. Use periodic gauge links, all sufficiently large integer periods $N$, $V=N^4$, and $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval. All sixteen real seams $\eta$ are allowed for the matrix calculation. The physical seam remains periodic in space and antiperiodic in time. Take fixed $a>0$, $0<\alpha<1/2$, $u=a\beta^{-\alpha}$ and $u\le|m|\le1/2592$.

For the charge matrix $C$, the four reversed Clifford factors give $\mathrm{chir}^T C=C\,\mathrm{chir}$. Hence $J=C\,\mathrm{chir}$ is unitary skew. For the Hermitian $H_m=\mathrm{chir}\,D_W(m)$, reality of the adjoint transports and seams gives $H_m^TJ=JH_m$. This part of the sign proof uses neither the even period nor the admissibility condition of its index argument. The site scalar $q$ commutes with $J$ and is real diagonal. Thus $B^\eta(t)=J[H_m+\mathrm i(q+t1)]$ is skew for $t\ge0$, including when $[H_m,q]\ne0$.

For a fundamental face $f$ the deficit $E_f=1-\operatorname{tr}_{\mathbf2}(U_f)/2$ belongs to $[0,2]$. For the power $d_0$ in the proof and $K=\lceil120/\nu\rceil$, $\nu=1/2-\alpha$, a chord above $u/240$ gives

$$
 d_0E_f/2>\frac{d_0u^2}{4\cdot240^2}\ge\log(2K),\qquad
 q_f\ge(1-1/(2K))^K\ge1/2 .
$$

For the faces $\mathcal F_x$ inside a radius-four cube the site product gives $\max_{f\in\mathcal F_x}q_f\le q_x\le\sum_{f\in\mathcal F_x\ {\rm faces}}q_f$. On a good cube every face has $E_f\le\beta^{-1/2-\alpha}$, so

$$
 1-(1-E_f/2)^{d_0}\le d_0 E_f/2
 \le C_{\alpha,a}\beta^{2\alpha-1/2-\alpha}
 = C_{\alpha,a}\beta^{-\nu}.
$$

There are $6\cdot8^2\cdot9^2$ unoriented faces for large $N$. Since $K\nu\ge120$, the fixed prefactor is absorbed in $\beta^{20}$ eventually. This proves (2). Each oriented face has real quaternion degree at most four, including the inverses, giving degree at most $4|\mathcal F_x|Kd_0$.

## Local form and both signs

For the two signed shifts $S_i,S_j$ in distinct axes, the seam products coincide in the two paths. The adjoint chord bound follows by expanding $U_f X U_f^{-1}-X$ into two terms containing $U_f-1$ or $U_f^{-1}-1$ and using unitary invariance of the Hilbert–Schmidt norm. A chord at most $u/240$ costs $u/120$. On the remaining faces, the common input $y$ and the input $x'$ of the identity or one shift $U$ are each within maximum distance two of every vertex. Thus $q_y,q_{x'}\ge1/2$ and

$$
 2\|z_{x'}\|\|z_y\|
 \le \|z_{x'}\|^2+\|z_y\|^2
 \le 2q_{x'}\|z_{x'}\|^2+2q_y\|z_y\|^2 .
$$

The two site maps are permutations, also across the seams. Cauchy–Schwarz on the small-chord part and the last bound on the rest give, for every fixed spin unitary $G$,

$$
 |\langle Uz,G[S_i,S_j]z\rangle|
 \le (u/120)\|z\|^2+4\langle z,qz\rangle .
$$

For the forward shift $T_i$ put $L_i=1-(T_i+T_i^\dagger)/2$, $D_i=(T_i-T_i^\dagger)/2$, $X_i=L_i+\gamma_iD_i$. Then $X_i^\dagger X_i=L_i^2-D_i^2=2L_i$. This cancels all single-axis terms in $H_{-1}^2$. With $A=1-T_i$ the mixed Laplacian error has form

$$
 \langle z,(L_iL_j+L_jL_i-A^\dagger L_j A)z\rangle
 =\operatorname{Re}\langle Az,[A,L_j]z\rangle .
$$

Expanding $Az$ costs two copies of the commutator bound. The terms $\gamma_j[L_i,D_j]$, $\gamma_i[L_j,D_i]$ and $-\gamma_i\gamma_j[D_i,D_j]$ each cost one, since the absolute shift coefficients in each commutator sum to one. The term $A^\dagger L_j A$ is positive. Six pairs give

$$
 \|H_{-1}z\|^2
 \ge \|z\|^2-6(2+3)\big[(u/120)\|z\|^2+4\langle z,qz\rangle\big]
 =(1-u/4)\|z\|^2-120\langle z,qz\rangle .
$$

For a unit column take $W=J^{-1}B^\eta(t)$ and $v=\|Wz\|$. The imaginary part gives $t+\langle z,qz\rangle\le v$. At $m>0$ the real part of $\langle z,\mathrm{chir}\,Wz\rangle$ is at least $m$ by $L_i\ge0$. At $m<0$ and $v\le1$, one has $0\le q+t1\le2$ and

$$
 \begin{aligned}
 \|(q+t1)z\|^2&\le2v,\\
 \|[(1+m)\mathrm{chir}+\mathrm i(q+t1)]z\|^2
 &=(1+m)^2+\|(q+t1)z\|^2\le1-u+2v,\\
 1-u/4-120v&\le\|H_{-1}z\|^2
 \le1-u+(2+2\sqrt3)v+v^2\le1-u+7v .
 \end{aligned}
$$

Only the chirality cross term cancels here. The one involving $Wz$ is bounded in absolute value. Therefore $v\ge3u/508$. For $t\le1$ division costs at most two, and $3/1016>1/512$. The case $v>1$ is immediate, and $t\ge1$ gives $v/(1+t)\ge1/2$. Finally $\|X_i\|\le2$ gives $\|W\|\le8+1/2592+1+t\le16(1+t)$. This proves (1).

## Dilation, residual and locality

In the Hermitian dilation $H$ of $W/(1+t)$, the lower diagonal block of $H^2$ is $W^\dagger W/(1+t)^2$ and the upper is $WW^\dagger/(1+t)^2$. With $b=u/512$, $M=16$, the spectrum lies in $b\le|x|\le M$. Hence $Y=y(H)$ is a contraction for $y(x)=(M^2+b^2-2x^2)/(M^2-b^2)$. For $n=\lceil64Mb^{-1}\log\beta\rceil$ the first-kind Chebyshev polynomial satisfies

$$
 T_n(y(0))
 =\tfrac12\left[\left(\frac{M+b}{M-b}\right)^n+
                 \left(\frac{M-b}{M+b}\right)^n\right]
 \ge\tfrac12 e^{2nb/M}\ge\tfrac12\beta^{128}.
$$

For $F(x)=T_n(y(x))/T_n(y(0))$, the even numerator $1-F(x)$ vanishes at zero, so $p(x)=(1-F(x))/x$ extends to an odd polynomial of degree $2n-1$. On $b\le|x|\le M$, $|p(x)|\le2/b$. Inside the gap, $T'_n(\cosh v)=n\sinh(nv)/\sinh v$ is increasing in $v\ge0$ by pairing the powers of the geometric sum. Thus

$$
 0\le1-F(x)
 \le\frac{2x^2}{M^2-b^2}\frac{T_n'(y(0))}{T_n(y(0))}
 \le \frac{nx^2}{Mb},\qquad |p(x)|\le n/M.
$$

This covers the entire interval in (4). For $t\le\beta^2$, the lower left block gives $Q=p(H)_{21}J^{-1}/(1+t)$. Direct multiplication yields

$$
 \begin{aligned}
 D=1-QB^\eta(t)
 &=1-p(H)_{21}W/(1+t)
 =\frac{T_n(Y)_{22}}{T_n(y(0))},\\
 1-B^\eta(t)Q&=J\frac{T_n(Y)_{11}}{T_n(y(0))}J^{-1}.
 \end{aligned}
$$

In particular $\|D\|\le2\beta^{-128}\le\beta^{-80}$ eventually. Dividing $Q$ by $2/b+n/M$ bounds the scalar polynomial on the whole interval of $H/M$. Dividing $D$ by $\beta^{-80}$ bounds its polynomial on the whole interval of $Y$. For $t>\beta^2$ the residual equals $-(H_m+\mathrm i q)/(\mathrm i t)$ of norm at most $16/t$. This verifies (5) and the order of the inverse expansion, since for any nonnegative integer $k$,

$$
 \left(\sum_{\substack{0\le j\le k\\{\rm Neumann\ series}}}
 D^j Q\right)B^\eta(t)=1-D^{k+1}.
$$

Both contractions have fixed fiber dimension and range at most two. The degree bound $C\beta^{2\alpha}$ concerns their individual entries. The evaluated inverse steps have larger support. A product of $2n$ one-hop factors visits only sites at sum distance at most $2n$ from the start, and the potential adds at most four in maximum distance. Hence $R=2n+8$ suffices. At $N>4R$ two different lifts of the same endpoint cannot both be reached within one step. The flat seam gives identical signs on these paths, including reversed hops. Concatenating steps preserves the winding sign. A common geometric reflection of the links preserves the field domain, and common coordinate permutations and complex conjugation preserve the contraction bounds. Coincident factors cut by reflection require their own signed integral estimate.

## Simultaneous exceptions

I used the distinct-face estimate (6) of the local filter. It applies to the pure Wilson probability $\mathbb P_{\rm g}$ at integer periods. Its reflection argument drops touched tests under the positive weight. Untouched tests retain distinctness, including at a shared slice on odd periods. For $k$ faces the mean final count is at least $k/2$ and the nonempty probability is at most $Ck/V$ at fixed fold parameter. The partition comparison at coupling ratio two costs $2^{9V}$ only on nonempty branches. Thus at deficit threshold $\lambda$ the log probability is bounded by $Ck-\beta\lambda k/4$.

For a list of $l$ centers with fixed multiplicity bound, selecting one radius-four cube deletes at most $17^4$ possible center positions times that multiplicity. The retained vertex-disjoint cubes give distinct witness faces. Each has at most $6\cdot8^2\cdot9^2$ choices. At $\lambda=\beta^{-1/2-\alpha}$ the cost $\beta\lambda=\beta^\nu$ absorbs both fixed logarithmic terms. This proves (6) for every sublist and its geometric reflection. Since $q_x^2\le\beta^{-200}+\mathbf1_{\{\text{cube at }x\text{ bad}\}}$, expansion by occurrences gives

$$
 \mathbb E_{\rm g}\prod_{i\ {\rm listed\ occurrences}}q_{x_i}^2
 \le\sum_{\substack{0\le j\le l\\{\rm exceptional\ occurrence\ counts}}}
 \binom lj\beta^{-200(l-j)}e^{-cj\beta^\nu}
 =(\beta^{-200}+e^{-c\beta^\nu})^l .
$$

Independence is unnecessary. The threshold in (2) and the chord condition forcing the penalty have different roles.

## Replays and independent tests

```sh
rev=c586bac8966f82d21b9365d599356f3cf5d40e4a
base=46949282b1886f485cb50bfdb0db12561ae2159f
sub=n1/research/november_majorana_transfer_20261201
git diff --check "$base" "$rev"
git ls-tree -l "$rev:$sub"
for f in check_wilson_onsite_gap_dec13.py check_wilson_local_spectral_filter_dec13.py check_wilson_restricted_sign_dec12.py check_wilson_random_reflections_dec12.py
do
  git show "$rev:$sub/$f" | python3 -I -B - || exit 1
done
```

The whitespace check passed. In order the immutable checkers passed **208,976**, **20,147**, **25,218** and **112,169** assertions.

My independent tests used `python3 -I -B -u -` with integer or rational arithmetic. On four-dimensional tori of periods 10 and 11 I used all sixteen seams, the twelve complex coordinates per site and a field with two noncommuting adjoint quarter turns on outgoing links in directions 0 and 1 at the origin. The incoming and outgoing links there in direction 2 were the central element $-1$, with the other links identity. Every radius-four cube containing the origin contains a central face in directions 2 and 3. Every other cube has only trivial faces. The polynomial $q_x$ therefore equals exactly the indicator of cubes containing the origin. This tests $[H_m,q]\ne0$ with an actual onsite polynomial. I tested the form and both signs at $|m|=u=1/2592$, $t=0,1/3,1,5$, on integer spinors, their restrictions to $q=0$ and spinors with larger amplitude there. The bounds here were evaluated on the specified columns.

In separate four-complex-coordinate tests I used two charge pairs, diagonal Hermitian blocks with scalar pairs $(0,1),(1,1),(-1,2),(-2,-1)$ and upper off-diagonal block $\left(\begin{smallmatrix}3&4\\-4&3\end{smallmatrix}\right)/5$. The lower block is its transpose. With site penalties zero and one, the shifted matrix is nonnormal even when the unshifted matrix is singular. For $t=0,1/3,1,7$, I cleared denominators in the doubled Chebyshev recurrence and computed the divided difference separately by recurrence for degrees $n=1,\ldots,9$. Fraction-free positive pivots tested the singular bounds, both contraction inequalities and the polynomial norm estimates. I checked both residual blocks and the three-term inverse sum by multiplication, and tested the large-$t$ formula separately.

| Independent calculation | Assertions |
|---|---:|
| Four-dimensional cube geometry, spin identities, signed transports, commutator penalty and two mass signs | 29,115 |
| Nonnormal matrices, exact pivots, divided differences and residuals | 1,296 |
| Penalty constants at $\alpha=j/32$ for $1\le j\le15$, and correlated repeated-center lists with every sublist | 9,610 |
| **Total** | **40,021** |

For the penalty constants I used $a=1$ and $\beta=2^{32k}$ for $256\le k\le320$. In these cases $d_0=10^7u^{-2}$ is divisible by sixteen. On a large-chord face each group of $d_0/16$ powers gives $(1-E_f/2)^{d_0/16}\le1/2$ by the reciprocal Bernoulli bound. I checked $(1-2^{-16})^K\ge1/2$ and the good-cube power bound by integers. The list tests included perfectly correlated occurrences of each repeated center. These finite tests do not evaluate the interacting Haar integral. I inspected the Lean source without running a Lean build.

## Remaining physical estimate

The next estimate must control the normalized inverse-step products under the original signed reflection, paying for the growing link degrees and supports. Removal of $\mathrm i Jq$ must retain every restored pair on the same gauge history, including all physical source rows, saturation sectors, current contacts and the signed vacuum denominator. Equation (7) alone gives no such signed comparison. The gap concerns the shifted matrix on $|m|\ge a\beta^{-\alpha}$. Neither the unshifted near-zero spectrum nor a tuned critical trajectory is controlled here. B08, C14 and C18 keep their existing acceptance and grades.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
