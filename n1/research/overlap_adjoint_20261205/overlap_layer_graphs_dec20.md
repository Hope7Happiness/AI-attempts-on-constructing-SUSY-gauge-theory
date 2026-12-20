# The denominator at a site reflection as a distance between boundary projections

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Use the [layer spectrum (1)–(2)](overlap_layer_spectrum_dec20.md)
at **2ddead67e5300528ac300d3125a0d3c70384d524** and the
[site transfer (1)–(4)](overlap_site_quotient_dec19.md)
with the same Wilson height, charge orientation, antiperiodic
temporal spin and periodic space. Let $A=N^3$, $M=N/2$,
$N=32b$, $b=3^i$. Take $X,Y$ to be two histories between the
same two spatial arrays at $0,M$ with the
[original conditional measure](conditioned_index_sewing.md).
Write $XY$ for their thermal join with $Y$ reflected, and
$XX,YY$ for their doubles. All three joins are admitted.
Set
$$
 d(X,Y)=\tfrac12[\mathcal S(XX)+\mathcal S(YY)]-\mathcal S(XY),
 \qquad
 \mathcal S=\tfrac12\operatorname{Tr}_{\mathbb C}\log(8+|H|).
$$
Only $H$, the Hermitian Wilson matrix with the
[November gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L128-L216),
occurs in this scalar.

## 1. Splitting the two fixed sites in spin

Use the temporal frame of site transfer §2, with
$\gamma_4=\operatorname{diag}(1,-1)$ and $\Gamma=\mathrm{chir}$
interchanging the two spin blocks. The time-diagonal part
of $H$ at $j$ is
$$
 \begin{pmatrix}-Y_j&B_j\\B_j&Y_j\end{pmatrix},
 \qquad
 B_j=\sum_{i\ {\rm spatial\ axes}}[1-(T_i+T_i^\dagger)/2],
 \qquad
 Y_j=\mathrm i\sum_{i\ {\rm spatial\ axes}}
                        \sigma_i(T_i-T_i^\dagger)/2.
$$
The $T_i$ are the adjoint shifts on that slice. The forward hop
goes from the lower block at $j+1$ to the upper at $j$,
with minus the temporal transport, and the backward hop is
its adjoint. Put the seam on the step from $M$ to $M+1$.

Use first the upper block at zero and the lower at $M$,
then the lower at zero and upper at $M$. Each pair of ends
has dimension $12A$. The common off-diagonal block is
$B=\operatorname{diag}(B_0,B_M)$, $0\le B\le6$, and the
first diagonal block is $K=\operatorname{diag}(-Y_0,Y_M)$.
Let $H_X$ be the interior Dirichlet compression on times
$1,\ldots,M-1$, and $L_X$ the map of the first boundary
pair into that interior by the two incident hops. Use the
same definitions for $Y$ in its forward orientation.

For $t>0$, eliminate both interiors in $H_{XY}-\mathrm i t$.
The result on the two boundary pairs is
$$
 \begin{pmatrix}b_X&B\\ B&-b_Y^\dagger\end{pmatrix},
 \qquad b_X=K-\mathrm i t-
             L_X^\dagger(H_X-\mathrm i t)^{-1}L_X .                  \tag{1}
$$
Indeed identify the negative interior at $-j$ with
$\Gamma\gamma_4$ times the forward spinor at $j$.
Its diagonal is negated and the two hops are reversed
and negated. At zero the upper component at $-1$ becomes
minus the lower at $1$. At $M$ the lower at $M+1$ becomes
the upper at $M-1$ and the seam reverses the hop sign.
Thus both couplings on that side acquire the same minus
relative to the forward hops. This also fixes the relative
sign of the two ends inside $b_Y^\dagger$.
All interior inverses exist for $t>0$ and
$\operatorname{Im} b_X\le-t$ as a Hermitian form.

Define $X(t)=B^{1/2}b_X^{-1}B^{1/2}$, and likewise $Y(t)$.
Only inside the next displays write $x=X(t)$, $y=Y(t)$.
Let $W_X=\binom1x(1+x^\dagger x)^{-1/2}$ be the graph
isometry, $P_X=W_XW_X^\dagger$, and
$\Lambda_{YX}=W_Y^\dagger W_X$. All depend on $t$.
Eliminating the two diagonal blocks in (1) gives
$$
 \frac{|\det(H_{XY}-\mathrm i t)|}
 {\sqrt{|\det(H_{XX}-\mathrm i t)\det(H_{YY}-\mathrm i t)|}}
                   =|\det\Lambda_{YX}| .                           \tag{2}
$$
The interior factors cancel in modulus, as do the individual
$\det b$ factors. The remaining numerator is
$|\det(1+y^\dagger x)|$, with the positive self factors
$\det(1+x^\dagger x)$ and $\det(1+y^\dagger y)$ before
taking their geometric mean. This argument includes singular $B$.

