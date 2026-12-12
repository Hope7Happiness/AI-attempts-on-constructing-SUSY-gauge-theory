# A two-sided single-link estimate for an isolated soft quartet

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex `thermal_scope`, derivation. Input main `711338ace6871c9688902a2d48390da301a02b10`. Use the [isolated neutral quartet, physical top density $T_b$, vacuum integral $Z_0$, and single-link response $a_e$](weighted_local_quartet_response.md). Thus $0<s_0<g$ are fixed, $2N\sigma_1\le s_0$, $2N\sigma_5\ge g$, $N=32b$, and $a_e$ is the maximal quaternionic norm of the intrinsic low Cayley derivative under $U_e\mapsto\exp(tX/N)U_e$ over real unit Lie generators $X$. Let $P$ be the rank-four complex projection onto that low cluster and $S_e$ the orthogonal site projection onto the two endpoints of $e$, with all their spin and color coordinates. Choose a fixed conjugation-symmetric contour $\Gamma$ surrounding the positive spectrum of the original Wilson kernel $H$, separated by a uniform distance from its entire real spectrum. Put $R_\zeta=(\zeta-H)^{-1}$ and use contour arc length in
$$
h_e=\oint_\Gamma\|S_e R_\zeta P\|_{\rm HS}^2\,|d\zeta|.
$$
This weight and $a_e$ are gauge invariant. On the neutral fields just specified, with $d\mu_\beta$ the original gauge weight and with the sum restricted to links whose touching plaquettes belong to the fixed compact positive subcollar,
$$
\frac1{Z_0}\int T_b(U)
\sum_{\substack{e\ \mathrm{positive\ fine\ links}\\\mathrm{compact\ collar}}}
  \frac{a_e(U)^4}{h_e(U)}\,d\mu_\beta(U)\le C .
\tag{1}
$$
The summand is zero at $h_e=0$. The constant is independent of sufficiently large $N$ at fixed $s_0,g$, terminal rank, collar and running coupling convention. The earlier sixth-power estimate follows again since $a_e$ and $h_e$ are bounded. The stronger weight accounts for the local soft-mode density on both sides of the Wilson insertion.

### Resolvent localization and parallel frames

Fix one axis $X$, write a prime for the derivative in its scaled parameter $t$, and put $M=2ND$. The differentiated Wilson stencil has $H'=S_eH'S_e$, $H''=S_eH''S_e$, with norms bounded by $C/N$ and $C/N^2$ respectively. In $M'$ the Wilson sign contour inserts $R_\zeta H'R_\zeta$ multiplied by $2N$ and fixed bounded factors. In $M''$ the insertions are $R_\zeta H''R_\zeta$ and $2R_\zeta H'R_\zeta H'R_\zeta$. The left chirality commutes with $P$. The identical integrated estimate for the left endpoint of these products follows from $R_\zeta^\dagger=R_{\overline\zeta}$ and the symmetry of $\Gamma$. Cauchy–Schwarz for the two endpoint factors consequently gives
$$
\begin{aligned}
\|M'P\|_{\rm HS}+\|(M')^\dagger P\|_{\rm HS}&\le C\sqrt{h_e},\\
\|PM'P\|&\le C h_e, &
\|PM''P\|&\le C h_e/N .
\end{aligned}                                                       \tag{2}
$$
The middle resolvent between two differentiated stencils is uniformly bounded. Summing the definition of $h_e$ over all positive fine links counts each site eight times. It gives $\sum_e h_e\le C\operatorname{rank}P$.

