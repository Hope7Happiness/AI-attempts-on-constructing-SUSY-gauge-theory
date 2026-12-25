# Fine differences of the flat gauge rows, for every smoothing index

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Supplier for adjoint overlap D03.2.2, D04.2, D07.2, D10.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **426348fd**. This note is self-contained up to the comparison in §6,
which uses

* [stationary history](overlap_occupied_stationary_dec24.md),
  blob **be6db9289afcec35ad04616a858153b785a437dd**,
* [running](overlap_occupied_running_dec24.md), blob **52565373e8e22a80c3396679b6485691534042a8**,
* [linear response](overlap_division_linear_dec24.md), blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
* [one mark](overlap_composite_five_dec25.md), blob **887396f0de5db114c2be7fd4cd506b53b65eb821**,

and the two October notes named there. No grade is changed here.

The fluctuation integration predicts the fine potential from the coarse one by a linear map, the
flat stationary gauge row. The packets use its rows with up to three differences and the zeros
of its aliases. A field of dimension $D$ needs $D-2$ differences. **We write this row
explicitly and prove the bounds for every number of differences below the smoothing index $J$,
with constants that do not depend on the side $L$ or on the depth.** The same holds for one
minimizer of the linear part of an average that is rooted at the coarse site, which a gauge theory
needs.

## 1. The step and the result

The dimension is four. $L\ge3$ is odd, $J\ge1$ is an integer and $k>0$. For $z\in\mathbb C^4$ let
$v(z)_\mu=e^{\mathrm iz_\mu}-1$, so that $v$ is the symbol of the lattice gradient. For odd $W$
let $r_W(x)$ be the average of $e^{\mathrm ijx}$ over $0\le j<W$ and $b_W(x)$ the average over
$|j|\le(W-1)/2$, and
$$
   g_W(z)=\prod_{\mu=1}^4b_W(z_\mu).
$$
For a function $f$ we write $|f|^2(z)=f(z)f(-z)$, also for complex $z$, and in the same way
$|v|^2=\sum_\mu|v_\mu|^2$. All these functions are even in this sense and analytic.

*The average.* From the fine potential $A$ to the coarse lattice $L\mathbb Z^4$ we use the sum
over the straight line of $L$ links, averaged $J$ times over the centered box of side $L$ in all
directions. On $e^{\mathrm iz\cdot x}a$ it acts with $p=Lz$ as the diagonal matrix
$$
   q(z)_\mu=L\,r_L(z_\mu)\,g_L(z)^J ,\qquad q(z)_\mu v(z)_\mu=g_L(z)^J\,v(p)_\mu .                          \tag{1}
$$
The second relation says that a fine gradient goes to a coarse gradient. The aliases of $p$ are
$z_l=(p+2\pi l)/L$ with $|l_\mu|\le(L-1)/2$.

*The step.* Let $P_N(z)$ be the matrix of the form $|\operatorname{curl}A|^2$ at the bare level
$N$. Given $P_{s+1}$, let $\frac12\langle B,P_sB\rangle$ be the minimum over $A$ of
$$
     \tfrac12\langle A,P_{s+1}A\rangle+\tfrac k2\,|B-QA|^2 ,
$$
where $B$ is a potential on the coarse lattice, rescaled to $\mathbb Z^4$. If
$A(x)=\int\frac{d^4p}{(2\pi)^4}\sum_lA_l(p)\hat B(p)e^{\mathrm iz_l\cdot x}$, this is
$\int\frac{d^4p}{(2\pi)^4}$ of
$\frac12L^4\sum_lA_l^*P_{s+1}(z_l)A_l+\frac k2|\hat B-\sum_lq(z_l)A_l|^2$. A minimizer is unique
up to fine gradients.

**Theorem 1.** *There is a minimizer $A=\mathsf A_sB$ with a kernel $\mathsf A_s(u,v)$, $u$ fine
and $v$ coarse, that is invariant under coarse translations. There are $c>0$ and $C$, which depend
on $J$ and on a lower bound of $k$, and not on $L$, $s$ or $N$, such that for each product
$\Delta^j$ of $j\le J-1$ fine differences*
$$
 \boxed{\ \sum_ve^{c|v-\operatorname{parent}(u)|_1}\,\|\Delta^j\mathsf A_s(u,v)\|\le C\,L^{-1-j}\ } .              \tag{2}
