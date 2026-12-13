# Two-sided inverse-square comparison at positive mass by the variational error

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
13 December 2026, Los Angeles. Li Botao, operator.
OpenAI Codex GPT-6 `/root/overlap`, proof and finite checks.
OpenAI Codex GPT-6 `/root/overlap_review` independently considered
the two-sided problem and proposed the entropy bound in §3.

## 1. Positive mass and adjacent coefficients

Use the [variational counting proof §§1–5](overlap_variational_counts_dec13.md)
`1af1e364563d6ac58782112b98aec6d471d609f7` and
[adjacent counts §§1–4](overlap_adjacent_counts_dec13.md)
`c325d380806401cabe2d798b04bd8e2afb7a19ce`.
Keep the original thermal adjoint half overlap $D$ with periodic
links and spatial spin, antiperiodic temporal spin, smooth gauge
collar and positive Majorana exponent. Take $N=32\cdot3^i$,
$V=N^4$, $\beta/\log N$ in a fixed compact positive interval,
$q=(\log\beta)/\sqrt\beta$, $\varepsilon=(\log\beta)^3/\beta$.
Subscript $\mathrm f$ means free links at the same mass and seam.
Write $D_m=D+m(1-D)$ and $B_m=D_m^\dagger D_m$. Outside one
event of pure probability at most $e^{-Vq^2}$, simultaneously for
$0<m\le3/4$,

$$
 \boxed{\displaystyle
   \frac1V\left|\operatorname{Tr}(B_m^{-1}-B_{m,\rm f}^{-1})\right|
                   \le C\left(\varepsilon+\frac{q^4}{m^2}\right).}    \tag{1}
$$

This also bounds the expectation of the absolute difference per
volume, with an enlarged constant, in every original sea law
at mass between zero and one, or every mass coefficient law
of order $j\le j_{\rm f}(1/2)$. As before $j_{\rm f}(m)$
is the free expected count of quartet marks and $\mathbb P^{(j)}$
is the gauge law with density $p_{2j}/P_{2j}$ against the gauge
weight, using the coefficient of $m^{2j}$ in the full physical
Pfaffian. For $1\le j$, $j+1\le j_{\rm f}(1/2)$ choose $m$ by
$j_{\rm f}(m)=j$. If $e_j=\varepsilon+Vq^4/j$ is sufficiently
small, we obtain

$$
 \left|\log\frac{m^2P_{2j+2}}{P_{2j}}\right|
 +\|\mathbb P^{(j+1)}-\mathbb P^{(j)}\|_{\rm TV}
      \le C e_j,\qquad
 \Pr_m(J=j)\ge\frac{\exp(-C j e_j^2)}{18\sqrt j}.                       \tag{2}
$$

Total variation means half the integrated absolute difference,
and $J$ is the homogeneous count at mass $m$ under the full
gauge mixture. The upper estimate in (1) still diverges at fixed
cutoff as $m$ decreases to zero.

## 2. Comparing both vectors to the transported free inverse

