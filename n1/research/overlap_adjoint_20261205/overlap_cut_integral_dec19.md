# A power reduction in the logarithmic cost of all massless overlap minors

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use the original $N=32b$, $b=3^j$, $V=N^4$ thermal adjoint
half overlap, positive Majorana exponent, original charge
orientation, gauge collar, periodic links and spatial spin,
antiperiodic temporal spin. The parameter $\beta/\log N$
is in a compact positive interval. Use the [two-cut
average (1)–(5)](overlap_cut_average_dec19.md) at
**38e720e02f6993c4cb499f5c23cc7b9daa000bc6** and
[corner pressure (1)](overlap_corner_pressure_dec19.md)
on the stated input main. Write $\ell=1+\log\beta$ and
$s=\ell^{33}/\beta^{3/2}$ as in that estimate.

## 1. The full original integral

Order the singular values $\sigma_i$ of $D$ **increasingly**
with all complex multiplicities and put
$p^{[r]}=\prod_{i>r}\sigma_i^{1/2}$, $0\le r\le12V$.
In particular $p^{[0]}=p_0$ and
$Z_0=\int p_0\,d\mu_\beta$. Uniformly in $r$ at all
sufficiently large cutoffs,
$$
 \boxed{\displaystyle
  0\le\log\frac{\int p^{[r]}\,d\mu_\beta}{Z_0}
          \le C\left[N^{7/2}\sqrt{s}+rN\log N\right].}              \tag{1}
$$
There is no rank, index, spatial, Wilson-line, low-eigenvalue
spacing or delocalization test on the input in (1). The
constant may depend on the coupling interval. The lower bound
uses $\|D\|\le1$. The source comparison in
[graph §2](overlap_cut_graphs_dec19.md) applies to all ordered
unit rows, including gauge dependent rows with a pointwise
bound. Each source uses its undivided coefficient, before any
division by a field-dependent vacuum.

For fixed rank, $N^{7/2}\sqrt s/(Vs)=1/\sqrt{Ns}\to0$.
One can also replace $s$ throughout (1) by one, using only
the cruder gauge integral of §3. In particular (1) gives a
strict power improvement over a logarithmic cost equal to
volume times a fixed inverse power of the coupling parameter
$\beta$. It is not a cutoff-independent estimate of the ratio.

## 2. The singular tail and the cost of a half

Put $u=1/\beta$, and let $C_0(u)$ be the original zero-mass
product with each singular value floored at $u$ as in corner
pressure. Use $+\infty$ for the log of a reciprocal zero and put
$$
       W_r=\sum_{\substack{r<i\le12V\\\mathrm{singular\ slots}}}
                          \log^+(u/\sigma_i).
$$
The pointwise inequality and the integrated bound are
$$
      p^{[r]}\le u^{-r/2} C_0(u)e^{-W_r/2},
       \qquad \int C_0(u)\,d\mu_\beta\le e^{C V s} Z_0.              \tag{2}
$$
The first includes every exact zero, whether deleted or
retained. The second is (1), second line of corner pressure
at moment one, evaluated at mass zero. Hence the integral
outside
$$
          W_r\le C_3(Vs+r\log\beta)
$$
is at most $e^{-Vs}Z_0$ for large fixed $C_3$.
By [the slice estimate (6)](overlap_cut_observation_dec19.md)
we may also remove the part $S_A+S_B>C_0' N\log N$ at cost
at most $e^{-V\log N}Z_0$, using $p^{[r]}\le1$. Here $A,B$
are the internal halves after gauge removal of the crossing
links and reflection of the negative coordinates. The full
singular product, the tail test and the slice spectra are
invariant under these changes of frames. No gauge factor
has been squared.

Choose $j_0=\lceil\sqrt{Ns}\rceil$ and keep $J$ as in graph §3.
For large $N$, $j_0/(\log N)^2\to\infty$ and $2j_0\le J$.
On the retained part, for the constants of graph (2) and
average (2), decreasing $c$ if necessary,
$$
 \begin{aligned}
  n_{D_{AB}}(e^{-c j_0})&\le r+C W_r/j_0,\\
  \sum_{\substack{j_0\le j<J\\\mathrm{Fourier\ levels}}}
              n_{D_{AB}}(e^{-c j})&\le rJ+C W_r .
 \end{aligned}                                                       \tag{3}
