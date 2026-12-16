# Transferring signed Wilson products through the opposite mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Larger cells

Use the full setting and polynomial hypotheses of
[signed products §§1–2](wilson_curvature_products_dec16.md)
**be703b1e86630894579f864860e28ca66d066f99**
and the vacuum and seam conventions of
[the two pressures (1)–(4)](wilson_curvature_pressure_dec16.md)
**7a066d92a54dba62e36dcca71d6b849922dc3715**
at **44ccc18eed07ed97dfae7d4920d5bfcf76100526**.
In particular use periodic gauge links,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval, $V=N^4$, $\ell=1+\log\beta$,
$u=|m|>0$, both mass signs and the complete
signed Majorana integral $I^\eta$ for every
real spin seam, with negative exponent, original
charge divisor and all-antiperiodic vacuum $Z_4(m)$.
The pure and positive-mass probabilities are
$\mathbb P_{\rm g}$ and $\mathbb P_{+u}^{(4)}$.
Here use

$$
  H=2^{\lfloor(\log_2\beta)/9\rfloor},\qquad
  L_a=2^{\lceil(\log_2\beta)/3\rceil},\qquad
             \rho=u\beta^{-1-1/2000}.
$$

The parameter $\rho$ is called $s$ in the two
pressures. Reserve $s$ here for the power of two
controlling link radii. Take

$$
 \begin{gathered}
  \beta u^2\le C_*,\qquad \beta u^2 H\ge K_0\ell,\qquad
  1\le s\le\beta^{1/32},\\
  L_a\mid L,\qquad \rho L^4=o(\beta),                              \tag{1}
 \end{gathered}
$$

with sufficiently large fixed $K_0$. In particular
$u\ge\beta^{-5/9}$ and $L^4=o(\beta^{2+5/9+1/2000})$,
so $L\le\beta$ eventually. The coefficient $K_0$
can depend on $C_*$.

* On a regular torus of side $N'=nL$ for even $n$
  in the slightly enlarged coupling range, the
  closed-cell bound of signed products §2 holds
  under (1) and its pure joint probability input (2).
  The log price per active cell is at most
  $\beta^{-20}$ besides the factor $(C\sqrt\beta)^h$
  for $h$ ordered site rows. No degree cap for the
  cell function itself is needed.
* For arbitrary sufficiently large integer sides $N$
  also take a degree cap $R\ge s$ with
  $R s^4\ell^5\le L$. With the pure joint input on
  regular tori and all other product assumptions unchanged,
  the integrated bound (3) of signed products holds.
  Thus for $k$ ordinary or initially intact factors,
  $p$ transport entries with total length $\Lambda$
  and the ordered deterministic site rows of norm
  at most one, for each fixed $\epsilon>0$,

$$
 \frac{1}{Z_4(m)}
  \left|I^\eta\left[P\prod_{i=1}^h\lambda(v_i)\right]\right|
    \le(C\sqrt\beta)^h e^{\epsilon k+C(p+\Lambda/L)},               \tag{2}
$$

where $P$ is the product of the scalar and transport
factors. We give the corresponding shifted inverse
application in §5.

## 2. Fixed constants for the reflected test

We first justify using the two pressures when
$\beta u^2 H/\ell$ is large but bounded.
Use [the larger chart §§1,5](wilson_tree_roots_dec16.md)
**9e89e8725704d20df0374de2f17a311ef8a93257**
and [the reflected test §§3–5](wilson_curvature_sign_dec16.md)
**b9f9684dd23ea435779f8152d675fe1320702ab3**.
For $r=\lceil u^{-1/2}\rceil$ and the internal
rectangle length $s_0=2^{\lfloor(\log_2\beta)/32\rfloor}$
of that test,

$$
  r^4\le16\beta H/(K_0\ell),\qquad
  r^3\le 8\beta^{5/6},\qquad s_0^4\ge H
$$

eventually. The deterministic proof only needs
$s_0/r\to0$, $s_0^4/\beta=o(u)$,
$32s_0\mid H$ and $8r\le L_a\le\beta$ besides
the test thresholds. All follow from (1).
Choose the small fixed threshold $\delta$ there
before $K_0$. The cost for $i$ specified rectangle
witnesses is bounded in the log by

$$
  -c\delta\beta i+C i r^4(s_0^{-4}+\ell/H)
              \le(-c\delta+32C/K_0)\beta i .
$$

Choose $32C/K_0\le c\delta/2$. The wall and face
terms cost $-c\delta\beta i+C i(1+r^3)$ and the
choice of witnesses costs $O(\ell)$ per cell.
Thus the pure failure bound and the all-pass gap
and sign hold on the $L_a$ grid. In the two pressures
this is the only input that used divergence. Indeed
its lower height comparison, counts and periods
use $u\ge\beta^{-5/9}$ and its small-cell price
uses only $L_a^4\beta^{-221/220}=o(\beta)$.
Therefore its (1)–(4) hold under the mass
conditions of (1) here.

