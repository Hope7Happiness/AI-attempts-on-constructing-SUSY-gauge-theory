# A common spectral exception for mixed physical words of growing degree

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
C17, D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Keep the massless half overlap $D$ and original gauge law of
[the source determinant (1)–(10)](overlap_sewing_sources_dec20.md)
at **9bb439061560c2249c97d5d49d8a0b743060c556**.
Here $p_0=\operatorname{Pf}(CD)$, $Z_0=\int p_0\,d\mu_\beta$
with one positive Majorana power, periodic gauge and spatial spin,
antiperiodic time and $N=32\cdot3^i$. Use $A=N^3$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval and
$$
 a=A(\log\beta/\beta)^{3/4}
                    [1+\tfrac34\log(\beta/\log\beta)] .
$$
The estimates below hold for sufficiently large $N$.

## 1. Mass tests and rank

For mass $0\le m\le1$ use $D_m=m+(1-m)D$,
$p_m=|\det D_m|^{1/2}$, $Z_m=\int p_m\,d\mu_\beta$.
Delete the $r$ smallest complex singular slots of $D_m$
before taking the half product to form $p_m^{[r]}$.
For every $t\ge1$ and $1\le r\le12V$,
$$
 \boxed{\begin{aligned}
 0\le\log(Z_{e^{-t}}/Z_0)&\le C[a+V(1+\log t)/t],\\
 0\le\log\frac{\int p_m^{[r]}\,d\mu_\beta}{Z_m}
   &\le C\left[a+\min\{rN(1+\log N),
                    \sqrt{Vr(1+\log(2+V/r))}\}\right].
 \end{aligned}}                                                      \tag{1}
$$
For $t\ge C_1 N(1+\log N)$ the first bound holds with
$C a$ alone by source determinant (1). Below this point
$A\le C V(1+\log t)/t$, so
[frequency mass (1)](overlap_frequency_mass_dec20.md)
at **41e5fd68c309a0ca3ecf790238e91fbf9a3b59d4** suffices.
The increasing singular values obey
$\sigma_j(D_m)^2=m^2+(1-m^2)\sigma_j(D)^2$.
Hence $p_m\le p_m^{[r]}\le e^{rt/2}p_{\max(m,e^{-t})}$.
First use $t=C_1 N(1+\log N)$, then
$t=\max\{1,\sqrt{V(1+\log(2+V/r))/r}\}$ as in
[terminal vacuum §1](overlap_terminal_vacuum_dec20.md)
at **348eb380416b5e5cfc88eaa69bb606190c6a1483**. The two
separate bounds give the minimum. For $r=0$ the second
logarithm is zero.

Return to the massless fine matrix. For $D'=D+Y_1Y_2^*$
use column maps from $r$ slots with operator norms at most
$B\ge1$ and $p'=|\det D'|^{1/2}$, where the star is the
Hilbert adjoint. Let $\overline B'$ be the mean of the
absolute singular-log sums of the **augmented** matrices
of source determinant (3) over the $N$ time cuts. For
$0\le\lambda<1/2$ and $0\le r\le N^2$ we have
$$
 \frac1{Z_0}\int\sup_{Y_1,Y_2}
                  [p'e^{\lambda\overline B'}]\,d\mu_\beta
              \le\exp[C_{\lambda,B}(a+rN(1+\log N))].               \tag{2}
$$
Use value zero at $p'=0$. Indeed retain the separate cost
$C_B rN(1+\log N)$ in (5), (9) and the interpolation of
source determinant §4. Its test exponent still uses $a$
alone, so the entropy coefficient is unchanged. On the
slice exception there $r/A\le 1/N$, and $rN\le V$.
Thus the same exceptional integral is at most $e^{-V}$.
This proves (2) including zero vacuum fields.

## 2. The integrability threshold reached by these estimates

Choose either $0\le q<1$, $p=0$, or $q=1$, $p>7/3$.
For $x\ge0$ use
$$
 \Phi(x)=x^{4/3}
  \frac{(1+\log(1+x))^q}{(1+\log(1+\log(1+x)))^p},
 \qquad
 w=A(1+\log N)^{-3q/4}(1+\log(1+\log N))^{3p/4}.
$$
As in terminal vacuum §3, for invertible $D'$ put
$$
 H_\Phi(D')=\frac1V\sum_{j\ {\rm complex\ slots}}\Phi(|\log\sigma_j(D')|),
 \qquad
 h_\Phi(0)=12\int_{[-\pi,\pi]^4}\Phi(|\log q_0(k)|)
                                      \frac{d^4k}{(2\pi)^4},