$$
*Here $\operatorname{parent}(u)$ is the coarse site whose centered box contains $u$. The aliases
$A_l(p)$ are analytic near the real cube $|p_\mu|\le\pi$. For $l\ne0$ they vanish at
$p=0$ at least with order $J+1$, and $L\,A_0(p)=1+O(|p|)$, all uniformly in $L$, $s$, $N$.*

On a periodic lattice whose coarse sides are integers the kernel is the sum over the periodic
images, and (2) holds with the distance on the torus.

## 2. The minimizer in closed form

Let $D_N(z)=|v(z)|^{-2}$ for each of the four directions and
$$
    D_s(p)_\mu=\frac1k+\frac1{L^2}\sum_l|r_L|^2(z_{l,\mu})\,|g_L|^{2J}(z_l)\,D_{s+1}(z_l)_\mu .                    \tag{3}
$$
We read $D_s$ as a diagonal matrix. Let $E=D_s^{-1}$, $v=v(p)$ and $\bar v=v(-p)$ and
$$
    P_s(p)=E-\frac{E\,v\,\bar v^{T}E}{\bar v^{T}E\,v} .                                                                \tag{4}
$$
For $s=N$ this is $|v|^2-v\bar v^T$, the matrix of the curl. We have $P_sv=0$ and $\bar v^TP_s=0$.
For real $p\ne0$ in the cube all $D$ are positive and finite, and $P_s\ge0$ with the kernel
$\mathbb Cv$, by the Schwarz inequality.

**Lemma 1.** *The matrix of the minimum is (4). Let $\lambda=P_s(p)$ and
$\hat D=\frac14\sum_\mu D_{s+1,\mu}$. For real $p\ne0$ a minimizer is*
$$
 A_l=\frac1{L^4}D_{s+1}(z_l)\,q(-z_l)\,\lambda+v(z_l)\,g_L(-z_l)^J\hat D(z_l)\,\mu^T,                                     \tag{5}
$$
$$
 \mu^T=\frac{\bar v^{T}E}{(\bar v^TE\,v)\,\Sigma},\qquad \Sigma=\sum_l|g_L|^{2J}(z_l)\,\hat D(z_l).
$$

*Proof.* The function is convex, so we have to verify the stationarity equations
$$
     L^4P_{s+1}(z_l)A_l=q(-z_l)\,\lambda,\qquad \sum_lq(z_l)A_l=1-\frac\lambda k ,                                            \tag{6}
$$
where the second one defines the dual $\lambda=k(1-\sum q A_l)$. By (1) for $-z_l$,
$v(-z_l)^Tq(-z_l)\lambda=g_L(-z_l)^J\,\bar v^T\lambda=0$. So in (4) for $s+1$ the second term does
not act on $D_{s+1}q(-z_l)\lambda$, and the first gives $q(-z_l)\lambda$. The second term of (5)
is a gradient, and $P_{s+1}$ kills it. This is the first equation. For the second use (3) and (1):
$$
   \sum_lq(z_l)A_l=\Big(D_s-\frac1k\Big)\lambda+v\,\mu^T\,\Sigma,\qquad
   D_s\lambda=1-\frac{v\,\bar v^TE}{\bar v^TE\,v},
$$
and the choice of $\mu$ gives (6). The gradient of the minimal value in $B$ is
$k(B-QA)=\lambda B$. So the minimum has the matrix $\lambda=P_s$. Now use induction from $N$.
$\square$

**Lemma 2.** *Let $n=N-s$, $M=L^n$, and for the direction $\mu$*
$$
\begin{aligned}
 \Delta&=M^2|v|^2(p/M),\qquad \ell_\mu=|r_M|^2(p_\mu/M)\,|g_M|^{2J}(p/M),\\
 R_\mu&=\sum_{l\ne0}\frac{|r_M|^2(z_{l,\mu})|g_M|^{2J}(z_l)}{M^2|v|^2(z_l)}
        +\frac1k\sum_{i=0}^{n-1}L^{-2i}\sum_{l}\big(|r_W|^2(z_{l,\mu})|g_W|^{2J}(z_l)\big)_{W=L^i}
\end{aligned}
$$
*with the aliases $z_l=(p+2\pi l)/W$ of width $W=M$ in the first sum. Put $\beta=\ell+\Delta R$
and $h=|g_M|^{2J}(p/M)$. Then*
$$
   D_s=\frac{\ell}{\Delta}+R=\frac\beta\Delta ,                                                                               \tag{7}
