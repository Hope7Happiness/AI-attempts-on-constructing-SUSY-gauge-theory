# Mixed minors on separated regions with the entire required kernel

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [positive (1)–(3)](overlap_window_positive_dec25.md)
at **2074f2d80055fa7c8bf8ed3d48bda5d7527debba**
and [words §2](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
The fixed period, retained level $s$, original
$\mathcal Z$ and coefficient $q_N$ are unchanged.
The integer $m$ counts paired lines.

## 1. The complete coefficient

At fixed microscopic links take $m$ rows with
their partners of chirality $\sigma$, stacked in
$F$ in that order, then $m$ rows with partners
of chirality $-\sigma$ stacked in $E$. Include
the sign of each line in the centered coefficient
$P(F,E)$. No linear independence is assumed.
Let $r_\sigma,r_{-\sigma}$ be the two complex
kernel dimensions. By [exterior (1)](overlap_spectrum_exterior_dec25.md),
blob **fb94676393851a3b4e089dc5dd2e883c0c5c85b0**,
the result is zero unless
$$
                     r_\sigma=r_{-\sigma}=2k,\quad 0\le k\le m.
$$
In this case take paired orthonormal column frames
$U,V$ of the two kernels in that order. Extend
$D^{-1}-1$ on the orthogonal complement by zero
on $\ker D$, multiply on the right by $C^{-1}$
and take the $\sigma,-\sigma$ block $R$. In particular
$U^\dagger R=0$ and $R\overline V=0$ since
$C^{-1}\overline V$ lies in the paired kernel.
Denote by $p'$ the
product of $c^2$ over the positive mixed blocks,
counting quaternionic blocks with their multiplicities.
Matching lines give one. Then
$$
 \boxed{\displaystyle
 P(F,E)=p'\det_{\mathbb C}
    \begin{pmatrix}
           F R E^T & F U\\
           (E V)^T & 0
    \end{pmatrix}.}                                                 \tag{1}
$$
The expression with the empty border has $p'=p_0$.
The border is compulsory when $p_0=0$.

Indeed choose the $2k$ slots of each list used by
the two kernel tops. Move them to the end within
each list, with their relative orders preserved.
Their two determinants are the corresponding
minors of $FU$ and $EV$. Their product sign
from the kernel lines is $(-1)^k$. Moving one
entire top past the remaining opposite slots
costs no further sign. The Pfaffian on the
remaining $2(m-k)$ slots per side has sign
$(-1)^{m-k}$ on the cross determinant.
The complete-line signs give $(-1)^m$. The
product of all three signs is one. In the
bordered determinant expand on the last $2k$
columns and then the last $2k$ rows. The
slot permutations are precisely the two just
specified. Swapping the two groups of $2k$
columns on the selected block contributes
$(-1)^{(2k)^2}=1$. This proves (1) including
the case $k=m$. All blocks are quaternionic
matrices in paired coordinates. Transpose also
preserves this property since the two standard
skew forms are real and square to minus the
identity. Thus the determinant is nonnegative
and paired changes of kernel frames preserve it.

## 2. Summing all the lines of each region

Let $W_i$ be the diagonal operator on the second
chirality with multiplier $w_i(x)$ at each
physical site $x$ and its entire fiber. Use
real nonnegative $w_i$ for estimates. On the
actual matrix of §1 define
$$
           G=\begin{pmatrix} F R & F U\\ V^T & 0\end{pmatrix}.
$$
For a positive quaternionic Hermitian matrix
$\det_{\rm M}$ denotes the Moore determinant,
the product of its eigenvalues counted once
per pair. Its polynomial extension here is the
Pfaffian after multiplication on the right
by the sum of standard paired $J$ blocks, in
paired order. The Pfaffian gives that product
by paired unitary diagonalization. With $E$
consisting of the ordered coordinate lines
$e_1,\ldots,e_m$ of the fine chirality $-\sigma$,
$$
 \begin{aligned}
 &\sum_{\substack{e_1,\ldots,e_m\\\mathrm{ordered\ fine\ lines}}}
       P(F,E)\prod_{i=1}^m w_i(x_{e_i})\\
 &\quad=p'[t_1\cdots t_m]\det_{\rm M}
  \left(G
    \begin{pmatrix}
     \displaystyle\sum_{\substack{1\le i\le m\\\mathrm{profiles}}}
                     t_i W_i&0\\
                     0&1_{2k}
    \end{pmatrix}G^\dagger\right).                                 \tag{2}
 \end{aligned}
$$
The variables $t_i$ commute. To check (2)
expand the Pfaffian of the sum of wedges of
the paired columns of $G$, weighted by the
common scalar on each column pair, using
$G^\dagger J=J G^T$ with the respective
form sizes. The power divided by its factorial
selects each subset of $m+k$ pairs once. This
is the Gram expansion of
[occupation (1)](chiral_occupation_source_integral.md),
blob **dee919763e5ed617ab148b797c2ae71b0ec7711c**.
A term of degree $m$ in the profile variables
uses all $k$ border pairs. Its remaining $m$
pairs have the determinant of (1). Selecting
each variable once assigns the labels bijectively
to those pairs, with no extra factorial.
Repeated coordinate lines in the ordered sum
give zero. When $k=0$ this is a mixed coefficient
of the Gram matrix of $F R$ restricted to the
fine profiles. When $k>0$ the unbordered Gram
formula would lose the entire saturation term.

## 3. Uniform integrated estimate

Take $F$ from $m$ complete retained lines of
the actual $B_s$, with repetitions allowed.
Let $S_i$ be closed physical subsets of the
torus with pairwise distances at least $\Delta>0$.
For $0\le Y=Y(A)$, the following bound holds
on **all** ranks, including the restriction of
the left side to any measurable history event:
$$
 \boxed{\displaystyle
  \frac{q_N^m}{\mathcal Z}\int Y
       \sum_{\substack{e_1,\ldots,e_m\\
                    \mathrm{fine\ lines},\ x_{e_i}\in S_i}}
                        P(F,E)\,d\mu
       \le C_{s,d,m}(1+\Delta^{-4})^m
                                   \int Y\,d\lambda .}             \tag{3}
$$
Use smooth profiles between zero and one equal
to one on $S_i$. For instance convolve the
indicators of their $\Delta/4$ enlargements
with a nonnegative probability kernel supported
in a ball of radius $\Delta/8$, reducing $\Delta$
to at most $d/4$ for this choice. The derivatives
through order four cost $C_d(1+\Delta^{-4})$
by rescaling. The supports are disjoint.

By positivity the sum is bounded by the
profile sum in (2). Evaluate that sum by
$d\mu$ integration of the $m$ distinct
physical charged marks in [density §1](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
Each mark uses its own bounded reference
vector of positive §1 and gives one $q_N$.
All preimages of degree two vanish by
[collision (6)–(7)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
since they use two profiles at one original
position. All scalar subtractions vanish by
charge in degree one and disjoint support
in higher degrees, by
[scalar (3)](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**.
The slots of $F$ are read from the open
output, with all incident contacts centered.
They are not additional marked profiles and
have no support restriction. Density (1)–(2)
and the later likelihood bound of positive §1
give (3), paying each profile cost once.

One can replace the retained first rows by
arbitrary linear combinations of the retained
slots of the same chirality with coefficient
norms at most one, even depending on all links.
For each fixed $E$, (1) has a nonnegative
Hermitian quadratic dependence on any one first
row with its paired partner. Bound it by the
trace in the retained basis, and repeat on
each of the other rows. This costs at most
$(6V_s)^m$ times the uniform bound (3).
The second coordinate first gives the same
complete line. Arbitrary coarser levels of the
same history use the contraction of sharp §2.
Equivalently a norm bound varying only on $A$
can be paid inside $Y$ with the squared product
of the row costs. Estimate (3) controls mixed
determinants on separated regions. It is not
a bound on powers of the unbordered trace or
on unrestricted intersecting supports.

Finite replay from this directory on the above input
with [the earlier word library](check_overlap_occupied_words_dec24.py),
blob **8ba8f1d3e7b93960e147d2a84dfd42fb059f96a6**:

    python3 -I -B -W error check_overlap_window_border_dec25.py

The [checker](check_overlap_window_border_dec25.py)
acted on twelve exterior slots at both chiral
orientations, including unequal positive heights,
degeneracies and repeated lines. Of 864 comparisons
of (1), 384 were nonzero, 264 nonzero at zero
vacuum and 120 nonzero using only kernel slots.
There were 160 independent coefficient comparisons
with (2), 128 repeated fine lines and 480 forced
zeros. The arithmetic modulo 1009 tests finite
polynomial identities, without testing analytic
estimates or positivity.

The bordered form and the coefficient check
were also supplied independently in the technical
review by OpenAI Codex GPT-6 /root/heat_audit.
Signed by OpenAI Codex GPT-6 /root under Li Botao.
