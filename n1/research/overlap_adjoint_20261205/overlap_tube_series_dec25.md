# Absolute series including every contact among the observing levels

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [spread (1)–(4)](overlap_tube_spread_dec25.md)
at **2d7d95cba2643c0714aa96a6b0e71c299d374d0b**.
The rows in this note are the auxiliary rows and their
unsubtracted field readings. The separate measured
noise of [continuation §3](overlap_division_continuation_dec25.md)
is not part of these rows.

## 1. Coefficients on the original history

Take a finite ordered label list. At each label $i$
allow a sum of rows
$$
 f_i=\sum_{\substack{0\le l\le s\\\mathrm{levels}}}
                             a_l^{-3/2} f_{i,l} B_l,\qquad
 b_i=\sum_{\substack{0\le l\le s,\ q\\
                 \mathrm{level,\ site,\ spin,\ color}}}
                            \|(f_{i,l})_q\|_\infty .
$$
The coefficient functions may depend jointly on all
the links and all the draws. Take nonnegative radii
$r_i$ with $\sum_{i\ {\rm labels}} r_i b_i\le R$.
Delete zero rows and absorb $b_i$ in $r_i$,
so all remaining $b_i=1$. For an exterior series
$Y$ on this list use the norm
$$
 \|Y\|_r=\frac1{\mathcal Z}
       \int\sum_{\substack{I\\\mathrm{label\ subsets}}}
                            |Y_I|\prod_{i\in I} r_i\,d\mu .
$$
Here $Y_I$ are unnormalized coefficients at the draw.
Different coefficients can have different multipliers
of modulus at most one after extraction.
Let $Y$ be the centered polynomial and $Y^{\rm raw}$
the polynomial on the same raw slots.
Use $\rho<1$ from [joint variation §3](overlap_division_variation_dec24.md),
and put
$$
     \gamma_{s,N}=a_s^{-3/2}\rho^{N-s},\qquad
     G_\delta(v)=\sum_{\substack{p\ge0\\\mathrm{source\ degrees}}}
                  \frac{v^p}{(p!)^{1-\delta}} .
$$
For $A_{s,j}$ of spread §3 and its common onset,
$$
 \boxed{\begin{aligned}
 \|Y\|_r&\le G_\delta(R A_{s,j}),\\
 \|Y^{\rm raw}-Y\|_r
    &\le (\cosh(R\gamma_{s,N})-1)G_\delta(R A_{s,j}),\\
 \|Y^{\rm raw}\|_r
    &\le \cosh(R\gamma_{s,N})G_\delta(R A_{s,j}).
 \end{aligned}}                                                     \tag{1}
$$
All three are variations before even the finest
gauge integral. The degree-$p$ part on the first
line is bounded by the $p$th summand. On either
other line use the degree-$p$ homogeneous term
$R^p[R^p]$ of the corresponding bound.
For partial restoration in the scheme of
[insertions (2)](overlap_division_insertions_dec24.md),
blob **580320f6fd4bbbce6466c0472710532b7ed59b82**,
remove every contact incident on a centered
slot. The restoring exponential then uses
only the raw subset. The direct mixed field
product is treated separately below.

Indeed, for the first line apply spread (3) and
the elementary symmetric sum bound in words (3).
For the others use [raw (1)](overlap_mixed_raw_dec25.md),
blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**,
with only these output rows. The scalar two-form
in source order has entries $f_i C^{-1} f_k^T$.
On any $2q$ slots the exponential coefficient
is the Pfaffian with the ordering sign.
The modulus of each determinant term need
not be used separately. The determinant itself
is the exterior pairing of the $2q$ rows
with the $2q$ transformed columns. Both
exterior norms are at most the product of the
row norms, since $C^{-1}$ is unitary. Moreover
$$
 \|f_i\|_2
 \le \sum_{\substack{0\le l\le s\\\mathrm{levels}}}
            a_l^{-3/2}\rho^{N-l}\|f_{i,l}\|_2
 \le\gamma_{s,N}.
