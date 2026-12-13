# A smaller interval for the first mark, including powers above two

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

## 1. A normalization test at the lower threshold

Take [the joint laws of threshold erasure §§1–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850** and [the first-mark identity §§1–2](overlap_first_mark_inverse_dec13.md)
**e9a2cf1ef15e971efda334607664b083d1acb117**. Keep the
original thermal adjoint half overlap $D$, positive
Majorana exponent, smooth collar, periodic links and
spatial spin and antiperiodic time. Use $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a compact positive interval,
$u_0=\sqrt{\log\beta/\beta}$, $q=(\log\beta)/\sqrt\beta$,
$h=\beta^{-1/2}$. Let $\pi_1$ mark one quartet with
index $i$ and squared singular value $v_i$, and $P_2,P_0$
be the integrated coefficient of $m^2$ and the vacuum
in the original partition polynomial. For the free sum
of massless odds per volume $\alpha_N$, we have

$$
 \boxed{\begin{aligned}
 &\frac{P_2}{V P_0}\Pr_{\pi_1}(v_i>h^2)=\alpha_N+O(q^2),
                \qquad 0<c\le\alpha_N\le C,\\
 &\left|\frac{P_2}{V P_0}\Pr_{\pi_1}(v_i>\delta^2)
                                  -\alpha_N\right|
     \le C(q^2+u_0^4/\delta^2),\qquad 0<\delta\le u_0 .
 \end{aligned}}                                                      \tag{1}
$$

Indeed by replacing the marked factor $(1-v_i)$ by
$v_i$ times the odds on $v_i>h^2$, the first product
is exactly the mean sum of high odds per volume under
the original vacuum $\mathbb E_0$. Threshold erasure
(3) applies on its event, while the exceptional cost
is at most $3\beta\exp[-V/(\beta(\log\beta)^2)]$.
The same estimate holds at threshold $u_0$. The
additional interval above $\delta$ through $u_0$
costs at most $C u_0^4/\delta^2$ by the mean count
in [all ranks §4](overlap_all_rank_inverse_dec13.md)
**225d9ac643890565229223ee7e157bb6db3b8901**. This proves (1), including any ties.

For $\delta=u_0^2$, the probability in the second line
times $P_2/(V P_0)$ is bounded above and away from zero,
using the first line for the lower bound.
Thus $P_2/(V P_0)$ is bounded if and only if
$\Pr_{\pi_1}(v_i>u_0^4)$ is bounded away from zero.
By first mark (6) the massless inverse square trace
per volume is bounded if and only if

$$
             \Pr_{\pi_1}(0<v_i\le u_0^4)
                      \le C\Pr_{\pi_1}(v_i>u_0^4).
$$

The zero atom contributes to the first test and is
absent from the inverse moment.

## 2. Inverse moments of orders strictly below four

Write $A=\mathrm{chir}\,D_m$ with $D_m=m+(1-m)D$.
Use the positive sea at the same probe mass if $0<m\le1$,
the original vacuum at $m=0$. For fixed $1\le p<4$
write $\|\cdot\|_p$ for the Schatten norm, and choose
the comparison $K$ at that mass and error scale $e_p$
as follows.

* For $1\le p<2$ use the original geometric comparison of
  [ordered inverse §1](overlap_ordered_inverse_dec13.md)
  **c13de080bd9a1a0f36ef8389fa83779c8ed72e21** and
  $e_p=\beta^{-1/2}$.
* For $2\le p<4$ use $K=F A_{\rm f}^{-1}F^\dagger$
  of [spread exterior §1](overlap_spread_exterior_dec13.md)
  **91a0515ce69ca5dcd91d6e96d913c84edc490992** with the free matrix at the same mass,
  $e_2=q$ and $e_p=u_0^{4/p-1}$ for $2<p<4$.

For $0<\delta\le u_0$ put

$$
 \begin{aligned}
 I_p(0,\delta)&=\frac{P_2}{V P_0}\mathbb E_{\pi_1}
       \left[\frac{v_i^{1-p/2}}{1-v_i}\,
                          \mathbf1_{0<v_i\le\delta^2}\right],\\
 I_p(m,\delta)&=\frac1{Vm^2}\mathbb E_m
     \sum_{\substack{i\in S,\ v_i\le\delta^2\\{\rm marked\ quartets}}}
        \frac{[v_i+m^2(1-v_i)]^{1-p/2}}{1-v_i}
                                                \qquad (m>0).
 \end{aligned}
$$

Here $S$ is the set of marks under the equal-mass joint
law. Each restricted integrand is assigned zero outside
its interval. At $m=0$ the inverse is taken on the
vacuum full-measure set of invertible matrices. Then

$$
 \boxed{\displaystyle
 \left|\left(\frac1{4V}\mathbb E_m\|A^{-1}-K\|_p^p\right)^{1/p}
                     -I_p(m,\delta)^{1/p}\right|
   \le C_p\left[e_p+
           \mathbf1_{\delta<u_0}\frac{u_0^{4/p}}{\max(m,\delta)}\right].}
                                                                    \tag{2}
$$

For possibly infinite moments, (2) means the two
one-sided triangle inequalities with nonnegative
extended values. In particular either both are
finite or both are infinite. At $m=0$ finiteness
for $p>2$ is not assumed.

Put $\Pi_t=\mathbf1_{\{|D|\le t\}}$. Since
$A^2=m^2+(1-m^2)|D|^2$, the low inverse satisfies

$$
      I_p(m,\delta)=\frac1{4V}
               \mathbb E_m\|\Pi_\delta A^{-1}\|_p^p .
$$

At zero use the factor replacement in first mark
(4), summing once per quartet, and for unbounded
weights take increasing truncations of the common
integrand after matching the two measures on $v_i>0$.
At positive mass the conditional marking probability
$m^2(1-v_i)/[v_i+m^2(1-v_i)]$ gives the equality also
at $v_i=0$. The interval $(\delta,u_0]$ for $|D|$
costs at most the second term of (2) by the mean
count and $|A|\ge\max(m,|D|)$ in spectral calculus.
It remains to bound in normalized mean $p$th root

$$
            (1-\Pi_{u_0})A^{-1}-K.                                 \tag{3}
$$

When $p<2$, the ordered inverse (2) bounds the
difference on rows above $q$ by $C_p e_p$. Its
(4) bounds the geometric comparison on all rows
through $q$ by $C_p q^{4/p-1}$ in our norm, using
rank $C V q^4$ and squared Hilbert–Schmidt norm
$C V q^2$ on the common event, as in first mark §2.
The remaining inverse on $(u_0,q]$ costs at most
$C_p q^{4/p-1}$ by summing $C_p t^{4-p}$ for
the normalized $p$th powers in doubled bands with
lower ends $t\ge u_0$, by the all-rank count.
Since $4/p-1>1$, this is at most $C_p e_p$.

For $2\le p<4$ use the rectangular
$L=(AF-F A_{\rm f})A_{\rm f}^{-1}$ of all ranks §1.
Its singular values on the event satisfy
$s_i(L)\le C u_0(V/i)^{1/4}$ in descending order,
and $s_i(K)\le C(V/i)^{1/4}$. For either estimate
restriction to rows of rank $k$ leaves at most
$k$ singular values and cannot increase any of
them. Since

$$
           \sum_{\substack{1\le i\le k\\{\rm singular\ slots}}}
                   i^{-p/4}\le\frac{k^{1-p/4}}{1-p/4},
$$

the low comparison $\Pi_{u_0}K$ costs at most
$C_p u_0^{4/p-1}$ in our norm. On each remaining
band with $t<|D|\le2t$, $t=2^j u_0$, $j\ge0$,
the rank is at most $C V t^4$. The difference
on these rows equals the restriction of
$-A^{-1}L F^\dagger$, since $FF^\dagger=1$.
Its $p$th power divided by $4V$ costs at most

$$
                  C_p t^{-p}u_0^p t^{4-p}.
$$

For $p>2$ the **roots** sum to at most
$C_p u_0^{4/p-1}$ by geometric decay. At $p=2$
use orthogonality of output rows and sum squares
to obtain $C u_0^2\log(2/u_0)\le C' q^2$.
The exceptional costs for (3) in both cases are
negligible, since the high inverse is bounded by
$1/u_0$, the geometric comparison by $C\sqrt\beta$,
the new one by $C N$ from the free thermal gap,
and the failure probabilities in all ranks and
ordered inverse are exponentially small in $V$
times an inverse power of $\beta$. This proves
(2) by both triangle inequalities.

## 3. Consequences at the original vacuum

For $0<\delta\le u_0$ and $u_0^{4/p}/\delta\to0$,
the normalized mean $p$th power of the difference
at zero tends to zero if and only if

$$
 \boxed{\displaystyle
 \frac{\mathbb E_{\pi_1}
       [v_i^{1-p/2}\mathbf1_{0<v_i\le\delta^2}]}
                  {\Pr_{\pi_1}(v_i>h^2)}\longrightarrow0.}          \tag{4}
$$

Use (1), (2) and $1\le(1-v_i)^{-1}\le(1-u_0^2)^{-1}$
in the low interval. Boundedness is likewise equivalent
to a bounded ratio if $u_0^{4/p}/\delta$ is bounded.
At $p=1$ one may take
$\delta=\beta^{-3/2}(\log\beta)^2$ with root error
$C/\sqrt\beta$, and at $p=2$ take $\delta=h$
with root error $C q$. For $2<p<4$ taking
$\delta=u_0$ still gives vanishing root error.

At positive $m$, directly bounding the low inverse
through $u_0$ by $1/m$ instead gives

$$
         \left(\frac{\mathbb E_m\|A^{-1}-K\|_p^p}{4V}\right)^{1/p}
                  \le C_p(e_p+u_0^{4/p}/m).
$$

This last argument also holds in any of the original
sea and coefficient laws of ordered inverse, without
matching the mass, by the same mean count and (3).
In particular for $m=u_0$ the estimate tends to zero
for every fixed $p<4$. We have not bounded the ratio
in (4) along the massless sequence, or the separate
saturated source terms on vacuum-null fields.

[Exact checks](check_overlap_narrow_mark_dec13.py)
test both mark identities, the threshold and zero
distinctions, singular-value sums and the displayed powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
