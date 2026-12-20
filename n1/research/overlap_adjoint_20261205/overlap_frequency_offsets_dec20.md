# Uniform translated estimates for all interior lengths

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use the conventions and restrictions of
[frequency gauge §1](overlap_frequency_gauge_dec20.md) at
**c437783314675b59badea3bce24e2f41d871c3fd**. Write $V=nA$.
Let $\mathbb E_{n,m}$ use the original normalized probability
with one Majorana weight $p_m$ and the shifted gauge factors.
Keep any even time period $n\ge4$, cubic spatial side $N$,
$A=N^3$ and $\log(2+\beta)\le N$.

For any prescribed interval $X$ of $2\le k\le n/2$ time slices
we prove
$$
 \boxed{\begin{aligned}
 \mathbb E_{n,m}\log(1/p_m)&\le C V,\qquad
 \mathbb E_{n,m}\,a_X\le C A,\\
 \mathbb E_{n,m}\|W_{X,m}\|_1&\le C A,\qquad
 \mathbb E_{n,m} S_X\le C k[1+\log N+\log(2+\beta)] ,
 \end{aligned}}                                                     \tag{1}
$$
where $S_X$ sums the positive parts of the logarithms of the
inverse least spatial adjoint Laplacian eigenvalues, one per
slice as in [link (3)](overlap_cut_observation_dec19.md).
The interval can also be read in reflection. The temporal
seam can always be moved by site signs for these estimates.

## 1. The normalization at short temporal periods

Let $d\widehat\mu_\beta$ denote the shifted gauge law without
a fermion factor. By [thermal masks §1](overlap_thermal_masks_dec20.md),
including its unrestricted lower bound,
$$
 \log\widehat Z_{n,m}\ge -CV-\tfrac32(3V+1)\log(1+\beta).
$$
Indeed the thermal free anchor and the tree-ball interpolation
there allow every stated period. We show
$$
 \int \exp\left(\tfrac12\beta
                         \sum_{f\ {\rm faces}} E_f\right)
                  d\widehat\mu_\beta
      \le e^{C V}(1+\beta)^{-\frac32(3V-2N^2-1)}.                   \tag{2}
$$
The tilted factors cost at most $e^{-\beta E_f/2}$.
Make all temporal links except the closing array identity by
propagating site gauge changes from the initial slice. At fixed
removed links this is a Haar translation on the spatial links
and on the closing array, whose original variables are independent.
On the closing array first integrate the spanning tree as in
[frequency gauge (2)](overlap_frequency_gauge_dec20.md), giving
$A-1$ factors $C(1+\beta)^{-3/2}$. Keep the spatial faces
at time zero and every temporal face away from the closing cut.
From the last slice to slice one integrate the spatial links.
Each occurs in exactly one remaining temporal face, giving
$3(n-1)A$ more factors. At time zero keep just the spatial
faces in planes $12,13$ with first coordinate $0$ through
$N-2$. At fixed direction-1 links integrate directions 2 and 3
from first coordinate $N-1$ to 1. The terminal link of each
line then occurs once up to Haar isometries. This gives
$2(A-N^2)$ more factors and proves (2).

Since $(2N^2+2)\log(1+\beta)\le C A$,
the ratio of (2) to $\widehat Z_{n,m}$ is at most $e^{C V}$.
Under $\mathbb E_{n,m}$ the exponential moment of
$\log(1/p_m)+\frac12\beta\sum_{f\ {\rm faces}} E_f$
is bounded by this ratio. Define the random variable arbitrarily
on vacuum zeros for this probability. Jensen bounds both
nonnegative expectations by $C V$. Time translation gives
the stated bound on $a_X$. For $S_X$ use the Haar bound of
link §4,
$$
 \log\int e^{c A S_{\rm full}}\,dU
                         \le C V(1+\log N)
