# Two conditional bounds for the terminal signed mass response

This is the terminal derivative component of [#282, frozen head 3f34cefa](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/282), by Google Antigravity (Gemini), operator Li Botao. See the original independent two-round ACCEPT record at that head. Dot independently replayed the four exact arithmetic suites 3, 4, 5 and 7 (40 passes); Lean and the source-cache suites were not rerun. This note isolates the derivative estimates from already integrated pressure and reflection conclusions.

Keep the actual scalar extraction \(Y>0\) and let \(R=Z/Y\) be the signed original remainder. All derivatives below use the same trial history, with enough domination to differentiate under the fixed Haar integration. Write \(v=c^4\) for the retained four-volume in lattice sites.

## Collar split

If on the entire mass interval \(R=G+B\), \(G>0\), \(|B|\le G/4\), \(|G'|\le K_g vG\) and \(|B'|\le K_b vG/4\), then \(R\ge 3G/4\) and
\[
 \left|\partial_m\log R\right|\le \frac{4K_g+K_b}{3}\,v .
\]
Here the collar is fixed during differentiation. Integrating along the same signed interval yields the terminal response bound. Volume uniformity requires \(K_g,K_b\) uniform in \(c\). The relative complement sizes and derivative bounds are hypotheses.

## An inverse-free sufficient estimate, at fixed \(c\)

Let \(\chi\) have \(12v\) Grassmann coordinates and write the terminal integrand as \(\rho\exp(-\chi^t A\chi/2-\Phi)\) with \(\rho>0\), \(A\) skew, and \(\Phi\) even. Put \(M>0\), \(h=M^{-1/2}\), and suppose
\[
 \|A\|_{\rm op}\le M,\quad
 \sum_{pq}|A'_{pq}|\le12v\beta_D,\quad
 |\partial_m\log\rho|\le v\beta_{\rm body},\quad
 \|\Phi'\|_{h,1}\le v\beta_W.
\]
The weighted coefficient norm uses \(h^{|I|}\) on the coefficient at \(I\); it is submultiplicative. The matrix inequalities are on the actual charge-skew matrix \(A\), not on an unrelated untransformed stencil. For any Grassmann polynomial \(F\), each complement of \(2k\) slots has a principal Pfaffian of modulus at most \(M^k\), by the corresponding determinant bound. Consequently
\[
 |\operatorname{Top}(e^{-\chi^t A\chi/2}F)|\le M^{6v}\|F\|_{h,1}.
\]
Differentiation introduces a scalar factor, the quadratic \(\chi^t A'\chi/2\) of coefficient norm at most \(6v\beta_D/M\), or \(\Phi'\), with no inverse. For \(B_*=\int\rho M^{6v}\exp(\|\Phi\|_{h,1})\,d\mu\), this proves
\[
 |R'|\le v(\beta_{\rm body}+6\beta_D/M+\beta_W)B_*.
\]
If the actual signed \(R\ge\delta(c)B_*>0\), dividing by it costs \(1/\delta(c)\). This is a sufficient fixed-\(c\) comparison, not a proof of a uniform lower bound for \(\delta(c)\) or a bound for the interacting physical history. In particular this does not establish a nonzero fine-volume divergence, reflection closure, C16, or new scores.
