# The second spatial moment, including the diagonal tail

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [log (1)–(2)](overlap_window_log_dec25.md)
through **20bf7e603b07ade00f0b60fcaacc37e29434f76d**
and the positive **unsubtracted** two-probe
measures of [measures (1)–(2)](overlap_charged_measures_dec25.md),
blob **c95dc4d0c3ae2887d4650edd39ced0b3a5014bcc**.
Fix the physical period $d$, signs $\sigma,\sigma'$
and use maximum distance $r$ on the physical torus.
For every $0<\eta<1$,
$$
 \boxed{\displaystyle
  \sup_N\int_{r\le\delta} r(x,y)^2\,
      d\mu_{N;\sigma,\sigma'}(x,y)
       \le C_{d,\eta}\,(1+\log(d/\delta))^{-1+\eta},
                      \qquad 0<\delta\le d/2 .}                    \tag{1}
$$
There is no contact contribution in this estimate.
A quadratic zero alone would not have killed
every term of the scalar subtraction in measures §2.
We calculate the raw positive integral instead.

## 1. The two marks

In [distance §§1–2](overlap_charged_distance_dec25.md),
blob **b4da1230367f99c0a3d6bf0b03e654a3dda54da1**,
use the same two linear marks with no initial
collision change. Modify the norm there to
$$
       \max(\|f\|_\infty,L^{-s/2}[f]_{1/2}),\qquad
       [f]_{1/2}=\sup_{x\ne y}\frac{|f(x)-f(y)|}{r(x,y)^{1/2}}
$$
on the specified argument sites. Both marks
are even. Restriction to a smaller support
or from the coarser test ball to the next finer
one remains contractive. The first estimate
of [tests §2](overlap_division_tests_dec24.md)
and [connected (2)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
use only the entrywise majorants and these
restrictions, as in distance §1. There is
no use of the improved constant cancellation
of tests (3). In the induction of tests (5)
the difference from a parent value on any
child cell costs at most $C n_0^{-1/2}$ in
supremum and $L^{-1/2}$ in the child seminorm.
Consequently the error factor is at most
$C_A L^{-1/2+1/100}$, below $1/2$ for large $L$.
The same numerical transport and the same
uniform column bound hold.

In the notation of distance (2)–(3) we obtain
$$
 \begin{aligned}
          \|J_s\|&\le C L^{-s}(1+s)^{-1},\\
  \|H_s\|+\|W_s\|&\le C_\epsilon L^{-2s}(1+s)^{-2+\epsilon}
                               \qquad(0<\epsilon<1).               \tag{2}
 \end{aligned}
$$
The first follows from $a_s^4 C_{s,0}$ on the
bounded reference vectors of transport (5),
by log (1). For the second start with no
two-mark term at $N$. The linear cost on the
two-mark array is $CL$, and the forcing has
cost at most $C p_s\|J_{s+1}\|^2$ by connected
(3). In that estimate
$p_s\le C_{L,h}(1+b_{s+1}+S_{x_{s+1}})^C
 \le C_\epsilon(1+s)^\epsilon$
for every positive $\epsilon$. The same is
true after multiplication by any fixed power
of $1+b_s$. After removing the second bound's
scale factor the linear multiplier is at most
$C/L<1/2$, proving (2). $W_s$ here is the
extracted scalar of **two marks** and has
its recorded support. Single-mark scalars
vanish by charge.

## 2. A second difference at each scale

For a torus axis $\nu$ take an integer $m\ge1$
and the nonnegative function
$$
 f_m(x,y)=|e^{2\pi\mathrm i m x^\nu/d}
                    -e^{2\pi\mathrm i m y^\nu/d}|^2 .
$$
Write $u=m L^{-s}$. On a scalar entry of
cover $n$ in (2) the three joint product
tests of $f_m$ cost at most its norm times
$$
       C_d(1+n)^2(1+b_s)^2\min\{u^2,1+u\}.                           \tag{3}
$$
Indeed the individual exponential costs
$C_d(1+u^{1/2})$ by
$|e^{\mathrm i z}-1|\le\min(2,|z|)$ for
real $z$, giving the second estimate.
For $u\le1$ use a common lift about a
point of the support if the diameter bound
$D=C(1+n)b_s a_s$ is less than $d/8$.
In the product expansion $2-e^{\mathrm i z}
e^{-\mathrm i z'}-e^{-\mathrm i z}e^{\mathrm i z'}$
the constant and the linear terms cancel.
Here $z,z'$ are the phases relative to this
same point. A first-order term or first-order
remainder of the exponential has norm at most
$C_d m(D+L^{-s/2}D^{1/2})$. The remainder after
the linear term costs at most
$C_d m^2(D^2+L^{-s/2}D^{3/2})$ by bounding
its first derivative on the lift. Expand one
factor through first order and use the
difference from one on the other for the linear
part. The untouched factor has bounded norm.
This proves the first estimate in (3).
If $D\ge d/8$ it pays the trivial bound
directly because $m\ge1$. Only the combined
test on the entry enjoys this cancellation.
## 3. Removing the diagonal

Pay $(1+n)^2$ by the spare cover in (2).
The terminal integral without the extracted
scalars costs $C_d(1+m)$ for the three
products by the same finite coefficient
calculation as in distance §2, with the
two new test norms at $s=0$. Use
$\epsilon=\eta/2$ and absorb the $b_s$
powers in the other $\eta/2$. Counting
$(n_0 d)^4 L^{4s}$ roots gives
$$
 \begin{aligned}
  0\le\int f_m\,d\mu_{N;\sigma,\sigma'}
    &\le C_{d,\eta}\left(1+m+
         \sum_{\substack{0\le s<N\\\mathrm{steps}}}
         \frac{L^{2s}}{(1+s)^{2-\eta}}\min\{u^2,1+u\}\right)\\
    &\le C'_{d,\eta}\,m^2(1+\log m)^{-1+\eta}.                     \tag{4}
 \end{aligned}
$$
In fact for $k=\lfloor\log_L m\rfloor$ the
terms with $s>k$ cost at most
$C_\eta m^2(1+k)^{-1+\eta}$ by the decreasing
integral. For $s\le k$ use $2m L^s/(1+s)^{2-\eta}$.
For $s>k/2$ sum the geometric part with the
denominator bounded below by
$2^{-2}(1+k)^{2-\eta}$. The preceding part
costs $C m L^{k/2}$. This proves (4).

When $0<\delta\le d/4$ take
$m=\lfloor d/(4\delta)\rfloor$. On $r\le\delta$
one axis attaining the maximum gives
$f_m\ge16m^2 r^2/d^2$, since
$\sin(\pi u)\ge2u$ for $0\le u\le1/2$.
Use (4) on the four axes and
$m\ge d/(8\delta)$. For the remaining
$\delta$ take $m=1$ on the entire torus.
This proves (1) by positivity also on any
restriction of the gauge integral. In particular
the measures weighted by $r^2$ have no hidden
diagonal mass on taking the weak limits of
measures §3. Indeed one can first cut away a
neighborhood of the diagonal, where convergence
is already known, then bound its error by (1).
This applies on the same separate rank
restrictions for which the away limits were
taken.

For $K=D^{-1}-1$ on invertible links,
summing (2) of measures over the two orientations
gives the endpoint
$$
 \boxed{\displaystyle
   q_N^2\mathbb E_0
   \sum_{\substack{o,o'\\\mathrm{site\ pairs}}}
        r(ao,ao')^2 \|K(o,o')\|_{\rm HS}^2\le C_d .}               \tag{5}
$$
The restriction $r\le\delta$ satisfies the
right side of (1) with an enlarged constant.
The other rank contributions to (1) are kept
separate. There is no division by their
zero vacuum coefficient.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
