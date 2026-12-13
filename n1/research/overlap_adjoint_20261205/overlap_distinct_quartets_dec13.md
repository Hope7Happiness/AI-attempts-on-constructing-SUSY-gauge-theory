# The logarithmic fourth moment and distinct high quartets at physical counts

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **999fd6460215c329e1c815440620d8f3c0f4580d**.

## 1. The subtracted local moment

Use the full thermal adjoint half overlap of
[the local spectral law (1)–(4)](overlap_local_spectral_law_dec13.md)
**e027e94043b32e7aaa3c0246715e8f3a5df6ae71**
with the original gauge collar and positive Majorana exponent.
Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, $q=(\log\beta)/\sqrt\beta$ and
$\Pi_t=\mathbf1_{\{|D|\le t\}}$ with all multiplicities.
In this note restrict inverse powers to $|D|>t$ in the
functional calculus, assigning zero elsewhere including
the kernel. For $q\le t\le t_0$ with small fixed $t_0$,
on the common geometric event,

$$
 \boxed{\displaystyle
 \frac1V\sum_{x\ {\rm sites}}
 \left\|\left[\mathbf1_{\{|D|>t\}}(|D|^{-2}-1)^2\right](x,x)
        -\frac{2}{\pi^2}\log(1/t)\,1_{12}\right\|_1\le C .}         \tag{1}
$$

Here $1_{12}$ is identity on spin and color and the norm
is the sum of singular values of that block.
The same bound holds in expectation in every sea,
coefficient and terminal law of the local spectral law §5.

For $f(s)=(s^{-2}-1)^2$ the matrix on the high interval
through $t_0$ is exactly

$$
 f(t_0)\Pi_{t_0}-f(t)\Pi_t
                 -\int_t^{t_0} f'(s)\Pi_s\,ds .
$$

Indeed evaluate on each eigenvector, including equality
at the two endpoints. The part above $t_0$ and the two
boundary terms have bounded mean diagonal trace norm
per site by the count. In the integral substitute
$s^4 1_{12}/(2\pi^2)$ for each diagonal block.
Since $-f'(s)=4s^{-5}-4s^{-3}$ the result is
$(2/\pi^2)\log(1/t)\,1_{12}+O(1)$.
By the first line of the local spectral estimate the error
in the norm of (1) costs at most

$$
 C\int_t^{t_0}
  \left[\sqrt{q/s}+(s\sqrt\beta)^{-1/3}
                    +s^2+(Ns)^{-1}\right]\frac{ds}{s}\le C'.
$$

Indeed the four terms integrate to at most
$2,3(q\sqrt\beta)^{-1/3},t_0^2/2,(Nq)^{-1}$ respectively.
On the exceptional set use $Cq^{-4}$ and the exponential
probability bound. No subtraction of random inverse powers
at or below $t$ is used.

## 2. High weights and the response to a small mass

Use the high weights $w_i=(1-v_i)/v_i$ when $v_i>q^2$,
zero otherwise, with $v_i$ the squared singular value of
$D$ once per quartet. Put
$S_l=\sum_{i\ {\rm quartets}}w_i^l$ for $l=1,2,3$.
With $\alpha_N$ the free sum of massless odds per volume
and $\varepsilon=(\log\beta)^3/\beta$, we have on the
same event

$$
 \boxed{\begin{aligned}
 S_1/V&=\alpha_N+O(\varepsilon),\qquad 0<c\le\alpha_N\le C,\\
 S_2/V&=\frac6{\pi^2}\log(1/q)+O(1),\\
 S_3/V&\le C/q^2 .
 \end{aligned}}                                                     \tag{2}
$$

The first line is [first mark (1)](overlap_first_mark_inverse_dec13.md)
**e9a2cf1ef15e971efda334607664b083d1acb117**.
Take the trace of (1) at $q$, divide by four, and sum
$C V s^4 s^{-6}$ in dyadic singular bands from $s=q$
for the last line. In particular for $0\le m\le t_0$

$$
 \frac1V\log\prod_{i\ {\rm quartets}}(1+m^2 w_i)
  =\frac{m^2 S_1}V
     -\frac3{\pi^2} m^4\log(1/\max(m,q))+O(m^4).                  \tag{3}
$$

Above $\max(m,q)$ Taylor's formula through degree two in
$m^2 w_i$ has total remainder per volume at most
$C m^6/\max(m,q)^2$, by the last argument of (2) at
the new lower threshold. Apply (1) there for the
second term. For $q<\sqrt{v_i}\le m$ the difference
from the linear term in absolute value costs at most
$m^2 w_i$. Its sum is at most $C V m^4$ by the
geometric count in dyadic bands. This proves (3)
without replacing the fieldwise linear term by its
free approximation.

