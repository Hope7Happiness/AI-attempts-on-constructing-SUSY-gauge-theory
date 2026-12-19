# The ultraviolet coefficient in the actual thermal fourth trace

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, proof and checks.
19 December 2026 UTC. Input main
**bf84abdb04f781929272a6f6b8461dcd51b94dcb**.

Use the [sharp projection (1)–(2)](overlap_sharp_projection_dec19.md)
at **513f75b94cb2a2c651e4954d7ca679cde7d30afa**, with the same
thermal half overlap, periods, $\ell=1+\log\beta$,
$q=\ell^4/\sqrt\beta$, $q_0=\ell^2/\sqrt\beta$,
$V=N^4$ and $\beta/\log N$ in a fixed compact positive interval.
Keep the [physical probes](overlap_cut_marks_dec19.md) of #658
and the [compensated function](overlap_compensated_hessian_dec19.md)
of #663. Put $H=D^*D$, $s=1/(4N^2)$,
$J=(1+4N^2 H)^{-1/2}$,
$$
 F_s(v)=\frac{s^2(1-v)^2}{[v+s(1-v)][v+4s(1-v)]},\qquad
                        Q_N(H)=\tfrac34\operatorname{Tr} F_s(H).
$$
These are observables on one field, with the original massless
vacuum, not a mass substitution in the gauge law.

## 1. Every threshold above the comparison scale

For $q\le u\le1$ let $\Pi_u=\mathbf1_{(u,1]}(|D|)$. On the sharp
projection event, simultaneously for all such $u$,
$$
 \boxed{\begin{aligned}
 \tfrac34\operatorname{Tr}\Pi_u F_s(H)
    &=\frac{9}{8\pi^2}\log(1/u)+O(1),\\
 \operatorname{Tr}\Pi_u J^4
    &=\frac{3}{2\pi^2}\log(1/u)+O(1).
 \end{aligned}}                                                     \tag{1}
$$
The absolute errors have uniformly bounded expectation under
the massless vacuum, all the original terminal-strength laws
and mixtures of origins. In fact the following local version
holds on the event. With $1_{12}$ the spin and color identity,
$$
 \boxed{\displaystyle
 \sum_{y\ {\rm sites}}\left\|
       [\Pi_u J^4](y,y)-\frac{\log(1/u)}{8\pi^2 V}1_{12}
                     \right\|_1\le C .}                             \tag{2}
$$
The same formula holds with $F_s(H)$ in place of $J^4$.
In particular this calculation includes the charge and image
multiplicities. It does not replace a low spectral subspace by
the corresponding flat columns.

To prove (2), let $P(t)=\mathbf1_{[0,t]}(|D|)$. By (1) and
(5) of the sharp projection proof, for $q\le t\le t_*$,
$$
 \frac1V\sum_{y\ {\rm sites}}
 \left\|P(t)(y,y)-\frac{t^4}{2\pi^2}1_{12}\right\|_1
              \le C\big(t^6+qt^3[1+\log(t/q)]\big).               \tag{3}
$$
At the free links the diagonal is a scalar multiple of
$1_{12}$ since the squared symbol is scalar. For $u\le t_*$,
integrate (3) using the exact spectral identity
$$
 \mathbf1_{(u,t_*]}(|D|)\,|D|^{-4}
   =t_*^{-4}P(t_*)-u^{-4}P(u)+4\int_u^{t_*}t^{-5}P(t)\,dt .        \tag{4}
$$
All negative powers here and below are defined to be zero
outside the indicated positive interval. An eigenvalue at
$u$ has coefficient zero on the right, as does an exact
kernel. The boundary errors divided by volume cost $C$
since $(1+\log z)/z\le1$ for $z\ge1$. The integrated error
divided by volume is bounded by
$$
 C\int_q^{t_*}\left(t+\frac q{t^2}[1+\log(t/q)]\right)dt
             \le C(t_*^2/2+2).
$$
The scalar part in (4) gives $2\log(t_*/u)/\pi^2$ per
spin-color slot and site. The range above $t_*$ costs $C$
per slot. For $u>t_*$ just use this last bound.

On $\sigma=\sqrt v>u$ the two scalar errors satisfy
$$
 \left|J(v)^4-\frac{s^2}{v^2}\right|\le 2s^3/v^3,\qquad
 \left|F_s(v)-\frac{s^2}{v^2}\right|
                            \le 2s^2/v+5s^3/v^3 .                  \tag{5}
$$
Here $J(v)^4=(1+v/s)^{-2}$. For the second inequality use
$1-(1-v)^2\le2v$ and
$1-1/[(1+x)(1+4x)]\le5x$ at $x=s(1-v)/v$.
The count $CVt^4$ through $t\ge q$ bounds the sum of the
inverse second and sixth powers above $u$ by $CV$ and
$CV/u^2$ respectively, by dyadic summation. Thus both
replacement costs in trace norm are at most
$CV(s^2+s^3/u^2)\le C$. Taking diagonal blocks cannot
increase this total trace norm by duality against block
contractions. Multiplication of (4) by $s^2=1/(16V)$ proves
(2) and tracing gives (1). On the exception the traces cost
at most $12V$ and the absolute local errors at most
$C(V+\log(1/q))$. This proves the expectation assertions.

At $u=q$, the exact remaining parts are
$\tfrac34\operatorname{Tr}P(q)F_s(H)$ and
$\operatorname{Tr}P(q)J^4$. They are nonnegative. Each zero
quartet contributes $3/4$ and $4$, respectively. In particular
the fourth-trace expectation required in
[the collective test](overlap_collective_moment_gate_dec19.md)
has a logarithmic bound in $N$ if and only if its part
**through $q$** has that bound. The resolved logarithm is
$\log(1/q)=\tfrac12\log\beta-4\log\ell$.