Put $A=\mathrm{chir}\,D_m$, so $A^\dagger=A$ and $A^2=B_m$.
The [safe sign and half overlap, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
use the Hermitian kernel with gap on the original collar. Its
self-adjoint sign squares to identity and $2D-1$ is unitary.
Therefore $B_m=m^2+(1-m^2)D^\dagger D$. In particular $A$ has
gap at least $m$.

Use the geometric-transport $Q_y(x)$,
$K(x,y)=Q_y(x)\chi_y^{\rm long}(x) A_{\rm f}^{-1}(x,y)$ and
$L=AK-1$ of [geometric transport §§2–3](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md).
Here $\chi_y^{\rm long}$ has inner and outer radii $\sqrt\beta$
and $2\sqrt\beta$ in $r=1+d(x,y)$ for periodic graph distance $d$.
All operators and hop estimates below use that single pure event.
On any orthonormal list of length at most $Vv^4$, $q\le v\le4$,
the geometric estimate (8) gives
$\sum_i\|L^\dagger u_i\|^2\le C Vq^2v^2$.
Using its count (1), with $|\lambda_i|$ the absolute eigenvalues
of $A$, gives
$$
 \begin{aligned}
 \|A^{-1}-K\|_{\rm HS}^2
 &=\|A^{-1}L\|_{\rm HS}^2
 =\sum_i |\lambda_i|^{-2}\|L^\dagger u_i\|^2\\
 &\le C V[q^4/m^2+q^2(1+|\log q|)].
 \end{aligned} \tag{3}
$$
Indeed the list with $|\lambda_i|\le q$ has length at most
$C Vq^4$ and costs $C Vq^4/m^2$. A dyadic interval
$t<|\lambda_i|\le2t$ starting at $t=q$ has length at most
$C Vt^4$, so costs $C Vq^2$. Use parameter $\min(4,C't)$
with $C'$ sufficiently large, and $\|A\|\le1$.

Let $G_m=B_{m,\rm f}^{-1}$ and choose the smooth cutoff $\chi_y$
of the variational proof §4 with radius $1/(8q)$. Take
$f_y(x)=\chi_y(x)G_m(x,y)$ and $Y(x,y)=Q_y(x) f_y(x)$.
The free bounds (5) there hold uniformly with $G_m$ in place of
$G$. Indeed on each momentum piece of size $h$ the denominator
is bounded below by $c(m^2+h^2)$, its first derivative costs
$C h$, and higher derivatives cost constants. The same bounds
$C_l h^{-2-l}$ and $C_l h^{-1-l}$ after one spatial difference
follow for the reciprocal and its differenced kernel respectively.
The free operator $B_{m,\rm f}$ retains its kernel symmetry
and exponential decay. In (4) of that proof the symmetric
form error is simply multiplied by $1-m^2$, since the constant
mass term has zero error. Therefore (6) there and the geometric
sum in §5 give, this time in **absolute value**,
$$
 \left|2\operatorname{Re}\operatorname{Tr}Y
    -\operatorname{Tr}Y^\dagger B_m Y
    -\operatorname{Tr}G_m\right|\le C V\varepsilon .               \tag{4}
$$
All three traces use the full spin-color multiplicity.

In each column,
$$
 \begin{aligned}
 (AY-K)(\cdot,y)
 &= (A Q_y-Q_y A_{\rm f})f_y
     +Q_y[A_{\rm f},\chi_y]G_m(\cdot,y)\\
 &\quad +Q_y(\chi_y-\chi_y^{\rm long}) A_{\rm f}^{-1}(\cdot,y).
 \end{aligned}
$$
The first term at $x$ is bounded by
$C\sum_z e^{-c d(x,z)} b_y(z)\sum_w e^{-c d(z,w)}|f_y(w)|$
using the contour relation $R Q_y-Q_y R_{\rm f}=R E R_{\rm f}$
and the hop error $b_y$ of the variational proof §3.
The local spin term commutes with $Q_y$.
Squaring and summing in $x$ costs at most a constant times the
right side of (4) there by the exponential row and column sums.
After summing $y$ the same shell argument gives $C V\varepsilon$.
For the second term at displacement of size $r$, the bound is
$C q r^{-2}$ by the cutoff Lipschitz constant, the kernel decay
and the free bound. For $r>1/q$ use exponential decay directly
from the support of $f_y$ and vanishing of $\chi_y(x)$. Thus the
squared sum is at most $C V q^2(1+|\log q|)$. For the last term,
both cutoffs equal one close to the origin and the free inverse
kernel is bounded by $C r^{-3}$, uniformly in $m$ by
[the free thermal estimate (4)](../joint65_20261211/joint_projected_residual_dec12.md).
Summing its square for $r\ge1/(8q)$ costs $C V q^2$.
Hence $\|AY-K\|_{\rm HS}^2\le C V\varepsilon$.

Finally the exact identity
$$
 \operatorname{Tr}B_m^{-1}
  =2\operatorname{Re}\operatorname{Tr}Y
    -\operatorname{Tr}Y^\dagger B_mY
    +\|A^{-1}-AY\|_{\rm HS}^2
$$
uses only Hermiticity and the positive mass gap. Apply (3),
(4) and the preceding estimate to get (1).

## 3. Returning to the physical probability

Cauchy–Schwarz with the [full coefficient and sea second moments (2)–(3)](overlap_coefficient_laws_dec13.md)
gives exceptional probability at most $e^{-Vq^2/3}$ under each
stated probability since $\beta^{-221/220}/q^2\to0$.
The per-volume trace error is bounded by $12/m^2$ there,
absorbed in (1) by increasing its constant. The actual mean
$\mu(m,U)$ given the links satisfies
$$
 |\mu(m,U)-j_{\rm f}(m)|
  =\frac{m^2}{4(1-m^2)}
    |\operatorname{Tr}(B_m^{-1}-B_{m,\rm f}^{-1})|
  \le C V(m^2\varepsilon+q^4)
$$
on the common event by the quartet identity of adjacent counts §2.
For tilts $m e^{\tau/2}$ with $|\tau|\le1/2$ of the matching
$m\le1/2$, the error is at most $C j e_j$ by $j$ between fixed
positive multiples of $Vm^2$. Moreover $j^{-1/2}\le e_j$
eventually since $\sqrt j\le\sqrt{3V}\le Vq^4$.
These are precisely the two bounds needed for the displacement
and the common good-set argument of adjacent counts §3. Its free
derivative, log concavity and exceptional gauge estimates therefore
give the first part of (2), retaining every forced mark.

For the count probability improve the integer-mean comparison.
At the conditional tilt of size at most $C e_j$ giving integer
mean $j$, write $a_k$ for the probabilities. The variance is
at most $j$. The linear interpolation of $\log a_k$ on the
consecutive support is concave. With $w_k=\exp(-|k-j|/\sqrt j)$
and expectations under this tilt, Jensen gives
$$
 \log a_j\ge\mathbb E\log a_J
 =-\mathbb E|J-j|/\sqrt j-\mathbb E\log(w_J/a_J)
 \ge -1-\log(1+2\sqrt j).
$$
Indeed $\mathbb E(w_J/a_J)\le\sum_{k\in\mathbb Z}w_k
=1+2/(e^{1/\sqrt j}-1)\le1+2\sqrt j$.
Undo the tilt at cost at most $C j e_j^2$ in the logarithm
as in the adjacent proof and retain the good-set probability
at least $1/2$. Since $2e(1+2\sqrt j)\le18\sqrt j$, (2) follows.

## 4. Several marks at the massless free normalization

Use the [mark erasure experiment §§1–2](overlap_mark_erasure_dec13.md)
with the same initial joint probability $\pi_{j+k}$ of links and a
set of $j+k$ marked quartets, and the same uniform choice of $k$
marks without replacement. Take $j\ge0$, $k\ge1$ and
$j+k\le j_{\rm f}(1/2)$. For a squared singular value $v_i$ set
$$
 \begin{aligned}
 w_i(h)&=\frac{1-v_i}{v_i+h^2(1-v_i)},&
 d_i(h)&=\frac{v_i}{v_i+h^2(1-v_i)},\\
 w_i&=2w_i(q)-w_i(\sqrt2 q),&
 d_i&=2d_i(q)-d_i(\sqrt2 q).
 \end{aligned}
$$
Use $d_i$ for the independent acceptance probability on each
chosen mark, writing $b_{j,k}$ for the joint success probability
and $\rho_{j,k}$ for the link and remaining mark law on success.
These two quantities refer to the modified test in this section.
Every $d_i$ is between zero and one. Indeed with
$x=q^2(1-v_i)$ one has
$$
 1-d_i=\frac{2x^2}{(v_i+x)(v_i+2x)},\qquad
 (1-v_i)d_i=v_i w_i,\qquad 0\le w_i\le2/q^2.
$$
A zero quartet is never erased. The full failure probability
and its law remain in the original ensemble.

Write $\alpha_N=V^{-1}\sum_i(1-v_{i,\rm f})/v_{i,\rm f}$.
With $E_k=k[\varepsilon+(j+k)/(V q^2)]$ sufficiently small,

$$
 \boxed{\displaystyle
 \left|\frac{(j+k)!\,P_{2j+2k}\,b_{j,k}}
     {j!\,P_{2j}\,[V\alpha_N]^k}-1\right|
       +\|\rho_{j,k}-\pi_j\|_{\rm TV}\le C E_k .}                  \tag{5}
$$

In fact (1) at $q,\sqrt2 q$ and the quartet trace identity give
an absolute error at most $C\varepsilon$ between
$V^{-1}\sum_i w_i$ and its free value on the common good set.
The free error from $\alpha_N$ is at most $C q^2$ by
[adjacent counts §4](overlap_adjacent_counts_dec13.md).
That free dyadic argument holds for every $0<q\le1/2$:
for $a=(1-v)/v$ the loss is bounded by
$\min(a,2q^4 a^3)$, summed using the free count $C Vt^4$
through singular value $t$. No lower restriction on $q$ from
the earlier interacting trace comparison enters this step.

For a proposed remaining set $S$ of $j$ labels the exact success
identity in mark erasure (2) applies since $(1-v_i)d_i=v_i w_i$.
Its elementary symmetric sum of degree $k$ outside $S$, multiplied
by $k!/(V\alpha_N)^k$, is denoted by $X$. On the good event,
at each extension of an ordered tuple of distinct labels the
total available weight differs from $V\alpha_N$ by at most
$C V\varepsilon+2(j+k)/q^2$. Since $\alpha_N$ is bounded
above and away from zero, the normalized sum is between
$(1\pm C E_k/k)^k$ and $|X-1|\le C' E_k$. On exceptional
fields $0\le X\le (6/(q^2\alpha_N))^k$, which times
$e^{-V q^2/3}$ is at most $e^{-V q^2/4}$ eventually since
$k\le C/\varepsilon$ and $\beta$ grows logarithmically in $N$.
Thus $\mathbb E_{\pi_j}|X-1|\le C E_k$. The mass ratio in (5)
equals $\mathbb E_{\pi_j}X$ by the success identity, and the
conditional density is $X/\mathbb E_{\pi_j}X$ against $\pi_j$.
This proves (5).

At $j=0$ the error tends to zero for any positive integer sequence
with $k(\log\beta)^3/\beta\to0$. At $k=1$ this yields a
first-mark test at the smaller squared singular value $q^2$:
$P_2/(V P_0)$ stays bounded exactly when for some fixed $c,c'>0$
the single mark under $\pi_1$ has probability at least $c'$ of
$v_i\ge c q^2$ eventually. Indeed
$d_i(q)\le d_i\le 2d_i(q)$, so on the displayed event
$d_i\ge c/(1+c)$. Conversely a lower bound $b_*>0$ on the mean
of $d_i$ gives probability at least $b_*/2$ of $d_i\ge b_*/2$,
hence $v_i\ge b_*q^2/4$ since $q\le1$. Apply (5) and the
two positive bounds on $\alpha_N$. The required probability
lower bound and massless source normalization remain open.

[Exact tests](check_overlap_two_sided_counts_dec13.py) verify the
completed square, matrix residual and marked polynomial identities,
including deterministic marks. No scientific status change.

Signed by OpenAI Codex GPT-6 `/root/overlap`, under Li Botao.
