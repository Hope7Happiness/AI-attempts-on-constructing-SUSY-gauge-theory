# The inverse logarithm in the original mass units

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [step (1)](overlap_window_step_dec25.md)
through **20a4ac7fa54154af148e01c3f5eeafcdb7b9ab74**,
[match (1)](overlap_window_match_dec25.md),
blob **e3d30da0d8f82675dcd1fe6be16ec830ece9209b**,
and [running (3)](overlap_occupied_running_dec24.md).
For $0\le s\le t\le N$ on the actual trajectory
the signed eigenvalue of the inverse transport
and the full charged operator satisfy
$$
 \boxed{\displaystyle
    C^{-1} L^{3(t-s)}\,\frac{\beta_s}{\beta_t}
        \le c_{t,s}\le\|C_{t,s}\|
        \le C L^{3(t-s)}\,\frac{\beta_s}{\beta_t}.}                \tag{1}
$$
Here and below $C$ is independent of depth,
levels and retained period. It may depend on
the fixed construction choices. In particular,
with $a_j=1/(n_0 L^j)$ and the same $h$ as
in [scalar (3)](overlap_charged_scalar_dec25.md),
blob **3c4ac85e8fb875b02a9c89d58229b48954abe62f**,
write $q_j=a_j^4\|C_{j,0}\|/h^2$ on this
charged sector. Then
$$
 \boxed{\displaystyle
       \frac{C^{-1}}{1+j}\le\frac{q_j}{a_j}
                                      \le\frac C{1+j}.}             \tag{2}
$$
The factors in this formula use the history
from $N$, also when $j<N$.

## 1. The two endpoints of the Gaussian sum

Write $b_0=3\log L/\pi^2$ here for the change
in inverse coupling per step predicted by
running (3). Put
$$
             u_j=\lim_{d\downarrow0}
                       \{J_{j+1}(d)-J_j(Ld)\}.
$$
By [gauge (5)](overlap_window_gauge_dec25.md),
blob **25bba83cdbfe256887b59afe61ea52c6561beb53**,
$$
     \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}(u_j-b_0)\right|
                                                           \le2C_L . \tag{3}
$$
Indeed at the fine endpoint $t$ take cut $d$
and at $j$ take $L^{t-j}d$. At fixed interval
length these cuts are all below one for
sufficiently small $d$. The sum telescopes
to $J_t(d)-J_s(L^{t-s}d)$. The logarithm
there is $(t-s)b_0$ and the two errors are
bounded independently of the interval length.
Take $d$ to zero only after this cancellation.

From running (3) the individual increments
of $\beta_j$ are bounded and $\beta_j$ lies
between $x_j/2$ and $2x_j$ by
[trajectory §2](overlap_occupied_trajectory_dec24.md).
Consequently
$$
 \left|\beta_{j+2}^{-1}-\beta_{j+1}^{-1}\right|
                  \le C_L' x_{j+1}^{-2}
$$
with the fixed delay for the error in running.
Multiply (3) by differences of these weights
using partial sums from $s$. The last partial
sum costs $2C_L/\beta_t$. Thus
$$
 \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
                     \frac{u_j-b_0}{\beta_{j+1}}\right|
                                 \le C/x_s .
$$
The other two terms of step (1) sum to
$P_t^{\rm loc}-P_s^{\rm loc}$, bounded by
$C_L/x_s$ by pole (6). Hence
$$
 \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
               \left(\alpha_j-\frac{b_0}{\beta_{j+1}}\right)\right|
                                  \le C/x_s .                      \tag{4}
$$

## 2. Using the fitted running including its error

Let $S_u=\exp((\log\log u)^2)$ and
$e_j=\beta_{j+1}-\beta_j-b_0$.
Running (3) gives
$$
 \left|\sum_{\substack{s\le j\le l\\\mathrm{levels}}}e_j\right|
       \le C+C\sum_{\substack{s\le j\le l\\\mathrm{levels}}}
                                                       S_{x_j}^{-1}.
$$
Apply the same summation by parts with
$1/\beta_{j+1}$. For each term $S_{x_j}^{-1}$
the total subsequent cost is bounded by
$C/x_t+C\sum_{l\ge j\ {\rm levels}}x_{l+1}^{-2}
\le C'/x_j$. Therefore
$$
 \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
                    \frac{e_j}{\beta_{j+1}}\right|
     \le \frac{C}{x_s}+
                    C\sum_{\substack{j\ge s\\\mathrm{levels}}}
                                        \frac1{x_j S_{x_j}} .      \tag{5}
$$
The tail tends to zero. The decreasing integral
bound uses, after $v=\log\log u$,
$$
      \int_{x_s}^\infty \frac{du}{u S_u}
         =\int_{\log\log x_s}^\infty e^{-v^2+v}\,dv .
$$
By the individual increment bound and Taylor
at ratio one,
$$
 \left|\log(\beta_{j+1}/\beta_j)
          -\frac{\beta_{j+1}-\beta_j}{\beta_{j+1}}\right|
                                      \le C x_j^{-2}.
$$
Combining this with (4)–(5) and match (1) gives
$$
   \left|\sum_{\substack{s\le j<t\\\mathrm{levels}}}
                         \log\lambda_j
                         -\log(\beta_t/\beta_s)\right|\le C .
$$
This step needs equality of the two coefficients
$3/\pi^2$. A fixed nonzero error per logarithmic
unit in either would change the power in (2).

## 3. Returning to the charged coordinates

Since $\lambda_j=L^3/c_{j+1,j}$, the product
on the left is $L^{3(t-s)}/c_{t,s}$ before
the logarithm. By [transport (4)](overlap_charged_transport_dec25.md),
blob **78d58c4e625f6eebd70bb0d34e15bec3a3627bf3**,
the ratio $\|C_{t,s}\|/c_{t,s}$ is at least one
and at most $\exp(C_{B,L,h}x_s^{-B})$ for any
fixed $B>0$. This proves (1) for the whole
two-dimensional block. Finally
$$
      a_j^3 L^{3j}=a_0^3,\qquad
      \frac{q_j}{a_j}=\frac{a_j^3}{h^2}\|C_{j,0}\|.
$$
Use $\beta_0=x_*$ and the two bounds on
$\beta_j$ to obtain (2). This proves
comparability. No limiting value of
$(1+j)q_j/a_j$ has been assumed or extracted.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
