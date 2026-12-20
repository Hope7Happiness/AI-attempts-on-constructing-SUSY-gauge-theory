# Squared differences at the two physical cuts

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **87320ba54574b4c4839029e4572e9a985be551aa**.

Use [singular bands (1)–(7)](overlap_terminal_bands_dec20.md)
at **f4c187c5f0b53e98f926975ac0f354e361addddb**.
Take the original thermal law of [frequency gauge §1](overlap_frequency_gauge_dec20.md)
on the even $N^4$ torus. Keep the positive single adjoint
Majorana power, the periodic spatial and antiperiodic time spin,
$A=N^3$, $0\le m\le1$, $\beta\le N$ above an absolute
threshold, $\tau=\beta^{-1/8}$ and $d=\lceil\tau^{-5}\rceil$.
Then $N/2\ge2d+2$ after increasing the threshold.

Use the exact positive integration of the crossing gauge
factors in [mixture (2)–(3)](overlap_frequency_mixture_dec20.md)
at **0d2c5b89adaf78a1555d00d82bd4487c86ea3dd4**.
Let $\xi$ contain the common group and Gaussian variables
there. On each of the two halves $X,Y$ of length $N/2$
use the same orientation after reflection, with identity
crossings and fixed outer frames. On the spectral boundary
space let $\Lambda$ here multiply the half-integer frequency
$v$ by $(1+|v|)^{3/4}$. Write $P_X(\theta)$ for the
matrix symbol of [crossing (2)](overlap_crossing_weight_dec20.md).

There are measurable restrictions on each half at fixed $\xi$,
identical on the two halves, retaining at least half of the
**full** mass-$m$ integral. Any two retained halves at the
same $\xi$ are admitted across the cuts and satisfy
$$
 \boxed{\begin{aligned}
   \|\Lambda W_{X,m}\|_1&\le C A,\\
   \|W_{X,m}-W_{Y,m}\|_{\rm HS}^2&\le C A\tau^3,\\
   \sup_\theta\|P_X(\theta)-P_Y(\theta)\|_{\rm HS}^2&\le C A\tau^8 .
 \end{aligned}}                                                       \tag{1}
$$
Here $W_{X,m}=T_{X,m}^\dagger b_{X,m}^{-1}T_{X,m}$ in
frequency gauge §1. The subscripts $1$ and $\rm HS$ denote
trace and Hilbert–Schmidt norms. The last line concerns
finite matrices at each angle. For $m=e^{-t}$ and
$t\ge C_1 N(1+\log N)$ the very same set satisfies (1)
also at mass zero, with
$$
                 0\le\log(p_{XX,m}/p_{XX,0})\le1 .                 \tag{2}
$$

## 1. Fourier weights on the full half

We use [offsets (1) and §1](overlap_frequency_offsets_dec20.md)
and [pressure §3](overlap_frequency_pressure_dec20.md) at
**1fc35a33be5f7e5fa747255df7fae65f76a94219**.
Write $\mathbb E_{N,m}$ for the original thermal expectation.
With $P_j$ the symmetric frequency cutoff at $j$, for every
integer $2\le l\le N$ we have
$$
   \mathbb E_{N,m}\|(1-P_{J_l})W_{X,m}\|_1\le C A/l,\qquad
        J_l=\lceil C_2 l(1+\log l)\rceil .                         \tag{3}
$$
Here is the sharper cutoff argument. For each end $I$ in
the depth-$l$ partition, including the one-piece case
$|X|\le2l+1$, [trim §2](overlap_frequency_trim_dec20.md)
at **54eb24a634723895a4a538b2627bd74d5a8ca714** removes
codimension at most $C l^2(1+A/l^6)\le C A/l$ since
$l\le N$. Before the relaxation to $l^4$ the imaginary
part there on the surviving subspace gives by min–max
$$
       b_{I,m}^{-1}=B_I+D_I,\qquad
       \|B_I\|\le e^{C_4 l(1+\log l)},\qquad
       \operatorname{rank}D_I\le C A/l .
$$
In the notation of trim (2)–(5), with $i_I$ the physical
inclusion of this piece, write
$$
 (1-P_j)R_I W_{I,m}=(1-P_j)T_{X,m}^\dagger i_I
                   B_I T_{I,m}
           +(1-P_j)T_{X,m}^\dagger i_I D_I T_{I,m}.
$$
The second rank is at most $C A/l$ and the first trace
norm is at most $C A e^{C_4 l(1+\log l)-c_4 j}$ by the two
Hilbert–Schmidt bounds in trim §3. The middle, if present,
contributes $C e^{-c l}\|W_{\rm middle,m}\|_1$.
Retain the part of the inverse join of norm at most
$e^{\epsilon l}$ with $0<\epsilon<c/2$, paying additional
rank $L(X,l)/(\epsilon l)$ for the log loss of trim §1.
By trim (3) and contraction of the full projected response,
rank interlacing gives the deterministic inequality
$$
 \begin{aligned}
 \|(1-P_j)W_{X,m}\|_1
 &\le C A/l+L(X,l)/(\epsilon l)\\
 &\quad+C e^{\epsilon l}
      (A e^{C_4l(1+\log l)-c_4j}
             +e^{-c l}\|W_{\rm middle,m}\|_1).
 \end{aligned}
