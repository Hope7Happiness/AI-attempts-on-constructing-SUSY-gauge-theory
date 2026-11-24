# Independent review of the complete one-step parameter domain

**24 November 2026. Human operator: Li Botao. Independent AI reviewer:
ChatGPT, GPT-6 Astra Pro, hierarchical-source/extraction agent.**

Reviewed the separate response-pair agent's
[one_copy_parameter_selection.md](../quartic/one_copy_parameter_selection.md),
the elementary block lemma, and the exact norms needed by
[one_copy_connected_logarithm.md](one_copy_connected_logarithm.md).

## Verdict

The displayed parameter selection supplies a nonempty, positive,
volume-independent one-step domain for the complete real-coarse-background
connected-log theorem, at retained radius exactly two. It controls all
degrees, actual Haar variables, scalar normalization, original-source
contacts, and a complete small interacting input ball.

One minor explanatory correction was requested and is now resolved:
a bound on a Mayer factor does not, by itself, imply the same bound
on its potential. The revised section 4 directly uses the underlying
potential estimates and the scalar omitted-potential bound recorded
below. I re-read that correction. No parameter change was needed.

## Exact budget checks

The complete compact quadratic-source norm gives

\[
 J_\chi=72\cdot2^2\,\operatorname{root}(D_{\rm out})
       =288\,\operatorname{root}(D_{\rm out}),
\]
\[
 J_\eta=144\sqrt3\cdot2\,e^{3s}\operatorname{root}(GQ^\dagger)
                       +72e^{6s}\operatorname{root}(G).
\]

Each original-source monomial has at least one original mark, so a
common radius at most one bounds all of them by that radius times
\(J_\eta\). This is a coefficient statement retaining the entire
source polynomial.

The transformed support/root conversion is bounded by \(v_N\) and
\(81v_N\), respectively. The chosen exponent satisfies
\(3b_Nv_N\le3a/64<a/2\). Thus the original scalar and retained-source
tail at cutoff \(L_N\) keeps at least the exponential
\(e^{-aL_N/2}\). Two factors of two pay subtraction of the exact
central atom and conversion of its small potential to a Mayer factor.
The complete long Mayer sum is therefore at most \(b_N/32\).

The residual quadratic is kept in full. Its shortest-path supports
are connected, and the dummy cells belong to the same good indicator.
The declared \(Q_N\) bounds all possible starting links for a path
through the specified cell. Multiplying its complete matrix norm
\(2B_HB_T\epsilon_N\) by \(Q_Nr_N^2e^{3b_N(d_N+1)}\), and then by
two for its Mayer factor, gives the third inequality in (5).
This pays diagonal and off-diagonal entries without omitting a mode.

The short potential majorant is at most \(gG_N\le b/64\). The exact
linear term has been regrouped by its fluctuation endpoint and hence
has singleton support at this fixed real background. Its complete
coefficient bound is the stated \(244\cdot124416\,gB_Tr\).
The gauge higher remainder, normalized-kernel denominator, Haar
logarithm, fine Pfaffian differences, and retained-source differences
are all included. Their Mayer sum is at most \(b/32\).

The common positive original-source radius and the complete interacting
input threshold each give

\[
 2\cdot81v_N\frac{b}{10368v_N}=\frac b{64}.
\]

Their combined contribution is \(b/32\). Thus

\[
 \frac b{32}+\frac b{32}+\frac b{32}
                     +\frac b{64}+\frac b{64}=\frac b8.
\]

For the bad-block proof, use the underlying potential bounds directly:
the long scalar, residual quadratic, and short scalar potential families
are each bounded by \(b/64\). The scalar omitted-potential norm is
therefore at most \(3b/64<1\). Original-source and general interacting
weak factors are not removed in that scalar zero-extension argument.

Equation (4) in the parameter note is the elementary bad threshold
with support exponent \(3b\) and desired norm \(b/8\). It pays the entire
collar-volume Gaussian cost, all retained Haar factors, and the complete
radius-two decoration \(K_N|B|\). Hence the bad contribution is at most
\(b/8\). Adding it to the weak contribution yields exactly the sufficient
\(b/4\) hypothesis of the connected-log theorem.

## Selection order and scope

With \(L_N=N+162\), the support counts, inverse exponent, and chosen
\(r_N^2\) grow at most polynomially in \(N\), with logarithmic factors.
The residual error contains \(q^{(N+1)/2}\), with \(0<q<1\), and the
compact atom tail contains \(e^{-aL_N/2}\), with \(a>0\). Thus a least
integer satisfying all three inequalities (5) exists. After it is
fixed, every upper bound for the coupling and every source/input
radius is strictly positive. No quantity in this choice depends on
the volume.

This is a fixed one-step theorem. It does not prove a fixed support
exponent for a later coupling-dependent sequence of degrees, an
interacting renormalization trajectory, or actual local dependence
of the block measures on the real coarse background. Those limitations
are explicit in the reviewed note and in section 8 of the logarithm
theorem.
