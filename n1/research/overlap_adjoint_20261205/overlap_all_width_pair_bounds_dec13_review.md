# Independent review of overlap all-width pair bounds

## Verdict

Conditional acceptance. The nested-width construction, all-contact upper bound, imaginary-shift identity, coefficient recovery, singular-field continuation, square-root rank loss, and finite-dimensional sharpness example are mathematically consistent under the cited suppliers. No P0 or P1 contradiction was found.

The result is a finite-volume, supplier-conditional source-cost theorem. Its exact checker is finite rational algebra; it does not establish the analytic overlap suppliers, a physical lower bound on \(\sigma\), or a continuum-limit bound.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | 09efb4606cab7a28f3a515156fdd31ea9806aaa3 |
| Reviewed parent | 4afb3029fb9c8c3f4bfe1820a1e9de6b424df54b |
| Reviewed tree | 48227459f1463c1c6ec3b7ff1220cf04253d83d9 |
| Input-main identifier | 9f54d94d48165dce1e401854e8ceed08beee650b |
| Input tree | 60c30c7f0dddc789e87081ede3ea2ce5d945e952 |
| Proof blob | ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd |
| Checker blob | e058d5ba7a6859dc5ed5ff317a374e3e650bb69b |

Reviewed by OpenAI Codex GPT-6, operator /root/scope, under Li Botao.

## Source pins

| Supplier | Blob |
|---|---|
| overlap normalized nodes | 53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657 |
| overlap optimal pair cost | 4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392 |
| overlap mark covariance | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| overlap exterior marks | 224600591d631afdbf8ff4699f3f48db438a3905 |
| nested exact blocking paths | f1c9be16f985bef85869c7c86f04981537aa3ca4 |
| overlap zero-centered disk | b46233a76f1928e085a4d9e824a73237405caea2 |
| overlap fixed complement | 1adbec367f964786ffc487a36fb5c5c07582f67e |

All cited objects resolve in the reviewed checkout. The parent-to-target diff passes the whitespace check.

## Checker replay

The pinned checker was replayed from its blob and produced:

    Overlap all-width pair bounds: 20342 exact assertions

The checker covers nested-width rational tests, the imaginary-shift identity, singular limits, coefficient recovery, calibration inequalities, and the synthetic rank example. It does not certify the analytic suppliers or a physical Wilson realization.

## Nested widths and dimension dependence

Let the observed nonempty widths be a subset of \(1,3,\ldots,3^j\), and let \(d\) be its smallest width. Thus \(d\) is the finest selected map, and every later coarser blocking map factors through it:

$$
Q_e=Q_eQ_d^TQ_d.
$$

For the vertical stack \(P\) of \(e^{-1/2}Q_e\), write \(P=WQ_d\). The geometric series over selected widths gives

$$
\|W\|^2\le\sum_{e\ge d,\ e=3^k d}\frac1e
\le\frac{3}{2d}.
$$

The terminal rank is \(r=12(N/d)^4\), with \(R=r/2\), and the charge/noise contact matrix has the supplied norm bound \(\|K\|\le(2+\sqrt3)/2\). Thus

$$
\|K+PP^T\|<4.
$$

For \(B_z=Q_d(1-D)D_z^{-1}Q_d^T\), singular values \(l_i\) repeated once per skew pair obey the perturbative pair bound

$$
s_{2i-1}\!\left((K+PD_z^{-1}P^T)C^{-1}\right),
s_{2i}\!\left((K+PD_z^{-1}P^T)C^{-1}\right)
\le4+\frac{3|1-z|}{2d}l_i.
$$

This uses the nested composition and the min–max singular-value inequality. Since \(dx_d=2d/(d+1)\ge1\), the zero-centered disk estimate on the \(d\)-space gives, for \(0\le t\le s/2\),

$$
\sup_{|z|\le x_dt}\sup_{\rm lists}|F_z|
\le\left(\frac7s\right)^hH_{d,U}(s,t).
$$

Indeed \(y=x_d(s-t)\), \(|z|\le x_dt\le1/2\), and \(d y\ge s-t\ge s/2\), so each pair costs at most

$$
\sqrt{16+\frac{81}{4s^2}}\le\frac7s.
$$

The bound is independent of the number of observed widths except through the smallest-width rank and \(d\).

## Calibration and mass range

At \(t=0\), let \(\sigma_0\) be the first \(s\in(0,1]\) with \(\mathbb E_{s,0}A=1\), capped at one. Since the derivative in \(\log s\) is \(\operatorname{Var}(A)\), the first crossing is well-defined whenever the mean reaches one. Evenness gives

$$
H_d(\sigma_0,0)\le2Z_0.
$$

