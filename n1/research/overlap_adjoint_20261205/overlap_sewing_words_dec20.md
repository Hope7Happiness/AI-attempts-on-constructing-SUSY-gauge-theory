# Exact extrema of ordered physical words across all later blockings

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
C17, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Keep the original thermal adjoint law of
[the source determinant (1)–(10)](overlap_sewing_sources_dec20.md)
at **9bb439061560c2249c97d5d49d8a0b743060c556**.
Use the massless half overlap $D$, positive Majorana exponent,
original charge $C$, periodic gauge and spatial spin,
antiperiodic time and the physical tree on $N=32\cdot3^i$.
At one fixed gauge field use widths $b=3^j$ with $1\le j\le i$.
From [the terminal body](overlap_terminal_prediction_dec16.md)
at **0729ed90eb19d017f811d137cb6b2ac9da496c75** take the
transported coisometry $Q_b$, retained dimension $n_b=12(N/b)^4$,
$c_b=(1-b^{-1})/2$, $s_b=(1+b^{-1})/2$, $\alpha_b=1/(bc_b)$
and the physical top coefficient
$$
 T_b=c_b^{n_b/2}\operatorname{Pf}(C L_b),\qquad
 L_b=D+\alpha_b Q_b^*Q_b,\qquad p_b=T_b/s_b^{n_b/2}.
$$
The star is the Hilbert adjoint. On $p_b>0$ use the retained
operator
$$
 A_b=(1+\alpha_b)(1-\alpha_b Q_b L_b^{-1}Q_b^*).
$$
In this note $p_b$ at a width denotes the indicated body and
$p_0=\operatorname{Pf}(CD)$ the vacuum.

## 1. Simultaneous supremum with the actual contacts

Let $I$ be an undivided ordered reading in the fine fermion
integral and the normalized kernel chain. Each row has norm
at most one on its own retained lattice and may depend on the
links. The widths $b_l$ of the rows lie anywhere from $b$ to
$3^i$ on the same chain. Include gauge spectators of modulus
at most one and all mutual contacts. For $0\le k\le n_b$
even, let $\sigma_j(A_b)$ be the singular values in increasing
order with complex multiplicities. Then
$$
 \boxed{\displaystyle
   \sup_{I\ {\rm of\ degree}\ k}|I|
      =s_b^{k/2}p_b\!
          \prod_{\substack{k<j\le n_b\\{\rm singular\ slots}}}
                       \sigma_j(A_b)^{1/2}.}                         \tag{1}
$$
The right side is zero at $T_b=0$. Odd readings vanish.
At even $k>n_b$ the bound is $s_b^{k/2}p_b$. In particular
the supremum over **all** degrees is
$$
 \boxed{\displaystyle
   \sup_I |I|
      =p_b\prod_{j\ {\rm singular\ slots}}
                   \max\{s_b,\sigma_j(A_b)\}^{1/2}.}                \tag{2}
$$
Neither formula changes the physical row factors or the contact.

Indeed [the retained quadratic (1)–(2)](overlap_quartic_chiral_flow_dec16.md)
at **ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57** gives zero
for the entire retained polynomial on $T_b=0$. On the positive
set, writing $\chi_b=\sqrt{s_b}\,\psi$ transforms its density
including Berezin measure to
$$
              p_b\,d\psi\,\exp(\psi^T C A_b\psi/2).
$$
Here $2A_b-1$ is unitary and $A_b^T C=C A_b$.
Use independent Grassmann variables for the successive
centered noises, writing each new noise as $3^{-1/2}$ times
a variable with kernel $C$ and normalized Gaussian of positive
exponent. The triangular changes of variables have unit
Jacobian before the scalar factors, which cancel their
Gaussian normalizations. The successive means are the actual
tree coisometries times $3^{-1/2}$. This is the joint
realization of [the repeated kernel §3](uv20_exact_blocking.md)
at **61242d2e5dd580fce85cf9ba88379de67981b388**. In particular,
in field order the covariance of the two noises accumulated
from the fine field at widths $3^l,3^h$ is
$$
       -c_{3^{\min(l,h)}}\,3^{-|l-h|/2}
                 C_l^{-1} Q_{3^l} Q_{3^h}^* .
$$
Here $C_l$ is the charge at width $3^l$. Only noises strictly
after $b$ are added to the displayed density of $\psi$.

Relative to the orthogonal direct sum of $\psi$ and those
new variables, the matrix taking the variables to $\chi_b$
times its adjoint is $s_b1$. One more step changes the
scalar from $s_b$ to $(s_b+1)/3=s_{3b}$. Induction therefore
gives squared norm at most $s_{b_l}$ for each composed row.
Their exterior volume is at most the product of these norms.
The joint skew matrix is the direct sum of $CA_b$ and unitary
charge blocks. For independent rows choose a unitary basis
whose first $k$ covectors span them. Their exterior coefficient
has modulus their exterior volume. Berezin integration leaves
the complementary principal Pfaffian in this basis, up to a
unit phase. Dependent rows give zero.

