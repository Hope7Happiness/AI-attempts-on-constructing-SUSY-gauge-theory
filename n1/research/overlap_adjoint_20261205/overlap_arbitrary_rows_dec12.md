# Centered line averages with arbitrarily overlapping physical source rows

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **a12e81edfbcd431d654f358c5e98c66e9dcae058**.
[Signs and many-line comparison](overlap_source_signs_dec12.md)
**a1796863d37b1ab27f8149106ea8cb6e9429c988**.

## 1. A bound without a frame hypothesis

Use the original [positive-exponent half-overlap](measure_and_chiral.md)
and the notation of [the sign estimate §1](overlap_source_signs_dec12.md).
In particular the $p$ words have $L$ selected links
each and $G_x(W_x,\mathcal F)$ is real, bounded by
one and centered in that word. The $2l$ rows per
copy have norm at most one and can depend on the
entire unselected field $\mathcal F$. Impose **no**
condition on the norm of their stack. They may be
identical across copies. For every fixed $l\ge0$
the ordered readings

$$
  J_x=m^l\left\langle\prod_{j=1}^{2l}\lambda(h_{xj})
                                      \right\rangle_{m,U}
$$

obey, uniformly over $0<m\le1$,

$$
 \boxed{\displaystyle
   \mathbb E_m\left|\frac1p\sum_{x\ \mathrm{copies}}G_x J_x\right|
           \le \frac{C_l}{\sqrt{\log\log\beta}} .}                   \tag{1}
$$

Here $\mathbb E_m$ is for the original gauge probability.
Assume $p\ge\beta$, $L\ge C\beta$ and (7) of the sign
estimate with $k_0=\lceil p\beta^{-1/880}\rceil$.
All bounds hold at sufficiently large cutoffs. For
example these conditions hold for $p\ge c V/b$ and
$L\ge c b\beta^{-1/440}$, $b=N/32$. In fact then
$k_0 L/\beta\ge c' V\beta^{-1-3/880}$, exceeding
the cost $C_1 V\beta^{-1-4/880}$, and
$k_0 L/(\beta p)\to\infty$.

We give the bound with the absolute value **inside**
the gauge expectation. The proof splits the row stack
at two singular levels. On the part of bounded norm
we can sample signs. On the part of small rank a
maximization over all contractions replaces the
actual gauge-dependent covariance.

## 2. A supremum over contractions

We first prove the independent-sign estimate used below.
Fix $2j$ rows $u_{xi}$ per copy on a space of dimension
$r$, all of norm at most one. Put $U_x$ for their stack
at that copy. For complex skew $r$ by $r$ matrices $T$
of operator norm at most one set
$H_x(T)=\operatorname{Pf}(U_x T U_x^T)$, with value
one for the empty Pfaffian. For independent fair signs
$\epsilon_x$,

$$
 \mathbb E_0 \sup_T
   \left|\frac1p\sum_{x\ \mathrm{copies}}\epsilon_x H_x(T)\right|
               \le C_j\sqrt{\frac{1+r}{p}} .                        \tag{2}
$$

In fact for a single factor $u_x T v_x^T$ the
unscaled sum has expected supremum at most
$\sqrt{rp}$. Use $\|T\|_{\rm HS}\le\sqrt r$ for the
Hilbert–Schmidt norm and

$$
  \mathbb E_0\left\|\sum_{x\ \mathrm{copies}}
                    \epsilon_x v_x^T u_x\right\|_{\rm HS}^2
     =\sum_{x\ \mathrm{copies}}\|v_x\|^2\|u_x\|^2\le p .
$$

This bounds either the real or the imaginary parts.
We detail why products of a fixed number of such
entries cost only a constant depending on their count.

