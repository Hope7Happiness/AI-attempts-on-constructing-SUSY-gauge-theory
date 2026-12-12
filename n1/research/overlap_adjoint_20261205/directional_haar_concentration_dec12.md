# Concentration under independent vertex rotations in one link direction

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **86ea1af8b6b3bb87bd4ff701d84d06848e14303d**.
File scope [overlap_adjoint_20261205](./).

## 1. Translation average for arbitrary tests

The [positive-mass logarithm](terminal_link_vanishing_mass.md)
does not cover the physical massless vacuum. The first missing
estimate here is a pure probability tail strong enough to
absorb [the actual clipped second moment (2)](../joint65_20261211/joint_pressure_integral_dec12.md).
We keep all fine plaquettes, including the [convolution collar](gauge_weight.md).

Use the pure gauge probability $\mathbb P_{\rm g}=d\mu_\beta/Z_{\rm g}$
on the periodic $N^4=V$ fine sites. Use a spacing $b$ dividing
$N$ and $n=N/b\ge2$. In a fixed direction $\mu$ take a nonempty
set of distinct positive edges on the period-$n$ grid. Their
endpoints form a set of $v$ vertices, in coarse coordinates.
At fine origin $x$ write $W_x$ for the list of their
[straight fundamental products](uv20_exact_blocking.md)
of length $b$, starting at $x+bY$ for each initial vertex $Y$.
Write $U_{\ne\mu}$ for **all** fine links in the three other
directions. For each $x$ independently choose any real Borel
function $f_x(W,U_{\ne\mu})$ of modulus at most one.
They need no common modulus of continuity.

Write $A_\mu f_x$ for its average with a separate normalized
Haar $SU(2)$ matrix $g_Y$ at each endpoint, acting only on
the indicated list by

$$
     W_{YZ}\longmapsto g_Y^{-1}W_{YZ}g_Z,\qquad Z=Y+\hat\mu .
$$

With $\hat\mu$ the positive coordinate step, put

$$
 \begin{aligned}
 F_x&=(f_x-A_\mu f_x)(W_x,U_{\ne\mu}),\\
 \overline F&=V^{-1}\sum_{x\ \mathrm{fine\ origins}}F_x,\qquad
 d=\min(v^2,n^4).
 \end{aligned}
$$

There are absolute positive constants $C,c$ such that for
$\beta$ sufficiently large and $b\ge C\beta\log(2v)$,

$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\left\{|\overline F|>C v/\beta+C e^{-c b/(\beta\log(2v))}+u\right\}
 \le C\exp\left[-\frac{c V u^2}{d\,\beta\log(2v)}\right],
 \qquad 0<u\le2 .}                                                    \tag{1}
$$

Only the pure reference is used in this estimate. The
conditioning below never assumes a conditional product law
for the fermion integral.

## 2. A Haar component in a product of eligible links

