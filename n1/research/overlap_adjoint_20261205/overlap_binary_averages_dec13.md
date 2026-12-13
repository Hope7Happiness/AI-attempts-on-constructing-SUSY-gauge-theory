# Fourth moments of the derivative of a transported average

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. Binary runs in each direction

Use the common event in
[rectangle moments (1)–(4)](overlap_rectangle_moments_dec13.md)
**f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8**. Thus $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ lies in a fixed compact positive interval,
$H$ is the largest power of two through $\sqrt\beta/\log\beta$
and $u_0=\sqrt{\log\beta/\beta}$. Keep the gauge collar,
original thermal adjoint half overlap and positive
Majorana exponent. As in [axis averages §§1–3](overlap_axis_averages_dec13.md)
**8710a43e0ea27d8b589bc6c55be3971415e18e8c**, use periodic color shifts $T_i$ for the
auxiliary averages. The antiperiodic time sign remains
in the fermion operator. We need a fourth moment of
the change of these averages in one hop.

For $0\le j\le J$ put $h_j=2^j$, $\ell=h_J\le1/u_0$
and $e_j=h_j(1+h_j/H)/\sqrt\beta$. Use

$$
 \begin{aligned}
 P_{i,j}&=(2+T_i^{h_j}+T_i^{-h_j})/4,\qquad
 A_j=P_{1,j}P_{2,j}P_{3,j}P_{4,j},\\
 F&=A_0\cdots A_J/\kappa,\qquad
 \kappa^2=\sum_{z\ {\rm displacements}} k(z)^2 ,
 \end{aligned}
$$

where $k$ is the scalar free kernel of the product.
Each factor is one signed run of length $h_j$ or zero.
Use the centered difference of the kinetic proof at
the **same** length,
$W_i(h_j)=1-(T_i^{h_j}+T_i^{-h_j})/2$. Direct multiplication gives

$$
                  W_i(h_j)P_{i,j}=W_i(h_{j+1})/4.                       \tag{1}
$$

Write $F(x)$ for the entire row with three output colors,
including all sites and colors at the input. For row
matrices $B$ write
$|B|_4=\langle\|B(x)\|_{\rm HS}^4\rangle^{1/4}$ with
$\langle\cdot\rangle$ the site mean, and $|f|_p$ for
the ordinary site mean $p$-norm of a scalar function.
Then

$$
 \boxed{\begin{aligned}
 &F(x)F(x)^\dagger\le1,\qquad
     \big|\operatorname{tr}(1-F(x)F(x)^\dagger)\big|_2\le C e_J^2,\\
 &\left|(T_i-1)F\right|_4\le C/\ell \quad\text{for each axis}.
 \end{aligned}}                                                      \tag{2}
$$

The final estimate concerns the fourth power of the
whole row norm, including cross terms between different
input sites. This will allow different averaging lengths
at different output sites.

## 2. Chords and probabilities

For an arbitrary $d$ by $l$ coordinate rectangle, its
adjoint operator-norm chord has site fourth norm at most

$$
             C\sqrt{\frac{dl}{\beta}(1+d/H)(1+l/H)}.                \tag{3}
$$

For $1\le d,l\le H$ take $Y=|1-U_{d\times l}|^2$ in
rectangle moments (1). Integrating the bound on
$\langle Y\mathbf1_{Y\ge t}\rangle$ from zero to four
gives $C[(dl/\beta)^2+(dl)^2\beta^{-2-1/440}]$ for
$\langle Y^2\rangle$. The adjoint chord is at most
$2\sqrt Y$. For larger sides tile by lengths at most
$H$ as in rectangle moments §3, now using the triangle
inequality in the fourth norm followed by Cauchy–Schwarz
on the square roots of the areas. This proves (3),
also valid with any fixed translation. Zero-length
rectangles give zero.

Realize a run at level $j$ as the difference of two
independent fair bits times $2^j$. On each axis the
free displacement is a difference of independent
uniform integers on $[0,2\ell-1]$. Hence
$\max k\le(2\ell)^{-4}$, with at most $(4\ell)^4$
points in the support, and
$c\ell^{-4}\le\kappa^2\le C\ell^{-4}$. The support is
inside the half period eventually. If $b$ specified
factors are removed, the new displacement probability
has maximum at most $2^b(2\ell)^{-4}$. Indeed condition
on the first and second bits being equal at those
places, an event of probability $2^{-b}$. Further
independent random shifts or a fixed shift cannot
increase that maximum.

Here is the row bound used for commutations. Suppose
the remaining run choices and further shifts give
displacement probability $k'$ with the last maximum
bound. Write $\omega$ for the joint choices, $z_\omega$
for their displacement and $M_\omega(x)$ for the
matrix in that path. Allow also a difference of two
paths with this same displacement. For the matrix with
blocks
$B(x,x+z)=\kappa^{-1}\mathbb E_\omega
 [\mathbf1_{z_\omega=z} M_\omega(x)]$, one has

