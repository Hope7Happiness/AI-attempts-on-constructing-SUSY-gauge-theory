# Independent review of overlap optimal pair cost

## Verdict

Conditional acceptance. The two calibrated means, the mass-range construction, the complex disk estimate, the contact reconstruction, and the lower and upper \(1/\sigma\) bounds are algebraically consistent under the cited overlap suppliers. Singular massless fields are handled by continuity of the finite Pfaffian polynomials rather than by an inverse at zero. No P0 or P1 contradiction was found.

The result is a finite-volume, supplier-conditional source-cost statement. It does not prove a cutoff-independent lower bound on \(\sigma\), a bounded physical observable, a positive physical limiting mass, or a continuum-limit source estimate.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | ab32645a43c118bf75f781230d66b7485e71951c |
| Reviewed tree | bb29d5a8b60af159b2140f7c0397a92cb5dc7aba |
| Reviewed parent | b15e38ae6d548a700ee2ac0e53a70537ed66590f |
| Input-main identifier | 9f54d94d48165dce1e401854e8ceed08beee650b |
| Input tree | 60c30c7f0dddc789e87081ede3ea2ce5d945e952 |
| Proof blob | 4a6d6eb7ee4bc7cf5b1702a0e86edee6ab995392 |
| Checker blob | 3286263b97f862d8093fcc504faa5c765448afb8 |

## Dependency pins

| Supplier | Blob |
|---|---|
| overlap zero-centered disk | b46233a76f1928e085a4d9e824a73237405caea2 |
| overlap calibrated sea | 59bf085ff794429fb746a0aa82717348afa39556 |
| overlap fixed complement | 1adbec367f964786ffc487a36fb5c5c07582f67e |
| overlap mass-mark covariance | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| overlap susceptibility gain | 593b04916c6f8c1c9209a09a82a5260fd583ff32 |
| overlap exterior marks | 224600591d631afdbf8ff4699f3f48db438a3905 |
| overlap normalized nodes | 53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657 |
| overlap finite-rank source bound | 91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10 |

The cited blobs were present in the reviewed checkout. The target commit changes only the proof and its checker; the parent-to-target diff is clean.

## Checker replay

The pinned checker produced:

    Overlap optimal pair cost: 6012 exact assertions

The replay covers both calibrations, the contact Pfaffian identity, positive coefficient reconstruction, singular-value factors, and both directions of the \(1/\sigma\) estimate. It does not certify the analytic supplier theorems.

## Calibrated means and mass range

Let \(A\) and \(B\) be the terminal and complementary nonnegative counts, with \(A\le R\) and even \(A+B\). The homogeneous calibration supplies

$$
\mathbb E_{u,u}(A+B)=1,\qquad
\mathbb E_{u,u}A\le C_r\delta,
\qquad
u\le\frac{64}{N}.
$$

For \(0<\lambda\le1/(4R)\), the complementary calibration solves

$$
\mathbb E_{s,t_\lambda(s)}B=\lambda.
$$

At \(s=u\), coefficient positivity gives

$$
\mathbb E_{u,t_\lambda(u)}A
\le \frac{H_b(u,u)}{Z_0}\mathbb E_{u,u}A
\le 2C_r\delta<1.
$$

Thus the point with \(\mathbb E A=1\) satisfies \(\sigma>u\). At \((\sigma,t_\lambda(\sigma))\), the mean total is at most \(1+\lambda\), and the first nonzero total count is two. Hence

$$
H_b(\sigma,t_\lambda(\sigma))
\le\frac{2Z_0}{1-\lambda}.
$$

If \(t_\lambda(\sigma)\ge u\), monotonicity and the \(B\)-mean give

$$
\frac{2\lambda Z_0}{1-\lambda}
\ge \lambda H_b(\sigma,t_\lambda(\sigma))
\ge H_b(u,u)\mathbb E_{u,u}B
\ge(1-C_r\delta)Z_0,
$$

contradicting \(\lambda\le1/(4R)\) for \(R\ge2\). Therefore

$$
0<t_\lambda(\sigma)<u<\sigma,
\qquad
d=x_b t_\lambda(\sigma)<m_0=x_bu.
$$

The ratio bound follows from the calibrated terminal share. If \(\sigma<1\), comparison of every monomial to \((u,u)\) gives

$$
1\le2C_r\delta\left(\frac{\sigma}{u}\right)^R,
\qquad
\frac{\sigma}{u}\ge c_r\delta^{-1/R}.
$$

If \(\sigma=1\), \(1/u\ge N/64\) dominates the unbounded quantity \(\delta^{-1/R}\), because \(\beta\) is comparable to \(\log N\) while \(R\) is fixed. No uniform lower bound on \(\sigma\) is assumed.

