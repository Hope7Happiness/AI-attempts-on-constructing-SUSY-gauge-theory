# Comparing positive and zero masses through the same open-slab integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use [frequency pressure (1)–(2)](overlap_frequency_pressure_dec20.md)
at **1fc35a33be5f7e5fa747255df7fae65f76a94219**,
with $0\le\beta\le N$, three spatial periods $N$, $A=N^3$,
thermal period $n$, $V=nA$ and $N,n$ even and at least four.
Keep the original positive one-Majorana weight and gauge law.
The common shift cancels from the ratios. For every $t\ge1$,
$$
 \boxed{\displaystyle
     0\le\log\frac{\widehat Z_{n,e^{-t}}}{\widehat Z_{n,0}}
                 \le C\left[A+V\frac{1+\log t}{t}\right].}          \tag{1}
$$
The surface term has an absolute constant. We first prove a
bound by $C A$ alone at $n=2k$, $t\ge C_1 k(1+\log k)$,
without a restriction on the relative sizes of $k$ and $N$.

## 1. The entire upper tail on a reflected half

For a given half $X$ of length $k$ write
$x_i=\log^+(1/\sigma_i(b_{X,0}))$ on its finite-slice-cost set.
All singular slots are counted with complex multiplicity.
For $u\ge C_2 k$ the proof of [trim §2](overlap_frequency_trim_dec20.md)
with an arbitrary spatial threshold gives
$$
    \#\{i:x_i>u\}
      \le C k^2(1+A e^{-c u/k}),\qquad
                    \max_i x_i\le C_3(k+S_X).                       \tag{2}
$$
Indeed for a threshold $e^{-v}$, $v\ge1$, use time $e^v$
in the spatial heat estimate. The number per slice is at
most $C(1+A e^{-3v/2})$. Removing their projections at every
Wilson power up to $2k$ costs at most $C k^2(1+A e^{-3v/2})$.
On the remaining subspace propagation costs $e^v$ per
Laplacian inversion, giving a singular lower bound
$e^{-C k(1+v)}$ as in trim §2. Choose $v=u/(2C k)$ after
fixing $C$ and increasing $C_2$. The second assertion is
[link (3)](overlap_cut_observation_dec19.md).

For every $0\le m\le1$ use the **full** probability on
the period $2k$ at mass $m$. Then
$$
 \boxed{\displaystyle
   \mathbb E_{2k,m}\sum_{i\ {\rm slots}}(x_i-u)_+\le C A
        \quad\big(u\ge C_4 k(1+\log k)\big).}                       \tag{3}
$$
Here $y_+=\max(0,y)$. Integrating (2) bounds the sum by
$$
           C A k^3 e^{-c u/k}
                    +C k^2[C_3(k+S_X)-u]_+ .
