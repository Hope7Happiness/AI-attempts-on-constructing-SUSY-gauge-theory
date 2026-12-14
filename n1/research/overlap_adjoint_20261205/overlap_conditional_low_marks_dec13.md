# Conditioning the overlap sources on a prescribed number of low marks

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

## 1. The low odds with an arbitrary deletion

Take the full thermal half overlap $D$, $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive
interval and $N$ sufficiently large. Keep periodic
links and spatial spin, antiperiodic time, the smooth
gauge collar, the positive Majorana exponent and the
original doubled auxiliary division. Use the event of
[threshold erasure §§2–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**,
with failure probability at most $\exp(-V\sigma)$
under the physical masses and homogeneous coefficient
laws specified there. Put

$$
 u_0=\sqrt{\log\beta/\beta},\qquad q=(\log\beta)/\sqrt\beta,\qquad
               \sigma=1/[\beta(\log\beta)^2] .
$$

Write $s_i=\sqrt{v_i}$ for the singular value of $D$
once per quartet, $w_i=s_i^{-2}-1$ at $s_i>0$.
At free links all $s_{i,\rm f}$ are positive.
With subscripts $\rm f$ denoting those free values, let

$$
  L_{\rm f}(h)=\frac1V\sum_{\substack{i\ {\rm quartets}\\s_{i,\rm f}\le h}}
              w_{i,\rm f},\qquad
  H_{\rm f}(h)=\alpha_N-L_{\rm f}(h),\qquad
  \alpha_N=\frac1V\sum_{i\ {\rm quartets}}w_{i,\rm f}.
$$

These are scalar sums per volume. For sufficiently
large fixed $C_0$ and sufficiently small fixed $h_0$,
let $C_0u_0\le h\le h_0$. The range includes a
**fixed** low threshold. Uniformly on the event,

$$
 \boxed{\begin{aligned}
  |L_{\rm f}(h)-3h^2/\pi^2| &\le C(h^4+h/N),\\
  \left|\frac1V\sum_{\substack{i\ {\rm quartets}\\s_i>h}}w_i
                        -H_{\rm f}(h)\right| &\le C(q^2+h u_0),\\
  \frac1V\sum_{\substack{i\ {\rm quartets},\ i\notin S\\0<s_i\le h}}w_i
              &\ge L_{\rm f}(h)-C(h u_0+\sqrt{j/V})
 \end{aligned}}                                                       \tag{1}
$$

in the last line for every set $S$ of at most $j$ labels,
$0\le j\le Vh^4$, containing every exact zero.
In particular deleting any prescribed low marks,
even ones chosen using the entire field, is allowed.

Write $K(t)$ for the number of quartet values through
$t$, including zero. By [spectral windows (1)–(2), §3](overlap_spectral_windows_dec13.md)
**3297f2f010255e1e4d81b460b17a854f1e6c18b4**, for $u_0\le t\le h$,

$$
 |K(t)-K_{\rm f}(t)|\le C Vt^3u_0,\qquad
 \left|K_{\rm f}(t)/V-3t^4/(2\pi^2)\right|
                           \le C(t^6+t^3/N).
$$

The second estimate holds down to zero, by the same
cube argument for $t\ge c/N$ and the thermal gap below.
Also $K_{\rm f}(t)\le CVt^4$ there. For $0<d\le h$
count with the odds clipped at $d^{-2}-1$, assigning
that weight also at zero. The exact sum over $s_i\le h$ is

$$
     (h^{-2}-1)K(h)+2\int_d^h K(t)t^{-3}\,dt .                       \tag{2}
$$

Indeed each quartet contributes the boundary term
and the integral starting at $\max(d,s_i)$. With
free values and $d$ decreasing to zero the two leading
contributions per volume are each $3h^2/(2\pi^2)$,
with error as in (1). At $d\ge u_0$ the interacting
and free clipped sums per volume differ by at most
$C h u_0$. For the second line of (1), subtract the
clipped sums at $h$ and $u_0$ with the same cap
$u_0^{-2}-1$. This gives precisely the odds on
$u_0<s_i\le h$. Use threshold erasure (3) at $u_0$
and $L_{\rm f}(u_0)\le C u_0^2$.

For the last line take $d=\max(u_0,(j/V)^{1/4})$.
Free clipping costs at most $C d^2$ per volume and
the deleted terms cost at most $j/(Vd^2)$. Dropping
the cap on the remaining terms increases the sum.
This proves (1).

## 2. Original probability of retaining only low marks

As in [fixed count §1](overlap_fixed_count_dec13.md)
**e9868bca41f937c14a7317deae9205b652da52f6**, write
$p_{2j}$ for the coefficient of $m^{2j}$ in
$p_m=\operatorname{Pf}(C[D+m(1-D)])$ with charge $C$.
The original joint law $\pi_j$ assigns a set $S$ of
$j$ marks and links $U$ the measure

$$
     \frac{d\mu_\beta(U)}{\int p_{2j}\,d\mu_\beta}
             \prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i ,
$$

where $d\mu_\beta$ has the full gauge weight. Denote by
$l$ the number of marks at $s_i\le h$, by $p_{2j,h}$
the sum at those links with all $j$ marks low.
Choose a sufficiently small fixed $c_0>0$. For
$j\le c_0 V h^4$ the following constants are positive
by (1) with fixed sufficiently large $C$,

$$
      L=L_{\rm f}(h)-C(h u_0+\sqrt{j/V})\ge c h^2,\qquad
      H=H_{\rm f}(h)+C(q^2+h u_0)\le C' .
$$

Here $c_0,h_0$ can be decreased and $C_0$ increased
after fixing the constants in (1). The coefficient law
is covered since $j_{\rm f}(1/2)\ge cV$ for the free
mean mark count. On the event, simultaneously for
$1\le k\le j$,

$$
   k p_{2k,h}\ \ge\ V L p_{2k-2,h},\qquad
   p_{2j,h}\ \ge\ \left(\frac L{L+H}\right)^j p_{2j}.             \tag{3}
$$

For the first inequality extend each positive term
on $k-1$ marks by one remaining low label. It already
contains all zeros and the available odds are at
least $VL$. Each resulting set has at most $k$
preimages. This also covers a zero right side.
For the second let $e_a$ be the elementary symmetric
sum of order $a$ in the high odds. Then

$$
 \begin{aligned}
  p_{2j}
  &=\sum_{\substack{0\le a\le j\\{\rm high\ mark\ counts}}}
               p_{2j-2a,h}e_a\\
  &\le p_{2j,h}
       \sum_{\substack{0\le a\le j\\{\rm high\ mark\ counts}}}
         \frac{j!}{(j-a)!(VL)^a}\frac{(VH)^a}{a!}
    = p_{2j,h}(1+H/L)^j .
 \end{aligned}
$$

In particular

$$
               \Pr_{\pi_j}(l=j)
                \ge (1-e^{-V\sigma})[L/(L+H)]^j .                   \tag{4}
$$

There is no pointwise division by the massless
vacuum. The comparison uses the positive coefficients
before any normalization.

## 3. A relative estimate after conditioning

Take a ternary width $b\le N/32$, $n=N/b$ and any
deterministic $k$ sites of this grid, $1\le k\le n^4$.
Write $Q$ for the corresponding transported rows.
Use the acceptance $Y_j=p^Q_{2j,h}/p_{2j,h}$ of
[calibrated low counts §§1, 4](overlap_calibrated_low_counts_dec13.md)
**8f56c0eebdf766bea37861d15dbafed382ff3941**, zero on a zero denominator for $j>0$.
Thus on $D\Pi_h+(1-\Pi_h)$ with
$\Pi_h=\mathbf1_{\{|D|\le h\}}$ the compressed coefficient
uses $mQ^TQ$ in the original doubled mass polynomial,
retaining the product of all high $v_i$. Also keep
that note's probability $\Pr$ at the single calibrated
mass $m_0$. Its gauge density is $p_{m_0}/Z_{m_0}$
against $d\mu_\beta$, $Z_m=\int p_m\,d\mu_\beta$,
with $V m_0^2\le C$, $1\le Z_{m_0}/Z_0\le2$.
Given the links, mark quartets independently with
probabilities $m_0^2(1-v_i)/(v_i+m_0^2(1-v_i))$.
Again $l$ counts low marks. Write $\eta=\beta^{-1/220}$.

For fixed $0<\epsilon<4$ and
$1\le j\le\min(3k,N^{4-\epsilon}/4)$ we obtain

$$
 \boxed{\displaystyle
 \max\left\{\mathbb E_{\pi_j}(Y_j\mid l=j),
                    \ \mathbb E(Y_j\mid l=j)\right\}
                \le \min(1,C_\epsilon k\eta/j).}                   \tag{5}
$$

The first law is also the calibrated law conditioned
on $l=j$ **and** no high marks. The second places
no restriction on high marks. There is no additive
exceptional term at small probabilities.

We give the moment detail needed for growing $j$.
Write $\overline P_b$ for the origin average of
the full grid projection and $\operatorname{Tr}_{4j}$
for the sum of its $4j$ leading eigenvalues.
In [volume rank (1)–(7)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941** one can use
the moment order $r_b=\lceil V\eta/b\rceil$ for
**the width being tested**, giving

$$
   \left\|\frac{\operatorname{Tr}_{4j}\overline P_b}{12n^4}
                 \right\|_{L^{r_b}(\pi_j)}
                    \le C_\epsilon\eta .                            \tag{6}
$$

Indeed keep $N$ and all the original laws unchanged.
Restrict every recursive width to at most $b$.
Use the same $2r_b\le V$ in each invocation of
[rectangular words (1)](overlap_rectangular_words_dec13.md)
**9414c32ae065763a6d87404ae670722b04e347a6**. In
[polynomial rank (7)](overlap_polynomial_rank_dec13.md)
**bd0fa872a77c65f6248e49812027060c6e28bc6b**,
[longitudinal runs (3)](overlap_longitudinal_runs_dec13.md)
**5fb089d0b67e058b4a17e62bd47aa2ac59447505**
and volume rank (3), the word count $M$ is a fixed
positive multiple of $V/\ell$ with $\ell\le b$.
Thus the contribution $2r_b/M$ to each squared
error is at most $C(\eta\ell/b+\ell/V)\le C'\eta$.
The number of variables and the lengths of their
segments are unchanged. The longitudinal recursion
uses only smaller widths. All other uses of the
order are the triangle inequality for squares and
the identity $\|\sqrt X\|_{2r_b}^2=\|X\|_{r_b}$.
The deterministic trace costs and the bounds on
the number of steps in both recursions are unchanged.
This proves (6) including the elementary case.

Let $X$ be the random variable inside the norm in
(6). Its expectation on conditioning $\pi_j$ by
$l=j$ is bounded by

$$
        C_\epsilon\eta\,\Pr_{\pi_j}(l=j)^{-1/r_b}
                   \le C'_\epsilon\eta .
$$

Here apply Hölder and (4), since
$j\le c_0 V h^4$ eventually, $L/(L+H)\ge c h^2$ and

$$
   \frac{j\log\beta}{r_b}
   \le \frac{j b\log\beta}{V\eta}
   \le C (j/V)^{3/4}\frac{\log\beta}{\eta}
   \longrightarrow0 .
$$

The second inequality uses $j\le3(N/b)^4$.
Under the calibrated law conditioned only on $l=j$,
the same bound holds. Its link density relative to the
first conditioned law is the normalization of

$$
        f^{-1}=\prod_{\substack{i\ {\rm quartets}\\s_i>h}}(1+m_0^2w_i).
$$

Indeed the two unnormalized densities against the
gauge weight are $m_0^{2j}p_{2j,h}$ times $f^{-1}$
and $p_{2j,h}$, respectively. Here $1\le f^{-1}\le e^{C\beta}$
at every field, so Hölder adds at most $e^{C\beta/r_b}$.
Both conditioning events have positive probability.

By [massless visibility (4)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98** and
[exterior marks (8)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**,

$$
     0\le Y_j\le\operatorname{Tr}(A_{j,h}Q^T Q),\qquad
             0\le A_{j,h}\le (4j)^{-1}1,\quad
                         \operatorname{Tr}A_{j,h}\le1 .
$$

The matrix $A_{j,h}$ is independent of the tested
rows. In both expectations the link law is invariant
under translations and $A_{j,h}$ is covariant with
the spin seam. The mean over all fine origins of the
tested projection is **exactly** $(k/n^4)\overline P_b$.
Indeed each individual cell has the same mean by
shifting its root and the projection is a sum over
cells. The trace after averaging is consequently
bounded by $(k/n^4)\operatorname{Tr}_{4j}\overline P_b/(4j)$.
This proves (5).

## 4. The physical scale forced by positivity

The test of calibrated low counts (1)–(5) still holds
at all the thresholds above, replacing only the high
error $C\lambda q^2$ in (1) there by
$C\lambda(q^2+h u_0)$, where $\lambda=V\alpha_N m_0^2$.
Indeed on the event, with $f$ as in §3, (1) gives

$$
         |\log f+V m_0^2 H_{\rm f}(h)|
                        \le C\lambda(q^2+h u_0).
$$

The quadratic remainder is bounded by
$C m_0^4 V\log\beta$ by threshold erasure (3) above
$u_0$. Off the event the same absolute bound
$|\log f|\le C\beta\lambda$ as before holds.
All undivided identities there hold for this spectral
split and the exceptional estimate uses just
$p^Q_{2j,h}\le p_{2j}$. The common factor
$\exp(-V m_0^2 H_{\rm f}(h))$ cancels between the
two expectations and is bounded below. This gives
the stated error for the same allowed degree range.
For the fixed-degree contact differences, the
high-mode restoration error still tends to zero
when $b h\to\infty$.

For $x_b=2/(b+1)$ and $u=m_0/x_b$, (3) implies
for $1\le j\le c_0 V h^4$,

$$
 \boxed{\displaystyle
  \frac{\Pr(l=j)}{u^{2j}\Pr(l=0)}
    \ \ge\ (1-e^{-V\sigma/2})\frac{(V x_b^2 L)^j}{j!}.}             \tag{7}
$$

Indeed use the ratio of the integrals of
$m_0^{2j}p_{2j,h}f^{-1}$ and $p_0 f^{-1}$. The latter
has exceptional fraction at most $e^{C\beta-V\sigma}$
by the massless probability estimate and $f^{-1}\ge1$.
On the event iterate the first inequality of (3).
No lower estimate on $m_0$ enters.

In particular at $b=N/32$, if the actual terminal
top in original massless vacuum units is bounded,
then for every $1\le j\le3\cdot32^4$ and every
fixed $0<h\le h_0$,

$$
                \mathbb E(Y_j\mid l=j)\le C_{h,j}N^{-2j}.           \tag{8}
$$

Use calibrated low counts (4), $\Pr(l=0)\ge1/2$,
$V x_b^2\ge c N^2$ and $L\ge c h^2$. Convergence
to the pure contact forces the left side times
$N^{2j}$ to tend to zero. Thus (5) is a relative
decay estimate even under arbitrarily rare calibrated
counts, but loses powers of $N$ against the necessary
condition (8). The actual magnitude of the low odds
can require still stronger suppression. No upper
bound on the terminal top follows here.

[Exact checks](check_overlap_conditional_low_marks_dec13.py)
test clipping, arbitrary deletions, forced marks,
the two conditioned laws, the moment cost and the
per-site projection average.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