$$
$$
   P_s=\operatorname{diag}\Big(\frac\Delta{\beta_\mu}\Big)-\frac{v_\mu\bar v_\nu}{\beta_\mu\beta_\nu\,e},\qquad
   e=\frac1h-\sum_\mu\frac{|v_\mu|^2R_\mu}{\ell_\mu\beta_\mu},                                                                    \tag{8}
$$
$$
   \Delta\,e=\sum_\mu\frac{|v_\mu|^2}{\beta_\mu}.                                                                                 \tag{9}
$$

*Proof.* $r_L(z)\,r_M(z/M)=r_{LM}(z/M)$ and the same for $b$, because $L$ and $M$ are odd, and
$r_L,b_L$ have period $2\pi$. So iteration of (3) from $D_N$ gives the sum over all aliases of
width $M$ with the factor $M^{-2}$, and one noise term for each earlier width. This is (7). Since
$|v_\mu|^2(p)=M^2|v_\mu|^2(p/M)\,|r_M|^2(p_\mu/M)$, we have $\sum_\mu|v_\mu|^2/\ell_\mu=\Delta/h$.
Hence
$$
 \sum_\mu\frac{|v_\mu|^2}{\beta_\mu}=\sum_\mu\frac{|v_\mu|^2}{\ell_\mu}
     -\sum_\mu\frac{|v_\mu|^2\,\Delta R_\mu}{\ell_\mu\beta_\mu}=\Delta\,e .
$$
Insert $E=\Delta/\beta$ and (9) in (4). $\square$

The poles at $p=0$ have disappeared from (8). With (9) the vector $\mu$ of Lemma 1 is
$$
   \mu_\nu=\frac{\bar v_\nu}{L^2\,\beta_\nu\,e\,\sigma},\qquad
   \sigma(p)=\frac{\Delta(p)}{L^2}\sum_l|g_L|^{2J}(z_l)\,\hat D(z_l) .                                                             \tag{10}
$$
The term $l=0$ of (5) still has a pole in $D_{s+1}(z_0)$. By (6) it is equal to
$$
   A_0=q(z_0)^{-1}\Big(1-\frac\lambda k-\sum_{l\ne0}q(z_l)A_l\Big),                                                                   \tag{11}
$$
where the pole has cancelled, as we show next.

## 3. Bounds in a strip

Let $\mathcal W_\kappa$ be the set of $p\in\mathbb C^4$ with
$|\operatorname{Re}p_\mu|\le\pi+\kappa$ and $|\operatorname{Im}p_\mu|\le\kappa$, and
$|l|=\sum_\mu|l_\mu|$. In this section
$C,c>0$ depend on $J$ and on a lower bound of $k$ only, and $\kappa\le\frac1{10}$ is chosen
depending on the same data. $W$ is any odd number and $z_l=(p+2\pi l)/W$, $|l_\mu|\le(W-1)/2$.

**Lemma 3.** *For $p\in\mathcal W_\kappa$ and a small absolute $\kappa$:*

*(a) $|b_W(z_{l,\mu})|$ and $|r_W(z_{l,\mu})|$ are at most $C(1+|l_\mu|)^{-1}$, and for
$l_\mu\ne0$ at most $C|p_\mu|/|l_\mu|$. The same holds at $-z_l$.*

*(b) $|b_W(p_\mu/W)|$ and $|r_W(p_\mu/W)|$ are at least $\frac12$.*

*(c) $W|v(z_l)|\le C(1+|l|)$, and $\big|W^2|v|^2(z_l)\big|\ge c(1+|l|)^2$ for $l\ne0$.*

*Proof.* $b_W(x)=\sin(Wx/2)/(W\sin(x/2))$ and $r_W(x)=e^{\mathrm i(W-1)x/2}b_W(x)$. At
$x=z_{l,\mu}$ the numerator is $\pm\sin(p_\mu/2)$, and $|e^{\mathrm i(W-1)x/2}|\le e^{\kappa/2}$.
Also $|\operatorname{Re}x/2|\le\frac\pi2+\frac\kappa2$, and there
$|\sin(x/2)|\ge|\sin(\operatorname{Re}x/2)|\ge\frac25|\operatorname{Re}x/2|$. So
$W|\sin(x/2)|\ge\frac15|\operatorname{Re}p_\mu+2\pi l_\mu|\ge\frac25|l_\mu|$ for $l_\mu\ne0$. For
$l_\mu=0$ use that $b_W$ and $r_W$ are averages of exponentials of absolute value at most
$e^\kappa$. This is (a).

