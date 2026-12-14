# Wilson time derivatives of growing order and recovery from logarithmically many samples

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Research input **7d416d7874a94785521a4dcf82b42fc4758d7e62**.
Main **931973c526b68b15ff9ca0e1f7536ecf4df09fd9**.

## 1. Energy and time

Use [full energy §§1–4](wilson_full_energy_tail_dec14.md)
**77601e585c7548a6acdf04d46b2c5248bb05eed2**.
Keep the original signed thermal partition, negative
Majorana exponent, periodic links and spatial spin,
antiperiodic time spin, full Gauss space, $|m|\le1/2592$
and $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Take **all** potential columns $\Psi$
of that theorem, including intervals of squared signal
at least $e^{-C_0 N}$ on fixed compact energy sets.
Write $T'=B^{1/2}K B^{1/2}$ for the full interacting transfer,
$E_{ij}=-\log(\lambda_i/\lambda_j)$ at its positive eigenvalues
and $E$ for multiplication by this real number on entries.
The right index and all other spectators stay in the
Hilbert–Schmidt norm $\|\cdot\|_2$. Take either order
of the additional full centered current $A$, with all
leaves, bounded output coefficients, spatial squared
profile sum at most one and original factor $1/g$.

Let $Y(w)=A\Psi^{[w]}$ where $\Psi^{[w]}=e^{-wE}\Psi$.
Uniformly on each fixed strip $|\operatorname{Re}w|\le D$,
for all large $N$ and every $d\ge0$,

$$
 \boxed{\displaystyle
 \frac{\|\mathbf1_{\{E>d\}}Y(w)\|_2}{\|\Psi\|_2}
 \le C\exp\left[-\frac{c d}{1+\log(1+d/\beta)}\right].}              \tag{1}
$$

Thus the decay is exponential with a uniform positive
rate through every fixed multiple of $\beta$. The proof
below also supplies the moment and complex-shift details
requested in the full-energy review by /root/scope.

For any fixed $D>0$ and $0\le s\le D$ use
$F(s)=e^{-sE}Y(-s)$ as in
[full transport §2](wilson_full_sheet_transport_dec14.md)
**5f0eb18f9780e49e410017a13924abccda8ca9bf**.
This is $(T')^s A(T')^{-s}\Psi$ column by column.
With one constant $C_D$ for every integer $p\ge0$,

$$
 \boxed{\displaystyle
 \|\partial_s^p F(s)\|_2
 \le C_D^{p+1}p!\,[1+\log(1+p/\beta)]^p\,\|\Psi\|_2 .}             \tag{2}
$$

Use right derivatives at zero. No analyticity of $F$
across zero at a fixed cutoff is assumed.

## 2. Shift constants

