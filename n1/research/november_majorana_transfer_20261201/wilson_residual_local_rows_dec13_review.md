# Technical review of uniform local Wilson row costs through saturation

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1) and (2), including the separated estimate, the exceptional sectors and saturation. No blocking, major or minor error found.** In the stated counting norms $C_0=C_1=\sqrt{11/2}$ works in (2), giving $C_5=(11/2)C_2$ for the weighted inverse constant $C_2$ in §3.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| Direct parent | `98143eea0d7912c0c8da8e68cda1d4ed6c1ff4e6` | `ee22a37e4c6b1ba69243e5453d9c7ef54e735d06` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/56d435318b17aca511e8e66e4885eaf39271857a) | `56d435318b17aca511e8e66e4885eaf39271857a` | `4a014148a294d57b164157c4366911b53d6aba5b` |

The three direct pins and the eight local references in those three proofs match both the parent and the reviewed trees. The direct diff adds only the proof and checker.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_residual_local_rows_dec13.md` | `ed33a822c6568f28a0dab68df37631abf69d9868` |
| `check_wilson_residual_local_rows_dec13.py` | `53268963ea038b944e54d92399f1dae2137d144f` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` |
| `check_wilson_defect_exterior_dec13.py` | `bdbd8447907f1389d3e484f5e6cefbebcef064a2` |
| `check_wilson_defect_cost_dec13.py` | `9df6ef8d35628fc1f19fc902c54bcf502840caf0` |
| `check_wilson_residual_inverse_dec13.py` | `57a9a5613abd5bcfb1dffab714e9310fc1b8efb1` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |

## Lattice and norms

Keep periodic compact gauge links and all sixteen real spin signs $\eta$ on the torus of $V=N^4$ sites. The gauge density is $d\mu_{\rm g}=e^{-S_W/g^2}dU$ with product probability Haar measure, $\beta=4/g^2$ and $\beta/\log N$ in a fixed compact positive interval. Fix $0<c<c'<\alpha_*=2G_0+4I_W$ as in the residual box theorem. For its residual parameter $\rho$ use real $m\le m_1=\min(1/2592,1/(24\rho))$, $b=m+cg^2>0$, $d=(c'-c)g^2$, $a=\log(1+b)$ and $|z-m|\le d/4$.

For the unitary forward covariant shifts $T_\mu$ with their seams, the spin part of the massless Wilson difference is skew-adjoint. Thus

$$
 K=\operatorname{Re}D_W^\eta(0)
   =\tfrac12\sum_{\mu\ {\rm axes}}(1-T_\mu)^\dagger(1-T_\mu),
 \qquad H_0=K+g^2 1 .
$$

Use counting norms of the sitewise Euclidean spin and color lengths. For $u(x)=|v(x)|$ the forward scalar difference obeys $|\partial_\mu u(x)|\le |[(1-T_\mu)v](x)|$ even on a negative seam, by the reverse triangle inequality. On each periodic line the value of $u^3$ is bounded by its line average plus total variation, denoted $F_\mu$ on that line. Compare with each other point along the line and average the inequalities. In the product of the four line bounds to power $1/3$, exactly three factors depend on each summation coordinate. Successive Hölder with exponents $3,3,3$ therefore gives

$$
 \|u\|_4^{12}\le
 \prod_{\mu\ {\rm axes}}\left(
      \sum_{x_{\ne\mu}\ {\rm lines}}F_\mu(x_{\ne\mu})\right) .
$$

For nonnegative $x,y$, $\tfrac32(x^2+y^2)-(x^2+xy+y^2)=(x-y)^2/2$. Cauchy–Schwarz on each of the two resulting variation sums, and periodicity for the shifted sum, give

$$
 \sum_{x_{\ne\mu}\ {\rm lines}}F_\mu(x_{\ne\mu})
 \le\|u\|_4^2\big(N^{-1}\|u\|_2+3\|\partial_\mu u\|_2\big).
