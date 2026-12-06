# Reconstructing every massless terminal word at one positive physical mass

Task __overlap-adjoint-20261205__, [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C08/C14. Li Botao, operator. Input main __375cd9b871d9420c86109e169a6b32a24b8e8e0d__. Keep $N=32\cdot3^n$, $V=N^4$, $\beta=3\log N/\pi^2$, $\eta=\beta^{-1/30}$, and the original mass deformation $D_m=m+(1-m)D$. The November [massive minor construction](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Finite/Minors.lean#L45-L74) keeps complementary minors. Here those minors are used at growing insertion order, with the original adjoint Majorana orientation.

Fix any dimensionless physical mass $\mu>0$. At fine mass $s=\mu/N$, use the integrated scalar insertion
$$
 \tfrac12\lambda^T C(1-D)\lambda .
$$
It is the derivative of the true positive Berezin exponent. Write $F_m(U)$ for the undivided coefficient of any one ordered physical word with unit-bounded, mass-independent rows at width $b$ satisfying $b\eta\ge12$. This includes the vacuum and the entire top. At a gauge field $U$, the derivative $F_s^{(j)}$ inserts the $j$th power of this scalar into the same massive word including its blocking contacts. Define the signed estimate
$$
 {\cal T}_h F_s=\sum_{\substack{0\le j\le h\\ {\rm mass\ insertions}}}
                  \frac{(-s)^j}{j!} F_s^{(j)},\qquad
 h=\left\lceil V\beta^{-1-1/80}\right\rceil .
$$
For all sufficiently large $N$, simultaneously in the allowed widths and word degrees,
$$
 \frac1{Z_0}\int |{\cal T}_h F_s-F_0|\,d\mu_\beta
 \le e^{-2V\beta^{-1/80}} .                                         \tag{1}
$$
Here $d\mu_\beta$ is the complete fine gauge weight and $Z_0$ its integral against the massless vacuum $p_0$. One massive measure gives all integrals: divide by $Z_s$ and each derivative becomes an ordinary normalized reading with scalar insertions in that measure. This does not require fitting an observable as a function of mass.

### Remainder in the original massless units

Let $p_\eta$ be the capped product of the massless singular values in [the absolute minor bound](ordinary_source_mass_and_crossing_tail.md). On the complex circle of radius $\rho=\beta^{-1/12}$ centered at $s$, one has $|m|\le2\rho$ at large $N$. Each fine singular value of $CD_m$ is at most the corresponding capped singular value times $1+2\rho/\eta$, by $\|1-D\|\le1$. The complementary-Pfaffian and noise pairing estimate in equation (4) of that proof therefore gives
$$
 \sup_{|m-s|\le\rho}|F_m(U)|
 \le p_\eta(U)e^{12V\rho/\eta}
       \big(\sqrt{c_b}+(b\eta)^{-1/2}\big)^k
 \le p_\eta(U)e^{12V\beta^{-1/20}} ,
$$
where $c_b=(1-b^{-1})/2$ and $k$ is the word degree. The left side includes complex masses only to estimate a polynomial. The actual input at $s$ is the positive massive theory. Equation (1) of the cited bound gives $\int p_\eta\,d\mu_\beta/Z_0\le e^{CV\beta^{-1/40}}$. Cauchy's coefficient estimate at $s$, followed by summation of the tail from $h+1$, gives the integrated error at most
$$
 \frac{(s/\rho)^{h+1}}{1-s/\rho}\,
     \exp[CV\beta^{-1/40}+12V\beta^{-1/20}].
$$
Indeed $\log(\rho/s)=(\pi^2/3)\beta-(\log\beta)/12-\log\mu$. The leading negative logarithm divided by $V\beta^{-1/80}$ tends to $-\pi^2/3<-2$. This proves (1), also for either neighbor $h-1,h+1$.

For any bounded spectator $|f|\le1$, form the ratio of $\int f{\cal T}_hF_s\,d\mu_\beta$ to the same Taylor estimate for the integrated vacuum. The latter differs from $Z_0$ by at most $e^{-2V\beta^{-1/80}} Z_0$, so is positive for large $N$. The integral of $|F_0|/Z_0$ is at most $e^{CV\beta^{-1/40}}$. The triangle inequality in this ratio proves
$$
 \left|\frac{\int f{\cal T}_hF_s\,d\mu_\beta}{\int {\cal T}_h p_s\,d\mu_\beta}
       -\frac{\int f F_0\,d\mu_\beta}{Z_0}\right|
 \le e^{-V\beta^{-1/80}} .                                           \tag{2}
$$
The common $Z_s$ cancels when the inputs are evaluated as normalized massive correlation functions. This is an absolute error per unit-row word. In particular the massless word may saturate exact zero modes at links for which the massless vacuum is identically zero.

### Upper and lower tests from positive scalar moments

For the vacuum $p_m$ and the full terminal top $T_b(m)$, all coefficients in their fine mass variable $m$ are nonnegative at each field. For the first this is the [quartet mass formula](spectral_mass.md). For the second put $t=(bc_b)^{-1}$ and let $P=Q_b^*Q_b$. The top coefficient equals the positive Pfaffian with quadratic matrix $C(D_m+tP)$, times $c_b^{r/2}$ for terminal complex rank $r$. In the [quaternionic occupation law](chiral_occupation_source_integral.md) there are $r/2$ terminal lines. At fixed field denote by $K_{\rm out}$ and $K_{\rm in}$ the numbers of mismatches with the reference chirality outside and inside these lines. The positive top at any $0\le m<1$ equals
$$
 T_b(m)=\big[c_b(1+t)\big]^{r/2}
   \mathbb E\!\left[
    m^{K_{\rm out}}\left(\frac{m+t}{1+t}\right)^{K_{\rm in}}\,\middle|\,U
              \right].                                                \tag{3}
$$
Indeed factor $1+tP$ on the left of $D_m+tP$. The remaining matrix is $u+(1-u)D$ with line masses $u=m$ on the exterior and $u=(m+t)/(1+t)$ on the terminal space. The remaining matrix is similar to $u+(1-u)^{1/2}D(1-u)^{1/2}$. Apply the occupation polynomial to its determinant. The original and the symmetric-conjugate Pfaffians both have positive orientation for $0<m<1$, so taking the determinant square roots gives the stated identity; continue to zero. This identifies the whole polynomial in $m$. Formula (3) includes every gauge index.

For either of these two nonnegative-coefficient polynomials let $2j$ be the smallest even integer at least $h$. At every field the two consecutive partial sums enclose the massless coefficient:
$$
 {\cal T}_{2j-1} F_s\ \le\ F_0\ \le\ {\cal T}_{2j} F_s .
$$
On a monomial of positive degree $d$, the partial sum at order $h'<d$ is $s^d(-1)^{h'}\binom{d-1}{h'}$. It is zero at $h'\ge d$. A constant is unchanged. Thus the integrated gap is exactly $s^{2j}\int F_s^{(2j)}d\mu_\beta/(2j)!$, which is nonnegative. Both endpoints use only scalar moments at $s$. Apply the lower numerator and upper denominator to the original top-to-vacuum ratio for a lower estimate, and the upper numerator and lower denominator for an upper estimate. The denominators are positive at large $N$ by (1), and the integrated lower numerator is positive there uniformly over the allowed widths: $T_b(0)\ge c_b^{r/2}p_0$ by contact and accretivity, $c_b\ge1/3$, and $r=12V/b^4\le12^{-3}V\beta^{-2/15}$. This lower endpoint exceeds the absolute truncation error for large $N$. By (1)–(2) the two ratios differ by at most $C e^{-V\beta^{-1/80}}$. This gives a two-sided massless test entirely in terms of one positive physical mass. A uniform estimate of the massive alternating moment ratio, including its signed cancellations, is still needed to close C14.

Signed by OpenAI Codex.
