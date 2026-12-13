# A uniform exterior tail and a sharp disk bound at the calibrated overlap mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4d413d93ca41d08c62a32c84c171d4df2f80897e**.

## 1. Physical calibration

Take [calibrated sea (1)–(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556** with $N=32b$,
$b=3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval. The original thermal half overlap
$D$ uses periodic gauge and spatial spin, antiperiodic
time spin, smooth gauge weight $d\mu_\beta$ and the
positive Majorana exponent. With charge $C$ write

$$
  p_m=\operatorname{Pf}(C[D+m(1-D)]),\qquad
  Z_m=\int p_m\,d\mu_\beta,\qquad x_b=2/(b+1).
$$

Use the unique $m_0=x_b u$ there with mean total
mass degree one. Under the gauge law
$p_{m_0}\,d\mu_\beta/Z_{m_0}$ mark each quartet of
squared singular value $v_i$ independently given the
links, with probability

$$
             \frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)} .
$$

Write $\mathbb E$ for this joint expectation and
$J$ for the total mark count. Each mark has degree
two. Thus

$$
   \mathbb E J=1/2,\quad 1\le Z_{m_0}/Z_0\le2,\quad
   0<Vm_0^2\le C.
$$

Take $h=\beta^{-1/2}$ and $q=(\log\beta)/\sqrt\beta$.
Write $l$ for the number of low marks ($v_i\le h^2$),
$H=J-l$ for the number of high marks and
$G(y)=\mathbb E y^l$. Let $\lambda=V\alpha_N m_0^2$
where $\alpha_N$ is the free sum of massless quartet
odds per volume. We use $c\le\alpha_N\le C$.
For a real number $a$ let $a_+=\max(a,0)$.

## 2. All degrees of the original massless source

Use exactly the independent doubled tags, polynomial
$\Phi$, vacuum $p_0$, comparison $p_0\exp B'$ and
coefficient norm $\|\cdot\|_1$ of
[massless exterior (1)–(4)](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9** at weight

$$
             w^2=m_0/\sqrt{1-m_0^2}.
$$

Thus $\Phi$ has the original massless physical block
and auxiliary division by $\operatorname{Pf}(-C)$.
The comparison uses the color resolution and the
massless free inverse with the same spin seam.
Write $[\Phi]_d$ for the degree $d$ component of $\Phi$.
The norm is the square root of the sum of squared
coefficient moduli. We prove

$$
 \boxed{\begin{aligned}
  \frac1{Z_0}\int\|\Phi\|_1\,d\mu_\beta
        &=(1-m_0^2)^{-6V}Z_{m_0}/Z_0\le C,\\
  \frac1{Z_0}\int\left(\sum_{d\ {\rm degrees}}
                       d\,\|[\Phi]_d\|_1^2\right)^{1/2}d\mu_\beta
        &\le C .
 \end{aligned}}                                                       \tag{1}
$$

For the first line the weight gives precisely the
positive probe $t=m_0$ there. For the second line
sample an exterior coordinate in the orthonormal
pair basis, conditionally on the links with weight
its squared modulus divided by $\|\Phi\|_1^2$.
The degree distribution is unchanged by the unitary
basis change. Each of the two physical pairs per
quartet is occupied independently with probability

$$
 \frac{w^4}{v_i+w^4}
    = m_0^2+(1-m_0^2)\frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)} .
$$

The $6V$ auxiliary pairs have probability $m_0^2$.
At zero both physical pairs are forced. The degree
generating identity at zero follows also by taking
the continuous limit of the undivided squared norms
in [pair partition §4](overlap_pair_partition_dec13.md)
**2289dc7f1c052849b0e8b680d030582a076f6a45**.
Weighting the gauge measure by $\|\Phi\|_1$ and
normalizing gives exactly the calibrated sea. Hence
the mean degree with these two successive choices is

$$
       2[12V m_0^2+2(1-m_0^2)\mathbb E J]
                      =24V m_0^2+2(1-m_0^2).
$$