$$
Omit the middle if absent. Choose $c_4 C_2\ge C_4+2\epsilon+1$
and set $j=J_l$. The last line is at most
$C e^{-\min(1,c/2)l}(A+\|W_{\rm middle,m}\|_1)$.
Taking expectations gives (3), since pressure §3 and
offsets give $\mathbb E_{N,m}[L(X,l)+\|W_{\rm middle,m}\|_1]\le C A$.
These estimates include zero by the same finite-period Fatou
argument as pressure §4, or by (3) of trim at finite slice
costs and passage to the limit in the nonnegative loss.

Let $S_X$ be the sum of the positive inverse Laplacian
logarithms in offsets (1). First fix a large constant $L_0$.
On $S_X\le L_0 N(1+\log N)$, [link (3)](overlap_cut_observation_dec19.md)
and the imaginary part for $m\le1/2$, or $\sigma_{\min}(b_{X,m})
\ge 2m$ for $m>1/2$, give
$$
             \|b_{X,m}^{-1}\|\le e^{C_{L_0}N(1+\log N)} .
$$
By the exponential Fourier bound of trim §3,
$\|\Lambda(1-P_j)T_{X,m}^\dagger\|_{\rm HS}
\le C\sqrt A e^{-c'j}$ and $\|T_{X,m}\|_{\rm HS}\le C\sqrt A$.
Thus the weighted trace tail after $J_N$ is at most $C A$
on this event for $C_2$ chosen after $L_0$. Below $J_2$
use offsets (1). For $l=2,4,8,\ldots<N$ apply (3) on the
shell up to $J_{\min(2l,N)}$. The expectation of
$\|\Lambda W_{X,m}\|_1$ times the event indicator is at most
$$
 C_{L_0} A\left(1+
    \sum_{\substack{l=2,4,8,\ldots\\\mathrm{dyadic\ depths}}}
                l^{-1/4}(1+\log l)^{3/4}\right)\le C_{L_0}' A .
$$
There is no assumed moment of the exponential of $S_X$.

## 2. The retained set

Require positive internal and auxiliary factors as in
mixture §2 and the preceding $S_X$ test. For the two end
intervals of length $d$ use $L_I$ of singular bands §3.
Let $e_j(I)$ be the sum of deficits $1-\operatorname{Tr}U_f/2$
of all temporal faces joining depths $j$ and $j+1$, counted
from the outer slice of that end. With sufficiently small
fixed $c>0$, require
$$
 \begin{aligned}
 S_X&\le L_0 N(1+\log N),\\
 \|\Lambda W_{X,m}\|_1+
     L(X,d)+\sum_{I\ {\rm pieces}}\|W_{I,m}\|_1
         +\beta\sum_{e\ {\rm outer\ spatial\ links}}\|U_e-y_e\|^2
                      &\le L A,\\
 L_I&\le L A \qquad(I\ {\rm either\ end}),\\
 \sum_{\substack{0\le j\le d-2\\\mathrm{depths}}}
                   e^{-csj}e_j(I)
                   &\le L A/(\beta s)
                       \qquad(I\ {\rm either\ end},\ s=\tau,1).
 \end{aligned}                                                       \tag{4}
$$
The pieces in the first line include the middle. The
$y_e$ are the common Gaussian coordinates. The same tests
apply on the reflected half.

By offsets and temporal translation, the expected sum of
deficits on each time layer is at most $C A/\beta$,
also for bases of temporal faces alone. Thus the last line
has the required expectation by geometric summation.
For the middle line, the dyadic lengths of the end sets in
singular bands §3 have sum at most $C\tau^{-2}$. It follows that
$$
        \mathbb E_{N,m} L_I
          \le A+C A\tau^{-3}\beta^{-1}(d+\tau^{-2})\le C A .
$$
These quantities are gauge invariant, as are the join and
Fourier costs. The expected Gaussian term is bounded by
$6A+(\beta/4)\mathbb E_{N,m}\sum_{e\ {\rm outer}}
\|U_e-V_e\|^2\le C A$ by mixture §2, where $V_e$ is on
the opposite half. Use offsets for $S_X$, §1 for the
restricted Fourier expectation and pressure §3 for the join.
Markov on both halves, first choosing $L_0$ and then $L$
large, proves retention of at least half of the joined mass.
At fixed $\xi$ positivity of the two bump factors for the
same group variable implies admission for any pair by
mixture §1. All pairs also have
$\sum_{e\ {\rm outer}}\|U_e-V_e\|^2\le4L A/\beta$.

## 3. The join through the two short intervals

Let $\mathcal W$ now be the direct sum of the three responses.
Use the outer selector $U$, interior projection $P_{\rm in}$
and maps $R,L_1$ of [comparison of ends (4)](overlap_frequency_ends_dec20.md)
at **3ff6aa56d6e824f312dd16bdb90b0873c8112d1c**.
The identities there hold at any depth with a middle piece.
They give, for $G=1+L_1\mathcal W$,
$$
 \begin{aligned}
 W_{X,m}&=R\mathcal W R^\dagger-
            R\mathcal W P_{\rm in}L_1\mathcal W G^{-1}R^\dagger,\\
 \|R-U\|&\le C e^{-c'd},\qquad L_1=P_{\rm in}L_1P_{\rm in}.
 \end{aligned}
$$
On an end interval $I$ conjugate $b_{I,m}$ by the depth
weight $e^{-\alpha j}$ as in [transmission (5)](overlap_frequency_transmission_dec20.md).
Take $\alpha=c_2\tau^2$ so the change costs at most
$\tau^2/2$ in norm. By singular bands (1) at $u=\tau^2$
the inverse of the conjugate has norm at most $2/\tau^2$
outside rank
$$
           C[A d\tau^8+E(I)]\le C_L A\tau^3 .
$$
Here $E(I)$ is the internal deficit sum. Between its two
end rows the surviving part costs at most
$C\tau^{-2}\exp[-c_2\tau^2(d-1)]\le C e^{-c_3/\tau^3}$
in operator norm. Thus $R\mathcal W P_{\rm in}$ has this
bound outside rank $C_L A\tau^3$, after reducing $c_3$.
Only the two end intervals enter $U\mathcal W P_{\rm in}$.

From $G^{-1}$ remove rank at most $2\tau^3 L(X,d)/c_3$
to keep norm at most $\exp[c_3/(2\tau^3)]$ by trim §1.
The retained second product then costs at most
$C e^{-c_3/(2\tau^3)}\|\mathcal W\|_1$ in trace norm.
The first product differs from $U\mathcal W U^\dagger$
in trace norm by at most $C e^{-c'd}\|\mathcal W\|_1$.
The full difference has norm at most two. Rank interlacing
therefore proves
$$
            \|W_{X,m}-U\mathcal W U^\dagger\|_1
                                      \le C_L A\tau^3 .             \tag{5}
$$

## 4. Comparison in the two outer frames

Put temporal links within each short interval separately
to identity by transport from the outer slice. These gauge
changes leave its outer compressions unchanged.
At depth $j$ the sum of squared spatial chord differences
between the two fields is bounded by
$$
 C_L A/\beta+
 C j\sum_{\substack{0\le h<j\\\mathrm{depths}}}
                             [e_h(I)+e_h(I')] .
$$
Indeed each single step has squared chord twice its temporal
deficit. Apply Cauchy–Schwarz to each telescoping path.
For the doubled stencils of the two intervals, using
$\sum_{j>h}j e^{-2csj}\le C s^{-2} e^{-csh}$ on integer
depths, we obtain
$$
       \|e^{-csj}(H_{II}-H_{I'I'})\|_{\rm HS}^2
                             \le C_L A/(\beta s^3)
                                  \qquad(s=\tau,1).                 \tag{6}
$$
The adjoint link map has bounded derivative and each bond
occurs a bounded number of times. Both mirrors use the
same transported frames.

Use (6) at $s=\tau$ in singular bands (5).
The squared Hilbert–Schmidt cost for the compressed regular
parts is at most $C_L A/(\beta\tau^5)=C_L A\tau^3$.
By singular bands (4) and (4) above, replacing the two
regular parts by the true short responses costs rank plus
trace norm at most $C_L A\tau^3$. Remove singular values
above one of the trace norm error, increasing the removed
rank by at most that trace norm. The remaining error has
squared Hilbert–Schmidt norm bounded by its trace norm.
The true difference of compressions has norm at most two,
so rank interlacing charges at most four times the discarded
rank in squared norm. Finally (5) costs at most twice its
right side in squared norm. This proves the middle line of (1).

For the last line use comparison of ends (5), paying
$C A e^{-2c'd}$ in squared matrix norm for the two long
compressions. For the short symbols in crossing (2) the
constant parts cancel. At real $\theta$ the inverses of
$H_{II}\cos(\theta/2)-\mathrm i\sin(\theta/2)$ have norm
at most $\sqrt2$ and their conjugations by $e^{\pm cj}$
have norm at most $2\sqrt2$ for small $c$. The outer output
has depth zero. In the resolvent difference insert
$e^{cj}e^{-cj}$ just before the stencil difference.
The first resolvent up to the outer compression remains
bounded by the conjugated estimate, and (6) at $s=1$
bounds the rest in squared norm by $C_L A/\beta$.
This proves (1).

For (2) apply [mixture (5)](overlap_frequency_mixture_dec20.md)
with $n=N$. Its weighted inverse comparison still holds
since the Fourier coefficients of both rows are exponentially
decreasing as used in §1. Increasing $C_1$ after $L_0,L$
makes both the log ratio and
$\|\Lambda(W_{X,m}-W_{X,0})\|_1$ at most one.
Since $A\tau^3\ge1$ and the symbols are mass independent,
(1) transfers to zero. No estimate on a mixed inverse enters.

The [finite checks](check_overlap_terminal_ends_dec20.py)
test the two depth weights, singular cutoffs, joining order,
interlacing costs and Fourier powers.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
