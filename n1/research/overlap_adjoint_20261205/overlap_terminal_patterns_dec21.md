# Physical terminal patterns down to the first homogeneous coefficient

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. Lower bounds with the measurement fixed

Use [the interior band (1)](overlap_row_band_dec21.md)
at **b8cb3eb3a9a032cd05e248738817c896aa63b215** and
[conditioning (1)–(4)](overlap_row_conditioning_dec21.md)
at **194102587c3505e6ade4dffd3114f97e107d279e**. Keep $N=32b$,
$b=3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive
interval, periodic links and spatial spin, antiperiodic time
spin, smooth collar, the untwisted quartet and index hypothesis
and one positive Majorana exponent. Put
$$
       \ell=1+\log\beta,\qquad s=\ell^{33}\beta^{-3/2},\qquad
       \rho=\ell^5(s/\beta)^{1/4}.
$$
Take ternary width $a$ with $Vs\le a^4\le b^4$. Among the
$R=6V/a^4$ chiral quaternionic lines of the actual $Q_{a,x}$,
prescribe a pattern $E$ on any $L\ge1$ lines. Allow any
measurable chiral paired basis of the retained space. A
mismatch is vacancy on a positive line or occupation on a
negative line. Let $d$ be the number of prescribed mismatches.
Let $2J$ be the total number of mismatches on the fine space.

Write $\Pr_m(E\mid U)$ for the conditional measurement at
fixed field and positive mass $m$, and $\Pr^{(j)}(E\mid U)$
for its conditional given $J=j$ wherever supported. The latter
does not depend on $m$. Under the original gauge density
$p_m/Z_m$ or $p_{2j}/P_{2j}$ relative to $d\mu_\beta$, use
$\Pr_m,\Pr^{(j)}$ for the corresponding joint probabilities.
On one event of failure probability at most $e^{-c V s}$ in
each of these laws, uniformly for all indicated rows and widths,
$$
 \boxed{\begin{aligned}
   \Pr_m(E\mid U)&\ge (c/\beta)^L m^{2d}
                                        &&(0<m\le1),\\
   \Pr^{(j)}(E\mid U)&\ge (c/\beta)^L
       &&(d=0,\ 0\le j\le j_{\rm f}(1/2)),\\
   \Pr^{(j)}(E\mid U)&\ge (c/\beta)^L (c j/V)^d
       &&(K V\rho^4\le j\le j_{\rm f}(1/2)).
 \end{aligned}}                                                       \tag{1}
$$
Here $j_{\rm f}$ is the free mean quartet count, $K$ a large
fixed constant. Decreasing $c$ gives the same inequalities
for the joint probabilities by integration. In the first line
one can take the exception at a given width at most $e^{-B a^4}$
for any fixed $B$, adjusting $c$.

In particular, let $A$ be the number of retained mismatches,
$P=Q_{a,x}^T Q_{a,x}$, and use the original multivariate
polynomial $p$ of [exterior marks (1)](overlap_exterior_marks_dec13.md)
at **e82a41ee2117dd4a37def5814efdef1d079b082d**. For **every**
$j$ from zero through $j_{\rm f}(1/2)$,
$$
 (c/\beta)^R P_{2j}\le
     \int [m^{2j}]\,p(m[1-P])\,d\mu_\beta
                          \le P_{2j}.                               \tag{2}
$$
Indeed this coefficient retains exactly $A=0$.
At fixed terminal resolution $a=b$ the log cost in (2) is
at most $R\log(\beta/c)$, independent of the extensive
coefficient pressure. It is zero at $j=0$.

## 2. A determinant for any pattern

Use the projection $\Pi$ onto the positive Wilson subspace and
write $P_\pm=(1\pm\Gamma)/2$ for the chiral projections.
At $0<m\le1$ set $L_m=P_++mP_-$ and $L'_m=mP_++P_-$.
The mass measurement is on the orthogonal projection $\Pi_m$
onto $L_m\operatorname{ran}\Pi$ by
[the tilt §3](overlap_mark_covariance_dec13.md)
at **0c0b3c341992d5f885ea6c7094f8a426a217509c**. Its complement
projects onto $L'_m\operatorname{ran}(1-\Pi)$ since
$L_m L'_m=m1$. For an isometric frame $W$ of the first
untilted plane,
$$
  \Pi_m=L_m W(W^\dagger L_m^2W)^{-1} W^\dagger L_m
                   \ge L_m\Pi L_m,\qquad
          1-\Pi_m\ge L'_m(1-\Pi)L'_m .                             \tag{3}
