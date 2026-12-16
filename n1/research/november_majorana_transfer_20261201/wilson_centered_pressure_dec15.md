# A centered comparison with the signed Wilson vacuum

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. The two comparisons

Use [opposite masses §1](wilson_opposite_masses_dec13.md)
**9d4d97b85562a49846040a8cabb13fce82035a99**.
The period $N$ is any sufficiently large integer,
$V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed
compact positive interval. Keep periodic gauge links
and the oriented Pfaffians $P_m^\eta$ of $-C D_W^\eta(m)$
divided by $\operatorname{Pf}(C)$, with $C$ the original
charge and $\eta$ any of the sixteen spin signs. Integrate
against $e^{-\beta E}dU$ with $E=S_W/4$ and product
probability Haar. Write $Z_{\rm g}$ for the pure integral,
$Z_i(m)$ for the signed vacuum integral with antiperiodicity
in time only ($i=1$) or all axes ($i=4$). Write
$\mathbb P_{\rm g}$ for the pure gauge probability,
$\mathbb P_{+u}^{(4)}$ for the probability with the
positive multiplier $P_{+u}^{(4)}$ at mass $+u$.
Indeed $\operatorname{Re} D_W(+u)\ge u$ and continuation
from large positive mass fixes the orientation.
Let $f(m)=\log P_m^{(1)}(1)$ be the free thermal log
and $C_m^\eta(\beta^{-1})$ the product of singular
values floored at $\beta^{-1}$ once per skew pair.

Take $\beta^{-3/8}\le u\le1/2592$, $m=\pm u$. Use the
bounded common $a=a(\beta,u)$ in
[the mass trace (1)](wilson_mass_trace_dec15.md)
**0fc7b7a8a967e4ac13c6c030baf30553f5145ee3**
at **c0c481e34e555932a19c68d7db69434a8bf773d4**.
For every fixed $p\ge1$ and $i=1,4$, put

$$
 s=u\beta^{-1-1/2000},\qquad q=\beta^{-2/5}.
$$

Then

$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_i(m)}{Z_4(+u)}
       - f(m)+f(+u) -\frac{V(u-m)a}{\beta}\right|&\le C Vs,\\
 \log\mathbb E_{+u}^{(4)}\left[
    \left(\frac{Z_4(+u)\, C_m^\eta(\beta^{-1})}
               {Z_i(m)\,P_{+u}^{(4)}}\right)^p\right]&\le C_p Vs .
 \end{aligned}}                                                      \tag{1}
$$

The leading correction in the first comparison cancels
in the normalized moment. The latter applies also at
exact zeros of $P_m^\eta$. It improves the prior per-site
cost $u(1+\log\beta)/\beta$ where the ranges overlap.

## 2. Fieldwise bounds on a common event

Fix $B>0$. Intersect the mass trace event and the
[smoothed singular count (1)](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**
with parameter $2B$ in both. The intersection $\mathcal A$
has pure complement of probability at most $e^{-BVq^2}$.
Use
$F_m^\eta(t)=\tfrac14\operatorname{Tr}
\log(D_W^\eta(m)^*D_W^\eta(m)+t^2)$ on all complex slots.
The trace at $t=\beta^{-1}$ is at least the log of the
floor product. Its change from the thermal seam is at most
$CN^3\log\beta$, since only $8N^3$ sites at most meet
changed links. Singular value counts change by at most
the rank of this difference, and both log weights, floored
or regularized, have variation at most $C(1+\log\beta)$
on $[0,9]$.

If the least singular value is at least $u/2$, on
$\mathcal A$ the gap from $\log|P_m^\eta|$ to
$F_m^\eta(\beta^{-1})$ is at most $C_B V\beta^{-2}$.
In fact for the dyadic lower edges $v=2^j u/2\le9$,
$j\ge0$, interlacing and the count give

$$
 \sum_{i\ {\rm complex\ slots}}\frac1{\sigma_i^2}
 \le C_B\sum_{\substack{u/2\le v\le9\\{\rm dyadic\ edges}}}
                 \frac{V(v^4+q^4)+N^3}{v^2}
 \le C'_B V(1+q^4/u^2+1/(Nu^2))\le C''_B V .
$$

Here $\sigma_i$ are the singular values with full
multiplicity. Apply $\log(1+x)\le x$ to
$x=\beta^{-2}/\sigma_i^2$. This gap condition always
holds at $+u$, so its floor is inactive. By the mass
trace and $N^3\log\beta+V\beta^{-2}=o(Vs)$,

$$
 \log\frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}
 \le f(m)-f(+u)+V(u-m)a/\beta+C_B Vs
                               \qquad\text{on }\mathcal A.           \tag{2}
$$

When the numerator has gap at least $u/2$ the reverse
bound holds with error $-C_B Vs$ and its floor product
is $|P_m^\eta|$.

## 3. Exceptional histories and the positive anchor