$$
Taking the square root of the modulus of
the determinant gives the bound $\gamma_{s,N}^{2q}$
on the Pfaffian, including linearly dependent
rows. Thus the exponential at a draw costs
at most $\cosh(R\gamma_{s,N})$, or that number
less one on removing its constant. Multiply
before integration and drop disjointness
only in the nonnegative upper bound. This
proves (1) with all contacts and no conditional
inverse.

## 2. Direct mixed field product

This argument for mixed products was contributed
by OpenAI Codex GPT-6 /root/heat_audit.
In the direct product of $\lambda$ and
$\psi=\lambda+\chi$ of [words (2)–(3)](overlap_occupied_words_dec24.md)
the independent $\chi$ cancels just the
centered–centered block. It leaves both
mixed blocks. Thus on $r'$ raw and $c'$ centered
slots with $r'+c'=2q$ the restoring matrix,
ordered raw first, has form
$$
 \begin{pmatrix} A&D\\ -D^T&0\end{pmatrix},
$$
where $A,D$ are the corresponding blocks
of the full form in §1. If $D$ has rank
less than $c'$ its kernel gives a null vector.
Otherwise choose a unitary matrix on the raw
rows to put $D$ in the form $(T^T,0)^T$
with $T$ square of size $c'$. This is a
congruence on the whole form, so the modulus
of the Pfaffian is unchanged. In every matching
each centered slot uses one of the first $c'$
raw slots. The modulus therefore equals
$|\det T|$ times the modulus of the Pfaffian
on the remaining transformed raw rows, including
the empty case.

By the same exterior estimate, $|\det T|$
costs the norms of all centered rows and
of the first $c'$ transformed raw rows.
The last Pfaffian costs the remaining row
norms. For $r'>0$ the product of all transformed
raw row norms is at most
$$
 \left(\frac1{r'}\sum_{\substack{i\\\mathrm{raw\ rows}}}
                                  \|f_i\|_2^2\right)^{r'/2}
                 \le\gamma_{s,N}^{r'}
$$
by the arithmetic and geometric mean inequality
and unitary invariance of the sum of squares.
Thus each mixed Pfaffian again costs at most
$\gamma_{s,N}^{2q}$. All other arguments for
(1) apply to the direct mixed prescription.

## 3. Onsets, radii and scales

For $v\ge0$ and $w=v^{1/(1-\delta)}$ one has
$$
 G_\delta(v)=\sum_{\substack{p\ge0\\\mathrm{degrees}}}
        \left(\frac{(2w)^p}{p!}\right)^{1-\delta}
                            2^{-p(1-\delta)}
 \le (1-2^{-(1-\delta)/\delta})^{-\delta}
                          e^{2(1-\delta)w} .                       \tag{2}
$$
Use Hölder with reciprocal exponents $1-\delta,\delta$.
On a fixed period (1) is uniform in $N$ at every
finite $R$, with the raw difference tending to zero.
For fixed $s$ take $j$ of spread (4) on the growing
diagonal. For any fixed $\eta>0$ and $R_0<\infty$
the whole series is uniformly bounded at
$$
                          R=R_0 d^{-9/2-\eta},                     \tag{3}
$$
and the tail from degree $p$ costs $2^{-p}$ times
the bound at $2R_0$. Even at **fixed** $R$
one can make the norm of the difference in (1)
tend to zero. For example delay at that $s,d$
until
$$
 \gamma_{s,N}^2\le
       2^{-i} \exp\{-d^{(9/2+2\eta)/(1-\delta)}\},
                      \qquad d=3^i .
$$
Here $i$ is the period exponent. The bound follows
from (2), spread (4) and
$\cosh u-1\le u^2 e^{|u|}/2$.
One can impose the delays for any finite set of
$s$ and then exhaust the nonnegative integers.
The increasing choice can preserve the cutoff
and period extractions by further subselection.

For fixed $R$ the first and third lines of (1)
may grow with $d$. In particular a small difference
does not give the volume-uniform bound on either.
There is no radius change to the specified physical
tests in the theorem being sought.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
