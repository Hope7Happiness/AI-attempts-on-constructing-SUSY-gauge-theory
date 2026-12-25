# A sharp bottom estimate and two outside tails on the entire output matrix

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [positive (1)–(3)](overlap_window_positive_dec25.md)
through **2074f2d80055fa7c8bf8ed3d48bda5d7527debba**.
Retain the same parameters and history. Write $E_c$
for the orthogonal spectral projection at each **distinct**
singular height $c$ of $D$. Use the same letter $E$
with an interval subscript for its spectral projection.
At $p_0>0$ use $K=D^{-1}-1$ and $s_c=\sqrt{1-c^2}$.
All expectation formulas below refer to $\mathbb E_0$.
Before dividing by $\mathcal Z$ a two-row coefficient
on the singular strata is identically zero by
[rows §2](overlap_spectrum_rows_dec25.md),
blob **57833aec8ec8d3a8493595afdc023e2ffb623b5b**.
This observation does not apply to the four-row
positive coefficient used to prove positive (3).

## 1. The full two-row test

Keep $B=B_s$ undivided by any additional waves.
Use the trace norm $\|T\|_1=\operatorname{Tr}\sqrt{T^\dagger T}$
and the counting Hilbert–Schmidt norm $\|T\|_2$.
At a height $c>0$ the centered matrix in source order is
$$
        A_c=B E_c K C^{-1} B^T.
$$
The matrix of fine contacts is $G_c=B E_c C^{-1} B^T$.
They define the original source coefficient after
multiplication by $p_0$. For the ordinary raw rows take
their sum, and for the centered prescription omit $G_c$.
Since $E_c^T C=C E_c$, the contraction factors
through $B E_c$ and its transpose. The middle
operator for $A_c$ has norm $s_c/c$, by
$K^\dagger K=|D|^{-2}-1$, and for $A_c+G_c$
it has norm $1/c$. Therefore
$$
 \begin{aligned}
       \|G_c\|_1 &\le \|B E_c\|_2^2,\\
       \|A_c\|_1 &\le (s_c/c)\|B E_c\|_2^2,\\
       \|A_c+G_c\|_1 &\le c^{-1}\|B E_c\|_2^2 .                    \tag{1}
 \end{aligned}
$$
These follow by the trace norm product bound for
two Hilbert–Schmidt factors. They do not require
choosing singular bases or bounding entries separately
by their individual maxima.

