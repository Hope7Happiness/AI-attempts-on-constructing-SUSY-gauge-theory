# Transmission through a weakly curved end interval

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.
Use the [frequency conventions](overlap_frequency_gauge_dec20.md)
and [thermal bounds](overlap_frequency_pressure_dec20.md) at
**27f9e88f2236f5fc7bf08937c7319d79e1fe7f54**.

Let $A=N^3$, $\beta\le N$ above an absolute positive threshold and set
$$
           \tau=\beta^{-1/15},\qquad d=\lceil\tau^{-2}\rceil .
$$
Take an admitted interval $I$ of $d$ time slices with finite
slice costs. Keep $0\le m\le1$, and assume for some fixed $L$
$$
       \sum_{\substack{f\\\mathrm{internal\ faces\ of}\ I}}
                                  E_f\le L A d/\beta .              \tag{1}
$$
In the common boundary space of the [Wilson row](overlap_cut_observation_dec19.md)
let $P_{\rm left},P_{\rm right}$ select the first and last
end respectively on **both** spectral components. Then
$$
 \boxed{\begin{aligned}
     P_{\rm left} W_{I,m}P_{\rm right}&=B+E,\qquad
       \|B\|\le C e^{-c/\tau},\qquad
             \operatorname{rank} E\le C_L A\tau,\\
  \#\{\sigma(b_{I,m})<c_0\tau\}&\le C_L A\tau .
 \end{aligned}}                                                       \tag{2}
$$
The same holds with left and right exchanged. The first estimate
is a decomposition by rank, with no bound needed on the inverse
of the discarded part.

## 1. A spatial box gauge in Hilbert–Schmidt norm

Use $s=\lceil\tau^{-5}\rceil\ge d$. Partition each spatial
circle into consecutive intervals of length at most $s$,
at most $\lceil N/s\rceil$ intervals, and do not cut the
time interval. On each product box take transport from one
root in coordinate order $1,2,3,4$ as the gauge change, so
a bond is measured by the loop of the two root paths and
that bond. We claim one can arrange
$$
   \sum_{\substack{e\\\mathrm{internal\ bonds\ of}\ I}}
              \|1-U_e\|^2\le C\left[s^2
       \sum_{\substack{f\\\mathrm{internal\ faces\ of}\ I}}
                                   E_f+Ad/s\right]
                                  \le C_L A d\tau^5 .               \tag{3}
$$
For a bond at $x$ along $i$ inside its box, commute its step
back through the later coordinate runs $j>i$ of the root path.
The remaining $i$ runs agree after cancellation. Each exchange
costs the chord $\sqrt{2E_f}$, including for inverse steps by
unitary invariance. Cauchy–Schwarz costs at most $3s$ times
the sum of squared chords. Average roots uniformly in the box.
For a fixed face of axes $i,j$ with $j>i$, starting coordinates
other than $x_j$ through axis $j$ are fixed by that face,
and $x_j$ has at most $s$ choices. The later coordinates of
$x$ are free, but the root coordinates there have to equal
the corresponding face coordinates. The number of choices
cancels their probability factor. Thus the expected multiplicity
is at most $s$. A root attaining the resulting upper bound
exists. The bonds across spatial box boundaries cost at most
four each with at most $C Ad/s$ such bonds. This proves (3)
using $\beta=\tau^{-15}$. During this step the two end frames
may change. Ranks and operator norms in (2) are invariant since
gauge transformations rotate each end separately.

Write $H_{II}$ for the doubled Hermitian Wilson matrix, and
put a subscript $\mathrm f$ on its identity-link reference.
In the gauge of (3), the stencil and the adjoint chord bound
give
$$
        \|H_{II}-H_{II,\mathrm f}\|_{\rm HS}^2\le C_L A d\tau^5.
