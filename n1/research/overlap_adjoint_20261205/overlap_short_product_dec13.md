# A single short spectral product for the full physical overlap source

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Physical mass and exact null spaces

Use the original [joint contact theorem (1)–(3)](overlap_joint_contact_dec13.md)
**a12142651cb00a9047d38adf5149cf9e5c763b5d** and
[ordered inclusions (2)–(3)](overlap_inclusive_marks_dec13.md)
**5722d24b7e79bf5e00ebeec2f977394499a13c28**.
Here $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ lies in a
fixed compact positive interval and $\eta=\beta^{-1/220}$.
The thermal half overlap $D$ has periodic links and spatial
spin, antiperiodic time and the original smooth collar.
Use $4l=12k$ tested coordinates for any $k$ sites of the
period-32 terminal grid, with their original coisometry
$Q$, $P=Q^TQ$ and $x=x_b=2/(b+1)$.

In the positive-exponent **tagged** integral $F$ the mass
on $\lambda+\chi$ is zero. The fine weight is $\sqrt s$
on $\lambda$ and the separate auxiliary integral with
weight $W_{\rm aux}$ on $\chi$ gives $G_{\rm aux}$ exactly,
including the original division by $\operatorname{Pf}(-C)$.
In the **scalar** $p(M)$ there are no tags and the mass
on $\lambda+\chi$ is $M=s1+xP$.

To make the singular case explicit, for all $s\ge0$,

$$
 \begin{aligned}
 F=0
    &\quad\Longleftrightarrow\quad
       \ker D\cap\ker A\ne\{0\},\qquad
           A=\binom{\sqrt{s}\,1}{b^{-1/2}W_t Q},\\
 p(M)=0
    &\quad\Longleftrightarrow\quad
       \ker D\cap\ker M\ne\{0\}.
 \end{aligned}                                                       \tag{1}
$$

