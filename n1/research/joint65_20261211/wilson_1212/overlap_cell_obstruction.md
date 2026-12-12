# Thermal overlap obstruction with a Wilson gap in every elementary cell

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14. Li Botao, operator. ChatGPT GPT-6 /root/wilson,
derivation on main e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
The question is whether the local Wilson energy in
[vacuum_zero.md](vacuum_zero.md) suffices to control the massless
overlap inverse. We strengthen the
[in-range example](../../overlap_adjoint_20261205/in_range_thermal_zero_modes.md)
by imposing a strictly positive lower bound of order $1/\beta$ in
**every** two-site-per-axis cube, simultaneously with a detected zero.
Use the [Pauli and adjoint conventions](../../overlap_adjoint_20261205/nonabelian_constant_quartet_seed.md),
[gauge weight](../../overlap_adjoint_20261205/gauge_weight.md),
[Majorana measure](../../overlap_adjoint_20261205/measure_and_chiral.md)
and [physical average](../../overlap_adjoint_20261205/uv20_exact_blocking.md).

Let $N=32b,\ b=3^j,\ \beta=4\log N/K_0$, fixed $K_0>0$.
Put $h=(12/\beta)^{1/4}$, take $\tau$ nearest to $h$ among odd multiples
of $\pi/N$ and choose $\alpha$ in $(h-h^2,h+h^2)$. Take constant links
$$
 U_1=e^{i\alpha T_1},\qquad U_2=e^{i\alpha T_2},\qquad
 U_3=1,\qquad U_4=e^{i\tau T_3},\qquad T_i=\sigma_i/2.
$$
For an oriented plaquette from any corner write $u,v$ for the two distinct
color axes of its active directions and $\theta_i,\theta_j$ for the
signed angles, $s_i=\sin(\theta_i/2),\ c_i=\cos(\theta_i/2)$, likewise
for $j$. In coordinates $q_0+i\mathbf q\cdot\sigma$, multiplication
$(a,x)(b,y)=(ab-x\cdot y,ay+bx-x\times y)$ gives the commutator
$$
 q_0=1-2s_i^2s_j^2,\qquad
 \mathbf q=2s_i s_j(c_i s_j u-s_i c_j v-c_i c_j u\times v).
$$
All plaquettes have chord at most $2h^2$ eventually, hence lie strictly
in the positive collar. The three active planes give
$$
 \frac{\beta S_W}{4N^4}=2\beta\left(\sin^4(\alpha/2)
  +2\sin^2(\alpha/2)\sin^2(\tau/2)\right)
 \longrightarrow 2\cdot12\cdot3/16=9/2
$$
uniformly since $|\tau-h|\le\pi/N$.

On each translated cube with 16 vertices let $\lambda_2$ minimize
$\frac12\sum_{xy}\|f(x)-\operatorname{Ad}(U_{xy})f(y)\|^2$ on unit
color fields, internal undirected edges counted once. A thermal seam
on this cube is removable by vertex signs. Take a real minimizer and
a vertex maximizing its norm, at least $1/4$. For its unit direction
$n$ some active plaquette from this vertex has
$|(u\times v)\times n|\ge\sqrt{2/3}>3/4$ since the three normals are
orthonormal. The bracket in $\mathbf q$ differs from $-u\times v$ by
at most $2h+2h^2<1/4$ eventually, and $|s_i|,|s_j|\ge h/8$. Hence
$$
 \|(1-\operatorname{Ad}(U_p))n\|=2|\mathbf q\times n|
 \ge h^2/32,\qquad h^2/128\le\sqrt{4\cdot2\lambda_2},
 \qquad \lambda_2\ge2^{-17} h^4.
$$
The middle inequality telescopes the four transported edge differences.
Each edge belongs to eight cubes and each site to sixteen. Thus even the
global thermal covariant Laplacian with the same factor $1/2$ is bounded
below by $2^{-16}h^4$.

For the [kernel](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L50)
write $T_\mu^{\rm shift}$ for the forward thermal adjoint shift.
In either chirality take spin up, color $v=(T_1+iT_2)/\sqrt2$ and
wave $e^{-i\tau x_4}$. Its temporal boundary sign is $-1$ and
$J_3v=v$ for $J_i=[T_i,\cdot]$, hence shifts 3 and 4 act by one.
For $i=1,2$ the shift is
$1+i\sin\alpha\,J_i-(1-\cos\alpha)J_i^2$.
Since $\sigma_2\uparrow=i\downarrow$ and $(J_1+iJ_2)v=0$,
the spatial gamma difference vanishes. Also
$(J_1^2+J_2^2)v=(2-J_3^2)v=v$. The kernel before chirality multiplication
therefore acts by $-1+(1-\cos\alpha)=-\cos\alpha<0$.
On this vector the polarity of $H$ is minus chirality, so the
[half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63)
$D$ vanishes. Spin down with conjugate wave and conjugate color also
works, giving at least four zeros.

As in the in-range example, $D+tQ_b^*Q_b$, $t=1/(bc_b)>0$,
has kernel $\ker D\cap\ker Q_b$ by $\operatorname{Re} D=D^*D$.
At $\alpha=0$ the only zeros have zero shifted momentum in all
directions, by the free symbol in each color weight. These are eight
covariantly constant charged spinors, detected isometrically by the
transported average. The determinant of this lift is analytic from
$\alpha=0$ through $h+h^2$ by the admitted kernel gap and finite tree
transports. Choose $\alpha$ in the specified interval off its isolated
zeros. The oriented physical top density $T_b$ is then positive at a
vacuum zero. Indeed the lift Pfaffian has the positive orientation
by adding any positive scalar mass, continuing to the identity, then
removing the mass. The path decreases $\alpha$ to zero then $\tau$ to
zero inside the collar. The same argument gives nonnegativity of the
vacuum Pfaffian, analytic on this open component and strictly positive
at the free thermal identity. Hence there are arbitrarily close fields
with positive vacuum density.

For every fixed $\delta>0$ and all sufficiently large cutoffs, on
$$
 \lambda_2>2^{-18}h^4\ \text{in all cubes},\qquad
 |\beta S_W/(4N^4)-9/2|<\delta,
$$
$T_b/\operatorname{Pf}(CD)$ has infinite essential supremum under the
physical vacuum. Every finite threshold is exceeded on an open set of
positive vacuum weight by continuity. This defeats pointwise transfer
of the Wilson cell argument. No quantitative weight or failure of an
integrated estimate follows. The companion check verifies the spin,
color and quaternion algebra only.

