# The inverse square and the exact saturation term at every count

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. A two-sided estimate uniform in the unknown ratio

Use [unmarked odds (1)–(5)](overlap_unmarked_odds_dec13.md)
**b8bc54c582d47eb0aaa1e38544acca7911e98eb0**
on the thermal adjoint half overlap with its original smooth
collar and positive Majorana exponent. Keep $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
$q=(\log\beta)/\sqrt\beta$ and $\varepsilon=(\log\beta)^3/\beta$.
Use the original polynomial with squared quartet values $v_i$,

$$
 p(m1)=\operatorname{Pf}(C D_m)
       =\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)],\qquad
 D_m=D+m(1-D),\qquad
 P_{2j}=\int [m^{2j}]p(m1)\,d\mu_\beta .
$$

For $0\le j\le j_{\rm f}(1/2)$ match the free mean count by
$j_{\rm f}(m)=j$, so $c_N(m)=j/(Vm^2)$ at $m>0$,
$c_N(0)=\alpha_N$. Use **massless** $A=\mathrm{chir}\,D$
throughout §§1–2. In the joint law $\pi_j$ of links and
$j$ marks $S$ let $\Pi_{S^c}$ project onto unmarked quartet
rows of $A$. Choose an orthonormal eigenbasis of $A$ within
each squared singular space and group the rows in fours
with exchangeable labels at ties. This can be done measurably
by ordering the eigenvalues and orthonormalizing projected
coordinate vectors in order, skipping zero residuals.
Every inverse on the left of an error below is read only
on those rows, where $v_i>0$ almost surely.

Take the **same** trial matrix $Y$ at every $j$, from
[variational counts §§3–5](overlap_variational_counts_dec13.md)
**1af1e364563d6ac58782112b98aec6d471d609f7**
with cutoff length $1/(8q)$. Its column is the geometric
transport average times the smooth cutoff times the free
thermal column of $(D_{\rm f}^\dagger D_{\rm f})^{-1}$.
Then

$$
 \boxed{\begin{aligned}
 \frac{(j+1)P_{2j+2}}{V P_{2j}}
  &=c_N(m)+\frac{\mathbb E_{\pi_j}
       \|\Pi_{S^c}(A^{-1}-AY)\|_{\rm HS}^2}{4V}\\
  &\quad+\frac{P_{2j+2}}{V P_{2j}}\,
       \mathbb E_{\pi_{j+1}}\#\{i\in S:v_i=0\}
       +O(\varepsilon).
 \end{aligned}}                                                     \tag{1}
$$

The Hilbert–Schmidt norm is taken over the full fine space
after the indicated row restriction. The additive constant
is independent of the ratio on the left. At $j=0$ the
restriction disappears. Write $p_0,p_2$ for the fieldwise
coefficients. Then

$$
 \boxed{\displaystyle
  \frac{\mathbb E_0\|A^{-1}-AY\|_{\rm HS}^2}{4V}
  +\frac{\int_{\{p_0=0\}}p_2\,d\mu_\beta}{V P_0}
       =\frac{P_2}{V P_0}-\alpha_N+O(\varepsilon).}                 \tag{2}
$$

In particular convergence of the susceptibility per volume
to the free value in the sense $P_2/(V P_0)-\alpha_N\to0$
is equivalent to the two nonnegative terms both tending
to zero. A bound on the inverse error alone leaves the
second term to estimate.

## 2. Restricted rows and an unrestricted polynomial

Unmarked odds (2) already evaluates the contribution of marks
with $v_i>q^2$ to the left of (1). Split the other marked
labels under $\pi_{j+1}$ into $v_i=0$ and $0<v_i\le q^2$.
For the latter erase the distinguished label. Its marked
factor $1-v_i$ equals the unmarked factor $v_i$ times
its odds. Counting each possible distinguished label once
gives

$$
 \begin{aligned}
 &\frac{P_{2j+2}}{V P_{2j}}
       \mathbb E_{\pi_{j+1}}\#\{i\in S:0<v_i\le q^2\}\\
 &\qquad=\frac1V\mathbb E_{\pi_j}
    \sum_{\substack{i\notin S,\ 0<v_i\le q^2\\{\rm quartets}}}
                            (v_i^{-1}-1).
 \end{aligned}                                                       \tag{3}
$$

This is a finite identity of integrated products. No
positive marked term at $v_i=0$ can be generated this way.
At $j=0$ a positive single-mark product with $p_0=0$
has exactly one zero and it is marked. Thus the zero
contribution is precisely the integral in (2).

