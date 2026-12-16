# Opposite-parity pairs recover the full contact bound from the same separated order

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6
`/root/minor_review`, proof. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.
Keep the thermal half overlap, periodic gauge and spatial spin,
antiperiodic time, positive Majorana exponent and smooth collar of
[the position theorem](visibility.md). All line lists include both
chiralities and all saturation sectors. Use its $A_k$ and
$A_k^{\rm sep}$, with the same $x_b=2/(b+1)$, $N=32b$, $V=N^4$
and massless division $Z_0$.

Use any one of the following edge weights for the minimum tree product,
with the original clipped chord $t$ and $a_N=w(1/N)$,
$$
 w(t)=t^\sigma,\quad 2\le\sigma<4,
 \qquad\text{or}\qquad
 w(t)=t^4(1+\log(1/t))^2 .
$$
For every fixed even $k\ge2$ and all sufficiently large $N$ the
following bounds hold with constants independent of the links,
$$
 \boxed{\displaystyle
 A_k^{\rm sep}\ge c_k x_b^2 V a_N A_{k-2}^{\rm sep},
 \qquad A_k^{\rm sep}\le A_k\le C_k A_k^{\rm sep}.}                 \tag{1}
$$
Both inequalities hold already for the integrands with the physical
powers included. The first is a lower estimate for an unconditioned
sum over assignments, using an extra pair of opposite chiralities.
No lower estimate for a prescribed pair or in a single fixed
chirality assignment is implicit.

## 1. The polar factor has extensive weight between the two site parities