For a set of parallel fine links sharing no plaquette, fix
every remaining link. On almost every such fiber the pure
conditional densities are independent. Use the
[eligible link estimate](terminal_link_haar_limit.md#eligible-one-link-integrals).
The six staple centers at each selected link are fixed.
Eligibility means that their pairwise fundamental chords are
at most $2\delta$ for a fixed sufficiently small $\delta>0$.
If eligibility fails, some incident plaquette of the realized
field has chord greater than $\delta$. Every eligible marginal
contains a fixed positive fraction of a translate of the Haar
ball in class angle $h=\beta^{-1/2}$.

We need a lower bound by Haar as measures, uniformly for an
entire product. For the central ball let $a_l$ be its real
Fourier multiplier on the irreducible representation of
dimension $l\ge2$. The [central-ball argument](terminal_link_haar_limit.md#mixing-a-central-ball-on-su2)
gives, for a sufficiently large fixed $A$,

$$
 \begin{aligned}
 |a_l|&\le1-c l^2h^2 &&(2\le l\le A/h),\\
 |a_l|&\le A/(2lh) &&(l>A/h).
 \end{aligned}                                                       \tag{2}
$$

Indeed on $h/(2A)\le\theta\le h/A$ the normalized character
is the average of cosines with arguments of modulus at most
one. The mean square of the integer weights is $(l^2-1)/3$.
This interval has fixed positive radial mass and the absolute
value is at most one elsewhere. For the other range integrate
$|\sin(l\theta)|\sin\theta/l$ and divide by
$\int_0^h\sin^2\theta\,d\theta$.

For $s\ge C\beta$ independent ball factors, their convolution
has a continuous density differing from one in sup norm by at
most

$$
 \sum_{\substack{l\ge2\\ \mathrm{irreps}}}l^2|a_l|^s
 \le C e^{-c s/\beta}+ C h^{-3}2^{-s}
 \le C' e^{-c' s/\beta}.
$$

Here irreps counts the inequivalent irreducible representations
once each. The estimate follows by summing the Gaussian bound
at $s/\beta\ge1$, and comparing the decreasing tail
$l^{2-s}$ with its integral from $A/h$, allowing its first
term. The absolutely uniform character series has the claimed
law by the orthogonality and completeness of the matrix
coefficients. Other independent factors and translations
preserve the lower bound by centrality and Haar invariance.

In a piece of length $q\ge C\beta$ with at least half the
links eligible, the number of ball factors is at least $c q$
except with probability at most $e^{-c q}$ by the independent
mixture choices and the binomial lower tail. Consequently
the law of the product dominates
$(1-C e^{-c q/\beta})$ times Haar. For $v$ disjoint such
pieces with the stated conditional independence, the vector
of products dominates $(1-C v e^{-c q/\beta})$ times
product Haar. Take

$$
  \ell=\lceil C_0\beta\log(2v)\rceil,\qquad
  k=\lfloor b/(3\ell)\rfloor
$$

so that the last coefficient is at least $3/4$ for
$q=\ell$. Increase the lower bound on $b$ to ensure
$k\ge8$ and $k\ell\ge b/4$.

## 3. One translated grid with fixed transverse links

Select the length-$b$ positive $\mu$-segment at **each**
of the $v$ vertices, including final vertices with no outgoing
edge in the test. Distinct such segments share no plaquette.
They can be adjacent on the same line. We may simultaneously
select more segments outside this list if they share no
plaquette and use none of these links. Freeze the unselected
links. The argument in this section concerns one list only.

Let $P_Y(s)$ be the ordered prefix of length $s$ along the
segment at $Y$, with empty product one. At longitudinal shift
$s$, $0\le s\le b$, direct cancellation gives

$$
   (W_{x+s\hat\mu})_{YZ}
          = P_Y(s)^{-1}(W_x)_{YZ}P_Z(s).                             \tag{3}
$$

In particular every transported test uses just this list
of segments and the fixed transverse links, even across the
periodic seam. Its starting links $W_x$ contain the very
prefixes being tested.

Split off the first $3k$ consecutive pieces of length $\ell$
on every segment. At an index $j$ the pieces are good if
each of the $v$ pieces there has at least half eligible links.
This is determined by the complement. Let $B_x$ count
ineligible links in the full list. If $B_x>b/32$, discard
all $k$ tests at $s=j\ell$, $k<j\le2k$. Otherwise discard
only those with bad index. Let $S_x$ denote the sum of the
retained $F_{x+j\ell\hat\mu}$. Then

$$
 \left|S_x-\sum_{\substack{k< j\le 2k\\\mathrm{shifts}}}
                    F_{x+j\ell\hat\mu}\right|
                   \le C k B_x/b .                                  \tag{4}
$$

Indeed at most $2B_x/\ell$ indices can be bad. When any
tests are retained, at least $k/2$ indices in each of the first and last thirds
of these $3k$ indices are good.

Each good vector increment in the first and last thirds can
be drawn as a fresh product Haar vector with probability
$3/4$, independently across pieces, using the residual
probability law otherwise. Except on an event of probability
at most $2\cdot4^{-k/2}$, at least one such draw occurs in
**each** of these two thirds. Conditional just on this success,
the vector of full length-$b$ products is product Haar and
independent of all increments through the middle third.
In fact given the flags and every other increment, multiplication
on both sides preserves the last Haar draw. Moreover the
prefix at time $k\ell$ is product Haar independent of the
middle increments by the first draw. This allows Borel tests
of the original $W_x$ in (3).

On success fix $W_x$ as well. The middle prefix vectors
start at product Haar and evolve by the original independent
right increments. At successive retained indices the transition
has a $3/4$ component of product Haar, since the last increment
has it, and preserves product Haar. At retained index $j$ the
summand is a function of that prefix vector with modulus at
most two and **zero Haar mean**, by (3) and the defining
vertex integral, including for cycles.
Revealing the retained states in order, the martingale of
conditional expectations of the sum has differences of
conditional range length at most

$$
         4\sum_{\substack{i\ge0\\\mathrm{future\ lags}}}4^{-i}
                =16/3 .
$$

Indeed two possible present states give future expectations
differing by at most $4(1/4)^i$ at lag $i$. For a centered
variable of range length $a$, the second derivative of its
log moment generating function is the tilted variance, at
most $a^2/4$ by comparison with the midpoint. Integrating
twice and iterating conditionally gives the moment bound
$\exp(k(16/3)^2t^2/8)$ on success. On failure use
$|S_x|\le2k$. For $|t|\le t_0$ with fixed sufficiently
small $t_0>0$ the extra cost above the successful bound
is at most $2\cdot4^{-k/2}(e^{2k|t|}-1)\le Ck|t|e^{-ck}$.
Thus

$$
       \mathbb E_{\rm g}[e^{t S_x}\mid\text{unselected links}]
               \le \exp(C k|t|e^{-ck}+Ck t^2).                      \tag{5}
$$

This holds also when all tests are discarded.

## 4. Disjoint lists and the discarded cost

Pack translates of this list greedily in the fine torus.
Forbid a shared link or a shared plaquette. The forbidden
differences of two origins are contained in the sums of

* $b(Y-Z)$ for two listed vertices, with at most $d$ distinct
  values,
* a multiple of $\hat\mu$ from $-(b-1)$ to $b-1$,
* zero or a single signed transverse step.

This gives a packing $\mathcal P$ of size $p\ge cV/(b d)$.
On any translate of the packing, freeze the common complement.
Then (5) multiplies since the lists are disjoint, conditionally
independent, and no test uses a $\mu$-link in any other list.
The individual good indices are computed from exactly the
same staples as before. Take the arithmetic mean over all
translations of the packing and use Jensen for the exponential.
Each origin occurs $p$ times, giving

$$
   \mathbb E_{\rm g}
       \exp\left(\frac{t p}{V}\sum_{x\ \mathrm{origins}}S_x\right)
                 \le \exp(Cpk|t|e^{-ck}+Cpk t^2).                   \tag{6}
$$

For a fine face $f$ let $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.
Write $E$ for their sum, with each unoriented face counted once.
Every ineligible link has some incident $E_f>\delta^2/2$.
Every fixed positive $\mu$-link occurs in $vb$ of the translated
lists, counting appearances. Therefore

$$
  \sum_{x\ \mathrm{origins}} B_x \le C v b E,\qquad
  \left|\overline F-\frac1{kV}\sum_{x\ \mathrm{origins}}S_x\right|
            \le C v E/V .                                           \tag{7}
$$

The second bound uses (4) and the bijection $x\mapsto x+j\ell\hat\mu$
for each shift, without translating the functions back.
By the [pure all-face estimate (3)](../joint65_20261211/overlap_physical_tails_dec12.md),
$\mathbb E_{\rm g}e^{\beta E/4}\le 2^{9V/2}$.
Hence $E/V\le C/\beta$ except with probability at most
$e^{-V}$. In (6) take $t$ of either sign with $|t|=c_0 u$,
$c_0$ sufficiently small. This bounds the probability of
$|\sum_{x\ \mathrm{origins}} S_x|/(kV)>C e^{-ck}+u$ by $2e^{-c p k u^2}$.
Since $pk\ge c V/(d\beta\log(2v))$, (7) proves (1).

The [finite checker](check_directional_haar_concentration_dec12.py)
tests the noncommuting shift, periodic packing, missed-index
counts, conditional Haar refresh and oscillation factors.
These checks do not integrate the physical measure.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