The squared modulus of that Pfaffian is the absolute determinant
of the compression by the complementary isometry and its
transpose. Both are contractions, so its singular values in
decreasing order are bounded by the corresponding ones of the
joint skew matrix. The extra singular values equal one and
$\|A_b\|\le1$. This proves the stronger upper bound
$$
 |I|\le \left(\prod_{l\ {\rm rows}}\sqrt{s_{b_l}}\right)
          p_b\prod_{\substack{k<j\le n_b\\{\rm singular\ slots}}}
                            \sigma_j(A_b)^{1/2}                     \tag{3}
$$
with an empty product for $k\ge n_b$. If there are more
rows than all variables the reading vanishes.

Choose the first $k$ rows of a unitary skew block basis for
$CA_b$ ordered by increasing singular value, on the width
$b$ itself. Each two-dimensional block has equal singular
values. The complementary Pfaffian attains the bound.
Since $s_{b_l}\le s_b$, this proves (1). For (2) take
precisely the pairs below $s_b$ and use $s_b\le1$ for the
degrees above $n_b$. Every supremum here can be taken over
a countable dense set of rows by continuity. At fixed cutoff
only finitely many degrees have nonzero readings.

## 2. A physical update of the row count alone

For every even $0\le k\le n_b$ the right side of (1) also equals
$$
 \boxed{\displaystyle
 c_b^{k/2}\max_{\substack{\operatorname{rank}P=k,\ P=P^*=P^2\\
                               P^TC=CP}}
       |\det(D+\alpha_b Q_b^*P Q_b)|^{1/2}.}                        \tag{4}
$$
The charge constraint on $P$ uses the retained charge.
In (4) the rank of the fine update is $k$ even when the
number of retained coordinates diverges. The determinant
is in modulus. No real positivity is imposed on an arbitrary
complex pair selection.

To see this, the antiunitary on retained columns
$v\mapsto C^*\overline v$ squares to $-1$ by unitarity
and skew symmetry of $C$. Its invariant subspaces are
precisely the ranges of the displayed projections.
Indeed $P^T=\overline P$ and the antiunitary also preserves
the orthogonal complement. Take an orthonormal basis of
such a space in paired columns $v,C^*\overline v$.
Their charge block has upper right entry
$v^T C C^*\overline v=1$. The mixed entries with the
other pairs and the complementary space vanish.
Write $U$ for the column isometry so obtained, $P=UU^*$.
Taking all $k$ rows of $U^*\chi_b$ integrates out the
complementary noise to one. The remaining top coefficient
evaluates the corresponding normalized $k$-coordinate
Gaussian at zero, with mean $b^{-1/2}U^*Q_b\lambda$
for the fine variable $\lambda$. Since
$$
               \overline U (U^T C U) U^*=P^T C P=CP,
$$
the added exponential has skew matrix
$\alpha_b C Q_b^*P Q_b$ on the fine space.
Here $Q_b$ is real and intertwines charge. This gives
the absolute coefficient in (4) including its factor
$c_b^{k/2}$ by the original physical Gaussian. It is an
identity of coefficients even on a fine kernel.

Conversely $A_b C^*=C^* A_b^T$ and $A_b$ is normal. If
$A_bv=zv$ then $A_b^*v=\overline z v$ and
$A_b C^*\overline v=z C^*\overline v$. Each complex
eigenspace therefore admits the paired basis just used.
Order its pairs across the spectrum by increasing $|z|$.
The charge times $A_b$ has skew blocks with entries $z$
in this basis. Taking the first $k$ columns attains (1)
within (4). On $T_b=0$ every one of these readings already
vanishes. This proves (4) without any inverse on that set.

## 3. All widths on one physical field

For the same chain, allowing rows from width one gives
(3) with the original kernel $CD$, unit scalar in front,
$s_1=1$ and every successive noise included. In particular
for $k\le12V$, $V=N^4$, even,
$$
 \sup_{I\ {\rm of\ degree}\ k}|I|
      =p_0^{[k]}
      =\prod_{\substack{k<j\le12V\\{\rm singular\ slots}}}
                                 \sigma_j(D)^{1/2}.                 \tag{5}
$$
The supremum includes unrestricted complex unit fine rows.
For readings starting at $b\ge3$, (3) at width one on
the actual top word gives $p_b\le p_0^{[n_b]}$.
Applying (3) at width $b$ to the top at any later width
$b'$ gives $p_{b'}\le p_b$. Degree by degree the exact
quantities in (1) also decrease between widths whenever
both formulas apply, by inclusion of the allowed readings.
Fine tags which can saturate a common kernel at $b$ are
covered by (5), separately from (1).

The [exact tests](check_overlap_sewing_words_dec20.py)
check complementary contractions, noise across three widths,
the rank of the maximizing update, nonreal charge pairs,
the contact factors and saturated zero modes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