In fact in a unitary basis starting with $\ker D$,
any column in this kernel gives a zero column of the
skew form $CD$ and hence a zero row in the congruence.
The complementary skew block is invertible by rank.
Integrating the kernel variables gives, up to the
nonzero orientation factor, the wedge of their images
under $A$. The lowest tag degree of this wedge times
the remaining Gaussian is exactly the wedge times the
nonzero complementary Pfaffian, since all three contact
and covariance exponentials have constant term one.
Thus deficiency refers to the restriction of $A$ to
the kernel. For the scalar use [exterior (1)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
If $[D+(1-D)M]z=0$ then
$(1+M)z=-(2D-1)(1-M)z$. Unitarity gives

$$
       4z^\dagger Mz=\|(1+M)z\|^2-\|(1-M)z\|^2=0 .
$$

Hence $Mz=0$ and $Dz=0$. The converse follows by
substitution. At $s=0$ the two rank tests agree for
strictly positive $W_t$. At a vanishing weight $F$
can be zero even when the comparator is positive.

## 2. Only the first $L$ quartets

Use the single [calibrated mass (1),(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
Thus $p_m=p(m1)$, $Z_m=\int p_m\,d\mu_\beta$ in the
original gauge weight, $Vm_0^2\le C$, $Z_{m_0}\le2Z_0$.
In increasing order let $v_i$ denote the squared
singular values of $D$ once per quartet. Use

$$
 \begin{aligned}
 z_i&=\frac{x(x+2m_0)(1-v_i)}{v_i+m_0^2(1-v_i)},\\
 Y_L(c)&=\prod_{\substack{1\le i\le L\\{\rm ordered\ quartets}}}
                           \max(1,c z_i),\qquad
 A_L(c)=\frac1{Z_{m_0}}\int p_{m_0}Y_L(c)\,d\mu_\beta .
 \end{aligned}
$$

For $c\ge1$, $l\le L\le N^3/4$ and all large $N$,
uniformly through **the entire** $0\le s\le m_0$,

$$
 \boxed{\begin{aligned}
 0\le\frac1{Z_0}\int [p(s1+xP)-p_s]\,d\mu_\beta
 &\le 2 C\eta A_L(c)\frac{l}{c}(1+1/c)^{l-1}\\
 &\quad+2\left[\left(1+\frac{A_L(c)^{1/L}}c\right)^l-1\right].
 \end{aligned}}                                                       \tag{2}
$$

There is no lower bound on $m_0$ in (2). In the
product $p_{m_0}Y_L(c)$ each of the first $L$ factors
becomes $\max(v_i+m_0^2(1-v_i),c x(x+2m_0)(1-v_i))$.
In particular no division by a massless zero occurs.
A positive result for the expectation at these first
positions would control all later ranks, without a
second pressure or mark-probability hypothesis.

To prove (2), diagonalize $P$ on site and color.
The coefficient positivity of exterior §1 shows the
integrand on the left is nonnegative and increasing
in $s$, since expansion in $s,x$ and subtraction
retains all terms with a positive power of $x$.
It suffices to take $s=m_0$. In ordered inclusions
(2) use $K=L$, $\epsilon=1$. Its product $tq_i$
is now $z_i$. The hit estimate of §3 there gives

$$
 \mathbb E_{m_0}\left[X_b
             \prod_{\substack{1\le i\le j\\{\rm first\ quartets}}}z_i\right]
 \le C\eta\,\mathbb E_{m_0}
             \prod_{\substack{1\le i\le j\\{\rm first\ quartets}}}z_i
 \le C\eta c^{-j}A_L(c) .                                            \tag{3}
$$

Here $\mathbb E_{m_0}$ uses density $p_{m_0}/Z_{m_0}$
and $X_b$ sums the largest $4L$ eigenvalues of the
origin-averaged full projection divided by $12\cdot32^4$.
Indeed cancel $t^j$ in the first inequality of (3).
The two expectations then insert the indicator that the
first $j$ positions are marked, with and without $X_b$.
Conditioning on the total count, the density bound
$\binom{3V}j$ and the estimate above the free mean
in ordered inclusions §3 are unchanged. They used only
$r\le1$ for this first event. The restriction $r\le1/2$
of that theorem entered the **later** count summation,
which we replace here. The second inequality of (3)
uses $j\le l\le L$.

Since $z_i$ decreases, at every field
$(c z_{L+1})^L\le Y_L(c)$. Concavity for $j/L\le1$ gives

$$
 \mathbb E_{m_0}\prod_{\substack{L<i\le L+j\\{\rm later\ quartets}}}z_i
           \le c^{-j}\mathbb E_{m_0}Y_L(c)^{j/L}
           \le c^{-j}A_L(c)^{j/L}.                                  \tag{4}
$$

Apply (3) and (4) in the origin-averaged expansion.
Use translation invariance of the integral, the binomial
theorem and its first derivative, absorbing the factor
two on the hit into $C$. This proves (2).

## 3. Length and the free thermal scale

Set $L=\max(l,\lceil\log\beta\rceil)$. If $A_L(1)\le C/\eta$
then $A_L(1)^{1/L}\le\exp(1/220+o(1))$. Thus (2) suffices
for the joint bound in massless units by joint contact
(1), with all independent fine tags and the supremum
over all finite terminal weights. More generally if
$c\to\infty$ and $A_L(c)=O(1/\eta)$ then (2) is $O(1/c)$.
This last rate is for the scalar excess.

As a check of this criterion use the **free** thermal
quartets at the same $m_0$ and $x$. Write $Y_{L,\rm f}$
for the corresponding product. For $c=a\sqrt{\log\beta}$
with fixed $a>0$ satisfying

$$
       \frac{3\cdot64^4}{4\pi^2}a^2<\frac1{220},
$$

we obtain

$$
 \boxed{\displaystyle
    \log Y_{L,\rm f}(c)=
              \frac{3\cdot64^4}{4\pi^2} c^2+O(c^{3/2}) .}           \tag{5}
$$

Indeed $v_{i,\rm f}\ge c_0/N^2$ by the free thermal gap.
On $v_{i,\rm f}\le 2c x^2$ the ratio of $z_i$ to
$x^2/v_{i,\rm f}$ is $1+O(1/N+c/N^2)$, by $m_0\le C/N^2$.
Both products have unit factors outside this interval.
The [free count in spectral windows §§2–3](overlap_spectral_windows_dec13.md)
**3297f2f010255e1e4d81b460b17a854f1e6c18b4**
or its [quartet version §1](overlap_conditional_low_marks_dec13.md)
**489b35a2e13f97e638ec64b01c4f20374acca464** gives

$$
 K_{\rm f}(\sqrt y)
  =\#\{i:v_{i,\rm f}\le y\}
  =\frac3{2\pi^2}Vy^2+O(Vy^3+Vy^{3/2}/N).
$$

At $y=2cx^2$ the leading term divided by $\log\beta$
tends to $6\cdot64^4 a^2/\pi^2<8/220$, and the error
divided by $\log\beta$ vanishes. Thus all affected
positions occur before $L$. The function
$\max(0,\log z)$ is Lipschitz in $\log z$ with
constant one. The total logarithmic replacement error
is at most $C c^2(1/N+c/N^2)$. After replacement,

$$
 \begin{aligned}
 \log Y_{L,\rm f}(c)
   &=\int_0^{c x^2}K_{\rm f}(\sqrt y)\,\frac{dy}y+o(1)\\
   &=\frac3{4\pi^2}V c^2 x^4
           +O(Vc^3 x^6+Vc^{3/2}x^3/N)+o(1).
 \end{aligned}
$$

Use $Nx=64/(1+32/N)$ to conclude (5).
Consequently $\eta Y_{L,\rm f}(c)\to0$. The interacting
expectation $A_L(c)$ is still open. The window estimate
at $u_0=\sqrt{\log\beta/\beta}$ does not extend by this
calculation to the active interval in (5).

[Exact checks](check_overlap_short_product_dec13.py)
cover unequal-weight rank deficiency, the clipped factors,
the binomial and concavity bounds, and the count integral.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
