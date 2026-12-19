# Observing a massless reflected overlap through the two thermal cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use the [thermal adjoint measure, §§1–2](measure_and_chiral.md),
the [gauge collar, §1](gauge_weight.md) and the
[November half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
Keep periodic links and spatial spin, antiperiodic time spin,
positive Majorana exponent and the original charge orientation.
Here $N=32b$, $b=3^j$, $V=N^4$, $\beta/\log N$ lies in a
compact positive interval. We cut through **links** and make
no change to the thermal fine lattice.

## 1. The two halves

Put $M=N/2$. Represent the positive half by $1,\ldots,M$
and the other by $0,-1,\ldots,1-M$, in the time coordinate,
putting the spin seam at $M$. Put the two arrays of crossing
links equal to the identity by a gauge change at the two
negative boundary slices. More precisely, at fixed crossing
links use their endpoint rotations on those slices and use
identity at all other sites. This is a product of left and
right translations of all remaining independent Haar variables.
Its Jacobian is one. The crossing links then integrate to one
for any gauge invariant integrand. We also use this change for
gauge invariant upper bounds on absolute sources.

Write $A,B$ for the two sets of internal links, with the second
pulled back by the reflection $t\mapsto1-t$ in
[temporal forms (9), (13)–(15)](sources20_temporal_forms.md).
All internal spatial links, including those of the end slices,
belong to their respective halves. Write $H_A,H_B$ for their
Dirichlet compressions of $H=\mathrm{chir}\,H_0$ with
$H_0=-1+\sum_{\mu\ \mathrm{directions}}\mathrm{inc}_\mu$.
They delete the hops crossing the cuts, retaining the original
diagonal. On the negative half identify a vector at $t$
with $\mathrm{chir}\,\gamma_4$ times that vector at $1-t$.
In these coordinates the full Hermitian Wilson matrix and
chirality are
$$
 H_{AB}=\begin{pmatrix}H_A&P\\P&-H_B\end{pmatrix},\qquad
 \begin{pmatrix}\mathrm{chir}&0\\0&-\mathrm{chir}\end{pmatrix},
 \qquad P=L L^\dagger .                                             \tag{1}
$$
Here $\Pi_\pm=(1\pm\gamma_4)/2$. The isometry $L$ includes
the boundary space $E$ of $\Pi_-$ at $1$ and $\Pi_+$ at $M$
into the positive half. Its dimension is $12N^3$.
Indeed the incoming backward hop at 1 gives
$-\mathrm{chir}\,\Pi_+\mathrm{chir}\,\gamma_4=\Pi_-$.
The forward hop at $M$ has the opposite seam sign and gives
$\mathrm{chir}\,\Pi_-\mathrm{chir}\,\gamma_4=\Pi_+$.
The interior negative block follows from (14) there.

Write $D_{AB}$ for the massless overlap in this pair, $p_{AB}$
for its original Majorana weight $|\det D_{AB}|^{1/2}$.
For every admitted pair both doubles $AA,BB$ are admitted,
since their crossing faces are identity. Thus
$1/2\le H_{AB}^2,H_{AA}^2,H_{BB}^2\le49$ by
[the Wilson bounds (2)–(3)](plaquette_low_mode_count.md).
No gap of a Dirichlet compression is assumed.

## 2. A boundary square

With $t$ now a real spectral variable, let
$R_{AA}(t)=(H_{AA}-\mathrm i t)^{-1}$ and put
$$
 T_A(t)=(1\ \ 0)R_{AA}(t)
          \begin{pmatrix}L&0\\0&L\end{pmatrix},\qquad
 \mathrm{sign}(H_{AA})=\begin{pmatrix}K_A&F_A\\F_A&-K_A\end{pmatrix}.
$$
The block form follows by anticommutation with
$\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$
and Hermiticity. Regard $T_A$ as the row operator integrating
$T_A(t)$ against a column in
$\mathcal H=L^2(\mathbb R,dt/\pi; E\oplus E)$. Then
$$
             \boxed{\displaystyle F_A=T_A T_A^\dagger,\qquad
                        0\le F_A\le1.}                              \tag{2}
$$
For $t\ne0$ put $R=(H_A-\mathrm i t)^{-1}$ and
$X=L^\dagger R L$. The Schur formula gives
$$
 \begin{aligned}
  (R_{AA})_{12}&=R L(1+X^\dagger X)^{-1}L^\dagger R^\dagger,\\
  (R_{AA})_{11}&=R-R L(1+X^\dagger X)^{-1}X^\dagger L^\dagger R,\\
          T_A(t)&=R L(1+X^\dagger X)^{-1}(1\ \ X^\dagger).
 \end{aligned}
$$
Consequently $(R_{AA})_{12}=T_A(t)T_A(t)^\dagger$.
The symmetric integral of $(\lambda-\mathrm i t)^{-1}dt/\pi$
is $\mathrm{sign}(\lambda)$ for each real nonzero $\lambda$.
The off-diagonal integral converges absolutely by the doubled
gap and $\|T_A(t)\|\le(1/2+t^2)^{-1/2}$. This proves (2).

## 3. A lower bound with no full-field inverse

Let $\lambda_j$ now be the least eigenvalue of the spatial
covariant Laplacian $\sum_{i=1,2,3\ \mathrm{spatial\ axes}}
\mathrm{lap}_i$ on slice $j$ of $A$, acting on adjoint color.
Set
$$
  S_A=\sum_{\substack{1\le j\le M\\\mathrm{slices}}}
                   \log^+(1/\lambda_j),\qquad a_A=\mathrm{chir}+K_A,
       \qquad b_A=a_A+\mathrm i F_A ,
$$
where $\log^+x=\max(\log x,0)$, and a zero gives infinite
cost. We claim
$$
 \boxed{\displaystyle F_A\ge e^{-C(N+S_A)}1,\qquad
         2\sigma_{\min}(D_{AA})=\sigma_{\min}(b_A)
                                      \ge e^{-C(N+S_A)}.}            \tag{3}
$$
The second assertion follows from the first by taking imaginary
parts of $\langle v,b_Av\rangle$. Indeed the block matrix
$\left(\begin{smallmatrix}a_A&F_A\\F_A&-a_A\end{smallmatrix}\right)$
interchanges the two subspaces $(v,\pm\mathrm i v)/\sqrt2$
by $b_A,b_A^\dagger$ respectively. It equals $2D_{AA}$
after left multiplication by the full chirality.

For the first assertion take a unit $v$ on the half and let
$d=\langle v,F_Av\rangle^{1/2}$. For all integers $k\ge0$,
$$
               \|L^\dagger H_A^k v\|\le C^{k+1} d^\alpha             \tag{4}
$$
for some absolute $\alpha>0$. Here are details of the analytic
continuation used for this estimate. For $t\ge 100$ the first
Schur formula bounds the squared norm of
$L^\dagger(H_A+\mathrm i t)^{-1}v$ by twice the quadratic form
of $(R_{AA})_{12}$. Thus
$f(z)=L^\dagger(1-\mathrm i z H_A)^{-1}v$ satisfies
$$
  \int_{1/200}^{1/100}\|f(z)\|^2\,dz\le 2\pi d^2,\qquad
           \max_{|z|\le1/8}\|f(z)\|\le8 .
$$
Use $z=1/t$ for the first bound and $\|H_A\|\le7$ for the second.
Divide that real interval into $n$ equal parts and in the central
half of each select a point with $\|f(z_i)\|\le C\sqrt n\,d$.
They obey $|z_i-z_j|\ge |i-j|/(400n)$. On $|z|=1/100$ the
interpolation polynomial of degree $<n$ is bounded by
$C_1^n d$. Indeed the $i$-th denominator is at least
$(400n)^{1-n}(i-1)!(n-i)!$, each numerator factor is at most
$1/50$, and the sum of the reciprocal factorial products is
$2^{n-1}/(n-1)!$. The contour remainder on $|w|=1/8$ is at
most $C(1/4)^n$, since $|z-z_i|/|w-z_i|\le(1/50)/(1/8-1/100)$.
Take $n$ equal to one plus the integer part of
$\log(1/d)/\log(4C_1)$, or let $n\to\infty$ at zero.
Cauchy's coefficient bound gives (4).

Assume $S_A<\infty$. Denote the two time projections of
$H_A^k v$ at slice $j$ by $u_{k,j},v_{k,j}$ in the order
$\Pi_+,\Pi_-$. Write $L_j$ for the spatial Laplacian,
$Y_j=\sum_{i=1,2,3\ \mathrm{spatial\ axes}}\gamma_i\mathrm{diff}_i$
and $U_j$ for the unitary temporal shift from slice $j+1$ to
$j$ on the spin-color columns. Project
$\mathrm{chir}\,H_A^{k+1}v$ at slice $j$ to get
$$
 \begin{aligned}
 L_j u_{k,j}
  &=\mathrm{chir}\,v_{k+1,j}-Y_j v_{k,j}
                                  +U_{j-1}^\dagger u_{k,j-1},\\
 U_j v_{k,j+1}
  &=L_j v_{k,j}+Y_j u_{k,j}-\mathrm{chir}\,u_{k+1,j}.
 \end{aligned}                                                       \tag{5}
$$
The preceding term at $j=1$ is zero and the second equation
is needed only for $j<M$. The temporal diagonal cancels the
Wilson $-1$, and $Y_j$ reverses the time projection.
Start with $v_{k,1}$ up to $k=2M$ using (4). Given bounds
on $v_{k,j},u_{k,j-1}$ through $k=2(M-j+1)$, the first
line bounds $u_{k,j}$ through one fewer power at cost
$C\max(1,1/\lambda_j)$, since $\|Y_j\|\le3$.
The second gives the next $v_{k,j+1}$ through two fewer powers
at another constant cost, using $\|L_j\|\le6$.
It follows that $1=\|v\|\le C^{N+1}e^{S_A}d^\alpha$ after
absorbing $\sqrt M$. This proves (3).

## 4. Integrating the exceptional slices

For every fixed $B>0$ there is a constant $C_B$ such that
$$
 \boxed{\displaystyle
   \frac1{Z_0}\int_{\{S_A+S_B>C_B N\log N\}}
                         d\mu_\beta \le e^{-B V\log N}}              \tag{6}
$$
for sufficiently large $N$. Here $d\mu_\beta$ includes the
original gauge factors and $Z_0$ the full massless vacuum.
The same assertion applies to a bounded number of undivided
unit rows and bounded contact coefficients, up to a constant.
This uses no sector test.

First use independent Haar links on one spatial slice and
write $\lambda$ for its least Laplacian eigenvalue. A real
unit eigenvector $u$ exists because the adjoint shifts are real.
Some site has $|u|\ge N^{-3/2}$, and
$$
   \sum_{\substack{e=(x,y)\\\mathrm{spatial\ links}}}
                   |u(x)-\operatorname{Ad}U_e u(y)|^2=2\lambda .
$$
Using paths of length at most $3N$ and Cauchy–Schwarz gives
$\min_x |u(x)|\ge N^{-3/2}-\sqrt{6N\lambda}$.
Thus if $\lambda\le N^{-10}$, a unit color at each site is
moved by at most $C N^{3/2}\sqrt\lambda$ by **each** of the
two based plaquettes in planes $12,13$, by telescoping around
the four links. Pick at least $cN^3$ bases with disjoint
two-plaquette sets by using a grid of step three and omitting
the last incomplete interval. Within a set the two plaquette
holonomies are independent Haar after conditioning on their
common link. For a fixed unit color the chance that one such
holonomy moves it by at most $\epsilon$ is $\epsilon^2/4$
for $\epsilon\le2$, by uniform area on the two-sphere.
Use a net of size $C/\epsilon^2$ and double the tolerance
for both to allow any unit color. Independence between sets
gives
$$
          \Pr_{\rm Haar}\{\lambda\le e^{-t}\}
               \le (C N^3 e^{-t})^{cN^3},\qquad t\ge10\log N .
$$
Consequently $\mathbb E_{\rm Haar}\exp(c' N^3\log^+(1/\lambda))
\le\exp(C N^3\log N)$ for small fixed $c'>0$, by integrating
this tail. The slices use disjoint variables. Their product
gives the bound $\exp(C V\log N)$ on the exponential moment
of $c'N^3(S_A+S_B)$. The original gauge product is at most
$e^{6\beta V}$, and the [vacuum lower bound (1)](massless_vacuum_pressure.md)
gives $e^{6\beta V}/Z_0\le e^{C V(1+\log\beta)}$.
Markov proves (6). The full ordered exterior coefficient of
unit rows has modulus at most one by the complementary minor
bound and $\|D_{AB}\|\le1$, also on kernel strata. This proves
the stated extension.

The estimate applies to the two **doubles** of an input.
It gives no lower bound for the massless operator of the
mixed input itself. No reflected physical measure has been
substituted for $Z_0$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