(b) For real $|p_\mu|\le\pi$ we have $b_W(p_\mu/W)\ge\sin(p_\mu/2)/(p_\mu/2)\ge2/\pi$. The
derivative of $b_W(p_\mu/W)$ in $p_\mu$ is at most one in $\mathcal W_\kappa$. For $r_W$ use the
factor of absolute value at least $e^{-\kappa/2}$.

(c) The first bound is $|e^{\mathrm ix}-1|\le|x|e^{|\operatorname{Im}x|}$. For the second,
$W^2|v|^2(z_l)=\sum_\mu4W^2\sin^2(z_{l,\mu}/2)$. With $y=\operatorname{Re}p+2\pi l$ it is at real
points at least $\frac4{25}|y|^2$. Its derivative in $p_\mu$ is $2W\sin z_{l,\mu}$, at most
$C(1+|y|)$. For $l\ne0$ we have $|y|\ge\pi-\kappa$. So the change by the imaginary part is at most
$C\kappa(1+|y|)\le\frac2{25}|y|^2$ for small $\kappa$. $\square$

**Lemma 4.** *For small $\kappa$ the functions $\ell,R,\beta,h,e,\lambda$ and $\sigma$ are
analytic in $\mathcal W_\kappa$ and bounded by $C$, and
$|\ell_\mu|,|\beta_\mu|,|h|,|e|,|\sigma|\ge c$. Moreover $|\Delta|\le C|p|^2$,
$|\lambda|\le C|p|^2$ and $|\mu|\le CL^{-2}|p|$.*

*Proof.* The bounds from above for $\ell,h,\Delta$ are Lemma 3 (a) and (c). Since
$M|v(\pm p/M)_\mu|\le|p_\mu|e^{\kappa/M}$, we have $|\Delta|\le C|p|^2$. In $R$ the first sum
is at most $\sum_{l\ne0}C\prod_\nu(1+|l_\nu|)^{-2J}(1+|l|)^{-2}\le C$ and the noise is at most
$\frac Ck\sum_iL^{-2i}\le C/k$. The series converge uniformly, so $R$ is analytic.

*Bounds from below at real $p$ of the cube.* $\ell_\mu\ge(2/\pi)^{2+8J}$ and
$(2/\pi)^{8J}\le h\le1$. All terms of $R$ are nonnegative and $\Delta\ge0$, so $\beta\ge\ell$. For
$p\ne0$ we have $e=\Delta^{-1}\sum_\mu|v_\mu|^2/\beta_\mu\ge C^{-1}\Delta^{-1}\sum_\mu|v_\mu|^2$.
From $\sum_\mu|v_\mu|^2/\ell_\mu=\Delta/h\ge\Delta$ we get $\sum_\mu|v_\mu|^2\ge c\Delta$. So
$e\ge c$, and at $p=0$ by continuity.