$$
with $q_0(k)$ the free singular value in [free anchor §1](free_anchor.md),
ignoring the null point of the integral. For every fixed
$\epsilon>0$, fixed $B,\lambda$ as in (2), and any rank sequence with
$rN(1+\log N)/w\to0$,
$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\sup_{Y_1,Y_2}
  [p'e^{\lambda\overline B'}
          \mathbf1_{\{|H_\Phi(D')-h_\Phi(0)|>\epsilon\}}]\,d\mu_\beta
                                      \le e^{-c_\epsilon w}.}      \tag{3}
$$
The positive constant can depend on the fixed parameters.
The same zero convention applies. Supremum measurability
follows on the invertible set by continuity and the strict
test, using a countable dense set of columns.
Here $w\le A$ eventually in both cases. The two scale
computations needed below are
$$
 \frac a w\le C(1+\log N)^{3(q-1)/4}
                    (1+\log(1+\log N))^{(7-3p)/4}\longrightarrow0,
 \qquad
 \limsup_{N\to\infty}\frac{\Phi(cw)}V\le C_{p,q}c^{4/3}
                       \quad(0<c\le1\ {\rm fixed}).                \tag{4}
$$
Indeed $A^{4/3}=V$, $\log(cw)/\log N\to3$ and the ratio
of the iterated logarithms tends to one. For the first
bound use $\log\beta\le C(1+\log(1+\log N))$ and
$\beta\ge c'\log N$. Without the denominator in $\Phi$,
$q=1$ would leave a growing upper bound for $\Phi(a)/V$.

## 3. Simultaneous tail estimate

First take $\lambda=0$. Put $x_j=\log^+(1/\sigma_j(D'))$
and $L_s=\sum_{j\ {\rm complex\ slots}}(x_j-s)_+$ with
positive part denoted by the subscript $+$. By
[logarithm tail (3)](overlap_logarithm_tail_dec20.md)
at **4653f8c31c71d9f498897e86f42dab58159c32a4**,
$$
                  p'e^{L_s/2}\le(1+B^2)^{r/2} e^{rs/2}p_{e^{-s}}.
$$
This follows by flooring each singular value at $e^{-s}$,
interlacing a rank $r$ perturbation and restoring the
first $r$ slots. Use dyadic $s$ from one through the first
$s\ge C_1N(1+\log N)$. Write $M=a+rN(1+\log N)+z$
for $z\ge0$. Outside an exceptional set of updates with
integrated supremum weight at most $e^{-z}Z_0$, one has
simultaneously
$$
 L_s\le C_B[M+V(1+\log s)/s]\quad(s\ge1),\qquad
                          \max_j x_j\le C_B M.                      \tag{5}
$$
In detail, on each test use exponential Markov before the
supremum and then (1). The rank cost is at most
$C_BrN(1+\log N)$ and the logarithm of the number of tests
is absorbed by $a$. At the **last** test use the stronger
bound $C a$ alone for the mass ratio to get $L_s\le C_B M$
there. Sum the exceptional integrals. The preceding dyadic
value suffices for intermediate $s$, and monotonicity
extends the last bound to all larger $s$. The maximum is
at most the last tested $s$ plus $L_s$, and $N(1+\log N)\le C a$.

For $v\ge2$ the count above $v$ is bounded by
$2L_{v/2}/v$. For $u$ sufficiently large depending only
on $p,q$ this gives
$$
 \frac1V\sum_{\substack{j\ {\rm complex\ slots}\\ x_j>u}}\Phi(x_j)
   \le C_{B,p,q}
       \left[\frac{\Phi(M)}V+
                         u^{-2/3}(1+\log u)^{1+q}\right].           \tag{6}
$$
Indeed on $v\ge u$ the ratio $\Phi(v)/v$ is increasing
and $0\le\Phi'(v)\le2\Phi(v)/v$ by logarithmic
differentiation. The derivative of $\Phi(v)/v$ is at
least $\Phi(v)/(6v^2)$ there. Multiply the count at $u$
by $\Phi(u)$ and integrate it from $u$ to $C_B M$ against
$\Phi'(v)$, with the left side zero for $u\ge C_B M$.
The $M/v$ term contributes at most $C\Phi(C_B M)$
before division. The volume term uses
$\int_u^\infty v^{-5/3}(1+\log v)^{1+q}\,dv
\le C_q u^{-2/3}(1+\log u)^{1+q}$ by $v=u e^t$.
The ratio $\Phi(C_B M)/\Phi(M)$ is bounded for large $M$.

Take $z=c w$. By (4), $M\le2cw$ eventually for each
fixed $c>0$. First choose $u$ large, then $c$ small.
This makes (6) less than $\epsilon/4$. Truncate the
function of the singular value by replacing $|\log x|$
by $\min(u,|\log x|)$ inside $\Phi$, with value $\Phi(u)$
at zero. Use $u>\log(1+B^2)$ and the eventual monotonicity
above. The truncated function is continuous and has
bounded variation on $[0,1+B^2]$. Its mean changes by
at most $C_{u,p,q,B}r/V$ under the rank addition, by
interlacing. The lost free integral is uniformly small
by $q_0(k)\ge c'|k|$.

For the original $D$, the fixed polynomial approximation
and closed-word estimate of logarithm tail §2 apply to
this continuous truncation. A remaining error at fixed
tolerance forces $\sum_{f\ {\rm faces}}(1-\operatorname{Tr}U_f/2)
\ge c_{\epsilon,u} V$ for the plaquette holonomies $U_f$.
At most $r$ singular values of $D'$ exceed one. Hence
$p'\le(1+B^2)^{r/2}$, and
[frequency offsets §1](overlap_frequency_offsets_dec20.md)
at **0d7684ceb0c5843385ce1dd1e10bf20cc196adc0** bounds
the last exceptional integral in vacuum units by
$(1+B^2)^{r/2}\exp(CV-c_{\epsilon,u}\beta V/2)$.
This and $e^{-cw}$ prove (3) at zero tilt.

Finally for $0<\lambda<\lambda'<1/2$ split the integrand
into the power $\lambda/\lambda'$ of the unrestricted
one at $\lambda'$ and the complementary power of the
zero-tilt exception. Bound the supremum by the product
of the suprema and use Hölder against $d\mu_\beta/Z_0$.
The logarithmic cost in (2) divided by $w$ tends to zero
by (4) and the rank hypothesis. This proves (3).

## 4. Consequences in the original source algebra

For the ordered unit-row readings $I$ of
[mixed words (1)–(5)](overlap_sewing_words_dec20.md)
at **5c5d6042330292e75ed34a166a6ed35191e60a6b**,
allow all fine rows, all later scales of one chain and
all gauge spectators bounded by one. For even $r$ satisfying
the rank hypothesis, define $H_\Phi^{[r]}(D)$ by deleting
the $r$ smallest slots from $H_\Phi(D)$, with the same
divisor $V$. Use infinite value for a remaining zero.
Then
$$
 \boxed{\displaystyle
 \frac1{Z_0}\int \sup_{\deg I\le r}|I|\,
       \mathbf1_{\{|H_\Phi^{[r]}(D)-h_\Phi(0)|>\epsilon\}}
                   \,d\mu_\beta\le e^{-c_\epsilon w}.}               \tag{7}
$$
Indeed the supremum is exactly $p_0^{[r]}$ by (5) there.
Take the update that raises these $r$ slots to one in the
left and right singular frames. Its two column norms can
be taken at most one. Its determinant weight is exactly
$p_0^{[r]}$ and its $H_\Phi$ is the deleted test since
$\Phi(0)=0$. If the remaining list has a zero all readings
vanish. This proves (7) without choosing different exceptional
sets for different source positions or orders.

There is also a statement using the actual physical update
at width $b$ when $r=n_b=12(N/b)^4$ satisfies the rank
hypothesis. Use $D'=L_b=D+\alpha_b Q_b^*Q_b$ in the
test of (3). In (3) replace its supremum weight by
$\sup_I |I|e^{\lambda\overline B'}$ for **all** degrees
at widths $b$ and later, retaining this same $L_b$ in both
tests. The bound still holds since mixed words (2) gives
$\sup_I|I|\le p_b=(c_b/s_b)^{n_b/2}|\det L_b|^{1/2}$
and $c_b/s_b\le1$. It holds also in the probability of
the physical top $T_b$ after decreasing $c_\epsilon$,
since $\int T_b\,d\mu_\beta\ge2^{-n_b/2}Z_0$ and
$n_b/w\to0$. For example every sequence $b\ge N^{1/2+\delta}$
of allowed widths works for fixed $0<\delta<1/2$.

The same-law exceptional integral in (7) tends to zero.
The unexceptional integral still has the growing bound
in (1). The fine singular-log statistic in (3) does not
supply a fixed positive lower probability for the least
singular value of the terminal Schur operator.

The [finite checks](check_overlap_sewing_endpoint_dec20.py)
test saturation with deletion, the simultaneous dyadic
threshold, the endpoint powers, the two-weight interpolation
and the moving-resolution condition.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
