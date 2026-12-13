# Removing several physical mass marks and comparing the remaining gauge law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18. Input main
**d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and tests,
13 December 2026, Los Angeles.

## 1. A positive comparison through zero marks

Keep the [adjacent-count conventions and trace bound (4)](overlap_adjacent_counts_dec13.md)
**c325d380806401cabe2d798b04bd8e2afb7a19ce** and use only its $p=2$
transport estimate. The thermal adjoint half overlap $D$ has periodic
links and spatial spin, antiperiodic temporal spin, smooth gauge collar
$d\mu_\beta$ and positive Majorana exponent. Take $N=32\cdot3^i$,
$V=N^4$ and $\beta/\log N$ in a fixed compact positive interval.
The complete [coefficient law](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
at mark count $j$ gives links $U$ and a set $S$ of $j$ quartets
with joint probability

$$
 d\pi_j(U,S)=\frac{d\mu_\beta}{P_{2j}}
       \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i .
$$

Here $v_i$ are the squared singular values of $D$ once per quartet,
and $P_{2j}$ is the coefficient of $m^{2j}$ in the physical
partition function at $D_m=D+m(1-D)$. Use a common measurable
ordering of the eigenvalues, with exchangeable labels inside ties.
The full polynomial follows from the actual untwisted index and
[spectral factorization](spectral_mass.md). As in the adjacent
proof, the November [polar identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
use the nonzero real spectrum of the safe Hermitian kernel. Its
spectral sign squares to one, and unitarity of twice the overlap
minus one gives $|D_m|^2=|D|^2+m^2(1-|D|^2)$. Thus a zero quartet
must be marked. The comparison below uses the original gauge
integration and the full list of spectral values.

Take integers $j\ge0$, $k\ge1$ with $j+k\le j_{\rm f}(1/2)$.
Here $j_{\rm f}(h)$ is the free mean number of marks at mass $h$.
For $\beta^{-1/3}\le h\le1/2$ define
$$
 w_i=\frac{1-v_i}{v_i+h^2(1-v_i)},\quad
 d_i=\frac{v_i}{v_i+h^2(1-v_i)},\quad
 c_N(h)=\frac{j_{\rm f}(h)}{Vh^2},\quad
 E_k=k\left[\frac1{\beta h}+\frac{j+k}{Vh^2}\right].
$$

Draw from $\pi_{j+k}$. Choose $k$ of its marked labels uniformly
without replacement. Independently accept each chosen label $i$
with probability $d_i$. On joint success erase those $k$ labels
from the mark list. Write $b_{j,k}$ for the probability of joint
success and $\rho_{j,k}$ for the law of the links and remaining
labels conditional on success. All $d_i$ are bounded by one.
The full experiment also has a failure law. In particular there
is no deletion of a zero mode from the field integral.

There are constants $C,c>0$ independent of $j,k,h,N$ such that for
$E_k\le c$ and sufficiently large $N$,

$$
 \boxed{\displaystyle
  \left|\frac{(j+k)!\,P_{2j+2k}\,b_{j,k}}
       {j!\,P_{2j}\,[V c_N(h)]^k}-1\right|
    +\|\rho_{j,k}-\pi_j\|_{\rm TV}\le C E_k .}                     \tag{1}
$$

The distance is half the total absolute difference, on the joint
space of the original fields and remaining labels. No lower bound
on the success probability is assumed. For fixed $h=1/2$ one may
take $j=0$ and every $k=o(\beta)$. The law on success converges in
total variation to the physical vacuum, even though the input may
charge vacuum-null configurations. For $h=\beta^{-1/3}$ one may
replace $c_N(h)$ by the free massless susceptibility per volume
$\alpha_N$ with additional error $Ck\beta^{-2/3}(1+\log\beta)$
when that quantity is small. This covers
$k=o(\beta^{2/3}/(1+\log\beta))$ at $j=0$.

## 2. Proof with the exceptional gauges included

Use $e_k(w_{S^c})$ for the sum of products of $k$ different
weights $w_i$ with indices outside $S$. At every eigenvalue
including zero and one,
$(1-v_i)d_i=v_i w_i$. For a proposed remaining set $S$, sum over
all its supersets with $k$ extra labels. This gives the undivided
success identity

$$
 b_{j,k}\,d\rho_{j,k}=
   \frac{P_{2j}}{\binom{j+k}{k}P_{2j+2k}}e_k(w_{S^c})\,d\pi_j .
                                                                    \tag{2}
$$

It is valid as an identity of finite measures even before proving
positive success probability. In particular it does not use
a ratio of two conditional densities on a vacuum-null fiber.

With $q=\beta^{-2/5}$, equation (4) of the adjacent proof gives
outside a set of $\pi_j$ probability at most $e^{-Vq^2/3}$,

$$
 \left|\frac1V\sum_i w_i-c_N(h)\right|
     \le C\left(\frac1{\beta h}+\frac{q^4}{h^2}\right)
     \le \frac{C'}{\beta h}.
$$

Indeed $\beta q^4/h\le\beta^{-4/15}$.
The free count estimates give $0<c_0\le c_N(h)\le C_0$.
At each step of forming an ordered tuple of distinct labels,
at most $j+k-1$ weights are unavailable, each bounded by
$h^{-2}$. Thus, with
$D=C''[(\beta h)^{-1}+(j+k)/(Vh^2)]$ for a sufficiently large
fixed constant, on this good set

$$
 (1-D)^k \le X:=\frac{k!\,e_k(w_{S^c})}{[V c_N(h)]^k}
                         \le (1+D)^k .
$$

This follows by extending every partial tuple by one label
and bounding the total weight of its possible extensions.
Take $c$ small so $kD\le1/4$. Then $|X-1|\le 2kD$.
On all other fields $0\le X\le(3/(c_0 h^2))^k$ by counting
ordered tuples. Since $k\le c\beta h\le\beta$ and
$|\log h|\le\log\beta$, this crude bound times the exceptional
probability is at most $\exp(-Vq^2/4)$ eventually, smaller
than $E_k$. Hence $\mathbb E_{\pi_j}|X-1|\le C E_k$.
The integral in (2) is strictly positive for small $c$.
Normalization gives $d\rho_{j,k}/d\pi_j=X/\mathbb E_{\pi_j}X$.
Taking mass and then variation in (2) proves (1).

Finally $0\le\alpha_N-c_N(h)\le C h^2(1+|\log h|)$.
Indeed the loss from the free value $a=(1-v)/v$ is
$h^2a^2/(1+h^2a)\le\min(a,h^2a^2)$. With at most $C Vt^4$
free slots below singular value $t$, dyadic summation below
$h$ costs $C Vh^2$ and every dyadic shell above $h$ costs
$C Vh^2$. Divide by $V$ and telescope the power $k$, using
$c_N(h)\ge c_0$, to obtain the stated replacement.

## 3. The first marked quartet and the missing probability

Set $h=\beta^{-1/3}$, $j=0$, $k=1$. If $i$ is the actual single
mark under $\pi_1$, (1) gives

$$
 \left|\frac{P_2}{V P_0}\mathbb E_{\pi_1}
       \frac{v_i}{v_i+\beta^{-2/3}(1-v_i)}
                 -\alpha_N\right|
        \le C\beta^{-2/3}(1+\log\beta).                            \tag{3}
$$

Consequently the physical susceptibility is bounded if and only if
there exist fixed $a,b>0$ with
$\Pr_{\pi_1}(v_i\ge a\beta^{-2/3})\ge b$ eventually.
Indeed $d_i\ge a/(1+a)$ on this event. Conversely a lower
bound $d_*>0$ on the mean gives probability at least $d_*/2$
that $d_i\ge d_*/2$, which implies $v_i\ge (d_*/2)h^2$
by solving for $v_i$. The same argument at fixed $h=1/2$
gives a test with a fixed positive spectral threshold.
Neither lower probability is proved here. For instance, a
forced mark on a field of nullity four has success probability
zero and contributes to the original $P_2$ in (3). For any
bounded gauge reading the full input expectation remains the
sum of the success and failure expectations weighted by their
actual probabilities. No conclusion about charged terminal
saturation follows just from the successful comparison.

[Exact tests](check_overlap_mark_erasure_dec13.py) verify (2),
including null fields, tuple bounds and the threshold implications.
No scientific grade changes.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
