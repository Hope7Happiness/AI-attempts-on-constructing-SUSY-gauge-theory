# Positive mass recovery on the full calibrated overlap disk

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 14 December 2026, Los Angeles.
Input main **dce5cbed193068201e59df987be8b00d3a56507c**.

## 1. Recovery from one fixed relative mass interval

Li Botao and ChatGPT GPT-6.2 proposed
[absolute recovery on a fixed fraction of the calibrated mass](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7693605366).
We prove that estimate, then use the mean-degree identity
to remove the possible boundary pole and obtain the product
of the node radii as error factor. For moving masses,
[normalized nodes (1)–(5)](overlap_normalized_nodes_dec13.md)
**53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657** already gives a
bounded cost. We use its exact positive reading of the negative
argument when taking the even part.

Keep the full thermal adjoint half overlap $D$, periodic gauge
and spatial spin, antiperiodic spin time, positive Majorana
exponent and original smooth collar $d\mu_\beta$. Use
$N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $x_b=2/(b+1)$ and $\eta=\beta^{-1/220}$.
Use [calibrated sea (1),(3)–(5)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**, its homogeneous
mean-degree-one mass $m_0=x_bu$, $0<u\le C/N$, $Z_{m_0}\le2Z_0$
and $Z_0>0$ for all sufficiently large $N$.

For $D_z=D+z(1-D)$ and the original charge $C$ put
$p_z=\operatorname{Pf}(CD_z)$ and $Z_z=\int p_z\,d\mu_\beta$.
For each ordered list of $2h$ unit rows of the terminal
field $\chi_b$, $0\le h\le R=6\cdot32^4$, let $F_z(U)$
be the undivided word including all contacts of
[exact blocking §§2–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
The rows may depend measurably on the complete field $U$
and are held fixed as $z$ varies. Use $f_z=F_z/Z_z$, with
$F_z=p_z$ on the empty list. Odd and longer lists vanish.
For a family $H$ of readings on these lists use the norm

$$
 \|H\|_{(h)}=\int\sup_{\rm lists}|H(U)|\,d\mu_\beta(U).
$$

The following prices use an absolute constant for each
fixed coupling interval and terminal grid,

$$
 B_h=C^{h+1}
 \begin{cases}
  1 & h=0,\\
  \sqrt\eta/u & h=1,\\
  \eta/u^h & h\ge2 .
 \end{cases}
$$

Here and below constants in estimates are distinct from
the charge form. At any $n\ge2$ one can use just $n$
positive masses in $[m_0/16,m_0/8]$ and obtain

$$
 \boxed{\begin{aligned}
 \left\|f_0-\sum_{j\ {\rm nodes}} w_j f_{m_j}\right\|_{(h)}
    &\le B_h(3/32)^n,&
       \sum_{j\ {\rm nodes}}|w_j|
    &\le \tfrac{65}{64}\cosh((n-1)\operatorname{arcosh}3),\\
 \left\|f_0-\sum_{j\ {\rm nodes}} w'_j
                       \frac{f_{m'_j}+f_{-m'_j}}2\right\|_{(h)}
    &\le B_h(5/512)^n,&
       \sum_{j\ {\rm nodes}}|w'_j|
    &\le \tfrac{65}{64}\cosh((n-1)\log3).
 \end{aligned}}                                                       \tag{1}
$$

The first line samples precisely the requested word. The
second includes the positive-mass subwords and explicit
contact spectators of §4. Neither rule requires partition
ratios. The estimates apply simultaneously to the complete
hierarchy in its original vacuum normalization.

## 2. The possible pole of the integrated normalization

By the [quartets](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27** write

$$
 \frac{Z_z}{Z_0}=A(w)=1+\sum_{d\ge1\ {\rm mass\ pair\ degrees}}a_d w^d,
 \qquad w=(z/m_0)^2,\qquad a_d\ge0 .
$$

The sum is finite. The calibration $2A'(1)=A(1)$ gives
$\sum_{d\ge1\ {\rm mass\ pair\ degrees}}(2d-1)a_d=1$.
Thus $0\le a_1\le1$ and the remaining sum of coefficients
is at most $(1-a_1)/3$. On $|w|\le1$,

$$
 |A(w)|\ge |1+a_1w|-(1-a_1)/3\ge \tfrac23|1+a_1 w|,
 \qquad
 \left|\frac{1+w}{A(w)}\right|\le3.                                 \tag{2}
$$

Indeed $|1+w|\le |1+a_1w|+1-a_1$. When $a_1=1$ the
ratio is identically one after cancellation. In every
case the ratio extends holomorphically past the closed
disk at each cutoff. No radius beyond one is used.

For the transported terminal coisometry $Q_b$ put
$q=\|m_0Q_bD_{m_0}^{-1}\|_{\rm op}\le1$ and
$c_b=(1-b^{-1})/2$. The ordered noise expansion and
calibrated sea (5) give

$$
 \sup_{|z|\le m_0}\sup_{\rm lists}|F_z|
 \le p_{m_0}\sum_{\substack{0\le j\le h\\{\rm fine\ pairs}}}
        {2h\choose 2j} c_b^{h-j}
           \left(\frac{\sqrt2\,q}{b m_0}\right)^j .                 \tag{3}
$$

Each retained noise Pfaffian is bounded by $c_b^{h-j}$
by row orthonormalization and the determinant square.
The fine estimate retains both singular pairs of every
quartet and extends by polynomiality through singular
$D_z$. No fieldwise Pfaffian occurs in a denominator.

Under the probability at $m_0$ the expectation of $q^2$
is at most $C\eta$. Indeed by calibrated sea (4) the
mean squared Hilbert–Schmidt norm is
$2R m_0^2+2(1-m_0^2)\mathbb E A_{\rm grid}$, where
$A_{\rm grid}$ counts mass marks on the terminal grid.
The proof of [fine degree tail (4)](overlap_fine_degree_tail_dec14.md)
**0bc0a17ff46efc338657ef73f1575b183880c527** bounds that
mean count by $C\eta$ before passing to the probability
of a mark. This uses the volume-rank estimate on the
specified coefficient laws. Hence $\mathbb E q\le C\sqrt\eta$
and $\mathbb E q^j\le C\eta$ for $j\ge2$. Since
$b m_0\ge u$ and $u\le\sqrt\eta$ eventually, integrating
(3) divided by $Z_0$ costs at most $B_h/3$ on choosing
the absolute constant large enough.

For the original proposed equally spaced masses
$m_j=m_0(n+j)/(16n)$, $0\le j<n$, use the Lagrange
weights $L_j$ at zero. On $|z|=m_0/2$ positivity gives
$|Z_z/Z_0-1|\le1/4$. The residue formula for the error
integrates $f_z\prod_{j\ {\rm nodes}}[-m_j/(z-m_j)]$
against $dz/(2\pi i z)$ there. Each factor has modulus
at most $1/3$. Thus the error costs at most $B_h3^{-n}$
even for $n=1$. The explicit weights satisfy

$$
 |L_j|=\frac{(2n-1)!}{(n-1)!(n+j)j!(n-1-j)!},\qquad
 \sum_{j\ {\rm nodes}}|L_j|
 \le 2^{n-1}{2n-1\choose n}\le2^{3n-2}.
$$

The first bound uses $n+j\ge n$. This verifies the
proposal with the sharper marked expectation.

## 3. Rational weights for arbitrary positive nodes

On the unit disk with variable $v$ use either analytic family

$$
 g(v)=(1+v^2) f_{m_0v},\qquad
 g(v)=(1+v)\frac{f_{m_0\sqrt v}+f_{-m_0\sqrt v}}2 .
$$

The second numerator is even in the square root, so no
branch is needed. Both have $g(0)=f_0$. By (2)–(3) their
common fieldwise supremum on the closed disk has integrated
list supremum at most $B_h$. For distinct real $0<t_j<1$
use the finite Blaschke product and the weights

$$
 \mathcal B(v)=\prod_{j\ {\rm nodes}}\frac{v-t_j}{1-t_jv},\qquad
 b_j=-\frac{\mathcal B(0)}{t_j\mathcal B'(t_j)}
   =(1-t_j^2)\prod_{\substack{i\ne j\\{\rm nodes}}}
                  \frac{-t_i(1-t_i t_j)}{t_j-t_i}.
$$

These are real. Their absolute values do not exceed the
corresponding absolute Lagrange weights. Integrate
$g(v)\mathcal B(0)/(v\mathcal B(v))$ on the unit circle.
The residues are $g(0)$ and $-b_jg(t_j)$, and
$|\mathcal B(v)|=1$ there. Thus

$$
 \boxed{\displaystyle
   \left\| f_0-\sum_{j\ {\rm nodes}} b_j g(t_j)\right\|_{(h)}
      \le B_h\prod_{j\ {\rm nodes}} t_j .}                          \tag{4}
$$

With the common disk majorant alone the factor is optimal.
For scalar analytic functions bounded by one, both
$\mathcal B$ and $-\mathcal B$ give zero at every node.
At least one error of any rule using those readings is
at least $|\mathcal B(0)|$. This lower bound concerns
the disk class. No assertion that both functions arise
as physical normalized words is needed.

Use the extrema of the Chebyshev polynomial of degree
$n-1$ mapped onto $[a,A]$, $0<a<A<1$. These nodes are
the affine images of $\cos(j\pi/(n-1))$, $0\le j<n$.
The product is at most $[(a+A)/2]^n$ by symmetry and
the arithmetic-geometric mean inequality. The sum of
absolute Lagrange weights is

$$
 \cosh\!\left((n-1)\log\frac{\sqrt A+\sqrt a}{\sqrt A-\sqrt a}\right).
$$

Indeed the signs alternate and interpolation is exact on
that Chebyshev polynomial, as in [positive interpolation (3)](positive_mass_source_interpolation.md)
**fb7b42856f206b57328f36144694013293720b81**.
For the first rule take $[a,A]=[1/16,1/8]$,
$m_j=m_0t_j$, $w_j=(1+t_j^2)b_j$. For the second
take $[a,A]=[1/256,1/64]$, $m'_j=m_0\sqrt{t_j}$,
$w'_j=(1+t_j)b_j$. These choices prove (1).
In particular, putting $B_*=\max_{0\le h\le R}B_h$,
the second rule needs only

$$
 n\ge\max\left\{2,\left\lceil\frac{\log(B_*/\epsilon)}
                                     {\log(512/5)}\right\rceil\right\}
$$

to guarantee absolute error $\epsilon>0$ simultaneously.
The calibration lower estimate in calibrated sea §2
allows $n\le C_R(1+V\beta^{-221/220}+|\log\epsilon|)$
for the minimal such choice.

## 4. Contact cost and a bounded-weight choice

For $0<m\le m_0/2\le1/4$ the even combination uses only
positive normalized data. In the terminal space write
$\Gamma=\mathrm{chir}$, $s_b=c_b+b^{-1}$ and
$G_m=c_b1+b^{-1}Q_b D_m^{-1} Q_b^T$.
The circle relation and charge transpose in normalized
nodes (4) give

$$
 G_{-m}=\frac{2s_b}{1-m}1-\frac{1+m}{1-m}\Gamma G_m\Gamma .
$$

Expand the ordered Pfaffian of $-G_{-m}C^{-1}$ with
the first term on every even subset and the positive
reading on its complement, multiplying those remaining
rows on the right by $i\sqrt{(1+m)/(1-m)}\,\Gamma$.
Use the permutation sign moving the subset first with
both internal orders fixed. This holds for the normalized
densities since $p_m=p_{-m}$ and $Z_m=Z_{-m}$.
Thus if each normalized positive unit-row subword with
its required bounded spectator is known to absolute
error $\delta$ for spectators of modulus at most one,
the error in an even reading is at most

$$
 \frac\delta2\left[1+
 \big(\sqrt{8/3}+\sqrt{5/3}\big)^{2h}\right].
$$

Indeed for $2j$ contact rows the Pfaffian costs at most
$(8/3)^j$ and the remaining row factors at most
$(5/3)^{h-j}$. Normalize each spectator by its bound
and sum over subsets. The total propagated error is this
price times the absolute weight sum in (1). The direct
rule costs only $\delta$ times its own weight sum.

Alternatively use the second rule with
$[a,A]=[1/(4n^2),1/4]$. Now the input masses are in
$[m_0/(2n),m_0/2]$ and

$$
 \left\| f_0-\sum_{j\ {\rm nodes}} w'_j
                 \frac{f_{m'_j}+f_{-m'_j}}2\right\|_{(h)}
 \le B_h(5/32)^n,\qquad
 \sum_{j\ {\rm nodes}}|w'_j|\le\tfrac54\cosh 2.                    \tag{5}
$$

Use $n\ge2$ and $(n-1)\log(1+2/(n-1))\le2$.
The error propagation at fixed degree is bounded
independently of $n,N$ for this choice. All input
masses still vanish in physical units. Neither (1)
nor (5) bounds the positive source values uniformly or
establishes the interacting massless terminal estimate.

[Exact diagnostics](check_overlap_calibrated_samples_dec14.py)
test the calibration, boundary cancellation, residues,
node errors and positive-mass contacts.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