Put $\rho'=(T')^N/Z_N$, with $Z_N$ the signed partition.
For $w=r+it$ the incoming shift equals
$(\rho')^{it/N}\Psi^{[r]}(\rho')^{-it/N}$.
By [charged tails §2](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**,

$$
 C_D^{-1}\|\Psi\|_2\le\|\Psi^{[w]}\|_2\le C_D\|\Psi\|_2,\qquad
 \|(\rho')^{-1/(2N)}\Psi^{[w]}\|_{2N/(N-1)}
       \le C_D\|\Psi\|_2 .
$$

Indeed the two unitaries cancel from both Schatten
norms. The real shift of an arc changes its separation
by at most $2D$. In its squared norm the energy tilt
is $e^{-2r E_{ij}}$, bounded in mean by that supplier
and bounded below by the reciprocal of the opposite
mean by Cauchy. The interval tilt is bounded above
and below pointwise. Parity is unchanged. The same
argument applies with $D+2$ for the shifted columns
used in [charged slice (3)–(4)](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**.
The inverse-power estimate and translation invariance
therefore give the same single-link tails on the
kinetic column $\Xi^{[w]}=U^\dagger\Psi^{[w]}$ by
charged tails (4), with $U$ the polar unitary.
This step does not commute the imaginary power through
the measured link. The moment argument of charged slice
§2 and the odd spatial cancellation of full energy §2
give $\|Y(w)\|_2\le C_D\|\Psi\|_2$.

For clarity, on an arc let $a$ be the real shifted
power on the left, so $a,1/2-a\ge\delta/4$ for large
$N$, with $\delta$ the separation fraction in charged
tails. For $u=\delta/8$ write the amplified matrix as

$$
 (\rho')^uY(w)(\rho')^{-u}
 =
 [(\rho')^u A(\rho')^{a/2}]
 (\rho')^{it/N}
 [(\rho')^{a/2}S(\rho')^{1/2-a-u}]
 (\rho')^{-it/N}
$$

where $S$ is the initial sheet in its actual order.
Schatten Hölder with reciprocal exponents $u+a/2$
and $1/2-a/2-u$ bounds its norm by $C_\delta$ by
[four currents §3](wilson_charged_four_dec13.md)
**ca18500ae322f6f0ae9d0fad9f754e265adbbd78**.
For parity use $u=1/4$ and
$(\rho')^{1/4}A(\rho')^{1/4}$ times the parity
projection, bounded in norm by
[sheet rosters (6)](../joint65_20261211/wilson_sheet_rosters_dec12.md)
**d30581f9540a39c22c960c63ff601bb0b2b3c38a**.
For the interval take $a_0=1/4-2/N$, $u=a_0$ and
the two factors of [charged orders (3)–(5)](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**.
Multiply the second factor entrywise by

$$
 \mathbf1_I(E_{kj})e^{(4-r)E_{kj}}\sqrt{1+e^{-N E_{kj}}} .
$$

On the fixed compact interval $I$ the total variation
including both jumps is at most $C_D e^{C_D N}$ by
the product rule for variation, using monotonicity
of the square root. Thus its Schatten four-norm costs
at most $C_D e^{C_D N}$ there. Place $(\rho')^{it/N}$
between the factors and $(\rho')^{-it/N}$ at the right,
as on an arc. This retains that bound and reconstructs
the amplified matrix with the same $u$ as in the real
case. On fixed direct sums use the respective bounds
on each component. In every case the factor on the
output entries with $E<-d$ is **at least** $e^{uNd}$.
Using the lower signal bound gives, for $d\ge C_D$,

$$
       \|\mathbf1_{\{E<-d\}}Y(w)\|_2
                  \le C_D e^{-cNd}\|\Psi\|_2 .                      \tag{3}
$$

## 3. Repeated links and growing powers

Take walks through length $H\ge1$ in the uncentered
row $W$, giving $W_H$, and let $L=K^{1/2}$. We estimate
$L^{-1}W_H L-LW_H L^{-1}$ on $\Xi^{[w]}$ and its
adjoint action on the same column. Fix one path piece.
For each touched link let $r_e$ bound the doubled
spin change, counting all fundamental matrix factors
with repetitions and twice each adjoint hop. Include
also links of derivatives with zero change. There
are at most $C H$ links and $\sum_{e\ {\rm touched}}r_e\le C H$.
Consequently the number of shift tuples is bounded by

$$
       \prod_{e\ {\rm touched}}(1+2r_e)
           \le 3^{\sum_{e\ {\rm touched}} r_e}\le e^{C H}.          \tag{4}
$$

It is essential here to count changes link by link.
For input labels $l_e$ put $M=\max_e l_e$ on this set,
zero on the empty set, and $Y_0=1+M/\sqrt\beta$.
The adjacent kinetic log bound of full energy §3 yields
for the log ratio $\Delta$ of the kinetic eigenvalues

$$
 \begin{aligned}
 |\Delta|&\le C H^2Y_0/\sqrt\beta,\\
 e^{|\Delta|/2}
   &\le [C(1+H/\beta+M/\beta)]^{C H}.
 \end{aligned}
$$

Indeed each of at most $CH$ adjacent steps is at a
label at most $M+CH$. Use the linear bound for the
first line and $\operatorname{arsinh}x\le\log(1+2x)$
for the second. The single scaled face or derivative
of full energy §3 costs at most $C(1+H)^C\sqrt\beta\,Y_0$.
Multiplying by $|\Delta|e^{|\Delta|/2}$ cancels this
$\sqrt\beta$. Thus the resulting block is bounded by

$$
       C(1+H)^C Y_0^2[C(1+H/\beta+M/\beta)]^{CH}.                    \tag{5}
$$

For the adjoint use its own input labels and the same
shift bounds. A derivative formerly on the input
can see a label at most $M+CH$, absorbed by the polynomial.
This argument also covers the separately centered adjoint
current by using its uncentered row as in full energy §3.

In the normalized squared kinetic column law we have,
for integer $q\ge1$,

$$
  \|Y_0\|_{L^8}\le C(1+H)^{1/8},
  \qquad \|M/\beta\|_{L^q}\le C+C(CH)^{1/q}q/\beta .
$$

The first bound follows by summing the eight-power
moments from charged tails (1). For the second use
$\Pr(M>y)\le CH e^{-c y}$ above a fixed multiple of
$\beta$ and bound the remaining integral by
$CH q\int_0^\infty y^{q-1}e^{-cy}dy=CH q!/c^q$ before
taking the root and dividing by $\beta$.
Take the exponent $CH$ in (5) rounded up to an integer
$m_H$ with $H\le m_H\le C'H$. Use Hölder on (5)
with $Y_0^2$ in $L^4$ and the other factor in $L^4$.
The preceding bound with $q=4m_H$ therefore gives
an $L^2$ cost at most

$$
          C(1+H)^{C}[C(1+H/\beta)]^{m_H}.
$$

For a fixed shift the inputs are orthogonal and the
outputs are orthogonal. Hence the $L^2$ cost is a norm
bound in units of $\|\Xi^{[w]}\|_2$. Sum over (4),
then over the absolutely summable path coefficients
at a base site. Finally sum the two squared norms for
the action and adjoint action. The anticommutator is
zero on disjoint supports. At each of at most $C(1+H)^3$
remaining displacements the absolute profile products
sum to at most one by Cauchy. This gives for either
norm in units of $\|\Psi\|_2$ the bound

$$
        C\exp[CH(1+\log(1+H/\beta))].
$$

In the one-transfer identity of full energy §4 this
bounds the positive tail in signal units by

$$
 C e^{-cH}+C e^{-d}
   + C\exp[-d/2+CH(1+\log(1+H/\beta))].
$$

For large $d$ take $H=\lfloor\epsilon d/(1+\log(1+d/\beta))\rfloor$
with $\epsilon<\min(1,1/(4C))$. The third exponent is
at most $-d/4$. Bounded $d$ uses §2. This proves (1).

## 4. Derivatives and sampling on the entire time interval

For $x\ge0$ put $g_\beta(x)=x/(1+\log(1+x/\beta))$.
This increasing function satisfies
$x\le 2g_\beta(x)(1+\log(1+g_\beta(x)/\beta))$.
Indeed for $b=1+\log(1+x/\beta)$ we have
$b\le1+\log(1+g_\beta(x)/\beta)+\log b$ and
$\log b\le b/2$.
By (1), the squared distribution of $g_\beta(E)$
on $E\ge0$ in signal units has a bounded exponential
moment with some fixed positive exponent, uniformly
on each strip. For integer $p\ge1$ use

$$
 1+\log(1+y/\beta)
     \le 1+\log(1+p/\beta)+y/p,\qquad y\ge0 .
$$

Thus on that half-axis the norm of $E^pY(w)$ in
signal units is at most $[C p(1+\log(1+p/\beta))]^p$.
In detail take $y=g_\beta(E)$ and use
$\|y^jY(w)\|_2/\|\Psi\|_2\le C^{j+1}j!$ at $j=p,2p$
on this half-axis, with $p^{-p}$ on the second term.
On the negative half-axis (3) gives a bounded
exponential moment even with the additional squared
factor $e^{2D|E|}$, once $N$ is sufficiently large
depending on $D$. Since $p^p\le e^p p!$, for $0\le s\le D$

$$
 \|E^p e^{-sE}Y(w)\|_2
  \le C_D^{p+1}p![1+\log(1+p/\beta)]^p\|\Psi\|_2
$$

on $|\operatorname{Re}w|\le D+2$. This includes $p=0$.
For each fixed $N$ large enough for this strip, apply
Cauchy's formula on the unit circle in $w$ about $-s$
as in full transport §2, first on finite compressions.
An order $j$ derivative costs $j!$. In the order $p$
product rule each binomial times $j!(p-j)!$ equals
$p!$. Absorb the $p+1$ terms into the constant to
prove (2) simultaneously for every $p$. The derivatives
exist in norm by the next-order bounds on the same strip.

Here is a uniform consequence on **any** fixed $[0,D]$.
Given $a>0$ there is a fixed $B_a$ such that for
$n=\lceil B_a\beta\rceil$ use the $n$ times

$$
 s_j=\frac D2\left(1+\cos\frac{(2j+1)\pi}{2n}\right),
                      \qquad 0\le j<n .
$$

Let $I_nF$ be the polynomial of degree less than $n$
interpolating the full values $F(s_j)$. For every
fixed integer $p\ge0$, for all sufficiently large $N$,

$$
 \boxed{\displaystyle
  \sup_{0\le s\le D}\|\partial_s^p(F-I_nF)(s)\|_2
             \le N^{-a}\|\Psi\|_2 .}                                  \tag{6}
$$

First take $E\le M\beta$ with $M>0$ fixed. On
$|s|\le 2(D+1)$ the compressed function is holomorphic,
bounded by $C_{D,M}e^{2(D+1)M\beta}\|\Psi\|_2$ by
§2 and (3), using a larger strip. Holomorphy follows
on finite compressions and then in norm by the locally
bounded squared sum, or by Cauchy on a larger disk.
The Taylor polynomial of degree $n-1$ at zero thus
has error at most $2C_{D,M}2^{-n}e^{2(D+1)M\beta}\|\Psi\|_2$
on $|s|\le D+1$, and at most $p!$ times that bound
for derivatives on $[0,D]$. On the omitted $E>M\beta$
the error from using zero for each fixed derivative
on $[0,D]$ is at most

$$
 C_{D,p}\exp[-c M\beta/(2(1+\log(1+M)))]\|\Psi\|_2 .
$$

Indeed apply Cauchy on the incoming shift and Cauchy–Schwarz
in the squared spectral sum to (1) and the moment bound
through order $2p$. Choose $M$ then $B_a$ so both errors
are $O_{D,p}(N^{-a-2})$ in relative norm. This is possible
by the positive lower bound on $\beta/\log N$.

On $[0,D]$ the interpolant of data of maximal norm $b$
has norm at most $2nb$. In the coordinate $2s/D-1=\cos t$,
expand in $\cos jt$ for $0\le j<n$. The discrete cosine
columns are orthogonal with squared norms $n,n/2,\ldots,n/2$
by summing the geometric progressions at the indicated
nodes. Each coefficient has norm at most $2b$.
The derivative of order $p$ costs a further factor at
most $(2n^2/D)^p$ by the scalar Markov polynomial
inequality applied successively to each unit vector
pairing. Equivalently one can use
$\sin(jt)/\sin t=\sum_{\substack{0\le k<j\\{\rm frequencies}}}
 e^{i(j-1-2k)t}$ to expand each differentiated cosine
in cosines with absolute coefficient sum at most $j^2$
before the factor $2/D$. Apply this estimate to the
errors at the nodes, since interpolation fixes the
Taylor polynomial. The loss $2n(2n^2/D)^p$ is absorbed
by $N^2$, proving (6). No energy restriction is needed
on the samples or the result.

Equation (6) concerns bounded shifts of an additional
current in units of the measured signal. It does not
determine the first electric and magnetic strengths at
the macroscopic separation or a regular physical mass root.

[Exact checks](check_wilson_growing_time_orders_dec14.py)
test link multiplicities, weighted shifts, moment costs,
the complex placements and simultaneous derivative recovery.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
