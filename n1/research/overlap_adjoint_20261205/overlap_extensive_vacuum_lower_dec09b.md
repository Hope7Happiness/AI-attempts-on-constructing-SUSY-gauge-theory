# Extensive lower bound for the original massless overlap partition

Author: OpenAI GPT-6 Astra Pro, agent /root/scope_audit_dec09.
Human operator: Li Botao. Date: 9 December 2026, Asia/Shanghai.
Status: new analytic derivation for distinct-agent review; no ledger change.

## 1. Original measure and claim

All conventions come from the original overlap route at input commit
2dfa7aa14f60c34d65ca5c51d4eab31b473c1919. The input files, all within
n1/research/overlap_adjoint_20261205, are:

| Input | Git blob | Use |
|---|---|---|
| gauge_weight.md | b48862a87ad76d1e70707bb647f582671a73238f | Original unnormalized Wilson/collar factor and Haar measure |
| free_anchor.md | a6630ce6ec7a0ac0f3a639699374b2165152c787 | Full free Pfaffian and exact thermal product |
| quantitative_normalization.md | 1c0b440b9dcc571ae4941fc828af3ff8a3554c9d | Eight full hopping norms and previous integrated lower bound |

The original measure_and_chiral.md supplies the fixed positive orientation;
its exact hash is in the source manifest. The temporal extent \(N_0\) is
even and at least two, and all spatial extents are at least two.
Write \(V=|\Lambda|\) for the full site count. There are \(4V\) links,
\(6V\) plaquettes, and \(12V\) Grassmann coordinates.

The original charge matrix, half-overlap, and mass continuation obey
\[
\operatorname{Pf}(C)=(-1)^V=1,\qquad
D=\frac{1+\mathrm{chir}\,\mathrm{polarity}(H)}2,\qquad
D_m=m+(1-m)D,\quad 0\le m\le1.
\tag{1}
\]
The symbol \(Z_{\beta,m}\) names exactly the original complete vacuum:
\[
Z_{\beta,m}=\int\prod_e dU_e\,
\prod_p e^{(\beta/2)\operatorname{Tr}U_p}w(U_p)\,
\operatorname{Pf}(CD_m(U)),\qquad \beta\ge0,
\tag{2}
\]
\[
w(U)=\int f(V')f(U^{-1}V')\,dV',\qquad
f(U)=
\begin{cases}
\exp[-1/(1-240^2(2-\operatorname{Tr}U))],
&240^2(2-\operatorname{Tr}U)<1,\\
0,&240^2(2-\operatorname{Tr}U)\ge1.
\end{cases}
\tag{3}
\]
The proposed exact bound, including the massless value \(m=0\), is
\[
\boxed{
Z_{\beta,m}\ge
\left[
\frac{
e^{6\beta-16-[\log(481/480)]^2/16}
[\log(481/480)]^{12}
}{
2^{159}3^{18}\pi^{34}960^{18}(1+\beta)^6
}
\right]^V.}
\tag{4}
\]
The original factor \(e^{6\beta V}\) is retained. No plaquette
normalization or change of fields, coupling, or mass is made.
The full original Pfaffian remains inside the integral.

The original norm and orientation also give
\[
Z_{\beta,m}\le e^{6\beta V}w(1)^{6V}.
\tag{5}
\]
Indeed \(\|D_m\|\le1\), the oriented Pfaffian lies in \([0,1]\), and
Cauchy--Schwarz in (3) gives \(w(U)\le w(1)\).

## 2. Existing free anchor, including all multiplicities