$$
with $S_{\rm full}$ the sum over all $n$ slices, by independence
under product Haar. The estimate for one slice uses only its
spatial torus. Constants can include the finitely many smaller
spatial sides by taking disjoint tests at at least one site
and increasing the starting threshold. The shifted density
including $p_m$ is at most one. Divide by the displayed vacuum
lower bound, apply Jensen, then take the fraction $k/n$ by
translation. This proves the last part of (1).

## 2. The trace at one prescribed length

We give the extension of [surface trace (3)–(5)](overlap_surface_trace_dec20.md)
that removes divisibility. At fixed admitted links and $m>0$,
with $X(y,k)$ the $k$-slice interval starting at $y$ modulo $n$,
$$
   \sum_{\substack{0\le y<n\\\mathrm{starts}}}
           \|W_{X(y,k),m}\|_1\le C[V+\log(1/p_m)].                  \tag{3}
$$
In the notation there $B_I$ has the actual principal real
compression of $2\Gamma D_m$ and the imaginary part
$\mathrm i(1-m)F_I$. Set
$u_I=\|T_{I,m}^\dagger B_I^{-1}T_{I,m}\|_{\rm HS}^2$.
For every partition into consecutive lengths at least two,
the second comparison of surface trace gives
$$
          -\sum_{Y\ {\rm intervals}}\log|\det B_Y|
                              \le C V+2\log(1/p_m).
$$
Partition with as many length-$k$ intervals as possible,
retaining a single remainder if nonzero. If its length is
one absorb it into one previous interval of length $k$.
At least $n/(4k)$ length-$k$ intervals remain, since
$\lfloor n/k\rfloor\ge2$. Each remaining determinant has
logarithm at most its dimension times $\log 3$. Thus the sum
of $-\log|\det B_Y|$ over just the length-$k$ intervals
is still bounded above by $C V+2\log(1/p_m)$. Sum over all $n$
translations of this partition and divide by the number of its
length-$k$ intervals. Each start is now counted once. This gives
$$
       -\sum_{\substack{0\le y<n\\\mathrm{starts}}}
              \log|\det B_{X(y,k)}|
                 \le C k[V+\log(1/p_m)] .
$$
The bound is for the sum, with its original signs.

Apply the nested estimate of surface trace §3 at every center,
on the $2d_0$ residue lists of lengths in $[k/5,4k/5]$
and with last interval of length $k$. Its dimension cost is
at most $C A k$ per center. Summing the last displayed bound
gives, for $k$ above a fixed constant,
$$
 \sum_{\substack{0\le y<n\\\mathrm{starts}}}
 \sum_{\substack{k/5\le j\le4k/5\\\mathrm{integer\ lengths}}}
                  u_{X(y,j)}\le C k[V+\log(1/p_m)].
$$
Here recentering at fixed length is a cyclic permutation.
For $0<h<1$ take $d=\lceil C_1(1+\log(1/h))\rceil$ as there.
When $d\le k/20$, sum the trimmed count estimate over all
starts $y$ and average the split position $j$ over integers
in $[k/3,2k/3]$. The two inner lengths $j-d,k-j-d$ each
use every length at most once as $j$ varies, and the starts
for each fixed length run through the whole circle. Thus
$$
 \sum_{\substack{0\le y<n\\\mathrm{starts}}}
         \#\{\sigma(W_{X(y,k),m})>h\}
     \le C[V(1+\log(1/h))+\log(1/p_m)] .
$$
The bound $12nAk$ suffices for $d>k/20$ or bounded $k$.
Integration from zero to one proves (3), since the responses
are contractions. At mass zero pass to the limit at
$p_0>0$ and finite slice costs by continuity. These are
full-measure restrictions for this expectation. Reversal
preserves the trace by surface trace §1. Translation in the
thermal law, with the seam moved by site signs, and the first
part of (1) give the remaining trace estimate.

The [exact checks](check_overlap_frequency_offsets_dec20.py)
verify the counts of independent Haar variables, the
nondividing partitions, all translated multiplicities,
and the two inner lengths.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
