# The actual tagged October scalar and curvature-restricted terminal gauge margin

Use the merged [complete fixed-depth signed-history expansion](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/2bc49aaff6fcbe8e9540c05a3938772989327073/n1/research/stage45_october_signed_history_20261128/README.md), especially Sections 2–4. Fix its admitted depth \(k\ge2\), \(n_{\rm term}=N/3^k\), and a fixed admitted terminal background \(V\) (the same in both spin structures). Let \(Z_\sigma(V;\chi,\eta)\) be the actual unnormalized density after \(k\) tagged compact October blocks, with the original pin and its normalization and all intermediate histories integrated. For some \(K_k,a_k>0\),
\[
 \left|\log\frac{Z_\sigma(V;0,0)}{Z_\tau(V;0,0)}\right|
 \le \epsilon_{k,N}:=K_k n_{\rm term}^4 e^{-a_k n_{\rm term}} .
\]
The estimate is uniform on the whole admitted real terminal curvature rectangle, including holonomy. It is for the positive conditional bodies of the same W5 law, not the unpinned signed partition or a phase average.

## Proof: pay the spin-dependent scalar reference

The exact Section 4 scalar factorization is \(Z_\sigma(V;0,0)=A(V)\,\det(T_{p,\sigma})^{-1}\Xi_\sigma(V;0,0)\). The cutoff \(p\) is the source's polynomial order, not the terminal side. \(A(V)\) consists of the original kernel constants, the stationary gauge factor, gauge tilt at the Taylor point (here zero), the factor \(g^{d_k n_{\rm term}^4}\), principal Haar densities, \(p_r^{n_{\rm term}^4}\), onsite Pfaffians, and the gauge whitening Jacobian. These are equal in both spin structures. The same stationary gauge history and tag law are used; the good/bad partition is entirely bosonic. The fixed-depth fermion reference gap and absolute bounds are uniform over spin choices as in the local source-tail argument.

In the notation of Section 2, \(T_{p,\sigma}=\lambda^{-1/2} f_p(X_\sigma)\), \(X_\sigma=I-M_{*,\sigma}/\lambda\), \(\|X_\sigma\|\le q<1\), and \(f_p(z)=\sum_{s=0}^p\binom{2s}{s}z^s/4^s\). Choose \(q'\in(q,1)\). On \(|z|\le q'\), \(f_p\to f_\infty=(1-z)^{-1/2}\) uniformly; \(f_\infty\) is bounded away from zero there. Choose the cutoff in the original proof large enough that \(f_p/f_\infty\) is within \(1/2\) of 1, before its threshold and \(g\) are chosen. Thus \(\log f_p\) is analytic with branch zero at \(z=0\), and its Taylor coefficients satisfy \(|a_s|\le M_k(q')^{-s}\) for a uniform \(M_k\). By the convergent operator power series,
\[
 \log\det T_{p,\sigma}=-\tfrac{d}{2}\log\lambda
                        +\sum_{s\ge1}a_s\operatorname{Tr} X_\sigma^s ,
\]
where \(d=12\sum_{j=0}^{k-1}(N/3^j)^4=O_k(n_{\rm term}^4)\). The determinant has the positive oriented branch: interpolate \(X_\sigma\) to \(t X_\sigma\), \(0\le t\le1\). The real coefficients and \(\Gamma_5\)-Hermiticity give real determinant, the disk no-zero property prevents any sign change, and \(f_p(0)=I\). The displayed logarithm is the continued real logarithm.

Fix \(R_k\ge1\) so that each entry of the finite-range \(X_\sigma\), with its actual link words, has a representation supported on paths whose lengths in terminal cell steps are at most \(R_k\). A term of \(\operatorname{Tr} X_\sigma^s\) is a closed word. For \(sR_k<n_{\rm term}\) it does not wind, so the relative spin signs cancel exactly. Long trace terms are bounded by \(d q^s\) for each spin in operator norm. Cauchy's bound and the geometric tail give
\[
 \bigl|\log\det T_{p,\sigma}-\log\det T_{p,\tau}\bigr|
 \le \frac{2d M_k}{1-q/q'} (q/q')^{\lceil n_{\rm term}/R_k\rceil}.
\]

Section 4 bounds the **pre-subtraction** connected logarithm \(\log\Xi_\sigma\) (including its body) by a rooted exponential support norm. Every labeled scalar activity of support \(Y\) with \(|Y|<n_{\rm term}\) agrees in the two spins: all \(T_p,P_p\), shift and collar paths are included in the support, and the relative flat spin cocycle on it is an exact cellwise sign conjugation. The onsite Berezin substitution is orientation-preserving; it is not division by an individual fine Pfaffian. Summing only the winding tail gives \(O_k(n_{\rm term}^4 e^{-b_k n_{\rm term}})\). At real variables use the real part of this connected logarithm: its exponential is exactly the actual positive scalar \(\Xi_\sigma\), so no branch comparison is needed. Combining with the reference determinant pays every scalar spin difference.

## Actual terminal gauge averaging, with retained odd slots not integrated

Let \(\Omega\) be any common measurable subset in the admitted terminal rectangle with positive terminal Haar measure (or another same positive finite gauge reference). Define the actual pinned-terminal scalar probabilities
\[
 \mu_\sigma(dV)=\frac{\mathbf1_\Omega(V) Z_\sigma(V;0,0)\,dV}
                         {\int_\Omega Z_\sigma(V;0,0)\,dV}.
\]
They are defined without absolute-value reweighting. Their likelihood ratio is in \([e^{-2\epsilon_{k,N}},e^{2\epsilon_{k,N}}]\), by the uniform scalar comparison both pointwise and for the denominator. Consequently the signed measure total-variation norm is at most \(e^{2\epsilon_{k,N}}-1\).

Let \(\pi_P\) keep only the odd slots of a fixed connected, commonly framed source patch \(P\). The fixed-depth source-tail proof also applies to the standard normalized \(F_\sigma=\pi_P[Z_\sigma(V;\chi,\eta)/Z_\sigma(V;0,0)]\): the finite-range reference retained exponent, which no longer cancels, has path-expanded supports and obeys the same short-activity equality. Its coefficients and the whole restricted logarithm obey the original rooted estimate. Thus \(F_\sigma\) has norm bounded by \(e^{C_k|P|}\), and its spin difference tends to zero exponentially uniformly for \(V\in\Omega\). This compares actual separately normalized stochastic histories; no auxiliary spin average is introduced.

Set \(A_\sigma=\int_\Omega F_\sigma\,d\mu_\sigma\), \(B_\sigma=A_\sigma|_{\eta=0}\). The actual restricted integrated marked/unmarked ratio is \(A_\sigma B_\sigma^{-1}\), not the integral of fixed-\(V\) ratios. Because \(B_\sigma\) has scalar body one, its inverse is a finite geometric expansion of degree at most the number of retained odd generators on \(P\). Its norm and the inverse-difference identity are uniform in \(N\) at this fixed \(k,P\). The uniform source comparison plus the likelihood-ratio bound above therefore compare the actual integrated ratios at error \(O_{k,P}(n_{\rm term}^4 e^{-\tilde a_k n_{\rm term}})\). Terminal Majorana variables remain pinned/retained: integrating them, removing the curvature restriction, taking the physical critically tuned limit, and allowing depth to grow quantitatively require new estimates. No E07/C17 decision follows.


Independent internal AI review checked the positive determinant branch, finite closed-word no-winding threshold, all scalar prefactors on the identical tagged gauge history, and the exact integrated marked/unmarked quotient with retained Grassmann slots. No further physical positivity or score is claimed.
