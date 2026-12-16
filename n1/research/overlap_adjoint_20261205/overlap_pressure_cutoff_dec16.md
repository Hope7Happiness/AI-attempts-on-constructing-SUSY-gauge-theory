# A smaller overlap cutoff from the logarithmic spectral cost

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. A simultaneous event in vacuum units

Retain the original massless adjoint half overlap
$D$ with charge $C$, positive Majorana exponent,
periodic gauge and spatial spin, antiperiodic time,
smooth collar measure $d\mu_\beta$, $N=32b$,
$b=3^i\ge3$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval and $x_b=2/(b+1)$.
Write $v_l$ for one squared singular value per
quartet, $D_m=D+m(1-D)$, $p_m^{\rm sea}=\operatorname{Pf}(C D_m)$,
$Z_m=\int p_m^{\rm sea}\,d\mu_\beta$. Use
$s=\beta^{-221/220}$ as in
[logarithmic cost (1),(7)](overlap_logarithmic_cost_dec13.md)
**fab3712802ffa5f5e131a1cf3d86986ab8e60672**.

Given any fixed $B>0$, choose $C_B$ sufficiently
large. Then the event

$$
 \mathcal G=\left\{
   \operatorname{rank}_{\mathbb C}
       \mathbf1_{\{|D|\le N^{-1/6}\}}
                      \le C_B V s/\beta\right\}
$$

obeys, simultaneously at sufficiently large $N$,

$$
 \boxed{\displaystyle
   \sup_{0\le y\le N^{3/2}}\frac1{Z_0}
       \int_{\mathcal G^c} p_{x_b\sqrt y}^{\rm sea}\,d\mu_\beta
                         \le e^{-B V s}.}                            \tag{1}
$$

In particular the rank includes all zeros.
Indeed $0\le m=x_b\sqrt y\le64N^{-1/4}$.
By $D_m^*D_m=D^*D+m^2(1-D^*D)$ every coordinate
counted on the left of the rank test has massive
singular value at most $2N^{-1/6}$ eventually.
Use (7) of logarithmic cost in the physical sea
with $\delta=2N^{-1/6}$, $h=s^{1/4}$ and tail
parameter $A V s$. Its denominator obeys

$$
   \log(h/\delta)=\tfrac16\log N
                 -\tfrac{221}{880}\log\beta-\log2\ge c\beta
$$