On a regular torus subdivide each $L$-cell into
$(L/L_a)^4$ of these closed cells. Call a large
cell passing when every subcell passes. This is
invariant under the grid reflections, including at
the shared boundaries. With $M=n^4$ and $V'=M L^4$,
the repeated large-cell failure event $\mathcal B$
requires one failed subcell per large cell. By
the two pressures (2),

$$
 \mathbb P_{+u}^{(4)}(\mathcal B)
              \le (L/L_a)^{4M}e^{-c\beta M}\le e^{-c'\beta M}.       \tag{3}
$$

The chosen subcells have distinct grid labels.
They need not be independent.

## 3. The two measures for scalar tests

For a closed cell $B$ use the polynomial majorant
$U_B=\prod_{i\ {\rm listed}}(1+\beta^a Q_i)$
of signed products. In particular $a\ge1$,
$D=100(a+100)$, $0\le Q_i\le1$,
$Q_i\le\beta^{-D}$ off its exceptional event,
and the tests have bounded overlap, including
the stipulated factor sixteen after repetition
$\mathcal R$ by alternating reflections.
We need both the signed cell seminorm and a fourth
moment at positive mass.

On this torus take **any** list of $j$ allowed
occurrences under the enlarged overlap bound.
Apply the short folds in signed products §2
directly to this list, with no rows. They precede
the large-cell sign argument there. For detail,
at length $L_0=\lfloor\beta^{1/5}\rfloor$ use
$\lceil N'/L_0\rceil$ folds per axis with uniform
translation and fair half. Before each bisected
cube is expanded its radius is $O(s)$, so
its probability of being hit at a step is at most
$Cs/N'$. Its full expansion costs $C s^4\ell$
in log and creates at most $C s^4$ elementary
entries. The expected intact count at the end
is at least $j(1-Cs/L_0)$, with the same site
overlap since an intact cube misses both mirrors.
The probability of any surviving factor is at
most $Cj L_0^4/V'$ as there. The residual integral
uses [clipped moment (2)](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**
with **pure** expectation and log cost
$C V'\beta^{-221/220}$ only at nonempty words.
The pure squared product for $j'$ intact occurrences
is at most $(\beta^{-2D}+\beta^{-4D})^{j'}$ by
the stipulated joint input and expansion.
Cauchy–Schwarz therefore gives for either mass

$$
 \begin{aligned}
  \log\frac{|I^{(4)}[\prod_{i\ {\rm listed}}Q_i]|}{Z_4(m)}
   &\le C j(s^5\ell/L_0+\beta^{-221/220} L_0^4)
                    -(D-1)j(1-Cs/L_0)\log\beta\\
   &\le -(D/2) j\log\beta .
 \end{aligned}                                                       \tag{4}
$$

A vanishing integral satisfies the exponential
bound directly. Here $5/32<1/5$, $4/5<221/220$.
The use of the original clipped moment has no
factor $L^4$ in (4).

For the signed seminorm $\|\cdot\|_{\square,m}$
of the two pressures §2 apply (4) to the repetitions
of each sublist in $B$ and take the $M$th root.
The triangle inequality gives

$$
  \|U_B\|_{\square,m}\le(1+\beta^{a-D/2})^{C L^4}
                                  \le1+\beta^{-40}.
$$

Separately at $+u$ the integral in (4) is an
expectation under $\mathbb P_{+u}^{(4)}$. Apply
$(1+\beta^a Q_i)^4\le1+15\beta^{4a}Q_i$ first.
Expand the product over the repeated list, each
occurrence used at most once. Positivity and (4)
give

$$
 \log\mathbb E_{+u}^{(4)}(\mathcal R U_B)^4
                          \le C M L^4\beta^{4a-D/2}.                 \tag{5}
$$

Thus taking the fourth power does not require a
larger overlap allowance.

## 4. Large cells and general periods

For the regular torus, consider a scalar $F$ of
one cell of modulus at most $U_B$. Use $G$
for its large-cell passage indicator. Let $Y$
be the product of any $h'$ unit or smaller
ordered site rows after reflection.
The complementary skew minor estimate of
clipped moment §2 bounds the absolute fermion
coefficient by $\beta^{h'/2} C_m^{(4)}(\beta^{-1})$
even at exact zeros. Change to the positive
probability and use Hölder with powers $2,4,4$.
The two pressures (1), (5) here and (3) here give

$$
 \begin{aligned}
 &\frac{|I^{(4)}[(\mathcal R((1-G)F))Y]|}{Z_4(m)}\\
 &\quad\le\beta^{h'/2}
   \left(\mathbb E_{+u}^{(4)}
        \left(\frac{Z_4(+u) C_m^{(4)}(\beta^{-1})}
              {Z_4(m)P_{+u}^{(4)}}\right)^2\right)^{1/2}
    \left(\mathbb E_{+u}^{(4)}(\mathcal R U_B)^4\right)^{1/4}
                   \mathbb P_{+u}^{(4)}(\mathcal B)^{1/4}\\
 &\quad\le \beta^{h'/2}
       \exp\!\left(C V'\rho+C M L^4\beta^{4a-D/2}
                                          -c'\beta M/4\right)
       \le\beta^{h'/2}e^{-c''\beta M}.                              \tag{6}
 \end{aligned}
$$

This is the only extensive estimate at length $L$
in this step. It uses $\rho L^4=o(\beta)$.
On repeated passage the actual multiplier is
positive with gap at least $u/2$. As in
[signed cells §§2,4](wilson_cell_seminorm_dec15.md)
**88274f3741579bf313441e193abba53de222231a**,
exterior compression of the inverse costs
$(2/u)^{h'/2}\le(C\sqrt\beta)^{h'}$. Dominate the
scalar inside this integral by $\mathcal R(G U_B)$.
Its signed seminorm is at most
$1+\beta^{-40}+e^{-c''\beta}$ by the triangle
inequality and (6) at $F=U_B$, $h'=0$.
Split active cells into their two events before
applying the signed slab inequality. Its geometric
mean preserves the mean row count, paying at most
$12^{2h}$ in basis costs. Use the row-only bound
there for empty cells. After taking $M$th roots
and summing choices, each active cell costs at most
$1+\beta^{-40}+2e^{-c''\beta}\le e^{\beta^{-20}}$.
This proves the first assertion.

For the second assertion use the stopped cuts
of signed products §§3–4. Their widths, hits and
mean count estimates (4) use the lower bound on
$L$ and $\log R=O(\ell)$ only. For the irregular
grid, [full cells §2](wilson_full_cells_dec15.md)
**fb43f6125c0b54d4362ebb291d9676814ad0f26f**
uses the first assertion on the regular side
$2L\lfloor N/(2L)\rfloor$ with unchanged $\beta,u$.
Its other repeated integrals cost at most $C V\ell$
in log, by the bounded overlap and $9^{6V}$ bound
on undivided coefficients. The resulting surface
cost $C N^3 L\ell$ is paid with probability at
most $C(k+h+p+\Lambda/L)L^4/N^4$ after preliminary
folds. Here $L^5\ell/N\to0$ and
$R s^4\beta^{-20}\to0$. This gives (2).

## 5. Application to the sparse shift

For [the sparse Wilson shift §§1–6](wilson_curvature_penalty_dec16.md)
**0149a5a228fe3bacfc55431c344ca658182f1994**
take exactly its masses, polynomial definitions,
overlap, mesh $R,S,w$ and all constants except
replace its scale conditions (1) by (1) here,

$$
          \beta u^2 s^4\ge K_1\ell,\qquad R s^4\ell^5\le L .         \tag{7}
$$

Then its filter, form, singular, selected inverse
and integrated conclusions (2)–(8) hold. We detail
the choices since they also give the input for
alternative cut estimates.

Choose first the price exponents $a=40A$,
$D_{\rm cut}=100(a+100)$ and the shift's
$\lambda=\sigma/(2000 b_0)$, and fix overlap
including repetitions. Choose $A_0,T$ as there.
For the two rectangle statistics of that §2
with $v_Q\ge s^4$ the binomial thresholds obey

$$
       A_0 v_Q\ge A_0 K_1\ell/C_*,
       \qquad \beta v_Q\lambda^2u^2\ge\lambda^2 K_1\ell.
$$

Thus both exceed $100(D_{\rm cut}+1)\ell$ for
large enough fixed $K_1$. The same exponential
binomial tails give its (2). For any $i$ rectangle
exceptions of the same type use larger chart (1)
and exponential Markov. The log upper bound is

$$
  -c\,\min(\lambda^2,A_0/C_*)\,i\beta u^2s^4
                       +C i(1+s^4\ell/H).
$$

The last term divided by $i\beta u^2s^4$ is
at most $C/(K_1\ell)+C/K_0$. Increase $K_0$
then $K_1$ to leave log at most
$-12D_{\rm cut}i\log\beta$. The individual face
estimate is unchanged. Taking one of the three
types for at least one third of any list verifies
the required joint probability. These choices
depend only on fixed data, and $32s\mid H$
eventually.

The deterministic form and inverse proofs there
need $s\to\infty$, $s^4/\beta=o(u)$,
$s^5\sqrt{\ell/\beta}\to0$, $s/R\to0$ and the
small-rectangle form of reflected test (3).
These follow from (1), (7), $s\le\beta^{1/32}$
and $R$ of order $\ell/u$. In particular the
form concerns only the smaller tree frame.
For the truncation and expansions,

$$
       C(w^4+(S+1)^4)\le C'\beta^{20/9}\ell^4\le\beta^3
$$

eventually. The selected overlap, both price
columns and the expansion into the ordinary
factors are therefore unchanged. Applying (2)
at $\min(\epsilon,\log 2)$ gives precisely the
shift's (8). None of the shift estimates before
this last application use $R s^4\ell^5\le L$
except to ensure the pure input on regular tori,
which we proved using only (1) and
$\beta u^2 s^4\ge K_1\ell$.

[Exact checks](check_wilson_curvature_transfer_dec16.py)
test repeated lists, the positive fourth power,
Hölder, fixed thresholds and the scale increase.
Restoration of the unmodified observable still
requires the ordered cycle and path summation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