Use the [November Wilson frame, lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
and [overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
With the [adjoint extension §2](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
we have $H=\mathrm{chir}\, H_0$, $H^2=H_0^*H_0\ge1/2$ and
$\|H_0\|\le13$. Let $d=12V$ be the complex dimension and write
$$
 H_0=3-F+G,\qquad
 F=\tfrac12\sum_\mu (T_\mu+T_\mu^*),\qquad
 G=\tfrac12\sum_\mu\gamma_\mu(T_\mu-T_\mu^*).
$$
Here $F^*=F$, $G^*=-G$. The eight directed shifts from any site
have distinct destinations. Each block of either hopping matrix
is one half of a unitary up to sign. Thus the traces of $F,G$
vanish and
$$
 \|F\|_{\rm HS}^2=\|G\|_{\rm HS}^2=2d,\qquad
 \|H_0-3\|_{\rm HS}^2=4d,
$$
where the cross trace is purely imaginary. The unitary
$U=2D-1=H_0(H_0^*H_0)^{-1/2}$ maximizes
$\operatorname{Re}\operatorname{Tr}(W^*H_0)$ over unitary $W$.
Indeed in an eigenbasis of $|H_0|$ each diagonal entry of $W^*U$
has real part at most one. Test $W=\exp(s G)$. The real linear
term from $-G H_0$ is $2d$. In an eigenbasis of $G$ with eigenvalues
$i\lambda$, the diagonal remainder obeys
$|e^{-is\lambda}-1+is\lambda|\le s^2\lambda^2/2$ by two integrations.
Thus at $s=1/13$,
$$
 \operatorname{Re}\operatorname{Tr}(U^*H_0)
 \ge 3d+2ds-13ds^2=3d+d/13.
$$
Write $P$ for multiplication by $(-1)^{x_1+x_2+x_3+x_4}$ in **lattice**
coordinates. Every hop changes parity, including at the seam.
Only the opposite-parity blocks $U_{\rm o}=(U-PUP)/2$ pair with
$H_0-3$. Consequently
$$
 d/13\le \operatorname{Re}\operatorname{Tr}(U_{\rm o}^*(H_0-3))
       \le 2\sqrt d\,\|U_{\rm o}\|_{\rm HS},
 \qquad \|[P,D]\|_{\rm HS}=\|U_{\rm o}\|_{\rm HS}\ge\sqrt d/26.     \tag{2}
$$
This estimates the actual bounded operator on the entire gauge support.

## 2. Two additional slots outside a prescribed list

Fix any ordered list $Y$ of $k-2$ distinct-site fine lines with
$B(Y)>0$. Use the symbols of
[centered minors (1)–(2)](../overlap_adjoint_20261205/overlap_centered_minors_dec15.md).
Thus $K=D^+-(1-EE^*)$, $\Pi=EE^*$ projects onto the full kernel,
and $T$ is the invertible augmented quaternionic matrix of $Y$.
Its quaternionic size is at most $k-2$ by the balance condition,
and $\operatorname{rank}_{\mathbb C}\Pi\le2(k-2)$.
The empty list uses the empty inverse on dimension zero and
$B(\varnothing)=p_0$. If $p_0=0$ there is no positive empty list.

Append a plus coordinate $i$ and a minus coordinate $j$ at new
distinct sites. Permute their row and column to the end. By the
Schur complement,
$$
 B(Y,i,j)=B(Y)\,|(K_{+-}-R)_{ij}|^2,\qquad
 R=(K_{+-}R_-, E_+) T^{-1}
       \binom{R_+^*K_{+-}}{-E_-^*}.
                                                                    \tag{3}
$$
Here $R_+,R_-$ include the old lines. The displayed scalar has
quaternion norm and its complex determinant is that norm squared.
The correction has complex rank at most $2(k-2)$, even if its norm
is large. Extend $R$ to the skew-adjoint matrix $J$ with blocks
$J_{+-}=R$, $J_{-+}=-R^*$ and zero diagonal blocks.

Take a fixed $0<\delta<1/2$ sufficiently small depending on $k$.
Let $Q_\delta$ keep only sites whose clipped chord from each old
site is at least $\delta$, in both chiralities. Write
$d_{\rm lost}=\operatorname{rank}_{\mathbb C}(1-Q_\delta)$.
By the circle chord bound in [tree moments §2](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md),
$$
 d_{\rm lost}\le 12(k-2)(1+N\delta/2)^4 .
$$
Choose $\delta$ small enough and then $N$ large enough that
$12(k-2)+4d_{\rm lost}\le d/(8\cdot26^2)$ and $1/N<\delta$.
Define $L=Q_\delta(K-J)Q_\delta$ for this comparison.
Then $\operatorname{rank}(K-L)\le4(k-2)+2d_{\rm lost}$.
Without any division by the kernel,
$$
 \begin{aligned}
 D[P,K]D
 &=DP(1-\Pi-D)-(1-\Pi-D)PD\\
 &=-[P,D]-DP\Pi+\Pi PD .
 \end{aligned}
$$
It follows that $D[P,L]D+[P,D]$ has rank at most
$12(k-2)+4d_{\rm lost}$. Restrict on the right to its kernel.
Since $\|[P,D]\|\le2$, the complementary directions can carry at
most $4(12(k-2)+4d_{\rm lost})$ of its squared Hilbert–Schmidt
norm, where the operator being estimated is $[P,D]$. With (2)
and $\|D\|\le1$ this gives
$$
 \|[P,L]\|_{\rm HS}^2\ge\|D[P,L]D\|_{\rm HS}^2\ge d/(2\cdot26^2).
$$
The two chiral blocks have equal norms, each quaternionic entry
contributes twice its squared norm to the complex sum, and
opposite site parities give a squared factor four. Therefore
$$
 \sum_{\substack{i,j\ {\rm kept}\\
            {\rm opposite\ site\ parities}}}
           |(K_{+-}-R)_{ij}|^2\ge d/(32\cdot26^2).                   \tag{4}
$$
These parities ensure distinctness of the new sites. None of these
bounds discards a zero mode or requires a lower bound on a nonzero
singular value of $D$.

## 3. Counting the costs

The edge weights are increasing, at most one and obey
$w(\min(1,2t))\le16w(t)$. Deleting a vertex of a minimizing tree
and reconnecting its neighbors to its nearest tree neighbor costs
at most sixteen per replacement edge by the clipped triangle
inequality. First remove $j$, whose shortest edge costs at least
$a_N$. Then remove $i$, whose shortest remaining edge costs at
least $w(\delta)$ when $Y$ is nonempty. Thus
$$
 w_N(Y,i,j)\ge16^{-2k} a_N w(\delta) w_N(Y).
$$
For $Y$ empty this follows from the single edge. Multiply (3) by
this bound, sum (4), and sum over $Y$. Each resulting ordered
tuple has only one specified prefix and final two slots, so there
is no overcounting. This proves the first inequality in (1).

For the second, repeat [the support summation (4)](augment.md)
with $a_N$ per repeated site beyond its first occurrence.
The support expansion coefficient is at most $k16^k$ before
division by $\tau_k$. The two lower-order terms cost $a_N^2$
and $V a_N$, respectively. Thus for each fixed order
$$
 A_k\le C_k(A_k^{\rm sep}+x_b^2 V a_N A_{k-2}).
$$
Induct from $A_0=A_0^{\rm sep}$ and use the lower estimate in (1)
at each step. This proves the claim, only requiring finitely many
thresholds in $N$ for any fixed $k$.

In [the visibility bound (1)](visibility.md) all these edge weights
work. For $t^\sigma$ the inverse shell sum costs at most
$C_\sigma 2^{-(4-\sigma)j}$ at shell $j$, the far lower bound
is unchanged and the coefficient density comparison still uses
$w(t)\ge t^4$. Thus for each even $k$ it suffices to bound the
**same-order separated** tree moment to force the terminal coefficient
to zero at rate $C_k\beta^{-1/220}$. In particular a uniform separated
$C^3$ test bound at that order alone suffices by the cubic weight.
Furthermore at $\sigma=2$ one has $x_b^2 V a_N=(N x_b)^2\ge1$.
One uniform quadratic-tree bound at the highest fixed even order
then bounds every lower even order by (1). A uniform separated
$C^2$ test bound at that highest order suffices for the same reason.
The [critical power estimate](critical_power.md) now rules out both
uniform quadratic tests on the stated sequence. The cubic tree and
logarithmically weighted tree alternatives remain open. In contrast
the later [minimum-distance bound](min_distance.md) excludes the
ordinary separated $C^3$ test from four lines onwards. A full terminal
norm statement requires the fixed grid's entire degree range. No
uniformity in the grid size or completion of C14 follows here.

## Replay

I ran `python3 -I -B check_pairs.py` with Python 3.14.3. It gave
20 rational commutator identities including paired null spaces, 133
Schur identities on real-valued quaternionic block fixtures with the
kernel border shape, and 84 parameter comparisons. The first draft
of the checker reversed a commutator sign and included a test box
below the stipulated $N\delta>1$ threshold. The corrected fixture
uses $-[P,D]$ as in the proof and starts the parameter checks at
$N=32\cdot 3^{16}$. The matrix fixtures test algebra separately from
the Wilson polar estimate. They do not calculate a gauge integral.

Signed by OpenAI Codex GPT-6 `/root/minor_review` under Li Botao.
