# Physical spectral laws and the pressure at a prescribed number of rows

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
[Sharp projections](joint_spectral_kernel_dec12.md)
**ed070fb85cd0b5b54efc67d6a7165c95d2939790**.
[Signed mass comparison](wilson_signed_comparison_dec12.md)
**cc081c029e029bc863b06ce40eb4480b15935abf**.

## 1. Original integrals and the low spectral law

Use the [thermal families](joint_projected_residual_dec12.md)
with their respective pure gauge weights $d\mu_\beta$.
In particular $\beta/\log N$ stays in a compact positive
interval, $V=N^4$ and $q=\beta^{-1/3}$. Wilson uses every
period with negative exponent and charge Pfaffian division.
Overlap uses $N=32\cdot3^j$, the full collar and positive
exponent. Both use thermal time, periodic gauge and
spatial variables. Write $p_m$ for the original oriented
Majorana coefficient, $Z_m=\int p_m\,d\mu_\beta$.
Keep [the full unit-row maxima](physical_1212/signed_radius.md)

$$
 W_k=\prod_{i>k\ \mathrm{skew\ pairs}}\sigma_i,\qquad
 C_m(s)=\max_{0\le k\le6V}s^k W_k,\qquad
 R(s)=\frac1{Z_m}\int C_m(s)\,d\mu_\beta .
$$

Here $0\le\sigma_1\le\cdots\le\sigma_{6V}$ list the
singular values once per pair, including zeros. Thus
$W_0=|p_m|$. Put $K_s=\operatorname{Tr}\Pi_s$ for the
**full** count at or below $s$ of $|A|$, $A=\mathrm{chir}\,D_m$.
The maximizing degree can be chosen $k=K_s/2$.

Take $t>0$, $t\to0$, $q/t\to0$, $m/t\to\alpha$ finite. Set
$c=3/(8\pi^2)$ on Wilson, $c=6/\pi^2$ on overlap and
$x_+=\max(x,0)$. The [translated projection error (1)](joint_spectral_kernel_dec12.md),
including the supremum over displacements, tends to
zero in every fixed finite $L^p$ in the following positive
laws. The same holds for
$|K_t/(Vt^4)-c(1-\alpha^2)_+^2|$.

* Take the original overlap vacuum, or its massless
  terminal top at any grid origin divided by its own
  integral. The estimate is uniform over those origins.
* Take the Wilson vacuum at $m\ge0$. At $|m|\le M q^2$
  of either sign one may use $|p_m|$ divided by its
  own integral, where $M\ge1$ is fixed.
* For either route take $C_m(s)$ divided by its own
  integral for $q\le s\le H t$, with $H>0$ fixed.
  One may also take $W_k$ divided by its own integral
  for any sequence $k/(Vt^4)\to d$ with $0<d<\infty$.

The last two statements concern positive comparisons.
In the vacuum cases with translation invariance the
first moment of the translated mean at a **given**
displacement equals the first moment at an individual
base site. The seam change acts by scalar spin signs
at the endpoints. No such invariance at a pinned top
origin is used.

### Exceptional contributions in the original units

On the [common strip event](joint_projected_residual_dec12.md)
the projection assertion is uniform over all fields
there. Everywhere the error including the count costs
at most $C/t^4$ by the block contraction bound and
dimension. Write $\mathcal B$ for the complementary
set, of pure probability at most $e^{-B V q^2}$ with
$B$ arbitrarily large and fixed. On overlap, for
$u=\beta^{-1}$, [the second moment (1)](overlap_quadratic_pressure_dec12.md)
and Cauchy–Schwarz give

$$
 \frac1{Z_m}\int_{\mathcal B}\max_{0\le k\le6V}u^k W_k\,d\mu_\beta
 \le \exp\left[-B Vq^2/2+C V\beta^{-1-1/100000}\right].             \tag{1}
$$

Indeed the maximum is $C_m(u)$. At mass zero the
[terminal expansion and lower bound, §§1,3](overlap_physical_tails_dec12.md)
give $\sup T_b\le C_r C_0(u)$ and
$\int T_b\,d\mu_\beta\ge2^{-r/2}Z_0$, where the supremum
is over origins, $b=N/32$, $r=12\cdot32^4$. Thus the
bound (1) with a fixed multiplier applies to all the
terminal coefficients on $\mathcal B$ even in units of
$Z_0$. This includes kernel insertions.

On Wilson take $a=\max(|m|,\beta^{-1})$ for $|m|\le Mq^2$.
By [the signed comparison (2), (4)](wilson_signed_comparison_dec12.md)
with $p=2$,

