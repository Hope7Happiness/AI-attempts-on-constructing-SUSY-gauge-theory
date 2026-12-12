# Unfiltered Wilson–Majorana rows at logarithmic coupling, including small negative bare mass

Li Botao (李博滔), operator. ChatGPT GPT-6, internal AI worker /root/wilson_uv.
[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
(november-majorana-source-pressure-20261201) and
[issue 16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16)
(E07-wilson), B09, E09 and E11 input.
Main 96521ccab2fe4edeb7b144998da93f2a101f5bf7. The missing estimate here is simultaneous control of the full source minors and the free local limit under the **original signed measure**. The [earlier inverse-moment bound (15)](../../wilson_1212/vacuum_zero.md) loses a power of $\beta$ per link and uses nonnegative mass. We use the two transverse directions to a color stabilizer and a comparison on disjoint boxes. No positivity of the target integrand at negative mass is assumed.

## 1. Result

Use [Wilson conventions (1)–(5), (9), (13)](../../../stage30_20261124/wilson/ward/current_and_ward.md) throughout. Time is direction 0 with antiperiodic spinors, space is periodic, all periods are even $N$, $V=N^4$. The compact $SU(2)$ links have product Haar probability with plaquette factor $e^{-S_W/g^2}$, $S_W=2\sum_p(2-\operatorname{tr}U_p)$, $\beta=4/g^2$. There is no collar. For real scalar site masses write
\[
 P_m=\operatorname{Pf}(-C D_W(m))/\operatorname{Pf}(C),\qquad
 Z_m=\int e^{-S_W/g^2}P_m\,dU .
\]
A site scalar in $D_W$ multiplies all twelve color-spin entries. The sign of the exponent is essential for rows. For the vacuum alone $(-1)^{6V}=1$.

There is an absolute $c>0$ such that with $b,B>0$ fixed,
\[
 b\log N\le\beta\le B N^2,\qquad
 q=c/\beta,\qquad -q\le m\le1/2592,                          \tag{1}
\]
the following hold for all sufficiently large $N$.

* With $L=2\lceil\beta^{1/3}\rceil$ there is a positive comparison density $P_*$, explicitly defined in §2. It equals $P_m$ outside an event of probability at most $V e^{-L^4}$ under its own normalized gauge law. Everywhere $|P_m|\le P_*$, $|Z_m/Z_*-1|\le2V e^{-L^4}$. For any $2k$ gluino rows of Euclidean norm at most one, the absolute undivided Berezin integral is at most $(3/q)^k P_*$, **including on singular configurations**. The law and the density include every link. Section 4 gives the separated bound for arbitrary polynomial-cost sources.
* For $m\to0$, transport any fixed finite collection of gluino rows and of clovers $F^a_{\rho\sigma}/g$ by fixed adjoint paths into one common frame and take singlet contractions. The actual normalized readings converge to independent Gaussian curls and ordered free **Wilson** Wick contractions on $\mathbb Z^4$. There is no fermion filter or source-degree restriction. Two curvature factors may be unbounded. For further curvatures in a word one can truncate radially and remove the truncation after taking the limit, or use the growing cutoff in [the simultaneous estimate](rates.md). This includes completely bare current pairs. Each path, lattice displacement and degree is fixed in this assertion.
* [The Ward calculation](ward.md) also gives the unrestricted fixed-$N$-first limit, the dilation in either order of inner limits, current calibration and transformation contacts. The simultaneous version of [the estimates](rates.md) permits a slowly increasing dilation before taking the first limit.

The result supplies a free short-distance theory and excludes a band of negative masses for a nonvanishing separated odd reading on usual logarithmic physical trajectories. The constant $c$ need not reach a nonperturbative mass root. A fixed-physical-distance interacting positive continuum limit remains open.

## 2. Positive comparison and complete signed minors

In the notation of (9) the Hermitian part at mass zero is the Wilson term
\[
 W=\tfrac12\sum_\mu(T_\mu-1)^\dagger(T_\mu-1).
\]
Indeed this expands to $\sum_\mu[1-(T_\mu+T_\mu^\dagger)/2]$ and the $\gamma_\mu(T_\mu-T_\mu^\dagger)/2$ terms are skew Hermitian. This uses precisely the unitary shift factorization in
[November WilsonFrame, Gap.lean lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51)
with the donor's $-1$ scalar shift removed and our mass added. The adjoint shifts including seam signs are real orthogonal. No overlap gap enters.

For $m\ge q$ simply take $P_*=P_m$ with no bad tiles. Otherwise partition each ring into even intervals of lengths in $[L,2L]$ by adjoining the even remainder to the last interval. On a product tile let $\lambda$ be the least eigenvalue of the restriction of the **form** of $W$ to edges internal to the tile, with no boundary penalty. The temporal sign within a tile can be gauged away by site signs. Call a tile bad if $\lambda<2q$. In $D_*$ take mass $q$ on bad tiles and $m$ elsewhere. Write $P_*$ for its oriented Pfaffian density. For the good tiles the internal energy pays the mass loss since $(3/4)2q-q=q/2$. Thus
\[
 \operatorname{Re}D_*\ \ge qI,\qquad
 \operatorname{Re}D_*\ \ge W/4+qI/2.                       \tag{2}
\]
Both inequalities allow any further nonnegative site-mass increase. A strictly accretive profile has positive $P$ here. In fact $\gamma_5$-Hermiticity makes $\det D$ real, and its eigenvalues have positive real parts with nonreal pairs conjugate, so $P^2=\det D>0$. Increase all masses together to infinity to fix the positive square root by the leading coefficient. The site profiles preserve skewness of $CD$. The target $P_m$ is real as well by polynomial continuation from strictly positive masses.

Let $\Pi$ project onto the bad sites with all spin and color entries and let $h=q-m\in[0,2q]$ when $m<q$. In the decomposition into bad sites and the complement,
\[
 D_W(m)D_*^{-1}=I-h\Pi D_*^{-1}
  =\begin{pmatrix}I&X\\0&I\end{pmatrix}
   \begin{pmatrix}A&0\\0&I\end{pmatrix},\quad
 A=I-h\Pi D_*^{-1}\Pi\big|_{\operatorname{ran}\Pi},\quad
 X=-h\Pi D_*^{-1}(1-\Pi).
\]
Here $\|X\|\le2$ and $\|A\|\le1$. Indeed for $v=\Pi v$, $u=D_*^{-1}v$,
\[
 \|v-h\Pi u\|^2
 =\|v\|^2-2h\operatorname{Re}(D_*u,u)+h^2\|\Pi u\|^2
 \le\|v\|^2-(2hq-h^2)\|u\|^2 .
\]
Consequently the determinant modulus is at most one. Denote the product of the two displayed matrices by $R$ and its dimension by $n=12V$. The triangular factor has determinant one and inverse norm at most three. By multiplying singular values,
\[
 \|\wedge^{n-2k}R\|\le 3^{2k},\qquad
 |\det R|\,\|\wedge^{2k}R^{-1}\|=\|\wedge^{n-2k}R\| .
\]
The second formula initially assumes invertibility. For a matrix of rows $H$ the square of the modulus of the ordered coefficient divided by $P_*^2$ is
\[
 |\det R|\ |\det(H D_*^{-1}R^{-1}C^{-1}H^T)|
 \le q^{-2k}|\det R|\,\|\wedge^{2k}R^{-1}\|\le(3/q)^{2k}.
\]
Each exterior row volume is at most one by Hadamard and $C$ is unitary. For singular $R$, decrease $h$ towards zero through invertible values with $\Pi,D_*$ fixed and pass back to the specified $h$ by polynomial continuity. The determinant is one at $h=0$, so only finitely many values are excluded. Odd and overfull coefficients vanish. This proof does not divide any physical minor by a zero Pfaffian.

## 3. Cost of the bad event

First hold all masses fixed and suppose $D$ stays strictly accretive for every value of one link. In unit quaternion coordinates $x\in S^3$ its conditional density relative to Haar has the form
\[
 \text{constant}\cdot e^{\beta a\cdot x}p(x),\qquad |a|\le6,\qquad
 p\ge0,\quad \deg p\le24.
\]
Each of the six staples contributes a linear functional of norm one to the sum of half traces. Every Pfaffian factor using this link consumes one Grassmann position at each of its two endpoints, hence at most twelve factors of degree two in the quaternion. For all fixed unit color vectors $v,w$ and $r\ge0$ this gives
\[
 \Pr\{|\operatorname{Ad}_x v-w|\le r\mid\text{all other links}\}
 \ \le C_0(1+\beta)r^2 .                                   \tag{3}
\]

Here is a proof uniform even in the coefficients of the polynomial. Put $s=(1+\beta |a|)^{-1/2}$, choose the pole $x_0$ along $a$ (arbitrary at zero), and take stereographic coordinates $x=(1-|y|^2,2y)/(1+|y|^2)$ in this frame. Then $d=|x-x_0|=2|y|/\sqrt{1+|y|^2}$. The polynomial
\[
 (1+s^2|z|^2)^{24}p(x(sz))
\]
has degree at most 48. Denote its integral on the unit three-ball by $J$. Its coefficients are bounded by $C J$ because the absolute integral is a norm on this finite-dimensional polynomial space and the integrand is nonnegative. For $|y|\le s$, the Haar density in $y$ is bounded below by a fixed positive constant and $\beta |a|d^2/2\le2$. Thus the normalizer is at least $c_0 e^{\beta|a|}s^3 J$. For general $y$, division by $(1+|y|^2)^{24}$ bounds $p$ by $C J(1+d/s)^{48}$. As $a\cdot x=|a|(1-d^2/2)$ and $d\le2$, the normalized density is bounded above by
\[
 C s^{-3}(1+d/s)^{48}e^{-d^2/(2s^2)}.
\]
Under Haar, $\operatorname{Ad}_x v$ is uniform on $S^2$, the cap has fraction at most $r^2/4$, and the conditional fiber is uniform on a great circle (a translate of the unit quaternions commuting with $v$). Its fraction inside $d\le D$ is at most $C D$, since all its points lie within chord $2D$ of any one of them. Summing on $js\le d<(j+1)s$ gives the upper bound
\[
 C r^2s^{-2}\sum_{j\ge0}(j+2)^{49}e^{-j^2/2}.
\]
This proves (3), since $s^{-2}\le1+6\beta$.

Now take a cube of $2^4$ vertices with the same internal-edge form. For any sufficiently small absolute $\alpha>0$ the probability that its least eigenvalue is below $t=\alpha/\beta$ is at most
\[
 p_0=17(C_1\alpha)^{16}.                                   \tag{4}
\]
This is conditional on every exterior link whenever (3) holds throughout its internal links. To see it, take a real unit color section of energy below $t$ (the four spin components are copies). Every edge discrepancy is at most $\sqrt{2t}$. Some vertex has norm at least $1/4$, so a fixed root has norm at least $1/4-4\sqrt{2t}\ge1/8$. A shortest-path tree at the root has depth four. Along its 17 fundamental loops (32 edges minus 15 tree edges), transport of the unit root value $n$ therefore has error at most $72\sqrt{2t}$ by telescoping at most nine edges.

For a loop quaternion with vector part $u_j$, this error is $2|u_j\times n|$, by comparing its left and right products with the pure quaternion $n$. Choose $j$ maximizing $|u_j|$ and take its unit axis $n_j$ up to sign. Unless all are zero, choose the sign giving
$|n-n_j|\le\sqrt2\,|u_j\times n|/|u_j|$. Then for every other loop $l$,
\[
 |u_l\times n_j|
 \le |u_l\times n|+\sqrt2\,|u_l|\ |u_j\times n|/|u_j|
 \le (1+\sqrt2)\,36\sqrt{2t}.
\]
The axis sign is immaterial, and in the all-zero case one can take any axis. For each possible $j$ keep only these 16 consequences and drop the maximality requirement. Given the tree and chord $j$, each is a cap condition on its own remaining chord with fixed input and output after the two tree transports. Inversion of a chord simply exchanges input and output. Iterated conditioning using (3) bounds their joint probability by $(C_1\alpha)^{16}$, even with mutual interactions. The union over $j$ proves (4). Choosing the axis from a loop avoids a growing covering number.

For a whole tile of $n_T$ sites, freeze all links except its internal edges. All other tile decisions remain unchanged. Compare conditionally to the Pfaffian with mass $+q$ on the **entire** tile and the frozen exterior profiles elsewhere. Denote this numerator density by $P_+$. It satisfies (2) for all internal link choices, so (3) and (4) apply. Moreover
\[
 P_*\le P_+\le 3^{6n_T}P_* .
\]
The lower bound follows from the compression argument of §2 with the mass lowered only on the tile, by either $0$ or $q-m$. For the upper bound use the determinant of $I+(q-m)D_*^{-1}$ compressed to the tile when it is good, with norm at most three and dimension $12n_T$. When bad the densities agree.

Divide the tile into disjoint side-two cubes. If at least half have least eigenvalue $\ge\alpha/\beta$, write $G$ for their union and $f=|\phi|$ for the pointwise norm of any test section with internal tile energy $E_T$. Then
\[
 \sum_G f^2\le(\beta/\alpha)E_T,\qquad
 \sum_T(f-\bar f)^2\le C L^2 E_T.
\]
For the second inequality the scalar edge differences are bounded by the transported differences. The first positive scalar Neumann eigenvalue on a product of intervals of lengths $\ell_i$ is $\min_i4\sin^2(\pi/(2\ell_i))$, by the cosine modes $\cos(\pi j(x+1/2)/\ell_i)$, and $\ell_i\le2L$. Using $|G|\ge n_T/2$ gives
\[
 n_T\bar f^2\le4\sum_G f^2+4\sum_T(f-\bar f)^2,\qquad
 \sum_T f^2\le(4\beta/\alpha+5C L^2)E_T\le(5\beta/\alpha)E_T.
\]
The last inequality holds eventually since $L^2/\beta\to0$. Set $c=\alpha/16$ in (1). Such a tile cannot be bad. Under $P_+$ a specified list of failing cubes costs at most $p_0$ per cube by successive conditioning on disjoint internal edge sets. Thus under $P_*$ the conditional probability of a bad tile is at most
\[
 3^{6n_T} 2^{n_T/16}p_0^{n_T/32}\le e^{-n_T}
\]
by choosing $\alpha$ once sufficiently small. Taking the union proves the asserted bound. Since $L^4\ge16\beta^{4/3}$ this probability beats any fixed inverse power of $N$. The bound for $Z_m$ follows by integrating $|P_m-P_*|\le2P_*1_{\{\text{some bad tile}\}}$.

## 4. Consequence for separated odd sources

For any history and sites at torus graph distance $d$ the comparison inverse satisfies
\[
 \|(D_*^{-1})_{xy}\|\le (2/q)e^{-qd/32}.                    \tag{5}
\]
Conjugate $D_*$ by multiplication by $\exp[(q/32)\operatorname{dist}(\cdot,y)]$. The eight unit-norm hopping terms change in total norm by at most $8(e^{q/32}-1)\le q/2$ eventually. Equation (2) and the Neumann series give (5). For two groups of site rows of odd degree each, total degree $2k$, with every cross distance at least $d$, every Wick term pairs across at least once. Thus the absolute integrated undivided coefficient divided by $Z_m$ is bounded by
\[
 \frac{(2k-1)!!(2/q)^k e^{-qd/32}+(3/q)^kV e^{-L^4}}
      {1-2V e^{-L^4}} .                                     \tag{6}
\]
Indeed use Wick expansion off the bad event and §2 on the whole event. Color transports and unitary spin matrices preserve the estimate. Finite sums with uniformly bounded gauge-dependent coefficients cost their sum of supremum norms. For $\beta\le C\log N$ and $d\ge c_1 N^\epsilon$ with $c_1,\epsilon>0$, (6) survives **every fixed polynomial loss** in $N$. This controls arbitrary fixed-order separated odd clusters even if neither bosonic coefficient is localized. It gives no suppression for even clusters with internal contractions only. The argument with $V=\prod_\mu N_\mu$ also works for even periods $N_\mu\ge N$ with $V\le N^{C_2}$, fixed $C_2$, in §§2–4. The exponentially rare union used here does not yield a fixed-coupling infinite-time theorem.

## 5. Local column and pressure bounds

Write $\mathbb E_*$ for normalized expectation under $P_*$. For a site unit vector $v$ at $y$ set $\phi=D_*^{-1}\delta_y v$, $f(x)=|\phi(x)|$. Then
\[
 \sum_{x,\mu}|f(x+\mu)-f(x)|^2\le 2(\phi,W\phi)\le8 f(y),
 \qquad q\|\phi\|_2^2\le 2 f(y).
\]
The scalar discrete Sobolev inequality in four dimensions gives
\[
 \|\phi\|_4^2\le C\left(\sum_{x,\mu}|f(x+\mu)-f(x)|^2+N^{-2}\|f\|_2^2\right)
 \le C(8+2/(qN^2))\|\phi\|_4 .
\]
For the first inequality interpolate multilinearly on each unit cube. Its $L^p$ norm for $p=2,4$ is equivalent to the vertex norm by finite-dimensional norm equivalence, and the integral of each squared derivative is bounded by the sum of parallel squared edge differences by convexity. On the unit continuum torus the bound $\|u\|_4\le C(\|\nabla u\|_2+\|u\|_2)$ follows by multiplying a periodic extension by a fixed smooth compact cutoff equal to one on that torus. For a compactly supported function $w$ on $\mathbb R^4$, the line integral bound $|w|\le\int|\partial_j w|\,dx_j$ in each direction, multiplication of their cube roots and successive Hölder in each variable with the three factors depending on it gives $\|w\|_{4/3}\le\prod_j\|\partial_j w\|_1^{1/4}$. Apply this to the cube of the absolute value of the cut-off function and use $\||u|^2\partial_j u\|_1\le\|u\|_4^2\|\partial_j u\|_2$ on that function. Dilation from the unit torus gives the stated $N^{-2}$. Consequently
\[
 \|D_*^{-1}\delta_y v\|_4+\|(D_*^\dagger)^{-1}\delta_y v\|_4
 \le C_B.                                                    \tag{7}
\]
The adjoint has the same Hermitian part. This estimate holds for all profiles obtained by increasing the site masses. In particular each entry is uniformly bounded, regardless of the exceptional event.

Put $\delta=\beta^{-1/64}$ and $r=\max(m,q)+\delta$. Interpolate the comparison masses linearly to the constant $r$. The derivative of the Pfaffian logarithm on this path is
\[
 \frac12\sum_y(r-m_*(y))\operatorname{tr}_{12}(D^{-1})_{yy}.
\]
Equation (7) bounds the cost in absolute logarithm by $C_B V(\delta+2q)$. At the constant mass $r$, comparison of two link histories costs at most $C\delta^{-1}$ times the sum of link chord distances. Indeed along a shortest link arc the derivative matrix of $D_W$ has rank at most 24, norm bounded by a constant times arc speed, and $\|D_W^{-1}\|\le1/\delta$. Arc length is bounded by $\pi/2$ times the chord.

For $u/\beta$ in a compact positive interval, keep the profiles, tiling and $\delta$ at their original values even when replacing the gauge exponent by $-uS_W/4$. Let $Z_*(u)$ denote this integral. Use the smaller open boxes of [the gauge comparison (1)–(3)](../../../overlap_adjoint_20261205/open_box_pressure.md), with $\ell=\lfloor\beta^{1/32}\rfloor$ in place of its $L$ and collar identically one. Write $G_T(u)$ for its open Gaussian integral in a small box $T$. Then
\[
 \left|\log Z_*(u)-\log P_r(1)-\sum_T\log G_T(u)\right|
 \le C_B V\beta^{-1/64}.                                    \tag{8}
\]
Only the pure gauge geometry of that comparison is used. Here are the bounds with the Wilson factor. In the increasing-coordinate tree gauge each good box (internal face chords at most $\beta^{-2/5}$) has link logarithms of norm at most $d_0=C\ell\beta^{-2/5}$ by the at most $6\ell$ plaquette moves for each edge. The real coordinates are in the $-i\sigma_a$ basis. The log cost per site of the gauge and Haar approximation is at most $C(\beta d_0^3+d_0^2)$. The Pfaffian after increasing the masses costs at most
\[
 C\delta^{-1}(Vd_0+V/\ell+\ell^4\#\{\text{bad small boxes}\})
\]
by the link bound, including the crossings. Each bad small box after dropping crossing weights costs at most
$\exp(-c_2\beta^{1/5}+C\ell^4/\delta)$ in the upper integral relative to the identity Pfaffian already extracted. The open Gaussian integral is at least $\exp[-C\ell^4(1+\log\beta)]$ by restricting its independent edge variables to balls of radius $\beta^{-1/2}$. Since $1/8+1/64<1/5$, the bad terms give an exponentially small relative error per box. This proves the upper estimate.

For the lower estimate use the joined domain of that gauge comparison. Internal non-tree logs are bounded by $d_0$ and boundary and crossing logs by $\beta^{-1}$. Its Gaussian and crossing mass relative to the open product is at least $\exp[-CV(1+\log\beta)/\ell]$. Indeed penalizing internal boundary coordinates by precision $\beta^3$ costs at most $C\ell^3(1+\log\beta)$ per box since the open covariance norm is at most $C\ell^6/u$. After the penalty, the boundary variances are at most $\beta^{-3}$ and the interior variances at most $C\ell^6/u$, so the union bound uses exponents at least $c_2\beta$ and $c_2\beta^{1/5}/\ell^4$ respectively. Crossing balls incur only the indicated boundary volume cost and $C V/\beta$ gauge cost. The constant-mass Pfaffian loss on this domain is at most $C V d_0/\delta$ in logarithm. This proves (8) since all errors divided by $V$ are bounded by $C_B\beta^{-1/64}$.

With $E=S_W/4$ the log moment per site of $t\beta E$ under $\mathbb E_*$ is the log ratio in (8) at $u=(1-t)\beta$ and $u=\beta$ divided by $V$. The real dimension in the open products is $3(4V-\#\text{crossing links}-V+\#\text{boxes})$, within $CV/\ell$ of $9V$. Rescale the Gaussian variables by $(1-t)^{-1/2}$. The log moment differs from $-(9/2)\log(1-t)$ by at most $C_B\beta^{-1/64}$ for $|t|\le1/2$. Convex secants at $t=\pm\beta^{-1/128}$ therefore give
\[
 \left|\mathbb E_*[\beta E/V]-9/2\right|\le C_B\beta^{-1/128}.
                                                               \tag{9}
\]
Only the positive comparison law was used for convexity. For bounded observables the distance of **either** the normalized signed law **or** its variation measure (absolute density with denominator $Z_m$) to the comparison law is bounded by $C V e^{-L^4}$ times the supremum norm by §2–3. Both actual laws are translation invariant. Translation across the antiperiodic seam changes the matrix by site signs whose determinant is one on all twelve positions. Thus (9) gives uniformly bounded expected squared scaled plaquette chords at every location under $\mathbb E_*$ too, using the deterministic $2\beta$ bound on a scaled deficit. This argument does not require translation invariance of the auxiliary tiles.

## 6. Quantitative local gauge law

Use a fixed number of closed paths of length at most $H$ in a common frame, $1\le H\le\beta^{1/256}$. They can include stems to distant clovers. Take any invariant test $f$ of their $\sqrt\beta(U_\gamma-1)$ with supremum and Lipschitz norms at most one. The same bound applies to the scaled antisymmetric parts, with fixed representation constants. In the $-i\sigma_a$ basis let the comparison be centered Gaussian, independent for the three colors and with covariance in each given by
\[
 \int_{[-\pi,\pi]^4}
 \frac{\widehat J_\gamma(k)^*\widehat J_{\gamma'}(k)}
 {4\sum_{\nu=0}^3\sin^2(k_\nu/2)}\,\frac{d^4k}{(2\pi)^4},       \tag{10}
\]
where $J$ counts signed uses of each positive edge, $\widehat J(k)=\sum_x e^{-ikx}J(x)$. Then the difference of the one-site means is bounded by
\[
 C_B H^2\beta^{-1/128}.                                        \tag{11}
\]
This holds under $\mathbb E_*$ and both actual laws. The constants may depend on the fixed number of paths. We detail the quantitative changes to [the open curl proof (1), (3)](../../../overlap_adjoint_20261205/running_local_wilson_law.md).

Let $S$ sum the tests over all translations. Keep in each small box only translates whose bounding cubes lie inside. The omitted fraction is at most $C H/\ell$. Let $S_G$ be this partial sum with loops replaced by the sums of the corresponding signed logs scaled by $\sqrt\beta$ and the measure by normalized independent open Gaussians. On good boxes the difference of the path products from their linearizations is at most $C H^2 d_0^2$ by expanding the ordered exponentials (the terms of degree $\ge2$ have total norm at most $(H d_0)^2 e^{H d_0}$). For $|t|\le1$ the bad box cost in §5 increases by at most $2C\ell^4$ in logarithm, including a lower bound on its Gaussian tilted reference. Thus
\[
 V^{-1}\log\mathbb E_*e^{tS}
 \le V^{-1}\log\mathbb E_G e^{tS_G}
  +C_B\beta^{-1/64}+C|t|(H/\ell+H^2\sqrt\beta d_0^2).
\]
Each path fills by at most $C H^2$ internal faces by commuting its unit steps. The joint map of face variables to translated loop sums has operator norm at most $C H^2$ by summing translated shifts, and $\sqrt\beta$ times the open curl is standard Gaussian projected onto the open curl range. Hence $S_G$ has Lipschitz constant at most $CH^2\sqrt V$ as a function of independent standard normals. The centered log moment is at most $C t^2H^4V$. One elementary proof takes independent standard vectors $X,Y$, uses Jensen with $S_G(X)-S_G(Y)$, and writes the difference as the integral of the derivative along $X\cos s+Y\sin s$, $0\le s\le\pi/2$. Jensen for the uniform average in $s$ leaves a directional derivative times $\pi/2$ with an independent standard normal velocity. Its conditional log moment is bounded by the asserted quantity by the gradient bound. Smooth approximation gives the Lipschitz case. Jensen on the original law with the two signs of $t=\beta^{-1/128}/H^2$ proves the required estimate for the average relative to $\mathbb E_G S_G/V$.

Extend the open projection by zero on the omitted faces. The periodic curl range restricted to retained faces is exactly the open range by arbitrary extension of internal edges and tree gradient subtraction. The common subspace of periodic curls vanishing on the omitted faces has codimension at most $C V/\ell$ in each range. Applying the two projections to the same standard normals costs at most $C V/\ell$ in mean square summed over the face coordinates. The change of mean is thus at most $C H^2/\sqrt\ell+C H/\ell$. In periodic Fourier coordinates the curl sends $v$ to $d_\mu v_\nu-d_\nu v_\mu$ with $d_\mu=e^{ik_\mu}-1$. Its edge Gram matrix is $|d|^2 I-dd^*$, so the face projector is curl times its adjoint divided by $|d|^2$ for $k\ne0$, zero at zero. Pairing with fillings gives exactly the periodic sum for (10).

For clarity, the finite sum differs entrywise from (10) by at most $CH^4/N$. Indeed $|\widehat J|\le C H^2|k|$ since $\widehat J(0)=0$, and $|\nabla\widehat J|\le C H^2$ since all edges lie within distance $H$ of the root. The quotient is bounded by $C H^4$ and its gradient by $C H^4/|k|$ near zero, uniformly bounded by $CH^4$ away. Integrate these bounds on mesh cells, separating the cells meeting the ball of radius $8\pi/N$. In fixed matrix size an entrywise error $\epsilon$ changes the matched Gaussian vectors in mean norm by at most $C\sqrt\epsilon$. Add $\epsilon I$ to both covariances at cost $C\sqrt\epsilon$ by independent noise. The difference $X$ of the new positive square roots satisfies $A^{1/2}X+XB^{1/2}=A-B$ for the new covariances $A,B$. Diagonalizing on each side bounds its Hilbert–Schmidt norm by $\|A-B\|_{\rm HS}/(2\sqrt\epsilon)$. Use the same normals for these roots. As $N^{-1/2}\le B^{1/4}\beta^{-1/4}$, all errors fit (11). Transfer from the averaged to the specified reading by translation invariance of the original laws and the variation estimate following (9).

A single plaquette has variance $1/2$ per color by symmetry of the four axes in $|d_\mu|^2+|d_\nu|^2$ divided by $|d|^2$. Consequently its scaled deficit $\beta(1-\operatorname{tr}U_p/2)$ tends to a quarter of a chi-square of dimension three. Its limiting mean is $3/4$ because the six lower limits from truncation sum to $9/2$ in (9). Thus its scaled squared chord is uniformly integrable, also under the variation measure. The same holds for the squared clovers by the four-term triangle inequality. Since $g=2/\sqrt\beta$ and $-i\sigma_a=2T_a$, the scaled clover $F^a/g$ in (4) of the Wilson conventions is the average of the four Gaussian curls in (10), with no additional multiplier. A stem followed by its reverse cancels in the linear sum.

## 7. Removing the interacting inverse

The massless free Wilson covariance of the ordered fields has multiplier
\[
 D_W(k)^{-1}C^{-1}
  =\frac{\sum_\mu(1-\cos k_\mu)-i\sum_\mu\gamma_\mu\sin k_\mu}
  {[\sum_\mu(1-\cos k_\mu)]^2+\sum_\mu\sin^2 k_\mu}\ C^{-1}.
                                                               \tag{12}
\]
The sign follows from the negative quadratic exponent or from (13) of the Wilson input. The inverse without $C^{-1}$ has Fourier coefficients $h(x)$ bounded by $C(1+|x|)^{-3}$. Indeed on $k=r u$, $1/2\le |u|\le2$, multiply the inverse by $r$ and divide denominator by $r^2$ and numerator by $r$. This extends smoothly to $r=0$ with value $-i\gamma\cdot u/|u|^2$. The denominator has no other zero. Smooth dyadic annuli and integration by parts $M>3$ times give $C_M r^3(1+r|x|)^{-M}$ per annulus, summable to the stated bound.

Fix a column site $y$ and an integer $2\le J<N/10$. Work in a rooted increasing-coordinate frame in the box of radius $3J$ about $y$, removing the temporal seam there by site signs. By filling a transported edge with at most $C J$ faces, (9) gives the bound $C_B J/\sqrt\beta$ in mean square **root** for each link chord from identity. This estimate uses no independence. Multiply $h(x-y)$ by a cutoff equal to one at distances $\le J$, zero outside $2J$, with Lipschitz constant $2/J$. Apply $D_*$ to this approximate column. The residual after subtracting the point source has expected $\ell^{4/3}$ norm bounded by
\[
 C_B\left[J^{-1}+
   (|m|+q+J/\sqrt\beta)(1+\log J)^{3/4}\right].                \tag{13}
\]
The cutoff commutator contributes at most $C J^{-4}$ on $C J^4$ sites. The mass and link errors multiply translates of $(1+|x-y|)^{-3}$, whose $4/3$ power sums to $C(1+\log J)$ in the box. The moment $4/3$ of each chord is bounded by its second moment to the power $2/3$. Jensen on the resulting sum proves (13). Hölder and (7) for the adjoint bound every inverse-entry error within $J$ by this same expected bound. If the required frames use other connecting paths of length at most $H\le J$ between sites of this box, the additional matrix error is bounded in expectation by $C_B H J/\sqrt\beta$ by telescoping, (7) and unitarity. Equivalently a common-root word whose paths lie inside distance $J$ of every column can use this comparison separately on each of its pairs. The common adjoint rotation cancels from the free color delta.

Take $J=\lfloor\min(\beta^{1/4},|m|^{-1/2})\rfloor$ with the second argument infinite at zero. Then (13) tends to zero. Entries are uniformly bounded by (7), so finite Wick products converge in mean by telescoping, independently of any bounded gauge test multiplying them. The cost of replacing the original minors by this auxiliary Wick calculation on the entire bad event tends to zero by §§2–3, even with fixed powers of $\sqrt\beta$. Truncating two unbounded clovers in the estimate and removing the truncation by uniform integrability now proves §1 with (10) and (12). All terms are readings of the original ordered Berezin functional.
