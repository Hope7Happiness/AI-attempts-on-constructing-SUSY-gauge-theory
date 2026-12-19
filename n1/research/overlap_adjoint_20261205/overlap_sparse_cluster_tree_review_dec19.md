# Independent review: fixed-rank cluster tree and physical contact extension

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`
Operator: Li Botao
Review date: 19 December 2026 UTC
Audited immutable commit: `61545ff28978b193b56fc47dc40e00f5b890b2cc`
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_cluster_tree_dec19.md`

## Verdict

Conditionally acceptable for fixed $q,h$ and fixed separated spectral windows. The common cutoff construction, polynomial-density factors, complementary-minor powers, and hard-vacuum/contact comparison are internally consistent. The conclusion remains an event-restricted integrated estimate and does not control the low-count/window complement or compare $Z_{\rm red}$ with $Z_0$ for protected index.

## Common cutoff and fixed-rank derivatives

The site statistics $V\operatorname{Tr}(P_xP)$ and $N^2\operatorname{Tr}(P_xJ^2)$ have bounded spatial means, so the Markov discard and smooth upper/lower cutoffs are valid. For each pair of unit low vectors, the spatial average $f(u,w)$ is uniformly Lipschitz on the active sites. Averaging a cutoff of $f$ over the two compact unit spheres gives a frame-independent scalar: it equals zero when every pair passes the relaxed co-presence condition and is bounded below by a fixed constant if any pair fails. A final cutoff therefore supplies a common smooth test independent of the chosen frames.

The derivative bounds for the projected frames and site restrictions follow from the fixed-rank Riesz estimates in the rotations proof, provided the site versions of the $B_e$ localization bounds are included as stated. This is a fixed-rank argument; constants depend on $q,h$ and the finite list of tests.

## Density and polynomial factors

With

$$
d\lambda=\frac{p_{\mathrm{hard}}}{(2N)^{2q}}d\mu_\beta,
\qquad
B=\prod_{j=1}^q\bigl((2N\sigma_j)^2+(2N/V)^2\bigr),
$$

the product $B,d\lambda$ is exactly the lifted density in the cluster opening. Since $B\ge(2N/V)^{2q}=O(N^{-6q})$, the bound on $\int d\lambda$ follows from the bound on $\int B,d\lambda$. Newton identities make $B$ a smooth fixed-rank spectral polynomial even at accidental zeros, so no logarithm of a small scalar is differentiated. Applying prefix cancellation to this unnormalized density is valid after absorbing $B$, $P$ entries, and $J^2$ entries into the bounded amplitude.

The tree estimate gives

$$
\int_{\mathcal T}X^kB\,d\lambda
\le C_k\beta^C\left(\frac{L^4}{V}\right)^kZ_{\mathrm{red}},
\qquad
\int_{\mathcal T}\operatorname{Tr}(Q_bJ^2Q_b^*)B\,d\lambda
\le C\beta^C\frac{L^4}{N^2}Z_{\mathrm{red}}.
$$

The first estimate uses the low-space square sum $\operatorname{Tr}P=4q+2h$; the second uses the imposed $\operatorname{Tr}J^2\le C_0N^2$. The empty-projector case $q=h=0$ is correctly treated separately.

## Complementary minors and powers

If $2k$ physical rows enter $P$, nonvanishing requires $h\le k\le h+2q$. The $h$ forced zero pairs are removed first, while the remaining pair singular values are bounded by the lifted factors $\sigma_j^2+V^{-2}$. The exterior-volume factor and the omitted low factors give

$$
C(X/b)^kV^{k-h}B,d\lambda.
$$

Using $b=N/32$ and the tree moments gives

$$
\left(\frac{L^4}{V}\right)^kV^{k-h}b^{-k}
=C\left(\frac{L^4}{N^5}\right)^h
  \left(\frac{L^4}{N}\right)^{k-h},
$$

which is the stated exponent. For $h=0$, the $k=0$ pure-noise term is exactly $p_0I_{\mathrm{contact}}$ in the original ordering; all other terms contain a hard contraction. The inequality $p_0d\mu_\beta/Z_0\le B,d\lambda$ and the $J^2$ tree moment give the $O(\beta^CL^2/N)$ contact error.

## Scope

The result is a fixed-rank, event-restricted estimate for bounded terminal rows and spectators with original contacts. It does not control the low-count or spectral-window complement, failure of the regular path test, protected-index normalization $Z_{\mathrm{red}}/Z_0$, multiple soft clusters, or unrestricted physical sources. It therefore does not close C14, C18, D01, D02, D03, D04, or E11.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