For the uniform inverse bound compress the full resolvent
to the two boundary pairs and multiply on each side by
$\operatorname{diag}(B^{1/2},B^{1/2})$. Denote its blocks
by $R_{ij}$. Then
$$
 \begin{aligned}
 O_{XY}
 &=\begin{pmatrix}1-R_{21}&-R_{22}\\R_{11}&R_{12}\end{pmatrix}
   =\binom1x(1+y^\dagger x)^{-1}(1\ \ y^\dagger)
   =W_X\Lambda_{YX}^{-1}W_Y^\dagger,\\
 O_{XX}&=P_X,\qquad
 \|\Lambda_{YX}^{-1}\|=\|O_{XY}\|\le 1+6\sqrt2 .
 \end{aligned}                                                       \tag{3}
$$
For example $R_{11}=x(1-R_{21})$, $R_{21}=y^\dagger R_{11}$,
$R_{12}=-x R_{22}$ and $R_{22}=-y^\dagger(1-R_{12})$
follow from (1). The norm estimate uses the Wilson gap
on $XY$. In particular the projections extend continuously
to $t=0$ by the full doubled resolvents, with no Dirichlet
inverse taken there.

## 2. Exact scalar and two-sided comparison

With $t=8\tan\theta$ we obtain
$$
 \boxed{\begin{aligned}
 d(X,Y)&=\frac1\pi\int_0^{\pi/2}
                    -\log|\det\Lambda_{YX}(8\tan\theta)|\,d\theta,\\
 \tfrac14\|P_X-P_Y\|_{\rm HS}^2
 &\le-\log|\det\Lambda_{YX}|
 \le\tfrac14(1+6\sqrt2)^2\|P_X-P_Y\|_{\rm HS}^2 .
 \end{aligned}}                                                      \tag{4}
$$
In fact each positive pole $t_k=8\tan((k+1/2)\pi/L)$ for
even $L$ contributes one $|\det(H-\mathrm i t_k)|$
to $p(W_0)$ by the partner multiplicity. Therefore its
mixed over geometric self ratio is the product of (2).
Taking minus the log and dividing by $L$, the left side
tends to $d$ by layer spectrum §2. On the right the
singular slots $s$ of $\Lambda_{YX}$ lie in
$[(1+6\sqrt2)^{-1},1]$ by (3). The elementary bounds
$1-s^2\le-2\log s\le(1-s^2)/s^2$ and
$\|P_X-P_Y\|_{\rm HS}^2=2\sum_{s\ {\rm singular\ slots}}(1-s^2)$
give the inequalities. The projections are continuous at
the two endpoints of the angular interval, including the
common limit $\operatorname{diag}(1,0)$ at infinity in (3).
The overlap modulus is continuous by the eigenvalues of
$P_X P_Y P_X$ on the fixed-rank range, bounded away from
zero there. The midpoint sums thus give (4).
In particular $0\le d\le C A$ and $d(X,X)=0$.

## 3. Dependence on plaquette energies

Let $E_j$ be the sum of $1-\operatorname{Tr}(U_f)/2$
over all temporal faces of the join based at $j$.
For the distance $\ell(j)$ from the bond $[j,j+1]$
to the nearer fixed time on the circle, put
$$
             F= A e^{-c N}+
                  \sum_{j\ {\rm times}} e^{-c\ell(j)} E_j .
$$
For a sufficiently small absolute $c>0$,
$$
                 \boxed{d(X,Y)\le C F.}                            \tag{5}
$$

Indeed gauge each history independently from both fixed
slices, leaving the frames there unchanged. Set all
temporal links to identity except at one middle step.
The two doubles use the reflected gauge changes on their
second legs. The boundary matrices in (3) are unchanged.
For a spatial link $j$ steps from the initial boundary in
one such gauge, its difference from that boundary link is
a telescoping sum of temporal plaquette differences.
Each step costs squared adjoint Hilbert–Schmidt norm at most
$C E_f$, by the fundamental chord and the adjoint action by
conjugation. The same argument works from the other end.
On the spatial array at distance $l$ from its assigned end,
the squared Hilbert–Schmidt norm of the doubled stencil
difference is thus at most $C l$ times the sum of the
temporal energies traversed on both histories. At the middle
step use $C A$ for the temporal hops.

Every block of $(H_{XX}-\mathrm i t)^{-1}$ from the fixed
slices to distance $l$ is bounded in operator norm by
$C e^{-c_0 l}$ uniformly for real $t$. Conjugate by the
exponential of $c_0$ times distance from the fixed slices.
Only the temporal hops change and the change is bounded by
$2(e^{c_0}-1)$, which can be chosen below $1/(2\sqrt2)$.
Use the resolvent identity in (3) on $XX,YY$, with the
stencil difference between the two decaying ends. The
triangle inequality and Cauchy–Schwarz with a geometric
weight give
$$
  \sup_{t>0}\|P_X(t)-P_Y(t)\|_{\rm HS}^2\le C F.
$$
Indeed each traversed energy at distance $j$ is charged
at most $C\sum_{l\ge j\ {\rm depths}}(1+l)e^{-c_0 l}$
and the middle cost is exponentially small. This proves (5).

The [finite checks](check_overlap_layer_graphs_dec20.py)
compare the complete determinant and projection formulas
on noncommuting Hermitian stencils including a singular
boundary Laplacian and an interior zero. No assumption on
the physical mixed determinant is used.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
