# A Gaussian estimate for the difference of two path averages

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap. Common gauge input and
[Wilson application #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270).
C14 and C18 at B08.5, D01. Li Botao, operator. OpenAI Codex GPT-6
/root, 20 December 2026 UTC. Prior results at
**3b406b13ce754b73f3da17b249a471f61a8f1258**.

## 1. A single gap

Use periodic $SU(2)$ links on side $N$, $V=N^4$, $\beta=4/g^2$,
$\beta/\log N$ in a fixed compact positive interval and
$\ell=1+\log\beta$. In either pure probability of
[joint strips §§1–2](../joint65_20261211/joint_strip_law_dec12.md)
the crossing kernel on one bond in temporal gauge is
$$
 k(X,Y)=e^{-\beta|X-Y|^2/2}w(X^{-1}Y)/w(1).
$$
Here $X,Y$ are unit quaternions with Euclidean chord, $w=1$ for
Wilson and $w$ is the [original collar](gauge_weight.md) on
overlap. The ratio is a Gram kernel of unit vectors and is
pointwise nonnegative. We also treat the full all-antiperiodic
Wilson probability at $\beta^{-1}\le m\le1/2592$ of
[positive seam (4)](../november_majorana_transfer_20261201/wilson_line_cuts_dec19.md),
with negative Majorana exponent and charge divisor $\operatorname{Pf}(C)$.
The overlap probability in this calculation is pure.

On a transverse slice let $X$ now denote its full link list.
Take a probability on paths $\gamma$ between two fixed vertices,
each using at most $d\ge1$ bonds and using no unoriented bond
twice. Let $F(X)$ be the average of the ordered fundamental
products. Let $f$ be any signed real coordinate of $F$. Extend
this **polynomial** to complex coordinates, reversing a bond
by negation of the three imaginary quaternion coordinates.
Write $\pi_e$ for the probability of using bond $e$ and
$$
 H=\sum_{e\ {\rm bonds}}\pi_e^2
   =\mathbb E_{\gamma,\gamma'}|\gamma\cap\gamma'|
$$
with independent paths, counting common unoriented bonds.

For sufficiently small fixed $c>0$ take $d\le c\beta$ and
$|t|\le c\beta/d$. Put $n=\lceil32(1+|t|)\rceil$,
$p_n(x)=\sum_{\substack{0\le j\le n\\{\rm Taylor\ terms}}}x^j/j!$
and $P(X)=p_n(tf(X))$. For independent standard circular complex
Gaussians $Z$ in all real coordinate slots, with
$\mathbb E|Z_i|^2=1$, we claim
$$
 \boxed{\quad
 \tfrac12 e^{tf(X)}\le P(X)\le2e^{tf(X)},\qquad
 \frac{\mathbb E|P(X+Z/\sqrt\beta)|^2}{P(X)^2}
                  \le \exp(C t^2 H/\beta).\quad}                   \tag{1}
$$

Indeed write $\Delta=f(X+Z/\sqrt\beta)-f(X)$ by homogeneous
degrees $R_r$ in $Z$, $1\le r\le d$. For a set $S$ of $r$ bonds,
a fixed choice of coordinate at each replaces the participating
links by signed basis quaternions in the path. The new product
has norm one. Distinct monomials are orthogonal and each has
squared norm one. Thus
$$
 \begin{aligned}
 \|R_r\|_2^2
 &\le(4/\beta)^r
    \sum_{\substack{|S|=r\\{\rm bond\ sets}}}
                         \Pr(S\subset\gamma)^2\\
 &=(4/\beta)^r\mathbb E_{\gamma,\gamma'}
                    {|\gamma\cap\gamma'|\choose r}
 \le (4/\beta)^r H d^{r-1}/r! .
 \end{aligned}
$$
For a degree $r$ holomorphic homogeneous polynomial with symmetric
coefficient tensor, its Gaussian norm squared is $r!$ times
the squared tensor norm, by the coordinate moments
$\mathbb E\bar Z_i^k Z_i^l=\delta_{kl}k!$. Taking the $j$th
power symmetrizes $j$ tensor copies, a contraction. Hence
$$
 \|R_r\|_{2j}^{2j}\le\frac{(jr)!}{(r!)^j}\|R_r\|_2^{2j}
                 \le j^{jr}\|R_r\|_2^{2j}.
$$
The last inequality counts words in $j$ letters. With $c$ small,
$4nd/\beta\le1$. Summing the norm estimates gives
$\|\Delta\|_{2j}\le C\sqrt{jH/\beta}$ for $1\le j\le n$.

For $|x|\le |t|$ and $k\ge n/2$, the relative Taylor error
is at most $e^{2|t|}(e|t|/(k+1))^{k+1}\le1/2$. For $j>n/2$ use
$|p_{n-j}(x)|\le e^{|t|}$. Together
$|p_{n-j}(x)|/p_n(x)\le C^j$ for $1\le j\le n$. Expanding at
$x=tf(X)$, with $u=|t|\sqrt{H/\beta}$,
$$
 \begin{aligned}
 \left\|\frac{P(X+Z/\sqrt\beta)}{P(X)}-1\right\|_2
 &\le \sum_{\substack{1\le j\le n\\{\rm Taylor\ terms}}}
                      (Cu\sqrt j)^j/j!
 \le C' u e^{C'u^2}.
 \end{aligned}
$$
For the last inequality use $j^j\le e^j j!$, then Cauchy–Schwarz
with weights $2^{-j}$ on the series starting at one. The difference
has mean zero by holomorphy. Squaring and adding one gives (1).

## 2. A ratio which cancels at every interior slice

With Gaussian inner product conjugate linear in slot one put
$$
 u_X(z)=\exp(\sqrt\beta X\cdot z-\beta |X|^2/2),\qquad
 v_X(z)=u_X(z)P(z/\sqrt\beta)/P(X).
$$
The dot here is the Euclidean bilinear pairing extended to complex
coordinates. Tensor both vectors with the same full collar vector
at $X$. Write $K(X,Y)$ for the product of the original $k$ over
bonds. Then
$$
 \begin{aligned}
 \langle u_X,u_Y\rangle&=K(X,Y),\\
 \langle u_X,v_Y\rangle&=K(X,Y)P(X)/P(Y),\\
 \langle v_X,v_Y\rangle&=K(X,Y)
  \frac{\mathbb E\{\overline{P(Y+Z/\sqrt\beta)}
                               P(X+Z/\sqrt\beta)\}}{P(X)P(Y)} .
 \end{aligned}                                                       \tag{2}
$$
For the Gaussian factor, insert
$\exp(s\cdot\bar z/\sqrt\beta+h\cdot z/\sqrt\beta)$ between the
two exponentials. Dividing by their Gaussian inner product gives
$\exp(s\cdot Y+h\cdot X+s\cdot h/\beta)$, by the coordinate
moments. Differentiating gives (2), including the interchanged
arguments. The collar is never divided out. For a product $P$ of
tests with pairwise disjoint bond supports on this gap, independence
in (1) and Cauchy–Schwarz bound the last kernel in absolute value by
$$
       K(X,Y)e^{b},\qquad
       b=(C/\beta)\sum_{i\ {\rm active\ tests}}t_i^2 H_i .
$$

Let $B$ be the positive slice density before gauge projection,
including the canonical Fock operator on Wilson when present.
Let $L,M$ integrate slice functions against $u_X,v_X$, respectively,
tensored with the identity on the remaining fiber, after applying
$B(X)^{1/2}$. The maps are Hilbert–Schmidt by (1) and compactness
at fixed lattice. The original unprojected transfer is $T=L^*L$.
For the Schatten norms one has
$$
 \|M^*M\|_N^N\le e^{Nb}\operatorname{Tr}T^N,\qquad
 \|L^*M\|_N\le\|L\|_{2N}\|M\|_{2N}\le e^{b/2}\|T\|_N .              \tag{3}
$$
In the first trace integrate cyclically. The new scalar kernels
multiply the **same** trace of the ordered product of the $N$
slice densities. For the pure laws this trace is nonnegative.
For Wilson use [coherent gluing §3](../november_majorana_transfer_20261201/wilson_random_reflections_dec12.md)
and [canonical transfer (2)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
before the last gauge average, with every temporal link one.
At fixed transverse history the Fock trace is the original
all-antiperiodic Majorana integral times positive gauge factors.
Its sign is positive by $\operatorname{Re}D_W(m)\ge m1$ and
continuation from large mass. This justifies absolute comparison
inside this trace. Positivity of arbitrary products of positive
matrices is not assumed.

Leave one temporal gap for the joint Gauss projection. On the
remaining chain use tests $i=1,\ldots,j$ spanning $D_i$ consecutive
gaps from slice $l_i$ to slice $l_i+D_i$, constant in shape
throughout. Require disjoint spatial bond supports whenever
two tests share a gap. Take temporal gauge on the chain. Replacing
each open transfer by $L^*M$ telescopes its scalar factors in
(2) to $P_i(X_{l_i})/P_i(X_{l_i+D_i})$ per test. The last projected
transfer has norm at most $\|T\|_N$. Restoring the divisor costs
$\operatorname{Tr}T^N/Z\le e^{C N^3\ell}$ by joint strips §2 for
the pure laws. On Wilson use positive seam (4), whose proof costs
$C N^3(1+\ell+1/(m\beta))$ in log and so applies on this entire
mass range. Here $Z$ includes the last projection with exactly
the same crossing constants. By trace Hölder, (1) and (3),
$$
 \boxed{\displaystyle
 \log\mathbb E\exp\left(
  \sum_{i\ {\rm tests}} t_i[f_i(X_{l_i})-f_i(X_{l_i+D_i})]\right)
 \le C N^3\ell+j\log4+
          \frac C\beta\sum_{i\ {\rm tests}}D_i t_i^2 H_i .}         \tag{4}
$$
The Taylor comparison costs only at the two ends.

## 3. Localization

Take $H_i\le C_0$, $d_i\le C_0 D_i$ with fixed $C_0$.
Write $R_i=|F_i(X_{l_i})-F_i(X_{l_i+D_i})|$ in temporal
gauge. Equivalently transport both endpoints with the two
straight temporal products to use arbitrary gauge. This chord
is gauge invariant. Put $Y_i=\beta R_i^2/D_i$. For any subset
$J$ and positive thresholds $h_i\le4\beta/D_i$,
$$
 \Pr(Y_i\ge h_i,\ i\in J)
 \le \exp\left(CN^3\ell+C|J|-c\sum_{i\in J\ {\rm tests}}h_i\right).
                                                                         \tag{5}
$$
First take $d_i\le c\beta$ as in §1. At least one of eight
signed coordinates is at least $R_i/2$. Use their union and
$t_i=\delta\sqrt{h_i\beta/D_i}\le2\delta\beta/D_i$ in (4).
The gain is $\delta h_i/2$ against a cost $C C_0\delta^2 h_i$.
Choose $\delta>0$ sufficiently small. Larger $d_i$ give bounded
$Y_i$ and cost a fixed constant per test. Above the threshold
range the probability vanishes. Expanding the product of
$1+\int_0^{Y_i}c' e^{c'h}\,dh$ using (5), $0<c'<c$, gives
$$
              \log\mathbb E e^{c'\sum_{i\ {\rm tests}}Y_i}
                            \le CN^3\ell+Cj .                       \tag{6}
$$

Take a grid of cubes of $B_0$ bonds per side with $2B_0\mid N$
and $B_0$ bounded by a fixed power of $\beta$. Place one test
strictly inside each of any $j$ distinct cells. Then
$$
 \boxed{\displaystyle
           \log\mathbb E e^{c'\sum_{i\ {\rm tests}}Y_i}\le Cj .}     \tag{7}
$$
Indeed apply the [four slab inequalities §1](overlap_corner_frames_dec19.md)
or the [Wilson scalar inequality (2)](../november_majorana_transfer_20261201/wilson_cell_seminorm_dec15.md).
Only the scalar transfer proof of that inequality is used. It
requires even slab count, positive slice density and the given
spin signs, independently of its later restrictions on size
and mass. For each occupied cell take $N^4/B_0^4$ alternating
reflected copies and root by that number. Each repeated pattern
uses just one time axis. A time reflection exchanges ends and
leaves the chord unchanged. A spatial reflection permutes and
reverses paths, preserving $d_i,H_i$. The copies have disjoint
supports on common gaps and miss the gap at a cell wall. Thus
(6) costs $C+CB_0^4\ell/N$ per occupied cell, bounded uniformly.
Taking the product gives (7), allowing different axes in distinct
original cells.

[Exact checks](check_overlap_path_tilt_dec20.py) test polynomial
moments, the two shifted arguments, repeated and reversed bond
labels across paths, the trace comparison and endpoint cancellation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
