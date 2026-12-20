# Simultaneous estimates at every time cut with singular slots deleted

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Input main
**28ec540ff1579f22cb030ea8956c8f987e67e9e7**.

Keep the [original thermal law](overlap_frequency_gauge_dec20.md)
and [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
with one adjoint Majorana, periodic space, antiperiodic time,
$N=32b$, $b=3^i$, $A=N^3$, $V=NA$, $0\le\beta\le N$,
$D_m=m+(1-m)D$, $0\le m\le1$.
Write $p_m=|\det D_m|^{1/2}$, $Z_m=\int p_m\,d\mu_\beta$ and,
as in [frequency sources (1)](overlap_frequency_sources_dec20.md),
let $p_m^{[r]}$ delete the first $r$ increasing complex singular slots
before the square root. Take $0\le r N(1+\log N)\le A$.
All exceptional integrals use **$Z_m$**.

On every cyclic time interval $I$ of length $2\le |I|\le N-2$
use the reflected double, its boundary response $W_{I,m}$,
$h_{I,m}=\|\Lambda W_{I,m}\|_1$ and $a_I$ of
[frequency gauge §1](overlap_frequency_gauge_dec20.md).
Here $\Lambda$ multiplies the half-integer modes $v$ by
$(1+|v|)^{1/8}$ and $a_I$ is $\beta$ times the spatial
plaquette deficit on its two ends. For a partition $\mathcal P$
into two through four such intervals put
$$
 R_r(\mathcal P)=
      \log\frac{\prod_{I\in\mathcal P}\sqrt{p_{II,m}}}{p_m^{[r]}}.
$$
Use it on $p_m^{[r]}>0$ at finite slice costs, a full set for
the indicated weight. Denote by $e_j$ the sum of $\beta E_f$ on
all spatial and temporal faces based at time $j$, with
$E_f=1-\operatorname{Tr}(U_f)/2$. Define
$$
 H=\max_I h_{I,m},\qquad
 B=\max_{j\ {\rm times}}e_j,\qquad
 R=\max_{\mathcal P}|R_r(\mathcal P)|.
$$
We prove, for all sufficiently large $N$ and every $z\ge0$,
$$
 \boxed{\displaystyle
 \frac1{Z_m}\int_{H+B+R>C(A+z)}p_m^{[r]}\,d\mu_\beta\le e^{-z}.}       \tag{1}
$$
In particular this controls cuts chosen *after* the full field
is known, also under the unrestricted terminal top density.
We first prove a family of simultaneous inequalities and then
absorb the maxima on their right sides.

## 1. A lower bound on each logarithm

Write $S_{\rm full}$ for the sum over slices of the positive
logarithms of the inverse least spatial adjoint Laplacian
eigenvalues, as in [offsets §1](overlap_frequency_offsets_dec20.md).
There the exponential Haar integral and the shifted vacuum
lower bound give
$$
 \frac1{Z_m}\int e^{c A S_{\rm full}}p_m^{[r]}\,d\mu_\beta
                  \le e^{C V(1+\log N)}.
$$
Indeed the shifted weights and $p_m^{[r]}$ are at most one.
The shift multiplies both sides of the original ratio by the
same factor before division. Consequently except for integral
at most $e^{-z}Z_m/3$,
$$
 S_{\rm full}\le C[N(1+\log N)+z/A].                                \tag{2}
$$

Use the direct sums $\mathcal B,\mathcal T,\mathcal W$ of
$b_I,T_{I,m},W_{I,m}$ and the bounded $L$ in
[surface trace §2](overlap_surface_trace_dec20.md). With
$M=2\Gamma D_m$,
$$
 M=\mathcal B+\mathcal T L\mathcal T^\dagger,\qquad
 \|\mathcal B^{-1}\|\le e^{C(N+S_{\rm full})}.
$$
The inverse estimate follows from the imaginary part for
$m\le1/2$ by [link (3)](overlap_cut_observation_dec19.md)
on each reflected double, and the lower singular bound $2m$
on $b_I$ for $m>1/2$. No inverse of $M$ is used.
Take a singular value decomposition and replace the $r$
smallest singular values of $M$ by two. The correction $E$
has rank at most $r$, norm at most two, and
$|\det(M+E)|=2^{12V}(p_m^{[r]})^2$.

Factor $\mathcal B$ on the left and cycle the determinant of
the two additions, keeping $E=U V_1^\dagger$ on $r$ columns,
with $\|U\|,\|V_1\|\le\sqrt2$. The resulting block matrix is
$$
 \begin{pmatrix}
  1+\mathcal W L&\mathcal T^\dagger\mathcal B^{-1}U\\
  V_1^\dagger\mathcal B^{-1}\mathcal T L&
                   1+V_1^\dagger\mathcal B^{-1}U
 \end{pmatrix}.
$$
One can restrict to a finite space containing the ranges
and adjoint ranges of the corrections. The difference from
$\operatorname{diag}(1+\mathcal W L,1)$ has rank at most
$2r$. Its effect on the first $2r$ decreasing singular slots
costs at most $C r(N+S_{\rm full})$ in the upper log bound
by the norm of the whole matrix. Bound the others by rank
interlacing, then sum positive logarithms using
$\|\mathcal W L\|_1\le C\sum_I\|W_{I,m}\|_1$. The determinant
of $\mathcal B$ in absolute value is $2^{12V}\prod_I p_{II,m}$.
Thus on (2) every partition satisfies
$$
          R_r(\mathcal P)\ge-C[H+A+z].                              \tag{3}
$$
Here $r z/A\le z$. This comparison includes the case
$p_m=0<p_m^{[r]}$.

## 2. Upper bounds by integrals on the same circle

Use the shifted weights, pressure $\widehat P_N^{\rm time}$
and damped integral $J_{k,m}$ of
[frequency pressure (1)](overlap_frequency_pressure_dec20.md).
That result applies for every $k\ge2$. For brevity put
$g=(1+\beta)^{-3A/2}$ and use its fixed $\eta$.
Cancellation of the deleted density followed by
[the crossing Haar estimate (2)](overlap_frequency_gauge_dec20.md)
gives
$$
 \frac1{Z_m}\int p_m^{[r]}
    \exp\left[R_r(\mathcal P)-\eta
                \sum_{I\in\mathcal P}(h_{I,m}+a_I)\right]d\mu_\beta
 \le e^{CA}\frac{\prod_{I\in\mathcal P}J_{|I|,m}}{\widehat Z_{N,m}}
 \le e^{C'A}.                                                       \tag{4}
$$
Define the integrand as zero on $p_m^{[r]}=0$. Extending
the resulting nonnegative integral gives the inequality.
The sums of the pressure exponents agree since the lengths
sum to $N$. The proof uses no translation of a source and
no independence of intervals in the Majorana law.

For any fixed integer $K\ge3$ take a partition into one short
interval $Y$ of length $2\le k\le 3K+2$ and its complement $X$.
The same integral bound holds with exponent
$$
 R_r(\{X,Y\})-\eta(h_{X,m}+a_X)
              +\tfrac12\beta\sum_{f\ {\rm internal\ to}\ Y} E_f    \tag{5}
$$
and constant $C_K$. To check the replacement, discard
$\sqrt{p_{YY,m}}\le1$ and bound the internal factors by
$e^{-\beta E_f/2}$. Set internal temporal links to identity
by Haar translations of the spatial bonds, retaining the
first spatial array as it is. Delete the spatial weights
after that first slice. Integrate spatial links successively
from the last slice to the second against their incoming
temporal faces. This gives $3(k-1)A$ factors bounded by
$C(1+\beta)^{-3/2}$. At the first slice keep the two spatial
families $12,13$ away from the first-coordinate return,
giving $2(A-N^2)$ further factors by the same last-to-first
integrations. With the crossing $g$ assigned to $Y$ the
number is $3kA-2N^2$. Thus the replacement costs at most
$$
 e^{C_K A}(1+\beta)^{-9 k A/2}
             \le e^{C'_K A}\exp(k A\widehat P_N^{\rm time}).
$$
Indeed $N^2\log(1+\beta)\le C A$ and the lower pressure
bound follows by dividing the shifted lower bound of offsets
§1 by the volume and sending the even time period to infinity.

There are at most $C_K N^4$ tests (4)–(5). Markov and the
union bound show, except for integral at most
$2e^{-z}Z_m/3$, that every exponent is at most $C_K A+z$.
Together with (2) and (3) this gives
$$
 R\le C_K(A+z)+C(H+B),\qquad
 \beta\sum_{f\ {\rm internal\ to}\ Y} E_f
           \le C_K(A+z)+C H+2\eta a_X .                             \tag{6}
$$
All coefficients outside $C_K$ are independent of $K$.

Let $B_K$ be the largest sum of $e_j$ on $K$ consecutive
times. In the $K$ times immediately before a maximizing
interval choose one with $e_j\le B_K/K$. Leave the first
following time in $Y$ so that the last temporal faces are
internal. Choose a time satisfying the same energy bound
among the next $K$ times after this extra one. Let $X$ have
the two chosen times as its ends on the complementary arc,
and $Y$ the remaining interval. Now $K+1\le |Y|\le3K-1$,
$a_X\le2 B_K/K$, and every counted face is internal to $Y$.
For $N>3K+3$ this is an allowed partition. Choose $K>8\eta$
once. Since $B\le B_K$, (6) yields
$$
                    B+R\le C(A+z+H).                               \tag{7}
$$

## 3. Closing the simultaneous bound

Fix any $Y$ of length $2$ through $N-2$. Cut off its ends
of length $d\ge2$ when $|Y|\ge2d+2$ and otherwise leave
it intact. Keep its complement as one piece. Write $I$
for the one or three pieces of $Y$. The logarithm of
[trim (1)](overlap_frequency_trim_dec20.md) obeys
$$
 0\le L(Y,d)
 =2[R_r(\mathcal P_{\rm after})-R_r(\mathcal P_{\rm before})]
          +C_0\sum_{I\ {\rm pieces}}\|W_{I,m}\|_1
 \le C(A+z+H).
$$
The deleted density cancels in this difference. The
deterministic part of trim (2)–(5) applies at any such length
by [interval observation §§1–2](overlap_interval_observation_dec20.md).
For the projection $P_j$ onto frequencies $|v|\le j$ it gives
$$
 \begin{aligned}
 \|(1-P_{\lceil C_1 d^4\rceil})W_{Y,m}\|_1
 &\le C e^{-c d}(A+H)+C L(Y,d)/d+C A/d\\
 &\quad+C AN\,\mathbf1_{\{d>N,\ S_{\rm full}>d^4\}} .              \tag{8}
 \end{aligned}
$$
In detail, separate the singular slots below $e^{-\epsilon d}$
of the joining matrix. Their count is at most
$L(Y,d)/(\epsilon d)$. The remaining inverse costs
$e^{\epsilon d}$ against the exponentially small middle
coefficient, with $\epsilon$ less than half the decay rate.
On the ends of length at most $2d+1$, trim §2 removes
rank $C A/d$ pointwise when $d\le N$, leaving inverse
norm at most $e^{C_2 d^4}$. For $d>N$ there is just one
piece. The inverse estimate of §1 gives the same norm
without removal on $S_{\rm full}\le d^4$. Otherwise charge
the entire rank $12AN$. On the retained ends the Fourier
row bound in trim §3 pays $C A e^{C_2 d^4-c' C_1 d^4}$
before the joining inverse. Choose $C_1$ large. For all
removed slots the whole projected response is a contraction.
These facts give (8) before any expectation.

Start the dyadic depths at a fixed power of two $D_*$.
Below the corresponding frequency cutoff the dimension
is $C_{D_*} A$, hence the weighted trace norm there is
at most $C'_{D_*} A$. On the shell from depth $d$ to $2d$
the multiplier has norm at most $C\sqrt d$. Sum (8) on
$d=D_*,2D_*,\ldots$ by trace norm subadditivity. The
exceptional last term sums to at most
$$
 C AN S_{\rm full}^{1/8}\mathbf1_{\{S_{\rm full}>N^4\}}
                  \le C z .
$$
Indeed (2) implies $A S_{\rm full}\le C z$ there for
sufficiently large $N$, and $N\le S_{\rm full}^{1/4}$.
The remaining series uses
$\sum_{d\ {\rm dyadic},\ d\ge D_*} d^{-1/2}
=D_*^{-1/2}/(1-2^{-1/2})$. We obtain
$$
 H\le C_{D_*} A+C z+ C D_*^{-1/2}(A+z+H).
$$
Choose $D_*$ after $K$ so the last coefficient is below
$1/2$. This and (7) prove (1).

For fixed $r=12\cdot32^4$ take $m=0$. The
[ordered source estimate](overlap_frequency_sources_dec20.md)
bounds the supremum of all terminal readings by
$2^r p_0^{[r]}$. The full top integral is at least
$2^{-r/2} Z_0$. Hence (1) applies, with a fixed change of
constants, to both the exceptional integral of those readings
in $Z_0$ units and the probability under the top itself.
The allowed logarithmic loss in (1) is of order $A$.
There is no bound here on the unscaled full top ratio.

[Finite checks](check_overlap_layer_tails_dec20.py) test
the rank correction, saturation, crossing powers, simultaneous
interval choices and the high-frequency estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
