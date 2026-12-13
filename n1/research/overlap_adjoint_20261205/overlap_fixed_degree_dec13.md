# All massless overlap coefficients through a fixed degree from one count

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

## 1. Criterion at the original massless vacuum

Use [quartic saturation §1](overlap_quartic_saturation_dec13.md)
**397acd0e2b7d16fecad1773d5dcbeca28651e754** and
[massless exterior §§1–2](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9**. Thus $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
periodic gauge and spatial spin, antiperiodic time,
thermal half overlap $D$, smooth gauge collar $d\mu_\beta$.
Keep the entire undivided massless polynomial $\Phi$,
the positive Berezin exponent, the division by
$\operatorname{Pf}(-C)$ and independent $\lambda,\chi$
tags. Before substituting weights take unit weight.
Use the comparison $p_0\exp B'$ there with the same
auxiliary contact and the color resolution applied to
the free massless thermal inverse. Let $p_0$ be the
vacuum Pfaffian, $P_0=Z_0=\int p_0\,d\mu_\beta$.

For deterministic real diagonal $W$ with entries $w_i$
on the $24V$ tags, write $[\,\cdot\,]_d$ for homogeneous
degree $d$ and $\|\cdot\|_1$ for the square root of
the sum of squared coefficient moduli. Put

$$
 {\cal E}_d(W)=\frac1{P_0}\int
           \|[(\Phi-p_0\exp B')(W)]_d\|_1\,d\mu_\beta .
$$

Keep $h=\beta^{-1/2}$, $q=(\log\beta)/\sqrt\beta$,
$u_0=\sqrt{\log\beta/\beta}$. A low quartet has
$v_i\le h^2$ for its squared singular value $v_i$.
For fixed integer $k\ge1$ take $\pi_k$ of
[threshold erasure §1](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**. The law on
links and $k$ marked quartets $S$ has density

$$
   \frac1{P_{2k}}\prod_{i\in S}(1-v_i)\prod_{i\notin S}v_i
$$

against the gauge weight and counting measure on sets.
Here $p_{2k}$ sums the numerator over sets and $P_{2k}$
integrates $p_{2k}$. Let $l$ count low marks in $S$.
For each $j$ let $p_{2j,h}$ sum the same numerator over
sets of size $j$ consisting only of low quartets, with
all high unmarked factors included as in
[fixed count §1](overlap_fixed_count_dec13.md)
**e9868bca41f937c14a7317deae9205b652da52f6**.
Use

$$
 A_j=\frac{\int p_{2j,h}\,d\mu_\beta}{V^jP_0},\qquad
 A_0=1,\qquad X=\sum_{\substack{1\le j\le k\\{\rm low\ counts}}}A_j .
$$

We prove for all sufficiently large $N$, with constants
depending only on $k$ and the coupling interval,

$$
 \boxed{\begin{aligned}
 {\cal E}_{4k}(V^{-1/4}1)&\ge c_k X-C_k u_0^2,\\
 {\cal E}_d(W)&\le C_k
     \left(V^{k-1}\sum_{i\ {\rm tags}}|w_i|^{4k}\right)^{d/(4k)}
                       (q+\sqrt X+X),\qquad 1\le d\le4k .
 \end{aligned}}                                                      \tag{1}
$$

The upper bounds hold also for arbitrary measurable
rectangular substitutions with $TT^\dagger\le W^2$.
On envelopes $V^{k-1}\sum_{i\ {\rm tags}}|w_i|^{4k}\le1$,
boundedness of the entire coefficient vector through
degree $4k$ in integrated norm divided by $P_0$ is
equivalent to either condition

$$
 \boxed{\displaystyle
 \sup_N P_{2k}/(V^k P_0)<\infty
 \quad\Longleftrightarrow\quad
                 \liminf_N\Pr_{\pi_k}(l=0)>0 .}                     \tag{2}
$$

Uniform convergence of the difference through this
degree to zero is equivalent to either limit

$$
 \boxed{\displaystyle
 \frac{P_{2k}}{V^k P_0}-\frac{\alpha_N^k}{k!}\longrightarrow0
 \quad\Longleftrightarrow\quad
                     \Pr_{\pi_k}(l>0)\longrightarrow0 ,}            \tag{3}
$$

where $\alpha_N$ is the sum of the free quartet odds
$(1-v_{i,\rm f})/v_{i,\rm f}$ divided by $V$.
One equal-weight test at degree $4k$ suffices for
necessity.

## 2. High pairs and exceptional sets

Use the common event of threshold erasure §§2–3,
with failure at most $e^{-V\sigma}$ for every
$\pi_j$, $0\le j\le k$, where
$\sigma=1/[\beta(\log\beta)^2]$ and $\pi_0$ is the
vacuum law. These counts lie below $j_{\rm f}(1/2)$
eventually, since the free mean there is at least
$cV$. For each such $j$,

$$
    P_{2j}/P_0\le\beta^{2j}Z_{1/\beta}/Z_0
             \le \beta^{2j}\exp(CV\beta^{-221/220})
             =\exp(o(V\sigma))
$$

as an upper bound. This follows by positivity and
[coefficient laws (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b** with the
Lipschitz pressure correction and bounded free odds
per volume. Thus replacing $p_{2j}$ by $p_{2j,h}$
and including any fixed polynomial in $V,\beta$
on the complement costs at most $e^{-V\sigma/2}$
after division by $P_0$, eventually.

Let $\Phi_>=p_0\exp B_>$ be the orthogonal component
with no low physical slot before weighting, as in
massless exterior (4). At unit weight the estimates
**before** multiplying by $w^2$ in its §4 give

$$
 \|B_>-B'\|_1\le C\sqrt V q,\qquad
 \|B_>\|_1+\|B'\|_1\le C\sqrt V
$$

on the event. Everywhere $\|B'\|_1\le C\sqrt V$
and $\|B_>\|_1\le C\sqrt{V\beta}$ by the spectral
cut. At degree $d=2n$, $2\le n\le2k$, average the
weight translates in the original integral by
signed translation covariance **before** splitting
on the event. By [pair partition (2)](overlap_pair_partition_dec13.md)
**2289dc7f1c052849b0e8b680d030582a076f6a45** the difference from this
component costs at most $C_k b_n V^{n/2}q$, where
$b_n=V^{-1}\sum_{i\ {\rm tags}}|w_i|^{2n}$. The
same argument without the difference bounds the
integrated normalized comparison by $C_k b_n V^{n/2}$.

## 3. Full low components

Let $L_a$ denote the unweighted norm of the
undivided coefficient on $2a$ low physical slots
alone, no other slots. For invertible $D$ put
$l_i=1/v_i$ on low quartets and use $e_j$ for the
elementary symmetric sum in the list of $l_i$,
with $e_0=1$ and zero outside the possible degrees.
Each low quartet supplies two independent skew
pairs with squared amplitude $l_i$, so

$$
 L_a^2=p_0^2\sum_{\substack{0\le i\le a\\{\rm splits}}}e_i e_{a-i},
 \qquad
 p_{2j,h}\le p_0 e_j\le(1-h^2)^{-j}p_{2j,h}.
$$

To bound the convolution, group the two subsets by
intersection and union. For intersection size $t$
each monomial has multiplicity $\binom{a-2t}{i-t}$
at split $i$, largest at a middle split. Thus

$$
 \begin{aligned}
 p_{2j,h}\le L_{2j}
      &\le\sqrt{2j+1}\,(1-h^2)^{-j}p_{2j,h},\\
 L_{2j-1}&\le\sqrt{2j}\,(1-h^2)^{-j+1/2}
                      \sqrt{p_{2j-2,h}\,p_{2j,h}},\qquad j\ge1 .
 \end{aligned}                                                        \tag{4}
$$

These inequalities hold on singular fields too. In
the raw physical block use the polynomial deformation
of pair partition §4. Hold the low set fixed, replace
every $v_i$ in the products by $v_i+\epsilon^2(1-v_i)$
and the upper cutoff in the elementary bound by
$h^2+\epsilon^2(1-h^2)$. Pass to the limit on the
undivided coefficients. In particular no division
by $p_0$ on a zero stratum occurs.

For a degree $2n$ term with $a\ge1$ low pairs the
unweighted norm is $L_a\|[\exp B_>]_{2n-2a}\|_1$
by the orthogonal direct sum, including by continuity
at singular fields. The second factor is at most
$C_k V^{(n-a)/2}$ on the event by §2 and the
two-form product bound, with an extra factor
$\beta^{(n-a)/2}$ elsewhere. For even $a=2j$,
(4) thus gives integrated cost divided by $P_0$
at most $C_k V^{n/2} A_j$ on the event. For
$a=2j-1$ the same cost is bounded by
$C_k V^{n/2}\sqrt{A_{j-1}A_j}$ by Cauchy–Schwarz.
The exceptional costs are exponentially small by
§2 with the same Cauchy–Schwarz inequality.

For $2\le n\le 2k$ apply pair partition (1) to the
entire low-containing component after averaging the
translates, then use these unweighted bounds. Since
$A_0=1$, only the first geometric mean costs up to
$\sqrt X$, the others sum to at most $X$. Together
with §2 this gives
$C_k b_n V^{n/2}(q+\sqrt X+X)$.
By the power mean inequality on $24V$ tags,

$$
       b_n V^{n/2}
       \le 24^{1-n/(2k)}
           \left(V^{k-1}\sum_{i\ {\rm tags}}|w_i|^{4k}\right)^{n/(2k)}.
$$

At $n=1$ use quartic saturation (1) with
$S_+\le A_1/(1-h^2)$ and apply the same power
mean inequality to $(\sum_{i\ {\rm tags}}w_i^4)^{1/2}$.
The comparison at degree two is bounded by a constant
times this last quantity by its §2. Odd degrees
vanish and the vacuum terms agree. Factor $T=W U$
with $\|U\|\le1$ as in quartic saturation §1, proving
the rectangular assertion.

## 4. Reading each low count inside degree $4k$

At equal weights $V^{-1/4}$ keep exactly $4j$ low
physical slots and $4(k-j)$ auxiliary slots and
no other slots. This orthogonal projection is used
only for the lower bound, for $1\le j\le k$.
There are $6V$ unit auxiliary pairs. The true norm
after projection is

$$
     V^{-k} L_{2j}\sqrt{\binom{6V}{2(k-j)}}
                  \ge c_k V^{-j}p_{2j,h}.
$$

For the comparison, let $B'_h$ denote the projection
of its unweighted two-form on two low physical
slots. By the row restriction argument of quartic
saturation §4,

$$
   V^{-1}\|B'_h\|_1^2\le C,\qquad
   \mathbb E_0[V^{-1}\|B'_h\|_1^2]\le C u_0^2 .
$$

Here $\mathbb E_0$ is vacuum expectation. Indeed on
the event the rank is at most $CVu_0^4$ and
[all ranks (1)](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901** bounds the
squared restricted norm by $C V u_0^2$ after the
right contraction. Elsewhere use §2. The integrated
projected comparison costs at most
$C_k\mathbb E_0[(V^{-1}\|B'_h\|_1^2)^j]\le C_k u_0^2$.
The reverse triangle inequality for each $j$ and
averaging over $1\le j\le k$ prove the first line
of (1). Multiplying all these weights by
$24^{-1/(4k)}$ places them on the stated unit
envelope and multiplies the degree $4k$ bound
by $1/24$.

## 5. One probability

Write $e_{k-j}^{>}$ for the elementary symmetric
sum of degree $k-j$ of $(1-v_i)/v_i$ on high
quartets. The unnormalized density of $l=j$ is
exactly $p_{2j,h} e_{k-j}^{>}$. On the event,
threshold erasure (3) gives the sum of high odds
per volume within $Cq^2$ of $\alpha_N$, with
$c\le\alpha_N\le C$. After removing at most $k$
entries this changes by at most $k\beta/V$.
Counting the orders of successive choices as in
fixed count (2) therefore gives, also at $j=k$,

$$
 \left|\frac{e_{k-j}^{>}}{V^{k-j}}
                   -\frac{\alpha_N^{k-j}}{(k-j)!}\right|\le C_k q^2.
$$

Using §2 for both exceptional terms, one with
$p_{2k}$ and the other with $p_{2j}$, proves

$$
 \left|\frac{P_{2k}}{V^k P_0}\Pr_{\pi_k}(l=j)
               -\frac{\alpha_N^{k-j}}{(k-j)!}A_j\right|
        \le C_k q^2 A_j+2e^{-V\sigma/2}.                             \tag{5}
$$

The term $j=0$ stays between two strictly positive
constants, and the sum over $j>0$ lies between
$c_k X-2k e^{-V\sigma/2}$ and $C_k X+2k e^{-V\sigma/2}$.
This proves (2) and (3) by summing and dividing.
The comparison is uniformly bounded on the envelopes.
Thus (1) proves both claimed coefficient criteria,
since a finite sum and the norm of the degree vector
bound one another up to a degree-dependent constant.

The probability in (3) is for the actual gauge law.
No estimate forcing its vanishing is used here. For
the physical terminal width $N/32$, fixed count (4)
requires its own acceptances and powers $N^{-2j}$.

[Exact checks](check_overlap_fixed_degree_dec13.py)
test the unsquared low components through singular
strata, auxiliary lower bounds and the count split.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