$$

For $u\ne0$ cancel $\|u\|_4^8$, take the fourth root and apply arithmetic–geometric mean. Since $N^{-1}\le g$ eventually,

$$
 \begin{aligned}
 \|v\|_4
 &\le N^{-1}\|u\|_2+\tfrac34\sum_{\mu\ {\rm axes}}\|\partial_\mu u\|_2\\
 &\le g\|v\|_2+\tfrac32
      \left(\sum_{\mu\ {\rm axes}}\|(1-T_\mu)v\|_2^2\right)^{1/2}\\
 &\le\sqrt{1+9/2}\,\|H_0^{1/2}v\|_2 .
 \end{aligned}
$$

The zero vector is immediate. The constant mode is covered by the $g^2$ term. For a complex row $r$ take $L(r)=\min(\|r\|_{4/3},g^{-1}\|r\|_2)$. Duality against $v$ with unit energy norm and $H_0\ge g^2 1$ give

$$
 \|rH_0^{-1/2}\|_2
 =\|H_0^{-1/2}r^\dagger\|_2
 \le\min(\sqrt{11/2}\,\|r\|_{4/3},g^{-1}\|r\|_2)
 \le C_1 L(r).
$$

Apply this inequality to $\bar r$ for $\|H_0^{-1/2}r^T\|_2$. No assumption about conjugating the inverse is needed. The condition $L(r)\le1$ is a union of two compact balls, with the choice made separately for each row. For a Euclidean unit row on at most $k_i$ sites, counting Hölder gives $\|r_i\|_{4/3}\le k_i^{1/4}$, hence the stated product of $\min(k_i^{1/4},g^{-1})$ by multilinearity.

## Similarity and the determinant cost

On the exact bad-box sector $\Omega_S$ let $P_S$ project onto the $n_S$ sites in those boxes. Set $h_0=c'g^2$, $M_S=D_W^\eta(z)+h_0P_S$ and $M_t=M_S-th_0P_S$. For a real axial weight $\phi$ varying by at most $a$ per bond, the forward and backward hopping changes have orthogonal spin projections. Hence the similarity changes the Wilson operator by norm at most $e^a-1=b$. The total perturbation from the real shifted matrix is at most $b+d/4$.

The residual inverse theorem (1) supplies $\|H_0^{1/2} A H_0^{1/2}\|\le C_2$ for $A=e^\phi M_S^{-1}e^{-\phi}$. Its margin follows from the residual lower bound $h_0-2\rho h_0^2$ on the shifted real part plus $2\rho$ times the squared shifted massless operator. In the energy estimate the linear coefficient after absorption is at least

$$
 h_0-2\rho h_0^2-6\rho(cg^2+d/4)^2-(cg^2+d/4)\ge d/2
$$

eventually, since $h_0-cg^2-d/4=3d/4$ and $12\rho(m+cg^2+d/4)\le1$. The trace bound in §3 follows by integrating the diagonal returning-walk estimate against $e^{-u g^2}du$. The term $1/V$ contributes $1/(Vg^2)$ and the term $(1+u)^{-2}$ contributes at most one per site up to the fixed spin-color constant. Hence $\operatorname{Tr}(P_SH_0^{-1}P_S)\le C_3 n_S$.

The determinant $\Delta(t)=\det(1-th_0M_S^{-1}P_S)$ is unchanged in the following order of factors, since $P_S$ commutes with $e^\phi$,

$$
 \begin{aligned}
 U&=H_0^{1/2}e^\phi(1-th_0M_S^{-1}P_S)e^{-\phi}H_0^{-1/2}\\
 &=1-th_0(H_0^{1/2}A H_0^{1/2})(H_0^{-1/2}P_SH_0^{-1/2}).
 \end{aligned}
$$

The last factor is positive. Its trace norm equals $\operatorname{Tr}(P_SH_0^{-1}P_S)$ by cyclicity and $P_S^2=P_S$. For $|t|\le2$ the matrix trace norm therefore satisfies

