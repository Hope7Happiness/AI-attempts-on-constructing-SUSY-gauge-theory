# Weighted mixed minors with arbitrary zero spaces

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. Retaining all the kernel lines

Use [centered minors (1)–(4)](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c**
and [tree moments (1)–(3)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**.
Fix one admitted field of the massless adjoint half overlap
$D$ with the thermal seam, periodic space, charge $C$,
positive Majorana exponent and $N=32b$, $b=3^i\ge3$.
Use quaternionic dimensions, one line per complex pair
preserved by the original antiunitary. Let $E_\pm$ include
the two entire chiral kernels with orthonormal columns,
$h_\pm$ in number, and $E=(E_+,E_-)$. Use $D^+$ for the
inverse on the complement extended by zero, and $K_{+-}$
for the minus to plus block of $D^+-(1-EE^*)$.

Let $I,J$ be unordered subsets of plus and minus coordinate
lines, of respective sizes $k_+,k_-$, with inclusions
$R_+,R_-$. Use $B(I,J)$ for the undivided product reading
of the centered factors $\lambda^TCP_i\lambda/2-1$
for the individual line projections $P_i$. It vanishes
unless $k_+-h_+=k_--h_-=m\ge0$. With this balance put
$h=h_++h_-$, $k=k_++k_-=h+2m$.
For any quaternionic block $L$ from minus to plus use
the same augmented minor as for $K_{+-}$,

$$
 T(L;I,J)=
 \begin{pmatrix}
     R_+^* L R_- & R_+^* E_+\\
     -E_-^*R_- &0
 \end{pmatrix},\qquad
 B(I,J)=p_{\rm red}\,|\det_{\mathbb C} T(K_{+-};I,J)| .
$$

Here $p_{\rm red}$ is the product of square roots of
nonzero singular values of $D$ with complex multiplicity.
The empty determinant is one. Suppose that
$E_+^* L=0$ and $L E_-=0$. Write $s_l$ for its squared
singular values with quaternionic multiplicity.
Use $e_m$ for the degree $m$ elementary symmetric
sum, with $e_0=1$. Then

$$
 \boxed{\displaystyle
   \sum_{\substack{|I|=k_+,\ |J|=k_-\\{\rm line\ sets}}}
           |\det_{\mathbb C} T(L;I,J)|=e_m((s_l)_l).}                 \tag{1}
$$

In particular no spectral label is used twice on the
right. This applies also when the two kernels have
different dimensions or one of them is zero.

## 2. Proof of the summed identity

For a rectangular quaternionic matrix $Y$ and $z\ge0$
let $\det_{\mathbb H}(1+zY^*Y)$ be the positive square
root of its complex determinant. In
[the positive Gram expansion §3](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**
take the stack of the identity and $\sqrt z\,Y$.
Explicitly, right multiply by $(1+zY^*Y)^{-1/2}$,
sum the absolute complex determinants of all maximal
row minors of this isometry to get one, then undo
the right multiplication. Expanding on the chosen
identity rows leaves the omitted identity columns
as the column set in $Y$. This gives

$$
 \det_{\mathbb H}(1+zY^*Y)
  =\sum_{\substack{|I'|=|J'|\\{\rm row\ and\ column\ sets}}}
            z^{|I'|}|\det_{\mathbb C} Y_{I',J'}| .
$$

For $u\ge0$ use

$$
 Y=\begin{pmatrix} L&\sqrt u\,E_+\\
                  -\sqrt u\,E_-^*&0\end{pmatrix}.
$$

The lower rows and right columns carry one power of
$u$ each in the absolute complex determinant, since
each quaternionic line has two complex coordinates.
The coefficient of $u^h z^{h+m}$ thus takes every lower
row and right column. It leaves precisely $h_++m$
upper rows and $h_-+m$ left columns. It is the left
side of (1). But

$$
 Y^*Y=\operatorname{diag}(L^*L+u E_-E_-^*,\, u1_{h_+}),\qquad
 \det_{\mathbb H}(1+zY^*Y)=(1+zu)^h\prod_l(1+z s_l).
$$

Here $L E_-=0$ makes the two positive terms in the
first block orthogonal. Extracting the same coefficient
proves (1).

## 3. Expansion along a matching

Write $K_{+-}=A+L$, still with $E_+^*L=L E_-=0$.
Use $|A_{ij}|$ for the quaternion norm of its first
summand at plus line $i$ and minus line $j$.
For a partial matching $M$ of the lines in $I,J$
use $I_M,J_M$ for the unmatched sets. The matching
uses each endpoint at most once. Then

$$
 \begin{aligned}
 |\det_{\mathbb C}T(K_{+-};I,J)|^{1/2}
   \le\sum_{\substack{M:\ |M|\le m\\{\rm matchings}}}
          \left(\prod_{(i,j)\in M}|A_{ij}|\right)
          |\det_{\mathbb C}T(L;I_M,J_M)|^{1/2}.                    \tag{2}
 \end{aligned}
$$

Indeed, for one moving quaternionic column the
left determinant root is subadditive. If the
remaining columns are dependent it vanishes.
Otherwise rotate those columns by a common left
unitary into all but one coordinate. The determinant
root is a constant times the norm of the remaining
entry in the moving column. Apply the triangle
inequality successively to each of the $k_-$
left columns. Leave its $L$ term together with
its entire bottom block, and split its $A$ term
into single upper entries with zero bottom block.
Two selected entries in the same row give zero.
Expansion along the single entries leaves the
indicated minor, with no permutation signs in
the absolute value. At $|M|>m$ there are fewer
than $h_+$ upper rows for the right columns.
This proves (2) before summing over any fine lines.

## 4. A bound for the weighted sum at one field

Use the physical clipped chord $t_{ij}$ between
the sites of two lines and the increasing weight
$w(t)=t^4(1+\log(1/t))^2$ of tree moments (3),
including $t_{ij}=N^{-1}$ at contact. Write
$w_N$ for the minimum product of edge weights over
spanning trees on all $k$ labels, equal to one for
$k\le1$. A matching is acyclic and extends to a
tree when $k\ge2$. The extra factors are at most
one. Thus $w_N\le\prod_{(i,j)\in M}w(t_{ij})$.
Use $x_b=2/(b+1)$ and put

$$
 H=x_b^2\sum_{i,j\ {\rm opposite\ lines}}w(t_{ij})|A_{ij}|^2,
 \qquad
 C_{k_+,k_-,m}=\sum_{\substack{0\le p\le m\\{\rm matching\ sizes}}}
                  \binom{k_+}{p}\binom{k_-}{p}p!.
$$

The summation in $H$ uses the plus line first.
Squaring (2) by Cauchy–Schwarz with the displayed
count gives

$$
 \boxed{\begin{aligned}
 &x_b^k\sum_{\substack{|I|=k_+,\ |J|=k_-\\{\rm line\ sets}}}
                    w_N B(I,J)\\
 &\quad\le C_{k_+,k_-,m}\,p_{\rm red}\,x_b^h
    \sum_{\substack{0\le p\le m\\{\rm matching\ sizes}}}
              \frac{H^p}{p!}\,e_{m-p}((x_b^2s_l)_l).
 \end{aligned}}                                                       \tag{3}
$$

In fact, at fixed unmatched sets extend the sum on
the $p$ matched pairs to all ordered lists of pairs,
including repeats, and divide by $p!$. Every admissible
matching was counted $p!$ times before the division.
This costs $H^p/p!$ with $2p$ powers of $x_b$.
The remaining sum is (1) at degree $m-p$. This
argument keeps the entire coherent minor of $L$
until (1), including all its internal cancellations.

The ordered normalization in tree moments (1)
multiplies (3) by $k_+!k_-!$ before integration and
division by $Z_0$. A repeated identical line still
gives zero. Distinct lines at one site remain in the
sum. In particular this proof never divides by a
fixed-field vacuum.

[Exact diagnostics](check_overlap_soft_minors_dec16.py)
test quaternionic rotations, the coefficient with
both kernel dimensions retained, the matching
expansion, and weighted sums with coincidences.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
