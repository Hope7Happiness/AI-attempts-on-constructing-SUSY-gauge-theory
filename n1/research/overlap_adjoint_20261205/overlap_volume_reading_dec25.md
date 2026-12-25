# A chessboard bound on the actual current and pair coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [offsets (1)–(3)](overlap_volume_offsets_dec25.md)
at **b76eb1d55f742ad95190998002c274370bdb6632**,
[tiles (1)](overlap_volume_tiles_dec25.md)
and [the current reflection](overlap_gram_current_dec25.md).
Keep the initial thermal signs, all orientations, the
coincident-argument prescriptions and the order of
labels. We use the masked observation $F_t$ of
[birth §3](overlap_division_birth_dec25.md) at
$j\le l<t<N$. The common and comparison onsets
of [dense (7)](overlap_volume_dense_dec25.md)
are understood.

## 1. A coefficient on a given grid

Let $k$ distinct labels of the prescribed profiles
and orientations be distributed on the offset tiles
of side $b a_j$. Use margin $B a_l$ as in offsets §2.
Let $I$ be the set of occupied tiles and $k_v$ the
number in tile $v\in I$. Each such tile carries
the ordered coefficient on all its labels. The
total number of tiles is $M=(n_j/b)^4$ with
$M_\mu=n_j/b$ in direction $\mu$. Use $m=L^{l-j}$
as in offsets and the projection counts $m_4$,
$m_{41}$ and $m_{412}$ from tiles §1. Define the
weights of the marked tiles by
$$
       c_v=(8m^4 k_v/r)^{k_v},\qquad
       P=C V_j+w_0 V_0 ,
$$
where $r$ is the fixed radius of offsets. Choose
$C$ large enough for offsets (2) and $P\ge D$.
Then the physical coefficient satisfies
$$
 \boxed{\begin{aligned}
 |[F_t]_{\{1,\ldots,k\}}|
  \le 2\left(\prod_{v\in I} c_v\right)
   \exp\left\{\frac{|I|}{M}(P-D)
         +\frac{m_4}{M_4}D_0
         +\frac{m_{41}}{M_4 M_1}D_1
         +\frac{m_{412}}{M_4 M_1 M_2}D_2\right\}.
 \end{aligned}}                                                     \tag{1}
$$
In particular the bulk part here uses $V_j$,
even though each local insertion is at $t$ and
its numerical coefficients include all physical
resolutions down to zero.

To prove it, take the same physical observation
as a word on the comparison ket. By [marks §2](overlap_volume_marks_dec25.md)
the coefficient factors as the product of the
tile coefficients up to the ordering phase.
Indeed the exponential before any marked
integration splits over tiles. The true
two-profile and scalar contact terms between
different tiles vanish. This assertion concerns
an inserted word, without an independence claim
on integration. Each coefficient is a singlet
of definite parity. A change to field order
has modulus-one phase. A reflection across
a tile boundary is on the grid at $l$, so
all these link planes are on the finer
grid at $t$. The clovers, the tests and
the other dependencies obey the buffer.
After reflection the order, orientation and
phase are those of marks §2. Polynomials of
different degrees within one parity therefore
use the same Schwarz inequality.

Normalize by the $c_v$. Use the stopped
reflections of tiles §§2–3, making fresh
labels for each copy. At any array that
results, assign $q_i=1/k_v$ in a copy
from $v$. The absolute ordered coefficient
of its entire product divided by all copied
$c_v$ is bounded by the coefficient sum in
offsets (2), since its weight is precisely
the reciprocal of that divisor. This applies
under repeated reflections, including inverse
changes and the common spin signs of all
earlier reflected slots. In particular the
logarithms in the iteration are bounded above
by $P$ on every character. When the surviving
array is fully occupied, at the last character
the upper bound is $P-D$. Its probability is
$|I|/M$. The empty array contributes zero to
the logarithm. Each switch has its original
cost times its probability in tiles §3.
This proves the bound inside (1), without
the factor two, on the comparison integral.