$$
 \|U-1\|_1\le 2c'C_2 C_3 g^2 n_S=M .
$$

For the decreasing singular values $s_i(U)$, $s_i(U)\le1+s_i(U-1)$. Thus $|\Delta(t)|\le e^M$ and at $\Delta(t)\ne0$,

$$
 \left\|\bigwedge^k U^{-1}\right\|=
 \frac{\prod_{i=1}^{12V-k}s_i(U)}{|\Delta(t)|}
 \le\frac{e^M}{|\Delta(t)|}=Q,\qquad 0\le k\le12V .
$$

This includes the empty product at saturation, and $Q\ge1$. The original spin charge matrix $C$ is unitary and commutes with the spin-independent $H_0$ and the scalar weights. The ordered Wick contraction $G_t=M_t^{-1}C^{-1}$ has the sign of the exponent $-\lambda^T C M_t\lambda/2$ because the two-point contraction is minus the inverse of the skew exponent matrix $-CM_t$. Factoring $M_t=M_S(1-th_0M_S^{-1}P_S)$ gives

$$
 H_0^{1/2}e^\phi G_t e^{-\phi}H_0^{1/2}
   =U^{-1}(H_0^{1/2}A H_0^{1/2})C^{-1}.
$$

Every exterior norm of degree $k$ on the left is at most $Q C_2^k$.

## Both ends of each compression

For $\phi=0$ and a matrix of ordered rows $r_i$, the skew list matrix has entries $r_iG_t r_j^T$. Its determinant uses the exterior product of $r_iH_0^{-1/2}$ on the left and of $H_0^{-1/2}r_j^T$ on the right. Each product is bounded by $C_1^{2h}$ under $L(r_i)\le1$. Squaring the Wick Pfaffian gives

$$
 |\operatorname{Pf}[(r_iG_t r_j^T)_{ij}]|^2
 \le C_1^{4h} Q C_2^{2h}=Q C_5^{2h},\qquad C_5=C_1^2 C_2 .
$$

For two odd groups with nonzero rows at cyclic axis distance at least $s$, choose $\phi$ equal to $a$ times the distance to the second group's axis projection. For a first-group row and a second-group row,

$$
 \begin{aligned}
 r_iG_t r_j^T
 &=(r_i e^{-\phi}H_0^{-1/2})
 (H_0^{1/2}e^\phi G_t e^{-\phi}H_0^{1/2})
 (H_0^{-1/2}e^\phi r_j^T),\\
 L(r_i e^{-\phi})&\le e^{-as},\qquad L(r_j e^\phi)=L(r_j)\le1 .
 \end{aligned}
$$

The weights act on the supported rows before the nonlocal factors. This costs $Q C_5 e^{-as}$ for either orientation by skew transposition. A zero row gives a zero coefficient.

For interpolation parameter $v\in[0,1]$ give each row the sign $\epsilon_i$ of its group and use the two copies with multipliers $\sqrt{(1+v)/2}$ and $\epsilon_i\sqrt{(1-v)/2}$. The bilinear product of multipliers is

$$
 \frac{1+v+\epsilon_i\epsilon_j(1-v)}2
 =\begin{cases}1&\epsilon_i=\epsilon_j,\\ v&\epsilon_i\ne\epsilon_j.\end{cases}
$$

Their squared lengths sum to one at either end. At $\phi=0$ the exterior power of the doubled weighted matrix splits orthogonally into tensor products of degrees $j,k-j$. Its norm is at most $Q^2 C_2^k$ by taking the maximum over these blocks. No spatial sign is commuted through $H_0$. The remaining Pfaffian after deleting one cross pair costs at most $Q C_5^{h-1}$, including $h=1$. At $v=0$ both diagonal skew blocks are odd, so the Pfaffian vanishes. Its derivative has exactly $l(2h-l)$ cross positions for group sizes $l,2h-l$. Integrating from zero to one gives $Q^2 H C_5^h$ with $H=l(2h-l)e^{-as}$. For arbitrary lists take $H=1$ since $Q^{1/2}\le Q^2$. The empty list has Pfaffian one.