$$
Both reflected copies use the same frames at each pair of
sites, so new crossings remain identity. The full Wilson
gap gives, also for any two admitted intervals in the same
frames,
$$
 \|b_{I,m}-b_{I',m}\|_{\rm HS}
      +\|T_{I,m}-T_{I',m}\|_{\rm HS}
             \le C\|H_{II}-H_{I'I'}\|_{\rm HS}.                    \tag{4}
$$
Indeed at spectral parameter $t$ the resolvent difference
is bounded in Hilbert–Schmidt norm by the right-hand norm
times $(1/2+t^2)^{-1}$. Integrate this for the sign and
integrate its square for the row. Only fixed compressions
and the two scalar mass factors occur. This also applies
to the free reference, for which no slice cost is needed.

## 2. Exponential conjugation in time

Use $j=0,\ldots,d-1$ inward from the left end, in the same
order on the mirror. Let $S$ multiply by $e^{-\alpha j}$
on each copy, with $0<\alpha\le c_1$. Conjugation changes
the two temporal shifts in $H_{II}$ by norm at most
$2(e^\alpha-1)$ in total. The crossings have equal weights
at their ends. For $c_1$ small the conjugated resolvent at
$\mathrm i t$ has norm at most $2(1/2+t^2)^{-1/2}$ by a
Neumann series. Integrating the difference of the resolvents
as in (4), this time in operator norm, gives
$$
       \|S b_{I,m} S^{-1}-b_{I,m}\|\le C\alpha .
$$
For the two end rows, the resolvent formulas with both signs
of $\alpha$ give
$$
  \|P_{\rm left}T_{I,m}^\dagger S^{-1}\|\le C,\qquad
  \|S T_{I,m} P_{\rm right}\|\le C e^{-\alpha(d-1)}.                 \tag{5}
$$
For the first use the column formula with resolvent at $-t$,
where the output weight at the left is one. For the second
the right input has weight $e^{-\alpha(d-1)}$. Take the
square integral in the spectral variable in both cases.

For the free doubled operator, [free anchor §1](free_anchor.md)
gives $\sigma(D_{\mathrm f})\ge c |p|$ for spatial momentum
$p\in[-\pi,\pi]^3$ at every thermal frequency. In fact for
negative Wilson scalar the squared lower bound includes
$\frac12\sum_{i\ {\rm spatial\ axes}}(1-\cos p_i)$,
and otherwise the squared lower bound is $1/2$.
The circle inequality and the two singular lists of the
reflected double give the lower bound $c\tau$ for
$b_{I,m,\mathrm f}$ on the modes $|p|\ge\tau$.
The omitted dimension is at most
$C d(1+N\tau)^3\le C A d\tau^3\le C A\tau$.

Discard also the right singular space of
$b_{I,m}-b_{I,m,\mathrm f}$ above $c\tau/4$.
By (3)–(4) its dimension is at most
$C_L A d\tau^5/\tau^2\le C_L A\tau$.
On the intersection of the two surviving spaces every unit
vector has image of norm at least $c\tau/2$ under both
$b_{I,m}$ and $S b_{I,m} S^{-1}$, choosing
$\alpha=c_2\tau$ sufficiently small. This proves the count
in (2) and its conjugated version by min–max. In particular
the free comparison precedes conjugation of the error.

Split $(S b_{I,m} S^{-1})^{-1}$ into a part of norm at most
$C/\tau$ and a remainder of rank at most $C_L A\tau$. Insert
between the two maps of (5). The product is the stated
transmission. Its bounded part has norm at most
$C\tau^{-1}e^{-c_2\tau(d-1)}\le C'e^{-c'/\tau}$, proving (2).

## 3. Comparison in fixed end frames

For two intervals satisfying (1), in any specified frames,
$$
 \boxed{\displaystyle
 \|W_{I,m}-W_{I',m}\|_1\le C_L A\tau+
       C\sqrt A\,\tau^{-2}\|H_{II}-H_{I'I'}\|_{\rm HS}.}            \tag{6}
$$
Suppress $m$ temporarily and use primes for the second input.
Expand the difference as
$$
 (T^\dagger-T'^\dagger)b^{-1}T+
 T'^\dagger b'^{-1}(b'-b)b^{-1}T+
 T'^\dagger b'^{-1}(T-T').
$$
In each position replace the inverses by their parts of norm
at most $1/(c_0\tau)$. The sum of the discarded ranks is
bounded by $C_L A\tau$ by (2). Use (4),
$\|T\|+\|T'\|\le2$ and the Hilbert–Schmidt bounds
$C\sqrt A$ in [trim §3](overlap_frequency_trim_dec20.md) on
the retained products. The full difference has norm at most
two, so rank interlacing adds at most twice the discarded
rank to the trace norm, proving (6).

The [exact checks](check_overlap_frequency_transmission_dec20.py)
include nonabelian root paths, averaged multiplicities,
conjugation order, the two ranks and the powers in (2)–(6).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