$$
Both scalings preserve the retained space. Thus by the band
estimate at one fixed interior interval the two compressions
are at least $(c/\beta)L_m^2$ and $(c/\beta)(L'_m)^2$,
respectively, on that space.

On the $2L$ complex coordinates of the prescription write $K_m$
for the compression of $\Pi_m$ and $U_1$ for the projection
onto the prescribed occupied lines. By
[occupation (1)](chiral_occupation_source_integral.md)
at **eaffc1943c9863a1db644a69e95d858708d93d52**,
$$
    \Pr_m(E\mid U)^2=\det_{\mathbb C}
        [\,U_1 K_m+(1-U_1)(1-K_m)\,].
$$
Indeed the unprescribed rows in the generating determinant
are rows of identity. In the occupied and vacant order the
Hermitian part of the displayed matrix has diagonal blocks
the two respective principal compressions of $K_m,1-K_m$
and zero off diagonal. For a matrix with positive Hermitian
part $H$ its determinant modulus is at least $\det H$,
by conjugating with $H^{-1/2}$ and using
$|1+\mathrm i t|\ge1$ for real $t$. In (3) each mismatch
costs $m^2$ per complex coordinate in the lower bound, each
match costs one, besides $c/\beta$. Taking the square root
proves the first line of (1). No inverse of the massless
overlap occurs.

## 3. Matching is decreasing in the total degree

For a pattern consisting only of matches we claim
$$
        j\longmapsto\Pr^{(j)}(E\mid U)
                      \quad\text{is nonincreasing on the support}.  \tag{4}
$$
This is a statement at any single field. There is no
monotonicity assumption on the gauge mixture.

At mass one condition successively on the specified outcomes.
If one step has zero probability the pattern is absent from
all counts. Otherwise each step gives a new plane of the same
dimension by conditioning §2. When a positive line is required
occupied, replace the plane by its intersection with the
orthogonal complement of that line plus the line itself.
The compression to negative chirality decreases because the
added line projects to zero there. When a negative line must
be vacant, equivalently require occupation of this line in the
complementary plane. Its compression to positive chirality
decreases, hence that of the occupied plane to positive chirality
increases. The eigenvalues relevant to the negative count can
also be read on the plane itself as one minus the positive
compression eigenvalues there. Nonzero Gram eigenvalues are
unchanged on switching sides, and the two dimensions in
each comparison are fixed, so padding or dropping the common
zeros preserves the order. In either case the ordered parameters
of the Bernoulli sum for the negative count decrease weakly.
The integer shift converting that count to $J$ stays fixed.

For completeness, reducing one Bernoulli parameter $p$ to
$p'\le p$ changes the masses at $j$ from
$(1-p)b_j+p b_{j-1}$ to $(1-p')b_j+p'b_{j-1}$ with $b$ the
law of the other variables including the shift. The difference
of cross products, new at $j$ times old at $l$ minus old at $j$
times new at $l$, is
$$
       (p-p')(b_j b_{l-1}-b_{j-1}b_l)\ge0\qquad(j<l).
$$
The nonnegative consecutive list $b$ is log concave by the
two-term convolution calculation of exterior marks §3.
For interior parameters multiply the successive ratio
inequalities. For endpoint parameters first move every
parameter into $[\delta,1-\delta]$ by the same increasing
affine map, then pass to the limit in the cross products.
This proves that $\Pr_1(J=j\mid E,U)/\Pr_1(J=j\mid U)$ is
nonincreasing on the original support. Bayes' formula gives
(4), also with deterministic zero slots.

By [the stencil calculation (1)](overlap_conditional_increments_dec13.md)
at **970937313f7d0401520e0fe964faa7b081dba314**,
$\mathbb E_1[J\mid U]\ge3V/98$ on every admitted field.
Conditioning $L$ lines changes this mean by at most $L$ by
conditioning (2). Since $L\le6/s=o(V)$, the new mean is at
least $3V/98-o(V)$ and its variance is bounded by $6V$ by
the Bernoulli representation. Thus for every supported
$j\le3V/196$,
$$
 \begin{aligned}
  \Pr^{(j)}(E\mid U)&\ge
        \Pr_1(E,\ J\ge j\mid U)\\
     &=\Pr_1(E\mid U)\Pr_1(J\ge j\mid E,U)
       \ \ge\ \tfrac12\Pr_1(E\mid U).
 \end{aligned}
$$
The first step uses (4) and that the mass of the tail is at
most one. The last uses Chebyshev. This proves the low-count
part without conditioning the gauge field on successful erasure.

For $j\ge K V\rho^4$, apply conditioning (4) to the single
pattern at $m_j$ with $j_{\rm f}(m_j)=j$. Its exponential
lower factor is at least $e^{-CL}$ since
$L/j\le 6/(K s V\rho^4)\to0$. Also $m_j^2\ge c j/V$.
Together with §2 this proves the last line of (1), overlapping
the low-count range for matches. Use both common events
and sum the band exceptions over the ternary widths. This
proves (1)–(2).

## 4. The complete terminal set

Take $a=b$, so $r=12\cdot32^4$, $R=r/2$ are fixed.
For the actual sea, put $z=m$ with $0<m\le1$.
For the exact-count law put $z=\sqrt{j/V}$ with
$K V\rho^4\le j\le j_{\rm f}(1/2)$. In the respective joint
probabilities,
$$
 \boxed{\begin{aligned}
     \Pr(A=R)&\ge c_r\left(\frac{z^2}{z^2+\rho^2}\right)^R,\\
     c_r/\beta\le\Pr(A<R)&\le C_r\min(1,\rho/z).
 \end{aligned}}                                                       \tag{5}
$$
These bounds distinguish complete presence from its mean count.
For example at $m=\beta^{-3/5}$, or
$j=\lceil V\beta^{-6/5}\rceil$, the probability of **any**
missing terminal mismatch tends to zero. The earlier sufficient
threshold in [translated spectrum §4](overlap_translated_spectrum_dec14.md)
at **abbba740f07878efea32f967feb8e2288b077fb0** was
$\sqrt{\log\beta/\beta}$ for $z$.

To prove (5), use first the conditional measurement at mass
$m$ in the sea case and $m_j$ in the count case, but average
with the appropriate gauge law. In the latter case the matching
mass is between fixed positive multiples of $z$, and conditioning
(4) changes the estimates at fixed field by at most a constant
depending on $r$ on its event. For the lower estimate restrict
to that event. For the upper estimate add its exceptional
probability. In the next formulas denote the measurement mass
in either case by $m$.

Write $B_m=Q m(1-D)D_m^{-1}Q^T$. By [cell pressure (4)](overlap_row_pressure_dec21.md)
at **001b6a34788467641beb83eea7f021979f9c714b**, extracting
the leading power and differentiating at weight one give
$$
 \Pr_m(A=R\mid U)=|\det B_m|^{1/2},\qquad
 \mathbb E_m[R-A\mid U]=\tfrac12\operatorname{Tr}(1-\operatorname{Re}B_m).
$$
These finite identities use only the positive mass polynomial.
By compression (1) there, the deficit multiplier at squared
singular value $v$ is $v/[v+m^2(1-v)]\le2v/(v+m^2)$.
[Row spectrum (1)](overlap_row_spectrum_dec21.md) at
**7126fa0c20b4779f441753732834e5cd49c475dd** and translation
invariance of both gauge marginals give the upper bound,
since $1/b\le\rho$ eventually. The lower bound on $\Pr(A<R)$
uses the event of a single specified match in (1).

For the first line of (5) take $t=C_r'\rho$.
By the same translated trace bound at this threshold, choosing
$C_r'$ sufficiently large gives
$\mathbb E\operatorname{Tr}[Q\mathbf1_{\{|D|>t\}}Q^T]\le1/8$.
Consequently on a set of gauge probability at least $3/4$
one has $Q\mathbf1_{\{|D|\le t\}}Q^T\ge1/2$ in operator order.
Intersect with the conditioning event when required. For large
$N$ one has $t^2\le1/2$ and thus
$$
        \operatorname{Re}B_m
                  \ge\frac{m^2}{4(m^2+t^2)}\,1 .
$$
The same determinant inequality as in §2 proves the claim.

For clarity, in the notation of mark covariance §1 the required
terminal ratio is $s_b^R/\Pr_{1,1}(A=0\mid B=0)$, where
$B=2J-A$ counts **complementary** mismatches and
$s_b=(1+b^{-1})/2$. Equations (1)–(2) prescribe terminal
matches, leaving the complement free at fixed total. Equation
(5) does not condition on $B=0$. Neither result discards the
charged sectors in that remaining comparison.

[Exact checks](check_overlap_terminal_patterns_dec21.py) test both
chiralities, mixed patterns, singular support, count monotonicity,
the mass exponents and the two complete-terminal inequalities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