Use [transported resolvent (2)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**
with [the all-side extension §2](../joint65_20261211/wilson_signed_comparison_dec12.md)
**1b60d1049d5084f067b900aaf554094ca3f539dd**.
By §2 interlacing, on the entire domain

$$
 |\log C_m^\eta(\beta^{-1})-f(m)|
 \le C[(1+E)(1+\log\beta)^2+V\beta^{-4}+N^3\log\beta].
$$

By the [pure bound after (4)](../wilson_signed_electric_flux/README.md)
**a05dd65782d515e86dafe15a0d18e70575f8b251**,
$\log\mathbb E_{\rm g} e^{\beta E/2}\le 9V\log 2$.
Raising that exponential to any power
$C_p(1+\log\beta)^2/\beta<1$ and using concavity shows
the log moment of the exponential of any fixed multiple
of the displayed majorant is $O_p(V(1+\log\beta)^2/\beta)$.
This is $o(Vq^2)$. In particular
$|\log(Z_4(+u)/Z_{\rm g})-f(+u)|=o(Vq^2)$ by using
both first and inverse moments and Cauchy–Schwarz.
The center costs $O(Vu/\beta)=o(Vq^2)$.

For every fixed $p\ge0$ it follows that

$$
 \mathbb E_{+u}^{(4)}
 \left[\mathbf1_{\mathcal A^c}
 \left(e^{f(+u)-f(m)-V(u-m)a/\beta}
          \frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}\right)^p\right]
 \le e^{-BVq^2/3}.                                                   \tag{3}
$$

Indeed in pure units the powers of the freely normalized
products are $p,1-p$. Cauchy–Schwarz against the indicator
gives log cost at most $-BVq^2/2+o(Vq^2)$ including
the anchor normalization. Combining (2) and (3) bounds
the same expectation without the indicator by $e^{C_p Vs}$.
At $p=1$ and $\eta=i$ use $P_m^{(i)}\le C_m^{(i)}$
for the upper pressure bound. It remains to prove a
lower bound for the actual signed denominator.

## 4. Keeping the negative-mass sign

First take $8\mid N$. Use $R=u/2048$ in the
[Gaussian restriction (1)](wilson_gaussian_restriction_dec12.md)
**81db7883b8dac9461a4493044bf8440fa6d6ae2f**.
For the original face weight $k$ and its central positive
definite restriction $k_R$ write
$w_R=\prod_{f\ {\rm faces}} k_R(U_f)/k(U_f)$.
Then $0\le w_R\le1$ and $\beta R^2\ge\beta^{1/4}/2048^2$.
With $D=C\beta^{1536}e^{-c\beta R^2}$ the integrated
comparisons give

$$
 Z_4(-u;k)\ge Z_4(-u;k_R),\qquad
 \mathbb E_{+u}^{(4)}w_R
   =Z_4(+u;k_R)/Z_4(+u;k)\ge e^{-VD}.
$$

Use (3) with $p=0$ and $D=o(s)$ to get
$\mathbb E_{+u}^{(4)} w_R\mathbf1_{\mathcal A}
\ge e^{-VD}-e^{-BVq^2/3}\ge\tfrac12 e^{-VD}$.
The estimate permits $VD$ large.
By [restricted sign (1)](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**,
$P_{-u}^{(4)}>0$ with gap at least $u/2$ on the
support of $w_R$. Only inside this restricted integral
can we drop $\mathcal A^c$ for the lower bound. Hence

$$
 \begin{aligned}
 \frac{Z_4(-u;k)}{Z_4(+u;k)}
 &\ge \mathbb E_{+u}^{(4)}
 \left[w_R\mathbf1_{\mathcal A}
               \frac{P_{-u}^{(4)}}{P_{+u}^{(4)}}\right]\\
 &\ge \tfrac12\exp[f(-u)-f(+u)+2Vu a/\beta-C_B Vs-VD].
 \end{aligned}
$$

Now take $n=8\lceil N/8\rceil$ at identical $\beta,u$.
The [signed surface estimate (1)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**
and [spin comparison (1)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**
bound the change in each log vacuum density by $C/N$
between the two sides and either choice $i=1,4$.
The corresponding free thermal densities change by
$C/N$ by [the free symbol §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**,
as in opposite masses §4. Integrate the gradient bound
$C/|p|$ off the cells next to zero momentum. The latter
cost $C(1+\log N)/N^4$ by temporal antiperiodicity.
The correction $2ua/\beta$ in density units is exactly
the same on both sides. Since $1/N=o(s)$ the lower
pressure bound transfers, including the spin change
at $+u$. Finally divide the unrestricted bound after
(3) by the $p$th power of this centered lower ratio.
The free and quadratic terms cancel, proving (1).

[Exact checks](check_wilson_centered_pressure_dec15.py)
cover floor and rank inequalities, the two signs, the
positive change of measure, the restricted lower bound
and density transfer. The bound $C_p Vs$ is extensive.
It supplies no bounded absolute-to-signed ratio in
the limit and no lower bound on an odd physical signal.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