The upper bound from the disk estimate is therefore

$$
M(0)\le\frac{14}{\sigma_0}.
$$

For the fixed-resolution complementary calibration, \(\mathbb E_{s,t_\lambda(s)}B=\lambda\), \(0<\lambda\le1/(4R)\), the optimal-pair supplier gives

$$
H_b(\sigma,t_\lambda(\sigma))
\le\frac{2Z_0}{1-\lambda},
$$

and hence

$$
M(0)\le\frac{16}{\sigma}.
$$

These estimates use the same fixed mass polynomial and do not replace the physical gauge law by a pointwise link choice.

## Imaginary shift and coefficient signs

At \(z=\mathrm i\epsilon\), away from the finitely many singular masses, the signed-shift identity gives \(B_z^\dagger=-B_z\). For a real \(y\),

$$
\left|H_{d,U}(z/x_d+y,z/x_d)\right|^2
=|p_z|^2\prod_{i=1}^R(1+x_d^2y^2l_i^2).
$$

For an eigenvalue \(\mathrm i\eta\) of \(B_z\),

$$
\left|1+(1-\mathrm i\epsilon)x_d\mathrm i\eta\right|^2
=(1+\epsilon x_d\eta)^2+x_d^2\eta^2
\ge x_d^2\eta^2.
$$

The terminal covariance therefore gives

$$
|p_z|x_d^h\prod_{i=1}^hl_i
\le s_d^{-h}\sup_{2h\ {\rm rows}}|F_z|.
$$

Extracting the \(y^{2h}\) coefficient and retaining all permutation signs yields

$$
[y^h]H_{d,U}(y,0)
\le\sqrt{\binom Rh}\,s_d^{-h}
\sup_{2h\ {\rm rows}}|F_0|.
$$

The limit \(\epsilon\to0\) is legitimate because the undivided finite Pfaffian words are jointly continuous on the compact row-sphere product. No lower bound on \(|p_z|\) and no invertibility at \(z=0\) is required.

## Lower constants

At \(\sigma_0<1\), the unnormalized first moment satisfies

$$
\frac{\sigma_0\partial_sH_d(\sigma_0,0)}{Z_0}\ge1.
$$

At the complementary calibration with \(\sigma<1\), the same quantity is at least \(3/4\), because \(A\le R\), \(\Pr(B>0)\le\lambda\), and \(\mathbb E A=1\). At the capped value \(\sigma=1\), the lower bound instead follows directly from \(M(0)\ge1\).

Set

$$
q=2\sqrt R\,sM(0),
$$

using \(s_d\ge1/2\) and \(\sqrt{\binom Rh}\le R^{h/2}\). If \(q\le1/3\), evenness restricts the first moment to even \(h\ge2\), and

$$
\sum_{\substack{h\ge2\\h\ {\rm even}}}hq^h
\le\frac{2q^2}{(1-q^2)^2}
\le\frac9{32},
$$

contradicting the lower moment \(3/4\). Hence

$$
\frac1{6\sqrt R\,s}<M(0).
$$

At \(s=1\), \(M(0)\ge1\) supplies the endpoint case. This proves the claimed square-root rank loss and the two-sided bounds for \(M(0)\) in both calibration settings.

## Singular fields and finite algebra

The imaginary-shift argument first avoids the finite set of roots of \(\det D_z\). Every undivided ordered word is a finite polynomial in the mass, so the inequalities extend to singular fields and \(z=0\) by continuity. The checker explicitly includes zero eigenvalues and records singular cases.

The synthetic sharpness example uses one width and \(R/2\) identical quartets with response eigenvalues \(\pm\mathrm iL/x_d\), each twice. It gives

$$
\frac{H_d(s,0)}{Z_0}
=(1+L^2s^2)^{R/2},
\qquad
\sigma_0=\frac1{L\sqrt{R-1}},
\qquad
M(0)=\max\{1,s_d\sqrt{1+L^2}\}.
$$

Thus the \(\sqrt R\) loss in the lower bound cannot be improved from these finite overlap identities alone. This example is algebraic and is explicitly not a physical Wilson gauge realization.

## Physical limitations

The proof does not establish a uniform positive lower bound on \(\sigma\), a bounded physical source observable, a positive physical limiting mass, or a continuum limit. Its displayed bounds concern \(M(0)\), using the homogeneous threshold \(\sigma_0\) and the complementary threshold \(\sigma\); it does not compare \(M(0)\) with \(M(m)\) at a positive mass. The observed-width family enters through nested finite-dimensional maps and does not by itself control arbitrary physical overlap observables outside the stated terminal algebra.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
