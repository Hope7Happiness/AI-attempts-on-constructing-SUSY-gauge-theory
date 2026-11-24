# Independent review of the complete rough logarithm and scale sum

**24 November 2026. Human operator: Li Botao. Independent AI reviewer:
ChatGPT, GPT-6 Astra Pro, hierarchical-source/extraction agent.**
The reviewed scale-interface note was authored by the separate
response-pair agent.

Reviewed
[fixed_exponent_rough_scale_bound.md](../quartic/fixed_exponent_rough_scale_bound.md),
especially sections 6--8 and their use of the complete one-copy
logarithm theorem. The compact-covariance agent has separately passed
the path/support, bounded-reference, compensator, and parameter
estimates in its saved
[sections 1--5 review](../compact/fixed_exponent_rough_scale_independent_review.md).
That review was opened and its input verdict checked. The underlying all-order
logarithm theorem was authored by this reviewer and has its own
[separately attributed review](../compact/one_copy_logarithm_independent_review.md).

## Verdict

**The complete marked rough-log estimate and the explicit numerical
scale sum pass at the stated fixed-real-background scope.** They
preserve retained radius two, all original-source radii, the scalar
coefficient, every fermion/source degree, and the common positive
spatial exponent.

This verdict uses the displayed elementary input bounds from the
separately reviewed sections 1--5; that supporting review condition
is now satisfied. It does not independently duplicate
that support calculation or upgrade it to intrinsic coarse-background
locality.

## 1. What the bookkeeping mark counts

In the exact one-copy sum each bad component contributes one complete
coefficient-valued measure. Multiply each such measure by one commuting
mark \(t\). A component containing several bad measures receives the
corresponding power of \(t\), and the subsequent logarithm preserves
that power count.

At \(t=1\) the original complete integral is recovered. At \(t=0\)
every term containing a bad-block measure vanishes. The remaining
integral uses the normalized good-cell reference everywhere. On this
region every bounded reference equals its original function, every
compensator is one, and the original hard domain constraints are
satisfied. Therefore this is exactly the all-good relative integral,
with the same scalar factors outside it.

The complete even source algebra, together with this commuting mark,
is still commutative and its absolute coefficient norm is
submultiplicative. Thus the mark satisfies the already proved
logarithm theorem's hypotheses. It is an auxiliary count of exact
terms; no physical source or fermion coordinate is removed.

## 2. The factor two is exact

Let \(\varepsilon_{\rm bad}>0\) be the complete rooted elementary
bad-measure norm at exponent \(3b\), including all physical coefficient
weights. The scalar threshold in the reviewed file gives
\(\varepsilon_{\rm bad}\le b/16\). At the mark radius

\[
                    t_*=\frac{b}{16\varepsilon_{\rm bad}}\ge1,
\]

the bad contribution is \(b/16\). The stated weak contribution is at
most \(b/16\), so the total elementary norm is at most \(b/8\).
This lies inside the sufficient \(b/4\) domain of the complete
logarithm theorem.

For each connected support, expand its logarithm in powers \(t^k\).
The theorem bounds the **sum of all absolute coefficient norms with
weight \(t_*^k\)** by \(b/8\) in the rooted norm at exponent \(b\).
Every term in the difference between the complete and all-good
logarithms has \(k\ge1\). Since \(t_*\ge1\),

\[
\begin{split}
 \|\log\Xi(1)-\log\Xi(0)\|_{b,\mathrm{root};\,2,r_\eta}
 &\le t_*^{-1}\sup_x\sum_{P\ni x}e^{b|P|}
       \sum_{k\ge1}t_*^k
                   \|[t^k](\log\Xi)_P\|_{2,r_\eta}\\
 &\le \frac{b/8}{t_*}
       =2\varepsilon_{\rm bad}\\
 &\le 2\exp[-\alpha g^{-1/4}/4].
\end{split}
\]

Both the coefficient sum and the rooted support sum precede their
common supremum. No exchange with a sum of separate root suprema is
used. The inequality follows term by term inside this full norm.

The source proof correctly uses the complete commuting-mark
coefficient norm. A supremum on a complex disc followed only by
individual Cauchy bounds would introduce an additional geometric
factor; that weaker argument is not used here. If the bad family
is empty, the difference is zero and no division by its norm is
required.

Only this auxiliary mark radius varies with the size of the bad
bound. The retained and original physical coefficient radii remain
the fixed radii of section 5. There is no hidden loss of a physical
source radius in this argument.

## 3. Scalar and physical normalization

The factor \(p_r^{V_c}\), all coordinate and Berezin factors, the
classical and fine-Pfaffian constants, and the external retained
quadratic Gaussian are identical in the complete and all-good
relative expressions. They cancel in their logarithmic difference
because the expressions are exact.

The scalar coefficient inside the connected logarithm is included
in the same bound. Every original-source contact remains in the
joint integral with its forest Haar variables. A source-normalized
difference is obtained by subtracting its zero-source scalar
coefficient, which does not increase this complete coefficient norm.

The physical retained Majorana integral is still required for the
physical partition function. The marked estimate supplies no
comparison replacing that normalization by the positive lifted law.

## 4. Exact eight-term sum

Choose \(G\ge g_0^{-2}\) and the declared numerical sequence
\(g_j=(G+j)^{-1/2}\). Then every problem lies in the established
small-coupling interval, and

\[
 g_j^{-1/4}=(G+j)^{1/8}.
\]

The function \(\exp[-\alpha(G+t)^{1/8}/4]\) decreases in \(t\).
The first term plus its integral therefore bounds the series.
For that integral,

\[
 z=(G+t)^{1/8},\qquad dt=8z^7\,dz.
\]

Seven integrations by parts, with the final elementary exponential
integral included, give

\[
\begin{split}
 &2e^{-\alpha G^{1/8}/4}
   +2\int_0^\infty e^{-\alpha(G+t)^{1/8}/4}\,dt\\
 &\quad=
 2e^{-\alpha G^{1/8}/4}
 \left[
 1+8\sum_{k=0}^{7}\frac{7!}{k!}
       \left(\frac4\alpha\right)^{8-k}G^{k/8}
 \right].
\end{split}
\]

This is exactly equation (28). The factor eight comes from the
Jacobian, and the outer factor two comes from the complete rough-log
estimate. Every lower-limit term is present. The right side is finite
and tends to zero as \(G\) increases. No numerical approximation or
unrecorded asymptotic coefficient enters this calculation.

## 5. Exact limit of the conclusion

The result now proves a summable **rough** comparison at a fixed
positive spatial exponent and fixed source radii over the declared
family of independently admissible first-block problems. It is
stronger than the earlier fixed-degree, fixed-radius one-step
estimate.

It does not prove that an interacting output belongs to the next
input class, that the actual running coupling equals the declared
sequence, or that the all-compact gaps and scalar stability persist
at later depth. It also does not reconstruct actual local
coarse-background coefficient functions from the frozen-center
representation.

The source proof explicitly retains the distinct good remainder.
In particular its \(g_j^{5/8}=(G+j)^{-5/16}\) bound is not a summable
series. The proof does not infer a summable full interaction or
complete renormalization trajectory from the rough estimate.

Consequently this extension strengthens the partial C12 evidence
and the all-degree C13 interface, but it does not close either
unchanged milestone. The supported packet score remains
\(35+1=36\).
