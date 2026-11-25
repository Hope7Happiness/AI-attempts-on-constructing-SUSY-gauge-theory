# Exact accumulation bound for the proved vacuum-fiber tails

**24 November 2026. Conditional scale arithmetic; not a renormalization induction.**

The full compact result in
[`ruelle_probability_application.md`](ruelle_probability_application.md)
has the one-link suppression

\[
 B_R\exp\left[-\frac{r^2}{768\pi^2g^2}\right].
 \tag{1}
\]

For the GOOD radius `r=g^(7/8)`, the exponent is exactly
`-g^(-1/4)/(768 pi^2)`. At retained exterior radius two, the
complete relative source factor costs `exp(192)` per changed
link. Fix a nonnegative support weight `a`. If

\[
 63^2e^{a+192}B_R
                 e^{-g^{-1/4}/(768\pi^2)}\le\frac12,
 \tag{2}
\]

the rooted connected-bad-set sum, including the relative
all-degree source envelope, is at most

\[
 2e^{a+192}B_R e^{-g^{-1/4}/(768\pi^2)}.
 \tag{3}
\]

Suppose a family of scales indexed by positive integers `n` satisfies
the explicit coupling bound `g_n^2<=K/n`, with one fixed `K>0`.
This is an assumption about that family, not a conclusion about
the interacting critical trajectory. Define the fixed positive
number `c=K^(-1/8)/(768 pi^2)`. Equation (3) is then bounded by

\[
 2e^{a+192}B_R e^{-c n^{1/8}}.
 \tag{4}
\]

For an integer `N>=1`, monotonicity and the substitution
`t=c x^(1/8)` give the exact comparison

\[
 \begin{split}
 \sum_{n=N}^{\infty}e^{-c n^{1/8}}
 &\le e^{-c N^{1/8}}+\int_N^\infty e^{-c x^{1/8}}dx\\
 &=e^{-c N^{1/8}}\left[
   1+\frac{40320}{c^8}
        \sum_{j=0}^{7}\frac{(cN^{1/8})^j}{j!}\right].
 \end{split}
 \tag{5}
\]

The equality follows from seven integrations by parts of the
integer incomplete-gamma integral, so no asymptotic notation is
needed. Multiplication by `2 exp(a+192) B_R` bounds the sum of (4).

This shows that the specific stretched-exponential tail proved
here has sufficiently rapid ultraviolet decay for a summation
over logarithmically running couplings. It does not assert that
every reblocked action satisfies the same superstability and
regularity hypotheses, or that the exact blocked gauge field has
the required uniform reference family. Those are the unresolved
C11 interfaces. The exceptional coarse backgrounds and the
connected activity representation remain unresolved C12 inputs.
Equation (5) cannot replace those analytic statements.
