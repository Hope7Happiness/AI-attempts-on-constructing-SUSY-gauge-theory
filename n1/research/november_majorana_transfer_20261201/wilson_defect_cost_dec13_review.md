# Technical review of the cost of shifted Wilson boxes

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) with the residual inverse estimates as a separate cited input. No blocking, major or minor error found.** I keep the two residual thresholds fixed as in that input. The comparison uses a single fixed shifted density throughout each conditional argument. The original operator may be singular in a nonempty bad sector.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| Direct parent | `3dfd445ff9362171e5d6d579c57a71b1b230ec00` | `066c1261430915840bb87e0420c2c48f8b563eb1` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/eeb6b0cb20e998e8b69a955536d605ec2227b2ef) | `eeb6b0cb20e998e8b69a955536d605ec2227b2ef` | `ff19662a68429e00ba954b8440e1bdef816af209` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` |
| `check_wilson_defect_cost_dec13.py` | `9df6ef8d35628fc1f19fc902c54bcf502840caf0` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `wilson_conditional_cell_dec13.md` | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` |

The three direct references and the seven pinned local Markdown references in their proofs match both the parent and reviewed trees. Only the new proof and its checker differ from the direct parent. I used residual inverse (1)–(3), the conditional residual box bound, and the signed orientation of the shifted winding and pressure notes. The inverse proof has a separate review.

## Parameters and real orientation

Use the periodic compact gauge law $d\mu_{\rm g}=e^{-S_W/g^2}dU$ with product probability Haar $dU$ on the torus of side $N$, $\beta=4/g^2$ and $\beta/\log N$ in a fixed compact positive interval. Fix $0<c<c'<\alpha_*$, with $\alpha_*$ the positive one-loop inverse-propagator coefficient. Take the residual weight $\rho$, box constant $a_0$ and partition from residual boxes, $R=\lfloor a_0/g\rfloor$. The real mass $m$ and complex displacement obey

$$
 m\le m_1=\min(1/2592,1/(24\rho)),\quad
 b=m+cg^2>0,\quad h_0=c'g^2,\quad d=(c'-c)g^2,\quad |z-m|\le d/4 .
$$

Write $\Omega_S$ for the event that the set of bad partition boxes equals $S$, $G=\Omega_\varnothing$, $n_S$ for the number of sites of their union and $P_S$ for the site projection including all spin and color components. Badness uses only internal links, with scalar seam phases removed by a site frame on each box. Thus these events are common to all sixteen real spin signs $\eta$.

With the original skew charge $C$ define $p_{\eta,S}(z)=\operatorname{Pf}(-C[D_W^\eta(z)+h_0P_S])/\operatorname{Pf}(C)$ and $p_\eta=p_{\eta,\varnothing}$. The real signs give the charge transpose, and $P_S^TC=CP_S$. Consequently the numerator is a skew Pfaffian at every complex mass. In dimension $12N^4$,

$$
 p_{\eta,S}(z)^2=\det[D_W^\eta(z)+h_0P_S],\qquad
 [z^{6N^4}]p_{\eta,S}(z)=(-1)^{6N^4}=1 .
$$

For real site masses the Wilson chirality conjugates the operator to its adjoint. The determinant is real and positive for large positive real mass. The monic polynomial $p_{\eta,S}$ is then real and positive on that ray. Its imaginary part on the real axis is a real polynomial vanishing on an interval, hence zero everywhere. This proves reality even on uncovered configurations, which matters for the signed integral.

When every bad box lies in $S$, residual inverse (1) applies with $E=(z-m)1$ since $\|E\|\le d/4<b+d/4$. At a positive real mass the Hermitian part is strictly positive. At a nonpositive center $m$ the inverse proof's lower bound on $D_W^\eta(0)+h_0P_S$ gives, for real $m\le t\le0$ and unit vector $u$,