## Upper bounds and complex mass

The zero-centered disk estimate applies with \(s=\sigma\) and \(t=t_\lambda(\sigma)\), since \(t/\sigma\to0\). The calibrated vacuum estimate gives

$$
\int\sup_{|z|\le d}\sup_{2h\ {\rm rows}}|F_z|\,d\mu_\beta
\le
\left(\frac2{\sigma}\right)^h
\frac{2Z_0}{1-\lambda}.
$$

For \(|z|\le d/2\), evenness and coefficient positivity give

$$
|Z_z-Z_0|
\le\left(\frac{|z|}{m_0}\right)^2(Z_{m_0}-Z_0)
\le\frac{Z_0}{4}.
$$

Thus \(Z_z\ne0\) and division by \(Z_z\) costs only a fixed factor. Taking the maximum over \(h\le R\) yields

$$
M(z)\le\frac{C_r}{\sigma}
\qquad (|z|\le d/2),
$$

and the real bound \(M(m)\le C_r/\sigma\) holds through \(0\le m\le d\), including the physical point \(m=d\).

## Contact identity and singular cases

For \(m=x_bw>0\), set \(D_m=D+m(1-D)\) and

$$
B_m=Q_b(1-D)D_m^{-1}Q_b^T.
$$

The mass identity is

$$
\frac{H_U(w+y,w)}{p_m}
=\frac{\operatorname{Pf}[(1+x_byB_m)C^{-1}]}
{\operatorname{Pf}(C^{-1})}.
$$

The terminal covariance is

$$
\Sigma_m=-s_b[1+(1-m)x_bB_m]C^{-1},
$$

so

$$
(1+x_byB_m)C^{-1}
=\left(1-\frac{y}{1-m}\right)C^{-1}
-\frac{y}{s_b(1-m)}\Sigma_m.
$$

For \(0\le y=\sigma\le1\) and \(m\le m_0\le1/2\), the two scalar coefficients have moduli at most \(1\) and \(4\sigma\). Expanding on even coordinate subsets, retaining the permutation signs, and using the complementary charge minor of modulus at most one gives

$$
H_U(w+\sigma,w)
\le p_m+
\sum_{\substack{1\le h\le R\\{\rm terminal\ pairs}}}
{r\choose2h}(4\sigma)^h
\left(\sup_{2h\ {\rm rows}}|F_m|\right).
$$

At singular \(D_m\), and at \(m=0\), the same inequality follows by continuity of the finite undivided Pfaffian polynomials after the finite coordinate expansion. No inverse at the massless field is used.

## Lower bound and constants

At the complementary calibration with \(\sigma<1\), \(A\le R\), \(\mathbb E A=1\), and \(\Pr(B>0)\le\lambda\), so

$$
\Pr(A>0,B=0)\ge\frac1R-\lambda\ge\frac{3}{4R}.
$$

Therefore

$$
H_b(\sigma,0)-Z_0
\ge\frac{3}{4R}H_b(\sigma,t_\lambda(\sigma))
\ge\frac{3Z_0}{4R}.
$$

Coefficient positivity gives

$$
H_b(w+\sigma,w)-Z_m
\ge H_b(\sigma,0)-Z_0.
$$

After integration, division by \(Z_m\le2Z_0\), and the contact expansion,

$$
\frac{3}{8R}
\le
\sum_{\substack{1\le h\le R\\{\rm terminal\ pairs}}}
{r\choose2h}(4\sigma M(m))^h.
$$

If \(4\sigma M(m)\le1\), the sum is at most \(2^r4\sigma M(m)\), giving

$$
M(m)\ge\frac{3}{32R\,2^r}\,\frac1{\sigma}.
$$

If \(4\sigma M(m)>1\), the same lower bound follows after weakening the constant. In the capped case \(\sigma=1\), \(M\ge1\) supplies the endpoint case. Hence

$$
M(m)\ge\frac{c_r}{\sigma}
\qquad(0\le m\le m_0),
\qquad
M(m)\le\frac{C_r}{\sigma}
\qquad(0\le m\le d).
$$

The proof does not require the same degree \(h\) to attain the upper and lower maxima.

## Physical limitations

The statement is conditional on the terminal disk, homogeneous calibration, complementary calibration, contact-covariance, and positive-coefficient supplier results. It does not prove \(\inf_N\sigma>0\), a cutoff-independent bound on the positive observable, a positive physical limiting mass, or a continuum limit. It also does not convert the source-cost equivalence into a C14/C18 closure without the missing uniform physical bound.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
