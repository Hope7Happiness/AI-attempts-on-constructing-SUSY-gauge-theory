# Independent review: transported words selected by measured link weights

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable commit: `40ff49004786869a5071c29f8765cf6e4eabd328`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_words_dec19.md`

## Verdict

Conditionally acceptable for fixed ranks, fixed polynomial degree and moment order, words of distinct positive links with length up to $4V$, and the open positive gauge-support domain. The weighted word transformation supplies constants independent of word length and of arbitrarily small positive face margins. The variable-Haar averaging is valid only with scalar weights evaluated on the original field; the document makes that requirement explicit.

The result remains conditional on the cited metric/site/cluster-tree inputs, fixed spectral slack, fixed derivative order, and the charged comparison when $H$ is replaced by its $Z_0$ bound.

## Measures and lift powers

With $z_j=2N\sigma_j$ and $V=N^4$,

$$
 B=\prod_j(z_j^2+4N^2/V),\qquad B_0=\prod_jz_j^2,
$$

gives $B_0d\lambda=p_{\rm red}d\mu_\beta$ and the squared $V^{-1}$ lift for $B$. Since each factor of $B$ is at least $4/N^2$,

$$
 d\lambda\le (N^2/4)^q B\,d\lambda,
$$

so (2)'s second estimate has the correct $N^{2q}$ cost. The charged bound is inherited only on the two-plane event and its fixed relaxation. The alternative $H=Z_{\rm red}$ version does not assert a charged $Z_0$ comparison.

For $q=h=0$, $P=0$ and the physical gap replaces the low-window tests. The word estimates use the local $J$ weights and do not require the spatial cutoff. The stated larger trace allowance can be used only insofar as the cited relative-trace estimate remains available; no spatial-test conclusion is obtained in this rank-zero branch.

## Cutoffs and moment exponents

The lower-height cutoff with $p=\lceil C\log N\rceil$ has differentiated Schatten factors bounded by $(12V)^{1/p}=O(1)$ and explicit $p^l$ trace-product costs. These are absorbed by the allowed $(1+\log N)^{3l}$ derivative budget. Newton identities make the $B$ and $B_0$ derivatives regular at multiple zeros. The deficit derivative is $O(\sqrt V)$ before division by $V/\beta$, and the gauge boundary is excluded by using the open positive support.

For the oscillatory estimate, on the support of $a$ one has $\omega(W)\ge R=N^\epsilon$. Under the word flow the incoming weights are held fixed, so

$$
 W\longmapsto \exp\!\left(Xt\frac{\omega(W)}{\sqrt{1+\omega(W)}}\right)W.
$$

The nonzero Fourier frequency is therefore at least $c\sqrt R$. Metric comparison implies that if a transported amplitude or one of its derivatives is nonzero, the incoming weight is at least $R/2$. Integrating by parts $l$ times gives

$$
 C_lR^{-l/2}(1+\log N)^{3l}\int_{\mathcal D'}d\lambda.
$$

Since $R^{-l/2}=N^{-\epsilon l/2}$ and $l$ is arbitrary but fixed, $l$ can be chosen larger than the required polynomial exponent, including the $V^{2l_0}=N^{8l_0}$ site-list count in the tree expansion. The moment/error exponents are therefore consistent, with the integration-by-parts order chosen after the fixed moment order.

The Fourier decomposition is finite-dimensional for fixed polynomial degree. The three Pauli-circle nonzero-frequency spaces span the centered adjoint polynomial space, and a fixed right inverse keeps the component constants independent of word length.

## Original-field weights in variable Haar averaging

The tree replacement must not transport the scalar weights while averaging a color tensor. The document correctly evaluates $\psi(\omega(W')/R)$, $B$, $B_0$, $p_T$, and other scalar masks on the original field. The telescoping difference then has a centered adjoint factor multiplied by the second original-field weight, so the oscillatory estimate applies even when the auxiliary words intersect the primary word. If weights were evaluated after the independent Haar replacement, the centering argument would not follow from (3).

After averaging a kept component, a component with only one marked occurrence vanishes because the adjoint representation has no invariant vector. Surviving groups contain at least two marked sites and have pairwise tree distance at most $12lR$.

## Tree moment count

For $T=P$ or $J^2$, positivity gives $|T_{xy}|\le p_T(x)p_T(y)$. With

$$
 A_{xy}=\sqrt{p_T(x)p_T(y)}\,\mathbf1_{\{\omega(x,y)\le12lR\}},
$$

the cyclic sum for a surviving group of size $j\ge2$ is bounded by

$$
 |\operatorname{Tr}A^j|\le\|A\|_{\rm HS}^j
   =[VY_T(12lR)]^{j/2}.
$$

Across all groups the marked-site sizes sum to $2l$, so the products of these bounds yield total power $Y_T(12lR)^l$. The row normalization $b^{-4l}=32^{4l}V^{-l}$ cancels the corresponding $V^l$ factor. Repeated sites and odd group sizes are covered by the Hilbert--Schmidt eigenvalue bound. The resulting estimate (5) has the stated exponent.

The $V^{2l}$ list count is harmless only because the oscillatory estimate allows an arbitrarily large fixed integration-by-parts order. No uniformity in a moment order growing with $N$ is proved.

## Collar and growing words

The metric $d_e$ contains $s_f^{-4}$ for each incident face. Thus arbitrarily small positive $s_f$ force the corresponding angular velocities to be small, while the weighted derivative sums satisfy

$$
 \sum_eD_e|z_e|^2\le1,
$$

independently of the number of links. Ordered path sums reduce to powers of this quantity, so no factor depending on $L\le4V$ remains. The short-motion factor-two comparison keeps positive margins positive; the boundary $s_f=0$ is not included and no logarithmic density is evaluated there.

## Scope

The result gives weighted transported-word cancellation and tree moment reduction for fixed ranks, fixed polynomial/moment orders, arbitrary distinct-link words up to length $4V$, and arbitrarily small positive gauge margins. It does not give uniformity in growing derivative or moment order, closing spectral thresholds, zero gauge-weight boundaries, or unrestricted charged normalization beyond the explicitly imported $H$ bound.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