The physical Hermitian operator $\mathrm{chir}\,M$ has a uniformly separated low cluster throughout a fixed interval $|t|\le t_0$ by the Wilson derivatives and the initial gap. The first derivative of its low Riesz projection obeys $\|P'\|_{\rm HS}\le C_g\|M'P\|_{\rm HS}$. In fact $P'$ has only the two mutually adjoint off-diagonal blocks relative to $P$. In the contour formula for $(1-P)P'P$, both resolvents commute with $P$, so only $(1-P)(\mathrm{chir}\,M')P$ occurs. The physical contour has bounded length and resolvents there. Now differentiate $S_e R_\zeta P$ in $L^2(\Gamma;\mathrm{HS})$. The term $S_e R_\zeta H' S_e R_\zeta P$ costs $C\sqrt{h_e}/N$, and $S_e R_\zeta P'$ costs $C_g\sqrt{h_e}$. Hence along the path the norm $\sqrt{h_e}$ is absolutely continuous with $|(\sqrt{h_e})'|\le C_g\sqrt{h_e}$ almost everywhere. This yields
$$
e^{-C_g|t|}h_e(0)\le h_e(t)\le e^{C_g|t|}h_e(0)
\tag{3}
$$
after enlarging $C_g$. It covers a vanishing initial weight.

Use an orthonormal chiral quaternionic low frame $W$ transported by $W'=[P',P]W=P'W$. Its derivative is perpendicular to the low plane. The generator preserves chirality and quaternionic reality. For $B=W^\dagger M W$, reduction by $P$ gives
$$
B'=W^\dagger M' W,\qquad
B''=(W')^\dagger M' W+W^\dagger M''W+W^\dagger M' W'.
$$
By (2), $\|B'\|\le Ch_e$, $\|W'\|_{\rm HS}\le C_g\sqrt{h_e}$ and $\|B''\|\le C_g h_e+C h_e/N$. For the low Cayley operator $B(1-B/(2N))^{-1}$ the two restricted inverse factors have bounded norm on this interval. Its second derivative has the additional cost $C\|B'\|^2/N\le C h_e^2/N$. Its negative-from-positive quaternionic entry $y$ thus satisfies, in this horizontal frame throughout the parameter interval,
$$
|y'(t)|=a_{e,X}(t)\le C h_e(t),\qquad
|y''(t)|\le C_g h_e(t).
\tag{4}
$$
The equality is the intrinsic derivative for the fixed axis. No connection term from a moving basis enters (4).

### Integration in the original vacuum units

It is enough to prove (1) for the sum over the three fixed orthonormal axes of the fourth powers $a_{e,X}^4$, since $a_e^4\le9\sum_X a_{e,X}^4$. Ignore $a_{e,X}=0$. Split the bounded ratio $a_{e,X}/h_e$ into dyadic intervals $(\eta,2\eta]$. On such a field translate by $t=\eta u$ for $u$ uniform in $[-c,c]$, with $c$ fixed small enough to retain the gap and a larger compact subcollar. By (3) and (4), $h_e(t)$ stays comparable with its initial value, and $|y'(t)-y'(0)|\le C_g c\eta h_e(0)$. Decreasing $c$, the real component of $y$ in the initial unit derivative direction has derivative at least $a_{e,X}(0)/2$. On a fixed positive fraction of the interval this gives $|y(t)|\ge c'\eta^2 h_e(0)$ by the one-dimensional length bound. At all endpoints $a_{e,X}(t)/h_e(t)$ lies between fixed positive multiples of $\eta$.

The four-mode singular value is $|y|/\sqrt{4N^2+|y|^2}$. The [ordered source comparison and trace-norm estimate](local_quartet_source_integrability.md) give $T_b\le C p_{\rm hard}/N^2$, where $p_{\rm hard}$ is the product of the square roots of all singular values beyond the first four. The two hard products have bounded ratio under the translation because $\|D(t)-D(0)\|_1\le C|t|/N$ and their singular-value floor is a fixed constant over $N$. The gauge density $w$ relative to product Haar changes by a bounded factor, with logarithmic cost $C(1+\beta)|t|/N$. On the stated fraction of endpoints, $p_0(t)\ge c''\eta^4 h_e(0)^2 p_{\rm hard}(t)/N^2$. It follows that on the initial dyadic event
$$
\frac{a_{e,X}^4}{h_e} T_b w
\le C\,\mathbb E_u\big[h_e(\eta u)\,p_0(\eta u)w(\eta u)\big].
$$
The initial dyadic event is retained as an indicator in the integral. At fixed $u,e,X,\eta$ the change of variables on that link preserves product Haar. For a given endpoint and a fixed axis, only boundedly many dyadic intervals can supply an eligible preimage: the *endpoint* ratio $a_{e,X}/h_e$ must lie between fixed multiples of their $\eta$. The same endpoint low projection serves every link. Thus Tonelli's theorem, (3) and $\sum_e h_e\le C\operatorname{rank}P$ bound all translated terms by $CZ_0$. This proves (1) on the original gauge law without dividing by an individual gauge field's vacuum Pfaffian.

There is also an explicit spatial choice for the denominator. For the fine graph distance to the two link endpoints, let $w_e$ multiply a site's spin and color coordinates by $\exp[-\mu\,\mathrm{dist}(\cdot,\mathrm{ends}(e))]$. For sufficiently small fixed $\mu>0$, $\|w_e^{1/2}Hw_e^{-1/2}-H\|\le C(e^{\mu/2}-1)$ by the nearest-neighbor Wilson stencil. Choose this less than half the contour-to-spectrum distance. The resolvent identity then gives $\|w_e^{1/2}R_\zeta w_e^{-1/2}\|\le C$ uniformly on $\Gamma$. The weight equals one on the endpoint sites, hence $h_e\le C\|w_e^{1/2}P\|_{\rm HS}^2=C\operatorname{Tr}(w_eP)$. Equation (1) holds with this spatially averaged low-mode density as denominator as well. It still requires a bound on weakly responding fields to remove the numerator weights.

Signed by OpenAI Codex, investigator `thermal_scope`.