For a compact set of real arrays $v=(v_x)$ with
$|v_x|\le1$, let $\mathcal R$ be the expected
supremum of $|\sum_{x\ \mathrm{copies}}\epsilon_x v_x|$.
Applying a real Lipschitz function $f$, with $f(0)=0$
and Lipschitz constant $K$, to each coordinate gives
an expected supremum at most $2K\mathcal R$.
Indeed adjoin the zero vector and bound the absolute
supremum by adding the two signed suprema, equal in
expectation. For the positive supremum fix the other
signs and let $a_v$ denote their contribution. Averaging
over one sign gives

$$
 \frac12\sup_{v,w}
       (a_v+a_w+f(v_x)-f(w_x))
 \le \frac12\sup_{v,w}(a_v+a_w+K|v_x-w_x|).
$$

Exchanging $v,w$ shows the right side equals the
same average with $K v_x$ in place of $f(v_x)$.
Repeat for every coordinate. Apply this to $f(t)=t^j$
and the polarization identity

$$
 \prod_{i=1}^j a_i=
 \frac{j^j}{2^j j!}
 \sum_{\epsilon\in\{-1,1\}^j\ \mathrm{signs}}
       \left(\prod_{i=1}^j\epsilon_i\right)
       \left(\frac1j\sum_{i\ \mathrm{factors}}\epsilon_i a_i\right)^j
                  \qquad(j\ge1).
$$

Only terms using each factor once survive. Each real
linear average on the right has the one-factor
bound by the triangle inequality. Split complex
products into real ones, and expand the Pfaffian
using its finite list of pairings. This proves (2).
For $j=0$ use the second moment of the sign sum.
Changing one sign in the supremum in (2) costs at
most $C_j/p$ by the same pairing bound. Measurability
for varying rows follows by a countable dense set of
skew contractions.

## 3. Separating two parts of the same ordered word

If $l=0$, (9) of the sign estimate for the absolute
sign average and conditional Jensen using (2) there
give (1) directly. Now fix $l\ge1$.
For each exterior form the positive matrix on fine
columns

$$
        K=\sum_{x,i\ \mathrm{copy\ and\ row\ slots}}
                 h_{xi}^\dagger h_{xi},\qquad \operatorname{Tr} K\le2lp .
$$

Let $1<B<M$ be thresholds chosen below and use the
three spectral projections of $K$ on $[0,B],(B,M),[M,\infty)$
in this order. Split each row by right multiplication by
these projections. Write $u_{xi}$ for the first part
and $v_{xi}$ for the last. Denote the middle projection
by $P$ and the last one's rank by $r$. We have

$$
 \sum_{x,i\ \mathrm{slots}} u_{xi}^\dagger u_{xi}\le B1,\qquad
 \sum_{x,i\ \mathrm{slots}}\|h_{xi}P\|^2=\operatorname{Tr}(KP),
                  \qquad r\le 2lp/M .                               \tag{3}
$$

The actual scaled covariance is $R=-m(CD_m)^{-1}$,
a skew contraction by the mass identity. At each copy
$J_x$ is its Pfaffian on that ordered list of rows.
An ordered reading of norm-bounded rows has modulus
at most the product of their norms times the number
of pairings. Multilinearity, a telescoping replacement
and Cauchy–Schwarz in (3) show that deleting all middle
parts costs at most $C_l\sqrt{\operatorname{Tr}(KP)/p}$
in the absolute average in (1), for every gauge field.

Next discard the pairings between first and last parts.
For fixed slots $i,j$, let $U_i$ be the matrix with
rows $u_{xi}$, and $V_j$ the one with rows $v_{xj}$,
as $x$ runs through the copies. The diagonal entries
of $U_i R V_j^T$ are the crossed contractions. Since
this matrix has rank at most $r$, its trace norm
is at most $\sqrt r$ times its Hilbert–Schmidt norm.
Summing absolute diagonal entries costs at most
the trace norm, by multiplying by diagonal phases
and using the singular value decomposition. Thus