The literal free symbol gives
\[
H(p)^2=1+2\sum_{\mu<\nu}
(1-\cos p_\mu)(1-\cos p_\nu),\qquad 1\le H(p)^2\le49,
\tag{6}
\]
\[
D(p)^\dagger D(p)=\frac12\left[
1+\frac{-1+\sum_{\mu=1}^4(1-\cos p_\mu)}
{\sqrt{[-1+\sum_{\mu=1}^4(1-\cos p_\mu)]^2+
\sum_{\mu=1}^4\sin^2p_\mu}}
\right]1_4.
\tag{7}
\]
If the numerator in (7) is nonnegative, this scalar is at least \(1/2\).
If it is negative, dividing by a number at least one increases it, and
the scalar is at least \(\frac12\sum_\mu(1-\cos p_\mu)\).
In both cases
\[
D(p)^\dagger D(p)\ge\frac{\sin^2p_4}{4}1_4.
\tag{8}
\]
The scalar in (7) occurs to power six in the complete determinant and
to power three in the positive Pfaffian: two spin pairs and three colors.
For the original antiperiodic temporal momenta, evaluation of
\(z^{N_0/2}+1\) at \(z=1\) and repetition of the sine squares gives
\[
\prod_{j=0}^{N_0-1}\sin^2\frac{(2j+1)\pi}{N_0}=2^{4-2N_0}.
\tag{9}
\]
Consequently the existing free-anchor theorem reads
\[
\operatorname{Pf}(CD(1))
\ge4^{-3V}\left(2^{4-2N_0}\right)^{3V/N_0}
=2^{-12V(1-1/N_0)}\ge2^{-12V}.
\tag{10}
\]
This is an input, not a new claim of progress.
The exact circle identity \(D+D^\dagger=2D^\dagger D\) also gives
\[
D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D\ge D^\dagger D
\tag{11}
\]
at this field, since \(0\le D^\dagger D\le1\).
Thus \(\operatorname{Pf}(CD_m(1))\ge2^{-12V}\) uniformly for \(0\le m\le1\).

## 3. Complex links with a temporal-size-independent radius

Use the original normalized generators \(T_a=-i\sigma_a/2\).
Their fundamental norms are \(1/2\), and the operator norm of their
adjoint action on all three colors is one. In each independent link put
\[
U_e=\exp\left(\sum_{a=1}^3 z_{e,a}T_a\right),\qquad
|z_{e,a}|\le R,\qquad R=\frac{\log(481/480)}3.
\tag{12}
\]
There are \(12V\) complex coordinates in this step. Reverse hopping uses
the matrix inverse, not complex conjugation away from real coordinates.
For either orientation,
\[
\|\operatorname{Ad}(U_e^{\pm1})-1\|
\le e^{\sum_a|z_{e,a}|}-1\le e^{3R}-1=\frac1{480}.
\tag{13}
\]
All eight full Wilson hopping coefficients have norm one; the temporal
seam and lattice shifts have norm one. Since \(\|H(0)\|\le7\),
\[
\|H(z)-H(0)\|\le\frac1{60},\qquad
\|H(z)\|\le\frac{421}{60}<8,
\tag{14}
\]
\[
\|H(z)^2-H(0)^2\|
\le\frac1{60}\left(14+\frac1{60}\right)
=\frac{841}{3600}<\frac12.
\tag{15}
\]
It follows that
\[
\left\|1-\frac{H(z)^2}{169}\right\|
<\frac{168}{169}+\frac1{338}=\frac{337}{338}.
\tag{16}
\]
The actual inverse square root extends by the norm-convergent series
\[
(H(z)^2)^{-1/2}=\frac1{13}
\sum_{j=0}^{\infty}\frac{\binom{2j}{j}}{4^j}
\left(1-\frac{H(z)^2}{169}\right)^j.
\tag{17}
\]
The strict margin in (15) makes this convergent on a neighborhood of
the closed polydisc. Its norm is at most
\[
\frac1{13}(1-337/338)^{-1/2}=\sqrt2.
\tag{18}
\]
On real coordinates (17) is the positive inverse square root of the
original Hermitian \(H^2\); hence it extends the original sign function.
Equations (14) and (18) give
\[
\|D(z)\|\le\frac{1+8\sqrt2}{2}<7,\qquad
\|D_m(z)\|\le m+7(1-m)\le7.
\tag{19}
\]
The skew identity \(D_m^T C=CD_m\), valid on the real cube, extends
holomorphically by the one-variable identity theorem successively in
each coordinate. Let \(F(z)\) denote this same polynomial Pfaffian.
Since \(\|C\|=1\), its square identity gives
\[
|F(z)|^2=|\det(CD_m(z))|\le7^{12V},
\qquad |F(z)|\le7^{6V}.
\tag{20}
\]
On the real cube used below, every plaquette is inside the original
admitted support, and the original positive orientation gives \(F\ge0\).
There can be exact zero modes inside the cube. No pointwise lower
singular-value bound there is assumed.

## 4. Positive holomorphic cube estimate with an extensive cost

