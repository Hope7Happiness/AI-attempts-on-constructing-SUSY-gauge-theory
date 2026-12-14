# The thermal odd sector and the physical Wilson determinant

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles. Input main
**6fd28f3af25777c433c325f7bbaa1538a0fc91b9**.
The [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7696885031)
deduces the necessary lower bound $p_-\ge N^{-18-\epsilon}$
from a determinant floor on the tiled periods. We condition
the local moment argument and keep the two spectral weights
to improve the exponent on the full sequence.

## 1. A joint necessary bound

Use [the physical clock (1)](wilson_signed_clock_window_dec13.md)
**9030e5641ac07037b2de7a89f35966ad3793747a**,
$3\mid N$, $N\ge36$, $t=N/3$, $\beta=4/g^2=4\log N$,
$|m|\le1/2592$. Keep the complete signed Wilson–Majorana
measure with periodic links and spatial spin, antiperiodic
time, negative exponent and original charge divisor.
Write $Z_N$ for the thermal partition and $p_-$ for
the odd thermal probability of
[threshold (1)–(2)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Use the same eight electric and magnetic rows $R(z)$
with unit coefficient list $z$, both placements, all clover
leaves, field division by $g$ and spatial profile $N^{-3/2}$.
For transfer eigenvalues $\lambda_i>0$ the state weights
are $w_i=\lambda_i^N/Z_N$. With $E=\log(\lambda_i/\lambda_j)$
put

$$
 H=96\log N/N,\qquad
 U=\sup_{\|z\|=1}
 \sum_{\substack{i,j\ {\rm states}\\ |E|\le H}}
                (w_i+w_j)|R(z)_{ji}|^2.
$$

This uses the entire two-weight matrix in a shrinking interval.
$U\to0$ uniformly by [sheet spectrum (2)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**,
first bounding by any fixed positive width and then decreasing
that width to zero.

For the actual mixed determinant $\widehat\delta$ and signed
numerator $P$, the following estimates hold uniformly for all
sufficiently large required periods. Set
$D=\min\{U^2,U^{4/3}p_-^{2/3}\log N\}$. Then

$$
 \boxed{\begin{aligned}
 \frac{|\widehat\delta|}{Z_N^2g^4}
    &\le \frac C N D+C N^{-24},\\
 \frac{|P|}{Z_N^2g^4}
    &\le \frac C{N^2}
       \min\{U^2,U^{4/3}p_-^{2/3}(\log N)^2\}+C N^{-24}.
 \end{aligned}}                                                       \tag{1}
$$

Consequently along any cap sequence satisfying
$|\widehat\delta|/(Z_N^2g^4)\ge\kappa N^{-9}$ with
$\kappa>0$ fixed, necessarily

$$
 \boxed{\begin{aligned}
 U&\ge c_\kappa N^{-4},\qquad
 p_- U^2\ge c_\kappa N^{-12}(\log N)^{-3/2},\\
              p_- N^{12}(\log N)^{3/2}&\longrightarrow\infty .
 \end{aligned}}                                                       \tag{2}
$$

In particular the determinant floor forces
$-\log p_-=o(Ng^2)$. By
[one-loop exclusion (1)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**
and [the two excluded domains §5](wilson_parity_series_dec14.md)
**4a58eaede9ee3e4a698146e3a3b8de7578235ed4**,
for every fixed $0<c<\alpha_*=2G_0+4I_W$ one needs
$c g^2<-m<C_*/\sqrt\beta$ eventually. For the large-mass
bound we use the underlying spin estimate of
[coupling window (1), §4](wilson_coupling_window_dec13.md)
directly on every period. The use of the tiled series
in §4 below is separate.

## 2. Local electric and magnetic moments conditioned on odd parity

Take the two original positive transfers $T=G^\dagger G$,
$T'=GG^\dagger$ on the Gauss space, $G=B^{1/2}K^{1/2}$
with $B$ the spatial weight times the Fock density and $K$
the kinetic convolution. Both factors preserve fermion
parity $\Pi$. For $P_-=(1-\Pi)/2$ we have
$\operatorname{Tr}(P_-T^N)=\operatorname{Tr}(P_-(T')^N)=p_-Z_N$.
By threshold (1), uniformly on the cap,
$-\log p_-=N(|\log(1+m)|+o(1))\le N$ for large $N$.

Use [all periods §2, (3)–(5)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**.
For one spatial face deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$
take its event $E_f\ge r$ and reference bound $p=e^{-\beta r/2}$.
For a doubled bond spin $l$ use $l\ge j$ and the reference
tail $p$ of that proof. On the appropriate transfer $T_*$
($T'$ for faces and $T$ for spins), let $H_0$ sum the event
projections on the marked layer, $n=2\lfloor N/8\rfloor$
and $M=Nn^3$. The projections commute with parity.
For $y=\log(1+s)$, $s>0$, write

$$
 Z_-(s)=\operatorname{Tr} P_-
            (e^{yH_0/2}T_*e^{yH_0/2})^N .
$$

Its log is convex in $y$ by the same Schatten interpolation
restricted to the odd space. The derivative at zero is
$M$ times the conditional event probability by translation.
The tilted positive trace is bounded above by its unrestricted
counterpart. Using the **unrestricted** slab estimate before
division gives

$$
 \Pr({\rm event}\mid-)\log(1+s)
 \le\frac1M\log\frac{Z_-(s)}{p_- Z_N}
 \le\log(1+Csp)+C/N+\frac{\log(1/p_-)}M .                            \tag{3}
$$

Thus the added term is at most $C/N^3$. For $s=1$ this
gives $\Pr(\beta E_f\ge u\mid-)\le C e^{-c u}$ up to
$2\beta$ and $\Pr(l\ge j\mid-)\le C e^{-c_A j^2/\beta}$
through $A\beta$ for each fixed $A$. Indeed the reference
spin tail is bounded by $4e^{-j\log(1+j/\beta)/16}$ and
$1/N=e^{-\beta/4}$.

For $j\ge A\beta$ with sufficiently large fixed $A$,
let $Q$ be the bond projection onto $l\ge j$.
[Static iteration (4)](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**
with no cuts or static legs gives
$\|GQ\|_{2N}\le C e^{-cj}\|G\|_{2N}$ in Schatten norm.
By cyclicity and Hölder,

$$
 \begin{aligned}
 \operatorname{Tr}(P_-T^N Q)
   &=\operatorname{Tr}[(P_-T)^{N-1}P_- G^\dagger G Q P_-]\\
   &\le\|GP_-\|_{2N}^{2N-1}\|G Q P_-\|_{2N},\\
 \Pr(l\ge j\mid-)&\le C p_-^{-1/(2N)}e^{-cj}\le C e^{1/2-cj}.
 \end{aligned}
$$

It is essential here to take the sector ratio only to power
$1/(2N)$. Integrating both ranges proves uniform conditional
moments of every fixed order of $(l+1)/\sqrt\beta$ and
$\sqrt{\beta E_f}$.

Apply [mixed moments (1)–(10)](../joint65_20261211/wilson_mixed_moments_dec12.md)
**aba50ca419663d79fbac18cbc42ea8bcfc620948**
with the outer eigenvector sum restricted to odd states
and denominator $p_- Z_N$. To check this step, its two
endpoint estimates (4) follow from the preceding fixed
moments by scalar Hölder. The integration by parts for
(5) acts on each eigenvector, and the commutator identity
(6) takes the diagonal on that same vector using the full
unrestricted transfer. The absorption uses only those two
endpoints and positivity of the weights. The walk bounds
(7)–(9) and the adjoint rule are operator identities before
the trace. In particular for the spatial Wilson matrix
$m+4-\sum_{i\ {\rm spatial\ axes}}(T_i+T_i^\dagger)/2$
the inverse walks cost the geometric ratio $3/(m+4)$,
using the unitary signed shifts of the November
[WilsonFrame, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55)
**db71bd3e8cf38dc64154e75552717e434acbc64d**.
There is no parity restriction on an intermediate row.

Now [odd spectrum (5)–(6)](../joint65_20261211/wilson_odd_spectrum_dec12.md)
**1636635cdf20454b26a61d527e62a8ed91c01581**
applies to the full centered rows of sheet spectrum §1.
Indeed in the anticommutator the two odd words at spatial
sites $x,y$ cancel on disjoint walk supports. The remaining
pairs have total length at least $c\,{\rm dist}(x,y)-C$
and their conditional expectations are bounded by the
same geometric sums using the conditional version of
mixed moments (10). Sum over displacements with
$\sum_{x\ {\rm sites}}|f(x)f(x+y)|\le1$ for each $y$
and any fixed unit spatial profile $f$. In particular
on the eight rows of §1,

$$
 \boxed{\displaystyle
 \sum_{\substack{i\ {\rm odd\ states}\\j\ {\rm even\ states}}}
     w_i\left(|R(z)_{ji}|^2+|R(z)_{ij}|^2\right)
                     \le C p_- .}                                    \tag{4}
$$

Both orders are needed. Each input state is odd and
completeness sums over all possible output states, since
$R(z)$ and its adjoint reverse parity. The analogous
unconditional sum over both input parities is bounded by
$C$ by the original odd spectrum (6).

## 3. Recovering the two powers of the clock

The full threshold matrix $M(t)$ has form
$z^\dagger M(t)z=\sum_{i,j\ {\rm states}}w_i e^{-tE}|R(z)_{ji}|^2$.
The negative unit centered difference $-\partial_0^c$
inserts exactly $\sinh E$. For the part $|E|>H$,
both multipliers against the two-weight measure are
bounded by $e^{-(t-1)|E|}\le N^{-24}$ because
$t-1\ge N/4$. Thus both tails cost at most $C N^{-24}$
in operator norm. On $|E|\le H$ the corresponding bounds
are $1,C/N$ by $|E|e^{-(t-1)|E|}\le 1/(t-1)$ for
the derivative. The low-energy costs are at most $U,CU/N$.

For the other bound the exact thermal weight is
$w_i^{2/3}w_j^{1/3}$. Where $i$ is even, $j$ is odd.
Hölder on the same low interval and (4) give cost
$U^{2/3}(C p_-)^{1/3}$. For $i$ odd and $j$ even
the bound is $\min(U,Cp_-)^{2/3}U^{1/3}$, at most the
same quantity. On this interval $|\sinh E|\le 2H$
eventually. Thus for $j=0,1$,

$$
 \|(\partial_0^c)^j M(t)\|
 \le C N^{-j}
       \min\{U,(\log N)^j U^{2/3}p_-^{1/3}\}+C N^{-24}.             \tag{5}
$$

These are Hermitian matrices, so the quadratic bounds
control all mixed entries. Spatial translation replaces
the full sink sum and point probe exactly by two profiles
$N^{-3/2}$, since the sum over the probe position gives
$N^3$ identical sums. With $c_i,e_i$ the original full
and electric readouts, threshold (8) and the signed clock
give for the two independent products

$$
 \begin{aligned}
 \widehat\delta/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                           -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$

Each row divided by $g^2$ is a fixed linear reading of
$M$, so (5) proves (1). The error absorbs tail products
since the other factors are bounded. Absorb $C N^{-24}$
into half the stipulated determinant floor for large $N$,
multiply by $N$ and use both bounds in the minimum.
Raising the second to power $3/2$ gives (2).

There is a sharper implication under one additional
physical-size upper bound. Put $s=\lfloor N/6\rfloor$.
If also $\|M(s)\|\le C_0 N^{-4}$, then

$$
 \boxed{\displaystyle
   |\widehat\delta|/(Z_N^2g^4)\ge\kappa N^{-9}
        \quad\Longrightarrow\quad p_-\ge c_{\kappa,C_0}N^{-4}.}     \tag{6}
$$

To see this, keep even $i$, odd $j$ and use respectively
$R(z),R(z)^\dagger$ at separations $t,N-t$. This reverses
the odd-input sum exactly, reversing also the derivative
sign there. By the sheet adjoint rule in threshold §2,
the adjoint has a unit list too. The positive sum with
either row at $s$ is bounded by $C_0N^{-4}$, and at $N$
by (4). The latter is just a weight sum, with no current
contact identity at $N$ used. For $v=t$ or $N-t$ and
$u=\lfloor N/12\rfloor$ we have

$$
 N|\sinh E|e^{-vE}\le C(e^{-(v-u)E}+e^{-(v+u)E})
$$

by $|\sinh E|\le |E| e^{|E|}$ and
$\sup_{r\ge0}r e^{-(u-1)r}=1/[e(u-1)]$.
For $w=v,v\pm u$ the interpolation fraction
$(w-s)/(N-s)$ lies in $[1/12,1]$. Hence when
$p_-\le N^{-4}$, Hölder shows
$\|M(t)\|+N\|\partial_0^c M(t)\|
\le C(1+C_0)N^{-4}(N^4p_-)^{1/12}$.
The determinant floor then gives (6). The other case
already satisfies it. The additional upper bound refers
to all eight outputs.

## 4. Separated odd groups in engineering units

Here alone take $N=32\cdot3^j\ge36$ and use the actual
all-order estimate (1),(6) of parity series. Suppose
$0<a\le1$, $p_-\le e^{-aN}$, and let
$q=\min(1,2/[N(1-e^{-a})])$. Among groups partitioning
$2h$ labels let $2r\ge2$ groups be odd, each with time
support at cyclic distance at least $L$ from every other
group. For every pairing at least $r$ edges go between
groups at distance at least $L$. Indeed each odd group
requires an outgoing edge, and each edge serves at most
two groups. Use the restricted row and column sums
$q e^{-aL}$ on $r$ such edges and $q$ on all others
as in parity series §4.

For deterministic test samples $f$ with
$N^{-4}\sum_{t,x\ {\rm lattice\ sites}}|f(t,x)|^2\le1$,
the profile in the normalized time average is
$N^{-3/2} f(t,x)$. With engineering dimension $7/2$
each smeared row thus costs
$N^{7/2}N^{-3}N^{3/2}=N^2$. The normalized sum of
absolute coefficients in these units is bounded by

$$
        e^{-arL}\frac{(2h)!}{2^h h!}
                       (C_\delta\beta^{1+\delta}q N^4)^h .           \tag{7}
$$

All contacts within groups remain. When $a\ge c_1/\beta$,
$L\ge\rho N$ for fixed $c_1,\rho>0$, this is at most
$e^{-arL/2}$ for $h\le arL/(10\log N)$ and large $N$.
Indeed the $2r$ nonempty time supports have $2rL\le N$
by choosing one time in each and summing the successive
gaps. Zero profiles cost zero. Hence $h\le N$,
$q\le4/(Na)$ and $2h C_\delta\beta^{1+\delta}q N^4\le N^5$
eventually for fixed $\delta>0$. Use
$(2h)!/(2^hh!)\le(2h)^h$. Both exclusion regions of
parity series §5 have such an $a$.

[Exact checks](check_wilson_parity_clock_dec14.py) test
the sector split, adjoint, shifted clocks, determinant
powers and outgoing edges. No wavefunction or mixing
factors beyond the stated units are included. The
determinant floor, physical Ward sign and existence
of the regular small-residual sequence remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