$$
 \frac1p\sum_{x\ \mathrm{copies}}
       |u_{xi} R v_{xj}^T|
 \le\frac{\sqrt r}p\|U_i\|\,\|R\|\,\|V_j\|_{\rm HS}
                       \le\sqrt{2lB/M}.                             \tag{4}
$$

The reverse pairing has the same bound by skewness.
All other factors have modulus at most one. Thus
the total crossed cost is at most $C_l\sqrt{B/M}$.

For each assignment of the slots to the remaining
two parts, only even sizes $2(l-j)$ and $2j$ can
contribute. Retaining their original relative order,
the value without crossed pairings is the product
of the two Pfaffians times the sign of this shuffle.
Call the first reading $J_x^{(1)}$ and the last
$J_x^{(2)}$. Choose an orthonormal basis of the
last subspace by projecting coordinates and using
Gram–Schmidt in a fixed order. This choice and
all three projections are measurable in the exterior.
In that basis $J_x^{(2)}=H_x(T)$ of §2 for the same
skew contraction $T$ at all copies. Explicitly if
$E$ includes that basis into the fine columns, then
$T=E^\dagger R\bar E$ and the rows are $v_{xi}E$.
The matrix $T$ can depend on **all** the selected links.

## 4. The two estimates in one joint law

For the first part use (2) of [the sign estimate](overlap_source_signs_dec12.md)
with frame bound $B$ and $l-j$ pairs. Conditional
expectation given $U$ includes all auxiliary signs.
Separately for the real and imaginary parts,
conditional Jensen gives

$$
 \begin{aligned}
 &\mathbb E_m\left|\frac1p\sum_{x\ \mathrm{copies}}
           G_x\,(\operatorname{Re} J_x^{(1)}) J_x^{(2)}\right|\\
 &\qquad\le (16B)^{l-j}\,
       \mathbb E\sup_T
        \left|\frac1p\sum_{x\ \mathrm{copies}}\xi_x H_x(T)\right|\\
 &\qquad\le C_l B^{l-j}
 \left(\sqrt{1/p+2l/M}
       +\sqrt{(k_0/p)\log(ep/k_0)}\right).                          \tag{5}
 \end{aligned}
$$

For the second inequality use (2) and (3) here,
then (9) of the sign estimate for a function of the signs and
the exterior. If the dimension changes, the bound
$2lp/M$ on the dimension is uniform. The same proof
with the other choice of sign law gives the imaginary
part. This is why no independence assumption on the
actual $R$ or its correlation with the row space
is needed.

Take deterministic threshold pairs
$B_1=\log\beta$, $M_i=B_i^{2l+2}$,
$B_{i+1}=M_i$. Keep all such pairs with
$B_i\le\beta^{1/(7040l)}$. Their number is at least
$c_l\log\log\beta$ eventually. Indeed
$\log B_i=(2l+2)^{i-1}\log\log\beta$, and taking one
more logarithm of the threshold condition gives the
count. The open middle intervals are disjoint.
Choose the pair with smallest **expected**
$\mathbb E_m\operatorname{Tr}(KP)$, so its value
is at most $C_l p/\log\log\beta$ by (3). This chooses
one deterministic pair. All spectral projections in
the tests are measurable in the exterior.

The mean deletion cost is now at most
$C_l/\sqrt{\log\log\beta}$ by Jensen.
The crossed cost from (4) is at most $C_l/B$.
In (5) the rank term costs at most $C_l/B$,
and the other two contributions at most

$$
      C_l\beta^{1/7040}
           \left(\beta^{-1/2}+\beta^{-1/1760}\sqrt{\log\beta}\right).
$$

Sum over the finitely many assignments. This proves (1)
without any frame bound on the input.

[Finite checks](check_overlap_arbitrary_rows_dec12.py)
test the projection split, crossed trace norm estimate,
Pfaffian signs, polarization and rates. The ordered
source still carries its $m^l$ factor. No unweighted
massless integrability statement has been used.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