$$
 \|[D_W^\eta(t)+h_0P_S]u\|
 \ge h_0-4\rho h_0^2+t
 \ge b+d-4\rho h_0^2\ge b+3d/4>0
$$

for sufficiently small $g$. Thus the real Pfaffian stays positive from large mass to $m$ on each covered configuration. No sign claim is needed for complex $z$.

## Fixed conditional weight and (3)

Fix a nonempty $S$ before integrating. Condition on all links except those internal to individual boxes in $S$, leaving even the links between adjacent selected boxes fixed. If any unselected box is bad, both $G$ and $\Omega_S$ are empty on that conditional fiber. Otherwise every possible assignment of the remaining links is covered by $S$. Throughout this fiber $W=|p_{\eta,S}(z)|$ is strictly positive. In particular the shift remains $h_0P_S$ on the good event in this comparison.

Along a unit-speed path of one internal quaternion the derivative of its adjoint rotation has norm at most two by differentiating the left and right factors of conjugation. The two Wilson hops have orthogonal spin projections. The derivative of the matrix has norm at most two and is supported on the two endpoint sites. Let $P$ project onto those sites. Writing the dot for this derivative, Jacobi's identity gives

$$
 \left|\frac{d}{dt}\log W\right|
 \le\frac12\|P[D_W^\eta(z)+h_0P_S]^{-1}P\|_1
             \|\dot D_W^\eta(z)\|\le C_1 .
$$

Here $\|\cdot\|_1$ sums singular values and the last estimate is residual inverse (2) on two sites. It holds at every intermediate assignment. A shortest great circle has length at most $\pi/2$ times the chord. Successive links therefore satisfy the box hypothesis on log variation with a fixed constant. This argument uses only the conditional fiber with all unselected boxes good.

Under this one conditional density let $b_1>0$ be the residual box exponent, decreased if needed for unit weight. Successive conditioning on one selected box at a time is valid because all other bad events are measurable on its exterior. It gives

$$
 \Pr_W(\Omega_S\mid{\rm exterior})\le e^{-b_1 n_S},
 \qquad
 \Pr_W(G\mid{\rm exterior})
 \ge 1-\sum_{B\in S\ {\rm boxes}}e^{-b_1 n_B}
 \ge 1-N^4e^{-b_1R^4}\ge\tfrac12 .
$$

Each box $B$ contains $n_B\ge R^4$ sites. The last step uses $R\ge a_0/(2g)$ and $\log N\le C_2/g^2$ with fixed $C_2$. The common conditional normalizer cancels. Integrating the inequality over exterior links, including the fibers where both sides vanish, proves

$$
 \int_{\Omega_S}|p_{\eta,S}(z)|\,d\mu_{\rm g}
 \le 2e^{-b_1n_S}\int_G |p_{\eta,S}(z)|\,d\mu_{\rm g}.
$$

With unit weight the same union bound gives $G$ positive gauge and Haar measure. On $G$ the empty covering applies, so $p_\eta(m)>0$ and $|p_\eta(z)|>0$.

## Determinant comparisons and singular restoration

For an invertible matrix $D$ and the site projection $P_S$, factor $D$ on the left and split into the range of $P_S$ and its orthogonal complement. The second block column of $1+tD^{-1}P_S$ consists of zero and the identity. Thus

$$
 \det(D+t P_S)=\det D\,
      \det_{\operatorname{ran} P_S}(1+t P_S D^{-1}P_S).
$$

By min–max $s_j(1+T)\le1+s_j(T)$ for decreasing singular values $s_j$. Therefore $|\det(1+T)|\le e^{\|T\|_1}$ even for singular $1+T$. The two choices of invertible factor are as follows.

| Event | Factor $D$ | $t$ | Inverse input |
|---|---|---|---|
| $G$ | $D_W^\eta(z)$ | $h_0$ | Empty covering, compression to $n_S$ sites |
| $\Omega_S$ | $D_W^\eta(z)+h_0P_S$ | $-h_0$ | Covering $S$, compression to $n_S$ sites |

