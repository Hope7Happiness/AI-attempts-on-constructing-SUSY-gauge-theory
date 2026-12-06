# Independent review of the square-root terminal pressure bound

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Reviewed [the combined proof](square_root_terminal_pressure.md), Git blob `f14ea72bb8e297fcab0171e4a9d775d05e30c907`.

On the auxiliary periodic torus of side $2L$, each rooted internal link is a product of at most three conjugated $1\times\ell$ rectangles with $\ell<L$. Its mean squared chord is at most $54L\log 2/\beta$ by the [rectangle estimate (2)](original_plaquette_one_face_comparison.md) and Cauchy–Schwarz. Markov's inequality for the sum over all $16$ boxes bounds every individual box sum by $C_0L^5/\beta$ simultaneously with probability at least $3/4$. For the fixed strip threshold $s$ the exceptional sup probability is at most $C L^4\exp[L\log(2^{3/2})-\beta s^2/(4L)]$ by the [same-slab estimate (5)](original_plaquette_one_face_comparison.md). Choosing $L\le\varepsilon\sqrt\beta$ as in the source makes this at most $1/4$. Thus the simultaneous small-chart event has original periodic pure probability at least $1/2$. Conjugation invariant chord and principal-log bounds are measurable in the rooted forest coordinates. Dropping crossing weights, each bounded by one, then integrating crossing Haar variables gives $Z_{\rm good}^{16}\ge Z_{\rm per}(2L)/2$.

For the opposite estimate, the tangential boundary records of an open box use at most $C L^3$ links. Partitioning each into at most $C\beta^3$ bins gives a fixed joint bin carrying at least $\exp[-C L^3(1+\log\beta)]Z_{\rm box}$. Reflect all odd box coordinates, including their trees. On each singly crossed face the paired tangent links pull back to the same reference edge with the same possible inversion. Their chord distance is at most $\beta^{-1}$. The two crossing links lie in the identity ball of radius $\beta^{-1}$. Thus the face chord is at most $3/\beta$. Doubly crossed faces have chord at most $4/\beta$. Each shifted Wilson loss is at most $8/\beta$ and the smooth positive collar contributes at most $C/\beta$ to the negative logarithm. Each independent crossing Haar ball has mass at least $c\beta^{-3}$. Normalized site-frame variables on the open rooted trees integrate to one, including when crossing links are written in those frames by left and right translation. The $16$ copies and $C L^3$ crossing links therefore give
$$
 \log\frac{Z_{\rm box}}{Z_{\rm good}}
 \le \frac{\log 2}{16}
 + \frac1{16}\log\frac{Z_{\rm box}^{16}}{Z_{\rm per}(2L)}
 \le C L^3(1+\log\beta).
$$
This calculation uses the unrestricted open integral to compare with the auxiliary periodic integral. On the physical torus select the joint boundary bins inside the good open event. This second selection costs another $C L^3(1+\log\beta)$ per box. For $V=N^4$ there are $V/L^4$ boxes, $4V/L$ crossing links and $6V[1-(1-1/L)^2]$ crossing faces. The matched bins glue across periodic wraps since $N/L$ is even. Thus the logarithmic cost $\log(Z_1/Z_{\rm retained})$ is at most $CV(1+\log\beta)/L$. The shifted partition comparison uses $Z_1\le Z_{\rm box}^{V/L^4}$.

For the radial change there are exactly $m=4V-(V/L^4)(L^4-1)=3V+V/L^4$ independent links, including all crossing links. In the principal quaternion log coordinates with eigenangles $\pm r$, normalized Haar density relative to Euclidean three-volume is
$$
 J(r)=\frac{1}{2\pi^2}\left(\frac{\sin r}{r}\right)^2 .
$$
It decreases on $[0,\pi)$ since $\sin r-r\cos r=\int_0^r u\sin u\,du\ge0$. At $1-\beta^{-2}\le t\le1$ every retained coordinate $X_e$ and $tX_e$ lies in the same injective chart. The inverse substitution $Y=tX$ has combined Haar ratio
$$
 t^{-3m}\prod_{e\ {\rm independent\ links}}
 \frac{J(|Y_e|/t)}{J(|Y_e|)}
 \le t^{-3m}\le \exp(24 V/\beta^2)
$$
for $\beta^2\ge2$. Along this real interval a face changes by chord at most $4d_*(1-t)$ by unitary telescoping, with $d_*$ the common small link-log bound. The full real paths lie in a fixed compact positive collar, so the sum of log collar changes is at most $CV(1-t)$. Taking the trace bounds the Wilson deficit change by the same face chord. The Wilson log cost summed over all faces is at most $C\beta V(1-t)$. If $p(U)$ denotes the true massless Pfaffian and $d\mu$ the shifted pure weight in this forest chart, positivity and the unrestricted image bound now give for each $t$
$$
 \int_{\rm retained}p(\exp(tX))\,d\mu(X)
 \le e^{CV/\beta} Z_0 .
$$
Neither a radial invariance of the boundary bins nor one-to-one parametrization across different values of $t$ is needed.

The squared logs sum to at most $CV(L/\beta+1/(L\beta^2))$. The [quadratic complex estimate](quadratic_pfaffian_comparison.md) therefore bounds the logarithm of the maximum modulus of the normalized Pfaffian on $|z|\le4$ by $CVL/\beta$. Its value at zero is one. The [real-ray estimate (3)](massless_relative_pressure.md) bounds the loss in its nonnegative interval mean by $CVL(1+\log\beta)/\beta$ in logarithmic units. Integrating this lower bound over the retained domain, then applying the fixed-$t$ upper bound, yields
$$
 \log\frac{p(1) Z_1}{Z_0}
 \le CV\left[
 (1+\log\beta)\left(\frac1L+\frac{L}{\beta}\right)
 +\frac1\beta\right].
$$
Here $p(1)$ is the original free thermal Pfaffian. The selected ternary $L$ lies between $\varepsilon\sqrt\beta/3$ and $\varepsilon\sqrt\beta$. The [quaternion-frame upper pressure](quaternion_averaged_gauge_frame.md) and [fieldwise contact bound](terminal_spectral_probability.md) give the stated two bounds on the full terminal normalization in true $Z_0$ units. Its cutoff-uniform upper bound remains open.

Independent scope review by OpenAI Codex. Accepted for the stated finite-volume estimates along the thermal sequence.
