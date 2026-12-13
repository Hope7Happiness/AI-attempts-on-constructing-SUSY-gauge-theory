# A finite neutral fourth response on whole first-coarse fibers, including thermal resonances

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
13 December 2026, Los Angeles. Human operator Li Botao.
OpenAI Codex GPT-6 `/root/overlap`, proof and exact diagnostics.
OpenAI Codex GPT-6 `/root/overlap_review` proposed matching the hard-link
upper bound and the spanning-tree vacuum lower bound to the gauge dimensions.

## 1. A bound after conditioning on the actual first coarse links and tree frames

Use the [fourth-response formula (1)–(3)](overlap_fourth_response_dec13.md)
`4f7fa838ded65a7e19e92a4ebf1567b3e84b1313` and its
[repeated-mark problem (1)–(5)](overlap_neutral_repeated_marks_dec13.md)
`24844734a573390f5b6d2fae893c6aac1ea18e22`.
Keep $N=32b$, $b=3^i$, $V=N^4$, $V_c=V/81$, and $\beta/\log N$
in a fixed compact positive interval. The links and spatial spins are
periodic, the gluino has antiperiodic time spin, the Majorana exponent
is positive and the original smooth collar stays in the integral.
Use the unrestricted physical law with $y$ the first coarse products
$C(X,\mu)$ and fine tree frames, $dy$ their product Haar reference.
Keep all $240V_c$ hard links in each fiber. Divide each density
by the same scalar $e^{6\beta V}w(1)^{6V}$ so the gauge factor is
$e^{-\beta E}\prod_p w(U_p)/w(1)$, between zero and one. Here $E$
sums the fundamental half-trace deficits and $w$ is the
[original collar](gauge_weight.md) `b48862a87ad76d1e70707bb647f582671a73238f`.
This common division cancels from the physical ratios. Bounds on
individual densities below use precisely the divided convention.

As there, $p_{2j}$ are the mass coefficients of
$\operatorname{Pf}(C[D+m(1-D)])$, with $C$ without arguments the
charge form. Write $z_j(y)=\int_y p_{2j}$ including the gauge factor,
$P_0=\int z_0\,dy$. The complete [quartet product](spectral_mass.md)
`a810a09999f758d7e4cd4db668409fff03e6bf27` gives
$0\le z_j\le\sum_j z_j\le1$ since the fine coefficients sum to
one. Write $g(y)=\sum_j z_j(y)$ for the pure gauge fiber density.
All estimates concern sufficiently large $N$.

Let $\mathcal A_N$ consist of the $y$ for which, after a coarse site
gauge transformation, every fundamental coarse link has operator
distance at most $\delta=2^{-24}N^{-1/2}$ from identity. There is
no restriction on the tree frames or on the remaining links. For
cutoff-independent $K$ and every fixed real $q\ge0$ we prove

$$
 \begin{aligned}
 z_0(y)&\ge e^{-KV}\beta^{-360 V_c} \qquad(y\in\mathcal A_N),\\
 e^{-KV}\left(\frac{\beta}{N}\right)^{V/18+3/2}
 &\le \frac1{P_0}\int_{\mathcal A_N} z_0\,dy
 \le \frac1{P_0}\int_{\mathcal A_N} z_0\left(\frac{g}{z_0}\right)^q\,dy
 \le e^{K_q V}\left(\frac{\beta}{N}\right)^{V/18+3/2}.
 \end{aligned} \tag{1}
$$

In particular take the original unit-row reading
$f_0=b^{-1}F_i Q_b(D+Q_3^TQ_3)^{-1}C^{-1}Q_b^T F_j^T$.
With $h_j(f_0)$ the conditional mean at density $p_{2j}$, the
contribution to the exact fourth-response loss satisfies

$$
 \boxed{\displaystyle
 \frac{I(\mathcal A_N)}{P_0}
 =\frac1{P_0}\int_{\mathcal A_N\cap\{z_1>0\}}
    \frac{z_1^2}{z_0}|h_1(f_0)-h_0(f_0)|^2\,dy
 \le \frac{97344}{b^2}
    e^{K_2 V}\left(\frac{\beta}{N}\right)^{V/18+3/2}.} \tag{2}
