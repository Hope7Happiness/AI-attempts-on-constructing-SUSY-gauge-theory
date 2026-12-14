# Which mixed mass counts can change the joint overlap normalization?

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4**.

## 1. Two different changes under the integral

Use the [complete fine increment (1)](overlap_fine_increment_dec14.md)
**ba30cc1a942e39e8998ca94dd7765e696ee681a3**
and [fine degree tails (1)–(4)](overlap_fine_degree_tail_dec14.md)
**0bc0a17ff46efc338657ef73f1575b183880c527**.
We extend the [increment proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7690752824)
to the larger squared weight $x\rho u^R$. At this scale
the change of norms vanishes absolutely. The norm of
the change satisfies a different bound.

Keep the thermal adjoint half overlap at physical mass zero,
positive exponent and auxiliary division, original smooth
gauge collar $d\mu_\beta$, periodic links and spatial spin,
antiperiodic spin time, $N=32b$, $b=3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval.
Use $k$ tested sites on the terminal grid, $1\le k\le32^4$,
$R=6k$, transported projection $P=Q^T Q$, $x=2/(b+1)$,
$\eta=\beta^{-1/220}$. Keep all $2R$ terminal tags of
$\chi_b$ with arbitrary finite real weights $W_t$ constant
per charge pair and both independent fine lists of weight
$\sqrt s$ in the undivided polynomial $F(s,W_t)$.
The Hilbert coefficient norm is $\|\cdot\|_1$ and the
divisor $\|G_t\|_1$ uses just the terminal contact.
For the untagged insertion $p(M)$ put $Z_m=\int p(m1)\,d\mu_\beta$.
Use [calibrated sea (1),(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
with $m_0=xu$, $u\le C/N$, $Vm_0^2\le C$, $Z_{m_0}\le2Z_0$.

Write $p_*=p(xP)$, $p_+=p(s1+xP)$, and put

$$
 \begin{aligned}
 T&=\frac1{Z_0}\int p_*\,d\mu_\beta,\qquad
 \Delta=\frac1{Z_0}\int(p_+-p_*)\,d\mu_\beta,\\
 D(s)&=\frac1{Z_0}\int\sup_{W_t}
 \frac{\|F(s,W_t)\|_1-\|F(0,W_t)\|_1}{\|G_t\|_1}\,d\mu_\beta,\\
 I(s)&=\frac1{Z_0}\int\sup_{W_t}
 \frac{\|F(s,W_t)-F(0,W_t)\|_1}{\|G_t\|_1}\,d\mu_\beta .
 \end{aligned}
$$

The first scalar $T\ge1$ is the original terminal
normalization in these units. For $0\le s\le m_0$,

$$
 \boxed{\begin{aligned}
 c_R[\Delta+(Vs^2+sx)T]&\le D(s)\le C_R[\Delta+(Vs^2+sx)T],\\
 D(s)&\le I(s)\le\sqrt{D(s)[2T+D(s)]}.
 \end{aligned}}                                                     \tag{1}
$$

In particular for $0<\rho\le1$,

$$
 \boxed{\begin{aligned}
 D(x\rho u^R)&\le C_R\rho\eta,\\
 I(x\rho u^R)&\le C_R\sqrt{\rho\eta T},\\
 I(x\rho u^R/T)&\le C_R\sqrt{\rho\eta}.
 \end{aligned}}                                                     \tag{2}
$$

Thus at $s=x\rho u^R$ boundedness of the **pure terminal**
normalization alone implies a vanishing complete increment.
The last line is unconditional and uses the single scalar
$T$ after gauge integration. No fieldwise factor is retuned.

## 2. Proof of (1)

Let $D_U(s)$ be the supremum in $D(s)$ before integration
and $E=Vs^2+sx$. Use the [joint complex identity (1)–(3)](overlap_joint_complex_contact_dec14.md)
**3747304b6640e4e8f13cf361193d6b7e5b6367ec**
with the same terminal weights at $s$ and zero. Denote
its complex masses by $M_s,M_0$. On each line
$|M_s-M_0|\le s$ and $|M_0|\le xP$ entrywise in the
completed frame. Expanding each monomial of $p$ in the
increment and using its nonnegative coefficients gives

$$
 |p(M_s)-p(M_0)|\le p_+-p_*,\qquad |p(M_0)|\le p_* .
$$

For the whole contact $G$ there, including the auxiliary
weight $\sqrt s$, one has
$1\le\|G\|_1/\|G_t\|_1\le e^{6Vs^2+R s x/2}\le1+C_R E$.
Indeed the auxiliary norm is $(1+s^2)^{3V}$.
On an untested fine coordinate the fourth-power factor
is $1+s^2$. On a tested coordinate of terminal contact
value $t$ it is

$$
 \frac{1+t^2+2sxt+s^2[1+(1-x)^2t^2]}{1+t^2}\le1+s^2+sx .
$$

There are $12V$ fine and $2R$ tested coordinates, the
latter already paired with fine coordinates in this count.
This proves $D_U(s)\le C_R[p_+-p_*+E p_*]$.

For the lower bound evaluate at $W_t=s_b^{-1/2}1$ with
$s_b=(1+b^{-1})/2$. In the common tag list all positive
fine degrees are orthogonal to the zero-fine term.
Multiply the difference of norms by their sum, both in
terminal contact units. The product is the squared
norm of the increment in those units, at least

$$
 c_R\left[p_+^2-p_*^2+
 sx(2R p_*^2-2x p_*p_*')+Vs^2p_*^2\right],
       \qquad p_*'=\partial_x p(xP)
$$

by the fixed test in fine increment (1). Since
$p_+-p_*\ge s p_*'$ and $x\le1$, the magnitude of
the subtracted term is at most $p_+^2-p_*^2$.
The bracket is at least $p_+^2-p_*^2$ by the nonnegative
vacancy, and also at least $E p_*^2$. Hence it bounds
$(p_++p_*)[p_+-p_*+E p_*]$ up to a constant, using
$E\le C$ and $p_*(p_+-p_*)\le(p_+^2-p_*^2)/2$.
The sum of norms is at most $C_R(p_++p_*)$ by the
upper argument. If the latter vanishes the desired
inequality is immediate. This proves the first line
of (1) without a pointwise vacuum quotient.

At every weight the sum of norms in these units is
at most $2p_*+D_U(s)$. The same orthogonal identity
and integral Cauchy–Schwarz give the upper bound on
$I(s)$. The reverse triangle inequality gives the lower.

## 3. Counting the mixed terms

Use the [mass-mark law §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
in the same full frame. In
$H_U(v,t)=p(x[vP+t(1-P)])$ let $A,B$ count the mass
degrees on and off the tested rows. They satisfy
$A\le R$, $B\ge0$ and $A+B$ even. Under the normalized
joint law at $(u,u)$ let $q_{ah}=\Pr(A=a,B=h)$,
using the second subscript here as the complementary
count. By fine degree tails (4), $\Pr(A>0)\le C\eta$.
With $d=s/x$ and $r=d/u$, coefficient comparison gives

$$
 \begin{aligned}
 T&=\frac{Z_{m_0}}{Z_0}
 \sum_{\substack{0\le a\le R\\{\rm terminal\ counts}}}
                          q_{a0}u^{-a}\le1+C_R\eta u^{-R},\\
 \Delta&=\frac{Z_{m_0}}{Z_0}
 \left[\sum_{\substack{0\le a\le R\\{\rm terminal\ counts}}}
     q_{a0}u^{-a}[(1+d)^a-1]
 +\sum_{\substack{a\ge0,\ h\ge1\\{\rm joint\ counts}}}
     q_{ah}u^{-a}(1+d)^a r^h\right].
 \end{aligned}                                                       \tag{3}
$$

The $q_{00}$ contribution to $T$ is exactly one.
In $\Delta$ the first sum including its prefactor is
bounded by $C_R d T$. For $h=1$ one has $1\le a\le R-1$
by parity, so the cost is at most $C_R\eta d u^{-R}$.
For $h\ge2$ the cost is at most
$C_R r^2(1+\eta u^{-R})$. At $d=\rho u^R$ these
three bounds sum to at most $C_R\rho\eta$, since
$R\ge6$ and $u\le\eta$ eventually. Also
$E\le C r^2+d$ and $E T\le C_R\rho\eta$.
Use (1) and then repeat the bound with $\rho/T$
in place of $\rho$ to prove (2).

## 4. A finite list for any fixed power, and one test at the next even power

Fix $\alpha>1$ and take $s=x\rho u^\alpha$,
$0<\rho\le1$. The only potentially large mixed terms are

$$
 L_\alpha=\sum_{\substack{1\le a\le R,\ h\ge1,\ a+h\ {\rm even}\\
             a>(\alpha-1)h,\ {\rm joint\ counts}}}
        q_{ah}\rho^h u^{(\alpha-1)h-a}.
$$

The list is finite independently of $N$ since
$h<R/(\alpha-1)$. Equation (3) gives

$$
 \boxed{\displaystyle
 L_\alpha\le\Delta\le
 C_R[L_\alpha+dT+\rho\eta+\rho^2u^{2(\alpha-1)}].}                  \tag{4}
$$

Indeed all unlisted terms with $a>0$ and $h>0$ cost
at most $C_R\rho\Pr(A>0)$. When $a=0$ use even
$h\ge2$. This proves (4).

Consequently the integrated supremum of the complete
joint norm in the same units is bounded if and only
if **both** $T$ and $L_\alpha$ are bounded. Its lower
bound follows by using the fixed test at $s$ in §2,
where the zero-fine component costs at least
$6^{-R/2}p_*$ by the inverse pair map of fine increment
§2, and the change at that same test bounds $\Delta$
after integration. The upper bound is $T+D(s)$.
If $T$ is bounded, (1) and (4) also show that
$I(s)\to0$ if and only if $L_\alpha\to0$.

For $\alpha=R-2$ the only listed pair is $(R-1,1)$.
Indeed $2(R-3)\ge R$ and odd $a>R-3$ forces $a=R-1$.
Use [last terminal moment §1](overlap_last_terminal_moment_dec13.md)
**fbabfbed94b7b5d169984ef4a7c9327599323a63**
with the same tested lines and count
$F_{R,R-1}=\mathbb E[\binom A{R-1}\mathbf1_{\{A+B=R\}}]$.
Then

$$
 \begin{aligned}
 L_{R-2}&=\rho u^{-2} q_{R-1,1},\\
 0\le\rho u^{-2} F_{R,R-1}-L_{R-2}
   &= R\rho u^{-2}q_{R0}\le R\rho u^{R-2}T .
 \end{aligned}
$$

Thus under bounded $T$ just the penultimate factorial
moment at total count $R$ decides both tests at that
weight. At $\alpha=R$ the list is empty. No bound on
$T$ or on the indicated moment at the stronger weight
has been assumed in deriving (1)–(4). Determining
them on the interacting law and reaching unweighted
physical fine tags remain open.

[Exact checks](check_overlap_mixed_normalization_dec14.py)
test the fieldwise comparison, calibrated sums, parity
boundary, exceptional count list and factorial identity.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