eventually. The numerator is $(2C_0+2C_1+4A)Vs$.
The rank is a function of the links, so the
joint probability bound there gives sea probability
at most $e^{-2A V s}$ of failing $\mathcal G$
with the corresponding $C_B$. By
[coefficient laws (3) and §3](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**,

$$
 \log(Z_m/Z_0)\le C V (m^2+m/\beta+s)\le C' V s.
$$

Take $2A\ge B+C'$. This proves (1) with one
choice of the event for the whole mass range.

## 2. Both estimates with the new rank

Let $N^{-1}\le d\le N^{-1/4}$.
Use the spatial weight $w_L$ and tree product
of [smooth bands (1)–(5)](overlap_smooth_bands_dec16.md)
**20b7ed7acf19129e967b35f7363a7f9819d4df56**,
so $L(0)=1$, $L\ge1$ and $L$ is 1-Lipschitz.
Set

$$
       \epsilon_L=
       \frac{L(\log(Nd))}{N d^3}\sqrt{\frac{s}{\beta}} .
$$

On $\mathcal G$, with $K$ the centered inverse
on the kernel complement and $K_{\le d}$ its
smooth low part as in smooth bands §1,

$$
 \boxed{\begin{aligned}
 \sqrt{H_L(K-K_{\le d})}&\le C_{\phi,B}\epsilon_L,\\
 \sum_{\substack{\sqrt{v_l}>d\\{\rm quartets}}}
  x_b^2\,\frac{1-v_l}{v_l}\,(N\sqrt{v_l})^{-4}
            L(\log(N\sqrt{v_l}))^2
      &\le C_B'\epsilon_L^2.
 \end{aligned}}                                                       \tag{2}
$$

For the first line use smooth bands (1). At $t=2^q d$
with $4t\le N^{-1/6}$ the complex rank $n(4t)$ there
is at most $C_B V s/\beta$. Thus the sum of these
terms is at most $C_{\phi,B}\epsilon_L$, since
$\sqrt V=N^2$ and
$L(\log(Nt))\le(1+q\log2)L(\log(Nd))$.
For $4t>N^{-1/6}$ use $12V$ for the rank.
Relative to the preceding bound the resulting sum
costs at most

$$
 C\sqrt{\beta/s}
   \sum_{\substack{2^q>N^{1/12}/4\\{\rm dyadic\ levels}}}
                   (1+q)2^{-3q}
       \le C'\sqrt{\beta/s}(1+\log N)N^{-1/4}\longrightarrow0 .
$$

The implication on $2^q$ follows from $d\le N^{-1/4}$.
For the second line use $t<\sqrt{v_l}\le2t$ at the
same scales. One term is at most
$C(Nt)^{-6}L(\log(Nt))^2$ by the Lipschitz bound
and $Nx_b\le64$. The sum within a band costs at
most $C n(4t)$ times that number. The sum of these
nonnegative bounds is at most a constant times
the square of the band sum just estimated.

## 3. The smaller intervals

For the fieldwise square-root difference $E_{k_+,k_-}(d)$
integrated as in [coherent cutoff (1)–(6)](overlap_coherent_cutoff_dec16.md)
**6d42ff1c6b0883290b70f063d06636fe1b93b6f5** at
**3e86590436618acd37556908fa28975b6b954e76**,
take $B=1$. Equation (2) of that note now holds with
$\epsilon_L$ in place of its $\epsilon$ and
$e^{-Vs/2}$ in place of $e^{-V\sigma/4}$. Indeed use
(2) here in the nonempty matching estimate on
$\mathcal G$. On its complement dominate by the
mass polynomial at $y=1$ in (1) and take the square
root. The comparisons (5)–(6) there follow with
the same replacements.

For the marked polynomial $F_{j_*}(y,d)$ of
[weighted tail (1)–(3)](overlap_weighted_tail_dec16.md)
**8e318cdd64ab406c5373b8433e192205900c0f6f**
take $L(t)=1+t$. Its actual coefficients and
normalization are unchanged. Now for any degree
cutoff $0\le j_*\le3V$ and $0\le y\le N^{3/2}$,

$$
 \boxed{\displaystyle
  1\le\frac{F_{j_*}(y,1)}{F_{j_*}(y,d)}
     \le \exp(C y\epsilon_L^2)+e^{-V s}.}                            \tag{3}
$$

Indeed on $\mathcal G$ the second line of (2)
bounds the sum of the high weights, so each
coefficient of degree $p$ in their product of
linear factors is at most $(C\epsilon_L^2)^p/p!$.
On $\mathcal G^c$ the entire polynomial at this
$y$ is dominated by the integrand of (1) at
the same $y$. Sum as in weighted tail §4 using
$F_{j_*}(y,d)\ge1$.

Since $\sqrt{s/\beta}=\beta^{-441/440}$ the
following two choices give explicit endpoints.
Take $L_N\ge1$ with $d$ inside the stated range.

* For $L(t)=1+t$ use $d=L_N N^{-1/3}\beta^{-1/1320}$.
  Then $\epsilon_L\le C L_N^{-3}$ because
  $1+\log(Nd)\le C\beta$. This applies to both
  the fixed tree and (3).
* In the spatial test alone use
  $L(t)=1+\min(t,a+|t-\log(Nd)|)$, $a\ge0$,
  with $d=L_N N^{-1/3}\beta^{-147/440}$.
  Then $\epsilon_L\le (1+a)L_N^{-3}$.
  The inverse tree test is bounded by smooth
  bands (5). Its limiting short-distance tail
  vanishes when $a\to\infty$.

In each case $L_N=1$ with bounded $a$ gives
bounded comparison at fixed $y$ where relevant.
Taking $L_N\to\infty$ and $a=L_N$ in the second
case gives vanishing comparison error in the
relative sense of coherent cutoff (6). In the
first case $y=o(L_N^6)$ in the stated range
makes (3) tend to one, independently of $j_*$.
Neither estimate bounds the remaining low
readings. The comparison includes the forced
zero marks and the original full kernel.

[Exact diagnostics](check_overlap_pressure_cutoff_dec16.py)
test the mass window, rank tail exponents, both
cutoff powers and the coefficient comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
