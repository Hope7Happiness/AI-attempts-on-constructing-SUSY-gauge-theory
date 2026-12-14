# The full overlap contact norm and fluctuations of occupied terminal lines

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. The comparison on a growing grid

Keep [complex contact (1)–(4)](overlap_joint_complex_contact_dec14.md)
**3747304b6640e4e8f13cf361193d6b7e5b6367ec**.
At physical mass zero take the thermal adjoint half overlap
on $N=32\cdot3^i$, $V=N^4$, periodic gauge and spatial spin,
antiperiodic spin time, smooth collar $d\mu_\beta$, positive
Majorana exponent and auxiliary charge divisor. At any
ternary width $1\le b\le N/32$, use any nonempty collection
of tested terminal sites with original rows $Q$,
$P=Q^TQ$, $x=2/(b+1)$ and $s_b=(1+b^{-1})/2$.
The tested subspace consists of $R$ quaternionic lines,
each a charge pair of complex coordinates in one chirality.
Write $T$ for these lines in the completed frame of that
proof, with the same completion on both spins of each pair.

Use the original joint polynomial $F$ with fine gluino
weight $\sqrt s$, independent auxiliary tags with their
contact and arbitrary finite terminal weights $W_t$,
nonnegative and constant per pair. The divisor uses
the **whole** joint contact $G$ in the Hilbert norm
of tag coefficients. Take $0<s\le x/8$. For a terminal
entry $t$ of $s_b W_t^2$, put

$$
 \ell_s(t)=\frac{s+xt+i s(1-x)t}{1-s(1-x)t+i(s+t)},\qquad
 m_s=\frac{s}{\sqrt{1+s^2}},\qquad
 y=\max_{0\le t\le\infty}|\ell_s(t)|.
$$

