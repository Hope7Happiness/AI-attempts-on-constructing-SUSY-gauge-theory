# Physical four-current traces in units of the original Wilson signal

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.


## 1. Placement on either arc

Keep the action, boundary conditions, centered sheets and
parameter range of [charged orders (1)](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**
and [the second current (1)–(6)](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**.
Thus $|m|\le1/2592$, $\beta=4/g^2$ with $\beta/\log N$ in
a compact positive interval, signed Wilson partition $Z_N$,
physical transfer $T'$ centered on the spatial multiplication,
$\rho'=(T')^N/Z_N$. Gauge links and spatial spin are periodic,
temporal spin is antiperiodic. Use the following two outer
marks $S_i$, $i=1,2$. On the short arc use unit lists on
the eight electric and magnetic outputs, each with spatial
and coupling factors $N^{-3/2}/g$. On the long arc use
their adjoints. Use inner marks $A_i$ of charged orders
with arbitrary spatial profiles of squared sum at most
one and the original factor $1/g$.

For fixed integer $d\ge3$ and integer gaps $g_i$ put
$v_i=2g_i+d$ and $v=g_1+g_2+d$. On the short arc take
both $v_i$ in $[\delta N,(1/2-\delta)N]$, with fixed
$0<\delta<1/6$. On the long arc require this of $N-v_i$.
With $\|\cdot\|_2$ the Hilbert–Schmidt norm put

$$
 \Psi_i=(\rho')^{v_i/(2N)} S_i(\rho')^{(N-v_i)/(2N)},\qquad
 D_i=\|\Psi_i\|_2 .
$$

These norms squared are the complete diagonal two-sheet
signals at the two clocks. The scalar product
$\langle\Psi_1,\Psi_2\rangle_2=\operatorname{Tr}\Psi_1^\dagger\Psi_2$
is the mixed signal at $v$. Denote the two traces by

$$
 \begin{aligned}
 G_4&=Z_N^{-1}\operatorname{Tr}
 S_1^\dagger(T')^{g_1} A_1^\dagger(T')^d A_2(T')^{g_2}
                                      S_2(T')^{N-v},\\
 G_2&=Z_N^{-1}\operatorname{Tr}
                   A_1^\dagger(T')^d A_2(T')^{N-d}.
 \end{aligned}
$$

Each trace is in the order displayed. These are physical
products by [sheet rosters (8)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**
and the disjoint marks of
[sheet limit (1), (7)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
All center gaps are at least three for large $N$. The
one-step insertion on the kinetic space includes the two
half powers of the physical transfer and the polar unitary.
Multiplying cancels the paired unitaries and gives exactly
the powers displayed here. No coincident clover has been
replaced by a product of marks. Use the original permutation
and antiperiodic seam signs when reordering the odd fields.

Then uniformly for these choices,

$$
 \boxed{\displaystyle
       G_4-G_2\,\langle\Psi_1,\Psi_2\rangle_2
                               =o(1) D_1 D_2 .}                      \tag{1}
$$

At the two central placements $|g_1-g_2|\le1$, one may
replace the clocks in both $D_i$ by $v$. This includes
$v=N/3$ and $2N/3$ at $3\mid N$. The error is thereby
in the geometric mean of the original diagonal signals
even where these are exponentially small.

## 2. Mixed spectral tests

Let $\lambda_i$ be the transfer eigenvalues and
$E_{ij}=-\log(\lambda_i/\lambda_j)$. Use
$c=|\log(1+m)|$ on the short arc and its negative on
the long arc. The two $\Psi_i$ have this same incoming
energy even at different clocks. First take both inner
marks equal to $A$ and write $\nu_f$ for its free
two-branch law in sheet limit (3). For a continuous
function $b$ of $r/(1+r)$ on the compact interval,
the direct-action law of charged orders (1) gives

$$
 \begin{aligned}
 &\sum_{i,j\ {\rm states}} b\!\left(\frac{r_{ij}}{1+r_{ij}}\right)
    \overline{(A\Psi_1)_{ij}}(A\Psi_2)_{ij}\\
 &\hspace{6mm}=\langle\Psi_1,\Psi_2\rangle_2
       \int_{r>1} b\!\left(\frac{r}{1+r}\right)d\nu_f(r)
          +o(1)D_1D_2,\qquad r_{ij}=e^{E_{ij}-c} .
 \end{aligned}                                                       \tag{2}
$$

We justify polarization at distinct clocks. For the
combination $X=\Psi_1/D_1+\zeta\Psi_2/D_2$ with
$\zeta=1,i,-1,-i$, use the direct and adjoint action
measures of second current (2) **without** dividing
by $\|X\|_2^2$. Its two recurrences (6) hold in absolute
norm by linearity and the two separate estimates. For
each fixed successor order $n$ the total mass is

$$
      \|X\|_2^2\int r^{2n}d\nu_f+o(1)
$$

by the mixed matrix element in
[charged contacts (2)](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**.
Taking subsequences with convergent $\|X\|_2^2$, the same
compact moment argument proves the combined law with this
factor, including a zero limit. The undesired-direction
bound of charged orders (2) holds for $X$ by triangle
inequality. The same support separation gives the direct
law, proving (2) by the four phases.

For different inner rows apply the four phases to their
sum as well. Indeed each fixed finite sum satisfies the
two error estimates in second current (4) and charged
orders (3) by triangle inequality. Its total moment is
the sum of the mixed terms of charged contacts (1)–(2).
In the free law this amounts to summing the rows with
their Fourier coefficients **before** squaring. The
support argument is unchanged since squared norms of
two terms are bounded by twice the sum of their squares.
Thus (2) holds in the mixed case with the polarization
of the free upper branch, antilinear in $A_1$ and linear
in $A_2$.

## 3. The unbounded time factor

Write $X_i=\Psi_i^{[-d/2]}$, the shift multiplying
entries by $e^{dE_{ij}/2}$. The matrix $X_i$ has left
power $g_i/N$ of $\rho'$. Direct multiplication gives

$$
 G_4=\sum_{i,j\ {\rm states}} e^{-d E_{ij}}
                   \overline{(A_1 X_1)_{ij}}(A_2 X_2)_{ij}.          \tag{3}
$$

The shift in each right power of $X_i$ is essential:
together they give $N-v+d$ steps before paying $d$
steps from the spectator. To control the negative tail
fix $u=\delta/8$ and put $a_i=g_i/N$. Both $a_i$ and
$1/2-a_i-u$ stay bounded below by positive constants.
Hence sheet rosters (6) and Schatten Hölder give

$$
 \begin{aligned}
 \|(\rho')^u A_i X_i(\rho')^{-u}\|_2
 &\le\|(\rho')^u A_i(\rho')^{a_i/2}\|_{1/(u+a_i/2)}
     \|(\rho')^{a_i/2} S_i(\rho')^{1/2-a_i-u}\|_{1/(1/2-a_i/2-u)}
 \le C_\delta .
 \end{aligned}
$$

Thus for either $A=A_i$, $X=X_i$ with $D=D_i$,

$$
 \frac1{D^2}\!
 \sum_{\substack{k,j\ {\rm states}\\ E_{kj}<-L}}
          e^{-d E_{kj}} |(AX)_{kj}|^2
        \le C_\delta D^{-2}e^{-(2uN-d)L}=o(1)                       \tag{4}
$$

for a sufficiently large fixed $L$, since $D^2\ge e^{-CN}$
by [physical threshold (3)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
The same reasoning applies to the unshifted columns.
Take $L$ large enough to include the whole free support
in $E\ge-L$. Insert a continuous cutoff in (3) equal
to one above $-L$ and zero below $-L-1$.

On this bounded multiplier replace $A_iX_i$ by
$e^{dc/2}A_i\Psi_i$ at cost $o(D_i)$ in norm.
This is (1) and the difference estimate after (5) in
second current, using the bounded shift $-d/2$.
Now (2) gives (1) with $G_2$ replaced by the polarized
upper branch integral of $r^{-d}$. For varying $m$,
the bounded tests after translating by $c$ form a
compact family in uniform norm, since $c$ stays bounded.
This justifies their use in (2).

Finally for equal inner marks $G_2$ is the integral
against the ordinary two-weight measure of $A$ of

$$
                    \frac{r^{-d}}{1+r^{-N}} .
$$

Here the sheet variable is the column eigenvalue divided
by the row eigenvalue of $A$. The multiplier is bounded
by one for $0<d<N$ and converges uniformly outside
$|\log r|<\epsilon$ to $\mathbf1_{\{r>1\}}r^{-d}$.
The missing mass has upper limit at most $C\epsilon^4$
by sheet limit (2). Its (4) proves the required comparison
by continuous cutoff, followed by polarization as in §2.
This completes (1). At bounded $g_1-g_2$ the change from
each $v_i$ to $v$ costs a bounded factor by the shifted
threshold estimate, proving the central assertion.

## 4. Off-center placements for almost all clocks

For each outer list separately write $M(v)$ here for
its diagonal signal $\|(\rho')^{v/(2N)}S(\rho')^{(N-v)/(2N)}\|_2^2$
and $L(v)=\log M(v)$. On any closed fractional subinterval
of either arc above, for the corresponding order of $S$,

$$
    L''(v)\ge0,\qquad \sup_v|L'(v)+c|\longrightarrow0 .
$$

These are respectively the variance and centered mean
bounds of the tilted energy from physical threshold §4,
using its exponential tails for real shifts. For
$|g_1-g_2|\le C\sqrt N$ put $s=\lceil C\sqrt N\rceil$.
With $v$ running over the integer clocks of that interval,
enlarging it slightly to admit the shifts,

$$
 \begin{aligned}
 0\le \sum_{v\ {\rm clocks}}
       [L(v+s)+L(v-s)-2L(v)]
 &\le 2 s^2\sup_{v\ {\rm enlarged\ interval}}|L'(v)+c|
  =o(N).
 \end{aligned}
$$

Indeed telescope the two differences into $s$ pairs of
boundary increments of length $s$ after adding $cv$.
The summand increases with $s$ by convexity. Outside
$o(N)$ exceptional clocks it is $o(1)$, for instance
by using the square root of its average as a threshold
when positive. The two separate first differences after
subtracting the tangent at $v$ are nonnegative and sum
to this second difference. Hence for offsets $\pm q$,
$|q|\le s$, each such remainder is $o(1)$.

For **the same outer list** at both ends, $v_1=v+q$,
$v_2=v-q$ and $q=g_1-g_2$. The linear terms cancel,
so $D_1D_2/M(v)\to1$ uniformly over the permitted
offsets at the nonexceptional clocks. In particular
$G_4/M(v)-G_2\to0$ there. This allows an outer list
depending on the cutoff but held fixed over the clocks.
For the prescribed exact clock use the central placement
of §1 without exceptions. No growing inner gap or
comparison of the original Ward fractions is proved.

[Exact checks](check_wilson_charged_four_dec13.py)
test the ordered powers in (3), complex polarization,
Hölder exponents and the exceptional-clock estimate.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