*Bounds from below in the strip.* A function that is analytic and bounded by $C$ in
$\mathcal W_{2\kappa}$ has derivatives at most $C/\kappa$ in $\mathcal W_\kappa$. A point of
$\mathcal W_{\kappa'}$ has distance at most $4\kappa'$ from the real cube. So after a decrease of
$\kappa$ the lower bounds hold there with half the constant: first for $\ell,h,\beta$, by which
$e$ is analytic and bounded, and then for $e$. Now $\lambda$ is analytic by (8), and
$|\lambda|\le C|p|^2$ because $|v(\pm p)|\le C|p|$.

*The function $\sigma$.* Write $\Delta',\beta'$ for the symbols of the level $s+1$, of width
$M'=M/L$. By (7), $\hat D=\frac14\sum_\mu\beta'_\mu/\Delta'$. We have $\Delta(p)=L^2\Delta'(z_0)$.
So the term $l=0$ of $\sigma$ is $|g_L|^{2J}(z_0)\cdot\frac14\sum_\mu\beta'_\mu(z_0)$, without a
pole. For $l\ne0$ we have $L^2\Delta'(z_l)=M^2|v|^2\big((p+2\pi l)/M\big)$, and $l$ is a nonzero
alias of width $M$ too. So by Lemma 3 (c)
$$
     |D_{s+1}(z_l)|\le C\,L^2\,(1+|l|)^{-2}\qquad(l\ne0) .                                                                        \tag{12}
$$
Here $z_l$ is in $\mathcal W_\kappa$ for the level $s+1$, since
$|\operatorname{Re}z_{l,\mu}|\le\pi+\kappa/L$. The terms $l\ne0$ of $\sigma$ are at most
$C\prod_\nu(1+|l_\nu|)^{-2J}$. At real $p$ all terms are nonnegative and the one with $l=0$ is at
least $c$. The strip is treated as before. With (10) this gives the bound of $\mu$. $\square$

**Lemma 5.** *In $\mathcal W_\kappa$ all $A_l$ are analytic, and*
$$
  \|A_l(p)\|\le\frac CL\,\frac1{1+|l|}\prod_\nu\frac1{(1+|l_\nu|)^J},                                                                    \tag{13}
$$
$$
  \|A_l(p)\|\le\frac CL\,|p|^{J+1}\qquad(l\ne0),\qquad \|L\,A_0(p)-1\|\le C|p| .                                                          \tag{14}
$$

*Proof.* Let $l\ne0$. By (12), $|q(-z_l)|\le CL\prod_\nu(1+|l_\nu|)^{-J}$ and $|\lambda|\le C$ the
first term of (5) is at most $CL^{-4+2+1}(1+|l|)^{-2}\prod_\nu(1+|l_\nu|)^{-J}$. In the second one
$|v(z_l)|\le C(1+|l|)/L$, $|\hat D|\le CL^2(1+|l|)^{-2}$ and $|\mu|\le CL^{-2}$. Together this is
(13). If $l_\nu\ne0$, the factor $b_L(-z_{l,\nu})^J$ of both terms is at most $C|p_\nu|^J$, by
Lemma 3 (a). The first term has also $|\lambda|\le C|p|^2$ and the second $|\mu|\le CL^{-2}|p|$.
This is the first half of (14).

For $l=0$ use (11). By Lemma 3 (b) $|q(z_0)|\ge cL$, and
$\sum_{l\ne0}|q(z_l)|\,\|A_l\|\le C\sum_l\prod_\nu(1+|l_\nu|)^{-2J}(1+|l|)^{-1}\le C$. So $A_0$ is
analytic and at most $C/L$. At $p=0$ we have $\lambda=0$, $A_l=0$ for $l\ne0$ and $q(0)=L$. So
$L\,A_0(0)=1$, and the derivative is bounded. $\square$

## 4. Proof of Theorem 1

The kernel is
$$
   \mathsf A_s(u,v)=\int_{[-\pi,\pi]^4}\frac{d^4p}{(2\pi)^4}\ F_u(p)\,e^{-\mathrm ip\cdot v},\qquad
   F_u(p)=\sum_lA_l(p)\,e^{\mathrm iz_l\cdot u} .
$$
For $p\ne0$ all quantities in (5), with $l=0$ too, are functions of $z_l$ and functions of $p$
with period $2\pi$. For $D_s$, $\lambda$, $\Sigma$ and $\mu$ in the form of Lemma 1 this is clear
from (3). A shift of $p$ by $2\pi$ in one direction permutes the $z_l$ modulo $2\pi$. So
$F_u(p+2\pi e_\mu)=F_u(p)$ when both points are real and in $\mathcal W_\kappa$, and then by
analytic continuation whenever both points are in $\mathcal W_\kappa$. So $F_u$ extends from
$\mathcal W_\kappa$ to a function with period $2\pi$ that is analytic for
$|\operatorname{Im}p_\mu|\le\kappa$. We shift the contour to $p+\mathrm i\eta$ with
$\eta_\mu=\kappa\operatorname{sgn}(u_\mu/L-v_\mu)$. The sides cancel by periodicity. The
exponentials give $e^{-\kappa|u/L-v|_1}$, up to a phase. A difference in the direction $\mu$ in
$u$ multiplies the term $l$ by $v(z_l)_\mu$ or $v(-z_l)_\mu$, at most $C(1+|l_\mu|)/L$. If
$\Delta^j$ has $a_\nu$ differences in the direction $\nu$, then by (13)
$$
 \|\Delta^j\mathsf A_s(u,v)\|\le\frac C{L^{1+j}}\,e^{-\kappa|u/L-v|_1}\sum_l\frac1{1+|l|}\prod_\nu(1+|l_\nu|)^{a_\nu-J} .
$$
Let $j\le J-1$. If $J=1$ the sum is at most $\sum_{m\ge0}C(1+m)^{-2}(1+\log(1+m))^3$, ordered by
the largest $|l_\nu|=m$. If $J\ge2$, at most one $a_\nu$ is equal to $J-1$, and then the other
three are zero. So one factor is $(1+|l_\nu|)^{-1}$, improved by $(1+|l|)^{-1}$ to
$(1+|l_\nu|)^{-2}$, and the others are at most $(1+|l_{\nu'}|)^{-2}$. In all cases the sum is
finite, with a bound independent of $L$. Now $|u/L-v|_1\ge|\operatorname{parent}(u)-v|_1-4$, and
summation over $v$ gives (2) with $c=\kappa/2$. The rest is Lemma 5.

*Periodic lattices.* There $p$ runs over the dual lattice, and the kernel is the sum over images.
At $p=0$ a constant $B$ has the minimizer $B/L$ with value zero, and $A_l(0)=\delta_{l0}/L$ is
this one. The sum over images is bounded by the factor $e^{-\kappa|\cdot|}$. $\square$

## 5. Rooted averages

The linear part of a rooted average of the form (15) below differs from (1) by a coarse gradient.
The curvature of the minimizer does not see this. The rows of the potential do, and they depend on
the choice of the minimizer.

**Lemma 6.** *Let $Q'=Q+d\,\tau$ with a linear map $\tau$ from fine potentials to functions on the
coarse lattice, such that $Q'$ maps the fine gradients onto the coarse gradients. Then the minimum
with $Q'$ in place of $Q$ has the same matrix $P_s$, and its minimizers have the same curvature.
So for each $B$ every minimizer is $\mathsf A_sB$ plus a fine gradient, and there is a choice that
is linear in $B$.*

*Proof.* At real $p$ the sum $\sum_l|g_L|^{2J}(z_l)$ is at least $(2/\pi)^{8J}$. So the average
with the symbol $g_L^J$ is onto, and by (1) $Q$ also maps the fine gradients onto the coarse
gradients. For a fine potential $A$ choose $\varphi$ with $Q\,d\varphi=d\,\tau A$. Then
$A'=A+d\varphi$ has $QA'=Q'A$, the same curvature and the same value of
$\langle A,P_{s+1}A\rangle$. So the minimum with $Q$ is at most the one with $Q'$. The argument is
symmetric. So the minima agree, and a minimizer for $Q'$ gives one for $Q$ with the same
curvature. The choice is linear if $\varphi$ is taken by a linear right inverse. $\square$

*Rooted paths.* Let $w$ be the weight of the $J$-fold box average, so that
$\sum_xw(x)e^{\mathrm iz\cdot x}=g_L(z)^J$. For each $x$ with $w(x)\ne0$ take a path $\Gamma_x$ of
at most $C_0L$ fine links from $0$ to $x$, or an average of such paths, and let
$$
   (\tau A)(y)=\sum_xw(x)\,A(Ly+\Gamma_x),\qquad Q'=Q-d\,\tau ,                                        \tag{15}
$$
where $A(\Gamma)$ is the sum of $A$ along $\Gamma$. This is the average over paths that go from
the root $Ly$ along $\Gamma_x$, then $L$ links straight in the direction $\mu$, and back along
$\Gamma_x$ to the root $L(y+e_\mu)$. For a gradient
$(\tau d\varphi)(y)=\sum_xw(x)\varphi(Ly+x)-\varphi(Ly)$. With (1) this gives
$$
                 Q'd\varphi=d\big(\varphi|_{L\mathbb Z^4}\big) .                                                 \tag{16}
$$

**Lemma 7.** *Let $\hat\tau(z)$ be the row with $\tau(e^{\mathrm iz\cdot x}a)(0)=\hat\tau(z)a$, and*
$$
  A'_l=A_l+v(z_l)\,m_l\,\hat\psi,\qquad
  m_l=\frac{g_L(z_l)^{2J+2}}{\sum_{l'}g_L(z_{l'})^{2J+2}},\qquad
  \hat\psi(p)=\sum_l\hat\tau(z_l)A_l(p).                                                                      \tag{17}
$$
*This is a minimizer for the average (15). All statements of Theorem 1 hold for it, with constants
that depend also on $C_0$.*

*Proof.* The second term is $d\varphi$ for the function $\varphi$ with the aliases $m_l\hat\psi$.
Since $\sum_lm_l=1$, its values at the sites $Ly$ are $\psi=\tau\mathsf A_sB$. By (15) and (16)
$Q'(\mathsf A_sB+d\varphi)=Q\mathsf A_sB-d\psi+d\psi=Q\mathsf A_sB$. The curvature is that of
$\mathsf A_sB$ too. So the value is the minimum for $Q$, which is the minimum for $Q'$ by Lemma 6.

A path $\Gamma_x$ stays within $C_0L$ links of the root, and the imaginary part of $z_l$ is at most
$\kappa/L$. So $|\hat\tau(z_l)|\le C_0Le^{C_0\kappa}$. By (13)
$|\hat\psi|\le C\sum_l(1+|l|)^{-1}\prod_\nu(1+|l_\nu|)^{-J}\le C$, a sum that is bounded in §4.
Real $p$ in the cube give real $g_L(z_l)$, so the denominator of $m_l$ is at least
$(2/\pi)^{8J+8}$ there. It is bounded in the strip by Lemma 3 (a). So as in Lemma 4 it is bounded
below for small $\kappa$. Hence $m_l$ and $\hat\psi$ are analytic, and
$$
 |m_l|\le C\prod_\nu(1+|l_\nu|)^{-2J-2},\qquad |m_l|\le C|p|^{2J+2}\quad(l\ne0) .
$$
The geometric mean of the two is $|m_l|\le C|p|^{J+1}\prod_\nu(1+|l_\nu|)^{-J-1}$. Now
$|v(z_l)|\le C(1+|l|)/L$ and $1+|l|\le\prod_\nu(1+|l_\nu|)$. So the second term of (17) obeys (13)
by the first bound and, for $l\ne0$, (14) by the mean. For $l=0$ it is at most $C|p|/L$. All
functions in it have the periodicity used in §4. So the proof of Theorem 1 applies to $A'$.
$\square$

**The choice matters.** The function $\varphi$ that is $\tau\mathsf A_sB$ at the sites $Ly$ and
zero at all others also gives a minimizer for $Q'$. All its aliases are $L^{-4}\hat\psi$. For
$p=(t,0,0,0)$ and $B$ in the first direction (14) gives
$$
   \hat\psi=\frac{\mathrm it}{L^2}\sum_xw(x)\frac{x_1^2-x_1}2+O(t^2)=\frac{\mathrm it\,J(L^2-1)}{24L^2}+O(t^2),                 \tag{18}
$$
because the sum of $\pm b_1$ over the links of $\Gamma_x$ in the first direction is
$(x_1^2-x_1)/2$ for every path. Here $b$ is the lower end of the link and the sign that of the
traversal. So the nonprincipal aliases of that minimizer vanish only to first order, for every
$J$. Its values next to a root are of order one and not $L^{-1}$. So Theorem 1 is a statement on a
definite predictor, and not on all minimizers.

In a quantity that is invariant under $A\to A+d\varphi$ all minimizers are equally good. For a
nonabelian integrand a change by a fine gradient is a gauge transformation to first order only.

## 6. The relation to the packets

The stationary note uses for the comparison the "rooted gauge predictor" with one smoothing index
$J\ge6$ and "normalized noise" of the November source. The packets cite the rows (8.18)–(8.19)
there with three differences, for instance after (2) of one mark, and they use that the
nonprincipal aliases vanish through order two. This is the case of fields through dimension five.
For fields through dimension $D$ we read the condition as

* rows as in (2) for $j\le D-2$,
* nonprincipal aliases that vanish at zero momentum with order $D-2$, and
* a principal alias that is $L^{-1}$ times an analytic function equal to one at zero.

**Corollary.** *For the average (1) with the predictor $\mathsf A_s$, and for rooted averages with
the predictor (17), this holds with $J\ge\max(6,D-1)$. The constants are fixed before $L$.*

*Proof.* $J-1\ge D-2$ and $J+1\ge D-2$. $\square$

What is not shown here is an **identification**. The row of the November source should be
$\mathsf A_s$ or (17), with $k$ the inverse of its noise. It may also differ from them by a
gradient that obeys the same bounds and has the same zeros. The point at which the average is
rooted belongs to this. In (15) it is the center of the box. Another way is to show that the
packets use the predictor only in expressions that do not change under $A\to A+d\varphi$. By the
end of §5 one of these is needed, or a direct proof for the November row. The November manuscript
is not in this repository and has not been read for this note.

The October source has the same symbols. In [the October derivation of the
metric](../../../research/october_ym_reproduction_20261125/understanding/all_period_metric_derivation.md),
blob **45b2e861d439840d471ee40786fb219a965fefff**, §2, the cumulative filter is a product of box
averages times one straight line average. For a history with one smoothing index $j$ at all steps
the box average has the power $j$. `levelD` is (3) in the form (7), `bulb` is $\beta$ and `bend`
is $e$. `pulse` is the diagonal matrix on two-forms with the entries $1/(e\beta_\mu\beta_\nu)$,
and $P_s(p)=\operatorname{curl}(-p)^T\,\mathtt{pulse}(p)\operatorname{curl}(p)$ by (8) and (9).
[The derivation of the filter
bounds](../../../research/october_ym_reproduction_20261125/understanding/all_history_filter_alias_derivation.md),
blob **7165723cfdc5ad1190dd3a5e0d18861e28eb507a**, states them for every fixed smoothing index
$j\ge4$. This agrees with Lemma 4. Those two notes have no statement on differences of the
minimizer of arbitrary order.

## 7. What this gives and what it does not

* For the two averages here the bounds of the gauge row are proved and not assumed. For fields of
  higher dimension one takes a larger smoothing index, once and before $L$. What remains for the
  packets is the identification of §6.
* The constants grow fast with $J$. For $J=4$ the check finds $L\cdot$ (row sum) between 300 and
  450 and $L^4\cdot$ (row sum with three differences) near $8\cdot10^3$. These are lower bounds,
  since it takes two sites and differences in one direction only. They still grow with $L$ there,
  by up to 44% from $L=5$ to $L=7$. So $L$ has to be chosen after $J$, and it may be very large.
* Nothing is said about the response of the row to a curved background, about link derivatives of
  higher order in the unmarked integration, or about the measure.

## 8. Finite check

    python3 -I -B -W error check_overlap_gauge_rows_dec25.py

The [checker](check_overlap_gauge_rows_dec25.py) takes about a minute. For small $L$, depths up to
two and several $J$ and $k$ it checks

* that (7) solves (3) and (8) is (4), at complex momenta, and the relation to `pulse` in §6,
* that (5) and (11) have the curvature of a direct numerical minimizer over all aliases, also with
  a random additional $\tau$ in the average as in Lemma 6, and that the coarse gradient of the
  minimum is (8),
* the constraint (6), the periodicity in $p$ and that (11) agrees with (5) for $l=0$,
* that $LA_0$ is one at zero and analytic on complex lines through zero, with a derivative that is
  linear in the direction, while the first term of (5) alone is not, and the order $J+1$ of the
  zeros of the other aliases,
* Lemma 7 for paths along the axes in a fixed order: the minimum, the relation (16), the
  order $J+1$ of the zeros and the value at $p=0$ for (17), the number (18), and as a control the
  zeros of first order for the $\varphi$ that is zero away from the roots,
* that the ratio of $A_l$ to the bound (13) and the denominator $\sigma$ stay comparable for
  $L=3,5,7$ and two depths, and the exponent of (13) along one axis at $L=15$, with controls one
  power higher and lower,
* that the row sums in (2) times $L^{1+j}$ stay within a factor $2.5$ for $J=2$, $L=3,5,7$, and
  within a factor two for $J=4$, $L=5,7$, at depth zero, for two sites and one direction. For
  $J=2$ also with the predictor (17).

The last two items compare finitely many sides. They do not show that the constants stay bounded.
For $J=2$ one more factor $L$ in the row sums would be seen, and for $J=4$ mostly not. Lemma 7 is
checked at depth zero, and its minimum at $L=3$ only. The bounds for all $L$ are those of §§3–5.

## 9. Review

This is an AI review inside one model family, and not external refereeing. A separate agent of the
author's family read the note twice and wrote its own programs.

*First reading.* It found Theorem 1 and Lemmas 1–5 correct and named nine points. The main one was
an overclaim. The first version treated the condition of §6 for rooted averages as a consequence
of Lemma 6, which transfers the curvature only. The minimizer in "The choice matters" of §5 is the
referee's counterexample. Three statements were false as worded: the description of `pulse`, that
the row sums level off at the sides of the check, and that every minimizer depends linearly on
$B$. The rest were two missing lines in the proofs of Lemma 4 and §4, citations, and tests that
said more than they check. §5 with Lemma 7 was written after this.

*Second reading.* It derived Lemma 7 and (18) and tested them with a program of its own, by a
minimization in real space with shuffled paths, some with detours. It found no wrong statement. It
asked for the geometric mean in the proof of Lemma 7, for the sign in the sentence after (18), and
for the words on the averages that (15) covers, on the root in §6 and on the blind spots in §8.
These changes are made. They have not been read again.

*Changes of the checker.* The author made 47 changes before the second version, and 45 were
caught. The two others strengthen a weight that is only bounded. Of 14 changes in the new parts 11
are caught. The three others are another even power in $m_l$, which also gives a minimizer, the
path in the direct minimization, on which the curvature does not depend, and the size of the
control.

The November source has not been read for this note.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
