# Technical review of the Wilson residual bound in boxes

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1), its joint bound on specified partition boxes, and the deterministic inequality (2), with conditional-cell (3) as a separate input. No blocking, major or minor error found.** The probability estimate requires the stated positive weight with controlled logarithmic variation.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| Direct parent | `f020cd24858a87c4ac65e5b074a88dfc17a95e7d` | `b0c48d754d626b9df40ff8ae6aaec45fd3bc877c` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/914f0ef622b91be4986741b53334eb81a6fcce96) | `914f0ef622b91be4986741b53334eb81a6fcce96` | `b110ec3a44a6bec8b27c46f82c464485bc5240c9` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` |
| `check_wilson_residual_boxes_dec13.py` | `2ff853577c495160b8d6e34d8ba2493064a7a680` |
| `wilson_conditional_cell_dec13.md` | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` |
| `wilson_residual_symbol_dec13.md` | `9651b85ba674f31e42fba0a50e92872f6205a1c5` |

The two local proof pins match the parent and the reviewed revision. The direct diff adds only the proof and its checker. I used the conditional cell statement including the precise free links, the covariant-edge rough-face and scalar variance estimates, the angular note's Wilson action and the residual symbol's normalization.

## Test, constants and order of choices

Let $B$ contain $n_B$ sites. For an adjoint spin and color field $v$, $T_\mu$ denotes the unitary forward shift along axis $\mu$ and $D_0=D_W(0)$ the zero bare mass Wilson operator. The box test is

$$
 \mathcal E_B(v)=\frac12\sum_{(x,\mu)\ {\rm internal\ edges}}
           |(T_\mu v)(x)-v(x)|^2+
      \rho\sum_{x\ {\rm interior\ sites}}|(D_0v)(x)|^2 ,
$$

where interior centers have all eight neighbors inside. A bad box has a vector of norm squared $n_B$ with energy at most $c'g^2n_B$ for coupling $g>0$. The minimum exists on the finite-dimensional compact sphere. The event depends only on internal links.

Use $\alpha_*=2G_0+4I_W$ in the thermal Schur convention, with $G_0,I_W$ the normalized Brillouin integrals of the reciprocal free Laplacian and reciprocal squared Wilson symbol. For $0<c'<\alpha_*$ take $c_1=(c'+\alpha_*)/2$ and use the cell input at $c_1$ to fix $\rho$. The following choices depend only on $c'$ and the fixed symbol,