Jensen's inequality proves (1). The comparison
obeys both bounds by the uniform two-form estimate
$\|B'\|_1\le C$ of massless exterior §4. Indeed the
product of the squared pair factors is bounded by
$\exp(\|B'\|_1^2)$ and the mean degree by $2\|B'\|_1^2$.
Consequently the integrated norm above degree $d>0$
of either polynomial divided by $Z_0$ is bounded by
$C/\sqrt d$. Both bounds extend to any measurable
contraction of the weighted tags, by contraction on
each exterior power.

## 3. The high count with the links and low marks retained

Use total variation equal to half the absolute
mass of the difference. Let $\operatorname{Pois}(\lambda)$
give mass $e^{-\lambda}\lambda^j/j!$ at $j\ge0$.
Writing $U$ for the links and $S_{\rm low}$ for the
set of low marks, we have

$$
 \boxed{\begin{aligned}
  \|\mathcal L(U,S_{\rm low},H)
      -\mathcal L(U,S_{\rm low})\otimes
                    \operatorname{Pois}(\lambda)\|_{\rm TV}
       &\le C\lambda q^2,\\
  |\mathbb E H-\lambda|&\le C\lambda q^2 .
 \end{aligned}}                                                       \tag{2}
$$

Here $\mathcal L$ denotes the indicated joint law.
By [threshold erasure §§2–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850** the high
odds $a_i=(1-v_i)/v_i$ satisfy on the common event

$$
 \left|\sum_{i\ {\rm high}}a_i-V\alpha_N\right|\le CVq^2,
 \qquad \sum_{i\ {\rm high}} a_i^2\le CV(\log\beta)^2.
$$

The conditional probabilities $s_i=m_0^2 a_i/(1+m_0^2 a_i)$
therefore obey

$$
  \left|\sum_{i\ {\rm high}}s_i-\lambda\right|
       +\sum_{i\ {\rm high}}s_i^2
      \le C[\lambda q^2+Vm_0^4(\log\beta)^2]\le C'\lambda q^2 .
$$

Off the event the left side is bounded by $C\beta\lambda$
using $a_i\le\beta$. The failure probability under the
calibrated sea is at most $\exp(-V/[\beta(\log\beta)^2])$.
This proves the mean estimate even for arbitrarily
small $\lambda$. Each Bernoulli probability $s$ differs
from the Poisson law of mean $s$ by total variation
$s(1-e^{-s})\le s^2$, by inspecting the singleton
and its complement. Replace the factors one at a time,
sum the independent Poisson variables by their power
series, then change the mean by adding an independent
Poisson variable of mean the absolute difference to
the smaller law. Its nonzero probability is at most
that difference. Conditional independence from the
low marks proves (2).

## 4. A sharp estimate for the inverse partition function

For a series in $y$ write $\|\cdot\|_{\ell^1}$ for the
sum of absolute Taylor coefficients at zero. Use the
polynomial $F(y)$ with $F(r^2)=Z_{r m_0}/Z_0$.
Since $F(y)=\mathbb E y^J/\Pr(J=0)$, (2) gives

$$
 \left\|F(y)-e^{\lambda y}G(y)/G(0)\right\|_{\ell^1}
                    \le C\lambda q^2 .                              \tag{3}
$$

Indeed the two probability series differ by at most
$2C\lambda q^2$ in this norm before normalization.
Their constant coefficients are $\Pr(J=0)\ge1/2$
and $e^{-\lambda}G(0)$ with $G(0)\ge1/2$.

The following bounds hold
on the **closed** disk and for the full inverse series,

$$
 \boxed{\begin{aligned}
 |F(y)| &\ge c(1-|y|+\lambda+\mathbb E(l-1)_+), \qquad |y|\le1,\\
 \frac c{\lambda+\mathbb E(l-1)_+}
       &\le |F(-1)|^{-1}\le\|1/F\|_{\ell^1}
                                      \le\frac C{\lambda+\mathbb E(l-1)_+}.
 \end{aligned}}                                                       \tag{4}
$$

In fact $G(0)=1-\mathbb E l+\mathbb E(l-1)_+=1/2+\mathbb E H+\mathbb E(l-1)_+$.
By positivity, $|G(y)|\ge G(0)-(1-G(0))|y|$.
Insert (2) in this lower bound and use
$|e^{\lambda y}|\ge e^{-\lambda}$ in (3).
For large $N$ the $C\lambda q^2$ cost is absorbed
even if $\lambda$ decreases to zero. At $y=-1$,
using $\mathbb E J=1/2$,

$$
 0\le \mathbb E(-1)^J=2\mathbb E(J-\mathbf1_{J\ {\rm odd}})
       \le4\mathbb E(J-1)_+\le4(\mathbb E(l-1)_++\mathbb E H).
$$

Finally at $y=0$ in the **probability** series (2)
gives
$\Pr(J=0)\ge e^{-\lambda}(1/2+\lambda+\mathbb E(l-1)_+)-C\lambda q^2$.
Since $\lambda\le1/2+C\lambda q^2$ by (2), for large
$N$ this exceeds $1/2+c(\lambda+\mathbb E(l-1)_+)$. To see the
linear gain, the derivative of $e^{-s}(1/2+s)$
is $e^{-s}(1/2-s)$, positive through $s<1/2$,
and $e^{-1/2}>1/2$. The difference quotient from
zero thus has a strictly positive minimum up to
$1/2$ and on a slightly larger closed interval.
So $\|F-1\|_{\ell^1}=(1-\Pr(J=0))/\Pr(J=0)<1$.
The geometric series proves the upper bound on
the inverse in (4), and evaluation at $-1$ gives
the matching lower bound.

For example, let $L_a(z;U)$ be the supremum of
the undivided ordered coefficient on $2a$ unit rows
of any one width with the exact blocking contacts.
By [same degree disk (1)](overlap_same_degree_disk_dec13.md)
**f2af630b58e2d99c86614216eb8dd23cd2be66ab**, throughout
$|r|\le1$,

$$
 \frac{L_a(rm_0;U)}{|Z_{r m_0}|}
       \le \frac{C\,8^a}{1-|r|^2+\lambda+\mathbb E(l-1)_+}
                     \frac{L_a(m_0;U)}{Z_{m_0}} .
$$

For a direct sum of observed widths replace $8$ by
$8(2+\sqrt3)^2$. The physical positive-mass input
on the right is retained.

## 5. Equivalence of fixed and full exterior convergence

Let $\mathcal E$ be the integrated comparison error in
the first line's units of (1), and $P_{2j}$ the
coefficient of $m^{2j}$ in $Z_m$. At this calibration,

$$
 \boxed{\begin{aligned}
  \mathcal E\to0
   &\quad\Longleftrightarrow\quad \Pr(l>0)\to0\\
   &\quad\Longleftrightarrow\quad
     m_0^{2j}P_{2j}/Z_0-\lambda^j/j!\to0
                     \quad\text{for every fixed }j\ge1 .
 \end{aligned}}                                                       \tag{5}
$$

The first equivalence is massless exterior (2).
For necessity in the second use (3) with
$\|G/G(0)-1\|_{\ell^1}=\Pr(l>0)/G(0)$.
For sufficiency, the tail of $F$ above degree $d$
has coefficient sum at most
$\mathbb E J/[(d+1)\Pr(J=0)]\le1/(d+1)$.
The exponential series has the same type of bound
by bounded $\lambda$. Thus coefficient convergence
implies $\|F-e^{\lambda y}\|_{\ell^1}\to0$.
At $y=1$ equation (3) yields $G(0)\to1$.

By (1), convergence of the exterior comparison at
every fixed degree also suffices and is necessary.
If $\liminf\lambda>0$, the last condition in (5)
is equivalent to the unscaled criteria (3) for
every fixed count in [fixed degree](overlap_fixed_degree_dec13.md)
**385d87a1586e3661f588f5f1f63d8d722995d220** because $Vm_0^2$ stays bounded
above and below. Without that extra hypothesis,
those unscaled criteria still suffice. If
$\lambda\to1/2$, (2) gives $\mathbb E l\to0$
directly. None of these implications asserts an
unconditional limit for $\lambda$ or a uniform
bound for the original terminal normalization.

[Exact checks](check_overlap_calibrated_exterior_dec13.py)
test occupation, low and high marks, the complex
disk bounds and the inverse series.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