## Polynomial restoration and full integral

Fix the field and the list throughout the restoration disk. The undivided Berezin coefficient $f(t)$ at $M_t$ is polynomial, with $f(1)=J_{2h}^\eta(z;r_1,\ldots,r_{2h})$. For $p_{\eta,S}(z)=\operatorname{Pf}(-C M_S)/\operatorname{Pf}(C)$ the vacuum modulus at $t$ equals $|p_{\eta,S}(z)|\,|\Delta(t)|^{1/2}$. Thus

$$
 |\Delta(t)^2 f(t)|
 \le |p_{\eta,S}(z)|H C_5^h e^{2M}|\Delta(t)|^{1/2}
 \le |p_{\eta,S}(z)|H C_5^h e^{5M/2}.
$$

The final bound extends across every zero by continuity. The center value $\Delta(0)=1$ bounds the circular mean of the negative part of $\log|\Delta|$ by $M$. The Poisson kernel at one on radii increasing to two has limiting supremum three. Exterior restoration (2) with power two therefore costs $e^{6M}$, giving

$$
 |f(1)|\le |p_{\eta,S}(z)|H C_5^h e^{17M/2}.
$$

At fixed cutoff the admissible sets of lists are compact, with the support constraint a finite union of closed coordinate restrictions. The supremum is measurable and taken after the fixed-list estimate. The constants are independent of the gauge dependence of the rows. For $G=\Omega_\varnothing$ the cost is one and $p_{\eta,\varnothing}=p_\eta$. Elsewhere $17M/2\le17c'C_2C_3 g n_S$ eventually. Defect cost (1) applies to this fixed coefficient since for each exact sector its shifted comparison uses the same weight on the bad and good events, and $17c'C_2 C_3g$ tends to zero against the fixed probability exponent per site. Consequently for some fixed $\kappa>0$ and $\varepsilon=N^4e^{-\kappa/g^4}$,

$$
 \int_{G^c}\sup_{\rm lists}|J_{2h}^\eta(z)|\,d\mu_{\rm g}
 \le\varepsilon H C_5^h\int_G |p_\eta(z)|\,d\mu_{\rm g}.
$$

Adding $G$ gives (1). At $z=m$ the Pfaffian is positive on $G$ by continuation to positive mass with leading sign $(-1)^{6V}=1$. Defect cost (2) gives $Z_\eta(m)\ge(1-\varepsilon)\int_G p_\eta(m)d\mu_{\rm g}>0$. The normalized cost is at most $(1+\varepsilon)H C_5^h/(1-\varepsilon)\le2H C_5^h$ eventually. This includes $h=0$ and $h=6V$ without a matching factorial.

## Replay and scope

From the repository root,

```sh
set -eo pipefail
rev=56d435318b17aca511e8e66e4885eaf39271857a
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_wilson_residual_local_rows_dec13.py" | python3 -I -B -
for f in "$sub"/check_wilson_{residual_inverse,defect_cost,defect_exterior}_dec13.py; do
    git show "$rev:$f" | python3 -I -B -
done
```

```text
Wilson residual local rows: 15724 exact checks
Wilson residual inverse: 33569 exact checks
Wilson defect cost: 7002 exact checks
Wilson defect exterior: 19241 exact checks
```

The first total splits into 1,116 scalar tests, 10,648 two-copy tests and 3,960 matrix tests. The finite cases exercise scalar inequalities, real interpolation multipliers and a two-dimensional similarity. The complex bilinear contraction, full exterior range and uniformity follow from the calculations above. The per-pair constant is for fixed thresholds and the stated lattice row bounds. The result leaves nonvanishing of the partition throughout the complex disk, the critical mass and a uniform estimate in a renormalized physical test norm open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