From [variation §3](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**,
and the interval wave bound after (9) of
[trajectory](overlap_occupied_trajectory_dec24.md),
blob **861e6c03a5bd8857304e336f339076d1115f7b58**,
for every $\eta>0$,
$$
 \begin{aligned}
    \|B\|_2^2 &\le 12 V_s L^{s-N}
                  \exp\left(\sum_{\substack{s\le j<N\\\mathrm{levels}}}z_j\right)
                      \le C_{s,d,\eta}\,a^{1-\eta},\\
    q_N\mathbb E_0\|B D^{-1}\|_2^2
       &= q_N\mathbb E_0(\|B\|_2^2+\|B K\|_2^2)
                      \le C_{s,d}.                                \tag{2}
 \end{aligned}
$$
For the first use $\|S_j\|\le L^{-1/2}$ and
the wave bound for exponent $\eta/2$ per letter.
For the second use $K^\dagger=-K$, positive (3)
and [powers (3)](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**,
which gives $c_\eta a^{1+\eta}\le q_N\le C_\eta a^{1-\eta}$.
The second estimate remains true with a nonnegative
factor $Y(A)$ inside and its $L^1(d\lambda)$ norm on
the right, by positive (2)–(3) and the same density
bound on the vacuum, using the empty coordinate in
density (1) there.

## 2. Absolute estimates before the original gauge average

Let $T_c$ be any one of $A_c,G_c,A_c+G_c$, even
chosen separately on each height. Equations (1)–(2)
give for $0<u,v\le1$
$$
 \boxed{\begin{aligned}
    \mathbb E_0\sum_{\substack{0<c\le u\\\mathrm{heights}}}\|T_c\|_1
       &\le C_{s,d}\,u/q_N,\\
    \sum_{\substack{v\le c\le1\\\mathrm{heights}}}\|T_c\|_1
       &\le C_{s,d,\eta}\,a^{1-\eta}/v,\\
    \mathbb E_0\sum_{\substack{0<c\le1\\\mathrm{heights}}}\|T_c\|_1
       &\le C_{s,d,\eta}\,a^{-\eta}.
 \end{aligned}}                                                    \tag{3}
$$
For the first use $1/c\le u/c^2$ and for
the second $1/c\le1/v$. For the third apply
Cauchy–Schwarz to $\|B E_c\|_2/c$ and
$\|B E_c\|_2$ over heights and links, then
use both lines of (2) and the lower bound
on $q_N$. In particular
$$
   \mathbb E_0 \|B E_{[0,u]}\|_2^2\le C_{s,d}u^2/q_N,\qquad
   \sum_{\substack{0<c\le1\\\mathrm{heights}}}\|G_c\|_1
                                     \le C_{s,d,\eta}a^{1-\eta}.    \tag{4}
$$
For the first insert $1\le u^2/c^2$ on the
positive heights and use the vacuum weight.
There is no assertion about the projected row
at an unweighted singular field.

These estimates allow contractions by arbitrary
matrices of operator norm one or less, chosen
**at each height after every link and auxiliary draw**.
In particular they include all bounded gauge
spectators, phases and measurable coarsenings
of the partition. They hold simultaneously for
any levels $l\le s$ on either end. Indeed substitute
$B_{l,s}B_s$ in (1), using $\|B_{l,s}\|\le1$.
For the full vertical stack use the factor
$(1-\rho^2)^{-1}$ from variation §3. The additional
finitely many field units $a_l^{-3/2}$ are fixed
at these levels. The bound of the first line of
(3) also applies to an arbitrary link-dependent
endpoint bounded by $u$.

Consequently, for $0<\epsilon<1$, outside the
physical interval $a^\epsilon<c/a<a^{-\epsilon}$
the absolute integral is at most
$$
                         C_{s,d,\epsilon}a^{\epsilon/2}.           \tag{5}
$$
Use $\eta=\epsilon/2$ in the two outside estimates.
For the **unweighted** interior sum of $A_c$ or
$A_c+G_c$, keeping $A_c$ at every interior height,
the limit on fixed output histories equals the full
coefficient in [family §2](overlap_mixed_family_dec25.md).
Indeed (5) removes the two tails and the second
estimate of (4) removes even an arbitrary subset
of contacts. This convergence is in variation
on the observed gauge variables. Only the bounds
(3)–(5) are asserted for arbitrary phases or
selections dropping some $A_c$.

In the fitted charged units the first line of
(3) gives $C_{s,d}\delta$ at $u=q_N\delta$.
For a fixed $M$ it also gives a uniform
variation bound on the whole interval $0<c/q_N\le M$.
The physical estimate at $u=a\delta$ is
$C_{s,d}\delta\,a/q_N$. No uniform upper bound
on $a/q_N$ was used. In particular (5) does not
bound a fixed physical annulus independently of $N$.

## 3. One end in the unmodified elementary family

For an elementary row $a^{1/2} f$ of
[paths (3)](overlap_spectrum_paths_dec25.md),
blob **91293c030551f52a8dd0dda1db1b60f580dabc15**,
or [local (4)–(5)](overlap_spectrum_local_dec25.md),
blob **af006d4f00404d74786b2e850dc0c08e95e4c1a1**,
at fixed period the estimates there imply
$\mathbb E_0\|fD^{-1}\|^2\le C_d a^{-1/7}$,
using the given unit profile bounds. For the
raw pair, by orthogonality and Cauchy–Schwarz,
$$
 \begin{aligned}
 &\mathbb E_0 \sum_{\substack{c>0\\\mathrm{heights}}}
        \|\sqrt a\, f E_c D^{-1} C^{-1}B^T\|_2\\
 &\qquad\le \sqrt a\,(\mathbb E_0\|fD^{-1}\|^2)^{1/2}
                    (\mathbb E_0\|B\|_2^2)^{1/2}
       \le C_{s,d} a^{9/10}.                                       \tag{6}
 \end{aligned}
$$
Take $\eta=1/35$ in (2), since
$1-1/14-1/70=32/35>9/10$.
The centered part and the contact separately
satisfy the same inequality. For measured
coordinates at fixed positive widths, expand
the Borel rows as in family (4), taking suprema
after the absolute sum in (6). Each coordinate
has the deterministic test bound there, so
dependence on the jointly observed graph and
history costs no microscopic dimension.
The noise has no contraction to an auxiliary
row. The equation mixed contact remains the
original full contact of [raw (1)](overlap_mixed_raw_dec25.md),
blob **1472d13a89cda7dab7835c9006bd6b5e504d0ebb**.
No spectral partition of a subtracted equation
contact has been imposed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
