# Diffuse Wilson sources and the square inverse at the kinetic endpoint

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87**.

We prove the [diffuse proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7681348264)
and increase the admissible size of every measurable weight.
We also keep the rate above a variable low spectral interval.

## 1. Bounds

Use the entire signed Wilson family and notation of
[localized sources §§1–4](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472**. In particular $V=N^4$, $\beta=4/g^2$,
$\beta/\log N$ is in a fixed compact positive interval,
$-c g^2<m\le1/2592$, $0<c<c'<\alpha_*$ fixed.
Take $q=(\log\beta)/\sqrt\beta$ as in
[inverse moments (2)–(5)](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**.
Write $H=1+\log\beta$, $J=1+\log(1+\beta q^2)$.
Let $D$ be a deterministic upper bound on
$\sqrt V\max_i w_i^2$, allowing **measurable**
real diagonal $W$ on the original tags.

For $D$ bounded independently of $N$ we obtain

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int\|Z(W\eta;U)-{\cal F}_W\|_1\,d\mu_\beta
 &\le C D\sqrt J\,e^{C D^2J}+Ve^{-\kappa/g^4},\\
 \frac1{Z_m}\int\|Z(W\eta;U)\|_1\,d\mu_\beta
 &\le e^{C D^2J}(1+Ve^{-\kappa/g^4}).
 \end{aligned}}                                                     \tag{1}
$$

The same applies to any finite rectangular map with
$TT^\dagger\le W^2$. This is the Hilbert norm at squared
radius one over every exterior degree. In particular
$D=L_0/\sqrt H$ gives the proposed
$C e^{C L_0^2}(L_0\sqrt{J/H}+V e^{-\kappa/g^4})$
at any fixed $L_0$. The comparison vanishes whenever
$D\sqrt J\to0$, including $D=1/J$.

Let $A=\mathrm{chir}\,D_W(m)$ and write
$X=A^{-1}-K$ where invertible. On the intersection of
$G$ (empty bad set) and the geometric event $\mathcal A$
of inverse moments §2, we prove

$$
 \boxed{\begin{aligned}
 V^{-1}\|X\|_{\rm HS}^2&\le C J,\\
 V^{-1}\|\mathbf1_{\{|A|>s\}} X\|_{\rm HS}^2
 &\le C\left[q^4/s^2+\beta^{-1}\log^3(2+1/q)\right]
                  \quad(q^2\le s\le q).
 \end{aligned}}                                                     \tag{2}
$$

Here the indicator is a spectral projection acting on
the output rows in the estimate. The inverse and source
polynomial in (1) retain all modes.

## 2. Two counts and the spectral tail

By [residual inverse (1)–(2)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654** on $G$,
$|A|\ge c_0/\beta$ with $c_0>0$ fixed, also for $m\ge0$.
Above that lemma's upper endpoint use accretivity and
take $G$ to be the full space. For the count $n(t)$
of absolute eigenvalues through $t$, on $G\cap\mathcal A$
inverse moments (3) gives

$$
 n(t)\le CV\min(t^2,t^4+q^4)\quad(c_0/\beta\le t\le1).
$$

Indeed $\max(0,-m)\le4c/\beta$ and $V/\beta^2\to\infty$.
For large $\beta$, $c_0/\beta<q^2<q<1$. In an orthonormal
basis $u_i$ of eigenvectors of $A$ with eigenvalues $\lambda_i$,

$$
 \begin{aligned}
 V^{-1}\sum_{\substack{|\lambda_i|\le q\\{\rm eigenstates}}}
 |\lambda_i|^{-2}
 &=\frac{n(q)}{V q^2}+\frac2V\int_0^q n(t)t^{-3}dt\\
 &\le C\left[q^2+\int_{c_0/\beta}^{q^2}t^{-1}dt+
                              q^4\int_{q^2}^q t^{-3}dt\right]\\
 &\le C'\big[q^2+\log(\beta q^2/c_0)+1-q^2\big]\le C'' J .
 \end{aligned}
$$

With $s<|\lambda_i|\le q$ the sum divided by $V$ is at
most $n(q)/(Vs^2)\le Cq^4/s^2$. For $X^\dagger u_i$
on either list use twice the inverse cost plus twice
the squared list norm of $K^\dagger$, at most $C V q^2$
by inverse moments (5) at an enlarged constant times
$q$. In the second case $q^2\le q^4/s^2$.

On a dyadic band $v<|\lambda_i|\le2v$ starting at $q$
use $X=-A^{-1}(AK-1)$. The number of rows is at most
$V\min(4,Cv)^4$ by the count and the total dimension
$12V$. By the second estimate of inverse moments (5),

$$
 \frac1V\sum_{\substack{v<|\lambda_i|\le2v\\{\rm eigenstates}}}
 \|X^\dagger u_i\|^2
 \le\frac1{Vv^2}
 \sum_{\substack{v<|\lambda_i|\le2v\\{\rm eigenstates}}}
 \|(AK-1)^\dagger u_i\|^2
 \le C\beta^{-1}\log^2(2+1/v).
$$

The stencil norm is bounded, so at most
$C\log(2+1/q)$ bands occur. This proves both lines
of (2) including the lowest and highest eigenvalues.

## 3. Exponentiating on the original law

For any matrix $M$, $\|WMW\|_{\rm HS}\le
D\|M\|_{\rm HS}/\sqrt V$. The squared norm of $K$ is
at most $CV$ everywhere by the summable square of the
transported free $r^{-3}$ bound in
[geometric transport §3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**.
Thus on $G\cap\mathcal A$ both weighted two-forms and
their difference cost at most $C D\sqrt J$ by (2).
Right multiplication by $\mathrm{chir}\,C^{-1}$ is unitary
before applying the weights. Apply localized sources (2)
and use $P_m>0$ there. Its integrated mass divided by
$Z_m$ is at most $1+Ve^{-\kappa_1/g^4}$ by
[full remainder (1)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.

On every $\Omega_S$ the shifted $G_S$ has squared
Hilbert–Schmidt norm at most $CVH$ by residual inverse (2),
or by accretivity above its endpoint. The two-form cost
is then at most $CD\sqrt H$. On $G\setminus\mathcal A$
the integrated mass is at most $Ce^{-c_1 Vq^2}$ by inverse
moments §§2,4. Specifically at negative mass the positive
anchor $M/\beta$ for fixed $M>4c$ has exceptional cost
$e^{-c_2 V q^2}$. The density of $|P_m|d\mu_\beta/Z_m$
relative to that anchor has second moment at most
$C e^{C V (M/\beta)q^2}$, absorbed by Cauchy–Schwarz.

On $G^c$ apply the product estimate, localized sources (3)
with $\sum_{i\ {\rm coordinates}}w_i^4\le12D^2$,
and full remainder (1), including the degree zero reading
for the comparison. The absolute integrated cost of both
polynomials on all exceptional sets is at most

$$
 C e^{CD^2 H}(e^{-c_1 V q^2}+Ve^{-\kappa_1/g^4})
                           \le V e^{-\kappa/g^4}
$$

after decreasing $\kappa$, since $H=o(g^{-4})$ and
$Vq^2g^4\to\infty$. This proves (1) by pointwise bounds,
without stationarity of the weights. No sign choice or
gap assumption on an unshifted bad field has been used.
The result does not locate a physical Ward root.

[Exact checks](check_wilson_diffuse_sources_dec13.py)
test the two count primitives, the truncated sums, dyadic
decomposition and weighted square bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
