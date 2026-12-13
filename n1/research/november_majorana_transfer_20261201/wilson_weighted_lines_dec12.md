# A representation-dependent cost for adjacent Wilson transports in all directions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18 and D02. Li Botao, human operator. OpenAI Codex GPT-6,
/root, derivation. 12 December 2026. Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Signed comparison on imaginary links (2)–(3)](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.
[Real pressure (1)–(2)](wilson_compact_pressure_dec12.md)
**d4a73248472b179667b0f9c5f16124b36fd3ec59**.

## 1. Explicit suppression by length and spin

Use the [original Wilson gauge and Majorana law](wilson_many_line_dec12.md)
on $V=N^4$ for all sufficiently large integer sides,
$\beta/\log N$ in a compact positive interval and real
$m\in J\Subset(-1,\infty)$. Write $I^\eta$ for the
undivided integral at spin signs $\eta$ with negative
exponent, charge division by $\operatorname{Pf}(C)$
and periodic gauge variables. Write $Z_1$ and $Z_4$
for the partition functions with, respectively, just
temporal or all four antiperiodic spin directions.
Use $s=\beta^{-221/220}$. In the next estimate $Z$
can be either $Z_1$ or $Z_4$ for any $\eta$.

For each of a finite list of ordered gauge products
$W_j$, select $L_j$ distinct bonds within it, used
once each with either orientation. All selected bonds
are distinct across the list, but may share plaquettes
and point in different directions. Any intervening
factors must be $SU(2)$ matrices measurable in the
unselected links alone. The same restriction applies
to a complex scalar $f$ of modulus at most one, and
to the coefficients of $h$ ordered Majorana rows
$r_i$ of norm at most one. For a nonnegative integer
$l$, use the unitary spin-$l/2$ representation $D_l$
of $SU(2)$ on the symmetric power of $l$ fundamental
columns, of dimension $l+1$.

For unit or smaller columns $u_j,v_j$ fixed in the
unselected links, $l_j\ge1$ and $L_j\ge C\beta$,

$$
 \boxed{\displaystyle
 \frac1Z\left|I^\eta\!\left[
   f\prod_{j\ \mathrm{words}} u_j^\dagger D_{l_j}(W_j)v_j
   \prod_{i=1}^h\lambda(r_i)\right]\right|
 \le \beta^{h/2}\exp\left(C_J V s-
            \frac c\beta\sum_{j\ \mathrm{words}} l_j L_j\right).}    \tag{1}
$$

For an empty word list only the first cost remains.
This is a signed integral estimate, uniform in all
the spins $l_j$. No positivity of the spacetime
Pfaffian is assumed.

## 2. Exact simultaneous change of Haar variables

Use the fundamental column $e_1$ and integrate an
independent $g_j$ in normalized Haar per word.
For $w_j=D_{l_j}(g_j)e_1^{\otimes l_j}$ one has

$$
       (l_j+1)\int w_j w_j^\dagger\,dg_j=1 .
$$

Indeed the left side is invariant and has trace
$l_j+1$. The circle weights on symmetric tensors
are $l_j,l_j-2,\ldots,-l_j$, each once, and the two
off-diagonal infinitesimal raising and lowering
operations join successive spaces with nonzero
coefficient. Thus a commuting matrix is scalar.
Insert this identity between $u_j^\dagger$ and
$D_{l_j}(W_j)$. With

$$
 X_j=g_j\operatorname{diag}(i,-i)g_j^{-1},
 \qquad w_j^\dagger D_{l_j}(e^{zX_j})=e^{i l_j z}w_j^\dagger ,
$$

the last identity follows for real $z$ and hence
for complex $z$ by polynomial continuation of the
symmetric power.

At each selected occurrence $e$ in the word let
$P_e$ be the original prefix ending just before it,
and $V_e$ the actual oriented link. Make the substitution

$$
                  V_e(z)=P_e^{-1}e^{zX_j}P_e V_e .                   \tag{2}
$$

Every prefix on the right uses **original** links.
For negative orientation use the inverse of (2)
as the new positive link. For real $z$ this is a
triangular Haar-preserving transformation at fixed
exterior. In word order, each new oriented link is
a left translate of the current Haar variable by
a function of earlier ones, and inversion preserves
Haar. The different words use disjoint variables.
Successive multiplication gives

$$
              W_j(z)=e^{L_j z X_j}W_j .
$$

Consequently the real integral with substitution
is constant in $z$. For fixed exterior, the remaining
dependence on $z$ is entire. Use inverses on backward
hops and the half trace in the holomorphic Wilson
weight. The adjoint representation extends by
conjugation. Matrices and their inverses are bounded
on each compact $z$ set at fixed finite cutoff and
word list, so the integral is entire and remains
constant. This requires no contour for the exterior
Borel function.

## 3. The plaquette cost with four moving edges

Set $z=i\tau$, $\tau=\kappa/\beta$, $0<\kappa\le1$.
Each positive link in (2) has the form
$e^{i\tau X_e}U_e$ with an anti-Hermitian traceless
$X_e$ of norm one. For inverse orientation just
move the right factor through the old unitary by
conjugation, reversing the generator. These generators
can depend on the original links. The uniform bound
in [the signed comparison (2)](wilson_many_line_dec12.md)
takes their pointwise supremum.

Write $E_f(z)=1-\tfrac12\operatorname{tr}U_f(z)$ for
a face deficit and $d_f$ for its number of selected
link occurrences. Because $E_f$ is real on the real
axis the linear variation at $i\tau$ has zero real
part. Each differentiated exponential costs at most
$e^{|\tau|}$ on the intervening imaginary segment,
and twice differentiating the product gives at most
$d_f^2 e^{4|\tau|}$. Since $0\le d_f\le4$,

$$
 \sum_{f\ \mathrm{faces}}\big(E_f(0)-\operatorname{Re}E_f(i\tau)\big)
     \le C\tau^2\sum_{f\ \mathrm{faces}}d_f
     =6 C\tau^2\sum_{j\ \mathrm{words}}L_j .                         \tag{3}
$$

Here the real part of the scalar is used.
In contrast, the selected matrix entries have
absolute value at most $e^{-\tau l_j L_j}$,
apart from the factor $l_j+1$ in the resolution of
identity. All unselected arguments are unchanged.

With the original gauge weight restored at real links,
the deformed undivided fermion coefficient is bounded
by $\beta^{h/2}$ times the clipped Pfaffian product
of the signed comparison, uniformly on (2). For
even $h$ this is complementary skew reduction after
orthonormalizing the rows with volume at most one.
The upper product floors each paired singular value
at $\beta^{-1}$. Odd and excessive degrees vanish.
Taking the square root of the integrated second
moment in that comparison gives the bound

$$
 \beta^{h/2}\exp\left(C_J V s+
  \sum_{j\ \mathrm{words}}
     \left[\log(l_j+1)+(6C\kappa^2-\kappa l_j)L_j/\beta\right]\right).
$$

Choose $\kappa$ with $6C\kappa\le1/4$, then require
$L_j/\beta\ge4/\kappa$ and use $\log(l_j+1)\le l_j$.
This proves (1). At each fixed cutoff every matrix
coefficient, including one saturating a singular
Majorana operator, enters before taking absolute
values.

[Finite checks](check_wilson_weighted_lines_dec12.py)
test the prefix change, inverse orientations,
symmetric-power resolution and marked-face expansion.
The extensive $C_J V s$ term remains even for a
single path.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