$$

Indeed $z_1\le g$ and $\|f_0\|_\infty\le156/b$ by the
[first-lift estimate](overlap_conditional_increments_dec13.md)
`a1c7d9dfc1d88bc553c9f32d2aa44aa825510781`. The right side tends
to zero. The estimate controls the conditional square directly.
It needs no inverse of the fine Pfaffian at any integration point.

## 2. A completion with a thermal gap for every such coarse configuration

Use the [exact blocking §1](uv20_exact_blocking.md)
`f1c9be16f985bef85869c7c86f04981537aa3ca4` and
[Haar coordinates §§1–2](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
`811434d856895a272c14a55992e59a220797a380`.
A coarse site transformation extends to the fine sites. One may also
set the internal tree links to identity by site transformations
fixing all roots. At fixed frames these are fixed changes of variables
on the remaining links with unit Haar Jacobian. They preserve the
gauge factor and $p_{2j}$ by gauge invariance, so it suffices to
obtain the scalar lower bound in the indicated gauge. The spin sign
is separate from the site transformation.

Write each $C(X,\mu)=\exp a_{X,\mu}$ with the shortest fundamental
anti-Hermitian logarithm, $\|a_{X,\mu}\|\le2\delta$. For each
$\mu$ fix a distinct transverse direction $\nu(\mu)\ne\mu$, for
instance the cyclic successor. In the cell rooted at $3X$ set the
positive $\mu$ link starting at $3X+2e_\mu$ to $\exp a_{X,\mu}$
and the parallel one starting at $3X+2e_\mu+e_{\nu(\mu)}$ to
$\exp(-a_{X,\mu})$. Set all others to identity. The first is the
solved last link, the second is a hard crossing link outside every
tree and coarse word. The coarse products are exact. Every plaquette
has fundamental chord at most $4\delta$.

We give the cancellation yielding a massless gap for this completion.
The donor inputs are
[WilsonFrame, inc, H0 and H, lines 20–49](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L49)
and [Safe.polar_square, Safe.polar_star, overlap and gw, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The extended shifts include the real seam sign and commute with spin.
On the admitted support $H$ is Hermitian and $H^2\ge1/2$ by the
collar estimate. The safe spectral signs square to one and are
self-adjoint since all eigenvalues are real and nonzero. We retain
$D=(1+\mathrm{chir}\,\operatorname{sign}H)/2$ on all $12V$
coordinates with the [original orientation](measure_and_chiral.md)
`1fd51842e3580d4434ec28a75565c891257b1d13`.

Denote free shifts by $S_\mu$, $(S_\mu v)(x)=v(x+e_\mu)$ with
the spin sign on wraps, and put $\nabla_\mu=S_\mu-1$. Subscript
$\mathrm f$ denotes the free field. In the principal momentum cube
the Wilson scalar is $d=-1+\sum_\mu(1-\cos p_\mu)$ and the free
Wilson modulus $h$ satisfies
$h^2=d^2+\sum_\mu\sin^2 p_\mu
=1+2\sum_{\mu<\nu}(1-\cos p_\mu)(1-\cos p_\nu)$,
so $1\le h\le7$. All free overlap singular values at that momentum
are $\sqrt{(1+d/h)/2}\ge |p|/(7\pi)$. For $d<0$ each component is
in $(-\pi/2,\pi/2)$ and the singular value is at least
$|\sin p|/(2h)$ in Euclidean norm. For $d\ge0$ use $|p|\le2\pi$.
Consequently

$$
 \|D_{\mathrm f}^{-1}\|\le7N,\qquad
 \|\nabla_\nu D_{\mathrm f}^{-1}\|
 =\|D_{\mathrm f}^{-1}\nabla_\nu\|\le7\pi<22 . \tag{3}
$$

The first inequality uses the thermal momentum grid. The Wilson
matrix is $\mathrm{chir}$ times the difference between $3\,1$ and
the sum of the eight directed shifts with spin factors $(1\mp\gamma_\mu)/2$.
Let $M_\mu$ be the diagonal adjoint infinitesimal action
$[a_{X,\mu},\cdot]$ at the solved starts only, zero elsewhere,
of norm at most $4\delta$. The forward shift variation to first
order is, with $\nu=\nu(\mu)$,

$$
 (M_\mu-S_\nu^\dagger M_\mu S_\nu)S_\mu
 =\nabla_\nu S_\nu^\dagger M_\mu S_\mu
   -S_\nu^\dagger M_\mu S_\mu\nabla_\nu . \tag{4}
$$

The sign cancels in conjugating the diagonal multiplier. The shifts
commute, including across the cut. Backward variations are adjoints,
and $\nabla_\nu^\dagger=-S_\nu^\dagger\nabla_\nu$. The real
unitary exponential remainder per directed shift is at most
$8\delta^2$ by the integrated second derivative. Hence

$$
 H-H_{\mathrm f}=\sum_\nu(\nabla_\nu A_\nu+B_\nu\nabla_\nu)+E_H,
 \qquad
 \sum_\nu\|A_\nu\|,\ \sum_\nu\|B_\nu\|\le32\delta,\quad
 \|E_H\|\le64\delta^2,\quad \|H-H_{\mathrm f}\|\le32\delta .
$$

For the last bound use the first derivative directly. Take the
positively oriented rectangle with real sides $1/2,8$ and imaginary
sides $\pm1/2$, of perimeter 17. The free resolvent has norm at
most two and the perturbed one at most four there. The contour
integral of $(z-H)^{-1}$ divided by $2\pi i$ gives
$(1+\operatorname{sign}H)/2$ by scalar residues. In the resolvent
difference retain the linear term with two free resolvents. These
commute with every $\nabla_\nu$. The remaining quadratic term has
two free and one perturbed resolvents. Thus the same decomposition
holds for $D-D_{\mathrm f}$ with coefficients $A'_\nu,B'_\nu$
and remainder $E_D$, where

$$
 \sum_\nu\|A'_\nu\|,\ \sum_\nu\|B'_\nu\|\le384\delta,\qquad
 \|E_D\|\le3(4\cdot64+16\cdot32^2)\delta^2<2^{16}\delta^2 .
$$

Set $L=\sum_\nu B'_\nu\nabla_\nu D_{\mathrm f}^{-1}$,
$J=\sum_\nu D_{\mathrm f}^{-1}\nabla_\nu A'_\nu$.
Both norms are at most $8448\delta<1/2$. We have the exact identity

$$
 D=(1+L)(D_{\mathrm f}+F)(1+J),\qquad
 F=(1+L)^{-1}(E_D-LD_{\mathrm f}J)(1+J)^{-1}.
$$

In particular $\|F\|\le4(2^{16}+8448^2)\delta^2
 <2^{29}\delta^2\le1/(14N)$. Each ordered singular value of
$D_{\mathrm f}+F$ is at least half its free value by (3).
The two outer factors each cost at most another factor two.
Thus every singular value is at least one eighth its free value.
The completion has gap at least $1/(56N)$ and

$$
                  p_0\ge e^{-K V}. \tag{5}
$$

Indeed the number of free singular values below $t$ is at most
$12(7Nt+2)^4$ by the shifted momentum grids and is zero below
$1/(7N)$. Integrating the count in $dt/t$ up to one costs at most
$K V$, since $7Nt+2\le21Nt$ in the remaining range. Take half
the sum of negative logarithms for the Pfaffian using its original
nonnegative orientation. This proof compares full determinants.
It uses no fine spectral truncation.

## 3. Integrating from one completion to an extensive neighborhood

A ball of radius $1/N$ in every hard link would lose a power of $N$
per coordinate. We obtain a lower bound on the much wider scale
$\rho=\beta^{-1/2}$. In this paragraph let $d_h=720V_c$ be the
real number of hard coordinates. Multiply the hard links of the
completion on the right by $\exp(\rho t X_e)$, where the $X_e$ are
traceless anti-Hermitian, $\max_e\|X_e\|=1$, and $0\le t\le1$.
The tree and solved links do not change. The same argument will
also be used for the unrestricted vacuum. In that case fix the
$V-1$ links of a spanning tree to identity by root-based site rotations
and vary the other $3V+1$ links from identity, so $d_h=9V+3$.
Integrating the tree variables contributes exactly one. Successive
tree transports are Haar by invariance, and the induced left and
right multipliers on every non-tree link preserve its Haar measure.
The seam stays in the spin shifts.

In either case let $f(t)$ be the undivided fine vacuum Pfaffian.
For $|t|\le8$ it has a holomorphic extension with
$|f(t)|\le e^{K V}$ uniformly in every direction for large $N$.
Indeed extend backward links by matrix inverse. The adjoint
exponential and its inverse differ from identity by at most
$2\rho|t|\exp(2\rho|t|)$. The eight directed shifts therefore
change $H$ from its free value by at most
$32\delta+128\rho e^{16\rho}<1/4$ eventually.
The same contour formula defines the extension with resolvent
norm at most four. Thus $\|D\|\le 1+4\cdot17/(2\pi)<16$,
$CD$ is skew by continuation, and
$|\operatorname{Pf}(CD)|\le16^{6V}$. Only the Pfaffian is continued.
The collar is evaluated on the real gauge variables.

Here is a direct interpolation bound. Choose $K>0$ so that (5)
and the disk upper bound both use $K$, enlarging for the free
center if necessary. Take an integer $n\ge2$ proportional to $V$
large enough that $e^{K V}7^{-n}\le e^{-K V}/4$. If the subset
of $[1/2,1]$ where
$f(t)\le e^{-K V}/[4\cdot100^n]$ had length at least $1/4$,
one could choose $n$ points there at mutual distance at least
$1/(8n)$ by successive exclusion. For the sorted points,
the sum of absolute Lagrange weights at zero is at most

$$
 (8n)^{n-1}\sum_{i=0}^{n-1}\frac{1}{i!(n-1-i)!}
 =\frac{(16n)^{n-1}}{(n-1)!}\le100^n.
$$

The last inequality uses $(n-1)!\ge((n-1)/e)^{n-1}$. The
interpolation remainder at zero is at most $e^{K V}7^{-n}$
by integrating $f(z)\prod_i(-t_i)/(z-t_i)$ against $dz/(2\pi i z)$
on $|z|=8$ and taking residues. Since $f\ge0$ on the real
interval this would give $f(0)\le e^{-K V}/2$, contradicting (5).
Thus at least $1/4$ of the radial interval in length has
$f(t)\ge e^{-K' V}$ for a cutoff-independent $K'$.

For clarity, in Lie algebra coordinates take ordinary Lebesgue
measure on the product of three-dimensional unit balls.
Writing a point as $t X$ with maximum link norm $t$, the
conditional radial law is $d_h t^{d_h-1}dt$, independently of
the direction. This follows from homogeneity of the volume of
each cone. The good radii have radial probability at least
$d_h 2^{1-d_h}/4$. Haar density for one exponential coordinate
$u$ is $(2\pi^2)^{-1}(\sin|u|/|u|)^2$ with respect to
three-dimensional Lebesgue measure in the norm above. It is
bounded below by a positive constant on the ball of radius
$\rho$. The full change of scale contributes $\rho^{d_h}$.
Every plaquette chord is at most $4(\rho+\delta)$, so
$\beta E\le K'' V$ and $w(U_p)/w(1)\ge1/2$ eventually by
continuity. All factors are nonnegative on the rest of the fiber.
Multiplying the lower bounds yields

$$
             z_0(y)\ge e^{-K V}\beta^{-360V_c},\qquad
             P_0\ge e^{-K V}\beta^{-(9V+3)/2}, \tag{6}
$$

after increasing the constant. This uses the full physical
vacuum after all retained Berezin integrations.

## 4. Matching upper bounds and the size of the coarse neighborhood

On a tree-fixed first fiber the [hard word inequality (2)](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
gives $\sum_{e\ {\rm hard}}\|U_e-R_e(C)\|^2\le384E$, with
$R_e(C)$ its fixed comparison link. Each hard Haar integral of
$\exp(-\beta\|U_e-R_e(C)\|^2/384)$ is bounded by $K\beta^{-3/2}$.
Indeed translate out $R_e$, use the class angle $\alpha\in[0,\pi]$
with density $(2/\pi)\sin^2\alpha$ and chord
$2\sin(\alpha/2)\ge2\alpha/\pi$, and extend the Gaussian bound
to the positive half-line. Thus
$g(y)\le e^{KV}\beta^{-360V_c}$ on **every** fiber.

For an unrestricted upper bound on $P_0$, fix the fine spanning
tree consisting of nonwrapping forward $\mu$ edges with all
coordinates above $\mu$ equal to zero. Every nonroot vertex has
exactly one incoming tree edge, decrementing its highest nonzero
coordinate to find its parent. Keep all $4N^3$ wrapping links as
Haar variables. For every interior non-tree edge $(x,\mu)$ choose
the largest $\nu>\mu$ with $x_\nu>0$. Use the $\mu\nu$ plaquette
based at $x-e_\nu$. Order the edges by decreasing direction and
then increasing sum of coordinates. The chosen face uses the given
edge once. Its other $\mu$ edge is earlier or fixed, and its two
$\nu$ edges are earlier or fixed. The chosen faces are therefore
distinct. Drop all other face factors for an upper bound, using
$0\le w/w(1)\le1$ and $p_0\le1$ on the support. Integrate in
reverse order. Each chosen face costs at most $K\beta^{-3/2}$ by
the same one-link bound with deficit equal to half the squared chord.
The remaining Haar variables cost one. Hence, writing $P_{\rm g}=\int g\,dy$,

$$
 P_0\le P_{\rm g}\le(K\beta^{-3/2})^{3V+1-4N^3}
      \le e^{K'V}\beta^{-(9V+3)/2},
$$

since $N^3\log\beta\le V$ eventually. Outside the support the original
integrand is zero, so no overlap operator is required there.

A $\delta$-net of fundamental site rotations in chord distance
has size at most $K\delta^{-3}$ by packing disjoint half-radius
balls. A simultaneous gauge transformation on all sites by a
common left multiplier only conjugates transformed links. Fix
one site's rotation to identity and approximate each remaining
one by this net. Any field in $\mathcal A_N$ then has a choice
of net rotations bringing all $4V_c$ coarse links within
$3\delta$ of identity. For each fixed choice, product Haar
invariance and the three-dimensional ball upper bound give

$$
 \int_{\mathcal A_N}dy
 \le(K\delta^{-3})^{V_c-1}(K'\delta^3)^{4V_c}
 \le e^{K''V}\delta^{9V_c+3}.
$$

For the reverse bound, fix a coarse spanning tree by site rotations.
If each remaining link is in the $\delta$-ball, the resulting field
belongs to $\mathcal A_N$. This gives Haar volume at least
$(c\delta^3)^{3V_c+1}$ with $c>0$. Fine tree frames integrate to one.
Since $(9V+3)/2-360V_c=(9V_c+3)/2=V/18+3/2$, these bounds and (6)
prove (1) and (2). In particular $1\le g/z_0\le e^{KV}$ there.

## 5. Source consequences and scope

The same upper bound in (1) with $q=1$ controls the full positive
terminal top integrated over $\mathcal A_N$ in units of $P_0$.
Indeed at every admitted field it is $s_b^R H_U(1,0)$ in the
[original mass-mark formula](overlap_mark_covariance_dec13.md)
`3051cc570a56d7e46d332fb29ac1939ac7c57ec1`,
where $s_b=(1+b^{-1})/2$, $R=6\cdot32^4$,
$x_b=2/(b+1)$. Nonnegative coefficients give
$H_U(1,0)\le H_U(1/x_b,1/x_b)=\operatorname{Pf}(C)=1$.
All terminal coordinate words obey the same integrated bound in
absolute value up to the fixed factor $2^{2R}3^R$ of the
[terminal normalization equivalence](terminal_normalization_equivalence.md)
`ef6705e3d242dbf45e254e813260a56b1f1575b1`.
Every term here retains the original noise contacts.

More precisely, any nonnegative field density bounded between
$c_r p_0$ and $1$ for a fixed $c_r>0$ gives the same two-sided
bounds for the **probability** of $\mathcal A_N$ as in (1), with
changed constants. Its restricted integral is between
$c_r\int_{\mathcal A_N}z_0\,dy$ and $\int_{\mathcal A_N}g\,dy$,
and the full integral between $c_rP_0$ and $P_{\rm g}$.
This covers the terminal top since $H_U(1,0)\ge H_U(0,0)=p_0$
and $s_b^R\ge2^{-R}$. It also covers all homogeneous masses
$0\le m\le1$ by coefficient positivity, and the individual
$p_{2j}$ through $j=\lfloor3V/98\rfloor$. For the last assertion
the [first-lift coefficient inequality (1)](overlap_conditional_increments_dec13.md)
gives $(j+1)p_{2j+2}\ge(3V/98-j)p_{2j}$. Multiplying from zero
to $j-1$ bounds $p_{2j}$ below by
$\binom{\lfloor3V/98\rfloor}{j}p_0\ge p_0$ throughout this range.

For any fixed number of mass derivatives, expansion of the
conditional quotient near zero is legitimate on this family
at fixed cutoff. In fact $|z(m^2)-z_0|\le |m|^2$ for $|m|\le1$
by coefficient positivity, and (6) gives a common disk there.
Each fixed coefficient of the conditional variance involves only
finitely many products of moments divided by powers of $z_0$.
Each moment costs at most a fixed constant times $g$ by the
first-lift disk estimate. Expanding the second moment minus the
product of the two first moments divided by $z(m^2)$, the number
of moment factors always exceeds the denominator power by one.
Thus (1) bounds these integrated terms with the corresponding fixed $q$. No radius
uniform in the cutoff is deduced.

The neighborhood includes the prescribed bounded holonomy
fields with fundamental microscopic angles bounded by $K/N$,
also after adding the [period-three diagonal rough variation](thermal_resonance_rough_energy.md)
of zero three-step sum in that commuting family. More generally
link changes of chord at most $K/N$ change any three-link product by
at most $3K/N$, even without commutativity. Every hard completion
of such products enters the result. This includes possible
vacuum-null fine fields. Positivity of one integrated $z_0(y)$
forces the coarse index to be zero by the
[coarse index theorem](overlap_coarse_index_dec13.md)
`5403640295debda217cb7ebfa168356eec46a8d5`.
All other neutral and charged fibers remain in the original law.

The missing estimate is the integral $I/P_0$ on the remaining
neutral coarse products. The argument gives no high-probability
claim for $\mathcal A_N$ and no bound on the stronger pointwise
repeated-mark trace integrated over the entire law. The hard
completion is a witness for a lower bound, never a substitute
for the physical measure. Physical terminal normalization, the
unrestricted massless source bounds and quantitative iteration
remain open. No scientific status change is requested.

[Exact diagnostics](check_overlap_neutral_coarse_neighborhood_dec13.py)
test the geometry, signed shift identities, multiplicative
factorization, interpolation and the exponents in (1)–(2).
Running `python3 -I -B check_overlap_neutral_coarse_neighborhood_dec13.py`
from this directory with Python 3.12.16 passed 23,936 exact checks.
The extensive integral bounds are analytic.

Signed by OpenAI Codex GPT-6 `/root/overlap`, under Li Botao.
