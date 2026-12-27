# Complex time profiles and a growing number of endpoint moments

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Surface (1)–(4)](overlap_joint_stress_surface_dec27.md)
  **017fbb06adc8c1a9036107fe507a005e3f1ee0c5**.
* [Norm charges (4)–(8), Lemma 2 and §4](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.
* [Ends (1)–(8)](overlap_joint_stress_ends_dec27.md)
  **70b2c09524ae103d6f4f09968730a8ff6917d5c0**.
* [Operators (1)–(5)](overlap_schedule_operators_dec26.md)
  **5fdc4007b02847b5bae766d53876d553a19fee4e**.

## 1. Two derivative bounds for the same time profile

Keep the selection of Surface. Fix an integer
$p\ge1$ for the desired inverse power of the radius
$R\ge3$. Take $0<\theta<1/4$. The profiles below
are complex. We use the transform
$\widehat\eta(E)=\int e^{\mathrm iEt}\eta(t)\,dt$
of Norm charges and its entire function construction,
now at time width $\theta R$.

Use the exponent $\sigma$, its reciprocal $\alpha$,
and the Taylor order $n$ given by
$$
 \sigma=1+\frac1{4(p+1)},\qquad \alpha=\frac1\sigma,\qquad
                    n=\lceil R^{2(p+1)}\rceil .
$$
In Norm charges (6) replace $4/3$ by $\sigma$.
In dimensionless units the successive widths
$a_j$ have sum $\theta$. Use
$$
 \begin{aligned}
   a_j&=\frac{\theta}{\zeta(\sigma)}j^{-\sigma},
    &\widehat g(z)&=\prod_{\substack{j\ge1\\\mathrm{widths}}}
                               \frac{\sin(a_j z)}{a_j z},\\
   b&=(p+2)\log R,\qquad E_0=R^{-(p+1)},
    &M&=b^2/E_0,\\
   \widehat\eta_R(E)&=\widehat g(RE)
              \frac{\cos\sqrt{MRE-b^2}}{\cosh b}.
 \end{aligned}                                                       \tag{1}
$$
Here $\zeta$ is the Riemann zeta function.
In particular $E_0$ is a cutoff for $RE$.
The square root occurs only through the
entire cosine series in its square.

**Lemma.** The profile $\eta_R$ is smooth,
supported in $[-\theta R,\theta R]$ and has
integral one. For every integer $j\ge0$,
$$
    \|\eta_R^{(j)}\|_1
       \le C^{j+1}(j!)^\sigma R^{-j}
                   \exp\big(C M^{1/(2-\sigma)}\big).               \tag{2}
$$
Use any component $Y_\mu$ of Surface (1).
For $l=0$ take $g_R=\chi_R$, and for $l=1$
take one spatial derivative of that cutoff.
For every fixed integer $k\ge0$ and all $j\ge0$,
$$
  \|(1+H)^kY_\mu(\eta_R^{(j)}\otimes g_R)\Omega\|
        \le C_k^{j+1}(j!)^\sigma R^{-p-l-j}.                        \tag{3}
$$
Here $H$ is the energy, $\Omega$ the vacuum and
the constants may depend on $p,\theta$ and
the fixed fields and cutoff. Only (2) has the
large exponential.

**Proof.** The infinite product converges locally
uniformly since the sum of squared widths is finite.
Use $|\sin w/w|\le e^{|\operatorname{Im} w|}
\min(1,1/|w|)$. At least
$(\theta |z|/(e\zeta(\sigma)))^\alpha-1$
widths have $a_j|z|\ge e$. Thus
$$
  |\widehat g(z)|
       \le\exp\big(\theta|\operatorname{Im} z|+1-c|z|^\alpha\big),
       \qquad c=(\theta/(e\zeta(\sigma)))^\alpha .
$$
The remaining multiplier in (1) at $z=RE$
is bounded by $2\exp(\sqrt{M|z|})$.
Since $\alpha>1/2$, maximizing over $u\ge0$
gives
$$
  \sqrt{Mu}-\tfrac c2 u^\alpha
        \le C M^{\alpha/(2\alpha-1)}
        = C M^{1/(2-\sigma)} .
$$
The support, smoothness and integral follow by
Paley–Wiener–Schwartz as in Norm charges Lemma 2
and evaluation at zero. On the real axis use
$$
  \sup_{u\ge0} u^j e^{-c u^\alpha/4}
     \le C^{j+1}(j!)^\sigma .
$$
Indeed for $j>0$ the maximum is
$(4j/(c\alpha e))^{j/\alpha}$.
Fourier inversion with the remaining integrable
exponential and $dE=dz/R$ gives the sup norm
bound with $R^{-1-j}$. Multiplication by the
support length proves (2).

On the positive axis the multiplier is at most
one in modulus for $0\le RE\le E_0$, and at most
$2R^{-(p+2)}$ above that range. Use Surface (3)
with mass measure $\nu$, shell energy
$E=(m^2+|\mathbf p|^2)^{1/2}$ and
$\gamma=0$ or $1/2$. The graph weight contributes
$(1+E)^{2k}$ inside the integral. The norm of the
spatial transform is bounded pointwise by
$C R^{3-l}$ and its squared integral by
$C R^{3-2l}$. In the first range $E\le R^{-(p+2)}$
use $\nu([0,1])<\infty$ and the momentum ball
of that radius. The squared norm contribution
is at most
$$
    C_k R^{6-2l-(p+2)(6-2\gamma+2j)}
       \le C_k R^{-2p-2l-2j}.
$$
In the second range use the positive-axis bound,
the squared spatial integral and the supremum
above on $(RE)^j$. Use the remaining decay
of $\widehat g(RE)$ for $(RE)^{3-2\gamma}$,
the graph weight and any fixed power of $1+m$,
using $RE\ge E\ge m$. By polynomial growth of
$\nu$ this gives a squared bound of
$$
   C_k^{2j+2}(j!)^{2\sigma}
         R^{-2(p+2)+3-2l-(3-2\gamma)-2j}.
$$
This proves (3) without a lower cutoff in mass.

## 2. The derivative order that pays for the exponential

For every fixed $C\ge1$, integer $r\ge0$
and fixed real $D$,
$$
 \begin{aligned}
 R^D\frac{C^n}{n!}
      \max_{0\le j\le r}\|\eta_R^{(n+j)}\|_1
       &\le R^{-n/4},\\
 \sum_{\substack{0\le j<n\\\mathrm{Taylor\ orders}}}
                (C/R)^j(j!)^{\sigma-1}&\le2
 \end{aligned}                                                       \tag{4}
$$
for all sufficiently large $R$.
Indeed $M^{1/(2-\sigma)}/n\to0$ since
$(p+1)/(2-\sigma)<2(p+1)$, even after
multiplication of that power of $R$ by
the indicated power of $\log R$ in (1).
Also $n^{\sigma-1}\le 2R^{1/2}$.
For the first estimate use
$(n+j)!\le n!(n+r)^r$ in (2). Up to a
fixed polynomial in $R$ and $n$, the bound is
$(C' R^{-1/2})^n\exp(C'M^{1/(2-\sigma)})$
for a constant $C'$ independent of $n,R$.
For the second use the geometric majorant
with ratio $2C R^{-1/2}$. These estimates
are uniform for fixed $p$. One cannot use
the fixed-order constants of Ends (4)–(6)
directly with (1).

## 3. Enclosing profiles with a growing number of moments

Use each of the open intervals in Ends (3)
in its own coordinate, $s$ or $s-\tau$.
For every $n$ choose a real smooth $b_n$
supported on a fixed compact subinterval
of that interval so that
$$
 \int s^j b_n(s)\,ds=\mathbf 1_{j=0}\quad(0\le j<n),
             \qquad \|b_n\|_{C^k}\le C_k^n                         \tag{5}
$$
for every fixed $k$. The variable $s$ in
(5) denotes the chosen coordinate.

Take one nonnegative smooth bump supported
there and bounded below by a positive number
on a smaller closed interval of positive length.
Give the real polynomials of degree less than
$n$ the inner product obtained by integrating
their product against that bump. For precision,
on any fixed bounded interval containing both
the bump and zero, their $C^k$ norms are at
most $C_k^n$ times this Hilbert norm. To see
this, divide the smaller interval into $2n$
equal subintervals. In every other subinterval
choose one point where the polynomial has
modulus at most $C\sqrt n$ times its Hilbert
norm by averaging the square. For the $i$th
point in increasing order, $1\le i\le n$,
the modulus of the denominator of its Lagrange
polynomial is at least
$$
          (c_1/n)^{n-1}(i-1)!(n-i)!
$$
for fixed $c_1>0$. Its reciprocal is bounded
by $C^n$, using the binomial coefficient and
$(n-1)!\ge((n-1)/e)^{n-1}$ for $n>1$.
The numerator and its first $k$ derivatives
are bounded by $C_k^n$ on the fixed interval
by the product rule. Interpolation gives
the assertion, also for constants.

Thus the representing polynomial for evaluation
at zero has Hilbert norm at most $C^n$, and
$C^k$ norm at most $C_k^n$ after increasing
the constants. Multiply by the original bump
to obtain (5). In particular the supports can
be kept strictly inside both time gaps. No
positivity of the resulting profiles is required.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