$$
Indeed $c j_0-\log\beta\ge c j_0/2$. For each slot $i>r$
with $\sigma_i\le e^{-c j_0}$ the count of qualifying levels
is at most $\log(1/\sigma_i)/c\le2\log(u/\sigma_i)/c$.
This proves (3) without estimating any inverse spectral moment.

By (2) of the average each half belongs to the same measurable
set $\mathcal D$ of halves with internal positive support,
$S_A\le C_0' N\log N$ and
$$
             L_A\le L_*=C_4(N^{7/2}\sqrt s+rN\log N).
$$
In fact $N^3j_0+Vs/j_0\le C N^{7/2}\sqrt s$.
The bound for the mean cost $L_A$ depends on the partner
only in proving membership. The set $\mathcal D$ is defined
by the half alone. Also by graph (2) and (3) above,
$$
             p_{AB}^{[r]}\le e^{C L_*}\sqrt{p_{AA}p_{BB}}.
$$
The upper bound on the crossing plaquettes is $w_{AB}\le
e^{6\beta N^3}$. Integrating this last inequality on the
retained part therefore costs at most
$$
 e^{C L_*+6\beta N^3}
        \left(\int_\mathcal D w_A\sqrt{p_{AA}}\,dA\right)^2
       \le e^{C' L_*} Z_0
$$
by average (5). The square on the left is a product of
two half integrals. The right side contains exactly one
original thermal vacuum. Adding the two discarded integrals
proves (1).

## 3. A direct estimate without the pressure expansion

The exponential-moment proof of
[the collar bound (4)](overlap_collective_contact_dec19.md)
gives $\int d\mu_\beta\le e^{CV} Z_0$. Indeed set the extra
collar exponent to zero there and retain the upper bound
one for the integrand before gauge integration. The temporal
face integral on $3(V-N^3)$ faces cancels the bulk logarithm
of $1+\beta$ in the lower bound. An additional
$CN^3\log(1+\beta)$ is at most $C'V$. Put $u=1$, $s=1$
in (2)–(3) and use $C_0(1)=1$.
The remainder of the proof is unchanged. This proves the
power $7/2$ without any pressure expansion or scalar mass
comparison.

## 4. Physical source coefficients

At any one terminal origin keep the true transported
coisometry $Q_b$, the means $b^{-1/2}Q_b$ and the contacts
of covariance $-c_b C_{\rm terminal}^{-1}$ with
$c_b=(1-b^{-1})/2$. Put $r=12\cdot32^4$.
For any fixed ordered list of $k$ terminal rows with
Euclidean norm at most one, let $I$ denote the undivided
reading at fixed links after the noise integral. For $k>r$
the list is zero by exterior degree, and every odd list
vanishes. For even $k\le r$ the
[complete contact expansion](terminal_normalization_equivalence.md)
and the complementary Pfaffian bound give
$$
           |I|\le
             \sum_{\substack{0\le 2h\le k\\\mathrm{mean\ degrees}}}
             {k\choose 2h} c_b^{(k-2h)/2} b^{-h} p^{[2h]} .
$$
In particular for the original top word $T_b$ and for the
supremum over all such lists including the empty one,
$$
 \boxed{\displaystyle
 0\le\log\frac{\int\sup |I|\,d\mu_\beta}{Z_0}
         \le C_r N^{7/2}\sqrt s,\qquad
 \frac{\int T_b\,d\mu_\beta}{Z_0}
                     \le \exp(C_r N^{7/2}\sqrt s).}                 \tag{4}
$$
The supremum also allows arbitrary bounded gauge spectators
of modulus at most one. The power of $N$ is a cost in the
**logarithm**. There is no bound by a constant in (4) and
no conclusion that the physical mark count is uniformly
below one. In particular this does not complete C14 or C18.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