## 2. The physical source quotient before integration

Retain the untwisted quartet input of
[the mass quotient (1)–(5)](../chiral_flow_20261216/chiral/mass_quotient.md),
blob **6927fa24a028936402a94d899e2493ba0c08dba2**.
For the auxiliary argument take $a=\alpha/N$, $0<\alpha\le64$,
so the terminal strength $x_b=2/(b+1)$, $b=N/32$, is included.
For integer $k\ge2$ write $r_k(v,a)$ for its one-quartet factor,
$R_k(a)$ for the product and $Z_k(a)$ for its integral.
Write $R_{k,\le u}(a)$ for the same product with $r_k(v,a)$
replaced by $v$ **only** at $\sqrt v>u$, and $Z_{k,\le u}(a)$ for
its integral against the original $d\mu_\beta$. Thus all
kernel factors are still $a^2$ and the high modes still
contribute their vacuum product. For each mode with
$0<v<1$ write
$$
 y=\sqrt{v/(1-v)}/a,\qquad
 r_k(v,a)=v\big[1+\sinh^{-2}(k\operatorname{arsinh}(y/k))\big].
$$
The endpoint at one gives $r_k(1,a)=1$.
For $k=2$ set $x=a^2(1-v)/v$ at $v>0$. Then
$$
 \frac{r_2(v,a)}v=\frac{(1+2x)^2}{1+4x},\qquad
 0\le4x^2-\log\frac{r_2(v,a)}v\le 16x^3+8x^4 .                     \tag{6}
$$
Indeed use $z-z^2/2\le\log(1+z)\le z$ at
$z=4x^2/(1+4x)$. On the high modes $x\le a^2/u^2\le1$ eventually.
From (4), the sixth-power sum and the factor four between
slots and quartets,
$$
 \begin{aligned}
 \sum_{\sqrt v>u\ {\rm quartets}}4x^2
    &=a^4\operatorname{Tr}\Pi_u (1-H)^2 H^{-2}
      =\frac{24\alpha^4}{\pi^2}\log(1/u)+O(\alpha^4),\\
 \sum_{\sqrt v>u\ {\rm quartets}} x^3
    &\le C\alpha^6/(N^2u^2).
 \end{aligned}                                                       \tag{7}
$$
For $k\ge3$ the increasing function $k\operatorname{arsinh}(y/k)$
gives $\sinh(k\operatorname{arsinh}(y/k))\ge y+4y^3/27$.
Thus $0\le\log(r_k/v)\le (27/4)^2 x^3$. These estimates divide
only by **high** factors.

## 3. The quotient under the original gauge integral

For all $q\le u\le1$, uniformly in $0<\alpha\le64$ and $k\ge3$,
$$
 \boxed{\begin{aligned}
 \log\frac{Z_2(a)}{Z_{2,\le u}(a)}
      &=\frac{24\alpha^4}{\pi^2}\log(1/u)+O(1),\\
 0\le\log\frac{Z_k(a)}{Z_{k,\le u}(a)}
      &\le C\left(\frac{\alpha^6}{N^2u^2}+e^{-Vq_0^2}\right).
 \end{aligned}}                                                     \tag{8}
$$
Indeed $p_0\le R_{k,\le u}(a)\le R_k(a)\le p_a$, since
$\sinh(k\operatorname{arsinh}(y/k))\ge y$. Hence both integrals
are at least $Z_0$, the full massless partition. For the pure
event with allowance four the exceptional integral of $p_a$
in $Z_0$ units is bounded by
$$
 \frac{Z_a}{Z_0}
 \left(\mathbb E_{\rm g}(Z_{\rm g}p_a/Z_a)^2\right)^{1/2}
                              e^{-2Vq_0^2}\le e^{-Vq_0^2}
$$
by [corner pressure (1)–(2)](overlap_corner_pressure_dec19.md).
Indeed $a^2+\ell^{33}\beta^{-3/2}=o(q_0^2)$.
Here $Z_a$ denotes the ordinary positive-mass partition at
mass $a$, distinct from the cyclic integrals. On the event
multiply the low product by the exponential of the high sum
in §2 and integrate. The log of the retained low integral
differs from the log of the full low integral by at most
$2e^{-Vq_0^2}$ eventually. This proves (8), including the
massless-kernel components.

In particular the $k=2$ quotient cannot be bounded in $Z_0$
units at **any** fixed $\alpha>0$. More quantitatively, consider
the sufficient upper bound
$Z_k(a)/Z_0\le C\beta^{2/3}/\ell^{44}$ in
[the ordered source comparison (4)](overlap_corner_transfer_dec19.md)
at fixed $a/x_b>0$ with $a\le x_b$. With $k=2$ and
$u=q$ its necessary lower cost from (8) is
$$
       c\beta^{12\alpha^4/\pi^2}\ell^{-96\alpha^4/\pi^2}.
$$
For fixed $a/x_b$ write $\alpha_\infty=64 a/x_b$.
Since $Na=\alpha_\infty b/(b+1)$, replacing $\alpha$ by
$\alpha_\infty$ here changes the logarithm by $o(1)$.
If $\alpha_\infty^4\ge\pi^2/18$ the lower cost exceeds
the proposed upper bound for every fixed $C$ eventually.
At equality the logarithmic powers are $-16/3$ and $-44$.
This includes the original strength $a=x_b$. For $k\ge3$
the entire ultraviolet price in (8) tends to zero in log,
uniformly at that strength. Neither the remaining low product
nor the original terminal source ratio is thereby bounded.
This obstruction concerns the comparison integral, not the
size of the physical source itself.

[Exact checks](check_overlap_sharp_mark_dec19.py) test the hard
edge in (4), the two replacement costs, cyclic factors, source
endpoint residues and all multiplicity constants.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