We compare (3) to the square in (1). Let $K$ be the
full massless parametrix from
[ordered inverse §§1–3](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**.
The [trial-vector estimate in two-sided counts §2](overlap_two_sided_counts_dec13.md)
**0eeb6135d6be34c96628ee3cb760d2d26f2ae571**
gives on the geometric event

$$
 \|Y\|\le C q^{-2},\qquad
 \|AY-K\|_{\rm HS}^2\le C V\varepsilon .                            \tag{4}
$$

Indeed these estimates only use a **free** inverse, which
exists at zero on the thermal grid. Equivalently take
the limit of these trial vectors at each fixed field
and cutoff in the estimates for positive masses, which
hold on one event with uniform constants. The first bound
holds everywhere. Off the event $\|A\|\le1$ and
$\|K\|\le C\sqrt\beta$ suffice for the second bound
in expectation. With $\Pi_>=\mathbf1_{\{|D|>q\}}$
the high square satisfies

$$
 \mathbb E_{\pi_j}\|\Pi_>(A^{-1}-AY)\|_{\rm HS}^2
       \le C V\varepsilon
$$

by ordered inverse (2) and (4). Further restriction to
unmarked rows can only decrease it.

For low unmarked rows let $u$ be a unit eigenvector of
$A$ of eigenvalue $\lambda$ with $\lambda^2=v_i>0$.
Its exact row norm squared is

$$
 \|u^\dagger(A^{-1}-AY)\|^2
    = v_i^{-1}-2\operatorname{Re}\langle u,Yu\rangle
                          +\|u^\dagger AY\|^2 .                    \tag{5}
$$

The mean number of **all** low rows is at most $C V q^4$
by the geometric count and the exponential exceptional
probability. Thus the cross term in (5) costs at most
$C V q^2$ in absolute mean sum by the first bound in (4).
For the last term, the squared norm of the low rows of
$K$ costs $C Vq^2$ in expectation by ordered inverse (4)
and the exception bound. Apply (4) here to conclude that
the last term costs $C V\varepsilon$. Four rows per quartet
give (3) up to $O(\varepsilon)$ after division by $4V$,
since subtracting one per quartet costs at most $C q^4$.
This proves (1) and (2).

For the geometric $K$ itself the square **roots** of
the two mean squared errors divided by $4V$ inside the
roots differ by at most $C\sqrt\varepsilon$ by (4).
No additive $O(\varepsilon)$ replacement in the square
is inferred from the triangle inequality.

## 3. Physical positive masses down to zero

Now let $0<m\le1/2$ be both test and sea mass, $A_m=\mathrm{chir}\,D_m$,
$B_m=A_m^2$ and $Y_m$ the same trial matrix using
$B_{m,\rm f}^{-1}$. Write $J$ for the count in this sea.
Then

$$
 \frac{\mathbb E_m\|A_m^{-1}-A_mY_m\|_{\rm HS}^2}{4V}
    =(1-m^2)\left(\frac{\mathbb E_m J}{Vm^2}-c_N(m)\right)
          +O(\varepsilon),                                         \tag{6}
$$

where $c_N(m)=j_{\rm f}(m)/(Vm^2)$ for all positive masses
in this interval. In fact the fieldwise square is

$$
     \operatorname{Tr}B_m^{-1}
     -2\operatorname{Re}\operatorname{Tr}Y_m
     +\operatorname{Tr}Y_m^\dagger B_m Y_m .
$$

The last two terms together differ from
$-\operatorname{Tr}B_{m,\rm f}^{-1}$ by at most $C V\varepsilon$
in absolute mean by two-sided counts (4), since the trial
terms are polynomially bounded in $\beta$ per volume on
the exception and the free inverse-square trace per volume
is bounded. Use the conditional mean count identity
$\operatorname{Tr}B_m^{-1}/(4V)=3+(1-m^2)\mathbb E_m(J\mid U)/(Vm^2)$
and its free version to get (6). The exceptional estimate
has not been applied to the potentially large first trace.

At every fixed cutoff there is the following **exact** limit:

$$
 \begin{aligned}
 \lim_{m\downarrow0}\frac{\mathbb E_m
        \|A_m^{-1}-A_mY_m\|_{\rm HS}^2}{4V}
   &=\frac{\mathbb E_0\|A^{-1}-AY\|_{\rm HS}^2}{4V}
       +\frac{\int_{\{p_0=0\}}p_2\,d\mu_\beta}{V P_0}.
 \end{aligned}                                                       \tag{7}
$$

Multiply by the full Pfaffian before passing to zero.
For $b_i=v_i+m^2(1-v_i)$ the first trace contributes

$$
 \tfrac14 p(m1)\operatorname{Tr}B_m^{-1}
  =\sum_{i\ {\rm quartets}}\prod_{\substack{l\ne i\\{\rm quartets}}}b_l .
$$

The right side is bounded by $3V$. At zero it equals
$p_0\operatorname{Tr}|D|^{-2}/4$ where $p_0>0$, and $p_2$
where $p_0=0$ by distinguishing exactly one zero.
The trial terms are bounded and continuous down to zero
at fixed cutoff, so multiplying by $p(m1)$ kills them
on the null set in the limit. Divide by $Z_m\to P_0>0$.
This proves (7). The same proof gives (7) with $A_mY_m$
and $AY$ replaced by the geometric $K$ at the respective
masses. For its cross term use
$p(m1)\operatorname{Tr}A_m^{-1}K$ on the positive side.
Each eigenrow is bounded by
$\sqrt{b_i}\prod_{l\ne i} b_l\,\|K\|$, tending to zero
on every singular field for every $i$.
No exchange with the infinite-cutoff limit is used.

[Exact tests](check_overlap_inverse_saturation_dec13.py)
check erasure, saturation, noncommuting trial matrices,
and the polynomial continuation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