For the initial physical coefficient use
[return (4)](overlap_volume_return_dec25.md)
at $t$ with $c_{0,t}=1$. The operator bound
of offsets (2), with the very same weights
on the initial labels, gives an additional
cost of at most
$$
           2^{-(N-t)}e^{C' A_t}\prod_{v\in I}c_v .
$$
The exponent in (1) is nonnegative, so the
onset gives (1). No estimate on a microscopic
birth inside the reflected arrays is required.

## 2. A whole compact list

Fix a physical box $\mathcal B$. For all
sufficiently large selected periods use $j=l=0$,
$m=1$ and a fixed power of three $b$ large
enough to enclose $\mathcal B$ with the
required margins and one extra spacing on
each face. This choice divides $n_0 d$ with
even quotient eventually. One can translate
the grid to contain every profile in one tile.
In terms of the three nonnegative costs set
$$
          H=\max\left(1,
              \frac{D_0}{n_0d},
              \frac{\sqrt{D_1}}{n_0d},
              \frac{\sqrt[3]{D_2}}{n_0d}\right).                   \tag{2}
$$
Use $m_4=m_{41}=m_{412}=|I|=1$ in (1).
The exponent is at most
$C_{\mathcal B}(1+w_0)+bH+b^2 H^2+b^3 H^3$.
For an arbitrary list and any subset of
$k\ge1$ labels this gives
$$
               |[F_t]_I|\le 2(8k/r)^k e^{C_{\mathcal B} H^3},       \tag{3}
$$
where here $I$ denotes the **label** subset
and $w_0$ is absorbed in the constant.
For nonnegative weights $q_i$ of sum at
most one on the list,
$$
   \sum_{\substack{|I|=k\\\mathrm{label\ sets}}}
                          \prod_{i\in I} q_i\le 1/k!,
         \qquad k^k/k!\le e^k .
$$
The first inequality follows by retaining distinct
labels in the $k$th power of the weight sum. For
the second use $e^k\ge k^k/k!$. Thus, at radii
$\eta q_i$ with any fixed $\eta\le r/(16e)$,
the sum of all absolute coefficients of $F_t$
is bounded by $1+2e^{C_{\mathcal B}H^3}$. On half
radii the degree tail starting at $k$ gains
$2^{-k}$. The finitely many smaller periods can
use their own fixed estimate of [scalar (7)](overlap_division_scalar_dec24.md)
and the comparison with the microscopic insertion.

Choose $t=t(N)=\lfloor(\log_L\log x_N)/8\rfloor$,
and use the onsets and the common sequence of
[matching (12)–(13)](overlap_division_matching_dec25.md),
blob **061511da4e56bdaf8803377ff2c4d9539ff4e5ce**.
The difference of $F_t$ and the renormalized
microscopic $F_N$ in this norm is bounded by
$C_{\mathcal B} r L^{-(t-1)/40}$ after the
additional delay there. We take $\eta$ also
within its admitted radii. The same bound
on the sum, with a larger constant, follows
for $F_N$ at that fixed radius. All cutoffs
use the same thermal parameters in (2) as
in return §1, with the tilded parameters
for the switch costs. The analytic estimate
is uniform in the volume **if** $H$ is
bounded along the selected sequence.

By [continuation (4)–(5)](overlap_division_continuation_dec25.md),
blob **bd2785fc5830c219a381d9bb9764159d89393331**,
the last estimate applies also to the full
joint continuation norm there with its fixed
elementary budgets, common measured graph
and actual blocking noise. The coefficient
bounds on $F_N$ use precisely the physical
test space in that statement. The measured
comparison gives its original summable
errors, with no replication of them.
This is a sufficient condition on the three
vacua. Haar (1) so far implies only
$H\le C d^3$ at the fixed starting data.
For a fixed list, (1) gives a stronger
unconditional conclusion by varying the
resolution.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