$$
 \frac1{Z_m}\int_{\mathcal B}\sup_{\delta}
 \exp\left(F_{m+\delta}(a)-
  \frac{f'(m)}V\operatorname{Re}\sum_{x\ \mathrm{sites}}\delta_x\right)
                        d\mu_\beta
      \le \exp[-B Vq^2/6+C_M V a q^2].                               \tag{2}
$$

The supremum is over the full complex site ball in (1)
of that proof with $M_0=M$, using its free additive
derivative and exterior norm. Apply Cauchy–Schwarz
in the positive law at $a$. Its §4 allows every
simultaneous normalized row test inside (2). At
$\delta=0$ the integrand majorizes $C_m(a)$, so the
claim for the absolute probability follows from
$\int |p_m|\,d\mu_\beta\ge Z_m$. For $m>Mq^2$ use
$p_m=C_m(q^2)$ by accretivity and the moment bound
below at $s=q^2$. Thus each of the first two cases
has exponentially small exceptional mass. In (2)
we can choose $B$ large enough for the cited moment
and then keep it fixed. On the complement the absolute
Wilson integral in signed units may still grow with $V$.

## 2. A moving cutoff in the density

For either route let $\mathbb E_{\rm g}$ denote pure
expectation. On $q^2\le s\le1$, write
$R_{\rm f}=p_m(1)>0$ for the free coefficient. Uniformly
in the mass intervals of the projected proof,

$$
 \begin{aligned}
 \log\mathbb E_{\rm g}\big(C_m(s)/R_{\rm f}\big)^2
        &\le C V\left[(1+\log\beta)^2/\beta+s^4\right],\\
 \log\mathbb E_{\rm g}\big(C_m(s)/R_{\rm f}\big)
        &\ge -C V\left[(1+\log\beta)^2/\beta+s^4\right].
 \end{aligned}                                                       \tag{3}
$$

Use [the fieldwise estimate (2)](transported_resolvent_dec12.md)
and the pure energy tilt in [the anchor proof §2](wilson_signed_comparison_dec12.md)
or [the collar comparison (3)](overlap_physical_tails_dec12.md).
As there, the thermal-grid proof applies to every
Wilson period. The upper bound uses concavity at the
small tilt and the lower bound restricts to a shell
$\beta E\le C_0 V$ of pure probability at least $1/2$.

At $q\le s\le H t$ it would be insufficient to discard
an event of probability $e^{-B V q^2}$ when $s^4/q^2$
is unbounded. Use instead the numerical parameters

$$
      \widehat\beta=\min(\beta,t^{-6}),\qquad
      \widehat q=\widehat\beta^{-1/3}=\max(q,t^2).
$$

The gauge measure stays fixed. The [strip estimate (4)](joint_strip_law_dec12.md)
holds for $\widehat X_j=(\widehat\beta/j)|1-U_{1\times j}|^2$
on its left by pointwise decrease, with the original
$C N^3(1+\log\beta)$ surface term on the right.
Repeat the threshold union in [the projected proof §2](joint_projected_residual_dec12.md)
at $\widehat\beta$, paying $B V\widehat q^2$.
The surface term and $\log(CN(1+\beta))$ are
$o(V\widehat q^2)$. This supplies its (2)–(3) with
$\widehat\beta$ on a set of failure probability at most
$e^{-B V\widehat q^2}$. All subsequent deterministic
estimates in that proof, in [the inverse trace](joint_two_sided_trace_dec12.md)
through §3 and in [the sharp projection proof](joint_spectral_kernel_dec12.md)
require only $\widehat\beta\to\infty$ and
$\widehat\beta\le C\log N$ after substitution. In
particular the free grid mesh and the volume-normalized
commutator contributions to the projection error
are smaller than any inverse power of $\widehat\beta$.
Since $\widehat q/t\to0$, the same projection limit
holds on this set. By (3) and Cauchy–Schwarz with
$B$ sufficiently large depending on $H$, the exceptional
mass in the normalized $C_m(s)$ law is at most
$e^{-V\widehat q^2}$, since $t^4\le\widehat q^2$.
The exponent can be made any fixed multiple of
$-V\widehat q^2$ by increasing $B$. This proves the
claim for clipped densities. This argument also gives
the $s=q^2$ application above using $\beta$ itself.

## 3. Clipping pressure and the largest coefficient at fixed degree

For $y>0$ fixed define

$$
 H_\alpha(y)=\frac c2\int_0^y (x^2-\alpha^2)_+^2\,\frac{dx}{x}.
$$

This vanishes for $y\le|\alpha|$. For $y>|\alpha|$ it is
$c(y^4/4-\alpha^2 y^2+3\alpha^4/4+
\alpha^4\log(y/|\alpha|))/2$, with the last term zero
at $\alpha=0$. The following limits include integration
over every original gauge field,

$$
 \boxed{\begin{aligned}
 \lim\frac{1}{Vt^4}\log\frac{R(yt)}{R(q)}
    &= H_\alpha(y),\\
 \lim\frac{1}{Vt^4}\log\frac{t^k\int W_k\,d\mu_\beta}{Z_m R(q)}
    &= H_\alpha(y_d)-d\log y_d,\qquad
 y_d=\sqrt{\alpha^2+\sqrt{2d/c}},
 \quad \frac{k}{Vt^4}\to d>0 .
 \end{aligned}}                                                       \tag{4}
$$

Let $\mathbb E_s^{C}$ denote expectation with $C_m(s)$
divided by its integral. At positive $s$ the right log
derivative of $C_m(s)$ with respect to $\log s$ is
$K_s/2$. The derivative includes all ties. The product
on each compact positive interval is Lipschitz at fixed
$N$ with uniformly bounded difference quotients there,
so the derivative passes through the integral. Thus

$$
       \log\frac{R(yt)}{R(q)}
          =\frac12\int_{q/t}^y \mathbb E_{xt}^{C}K_{xt}\,\frac{dx}{x}.
                                                                         \tag{5}
$$

For each $s\in[q,yt]$, repeat §2 with $s$ in place
of $t$ and $H=1$. The projected count, which needs
no separation of scales, gives
$\mathbb E_s^{C}K_s\le C V s^4$ since
$\max(q,s^2)\le s$ and the exceptional contribution
costs at most $12V e^{-Vq^2}$. At any fixed $x>0$
the normalized integrand $\mathbb E_{xt}^{C}K_{xt}/(Vt^4)$
converges to $c(x^2-\alpha^2)_+^2$ by §2 at $xt$.
After extension by zero below $q/t$ the dominating
function for the $dx$ integral is $C x^3$. This proves
the first limit.

For the second put $s=y_dt$. The ratio $s^k W_k/C_m(s)$
is at most one. On the event of §2, for any fixed
$0<\delta<y_d-|\alpha|$, eventually

$$
 K_{(y_d-\delta)t}/2< k< K_{(y_d+\delta)t}/2,\qquad
                     K_s/2=k+o(Vt^4).
$$

Indeed apply the projection limit on this same event
at each of the three heights. If $k<K_s/2$, the ratio
is a product of $\sigma_i/s$ for $k<i\le K_s/2$.
If $k>K_s/2$, it is a product of $s/\sigma_i$ for
$K_s/2<i\le k$. In either case all factors are at least
$(y_d-\delta)/(y_d+\delta)$. The ratio is therefore at
least $\exp[-o(Vt^4)]$ there. Integration in the $C_m(s)$
probability proves the second limit. It transfers the
same exceptional estimate to the $W_k$ probability,
with at most this subleading log cost, proving the
last claim of §1. In particular the sharp degree in
(4) counts pairs, even on the overlap route.

## 4. When the original divisor suffices

All conclusions in (4) hold with $R(q)$ replaced by
one in each of the following regimes.

* On either route, $m\ge c_0 q$ for a fixed $c_0>0$.
* On Wilson, $|m|\le Mq^2$ and $q^4\log\beta=o(t^4)$.
* On overlap, $\beta^{-1-1/100000}=o(t^4)$, including
  $m=0$.

Indeed $R(q)\ge1$. In the first case put
$s_0=\min(1,c_0)q$. The original nonnegative vacuum
equals $C_m(s_0)$ by the singular gap. In the second
use $s_0=\max(|m|,\beta^{-1})$ and [the signed bound (3)](wilson_signed_comparison_dec12.md)
to get $\log R(s_0)\le C_M V q^4$. In the third take
$s_0=\beta^{-1}$, with $\log R(s_0)\le
C V\beta^{-1-1/100000}$ by [the overlap comparison (1)](overlap_quadratic_pressure_dec12.md).
For $s_0\le s\le q$, (3) above continues to hold down
to $\beta^{-1}$ since $1+\log(1/s)\le1+\log\beta$.
Using the original strip event yields
$\mathbb E_s^{C} K_s\le C V q^4$. Therefore

$$
        0\le\log R(q)-\log R(s_0)
                   \le C V q^4\log(q/s_0).
$$

This proves each replacement. At $\alpha=0$, the
coefficient of $Vt^4$ in $\log R(t)$ in these regimes
is $3/(64\pi^2)$ for Wilson and $3/(4\pi^2)$ for
overlap. The proof keeps the signed Wilson partition
in the denominator. It does not bound $R(1/N)$ by
a cutoff-independent constant. Nor do the maxima
$W_k$ identify a fixed physical source with that size.

[Finite checks](check_joint_degree_law_dec12.py)
test the tie and kernel factors, degree selection,
the pressure integral and its stationary point.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