For this analytic estimate define
\[
r=\frac{R}{8\sqrt{1+\beta}},\qquad n=12V,\qquad d=100V.
\tag{21}
\]
Here \(n\) is the coordinate count and \(d\) a Taylor degree used to
estimate \(F\). No physical field or physical polynomial is discarded.
Let \(P\) be the total-degree-\(d\) Taylor polynomial of \(F\) at zero;
its constant term is exactly \(P(0)=F(0)\).
Cauchy's coefficient bound and the complete degree count give
\[
\begin{aligned}
\sup_{[-r,r]^n}|F-P|
&\le7^{6V}\sum_{k>d}\binom{n+k-1}{k}8^{-k}\\
&\le7^{6V}2^{n-1}\sum_{k>d}4^{-k}\\
&=\frac23\,7^{6V}2^n4^{-d-1}
\le7^{6V}2^n4^{-d-1}.
\end{aligned}
\tag{22}
\]
The second line only uses \(\binom{n+k-1}{k}\le2^{n+k-1}\).

Here is a complete evaluation-to-integral estimate for \(P\).
The one-variable Legendre polynomials are defined in this proof by
\[
P_j^{\mathrm{Leg}}(t)=
\frac1{2^j j!}\frac{d^j}{dt^j}(t^2-1)^j.
\tag{23}
\]
Integration by parts gives orthogonality under \(dt/2\) and squared norm
\(1/(2j+1)\). Their integral formula is
\[
P_j^{\mathrm{Leg}}(t)=\frac1\pi\int_0^\pi
\left(t+i\sqrt{1-t^2}\cos u\right)^j\,du,\qquad -1\le t\le1.
\tag{24}
\]
Expanding the integrand and integrating the even cosine powers proves
(24) directly from (23). The modulus of its base is at most one, so
\(|P_j^{\mathrm{Leg}}(t)|\le1\), also at \(t=0\).

Let \(d\mu_r=\prod_{\ell=1}^n dx_\ell/(2r)\), the product uniform
probability on the real cube. The products of these Legendre polynomials
give the complete total-degree-\(d\) polynomial space. Its exact
evaluation kernel at zero has absolute value at most
\[
\begin{aligned}
\sum_{\substack{\alpha_1,\ldots,\alpha_n\ge0\\
\alpha_1+\cdots+\alpha_n\le d}}\prod_{\ell=1}^n(2\alpha_\ell+1)
&\le2^d\prod_{\ell=1}^n
\sum_{j=0}^{\infty}(2j+1)2^{-j}\\
&=2^d6^n.
\end{aligned}
\tag{25}
\]
The inequality multiplies each finite summand by the number
\(2^{d-\sum_\ell\alpha_\ell}\ge1\) before extending the sum.
This proves, with no positivity assumption on \(P\),
\[
|F(0)|=|P(0)|\le2^d6^n\int|P|\,d\mu_r
\le2^d6^n\left(\int F\,d\mu_r+
7^{6V}2^n4^{-d-1}\right).
\tag{26}
\]
Only the physical \(F\) is nonnegative. The exact integer inequalities
\[
7^6<2^{17},\qquad12^{12}<2^{44},\qquad6^{12}<2^{32}
\tag{27}
\]
give
\[
(2^d6^n)(7^{6V}2^n4^{-d-1})
=7^{6V}12^{12V}2^{-100V-2}
<2^{-39V-2}\le\frac12\,2^{-12V}\le\frac12F(0).
\tag{28}
\]
Equations (10), (26), and (28) now imply
\[
\boxed{
\int_{[-r,r]^{12V}}\operatorname{Pf}(CD_m(U(z)))\,d\mu_r
\ge\frac{F(0)}{2\cdot2^{100V}6^{12V}}
\ge2^{-144V-1}\ge2^{-145V}.}
\tag{29}
\]
The radius in (21) is independent of \(N_0\). The full physical
Pfaffian's positivity replaces the old requirement that every singular
value remain bounded below throughout this real neighborhood.

## 5. Original Haar measure and all collar and Wilson factors