$$
 \begin{aligned}
 \|B(x)\|_{\rm HS}^2
 &\le\kappa^{-2}\max k'\, \mathbb E_\omega\|M_\omega(x)\|_{\rm HS}^2,\\
 |B|_4&\le C 2^{b/2}
      \big(\mathbb E_\omega\langle\|M_\omega(x)\|_{\rm HS}^4\rangle
          \big)^{1/4}.                                               \tag{4}
 \end{aligned}
$$

Use Cauchy–Schwarz separately at each displacement,
then Jensen. Signs of scalar coefficients can be put in
$M_\omega$ with the absolute coefficient sum factored out.

For $F$ itself let $Q(x,z)$ be conditional mean transport
at fixed displacement of positive probability $k(z)$.
Each is a contraction. Thus the row square is at most
identity, and its trace deficit is

$$
 \sum_{\substack{z\ {\rm displacements}\\ k(z)>0}}
       k(z)^2\kappa^{-2}\,[3-\operatorname{tr}Q(x,z)Q(x,z)^\dagger].
$$

The bracket is conditional squared fluctuation in
Hilbert–Schmidt norm. Bound it by the corresponding
squared distance to the ordered coordinate transport.
Sort the runs by adjacent interchanges as in axis
averages §3. For fixed choices every crossing of levels
$j,a$ costs at most $C\sqrt{e_j e_a}$ in site fourth
norm by (3), including the translated base and bounded
color dimension. A pair crosses at most once and the
final transport depends only on displacement. The sum
of these costs is at most $C e_J$ since
$\sum_{j=0}^J\sqrt{e_j}\le C\sqrt{e_J}$. Using
$k(z)^2/\kappa^2\le C k(z)$ and taking the site second
norm proves the first line of (2).

## 3. Retaining all the finer averaging factors

For $W_i(h_j)F$, commute $W_i(h_j)$ to the right through
earlier factors until it meets $P_{i,j}$. Keep those
earlier factors in each term. At a crossed factor
$P_{l,a}$ with $l\ne i$, $a\le j$, the commutator term
costs $C\sqrt{e_j e_a}$ in row fourth norm. Indeed the
identity in $W_i(h_j)$ cancels and the other two shifts
are an additional independent signed run. Each chosen
pair of paths differs by one rectangle. All the other
factors are still present, so (4) applies with $b=0$.
Collinear commutators vanish. Thus the sum before the
first meeting costs at most $C e_j$.

At a meeting use (1) and continue. On reaching level
$n>j$ of the centered difference, the scalar coefficient
is $4^{-(n-j)}$ and $b=n-j$ factors have been removed
on that axis. The factors crossed before the next
meeting lie in the suffix of level $n-1$ and the prefix
of level $n$. Hence (3)–(4) bound this part by
$C 2^{-3(n-j)/2} e_n$. After the last meeting, use
the bounded absolute coefficient sum of $W_i(h_{J+1})$
and (4) on the remaining products, with $b=J+1-j$.
This gives

$$
 |W_i(h_j) F|_4
 \le C\left[
   \sum_{\substack{j\le n\le J\\{\rm meeting\ levels}}}
           2^{-3(n-j)/2} e_n+2^{-3(J+1-j)/2}\right].                \tag{5}
$$

Divide by $h_j$, so the weights on $e_n/h_n$ are
$2^{-(n-j)/2}$. Apply the triangle inequality in the
square sum over $j$ separately at each value of $n-j$.
The final term gives the same geometric bound times
$1/h_{J+1}$. Thus

$$
 \sum_{\substack{0\le j\le J\\{\rm levels}}}
            h_j^{-2}|W_i(h_j) F|_4^2
  \le C\left[\ell^{-2}+\frac{1+J+\ell^2/H^2}{\beta}\right]
  \le C'\ell^{-2}.                                                  \tag{6}
$$

Indeed $J\le C\log\beta$ and
$\ell^2/H^2\le C\log\beta$.

## 4. From centered differences to one hop

Put $d_j=(T_i^{h_j}-1)F/h_j$. Then
$d_{j+1}=(d_j+T_i^{h_j}d_j)/2$, and
$(d_j-T_i^{h_j}d_j)/2=T_i^{h_j}W_i(h_j)F/h_j$.
For two arrays of rows $X,Y$ one has

$$
 \frac{|X+Y|_4^4+|X-Y|_4^4}2
 \le |X|_4^4+6|X|_4^2|Y|_4^2+|Y|_4^4
 \le (|X|_4^2+3|Y|_4^2)^2.
$$

Expand the two squared row inner products, bound the
squared real cross term by the product of squared norms,
then use Cauchy–Schwarz in the site mean. Take $X,Y$
to be the half sum and half difference above. The two
shifted arrays have equal fourth norms. Taking square
roots gives

$$
 |d_j|_4^2\le |d_{j+1}|_4^2+3 h_j^{-2}|W_i(h_j)F|_4^2 .
$$

Since $|d_{J+1}|_4\le C/\ell$ by the pointwise row
bound, summing and using (6) proves (2). No torus
gauge fixing or change of the physical rows is used.

[Exact checks](check_overlap_binary_averages_dec13.py) test
run conditioning, noncommuting centered differences,
row contractions, the fourth-norm recursion and the
powers in (5)–(6).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