$$
 \epsilon=\frac{1-c'/c_1}{4},\qquad
 a_0=\frac{\sqrt{1-c'/c_1}}{16\sqrt{c'}},\qquad
 p=2^{-6/\epsilon}.
$$

Then $c_1(1-\epsilon)>c'$, $2p^{\epsilon/3}=1/2$ and

$$
 c_1[1-(\sqrt\epsilon+4\sqrt{c'}a_0)^2]-c'
 =\frac7{16}(c_1-c')>0 .
$$

Fix the log variation constant $C$. Conditional-cell (3) permits a fixed sufficiently large cube side $L$ with the uniform limiting upper probability below $p/2$, followed by a sufficiently small $g$ giving probability at most $p$. This uses the order of limits in that input. With $R=\lfloor a_0/g\rfloor$ one can also ensure $R\ge a_0/(2g)$ and $4L/R\le\epsilon/3$. In particular $N\ge4R$ ensures $N>2L$ as required by the cell estimate. The torus side $N$ can be divided into lengths $R$ and a last length $R+(N\bmod R)<2R$, with at least four intervals per axis.

## Conditional counting without independence

For a positive weight $W$ assume the log variation bound $C\sum_{e\ {\rm internal\ links}}|U_e-V_e|$ when only internal links of $B$ change. Fixing all but the free links of a cube restricts this sum to those free links. They are internal nontree edges with every incident plaquette internal to the cube. Thus the conditional law has the required bound for every fixed tree and exterior. No other cube test uses those free links.

Tile $B$ by disjoint cubes of side $L$ and leave the remainders. Each side loses a fraction at most $L/R$, so at most $4L n_B/R$ sites are omitted. Call a cube failure the conjunction of smoothness and a vector with energy at most $c_1g^2$ times its squared norm, with that vector nonzero. For each fixed collection of $k$ tiled cubes the conditional probability of their joint failure is at most $p^k$. Indeed, on conditioning outside the first cube's free links the remaining indicators are measurable, so the first conditional expectation is at most $p$. Iteration proves the product bound under the original box conditioning.

There are at most $n_B/L^4$ cubes. The event of at least $\epsilon n_B/(3L^4)$ failures has probability at most

$$
 2^{n_B/L^4}p^{\lceil\epsilon n_B/(3L^4)\rceil}
 \le \exp[-(\log2)n_B/L^4].
$$

No product hypothesis on $W$ enters this step.

## Nonsmooth cubes and boundary cost

Write $\delta=\epsilon/(3L^4)$. Each nonsmooth cube has an internal face of quaternion chord above $g^{1/4}$. The witness faces are distinct. With one orientation per face the action of a face $f$ is $2|1-U_f|^2$, so more than $\delta n_B$ such cubes force action at least $2\delta n_B g^{1/2}$ on faces depending on internal links.

I checked the rough-face bound directly. Conditional on the exterior, omit the constant action terms. For $g\le1$ restrict every internal link in the denominator to the chord ball of radius $g$ at the identity. This has normalized Haar mass at least $g^3/(12\pi)$ per link. Indeed the positive hemisphere of the unit quaternion sphere contains the parameter ball $|\operatorname{Im}U|\le g/2$ within that cap, and the Haar density there in these coordinates is at least $1/(2\pi^2)$. There are at most $4n_B$ internal links.

Each internal face has chord at most $4g$ on this set. There are at most $6n_B$ internal faces. A crossing face touching an internal edge has that edge on a transverse boundary layer. Counting its four possible edge axes, three transverse axes and two sides bounds the number by $24n_B/R$. Each such face costs at most eight, for arbitrary exterior links. The total action retained in the denominator is at most $192n_Bg^2+192n_B/R$. The oscillation of $\log W$ on the conditional fiber is at most $8Cn_B$ by the link diameter two.

Consequently the conditional log probability of more than $\delta n_B$ nonsmooth cubes is bounded above by

$$
 n_B\left[-2\delta g^{-3/2}+192+\frac{192}{Rg^2}
                +4\log(12\pi/g^3)+8C\right].
$$

Since $1/(Rg^2)\le2/(a_0g)$, for fixed $C,L,a_0$ this is at most $-\delta n_B g^{-3/2}\le-\delta n_B$ eventually. The estimate is uniform in the exterior and the positive weight.

## Scalar variance and the contradiction

Outside these two exceptional events, the omitted sites comprise at most $4L n_B/R+2\epsilon n_B/3\le\epsilon n_B$ sites. All retained cubes satisfy the strict lower estimate for every nonzero restricted field.

Suppose $B$ is bad. Set $h(x)=|v(x)|$ for its normalized minimizing vector, and let $\bar h$ be the box average. Since $\|h\|^2=n_B$ and $0\le\bar h\le1$,

$$
 \|h-1\|^2=2n_B(1-\bar h)
 \le2n_B(1-\bar h^2)=2\|h-\bar h\|^2.
$$

On an interval of length $m\le2R$ a scalar list $u$ with average $\bar u$ satisfies

$$
 \sum_{i\ {\rm sites}}|u_i-\bar u|^2
 =\frac1{2m}\sum_{i,j\ {\rm ordered\ site\ pairs}}|u_i-u_j|^2
 \le m^2\sum_{i\ {\rm internal\ steps}}|u_{i+1}-u_i|^2 .
$$

The inequality follows by telescoping and Cauchy–Schwarz. In four dimensions the successive departures from the averages along each axis are orthogonal, and preceding averages contract the norm of every later axis difference. The same $4R^2$ bound thus multiplies the sum over all internal edges. For coordinate step $e_\mu$ the reverse triangle inequality and unitarity give

$$
 \begin{aligned}
 \|h-1\|^2
 &\le 8R^2\sum_{(x,\mu)\ {\rm internal\ edges}}
                      |h(x+e_\mu)-h(x)|^2\\
 &\le16R^2\mathcal E_B(v)\le16c'a_0^2 n_B .
 \end{aligned}
$$

On omitted sites the norm of $v$ is therefore bounded by $(\sqrt\epsilon+4\sqrt{c'}a_0)\sqrt{n_B}$. The retained mass is positive by the strict margin above. Each retained edge and each complete interior stencil is an output of the box test, with no duplication. The cube lower bounds give

$$
 \mathcal E_B(v)\ge
 c_1g^2[1-(\sqrt\epsilon+4\sqrt{c'}a_0)^2]n_B>c'g^2 n_B .
$$

This contradicts badness. The sum of the two exceptional probabilities is at most $2\exp[-n_B\min(\delta,(\log2)/L^4)]$. Since $n_B\ge R^4$ diverges, (1) holds with $b=\tfrac12\min(\delta,(\log2)/L^4)$ for sufficiently small $g$. Both $b$ and the upper threshold on $g$ may depend on $C$.

For specified boxes of this partition, all other bad indicators are measurable outside the internal links of any one box. Repeated conditioning using (1) gives $\exp(-b\sum_{B\ {\rm specified\ boxes}}n_B)$ whenever the same weight satisfies the log bound on each box.

## Uniform seam inequality and scope

The scalar seam phases are flat and each box is contractible. A site phase removes them from every internal shift and interior stencil in that box. For any collection $S$ containing all bad boxes let $P_S$ project onto their union, with all spin and color components. For the full Wilson operator at the chosen phases put $K=\operatorname{Re}D_0$. Since its Hermitian part is the half sum of squared covariant differences,

$$
 \begin{aligned}
 \langle v,Kv\rangle+\rho\|D_0v\|^2
 &\ge\sum_{\substack{B\notin S\\{\rm partition\ boxes}}}
             \mathcal E_B(v|_B)
 \ge c'g^2\|(1-P_S)v\|^2 .
 \end{aligned}
$$

Here each restriction uses the local seam frame. Adding $c'g^2\|P_S v\|^2$ proves (2) simultaneously in the phases. The inequality retains $\rho D_0^\dagger D_0$. It does not prove the same lower bound for $K$ alone. The original signed Pfaffian is outside the assumed positive-weight hypothesis. Transfer to that functional requires further work.

## Pinned replay

The checker passed 10,470 tiling checks, 10,461 variance and margin checks, and 12,600 conditional counting checks. The last routine uses a dependent law. These finite arithmetic tests supplement the conditioning and energy arguments. The proof of conditional-cell (3) is a separate review.

```sh
set -eo pipefail
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
rev=914f0ef622b91be4986741b53334eb81a6fcce96
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_wilson_residual_boxes_dec13.py" | python3 -I -B -
```

```text
Wilson residual boxes: 33531 exact checks
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