For a real link coordinate triple, the fundamental eigenangle is
\(|z_e|/2\). The actual normalized Haar density in this injective chart is
\[
dU_e=\frac1{16\pi^2}
\left[\frac{\sin(|z_e|/2)}{|z_e|/2}\right]^2
dz_{e,1}dz_{e,2}dz_{e,3}.
\tag{30}
\]
Use the continuous value at zero.
The inequality \(\log(481/480)<1/480\) gives
\[
R<\frac1{1440},\qquad r<\frac1{11520}.
\tag{31}
\]
In particular \(|z_e|/2<\pi/2\). Concavity of sine on that interval gives
\(\sin t\ge2t/\pi\), and therefore
\[
dU_e\ge\frac1{4\pi^4}dz_{e,1}dz_{e,2}dz_{e,3}
=\frac{2r^3}{\pi^4}\prod_{a=1}^3\frac{dz_{e,a}}{2r}.
\tag{32}
\]
All \(4V\) independent link measures occur here. Unitarity and
telescoping the four factors in each actual plaquette give
\[
\|1-U_e\|\le\frac{\sqrt3\,r}{2},\qquad
\|1-U_p\|\le2\sqrt3\,r<\frac1{960},
\tag{33}
\]
\[
1-\frac12\operatorname{Tr}U_p
=\frac12\|1-U_p\|^2\le6r^2.
\tag{34}
\]
For the internal convolution variable in (3), restrict the lower-bound
integration to fundamental eigenangle at most \(1/960\).
Then \(\|1-V'\|\le1/960\) and
\(\|1-U_p^{-1}V'\|\le1/480\).
The two bump factors are both at least \(e^{-4/3}\).
The actual normalized Haar mass of this ball obeys
\[
\frac2\pi\int_0^{1/960}\sin^2t\,dt
\ge\frac8{3\pi^3 960^3}.
\tag{35}
\]
Consequently
\[
w(U_p)\ge\frac{8e^{-8/3}}{3\pi^3 960^3}.
\tag{36}
\]
All \(6V\) original plaquette factors thus satisfy
\[
\prod_p e^{(\beta/2)\operatorname{Tr}U_p}w(U_p)
\ge e^{6\beta V-36\beta r^2V}
\left[\frac{8e^{-8/3}}{3\pi^3 960^3}\right]^{6V}.
\tag{37}
\]
This also verifies that the whole real cube lies inside the original
nonzero collar domain. The complete original integrand outside it is
nonnegative and remains in (2). Combining the full Pfaffian estimate
(29), all link measures (32), and (37) yields
\[
Z_{\beta,m}\ge
2^{-145V}\left(\frac{2r^3}{\pi^4}\right)^{4V}
e^{6\beta V-36\beta r^2V}
\left[\frac{8e^{-8/3}}{3\pi^3 960^3}\right]^{6V}.
\tag{38}
\]
The exact substitutions are
\[
\left(\frac{2r^3}{\pi^4}\right)^4
=\frac{[\log(481/480)]^{12}}
{2^{32}3^{12}\pi^{16}(1+\beta)^6},
\tag{39}
\]
\[
\left[\frac{8e^{-8/3}}{3\pi^3 960^3}\right]^6
=\frac{2^{18}e^{-16}}{3^6\pi^{18}960^{18}},
\qquad
36\beta r^2\le\frac{[\log(481/480)]^2}{16}.
\tag{40}
\]
The three scalar powers are
\[
-145-32+18=-159,\qquad -12-6=-18,\qquad -16-18=-34.
\]
This proves (4) at the stated analytic scope.

Equivalently, with the original vacuum normalization unchanged,
\[
\begin{aligned}
\frac{\log Z_{\beta,m}}V\ge{}&
6\beta-6\log(1+\beta)-159\log2-18\log3-34\log\pi-18\log960\\
&+12\log(\log(481/480))-16-\frac{[\log(481/480)]^2}{16}.
\end{aligned}
\tag{41}
\]

## 6. Improvement, and the remaining pressure/source obligations

The earlier original integrated bound required a link radius at most
\(\sin(\pi/N_0)/64\), giving a per-site cost at least
\(12\log(64N_0/\pi)\). Equation (41) removes that temporal loss for the
actual massless gauge-integrated vacuum. It does not change the measure
to obtain this improvement.

Only the vacuum is estimated. No ordinary normalized source coefficient,
renormalized current, refinement-history scalar cancellation, or uniform
physical source domain follows from (41). Overlap C18 was already partial;
this note alone neither earns a new default grade nor completes that gate.

An extensive endpoint lower bound does not imply massless continuity of
the pressure. A positive polynomial may still have exponentially small
constant coefficient and macroscopically large positive-mass terms.
Nor does the estimate provide a massless comparison between a periodic
box and separate boxes: boundary modifications can change small overlap
eigenvalues, and the positive-mass inverse estimate diverges at zero mass.
Those missing lemmas cannot be replaced by a chosen scalar subtraction.

The companion exact checker tests the integer constants, total-degree
tail and Legendre evaluation identities, Haar-factor arithmetic,
immutable source identities, and complete finite spin/color free symbols.
It is not a finite-sample proof of the analytic estimate or a simulation
of the physical gauge integral.

