# Translated overlap projections with the boundary strips retained

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.
Use the [transported block §§1–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**,
[translated frames §§1–2](overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7** and
[the centered matrix estimate (1)–(6)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/abc3f865e557edf18fdae66bb28c53ba5fc408dc/n1/research/overlap_adjoint_20261205/overlap_sign_variance_dec13.md)
**e6f834fd697e2ae401ebe5343cc22cca387a9234**.

## 1. Full projection and restrictions of the input columns

Use the three probabilities of the centered matrix estimate,
including the original massless law and every indicated
homogeneous coefficient law. Keep its full thermal half
overlap, collar, $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$
in a compact positive interval, $\eta=\beta^{-1/220}$.
For ternary $b=3^h$, $0\le h\le i$, let $n=N/b$ and
$r_b=\lceil V\eta/b\rceil$. The actual block coisometry
$Q_{b,x}$ at fine origin $x$ has coefficient $b^{-2}$
times an orthogonal transport at every site of a cell.
This includes the signed temporal seam.

In each cell take a rectangular set $R$ consisting of the
last $b_\mu$ sites on each axis $\mu$, with each $b_\mu$
a power of three from one to $b$. Put
$\rho=|R|/b^4$. Write $Q_{b,x,R}$ for the same matrix
with columns outside those sets set to zero. Set

$$
 \overline P_{b,R}=\frac1V
  \sum_{x\ {\rm fine\ origins}}Q_{b,x,R}^T Q_{b,x,R}.
$$

The full rectangle gives exactly $\overline P_b$ of
translated frames (1). All matrices act on the same
fine space. Write $\|P\|_{L^r}=(\mathbb E\|P\|_{\rm op}^r)^{1/r}$.
We prove for every such $R$

$$
 \boxed{\displaystyle
 \|\overline P_{b,R}\|_{L^{r_b}}
 \le \min\!\left(\rho^2,\ C\rho\, n^4\beta^{-1/220}
                                     (\log\beta)^4\right).}           \tag{1}
$$

The first bound holds pointwise. The restricted map times
its transpose is $\rho 1$ by orthogonality and disjoint cell
supports. The reversed product is therefore bounded by
$\rho$ times the diagonal indicator of the retained sites.
The average of that indicator is $\rho 1$.

For the full projection the previous bound was
$Cn^2\beta^{-1/440}\log\beta$. The gain at fixed period
uses the actual translated square matrices at finer widths.
The restricted maps below only split a sum.
Every input column is restored.

## 2. The diagonal part

At each width use the deterministic number

$$
 M_b=\max_{R\ {\rm rectangles}}
                  \rho^{-1}\|\overline P_{b,R}\|_{L^{r_b}}\le1 .
$$

Consider $n^4\eta<1$, since otherwise (1) is immediate.
Here $b=3\ell$ and $\ell$ grows faster than every fixed
power of $\beta$. Partition into $81$ children of width
$\ell$ with offsets in $\{0,1,2\}^4$ in units of $\ell$.
If $b_\mu=b$ all three positions are allowed. Otherwise
only the last position is allowed. Denote the number of
allowed children by $H$. All have the same restricted
rectangle $R'$ with sides $\min(\ell,b_\mu)$, of fraction

$$
                       \rho'=81\rho/H .
$$

For each parent let $Q_Y$ be its child map at allowed
offset $Y$, with restriction $R'$ included. Let $g_Y$
be the orthogonal transport in the upper step. The
parent map is $\frac19\sum_{Y\ {\rm allowed}}g_Y Q_Y$.
At fixed offset, averaging the sum of $Q_Y^TQ_Y$ over
parents and origins gives $\overline P_{\ell,R'}/81$.
Indeed each fine point occurs as child root $n^4$
times and as root in the full finer grid $(3n)^4$ times.
The paths from the finer root agree in both counts.
Translating across the fixed seam changes the transport by
the prescribed signs. A sign at the output root cancels
in the square.

Thus after including the parent factor $1/81$, the
diagonal part of $\overline P_{b,R}$ is exactly
$H\overline P_{\ell,R'}/81^2$. Since $r_\ell\ge r_b$,
its $L^{r_b}$ norm is at most

$$
                         \rho M_\ell/81.                            \tag{2}
$$

## 3. Averaging the coefficient matrices of one off-diagonal pair

Fix distinct allowed $Y,Z$. Interchange them if necessary
so $Y_\mu<Z_\mu$ on one axis. That axis is unrestricted
in $R'$ by §2. We treat together the term
$Q_Y^Tg_Y^Tg_ZQ_Z$ and its transpose, before the factor
$1/81$. Write $g=\ell-1-z_\mu$ for the gap of a site
in $Y$ with coordinate $z_\mu$ relative to its root.

Let $L_0$ be the smallest power of three at least
$\eta\ell$. Keep the end interval $0\le g<L_0$ for the
moment. Partition the rest into

$$
  L\le g<3L,\qquad L=L_0,3L_0,\ldots,\ell/3,
                    \qquad \tau=L/\ell .                           \tag{3}
$$

Let $Q_{Y,L}$ include just those columns of $Q_Y$ in
one interval (3). Its squared operator norm is
$2\tau\rho'$. In the matrix order,

$$
 Q_{Y,L}^T Q_{Y,L}
  \le 2Q_{Y,<3L}^T Q_{Y,<3L}+2Q_{Y,<L}^T Q_{Y,<L},
$$

where $<$ denotes the indicated end interval. Indeed
$Q_{Y,L}=Q_{Y,<3L}-Q_{Y,<L}$. Both rectangles on the
right occur in $M_\ell$, with fractions $3\tau\rho'$
and $\tau\rho'$.

Fix a base origin and take the $p=(\ell/3)^3$ additional
shifts of translated frames §2, longitudinal component zero
and transverse coordinates in $\{0,3,\ldots,\ell-3\}$.
Use one word per parent per shift. On the upper path to
$Z$ it is the length-$\ell$ fundamental edge on axis
$\mu$ starting at longitudinal child coordinate $Y_\mu$.
Select its last $L$ links. By monotonicity the upper
path to $Y$ omits this edge. Transverse spacing modulo
$\ell$ separates lines for different shifts. Within
each shift the parent interiors separate the selected
segments. These facts give disjointness, absence of shared
plaquettes and no other appearances on the upper paths.
On the lower paths the $g\ge L$ restriction prevents
any use of the selected links in $Y$ across all shifts.
The $Z$ paths stay in the later longitudinal child.
The argument takes place modulo the period, exactly
as in translated frames §2. Restriction on the other
axes removes columns only.

Use the nine real entries of the adjoint rotation of
this word, each centered in its Haar variable by absence
of invariant vectors. For each fixed entry and each
word $j$ write $G_j$ for that entry. Its coefficient in
the term plus transpose is a symmetric matrix

$$
 A_j=Q_{Y,L}^T U_j Q_Z+Q_Z^T U_j^T Q_{Y,L}
$$

on the fine space. Here $U_j$ is a color matrix unit
acting trivially on spin between two orthogonal transports
of norm one, with any seam signs included. The choice
of transposed rotation just permutes the nine entries.
All the coefficients use only the common unselected
exterior. The two child supports are disjoint. Hence
$\|A_j\|_{\rm op}\le1$ and

$$
 A_j^2\ \le\ \rho' Q_{Y,L}^T Q_{Y,L}
                       +2\tau\rho' Q_Z^T Q_Z .                      \tag{4}
$$

For a quantity indexed by the base origin denote its
uniform average over all $V$ such origins by angle brackets.
Adding any fixed transverse shift to this average just
permutes the origins. Combining (4) with the two end
rectangles and the counting of §2 gives

$$
 \boxed{\displaystyle
 \left\|\left\langle\frac1p
        \sum_{j\ {\rm words}} A_j^2\right\rangle\right\|_{L^{r_b}}
   \le\frac{10}{81}\tau(\rho')^2 M_\ell .}                          \tag{5}
$$

The separate contributions to the numerator are
$2(3+1)$ and $2$. No translation invariance of the
probability was used. In particular, it is the average
of the squares which has this estimate. Taking the
operator norm at each base origin beforehand would
not give (5).

## 4. Off-diagonal bound

In the centered matrix estimate use $M=p n^4=V/(2187\ell)$
words and dimension $d=12V$. Here $M\le V\eta/\beta$
eventually and $L\ge\eta\ell$ dominates $\beta$.
With $k_0=\lceil A V\eta/L\rceil$ there,

$$
 \frac{k_0+\log(2d)+r_b}{p}
             \le C n^4\eta/\tau,\qquad
 \frac{V\eta}{\beta r_b}\ge b/(2\beta).
$$

The first inequality uses $V/(Lp)=2187 n^4/\tau$
and $V\eta/b\ge N^3\eta$. Apply (2) there in both
signs. For each base origin the observable
$p^{-1}\sum_{j\ {\rm words}} G_j A_j$ and its negative
are bounded above by $\pi\theta/(4p)$ times the sum
of the squares plus a nonnegative scalar times the
identity. The $L^{r_b}$ norm of that scalar is at most

$$
            C n^4\eta/(\tau\theta)+ n^4 e^{-b/(2\beta)} .
$$

Average these inequalities over base origins.
For a Hermitian matrix bounded on both sides by a
positive matrix, its norm is at most the norm of the
latter by testing unit columns. Use (5) and the triangle
inequality on the scalar errors. For each entry this gives

$$
 \left\|\left\langle\frac1p
        \sum_{j\ {\rm words}}G_j A_j\right\rangle\right\|_{L^{r_b}}
 \le C\left(\theta\tau(\rho')^2 M_\ell+
             \frac{n^4\eta}{\theta\tau}+n^4 e^{-b/(2\beta)}\right).
$$

Take the infimum over deterministic $\theta>0$.
Sum the nine entries, thereby restoring the entire
pair plus transpose for this interval. Its base and
shift average equals the original average over origins.
The resulting bound is

$$
                 C\rho'\sqrt{n^4\eta M_\ell}+
                            C n^4 e^{-b/(2\beta)} .                  \tag{6}
$$

In particular the factor $\tau$ in (5) has canceled
the reciprocal interval width. Since $\rho'\ge\ell^{-4}$
the last term is bounded by $\rho'\eta$ for all large $N$.
There are at most $C\log\beta$ intervals in (3).

For the remaining end interval the two relevant fractions
are $\rho' L_0/\ell$ and $\rho'$. At each field apply
Cauchy–Schwarz to the pair tested on a unit column, summing
over origins and parents. The two squared factors are
bounded by $(\rho' L_0/\ell)^2/81$ and $(\rho')^2/81$
by the deterministic part of (1) and the same counting.
Including the transpose costs at most
$2(\rho')^2 L_0/(81\ell)\le C\rho'\eta$. This restores
the last columns, without a conditional centering claim
for paths through the selected links.

## 5. Summing all widths

There are $H(H-1)/2$ unordered pairs. Use
$H\rho'=81\rho$ and $H\le81$. After restoring the
factor $1/81$, adding (2), and maximizing over the
rectangles we obtain

$$
 M_b\le\frac{M_\ell}{81}
          +C\log\beta\left(\sqrt{n^4\eta M_\ell}+\eta\right).        \tag{7}
$$

Divide by $n^4\eta$. With $X_b=M_b/(n^4\eta)$,
the finer period is $3n$, so the diagonal coefficient
of $X_\ell$ is exactly one. Thus for large $\beta$

$$
 X_b\le X_\ell+C\log\beta\,(\sqrt{X_\ell}+1),
 \qquad \sqrt{X_b}\le\sqrt{X_\ell}+C'\log\beta .
$$

At the first finer period with $(3^j n)^4\eta\ge1$
the deterministic bound gives $X_{b/3^j}\le1$.
There are at most $C\log\beta$ steps. Squaring gives
(1), including every rectangle at the original width.

For a fixed period the full projection bound is
$C_n\beta^{-1/220}(\log\beta)^4$.
This is a bound on the retained fraction averaged over
origins for arbitrary fine unit columns. The passage to
one origin requires the covariance of the tested object
and the translation invariance of its law, as in
translated frames (7). Normalization by the physical
massless vacuum for marked fields remains a separate
estimate.

[Exact checks](check_overlap_translated_slices_dec13.py)
cover the mask recurrence, translated squares, disjoint
child products, the gap partition and the scale factors.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