$$
The first term is at most $C A$ for large $C_4$. If
$k\le\sqrt N$, [offsets (1)](overlap_frequency_offsets_dec20.md)
bounds the expectation of the second by
$C k^3(1+\log N)\le C A$. For larger $k$ we have
$\log N\le2\log k$. By offsets §1, using the unweighted
Haar exponential bound and the reciprocal shifted vacuum,
$$
 \mathbb E_{2k,m}\exp(c' A S_X)
                          \le \exp[C k A(1+\log N)] .
$$
For large $C_4$ the expectation of the positive part in
brackets is at most
$C A^{-1}\exp[-c'' A u]$ by integrating the exponential
Markov bound. This proves (3).

## 2. The weighted response at the other mass

Now set $m=e^{-t}$. We prove, for $t\ge C_1 k(1+\log k)$,
$$
 \mathbb E_{2k,m}\left[
       \log\frac{p_{XX,m}}{p_{XX,0}}
            +\|\Lambda(W_{X,0}-W_{X,m})\|_1\right]\le C A .         \tag{4}
$$
Suppress $X$ on the matrices. By the two identical singular
lists of the reflected double and
$\sigma_i(D_m)^2=m^2+(1-m^2)\sigma_i(D)^2$ in
[thermal descent §1](overlap_thermal_descent_dec20.md),
$$
      \sigma_i(b_m)^2=4m^2+(1-m^2)\sigma_i(b_0)^2
                          \ge \sigma_i(b_0)^2
$$
in increasing order. Thus the log determinant ratio is a sum
of nonnegative terms bounded by $\log(1+2 e^{x_i-t})$.
For $x_i\le t/2$ each costs at most $2e^{-t/2}$.
For $x_i>t/2$ it costs at most $C(x_i-t/4)_+$ when $t\ge4$,
by $\log(1+2e^{x_i-t})\le\log3+(x_i-t)_+$.
Use (3) and the $12Ak$ slots.

With $T=T_X$ the **unscaled** row, use
$b_m=(1-m)b_0+2m\Gamma$ in the exact order
$$
       Y=W_{X,0}-W_{X,m}
           =2m T^\dagger b_0^{-1}\Gamma b_m^{-1}T .
$$
In particular $\|Y\|\le2$ by the two contraction bounds.
For integer $j\ge0$ let $P_j$ be the Fourier projection
of trim §3, with $P_0=0$ here. We have
$$
  \|(1-P_j)Y\|_1\le
       C\#\{i:x_i>\epsilon(t+j)\}+C A e^{-c(t+j)}                  \tag{5}
$$
for some absolute $0<\epsilon<1/4$. In each inverse retain
only slots of norm at most $e^{\epsilon(t+j)}$. The two
discarded parts together cost at most twice the displayed
count in rank, by first replacing the left inverse and then
the right. The retained product costs trace norm
$C A e^{-t-c'j+2\epsilon(t+j)}$ by the two Hilbert–Schmidt
estimates in trim §3. Choose $2\epsilon<c'$. Rank
interlacing with the norm bound two proves (5).

Below frequency one use (5) at zero. On frequencies of
absolute value in $(j,2j]$ for $j=1,2,4,\ldots$, use (5)
with the additional factor $C j^{1/8}$. The geometric sum
of these factors for a given counted slot, including the
initial term, is bounded by
$$
             C_\epsilon(1+x_i)^{1/8}
                     \mathbf1_{\{x_i>\epsilon t\}}
                    \le C'_\epsilon(x_i-\epsilon t/2)_+
                    \quad(t\ge 2/\epsilon).
$$
Summing (5) therefore costs in expectation at most $C A$
by (3) for sufficiently large $C_1$. This proves (4)
without assuming closeness of the two inverses in operator norm.

## 3. Physical comparison

Use the proof of [frequency pressure (2)](overlap_frequency_pressure_dec20.md)
on the two halves. Under $\mathbb E_{2k,m}$ take
$$
 R_0=\log\frac{\sqrt{p_{XX,0}p_{X'X',0}}}{p_m},
$$
where $X'$ is the other half. At the same mass $m$ in both
numerator factors the expected log is at least $-C A$ by
the upper determinant comparison there. By (4) it remains
at least $-C A$ at zero in those factors. Also (4) and
frequency pressure (1) imply
$\mathbb E_{2k,m} h_{X,0}\le C A$ and likewise for $X'$.
The expected end face cost remains at most $C A$ by offsets (1).
Cancel the full $p_m$ against $e^{R_0}$, retaining the damping
at mass zero on each half. Frequency gauge (2) and Jensen give
$$
        -C A\le 2\log J_{k,0}-\log\widehat Z_{2k,m}+C A .
$$
Frequency gauge (1) at zero now bounds the log partition
ratio by $C A$ as asserted. The lower bound follows from
the overlap circle at fixed links.

For general $n$ and sufficiently large $t$, take
$k=\lfloor t/[2C_1(1+\log t)]\rfloor\ge2$, increasing
$C_1$ to at least one. The preceding comparison at $2k$
and frequency pressure (1) give
$$
  0\le\widehat P_N^{\rm time}(e^{-t},\beta)
       -\widehat P_N^{\rm time}(0,\beta)\le C/k
                   \le C'(1+\log t)/t .
$$
Return to period $n$ at the two masses by frequency pressure
(1), proving (1). On the remaining bounded $t$ interval
use $p_m\le1$ and offsets (2) divided by its vacuum lower
bound to get $C V$. No normalization at a positive mass
has replaced the required zero-mass denominator.

The [exact checks](check_overlap_frequency_mass_dec20.py)
test the two masses in noncommuting order, the rank cutoff,
both ranges of spatial sizes and the length transfer.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