Choose one maximizer, the same on every field and
every tested pair. At infinity take the limit.
Write $p^*=p(yP+m_s(1-P))$ for the original untagged
mass polynomial on $\lambda+\chi$ at these positive
arguments. It is positive even at a massless zero by
[occupation (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**.
Use $J$ for $\|F\|_1/\|G\|_1$ at the common maximizer
and $S$ for its supremum over all terminal weights.

In the occupation law at a fixed field $U$, tilt the
probability of the set of occupied lines by the product
of the masses in $p^*$ on all mismatches. A mismatch
is an empty positive or occupied negative chirality line.
Normalize by $p^*$. Let $\sigma^2$ denote the variance
under this law of the number of **occupied** lines in
$T$, counting both chiralities with the same sign.
We prove, without any factor depending on $R$,

$$
 \boxed{\displaystyle
 \exp(-2\log(2)\,\sigma^2)
       \le \frac{J}{p^*}
       \le \frac{S}{p^*}
       \le \exp(-\sigma^2/4).}                                      \tag{1}
$$

The comparison with the original terminal mass is

$$
 \begin{aligned}
 x\le y&\le\sqrt{x^2+2s^2},\\
 p(xP+m_s(1-P))\le p^*
    &\le e^{R(s/x)^2}p(xP+m_s(1-P)),\qquad
 R(s/x)^2\le 6Vs^2/b^2 .                                            \tag{2}
 \end{aligned}
$$

Indeed $|\ell_s(\infty)|^2=[x^2+s^2(1-x)^2]/[1+s^2(1-x)^2]$
and complex contact (3) supplies the upper bound.
Use positivity of the coefficients, degree at most $R$
on $T$ and $R\le6V/b^4$.

## 2. The phase available to a terminal line

By complex contact (1) the norm ratio is $|p(M)|$,
with $\ell_s(t)$ on positive lines and its conjugate
on negative lines, using $t=0$ off $T$. Rotate the positive
masses by $(1+i s)/\sqrt{1+s^2}$ and negative masses
by its conjugate. In each monomial the difference
between the two mismatch counts is the number of
positive lines minus the fixed occupation size.
Thus the modulus is unchanged. On the complement
the rotated mass is exactly $m_s$. On $T$ the mass
relative to $y$ on a positive line is

$$
 z(t)=\frac{(1+i s)\ell_s(t)}{\sqrt{1+s^2}\,y},\qquad
 |z(t)|\le1,\qquad 0\le\operatorname{Re}z(t)\le3/4.                  \tag{3}
$$

In fact $\ell_s(t)$ has nonnegative real and
nonpositive imaginary part. It is the diagonal
compression of $(1+iU)^{-1}$ by $A$ in complex
contact §2, with $U$ there the positive contact matrix.
Alternatively multiply by the conjugate denominator.
The squared denominator exceeds the squared numerator
by $1+(1-x^2)t^2$. Hence $|\ell_s(t)|\le1$ and
$\operatorname{Re}\ell_s(t)\le xt/(1+t^2)+s$
by complex contact (3). This gives
$\operatorname{Re}z(t)\le1/2+2s/x$.

With $n_i$ the occupied-line indicators the ratio to
$p^*$ is therefore the absolute conditional expectation
of the product of $z_i^{1-n_i}$ on positive terminal
lines and $\overline z_i^{n_i}$ on negative terminal
lines. Each line enters affinely in just one of these
two variables. In bounding the supremum from above,
write each $z_i$ as a convex combination of the two
unit phases with its real part. Take their products
independently and use the triangle inequality. For unit
phases the constant $\prod_{i\in T,\,+} z_i$ has modulus
one. What remains is the expectation of

$$
             \prod_{i\in T}\overline z_i^{n_i}.
$$

This last step is an inequality for scalar polynomials.
No phase on the enlarged set is assumed realizable by
a finite physical terminal weight.

## 3. The determinant for nonconstant phases

Let $\Pi'$ be the tilted Wilson projection of
[mark covariance §3](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
Its range comes from the positive Wilson space by
multiplying the negative rows by the square roots of
their masses and the positive rows by the reciprocal
square roots. The normalization of the Gram matrix
restores an isometry. This uses only positive masses
and works at every width. Let $K=P\Pi'P|_{\operatorname{ran}P}$
have eigenvalues $\lambda_i$ counted once per
quaternionic pair. With $v_i=\lambda_i(1-\lambda_i)$,

$$
 \sigma^2=\sum_{i\ {\rm terminal\ eigenlines}} v_i
     =\frac12\sum_{\substack{i\in T,\ j\notin T\\{\rm line\ pairs}}}
                    \|\Pi'_{ij}\|_{\rm HS}^2 .                       \tag{4}
$$

Here the squared Hilbert–Schmidt norm of a complex
block is the trace of its adjoint times itself.
The last equality follows from $\Pi'^2=\Pi'$.
For the first, apply occupation (1) with a single
variable on occupied terminal lines. The probability
generating polynomial is the product of
$1-\lambda_i+\lambda_i z$ over the eigenlines.
Thus the count has the distribution of a sum of
independent Bernoulli variables with these parameters.

For the common maximizer in §1 we already have
$|z|=1$. Hence

$$
 \frac{J}{p^*}=
 \prod_{i\ {\rm terminal\ eigenlines}}
 \sqrt{1-2(1-\operatorname{Re}z)v_i}
 \ge\prod_{i\ {\rm terminal\ eigenlines}}\sqrt{1-2v_i}
 \ge e^{-2\log(2)\,\sigma^2}.
$$

Use the chord bound for $\tfrac12\log(1-2v)$ on
$[0,1/4]$. For independent unit phases let $Z$ be
diagonal on the terminal space with entries
$\overline z_i$, repeated on both complex coordinates.
The square of the expectation in §2 is exactly

$$
                        \det_{\mathbb C}(1-K+ZK).
$$

Indeed square occupation (1), continue the resulting
polynomial identity to complex arguments and remove
the identity rows on the complement. In an orthonormal
eigenbasis of $K$, $Z$ is still unitary and the real
parts of its diagonal entries are at most $3/4$.
A column at eigenvalue $\lambda_i$ has squared norm

$$
 (1-\lambda_i)^2+\lambda_i^2+
   2v_i\operatorname{Re}Z_{jj}\le1-v_i/2,
$$

where $j$ labels that complex column. Hadamard's
determinant inequality, the two columns per eigenline
and the square root give the upper bound
$\prod_i\sqrt{1-v_i/2}\le e^{-\sigma^2/4}$.
This proves (1) without diagonalizing the phases and
the tilted compression simultaneously.

## 4. Supremum inside or outside the gauge integral

Normalize $p^*d\mu_\beta$ to a probability. Use
$\mathcal J,\mathcal S$ for the integrals of $J,S$
against $d\mu_\beta$ divided by the integral of $p^*$,
and $\mathcal W$ for the corresponding supremum
taken **after** integration over the links with one
choice of terminal weights. These quantities satisfy

$$
 \boxed{\displaystyle
 \mathcal S^{8\log 2}\le\mathcal J\le\mathcal W
        \le\mathcal S\le1 .}                                        \tag{5}
$$

Indeed (1) gives the first inequality pointwise
before averaging the power by Jensen. At fixed cutoff
the supremum is measurable by continuity on the
compactified weight intervals. Dominated convergence
with $p^*$ allows the common limiting test.

Consequently on an arbitrary sequence these three
ratios are bounded away from zero if and only if
some fixed finite interval $[0,L]$ carries probability
bounded away from zero for $\sigma^2$ in the indicated
law. They tend to one if and only if $\sigma^2\to0$
in that probability, and to zero if and only if
$\sigma^2\to\infty$ in probability. These assertions
follow by splitting the two exponentials in (1) at
a fixed threshold. In particular, for $Vs^2$ bounded
and $b\to\infty$, (2) permits the unmodified terminal
mass $x$ in the integral denominator with a relative
factor tending to one. The variance in (1) still
uses $y$. The size of the positive integral in
massless vacuum units remains an interacting estimate.

[Exact checks](check_overlap_contact_variance_dec14.py)
test the masses, occupied sets, conjugate phases, column
bounds, determinant squares and degenerate compressions.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