The inverse input bounds $\|P_S D^{-1}P_S\|_1\le C_1' n_S$ in both cases, including the full $12 n_S$ coordinates. Taking square roots gives, with $C_2'=c'C_1'/2$,

$$
 \begin{aligned}
 |p_{\eta,S}(z)|&\le e^{C_2'g^2n_S}|p_\eta(z)|&&\text{on }G,\\
 |p_\eta(z)|&\le e^{C_2'g^2n_S}|p_{\eta,S}(z)|&&\text{on }\Omega_S .
 \end{aligned}
$$

In the second line only the shifted operator is inverted. As an explicit test take identity gauge links, all periodic spin, $m=z=0$. Every box is bad by a nonzero constant trial field, so $P_S=1$. The original operator kills the twelve constant spin and adjoint color vectors. On those vectors $(D_W^\eta(0)+h_0)^{-1}$ acts by $1/h_0$, and the restoring factor $1-h_0(D_W^\eta(0)+h_0)^{-1}$ vanishes exactly. This recovers $p_\eta(0)=0$ with finite shifted inverse.

## Cost summation and signed positivity

For fixed $A>0$ choose $g$ small so $Ag+C_2'g^2\le b_1/2$ and $C_2'g^2\le Ag$. By (3) and the first determinant comparison, the left side of (1) divided by $\int_G|p_\eta(z)|\,d\mu_{\rm g}$ is bounded by

$$
 2\left[\prod_{B\ {\rm partition\ boxes}}(1+e^{-b_1 n_B/2})-1\right]
 \le 2[(1+e^{-b_1R^4/2})^{N^4}-1] .
$$

The quantity $N^4 e^{-b_1R^4/2}$ tends to zero. From $1+x\le e^x$ and $e^x-1\le2x$ on $0\le x\le1$, the last bound is eventually at most

$$
 4N^4\exp[-b_1a_0^4/(32g^4)]\le
 \varepsilon=N^4 e^{-\kappa/g^4},\qquad \kappa=b_1a_0^4/64 .
$$

This proves (1). The reverse comparison costs at most $e^{Agn_S}$. The disjoint sectors exhaust $G^c$, so (1) gives the first line of (2). At real $m$ global reality and positivity on $G$ now imply

$$
 Z_\eta(m)=\int p_\eta(m)\,d\mu_{\rm g}
 \ge\int_G p_\eta(m)\,d\mu_{\rm g}
    -\int_{G^c}|p_\eta(m)|\,d\mu_{\rm g}
 \ge(1-\varepsilon)\int_G p_\eta(m)\,d\mu_{\rm g}>0 .
$$

The estimates are uniform in $m,z$, the sixteen real signs and the selected boxes, including $b$ tending to zero through positive values. The coupling interval and $c,c'$ are fixed. No uniform limit as $c'-c$ tends to zero is supplied. Any fixed finite list of positive costs is covered by taking the largest in (1).

## Pinned replay and limitations

The checker passed 961 determinant checks and 6,041 subset checks. Its determinant examples include singular restored matrices. The subset routine checks product arithmetic. The general conditional bound follows from the common fiber weight and successive conditioning above. As a dependent check, two bad indicators with respective joint weights $1,r/2,r/2,r^2/3$ on $00,10,01,11$ for $0<r<1$ have one-site conditional probabilities $r/(2+r)$ and $2r/(3+2r)$, each below $r$. The joint bad to joint good ratio is $r^2/3$ despite the nonunit odds ratio $4/3$.

```sh
set -eo pipefail
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
rev=eeb6b0cb20e998e8b69a955536d605ec2227b2ef
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_wilson_defect_cost_dec13.py" | python3 -I -B -
```

```text
Wilson defect cost: 7002 exact checks
```

The conclusion concerns the vacuum. It supplies no restoration estimate for inserted sources, relative bound on a difference of nearly equal spin weights, or zero-free complex partition disk.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