## 3. Removing repetitions to second order

Write $e_k(w)$ for the elementary symmetric sum of
degree $k$ in the high weights, $e_0=1$. Uniformly for
$1\le k\le c_0 V q^2$ at a sufficiently small fixed $c_0$,

$$
 \boxed{\displaystyle
 \left|\log\frac{k!\,e_k(w)}{S_1^k}
                    +\binom k2\,\frac{S_2}{S_1^2}\right|
                 \le C\frac{k^3}{V^2 q^2}.}                         \tag{4}
$$

Here $k!\,e_k/S_1^k$ is exactly the probability of no
repetition in $k$ draws with probabilities $w_i/S_1$.
We use no independence after conditioning on distinctness.
For $0\le r<k$ let $\mathbb E_r$ average sets of $r$
with probabilities given by their product of weights
divided by $e_r$, and write $M_r$ for the expected
sum of their weights. Then

$$
 \frac{(r+1)e_{r+1}}{e_r}=S_1-M_r,\qquad
 0\le M_r\le r/q^2\le S_1/2 .
$$

The first identity counts each extension and proves
positivity successively. For $r\ge1$ the probability
of including $i$ is exactly
$r w_i\Pr_{r-1}(i\ {\rm absent})/(S_1-M_{r-1})$
by removing that label. It is at most $2r w_i/S_1$.
Consequently

$$
 M_r=\frac{r}{S_1-M_{r-1}}
     \left(S_2-\sum_{i\ {\rm quartets}}
                 w_i^2\Pr_{r-1}(i\ {\rm included})\right),\quad
 M_r\le 2r S_2/S_1 .
$$

By $S_2^2\le S_1 S_3$, Cauchy–Schwarz in the quartet
list, these estimates give

$$
 \left|\frac{M_r}{S_1}-r\frac{S_2}{S_1^2}\right|
     +\left(\frac{M_r}{S_1}\right)^2
                  \le C r^2\,\frac{S_3}{S_1^3}.
$$

Use $|\log(1-x)+x|\le x^2$ for $0\le x\le1/2$ and
sum the logarithms of $1-M_r/S_1$ from $r=0$ through
$k-1$. This proves (4) by (2).

## 4. The count at the physical block mass

Use $b=N/32$ and $x_b=2/(b+1)$ from
[the physical terminal identity §1](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**.
Choose $K=\lfloor V\alpha_N x_b^2\rfloor$. This is between
fixed positive multiples of $\sqrt V$, hence lies below
both $c_0 V q^2$ and $j_{\rm f}(1/2)$ eventually.
Then, uniformly on the event,

$$
  \log\frac{K!\,e_K(w)}{S_1^K}
           =-\frac{3 V x_b^4}{\pi^2}\log(1/q)+O(1).                \tag{5}
$$

Indeed $K/(V\alpha_N)=x_b^2(1+O(V^{-1/2}))$,
$V x_b^4=(64b/(b+1))^4$ and
$(V^{-1/2}+\varepsilon)\log(1/q)\to0$.
Thus the probability of no repetition tends to zero.
The logarithm in (5) has an unbounded leading term even
though $K/V$ tends to zero.

More precisely put
$W=(V\alpha_N/S_1)^K\exp[\binom K2 S_2/S_1^2]$
on the common event. For each fixed integer $d\ge0$,
uniformly over $0\le l\le d$,

$$
 \boxed{\displaystyle
 \frac{K!}{(V\alpha_N)^K}\,W\, e_{K-l}(w)
              =x_b^{2l}[1+O_d(\varepsilon)].}                     \tag{6}
$$

Apply (4) at $K-l$. The remainder costs
$C/(\sqrt V q^2)=o(\varepsilon)$.
The difference of the two quadratic exponents is at
most $C_d\log(1/q)/\sqrt V=o(\varepsilon)$.
The product of the $l$ factors $(K-h)/S_1$ for
$0\le h<l$ gives $x_b^{2l}[1+O_d(\varepsilon)]$ by (2).
This proves (6). In particular $|\log W|\le C K\varepsilon$
on the common event. The factor involving $S_1$ cannot
be replaced using only its additive $O(V\varepsilon)$
error, since $K\varepsilon$ diverges. The low quartets
are still required in every original coefficient.

[Exact checks](check_overlap_distinct_quartets_dec13.py)
verify the extension identities, collision error, fourth
moment normalization and dyadic bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
